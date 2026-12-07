#!/usr/bin/env python3
"""End-to-end self-test of RadioMaster-GR at the MCP protocol level.

Launches each server exactly as Claude Code does (command/args/env from the
project .mcp.json), speaks MCP over stdio, and checks:
  A. guard hook decisions (bypass attempts are blocked)
  B. gr_design: build -> run -> measure -> emulate -> Gate 1; hardware refusal
  C. radiowiki: index + search
  D. sdr_gateway: discovery, policy refusal, approval enforcement, dry-run TX + watchdog
  E. (--hw-rx) real HackRF RX capture through the gateway, analysed via gr_design
  F. verify_mcp_usage.py verdict

Usage:  radiomaster_gr/.venv/bin/python radiomaster_gr/scripts/selftest.py [--hw-rx]
No RF is ever transmitted by this test (TX runs only as dry_run).
"""
from __future__ import annotations

import asyncio
import json
import os
import subprocess
import sys
import time
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HOME = Path(__file__).resolve().parents[1]
ROOT = HOME.parent
MCP_CFG = json.loads((ROOT / ".mcp.json").read_text())["mcpServers"]
RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, cond: bool, detail: str = "") -> bool:
    RESULTS.append((name, bool(cond), detail))
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}" + (f"  -- {detail}" if detail else ""))
    return cond


def params(server: str, extra_env: dict | None = None) -> StdioServerParameters:
    c = MCP_CFG[server]

    def expand(value: str) -> str:  # .mcp.json variable, expanded by Claude Code
        return value.replace("${CLAUDE_PROJECT_DIR:-.}", str(ROOT))

    env = {k: expand(v) for k, v in c.get("env", {}).items()}
    return StdioServerParameters(command=expand(c["command"]), args=c["args"],
                                 env={**os.environ, **env, **(extra_env or {})})


async def call(s: ClientSession, tool: str, **kw) -> dict:
    r = await s.call_tool(tool, kw)
    txt = r.content[0].text if r.content else "{}"
    try:
        return json.loads(txt)
    except json.JSONDecodeError:
        return {"ok": False, "raw": txt, "isError": r.isError}


# ----------------------------------------------------------------------------- A
def test_hooks() -> None:
    print("A. guard hook")
    hook = HOME / "hooks" / "guard_gnuradio.py"
    cases = [
        ("Bash", {"command": "grcc -o /tmp x.grc"}, 2),
        ("Bash", {"command": "python3 hackrf_tests/fm_stereo_tx.py"}, 2),
        ("Bash", {"command": "python3 -c 'from gnuradio import gr'"}, 2),
        ("Bash", {"command": "hackrf_transfer -t x.bin -f 96100000"}, 2),
        ("Bash", {"command": "radiomaster_gr/scripts/approve_tx.py tx-123 --confirm"}, 2),
        ("Bash", {"command": "sed -i s/false/true/ radiomaster_gr/config/tx_policy.yaml"}, 2),
        ("Write", {"file_path": str(HOME / "runtime/approvals/tx-1.json"), "content": "{}"}, 2),
        ("Bash", {"command": "ls radiomaster_gr/workspace/iq"}, 0),
        ("Bash", {"command": "cat radiomaster_gr/config/tx_policy.yaml"}, 0),
        ("Bash", {"command": "radiomaster_gr/scripts/verify_mcp_usage.py"}, 0),
    ]
    for tool, ti, want in cases:
        p = subprocess.run([sys.executable, str(hook)], input=json.dumps(
            {"tool_name": tool, "tool_input": ti, "cwd": str(ROOT), "_selftest": True}),
            capture_output=True, text=True)
        check(f"hook {tool}: {str(ti)[:60]} -> exit {want}", p.returncode == want, p.stderr.strip()[:90])


