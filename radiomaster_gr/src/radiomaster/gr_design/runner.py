"""Supervised execution of simulation flowgraphs (no hardware).

A .grc is validated, checked for hardware blocks (refused here: hardware goes
through sdr_gateway), compiled with grcc and run as a child process with a
timeout. Complex/float file-sink outputs get a JSON sidecar carrying the
sample rate and the audit_id of the run.
"""
from __future__ import annotations

import os
import signal
import subprocess
import sys
import time
import uuid
from pathlib import Path

from radiomaster.common import iqio, paths
from radiomaster.gr_design import grc

_RUNS: dict[str, dict] = {}


def _precheck(path: Path, allow_gui: bool = False):
    fg = grc.load(path)
    s = grc.summarize(fg, path)
    if s["hardware_blocks"]:
        raise PermissionError(
            f"flowgraph contains hardware blocks {s['hardware_blocks']}. gr_design only runs "
            "simulations. Replace the hardware sink/source with a file sink/source and use "
            "sdr_gateway (rx_capture / request_tx + transmit) for the radio.")
    if not s["valid"]:
        raise ValueError(f"flowgraph is not valid: {s['errors']}")
    if s["generate_options"] not in ("no_gui", None) and not allow_gui:
        raise ValueError(f"generate_options is '{s['generate_options']}'; headless runs need "
                         "'no_gui' (set options.generate_options)")
    return fg, s


def _sidecars(fg, sample_rate: float | None, center_freq: float, run_label: str) -> list[dict]:
    rate = sample_rate or grc.evaluated_var(fg, "samp_rate")
    out = []
    for fs in grc.file_sinks(fg):
        p = Path(fs["file"])
        if not p.exists():
            out.append({"file": str(p), "missing": True})
            continue
        dt = {"complex": "cf32", "float": "f32"}.get(fs["type"])
        if dt and rate:
            iqio.write_meta(p, float(rate), center_freq, dt, produced_by=f"mcp:gr_design/{run_label}",
                            flowgraph=fg.get_option("id") if hasattr(fg, "get_option") else "")
        out.append({"file": str(p), "type": fs["type"], "bytes": p.stat().st_size,
                    "sample_rate": rate, "sidecar": bool(dt and rate)})
    return out


def run_blocking(path: Path, timeout_s: float = 30.0, sample_rate: float | None = None,
                 center_freq: float = 0.0) -> dict:
    fg, s = _precheck(path)
    py = grc.compile_grc(path)
    t0 = time.time()
    try:
        r = subprocess.run([sys.executable, str(py)], cwd=paths.BUILD, capture_output=True,
                           text=True, timeout=timeout_s, stdin=subprocess.DEVNULL)
        status, rc, so, se = ("ok" if r.returncode == 0 else "error"), r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired as e:
        status, rc = "timeout", None
        so = (e.stdout or b"").decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        se = (e.stderr or b"").decode(errors="replace") if isinstance(e.stderr, bytes) else (e.stderr or "")
    outputs = _sidecars(fg, sample_rate, center_freq, "run_flowgraph")
    return {"ok": status != "error", "status": status, "exit_code": rc,
            "seconds": round(time.time() - t0, 2), "compiled": str(py),
            "stdout_tail": so[-1500:], "stderr_tail": _clean(se)[-2500:], "outputs": outputs,
            "note": ("timeout is normal for flowgraphs without a head block; outputs were still "
                     "written up to the stop") if status == "timeout" else ""}


def _clean(stderr: str) -> str:
    return "\n".join(l for l in (stderr or "").splitlines()
                     if "Using avx" not in l and "CPU Features" not in l)


def start(path: Path, max_seconds: float = 300.0) -> dict:
    fg, s = _precheck(path)
    py = grc.compile_grc(path)
    run_id = f"run-{uuid.uuid4().hex[:8]}"
    log = paths.LOGS / f"{run_id}.log"
    fh = open(log, "w")
    p = subprocess.Popen([sys.executable, str(py)], cwd=paths.BUILD, stdout=fh, stderr=subprocess.STDOUT,
                         stdin=subprocess.DEVNULL, start_new_session=True)
    _RUNS[run_id] = {"proc": p, "path": str(path), "fg": fg, "log": str(log), "t0": time.time(),
                     "max_seconds": max_seconds}
    return {"ok": True, "run_id": run_id, "pid": p.pid, "log": str(log),
            "max_seconds": max_seconds}


def _reap_overdue() -> None:
    for rid, r in _RUNS.items():
        if r["proc"].poll() is None and time.time() - r["t0"] > r["max_seconds"]:
            _kill(r["proc"])
            r["killed_by_watchdog"] = True


def _kill(p: subprocess.Popen) -> None:
    try:
        os.killpg(p.pid, signal.SIGINT)
        p.wait(3)
    except Exception:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except Exception:
            pass


def status(run_id: str | None = None) -> dict:
    _reap_overdue()
    items = []
    for rid, r in _RUNS.items():
        if run_id and rid != run_id:
            continue
        rc = r["proc"].poll()
        tail = Path(r["log"]).read_text(errors="replace")[-800:] if Path(r["log"]).exists() else ""
        items.append({"run_id": rid, "running": rc is None, "exit_code": rc, "path": r["path"],
                      "elapsed_s": round(time.time() - r["t0"], 1),
                      "killed_by_watchdog": r.get("killed_by_watchdog", False),
                      "log_tail": _clean(tail)})
    if run_id and not items:
        raise KeyError(f"unknown run_id {run_id}")
    return {"ok": True, "runs": items}


def stop(run_id: str, sample_rate: float | None = None, center_freq: float = 0.0) -> dict:
    r = _RUNS.get(run_id)
    if r is None:
        raise KeyError(f"unknown run_id {run_id}")
    if r["proc"].poll() is None:
        _kill(r["proc"])
    outputs = _sidecars(r["fg"], sample_rate, center_freq, "start_flowgraph")
    return {"ok": True, "run_id": run_id, "exit_code": r["proc"].poll(), "outputs": outputs}


def stop_all() -> int:
    n = 0
    for r in _RUNS.values():
        if r["proc"].poll() is None:
            _kill(r["proc"])
            n += 1
    return n
