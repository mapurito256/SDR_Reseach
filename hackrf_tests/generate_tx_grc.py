#!/usr/bin/env /usr/bin/python3
"""
Genera por codigo (API Platform de GNU Radio Companion) el flowgraph
`fm_stereo_tx.grc`: transmisor FM estereo con HackRF, equivalente a fm_stereo_tx.py.

Uso:  /usr/bin/python3 generate_tx_grc.py [--open]
"""
import argparse
import os
import subprocess

import gnuradio
from gnuradio.grc.core.platform import Platform

import fm_stereo_tx as T

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "fm_stereo_tx.grc")


def build():
    wav = T.ensure_wav()
    platform = Platform(version=gnuradio.gr.version(), version_parts=(3, 10, 12),
                        prefs=gnuradio.gr.prefs())
    platform.build_library()
    fg = platform.make_flow_graph()
    blocks = {}

    def add(inst, block_id, x, y, **params):
        b = fg.new_block(block_id)
        b.params["id"].set_value(inst)
        for k, v in params.items():
            b.params[k].set_value(v)
        b.states["coordinate"] = (x, y)
        blocks[inst] = b
        return b

    opt = fg.new_block("options")
    for k, v in dict(id="fm_stereo_tx", title="HackRF - Transmisor FM estereo 96.1 MHz",
                     generate_options="qt_gui", run_options="prompt",
                     output_language="python").items():
        opt.params[k].set_value(v)
    opt.states["coordinate"] = (8, 8)

    # ---------------- variables y controles ----------------
    add("imp_math", "import", 190, 12, imports="import math")
    add("audio_rate", "variable", 340, 12, value="48000")
    add("mpx_rate", "variable", 340, 76, value="384000")
    add("rf_rate", "variable", 340, 140, value="9.6e6")
    add("dev_hz", "variable", 340, 204, value="75e3")
    add("freq", "variable", 340, 268, value="96.1e6")
    add("volume", "variable_qtgui_range", 8, 76, label="Volumen", value="0.35", start="0",
        stop="1", step="0.05", rangeType="float", widget="counter_slider", gui_hint="0,0,1,1")
    add("txvga", "variable_qtgui_range", 8, 196, label="TX VGA (dB)", value="20", start="0",
        stop="47", step="1", rangeType="int", widget="counter_slider", gui_hint="0,1,1,1")
    add("amp", "variable_qtgui_range", 8, 316, label="Amp RF (dB)", value="0", start="0",
        stop="14", step="14", rangeType="int", widget="counter_slider", gui_hint="0,2,1,1")

    # ---------------- audio: L/R ----------------
    add("wav_src", "blocks_wavfile_source", 8, 440, file='"%s"' % wav, repeat="True", nchan="2")
    for i, ch in enumerate(("l", "r")):
        y = 400 + i * 200
        add(f"vol_{ch}", "blocks_multiply_const_vxx", 260, y, type="float", const="volume", vlen="1")
        add(f"pre_{ch}", "analog_fm_preemph", 440, y, samp_rate="audio_rate", tau="75e-6", fh="-1.0")
        add(f"rail_{ch}", "analog_rail_ff", 640, y, lo="-0.95", hi="0.95")
        add(f"up_{ch}", "rational_resampler_xxx", 820, y, type="fff", interp="8", decim="1",
            taps="firdes.low_pass(8, mpx_rate, 17e3, 14e3)", fbw="0")

    # ---------------- multiplex estereo ----------------
    add("sum_lr", "blocks_add_xx", 1060, 380, type="float", num_inputs="2", vlen="1")
    add("diff_lr", "blocks_sub_xx", 1060, 500, type="float", num_inputs="2", vlen="1")
    add("k_sum", "blocks_multiply_const_vxx", 1220, 380, type="float", const="0.45", vlen="1")
    add("k_diff", "blocks_multiply_const_vxx", 1220, 500, type="float", const="0.45", vlen="1")
    add("sub38", "analog_sig_source_x", 1060, 660, type="float", samp_rate="mpx_rate",
        waveform="analog.GR_SIN_WAVE", freq="38e3", amp="1", offset="0", phase="0")
    add("pilot19", "analog_sig_source_x", 1400, 740, type="float", samp_rate="mpx_rate",
        waveform="analog.GR_SIN_WAVE", freq="19e3", amp="0.1", offset="0", phase="0")
    add("dsb", "blocks_multiply_xx", 1400, 560, type="float", num_inputs="2", vlen="1")
    add("mpx", "blocks_add_xx", 1580, 500, type="float", num_inputs="3", vlen="1")

    # ---------------- modulador FM + RF ----------------
    add("fm_mod", "analog_frequency_modulator_fc", 1760, 500,
        sensitivity="2*math.pi*dev_hz/mpx_rate")
    add("up_rf", "rational_resampler_xxx", 1960, 500, type="ccc", interp="25", decim="1",
        taps="firdes.low_pass(25, rf_rate, 130e3, 100e3)", fbw="0")
    add("hackrf_sink", "osmosdr_sink", 2180, 480, type="fc32", args='"numchan=1 hackrf=0"',
        nchan="1", sample_rate="rf_rate", freq0="freq", corr0="0", gain0="amp",
        if_gain0="txvga", bb_gain0="0", bw0="0", ant0='""')

    # ---------------- monitores de espectro ----------------
    add("mpx_view", "qtgui_freq_sink_x", 1760, 180, type="float", name='"MPX (banda base)"',
        fftsize="4096", wintype="window.WIN_HAMMING", fc="0", bw="mpx_rate", average="0.3",
        autoscale="False", ymin="-120", ymax="0", update_time="0.05", grid="True",
        gui_hint="1,0,1,3")
    add("fm_view", "qtgui_freq_sink_x", 1960, 180, type="complex", name='"Senal FM (banda base)"',
        fftsize="4096", wintype="window.WIN_HAMMING", fc="freq", bw="mpx_rate", average="0.3",
        autoscale="False", ymin="-120", ymax="0", update_time="0.05", grid="True",
        gui_hint="2,0,1,3")

    fg.rewrite()   # crea los puertos de los bloques con num_inputs variable

    def con(a, ai, b, bi):
        src = [q for q in blocks[a].sources if q.domain == "stream"][ai]   # ignora puertos de mensajes
        dst = [q for q in blocks[b].sinks if q.domain == "stream"][bi]
        fg.connect(src, dst)

    for i, ch in enumerate(("l", "r")):
        con("wav_src", i, f"vol_{ch}", 0)
        con(f"vol_{ch}", 0, f"pre_{ch}", 0)
        con(f"pre_{ch}", 0, f"rail_{ch}", 0)
        con(f"rail_{ch}", 0, f"up_{ch}", 0)
        con(f"up_{ch}", 0, "sum_lr", i)
        con(f"up_{ch}", 0, "diff_lr", i)
    con("sum_lr", 0, "k_sum", 0)
    con("diff_lr", 0, "k_diff", 0)
    con("k_diff", 0, "dsb", 0)
    con("sub38", 0, "dsb", 1)
    con("k_sum", 0, "mpx", 0)
    con("dsb", 0, "mpx", 1)
    con("pilot19", 0, "mpx", 2)
    con("mpx", 0, "fm_mod", 0)
    con("mpx", 0, "mpx_view", 0)
    con("fm_mod", 0, "fm_view", 0)
    con("fm_mod", 0, "up_rf", 0)
    con("up_rf", 0, "hackrf_sink", 0)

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
