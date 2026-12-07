"""Hardware I/O through GNU Radio + gr-osmosdr. Only the sdr_gateway server
imports this module.

RX: osmosdr source -> head -> file sink (blocking, bounded).
TX: file source (repeat) -> [rational resampler] -> scale -> osmosdr sink,
    started in the background and stopped by a watchdog timer.
dry_run TX replaces the osmosdr sink with throttle -> null sink (no radio).
"""
from __future__ import annotations

import hashlib
import json
import threading
import time
import uuid
from pathlib import Path

import numpy as np

from radiomaster.common import iqio, paths
from radiomaster.sdr_gateway import policy

_LOCK = threading.Lock()
_ACTIVE: dict[str, dict] = {}       # tx_id -> {"tb", "timer", "t0", ...}
_HISTORY: list[dict] = []


def _sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tx_active() -> bool:
    return any(a["running"] for a in _ACTIVE.values())


# ------------------------------------------------------------------ RX
def rx_capture(center_freq: float, sample_rate: float, duration_s: float, lna_gain: float = 16,
               vga_gain: float = 20, rf_amp: bool = False, device_args: str = "hackrf=0",
               name: str | None = None) -> dict:
    from gnuradio import blocks, gr
    import osmosdr

    req = {"center_freq": center_freq, "sample_rate": sample_rate, "duration_s": duration_s}
    v = policy.check_rx(req)
    if v:
        return {"ok": False, "error": "RX refused by policy", "violations": v}
    if tx_active():
        return {"ok": False, "error": "a transmission is active; HackRF is half-duplex. stop_tx first"}
    with _LOCK:
        paths.ensure_dirs()
        out = paths.in_workspace(name or f"rx_{int(center_freq)}Hz_{time.strftime('%H%M%S')}.cf32", paths.IQ)
        n = int(sample_rate * duration_s)
        tb = gr.top_block("rx_capture")
        src = osmosdr.source(args=f"numchan=1 {device_args}")
        src.set_sample_rate(sample_rate)
        src.set_center_freq(center_freq, 0)
        src.set_gain_mode(False, 0)
        src.set_gain(14 if rf_amp else 0, "RF", 0)
        src.set_gain(lna_gain, "IF", 0)
        src.set_gain(vga_gain, "BB", 0)
        src.set_bandwidth(0, 0)
        head = blocks.head(gr.sizeof_gr_complex, n)
        snk = blocks.file_sink(gr.sizeof_gr_complex, str(out), False)
        tb.connect(src, head, snk)
        t0 = time.time()
        th = threading.Thread(target=tb.run, daemon=True)
        th.start()
        th.join(duration_s + 15)
        timed_out = th.is_alive()
        if timed_out:
            tb.stop(); tb.wait()
        snk.close()
        actual_rate = src.get_sample_rate()
        del src, tb
        got = out.stat().st_size // 8 if out.exists() else 0
        iqio.write_meta(out, actual_rate, center_freq, "cf32", produced_by="mcp:sdr_gateway/rx_capture",
                        device_args=device_args, gains={"rf_amp": rf_amp, "lna": lna_gain, "vga": vga_gain})
        return {"ok": got > 0, "file": str(out), "samples": int(got), "requested_samples": n,
                "sample_rate": actual_rate, "center_freq": center_freq,
                "seconds": round(time.time() - t0, 2), "timed_out": timed_out,
                "hint": "skip the first ~50 ms (skip_s=0.05) in analysis: HackRF start-up transient"}


# ------------------------------------------------------------------ TX request / approval
def _req_hash(req: dict) -> str:
    keys = ("iq_path", "iq_sha256", "center_freq", "sample_rate", "interp", "duration_s",
            "if_gain_db", "rf_amp", "scale", "device_args")
    return hashlib.sha256(json.dumps({k: req[k] for k in keys}, sort_keys=True).encode()).hexdigest()


