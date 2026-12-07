"""MCP server `gr_design`: GNU Radio design, simulation and analysis.

Run: python -m radiomaster.gr_design.server   (stdio transport)
Hardware is NOT reachable from this server; see radiomaster.sdr_gateway.
"""
from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

import yaml
from mcp.server.fastmcp import FastMCP

from radiomaster.common import paths
from radiomaster.common.audit import audited, current_audit_id
from radiomaster.gr_design import analysis, emulate, gate, grc, runner

S = "gr_design"
INSTRUCTIONS = """GNU Radio design/simulation/analysis server of RadioMaster-GR.
Use THESE tools for every GNU Radio operation: never run grcc, gnuradio-companion
or flowgraph .py files through a shell. Workflow: search_blocks -> get_block_info ->
create_flowgraph (spec) -> fix `errors` until valid -> run_flowgraph -> iq_summary /
fm_metrics / plot_signal -> emulate_link -> verification_gate. Flowgraphs with
hardware blocks (osmosdr/soapy/uhd/iio/rtlsdr) can be created, validated and compiled
(hand-off to the human / GNU Radio Companion; responses carry `hardware_note`), but
run_flowgraph / start_flowgraph refuse them: agents reach the radio only via sdr_gateway.
Relative file names resolve to workspace/iq (I/Q) and workspace/flowgraphs (.grc);
file params that reference a variable/parameter block (e.g. `wav_path`) are kept as expressions."""

mcp = FastMCP("gr_design", instructions=INSTRUCTIONS)
PROVENANCE = paths.FLOWGRAPHS / ".provenance.json"


def _prov(path: Path, tool: str) -> None:
    """Record which MCP call last wrote each .grc (checked by verify_mcp_usage.py)."""
    import json
    d = json.loads(PROVENANCE.read_text()) if PROVENANCE.exists() else {}
    d.setdefault(path.name, []).append({"audit_id": current_audit_id(), "tool": tool})
    PROVENANCE.write_text(json.dumps(d, indent=1))


# ------------------------------------------------------------------ environment
@mcp.tool()
@audited(S)
def gr_status() -> dict:
    """GNU Radio version, number of GRC blocks, workspace paths and active runs.
    Call this first to confirm the MCP link to GNU Radio works."""
    paths.ensure_dirs()
    return {"ok": True, "gnuradio_version": grc.gr_version(), "grc_blocks": len(grc.platform().blocks),
            "workspace": str(paths.WORKSPACE), "flowgraphs_dir": str(paths.FLOWGRAPHS),
            "iq_dir": str(paths.IQ), "plots_dir": str(paths.PLOTS),
            "active_runs": [r for r in runner.status()["runs"] if r["running"]],
            "verification_profiles": list(gate.PROFILES)}


# ------------------------------------------------------------------ catalogue
@mcp.tool()
@audited(S)
def search_blocks(query: str = "", category: str = "", limit: int = 40) -> dict:
    """Search the installed GRC block library by words in id/label/category
    (e.g. 'sig source', 'frequency modulator', 'file sink'). Returns block ids to
    use in flowgraph specs; `hardware: true` blocks can be designed and compiled
    but flowgraphs containing them cannot be run by gr_design."""
    res = grc.search_blocks(query, category, limit)
    return {"ok": True, "count": len(res), "blocks": res}


@mcp.tool()
@audited(S)
def get_block_info(block_id: str) -> dict:
    """Parameters (id, dtype, default, options), ports and documentation of one
    GRC block. Always check this before using a block you have not used before:
    many blocks need a `type` parameter (complex/float/...) that sets port dtypes."""
    return {"ok": True, **grc.block_info(block_id)}


# ------------------------------------------------------------------ flowgraphs
@mcp.tool()
@audited(S)
def create_flowgraph(spec: dict[str, Any]) -> dict:
    """Write a flowgraph from a JSON spec to workspace/flowgraphs/<name>.grc and
    validate it with GRC. Spec:
    {"name": "id_like_name", "variables": {"samp_rate": 480000},
     "blocks": [{"name": "src", "id": "analog_sig_source_x",
                 "params": {"type": "float", "samp_rate": "samp_rate", "freq": 1000}}],
     "connections": [["src", 0, "snk", 0]] or ["src:0 -> snk:0"],
     "options": {"generate_options": "no_gui", "run_options": "run"}}
    Param values are GRC expressions (may reference variables). File params take
    plain names (land in workspace/iq), absolute paths, quoted strings, or an
    expression referencing a variable/parameter block (kept verbatim, e.g. `wav_path`).
    Add a blocks_head to make runs finite.
    Returns `valid`, `errors` (fix them and call again) and the block summary."""
    path = grc.write_spec(spec)
    _prov(path, "create_flowgraph")
    fg = grc.load(path)
    return {"ok": True, **grc.summarize(fg, path)}


