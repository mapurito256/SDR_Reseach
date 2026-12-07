"""MCP server `sdr_gateway`: the ONLY path from agents to radio hardware.

Run: python -m radiomaster.sdr_gateway.server   (stdio transport)
Only the Operator role may call it (enforced by subagent tool allow-lists;
`transmit` additionally requires a human permission prompt and a human
approval written by scripts/approve_tx.py).
"""
from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from radiomaster.common import paths
from radiomaster.common.audit import audited
from radiomaster.sdr_gateway import devices, policy, radio

S = "sdr_gateway"
INSTRUCTIONS = """SDR hardware gateway of RadioMaster-GR (HackRF One via gr-osmosdr).
Every hardware action (device discovery, RX capture, TX) MUST go through these
tools; never call hackrf_transfer, osmocom_*, SoapySDRUtil or flowgraphs with
hardware blocks through a shell. TX flow: request_tx (policy check = Gate 2) ->
human runs approve_tx -> transmit -> tx_status / stop_tx. emergency_stop stops
everything. Policy violations are final: report them, never work around them."""

mcp = FastMCP("sdr_gateway", instructions=INSTRUCTIONS)


@mcp.tool()
@audited(S)
def list_devices() -> dict:
    """Discover SDR devices (SoapySDR + hackrf_info). Reports if the HackRF is busy."""
    return {"ok": True, **devices.list_devices()}


@mcp.tool()
@audited(S)
def policy_show() -> dict:
    """Current TX/RX policy (allowed TX ranges, gain/duration caps, conducted-only flag).
    Read-only: only the human edits config/tx_policy.yaml."""
    return {"ok": True, "policy_file": str(policy.policy_file()), "policy": policy.load()}


@mcp.tool()
@audited(S)
def rx_capture(center_freq: float, sample_rate: float = 2.4e6, duration_s: float = 1.0,
               lna_gain: float = 16, vga_gain: float = 20, rf_amp: bool = False,
               device_args: str = "hackrf=0", name: str | None = None) -> dict:
    """Capture I/Q from the SDR to workspace/iq/<name>.cf32 (+ sidecar). HackRF gains:
    lna_gain 0-40 dB (8 dB steps), vga_gain 0-62 dB (2 dB steps), rf_amp = +14 dB.
    Analyse the file with gr_design (iq_summary, fm_metrics with skip_s=0.05)."""
    return radio.rx_capture(center_freq, sample_rate, duration_s, lna_gain, vga_gain, rf_amp,
                            device_args, name)


@mcp.tool()
@audited(S)
def request_tx(iq_path: str, center_freq: float, duration_s: float, if_gain_db: float = 0,
               rf_amp: bool = False, scale: float = 1.0, interp: int = 1,
               device_args: str = "hackrf=0", purpose: str = "") -> dict:
    """Gate 2, step 1: create a TX request for a verified cf32 file and check it
    against the policy. TX sample rate = file rate * interp (HackRF needs 2-20 MS/s,
    e.g. 480 kS/s * 5 = 2.4 MS/s). scale multiplies the samples (keep peak <= policy cap).
    Returns tx_id and the command the HUMAN must run to approve it."""
    return radio.request_tx(iq_path, center_freq, duration_s, if_gain_db, rf_amp, scale, interp,
                            device_args, purpose)


@mcp.tool()
@audited(S)
def transmit(tx_id: str, dry_run: bool = False) -> dict:
    """Gate 2, step 2: start an approved transmission. Re-checks policy, file hash and
    the human approval; a watchdog stops it after the requested duration.
    dry_run=True runs the same chain into a null sink (no radio, no approval needed)."""
    return radio.transmit(tx_id, dry_run)


@mcp.tool()
@audited(S)
def tx_status(tx_id: str | None = None) -> dict:
    """State of transmissions (running, elapsed, who stopped them)."""
    return radio.tx_status(tx_id)


@mcp.tool()
@audited(S)
def stop_tx(tx_id: str) -> dict:
    """Stop one transmission now."""
    return radio.stop_tx(tx_id)


@mcp.tool()
@audited(S)
def emergency_stop() -> dict:
    """Stop every active transmission immediately."""
    return radio.emergency_stop()


def main() -> None:
    paths.ensure_dirs()
    mcp.run()


if __name__ == "__main__":
    main()