def request_tx(iq_path: str, center_freq: float, duration_s: float, if_gain_db: float = 0,
               rf_amp: bool = False, scale: float = 1.0, interp: int = 1,
               device_args: str = "hackrf=0", purpose: str = "") -> dict:
    p = paths.in_workspace(iq_path, paths.IQ)
    x, meta = iqio.read_iq(p)
    if meta["datatype"] != "cf32":
        raise ValueError("TX needs complex I/Q (cf32)")
    tx_rate = meta["sample_rate"] * int(interp)
    req = {"iq_path": str(p), "iq_sha256": _sha256(p), "center_freq": float(center_freq),
           "sample_rate": float(tx_rate), "file_sample_rate": meta["sample_rate"], "interp": int(interp),
           "duration_s": float(duration_s), "if_gain_db": float(if_gain_db), "rf_amp": bool(rf_amp),
           "scale": float(scale), "device_args": device_args, "iq_peak": float(np.max(np.abs(x))),
           "iq_source_audit_id": meta.get("audit_id"), "purpose": purpose}
    violations = policy.check_tx(req)
    tx_id = f"tx-{uuid.uuid4().hex[:8]}"
    req.update(tx_id=tx_id, created=time.time(), request_hash=_req_hash(req),
               status="refused" if violations else "pending_approval", violations=violations)
    paths.ensure_dirs()
    (paths.TX_REQUESTS / f"{tx_id}.json").write_text(json.dumps(req, indent=2))
    if violations:
        return {"ok": False, "tx_id": tx_id, "error": "TX refused by policy (Gate 2)", "violations": violations,
                "next": "report the violations to the human; do not retry with tweaked numbers to evade the policy"}
    return {"ok": True, "tx_id": tx_id, "status": "pending_approval", "request": req,
            "human_action": f"Ask the human operator to run in the Claude prompt:  ! radiomaster_gr/scripts/approve_tx.py {tx_id} --confirm",
            "note": "the agent must not run approve_tx itself (blocked by hook). After approval call transmit(tx_id)."}


def _load_req(tx_id: str) -> dict:
    f = paths.TX_REQUESTS / f"{tx_id}.json"
    if not f.exists():
        raise KeyError(f"unknown tx_id {tx_id}")
    return json.loads(f.read_text())


def _check_approval(req: dict) -> str | None:
    pol = policy.load()
    if not pol["tx"].get("require_human_approval", True):
        return None
    f = paths.APPROVALS / f"{req['tx_id']}.json"
    if not f.exists():
        return "no human approval found (approve_tx has not been run by the operator)"
    ap = json.loads(f.read_text())
    if ap.get("request_hash") != req["request_hash"]:
        return "approval does not match this request (hash mismatch)"
    if ap.get("used"):
        return "approval already used (single-use); create a new request"
    if time.time() - ap.get("approved_at", 0) > pol["tx"].get("approval_ttl_s", 600):
        return "approval expired"
    return None


def _mark_used(tx_id: str) -> None:
    f = paths.APPROVALS / f"{tx_id}.json"
    if f.exists():
        ap = json.loads(f.read_text())
        ap["used"] = True
        ap["used_at"] = time.time()
        f.write_text(json.dumps(ap, indent=2))