@mcp.tool()
@audited(S)
def validate_flowgraph(name: str) -> dict:
    """Re-validate a .grc (name in workspace/flowgraphs or absolute path)."""
    path = grc.grc_path(name)
    return {"ok": True, **grc.summarize(grc.load(path), path)}


@mcp.tool()
@audited(S)
def inspect_flowgraph(name: str) -> dict:
    """Blocks, non-default params, connections, hardware blocks and validation
    errors of a .grc."""
    path = grc.grc_path(name)
    return {"ok": True, **grc.summarize(grc.load(path), path)}


@mcp.tool()
@audited(S)
def export_spec(name: str) -> dict:
    """Convert an existing .grc into an editable JSON spec (same format as
    create_flowgraph). Edit it and call create_flowgraph with a new name."""
    d = yaml.safe_load(grc.grc_path(name).read_text())
    variables, blocks = {}, []
    for b in d.get("blocks", []):
        if b["id"] == "variable":
            variables[b["name"]] = b.get("parameters", {}).get("value")
        else:
            prm = {k: v for k, v in (b.get("parameters") or {}).items()
                   if k not in ("alias", "affinity", "minoutbuf", "maxoutbuf", "comment") and v not in ("", None)}
            blocks.append({"name": b["name"], "id": b["id"], "params": prm,
                           **({"state": b["states"]["state"]} if b.get("states", {}).get("state") != "enabled" else {})})
    o = d["options"]["parameters"]
    return {"ok": True, "spec": {"name": o.get("id"), "title": o.get("title"), "variables": variables,
                                 "blocks": blocks, "connections": d.get("connections", []),
                                 "options": {"generate_options": o.get("generate_options"),
                                             "run_options": o.get("run_options")}}}


@mcp.tool()
@audited(S)
def import_grc(source_path: str, new_name: str | None = None) -> dict:
    """Copy an existing .grc (e.g. from hackrf_tests/) into the workspace and
    inspect it. Hardware blocks inside it must be replaced (export_spec ->
    edit -> create_flowgraph) before it can run in simulation; as-is it can
    still be validated and compiled."""
    src = Path(source_path).expanduser()
    if not src.is_absolute():
        src = paths.PROJECT_ROOT / src
    dst = grc.grc_path(new_name or src.stem)
    paths.ensure_dirs()
    shutil.copy(src, dst)
    _prov(dst, "import_grc")
    return {"ok": True, **grc.summarize(grc.load(dst), dst)}


@mcp.tool()
@audited(S)
def set_block_params(name: str, block_name: str, params: dict[str, Any]) -> dict:
    """Change parameters of one block (or a variable's value: params={"value": ...};
    or flowgraph options with block_name="options") and re-validate."""
    path = grc.grc_path(name)
    grc.set_params(path, block_name, params)
    _prov(path, "set_block_params")
    return {"ok": True, **grc.summarize(grc.load(path), path)}


@mcp.tool()
@audited(S)
def list_flowgraphs() -> dict:
    """Flowgraphs (.grc) and I/Q artefacts currently in the workspace."""
    paths.ensure_dirs()
    return {"ok": True,
            "flowgraphs": sorted(p.name for p in paths.FLOWGRAPHS.glob("*.grc")),
            "iq_files": sorted(p.name for p in paths.IQ.iterdir() if p.suffix in (".cf32", ".f32")),
            "plots": sorted(p.name for p in paths.PLOTS.glob("*.png"))}


# ------------------------------------------------------------------ execution
@mcp.tool()
@audited(S)
def compile_flowgraph(name: str) -> dict:
    """Compile a .grc to Python with grcc (done automatically by run_flowgraph)."""
    py = grc.compile_grc(grc.grc_path(name))
    return {"ok": True, "python": str(py)}