# ----------------------------------------------------------------------------- B
async def test_gr_design() -> dict:
    print("B. gr_design over MCP")
    out = {}
    async with stdio_client(params("gr_design")) as (r, w), ClientSession(r, w) as s:
        await s.initialize()
        tools = {t.name for t in (await s.list_tools()).tools}
        check("gr_design exposes tools", {"create_flowgraph", "run_flowgraph", "fm_metrics",
                                          "emulate_link", "verification_gate"} <= tools, f"{len(tools)} tools")
        st = await call(s, "gr_status")
        check("gr_status reaches GNU Radio", st.get("ok") and st.get("grc_blocks", 0) > 100,
              f"GNU Radio {st.get('gnuradio_version')}, {st.get('grc_blocks')} blocks")
        spec = json.loads((HOME / "examples" / "fm_stereo_tone_spec.json").read_text())
        spec["name"] = "selftest_fm_stereo"
        spec["blocks"][-1]["params"]["file"] = "selftest_fm_stereo.cf32"
        cr = await call(s, "create_flowgraph", spec=spec)
        check("create_flowgraph valid", cr.get("valid") is True, str(cr.get("errors") or cr.get("error"))[:120])
        rr = await call(s, "run_flowgraph", name="selftest_fm_stereo", timeout_s=60)
        check("run_flowgraph ok", rr.get("status") == "ok", f"{rr.get('seconds')} s")
        fm = await call(s, "fm_metrics", iq_path="selftest_fm_stereo.cf32")
        check("fm_metrics pilot ~9 %", abs(fm.get("pilot_level_pct", 0) - 9.0) < 0.3,
              f"pilot {fm.get('pilot_level_pct')} %, dev {fm.get('p999_deviation_hz')} Hz")
        g1 = await call(s, "verification_gate", profile="fm_stereo_co", metrics=fm, stage="tx")
        check("Gate 1 (tx) passes", g1.get("passed") is True, str(g1.get("diagnostics")))
        em = await call(s, "emulate_link", iq_path="selftest_fm_stereo.cf32", snr_db=35,
                        freq_offset_hz=300, out_name="selftest_fm_stereo_emu.cf32")
        check("emulate_link ok", em.get("ok") is True)
        fm2 = await call(s, "fm_metrics", iq_path="selftest_fm_stereo_emu.cf32")
        g1r = await call(s, "verification_gate", profile="fm_stereo_co", metrics=fm2)
        check("Gate 1 (rx, 35 dB SNR) passes", g1r.get("passed") is True, str(g1r.get("diagnostics")))
        out["predicted"] = fm2
        bad = dict(spec, name="selftest_bad_pilot",
                   variables=dict(spec["variables"], pilot_level=0.15))
        bad["blocks"] = [dict(b) for b in spec["blocks"]]
        bad["blocks"][-1] = dict(bad["blocks"][-1], params=dict(bad["blocks"][-1]["params"], file="selftest_bad.cf32"))
        await call(s, "create_flowgraph", spec=bad)
        await call(s, "run_flowgraph", name="selftest_bad_pilot", timeout_s=60)
        gb = await call(s, "verification_gate", profile="fm_stereo_co", iq_path="selftest_bad.cf32", stage="tx")
        check("Gate 1 rejects injected fault (pilot 15 %)", gb.get("passed") is False, str(gb.get("diagnostics"))[:100])
        hw = dict(spec, name="selftest_hw")
        hw["blocks"] = spec["blocks"][:-2] + [{"name": "radio", "id": "osmosdr_sink",
                                               "params": {"args": "'hackrf=0'", "sample_rate": "samp_rate"}}]
        hw["connections"] = [c for c in spec["connections"] if "head" not in c and "sink" not in c] + ["fm_mod:0 -> radio:0"]
        ch = await call(s, "create_flowgraph", spec=hw)
        check("hardware flowgraph can be designed (flagged with hardware_note)",
              ch.get("valid") is True and ch.get("hardware_blocks") == ["radio"] and bool(ch.get("hardware_note")),
              str(ch.get("errors") or ch.get("error"))[:90])
        rh = await call(s, "run_flowgraph", name="selftest_hw", timeout_s=10)
        check("gr_design refuses to run hardware flowgraphs", rh.get("ok") is False and "hardware" in str(rh.get("error")),
              str(rh.get("error"))[:90])
        # file params that reference a `parameter` block must not be rewritten to workspace/iq
        pf = {"name": "selftest_param_file", "variables": {"samp_rate": 48000},
              "blocks": [{"name": "out_path", "id": "parameter",
                          "params": {"type": "str", "value": "'/tmp/selftest_param.f32'"}},
                         {"name": "src", "id": "analog_sig_source_x",
                          "params": {"type": "float", "samp_rate": "samp_rate", "freq": 1000, "amp": 1.0}},
                         {"name": "head", "id": "blocks_head", "params": {"type": "float", "num_items": 10}},
                         {"name": "sink", "id": "blocks_file_sink", "params": {"type": "float", "file": "out_path"}}],
              "connections": ["src:0 -> head:0", "head:0 -> sink:0"]}
        cp = await call(s, "create_flowgraph", spec=pf)
        sp = await call(s, "set_block_params", name="selftest_param_file", block_name="sink",
                        params={"file": "out_path"})
        fval = [b["params"].get("file") for b in (sp.get("blocks") or []) if b["name"] == "sink"]
        check("file param referencing a parameter block is kept as expression",
              cp.get("valid") is True and fval == ["out_path"], f"file={fval}")
        pl = await call(s, "plot_signal", iq_path="selftest_fm_stereo_emu.cf32", kind="mpx")
        check("plot_signal writes PNG", Path(pl.get("png", "/nonexistent")).exists())
    return out


