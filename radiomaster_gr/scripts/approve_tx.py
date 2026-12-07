#!/usr/bin/env python3
"""HUMAN-ONLY: approve a pending TX request of the SDR Gateway.

Usage (typed by the operator in the Claude prompt, or in a terminal):
    ! radiomaster_gr/scripts/approve_tx.py <tx_id>            # show the request
    ! radiomaster_gr/scripts/approve_tx.py <tx_id> --confirm  # approve it (single use)

Agents are blocked from running this script by the PreToolUse hook.
"""
import json
import sys
import time
from pathlib import Path

HOME = Path(__file__).resolve().parents[1]
REQ = HOME / "runtime" / "tx_requests"
APP = HOME / "runtime" / "approvals"


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    tx_id = sys.argv[1]
    f = REQ / f"{tx_id}.json"
    if not f.exists():
        print(f"unknown tx_id {tx_id}")
        return 1
    r = json.loads(f.read_text())
    print(f"TX request {tx_id}  status={r['status']}")
    for k in ("purpose", "iq_path", "center_freq", "sample_rate", "interp", "duration_s",
              "if_gain_db", "rf_amp", "scale", "iq_peak", "device_args"):
        print(f"  {k:12s} {r.get(k)}")
    if r["status"] != "pending_approval":
        print("not approvable (status is not pending_approval)")
        return 1
    if "--confirm" not in sys.argv:
        print("\nre-run with --confirm to approve (single use, expires per policy approval_ttl_s)")
        return 0
    APP.mkdir(parents=True, exist_ok=True)
    (APP / f"{tx_id}.json").write_text(json.dumps(
        {"tx_id": tx_id, "request_hash": r["request_hash"], "approved_at": time.time(),
         "approved_by": "human-cli", "used": False}, indent=2))
    print(f"APPROVED {tx_id}. The Operator agent may now call transmit('{tx_id}').")
    return 0


if __name__ == "__main__":
    sys.exit(main())