@mcp.tool()
@audited(S)
def run_flowgraph(name: str, timeout_s: float = 30.0, sample_rate: float | None = None,
                  center_freq: float = 0.0) -> dict:
    """Validate, compile and run a SIMULATION flowgraph to completion (bounded
    by head blocks) or until timeout_s. File-sink outputs get sidecars with
    sample_rate (default: the `samp_rate` variable; pass sample_rate if the
    sink runs at another rate) so analysis tools can read them."""
    return runner.run_blocking(grc.grc_path(name), timeout_s, sample_rate, center_freq)


@mcp.tool()
@audited(S)
def start_flowgraph(name: str, max_seconds: float = 300.0) -> dict:
    """Start a simulation flowgraph in the background (watchdog kills it after
    max_seconds). Use flowgraph_status / stop_flowgraph."""
    return runner.start(grc.grc_path(name), max_seconds)


@mcp.tool()
@audited(S)
def flowgraph_status(run_id: str | None = None) -> dict:
    """Status and log tail of background runs (all, or one run_id)."""
    return runner.status(run_id)


@mcp.tool()
@audited(S)
def stop_flowgraph(run_id: str, sample_rate: float | None = None, center_freq: float = 0.0) -> dict:
    """Stop a background run and write sidecars for its file-sink outputs."""
    return runner.stop(run_id, sample_rate, center_freq)


# ------------------------------------------------------------------ analysis / emulation / gate
@mcp.tool()
@audited(S)
def iq_summary(iq_path: str, sample_rate: float | None = None, skip_s: float = 0.0) -> dict:
    """Power, peak level (clipping), occupied bandwidth (99 %), spectral peaks
    and provenance of an I/Q file (.cf32/.f32 with sidecar)."""
    return {"ok": True, **analysis.iq_summary(iq_path, sample_rate, skip_s)}


@mcp.tool()
@audited(S)
def fm_metrics(iq_path: str, sample_rate: float | None = None, max_dev_ref_hz: float = 75000.0,
               skip_s: float = 0.05) -> dict:
    """FM broadcast metrics of complex baseband centred on the carrier: peak and
    99.9 % deviation, pilot level (% of max_dev_ref_hz) and frequency, 38 kHz
    residual, occupied BW, MPX peaks. Feed the result to verification_gate."""
    return {"ok": True, **analysis.fm_metrics(iq_path, sample_rate, max_dev_ref_hz, skip_s)}


@mcp.tool()
@audited(S)
def plot_signal(iq_path: str, kind: str = "psd", sample_rate: float | None = None) -> dict:
    """Render a PNG (kind: psd | spectrogram | mpx | constellation) into
    workspace/plots. Read the PNG to inspect it visually."""
    return analysis.plot(iq_path, sample_rate, kind)


@mcp.tool()
@audited(S)
def emulate_link(iq_path: str, snr_db: float = 30.0, freq_offset_hz: float = 0.0,
                 epsilon: float = 1.0, taps: list[float] | None = None,
                 out_name: str | None = None, sample_rate: float | None = None) -> dict:
    """RadioEmulator-GR: pass a TX I/Q file through GNU Radio's channel model
    (AWGN at snr_db, carrier offset, timing offset epsilon, static taps) and
    write the virtual-RX I/Q. Then measure it (fm_metrics / iq_summary)."""
    return emulate.emulate_link(iq_path, snr_db, freq_offset_hz, epsilon, taps, 0, out_name, sample_rate)


@mcp.tool()
@audited(S)
def verification_gate(profile: str, metrics: dict[str, Any] | None = None, iq_path: str | None = None,
                      predicted: dict[str, Any] | None = None, sample_rate: float | None = None,
                      stage: str = "rx") -> dict:
    """Gate 1 (simulation) or Gate 3 (HIL, when `predicted` = emulator metrics
    is given). Profiles: fm_stereo_co, fm_mono, generic_iq. Pass `metrics`
    (output of fm_metrics / iq_summary) or `iq_path` to measure here.
    stage="tx" for the waveform before the channel (adds clipping checks),
    stage="rx" (default) after the virtual or real channel. Run Gate 1 on both.
    Returns passed + per-check results + diagnostics for the Planner."""
    if metrics is None:
        if iq_path is None:
            raise ValueError("give metrics or iq_path")
        metrics = (analysis.iq_summary(iq_path, sample_rate) if profile == "generic_iq"
                   else analysis.fm_metrics(iq_path, sample_rate))
    return gate.evaluate(metrics, profile, predicted, stage)


def main() -> None:
    paths.ensure_dirs()
    mcp.run()


if __name__ == "__main__":
    main()
