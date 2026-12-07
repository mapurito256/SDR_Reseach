#!/usr/bin/env python3
"""UserPromptSubmit hook: when a prompt is about GNU Radio / SDR work, inject a
reminder (stdout becomes context for the model) to use the MCP servers and the
RadioMaster-GR workflow skill."""
import json
import re
import sys

PAT = re.compile(r"gnu ?radio|\bgrc\b|flowgraph|flujograma|\bsdr\b|hackrf|osmosdr|\bi/?q\b|"
                 r"transmit|transmisi|emisi|captur|espectro|spectrum|modula|\bfm\b|radiomaster|"
                 r"se[nñ]al|signal", re.I)

REMINDER = """[RadioMaster-GR] This request involves GNU Radio / SDR work. Mandatory:
- Every GNU Radio operation goes through MCP server `gr_design`; every hardware action through
  `sdr_gateway`; knowledge lookups through `radiowiki`. Never run grcc, flowgraph .py files,
  hackrf_* or Python that imports gnuradio from Bash (a hook blocks it).
- For a full task follow .claude/skills/radiomaster-workflow/SKILL.md (roles rm-planner,
  rm-worker, rm-modulator, rm-emulator, rm-operator, rm-hil-analyst).
- Finish by running `radiomaster_gr/scripts/verify_mcp_usage.py` and report its result."""


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    if PAT.search(data.get("prompt", "")):
        print(REMINDER)


if __name__ == "__main__":
    main()
