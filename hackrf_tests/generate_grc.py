#!/usr/bin/env /usr/bin/python3
"""
Genera por codigo (API del Platform de GNU Radio Companion) el flowgraph
`fm_psd_hackrf.grc`, equivalente al monitor FM de fm_psd_realtime.py:

  HackRF (osmosdr source, fs=20 MHz, fc=98 MHz)
    -> Embedded Python Block (correccion IQ opcional: DC + desbalance I/Q)
    -> QT GUI Frequency Sink (Hamming 4096, promedio)

Ganancias (amp/LNA/VGA) y correccion IQ quedan como controles en la interfaz.
Uso:  /usr/bin/python3 generate_grc.py [--open]
"""
import argparse
import os
import subprocess

import gnuradio
from gnuradio.grc.core.platform import Platform

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fm_psd_hackrf.grc")

EPY_SOURCE = '''"""Correccion IQ opcional: quita DC y corrige desbalance de ganancia/fase I/Q.
Estimadores recursivos (constante de tiempo tau muestras). Con iq_correct=False pasa directo."""
import numpy as np
from gnuradio import gr


class blk(gr.sync_block):
    def __init__(self, iq_correct=False, tau=1.0e6):
        gr.sync_block.__init__(self, name="Correccion IQ",
                               in_sig=[np.complex64], out_sig=[np.complex64])
        self.iq_correct = bool(iq_correct)
        self.tau = float(tau)
        self.dc = 0j
        self.pii = self.pqq = 1.0
        self.piq = 0.0
        self.primed = False

    def work(self, input_items, output_items):
        x = input_items[0]
        y = output_items[0]
        if not self.iq_correct:
            y[:] = x
            self.primed = False
            return len(y)
        a = 1.0 - np.exp(-len(x) / self.tau)
        m = np.mean(x)
        self.dc = m if not self.primed else self.dc + a * (m - self.dc)
        z = x - self.dc
        i, q = z.real, z.imag
        pii, pqq, piq = np.mean(i * i), np.mean(q * q), np.mean(i * q)
        if not self.primed:
            self.pii, self.pqq, self.piq = pii, pqq, piq
            self.primed = True
        else:
            self.pii += a * (pii - self.pii)
            self.pqq += a * (pqq - self.pqq)
            self.piq += a * (piq - self.piq)
        k = self.piq / max(self.pii, 1e-20)
        qo = q - k * i
        pqo = max(self.pqq - self.piq ** 2 / max(self.pii, 1e-20), 1e-20)
        qo = qo * np.sqrt(self.pii / pqo)
        y[:] = (i + 1j * qo).astype(np.complex64)
        return len(y)
'''


def build():
    platform = Platform(version=gnuradio.gr.version(), version_parts=(3, 10, 12),
                        prefs=gnuradio.gr.prefs())
    platform.build_library()
    fg = platform.make_flow_graph()

    def add(block_id, x, y, **params):
        b = fg.new_block(block_id)
        for k, v in params.items():
            b.params[k].set_value(v)
        b.states["coordinate"] = (x, y)
        return b

    opt = fg.new_block("options")
    for k, v in dict(id="fm_psd_hackrf", title="HackRF - PSD FM 88-108 MHz",
                     author="", generate_options="qt_gui", run_options="prompt",
                     output_language="python").items():
        opt.params[k].set_value(v)

    # --- variables y controles ---
    add("variable", 190, 12, id="samp_rate", value="20e6")
    add("variable", 330, 12, id="center_freq", value="98e6")
    add("variable_qtgui_range", 190, 90, id="amp_gain", label="Amp RF (dB)", value="0",
        start="0", stop="14", step="14", rangeType="int", widget="counter_slider",
        gui_hint="0,0,1,1")
    add("variable_qtgui_range", 190, 190, id="lna_gain", label="LNA / IF (dB)", value="0",
        start="0", stop="40", step="8", rangeType="int", widget="counter_slider",
        gui_hint="0,1,1,1")
    add("variable_qtgui_range", 190, 290, id="vga_gain", label="VGA / BB (dB)", value="0",
        start="0", stop="62", step="2", rangeType="int", widget="counter_slider",
        gui_hint="0,2,1,1")
    add("variable_qtgui_check_box", 190, 390, id="iq_on", label="Correccion IQ",
        type="bool", value="False", true="True", false="False", gui_hint="0,3,1,1")

    # --- bloques de senal ---
    src = add("osmosdr_source", 520, 150, id="hackrf_source", type="fc32", args='"numchan=1 hackrf=0"',
              nchan="1", sample_rate="samp_rate", freq0="center_freq", corr0="0",
              dc_offset_mode0="0", iq_balance_mode0="0", gain_mode0="False",
              gain0="amp_gain", if_gain0="lna_gain", bb_gain0="vga_gain",
              bw0="samp_rate", ant0='""')
    epy = add("epy_block", 800, 170, id="iq_correction", _source_code=EPY_SOURCE)
    fg.rewrite()                      # la API extrae los parametros del bloque epy
    epy.params["iq_correct"].set_value("iq_on")
    epy.params["tau"].set_value("1e6")
    sink = add("qtgui_freq_sink_x", 1060, 120, id="psd_sink", type="complex", name='"PSD FM 88-108 MHz"',
               fftsize="4096", wintype="window.WIN_HAMMING", fc="center_freq",
               bw="samp_rate", average="0.5", autoscale="False", ymin="-140", ymax="-20",
               update_time="0.05", grid="True", gui_hint="1,0,1,4")

    fg.connect(src.sources[0], epy.sinks[0])
    fg.connect(epy.sources[0], sink.sinks[0])
    fg.rewrite()
    fg.validate()
    return platform, fg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--open", action="store_true", help="abrir en GNU Radio Companion")
    args = ap.parse_args()
    platform, fg = build()
    if not fg.is_valid():
        for e in fg.get_error_messages():
            print("ERROR GRC:", e)
        raise SystemExit(1)
    platform.save_flow_graph(OUT, fg)
    print("Generado:", OUT)
    if args.open:
        subprocess.Popen(["gnuradio-companion", OUT], start_new_session=True,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("Abriendo gnuradio-companion...")


if __name__ == "__main__":
    main()