# ------------------------------------------------------------------ TX execution
def transmit(tx_id: str, dry_run: bool = False) -> dict:
    from gnuradio import blocks, gr
    from gnuradio import filter as grfilter

    req = _load_req(tx_id)
    if req["status"] == "refused":
        return {"ok": False, "error": "request was refused by policy", "violations": req["violations"]}
    v = policy.check_tx(req)                      # policy may have changed since the request
    if v:
        return {"ok": False, "error": "TX refused by policy at transmit time", "violations": v}
    p = Path(req["iq_path"])
    if not p.exists() or _sha256(p) != req["iq_sha256"]:
        return {"ok": False, "error": "I/Q file changed or missing since the request (hash mismatch)"}
    if not dry_run:
        why = _check_approval(req)
        if why:
            return {"ok": False, "error": f"Gate 2: {why}", "human_action":
                    f"! radiomaster_gr/scripts/approve_tx.py {tx_id} --confirm"}
    if tx_active():
        return {"ok": False, "error": "another transmission is active"}

    tb = gr.top_block(f"tx_{tx_id}")
    src = blocks.file_source(gr.sizeof_gr_complex, str(p), True)
    chain = [src]
    if req["interp"] > 1:
        chain.append(grfilter.rational_resampler_ccc(interpolation=req["interp"], decimation=1))
    chain.append(blocks.multiply_const_cc(req["scale"]))
    if dry_run:
        chain += [blocks.throttle(gr.sizeof_gr_complex, req["sample_rate"], True),
                  blocks.null_sink(gr.sizeof_gr_complex)]
    else:
        import osmosdr
        snk = osmosdr.sink(args=f"numchan=1 {req['device_args']}")
        snk.set_sample_rate(req["sample_rate"])
        snk.set_center_freq(req["center_freq"], 0)
        snk.set_gain(14 if req["rf_amp"] else 0, "RF", 0)
        snk.set_gain(req["if_gain_db"], "IF", 0)
        snk.set_bandwidth(0, 0)
        chain.append(snk)
    tb.connect(*chain)
    if not dry_run:
        _mark_used(tx_id)
    entry = {"tx_id": tx_id, "tb": tb, "t0": time.time(), "running": True, "dry_run": dry_run,
             "duration_s": req["duration_s"], "stopped_by": None}
    timer = threading.Timer(req["duration_s"], lambda: _stop(tx_id, "watchdog"))
    entry["timer"] = timer
    _ACTIVE[tx_id] = entry
    tb.start()
    timer.start()
    req["status"] = "transmitting_dry_run" if dry_run else "transmitting"
    (paths.TX_REQUESTS / f"{tx_id}.json").write_text(json.dumps(req, indent=2))
    return {"ok": True, "tx_id": tx_id, "status": req["status"], "dry_run": dry_run,
            "center_freq": req["center_freq"], "sample_rate": req["sample_rate"],
            "watchdog_s": req["duration_s"], "next": "tx_status(tx_id); capture on the measurement receiver"}


def _stop(tx_id: str, by: str) -> bool:
    e = _ACTIVE.get(tx_id)
    if not e or not e["running"]:
        return False
    e["timer"].cancel()
    e["tb"].stop()
    e["tb"].wait()
    e["running"] = False
    e["stopped_by"] = by
    e["elapsed_s"] = round(time.time() - e["t0"], 2)
    _HISTORY.append({k: v for k, v in e.items() if k not in ("tb", "timer")})
    f = paths.TX_REQUESTS / f"{tx_id}.json"
    if f.exists():
        req = json.loads(f.read_text())
        req.update(status=("completed_dry_run" if e["dry_run"] else "completed"), stopped_by=by,
                   elapsed_s=e["elapsed_s"])
        f.write_text(json.dumps(req, indent=2))
    return True


def stop_tx(tx_id: str) -> dict:
    return {"ok": True, "stopped": _stop(tx_id, "stop_tx"), "status": tx_status(tx_id)}


def emergency_stop() -> dict:
    stopped = [tid for tid in list(_ACTIVE) if _stop(tid, "emergency_stop")]
    return {"ok": True, "stopped": stopped}


def tx_status(tx_id: str | None = None) -> dict:
    items = []
    for tid, e in _ACTIVE.items():
        if tx_id and tid != tx_id:
            continue
        items.append({"tx_id": tid, "running": e["running"], "dry_run": e["dry_run"],
                      "elapsed_s": round(time.time() - e["t0"], 2) if e["running"] else e.get("elapsed_s"),
                      "watchdog_s": e["duration_s"], "stopped_by": e["stopped_by"]})
    return {"ok": True, "transmissions": items}
