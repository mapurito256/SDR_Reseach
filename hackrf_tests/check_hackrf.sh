#!/usr/bin/env bash
# Verifica puerto USB, drivers, librerias y acceso a la HackRF One.
echo "== USB ==";            lsusb | grep -i -E "1d50:6089|hackrf" || echo "HackRF NO detectada en USB"
echo "== hackrf_info ==";    hackrf_info 2>&1 | head -8
echo "== SoapySDR ==";       SoapySDRUtil --find="driver=hackrf" 2>&1 | grep -E "driver|label|Found" 
echo "== GNU Radio + osmosdr + deps (Python del sistema) =="
/usr/bin/python3 - <<'PY' 2>&1 | grep -v -E "Using avx|CPU Features|^$"
from gnuradio import gr; print("gnuradio", gr.version())
import osmosdr, scipy, numpy, pyqtgraph
print("osmosdr OK | scipy", scipy.__version__, "| numpy", numpy.__version__, "| pyqtgraph", pyqtgraph.__version__)
s = osmosdr.source(args="numchan=1 hackrf=0")
print("gains:", s.get_gain_names(), "(RF=amp, IF=LNA, BB=VGA)")
PY
