#!/usr/bin/env bash
# Install / repair the RadioMaster-GR local environment (no containers).
# Run it from a normal terminal (or `! radiomaster_gr/scripts/setup.sh` in Claude).
set -euo pipefail
HOME_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$HOME_DIR"
python3 -m venv --system-site-packages .venv
.venv/bin/pip install -q -r requirements.txt
PYTHONPATH=src .venv/bin/python -c "import mcp, numpy, scipy, yaml; from gnuradio import gr; import osmosdr; print('deps ok, GNU Radio', gr.version())" 2>&1 | grep -v -E "avx|CPU F"
mkdir -p workspace runtime
PYTHONPATH=src .venv/bin/python -m radiomaster.radiowiki.index | tail -3
echo "Now run: .venv/bin/python scripts/selftest.py   (add --hw-rx to test the HackRF receive path)"