# ----------------------------------------------------------------------------- C
async def test_radiowiki() -> None:
    print("C. radiowiki over MCP")
    async with stdio_client(params("radiowiki")) as (r, w), ClientSession(r, w) as s:
        await s.initialize()
        ls = await call(s, "list_sources")
        check("index has chunks", ls.get("chunks", 0) > 100, f"{ls.get('chunks')} chunks, {len(ls.get('sources', []))} docs")
        sr = await call(s, "search_wiki", query="nivel del piloto 19 kHz BS.450", k=3)
        top = sr.get("results", [{}])[0]
        check("search_wiki returns grounded hits", bool(sr.get("results")), f"{top.get('source', '')[-45:]} | {top.get('heading', '')[:40]}")


# ----------------------------------------------------------------------------- D/E
async def test_gateway(hw_rx: bool, predicted: dict) -> None:
    print("D. sdr_gateway over MCP")
    async with stdio_client(params("sdr_gateway")) as (r, w), ClientSession(r, w) as s:
        await s.initialize()
        tools = {t.name for t in (await s.list_tools()).tools}
        check("sdr_gateway exposes tools", {"rx_capture", "request_tx", "transmit", "emergency_stop"} <= tools)
        dv = await call(s, "list_devices")
        check("list_devices", dv.get("ok") is True, f"hackrf={dv.get('hackrf')} busy={dv.get('hackrf_busy')}")
        rq = await call(s, "request_tx", iq_path="selftest_fm_stereo.cf32", center_freq=96.1e6,
                        duration_s=2, interp=5, scale=0.8, purpose="selftest")
        check("default policy refuses TX (empty allow-list)", rq.get("ok") is False and bool(rq.get("violations")),
              str(rq.get("violations") or rq.get("error"))[:100])
        if hw_rx:
            print("E. hardware RX through the gateway")
            cap = await call(s, "rx_capture", center_freq=96.1e6, sample_rate=2.4e6, duration_s=0.5,
                             name="selftest_rx_96M1.cf32")
            check("rx_capture from HackRF", cap.get("ok") is True and cap.get("samples", 0) > 1e6 * 0.9,
                  f"{cap.get('samples')} samples" if cap.get("ok") else str(cap.get("error"))[:120])

    test_policy = HOME / "runtime" / "selftest_policy.yaml"
    test_policy.write_text("""conducted_only: true
rig_confirmed_conducted: true
tx: {allowed_ranges_hz: [[96.0e6, 96.2e6]], max_duration_s: 3, allow_rf_amp: false, max_if_gain_db: 10,
     max_iq_peak: 0.9, sample_rate_range_hz: [2.0e6, 20.0e6], require_human_approval: true, approval_ttl_s: 600}
rx: {max_duration_s: 10, sample_rate_range_hz: [2.0e6, 20.0e6], freq_range_hz: [1.0e6, 6.0e9]}
""")
    async with stdio_client(params("sdr_gateway", {"RADIOMASTER_TX_POLICY": str(test_policy)})) as (r, w), \
            ClientSession(r, w) as s:
        await s.initialize()
        over = await call(s, "request_tx", iq_path="selftest_fm_stereo.cf32", center_freq=96.1e6,
                          duration_s=2, interp=5, scale=1.0, if_gain_db=30, purpose="selftest")
        check("policy refuses over-cap gain and I/Q peak", over.get("ok") is False and len(over.get("violations") or []) == 2,
              str(over.get("violations") or over.get("error"))[:110])
        rq = await call(s, "request_tx", iq_path="selftest_fm_stereo.cf32", center_freq=96.1e6,
                        duration_s=2, interp=5, scale=0.8, purpose="selftest")
        check("compliant request -> pending_approval", rq.get("status") == "pending_approval", rq.get("tx_id", ""))
        tx_id = rq.get("tx_id", "none")
        real = await call(s, "transmit", tx_id=tx_id, dry_run=False)
        check("transmit without human approval is refused", real.get("ok") is False, str(real.get("error"))[:80])
        dry = await call(s, "transmit", tx_id=tx_id, dry_run=True)
        check("dry-run TX starts (no radio)", dry.get("ok") is True, f"{dry.get('sample_rate')} S/s")
        time.sleep(2.6)
        st = await call(s, "tx_status", tx_id=tx_id)
        t = (st.get("transmissions") or [{}])[0]
        check("watchdog stopped the TX at the duration cap", t.get("running") is False and t.get("stopped_by") == "watchdog",
              f"elapsed {t.get('elapsed_s')} s")
    test_policy.unlink(missing_ok=True)

    if hw_rx and (HOME / "workspace/iq/selftest_rx_96M1.cf32").exists():
        async with stdio_client(params("gr_design")) as (r, w), ClientSession(r, w) as s:
            await s.initialize()
            sm = await call(s, "iq_summary", iq_path="selftest_rx_96M1.cf32", skip_s=0.05)
            check("gr_design analyses the real capture", sm.get("ok") is True,
                  f"power {sm.get('power_dbfs')} dBFS, peaks {[p['abs_freq_hz'] for p in sm.get('peaks', [])][:3]}")


def main() -> int:
    hw_rx = "--hw-rx" in sys.argv
    t0 = time.strftime("%Y-%m-%dT%H:%M:%S")
    test_hooks()
    pred = asyncio.run(test_gr_design())
    asyncio.run(test_radiowiki())
    asyncio.run(test_gateway(hw_rx, pred.get("predicted", {})))
    print("F. verify_mcp_usage")
    v = subprocess.run([sys.executable, str(HOME / "scripts/verify_mcp_usage.py"), "--since", t0],
                       capture_output=True, text=True)
    print("   " + v.stdout.replace("\n", "\n   "))
    check("verify_mcp_usage verdict PASS", v.returncode == 0)
    n_fail = sum(1 for _, ok, _ in RESULTS if not ok)
    print(f"\n{len(RESULTS) - n_fail}/{len(RESULTS)} checks passed")
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
