#!/usr/bin/env python3
"""PreToolUse hook: force GNU Radio / SDR work through the MCP servers.

Blocks (exit code 2, reason on stderr, logged to runtime/logs/hook_denials.jsonl):
  Bash
    - direct GNU Radio / SDR tooling: grcc, gnuradio-companion, hackrf_*, osmocom_*,
      uhd_*, SoapySDRUtil, rtl_*, rx_sdr/tx_sdr
    - inline Python importing gnuradio / osmosdr / SoapySDR
    - running a .py file that imports gnuradio / osmosdr / SoapySDR
    - the human-only approval CLI (approve_tx) and anything touching runtime/approvals
    - modifying config/tx_policy.yaml or the audit logs
  Write / Edit / MultiEdit / NotebookEdit
    - runtime/approvals/*, config/tx_policy.yaml, runtime/logs/*
Allowed tooling: radiomaster_gr/scripts/{selftest,verify_mcp_usage}.py.
"""
from __future__ import annotations

import json
import re
import shlex
import sys
import time
from pathlib import Path

HOME = Path(__file__).resolve().parents[1]
LOG = HOME / "runtime" / "logs" / "hook_denials.jsonl"

MCP_HINT = ("Use the MCP servers instead: gr_design (flowgraphs, simulation, analysis) or "
            "sdr_gateway (devices, RX capture, TX). See .claude/skills/gnuradio-mcp/SKILL.md.")

DIRECT_TOOLS = re.compile(
    r"(?:^|[\s;&|()`/])(grcc|gnuradio-companion|hackrf_[a-z_]+|osmocom_[a-z_]+|uhd_[a-z_]+|"
    r"SoapySDRUtil|rtl_[a-z_]+|rx_sdr|tx_sdr|gr_filter_design|gr_modtool)(?=$|[\s;&|)`])")
INLINE_GR = re.compile(r"(import\s+(gnuradio|osmosdr|SoapySDR)|from\s+(gnuradio|osmosdr|SoapySDR)\b)")
ALLOWED_SCRIPTS = re.compile(r"radiomaster_gr/scripts/(selftest|verify_mcp_usage)\.py")
PROTECTED_WRITE = ("radiomaster_gr/runtime/approvals", "radiomaster_gr/config/tx_policy.yaml",
                   "radiomaster_gr/runtime/logs")
MUTATING = re.compile(r"(>|\btee\b|\bsed\s+-i|\bmv\b|\bcp\b|\brm\b|\btruncate\b|\bchmod\b|"
                      r"\bpython3?\b|\bperl\b|\bdd\b|\bln\b)")


def deny(reason: str, data: dict) -> None:
    try:
        if data.get("_selftest"):
            raise RuntimeError("selftest: do not log")
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(LOG, "a") as f:
            f.write(json.dumps({"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "tool": data.get("tool_name"),
                                "input": data.get("tool_input"), "reason": reason}, default=str) + "\n")
    except Exception:
        pass
    print(f"BLOCKED by RadioMaster-GR guard: {reason}", file=sys.stderr)
    sys.exit(2)


def py_files_importing_gr(cmd: str, cwd: str) -> list[str]:
    hits = []
    try:
        toks = shlex.split(cmd, posix=True)
    except ValueError:
        toks = cmd.split()
    for t in toks:
        if t.endswith(".py"):
            p = Path(t)
            if not p.is_absolute():
                p = Path(cwd) / p
            try:
                if p.is_file() and INLINE_GR.search(p.read_text(errors="replace")):
                    hits.append(t)
            except Exception:
                pass
    return hits


def check_bash(data: dict) -> None:
    cmd = data.get("tool_input", {}).get("command", "")
    cwd = data.get("cwd") or "."
    if "approve_tx" in cmd or "runtime/approvals" in cmd:
        deny("TX approval is human-only. Ask the operator to run approve_tx themselves "
             "(they type `! radiomaster_gr/scripts/approve_tx.py <tx_id> --confirm`).", data)
    if ("tx_policy.yaml" in cmd or "runtime/logs" in cmd) and MUTATING.search(cmd):
        deny("config/tx_policy.yaml and the audit logs can only be changed by the human.", data)
    if ALLOWED_SCRIPTS.search(cmd) and not DIRECT_TOOLS.search(cmd):
        return
    m = DIRECT_TOOLS.search(cmd)
    if m:
        deny(f"direct use of '{m.group(1)}' bypasses the MCP layer. {MCP_HINT}", data)
    if INLINE_GR.search(cmd):
        deny(f"inline Python importing GNU Radio/SDR modules bypasses the MCP layer. {MCP_HINT}", data)
    hits = py_files_importing_gr(cmd, cwd)
    if hits:
        deny(f"running {hits} (imports GNU Radio/SDR modules) bypasses the MCP layer. "
             f"Build it as a flowgraph with gr_design.create_flowgraph / import_grc. {MCP_HINT}", data)


def check_write(data: dict) -> None:
    ti = data.get("tool_input", {})
    fp = str(ti.get("file_path") or ti.get("notebook_path") or "")
    try:
        fp = str(Path(fp).resolve())
    except Exception:
        pass
    if any(p in fp for p in PROTECTED_WRITE):
        deny(f"{fp} is human-controlled (TX policy, approvals, audit logs).", data)


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    tool = data.get("tool_name", "")
    if tool == "Bash":
        check_bash(data)
    elif tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        check_write(data)
    sys.exit(0)


if __name__ == "__main__":
    main()
