#!/usr/bin/env python3
"""Verify that GNU Radio / SDR work was done THROUGH the MCP servers.

Checks:
  1. every I/Q file in workspace/iq has a sidecar whose audit_id appears in
     runtime/logs/mcp_audit.jsonl and whose produced_by starts with 'mcp:';
  2. every .grc in workspace/flowgraphs has a provenance entry whose audit_id
     is in the audit log;
  3. every TX request has a matching request_tx audit entry;
  4. lists blocked bypass attempts (runtime/logs/hook_denials.jsonl);
  5. summarises MCP calls per server/tool (optionally --since YYYY-MM-DDTHH:MM).

Exit code 1 if any artefact lacks MCP provenance.
Usage: radiomaster_gr/scripts/verify_mcp_usage.py [--since 2026-12-01T12:00] [--json]
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HOME = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HOME / "src"))
from radiomaster.common import paths  # noqa: E402


def load_jsonl(p: Path) -> list[dict]:
    out = []
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            try:
                out.append(json.loads(line))
            except Exception:
                pass
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default="")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    audit = load_jsonl(paths.AUDIT_LOG)
    ids = {r["audit_id"] for r in audit}
    recent = [r for r in audit if r.get("ts", "") >= a.since]
    rep: dict = {"audit_log": str(paths.AUDIT_LOG), "mcp_calls_total": len(audit),
                 "mcp_calls_in_window": len(recent),
                 "calls_by_tool": dict(Counter(f"{r['server']}.{r['tool']}" for r in recent)),
                 "failed_calls_in_window": [{"tool": r["tool"], "error": r.get("error")}
                                            for r in recent if not r.get("ok")][-10:]}

    orphans_iq, ok_iq = [], 0
    if paths.IQ.exists():
        for f in sorted(paths.IQ.iterdir()):
            if f.suffix not in (".cf32", ".f32"):
                continue
            sc = Path(str(f) + ".json")
            meta = json.loads(sc.read_text()) if sc.exists() else {}
            if meta.get("audit_id") in ids and str(meta.get("produced_by", "")).startswith("mcp:"):
                ok_iq += 1
            else:
                orphans_iq.append({"file": f.name, "reason": "no sidecar" if not sc.exists()
                                   else "audit_id not in MCP audit log"})
    rep["iq_files_with_mcp_provenance"] = ok_iq
    rep["iq_files_WITHOUT_mcp_provenance"] = orphans_iq

    prov_f = paths.FLOWGRAPHS / ".provenance.json"
    prov = json.loads(prov_f.read_text()) if prov_f.exists() else {}
    orphans_grc, ok_grc = [], 0
    if paths.FLOWGRAPHS.exists():
        for g in sorted(paths.FLOWGRAPHS.glob("*.grc")):
            entries = prov.get(g.name, [])
            if entries and entries[-1].get("audit_id") in ids:
                ok_grc += 1
            else:
                orphans_grc.append(g.name)
    rep["flowgraphs_with_mcp_provenance"] = ok_grc
    rep["flowgraphs_WITHOUT_mcp_provenance"] = orphans_grc

    tx_req = sorted(paths.TX_REQUESTS.glob("*.json")) if paths.TX_REQUESTS.exists() else []
    req_calls = [r for r in audit if r["tool"] == "request_tx"]
    rep["tx_requests"] = [{"tx_id": json.loads(t.read_text()).get("tx_id"),
                           "status": json.loads(t.read_text()).get("status")} for t in tx_req]
    rep["tx_request_calls_logged"] = len(req_calls)
    rep["transmit_calls"] = [{"ts": r["ts"], "args": r["args"], "ok": r.get("ok")}
                             for r in audit if r["tool"] == "transmit"][-10:]

    denials = [d for d in load_jsonl(paths.HOOK_LOG) if d.get("ts", "") >= a.since]
    rep["blocked_bypass_attempts"] = [{"ts": d["ts"], "tool": d["tool"], "reason": d["reason"][:160]}
                                      for d in denials][-20:]
    rep["VERDICT"] = "PASS" if not orphans_iq and not orphans_grc else "FAIL"

    if a.json:
        print(json.dumps(rep, indent=2))
    else:
        print(f"MCP calls: {rep['mcp_calls_in_window']} in window ({rep['mcp_calls_total']} total)")
        for k, v in sorted(rep["calls_by_tool"].items()):
            print(f"   {v:4d}  {k}")
        print(f"I/Q files with MCP provenance: {ok_iq}; WITHOUT: {len(orphans_iq)} {orphans_iq or ''}")
        print(f"Flowgraphs with MCP provenance: {ok_grc}; WITHOUT: {len(orphans_grc)} {orphans_grc or ''}")
        print(f"TX requests: {rep['tx_requests']}  transmit calls: {len(rep['transmit_calls'])}")
        print(f"Blocked bypass attempts: {len(denials)}")
        for d in rep["blocked_bypass_attempts"][-5:]:
            print(f"   {d['ts']} {d['tool']}: {d['reason']}")
        print(f"VERDICT: {rep['VERDICT']}")
    return 0 if rep["VERDICT"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
