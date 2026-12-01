#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: HackRF - Transmisor FM estereo 96.1 MHz
# GNU Radio version: 3.10.12.0

from PyQt5 import Qt
from gnuradio import qtgui
from PyQt5 import QtCore
from gnuradio import analog
from gnuradio import blocks
from gnuradio import filter
from gnuradio.filter import firdes
from gnuradio import gr
from gnuradio.fft import window
import sys
import signal
from PyQt5 import Qt
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
import math
import osmosdr
import time
import sip
import threading



class fm_stereo_tx(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "HackRF - Transmisor FM estereo 96.1 MHz", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("HackRF - Transmisor FM estereo 96.1 MHz")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except BaseException as exc:
            print(f"Qt GUI: Could not set Icon: {str(exc)}", file=sys.stderr)
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("gnuradio/flowgraphs", "fm_stereo_tx")

        try:
            geometry = self.settings.value("geometry")
            if geometry:
                self.restoreGeometry(geometry)
        except BaseException as exc:
            print(f"Qt GUI: Could not restore geometry: {str(exc)}", file=sys.stderr)
        self.flowgraph_started = threading.Event()

        ##################################################
        # Variables
        ##################################################
        self.volume = volume = 0.35
        self.txvga = txvga = 20
        self.rf_rate = rf_rate = 9.6e6
        self.mpx_rate = mpx_rate = 384000
        self.freq = freq = 96.1e6
        self.dev_hz = dev_hz = 75e3
        self.audio_rate = audio_rate = 48000
        self.amp = amp = 0

        ##################################################
        # Blocks
        ##################################################

        self._volume_range = qtgui.Range(0, 1, 0.05, 0.35, 200)
        self._volume_win = qtgui.RangeWidget(self._volume_range, self.set_volume, "Volumen", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_grid_layout.addWidget(self._volume_win, 0, 0, 1, 1)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self._txvga_range = qtgui.Range(0, 47, 1, 20, 200)
        self._txvga_win = qtgui.RangeWidget(self._txvga_range, self.set_txvga, "TX VGA (dB)", "counter_slider", int, QtCore.Qt.Horizontal)
        self.top_grid_layout.addWidget(self._txvga_win, 0, 1, 1, 1)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self._amp_range = qtgui.Range(0, 14, 14, 0, 200)
        self._amp_win = qtgui.RangeWidget(self._amp_range, self.set_amp, "Amp RF (dB)", "counter_slider", int, QtCore.Qt.Horizontal)
        self.top_grid_layout.addWidget(self._amp_win, 0, 2, 1, 1)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(2, 3):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.wav_src = blocks.wavfile_source("/home/oscar-gcpds/Documents/SDR_Research/hackrf_tests/audio/naruto_48k_stereo.wav", True)
        self.vol_r = blocks.multiply_const_ff(volume)
        self.vol_l = blocks.multiply_const_ff(volume)
        self.up_rf = filter.rational_resampler_ccc(
                interpolation=25,
                decimation=1,
                taps=firdes.low_pass(25, rf_rate, 130e3, 100e3),
                fractional_bw=0)
        self.up_r = filter.rational_resampler_fff(
                interpolation=8,
                decimation=1,
                taps=firdes.low_pass(8, mpx_rate, 17e3, 14e3),
                fractional_bw=0)
        self.up_l = filter.rational_resampler_fff(
                interpolation=8,
                decimation=1,
                taps=firdes.low_pass(8, mpx_rate, 17e3, 14e3),
                fractional_bw=0)
        self.sum_lr = blocks.add_vff(1)
        self.sub38 = analog.sig_source_f(mpx_rate, analog.GR_SIN_WAVE, 38e3, 1, 0, 0)
        self.rail_r = analog.rail_ff((-0.95), 0.95)
        self.rail_l = analog.rail_ff((-0.95), 0.95)
        self.pre_r = analog.fm_preemph(fs=audio_rate, tau=(75e-6), fh=(-1.0))
        self.pre_l = analog.fm_preemph(fs=audio_rate, tau=(75e-6), fh=(-1.0))
        self.pilot19 = analog.sig_source_f(mpx_rate, analog.GR_SIN_WAVE, 19e3, 0.1, 0, 0)
        self.mpx_view = qtgui.freq_sink_f(
            4096, #size
            window.WIN_HAMMING, #wintype
            0, #fc
            mpx_rate, #bw
            "MPX (banda base)", #name
            1,
            None # parent
        )
        self.mpx_view.set_update_time(0.05)
        self.mpx_view.set_y_axis((-120), 0)
        self.mpx_view.set_y_label('Relative Gain', 'dB')
        self.mpx_view.set_trigger_mode(qtgui.TRIG_MODE_FREE, 0.0, 0, "")
        self.mpx_view.enable_autoscale(False)
        self.mpx_view.enable_grid(True)
        self.mpx_view.set_fft_average(1.0)
        self.mpx_view.enable_axis_labels(True)
        self.mpx_view.enable_control_panel(False)
        self.mpx_view.set_fft_window_normalized(False)


        self.mpx_view.set_plot_pos_half(not True)

        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.mpx_view.set_line_label(i, "Data {0}".format(i))
            else:
                self.mpx_view.set_line_label(i, labels[i])
            self.mpx_view.set_line_width(i, widths[i])
            self.mpx_view.set_line_color(i, colors[i])
            self.mpx_view.set_line_alpha(i, alphas[i])

        self._mpx_view_win = sip.wrapinstance(self.mpx_view.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._mpx_view_win, 1, 0, 1, 3)
        for r in range(1, 2):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 3):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.mpx = blocks.add_vff(1)
        self.k_sum = blocks.multiply_const_ff(0.45)
        self.k_diff = blocks.multiply_const_ff(0.45)
        self.hackrf_sink = osmosdr.sink(
            args="numchan=" + str(1) + " " + "numchan=1 hackrf=0"
        )
        self.hackrf_sink.set_time_unknown_pps(osmosdr.time_spec_t())
        self.hackrf_sink.set_sample_rate(rf_rate)
        self.hackrf_sink.set_center_freq(freq, 0)
        self.hackrf_sink.set_freq_corr(0, 0)
        self.hackrf_sink.set_gain(amp, 0)
        self.hackrf_sink.set_if_gain(txvga, 0)
        self.hackrf_sink.set_bb_gain(0, 0)
        self.hackrf_sink.set_antenna("", 0)
        self.hackrf_sink.set_bandwidth(0, 0)
        self.fm_view = qtgui.freq_sink_c(
            4096, #size
            window.WIN_HAMMING, #wintype
            freq, #fc
            mpx_rate, #bw
            "Senal FM (banda base)", #name
            1,
            None # parent
        )
        self.fm_view.set_update_time(0.05)
        self.fm_view.set_y_axis((-120), 0)
        self.fm_view.set_y_label('Relative Gain', 'dB')
        self.fm_view.set_trigger_mode(qtgui.TRIG_MODE_FREE, 0.0, 0, "")
        self.fm_view.enable_autoscale(False)
        self.fm_view.enable_grid(True)
        self.fm_view.set_fft_average(1.0)
        self.fm_view.enable_axis_labels(True)
        self.fm_view.enable_control_panel(False)
        self.fm_view.set_fft_window_normalized(False)



        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.fm_view.set_line_label(i, "Data {0}".format(i))
            else:
                self.fm_view.set_line_label(i, labels[i])
            self.fm_view.set_line_width(i, widths[i])
            self.fm_view.set_line_color(i, colors[i])
            self.fm_view.set_line_alpha(i, alphas[i])

        self._fm_view_win = sip.wrapinstance(self.fm_view.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._fm_view_win, 2, 0, 1, 3)
        for r in range(2, 3):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 3):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.fm_mod = analog.frequency_modulator_fc((2*math.pi*dev_hz/mpx_rate))
        self.dsb = blocks.multiply_vff(1)
        self.diff_lr = blocks.sub_ff(1)


        ##################################################
        # Connections
        ##################################################
        self.connect((self.diff_lr, 0), (self.k_diff, 0))
        self.connect((self.dsb, 0), (self.mpx, 1))
        self.connect((self.fm_mod, 0), (self.fm_view, 0))
        self.connect((self.fm_mod, 0), (self.up_rf, 0))
        self.connect((self.k_diff, 0), (self.dsb, 0))
        self.connect((self.k_sum, 0), (self.mpx, 0))
        self.connect((self.mpx, 0), (self.fm_mod, 0))
        self.connect((self.mpx, 0), (self.mpx_view, 0))
        self.connect((self.pilot19, 0), (self.mpx, 2))
        self.connect((self.pre_l, 0), (self.rail_l, 0))
        self.connect((self.pre_r, 0), (self.rail_r, 0))
        self.connect((self.rail_l, 0), (self.up_l, 0))
        self.connect((self.rail_r, 0), (self.up_r, 0))
        self.connect((self.sub38, 0), (self.dsb, 1))
        self.connect((self.sum_lr, 0), (self.k_sum, 0))
        self.connect((self.up_l, 0), (self.diff_lr, 0))
        self.connect((self.up_l, 0), (self.sum_lr, 0))
        self.connect((self.up_r, 0), (self.diff_lr, 1))
        self.connect((self.up_r, 0), (self.sum_lr, 1))
        self.connect((self.up_rf, 0), (self.hackrf_sink, 0))
        self.connect((self.vol_l, 0), (self.pre_l, 0))
        self.connect((self.vol_r, 0), (self.pre_r, 0))
        self.connect((self.wav_src, 0), (self.vol_l, 0))
        self.connect((self.wav_src, 1), (self.vol_r, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("gnuradio/flowgraphs", "fm_stereo_tx")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_volume(self):
        return self.volume

    def set_volume(self, volume):
        self.volume = volume
        self.vol_l.set_k(self.volume)
        self.vol_r.set_k(self.volume)

    def get_txvga(self):
        return self.txvga

    def set_txvga(self, txvga):
        self.txvga = txvga
        self.hackrf_sink.set_if_gain(self.txvga, 0)

    def get_rf_rate(self):
        return self.rf_rate

    def set_rf_rate(self, rf_rate):
        self.rf_rate = rf_rate
        self.hackrf_sink.set_sample_rate(self.rf_rate)
        self.up_rf.set_taps(firdes.low_pass(25, self.rf_rate, 130e3, 100e3))

    def get_mpx_rate(self):
        return self.mpx_rate

    def set_mpx_rate(self, mpx_rate):
        self.mpx_rate = mpx_rate
        self.fm_mod.set_sensitivity((2*math.pi*self.dev_hz/self.mpx_rate))
        self.fm_view.set_frequency_range(self.freq, self.mpx_rate)
        self.mpx_view.set_frequency_range(0, self.mpx_rate)
        self.pilot19.set_sampling_freq(self.mpx_rate)
        self.sub38.set_sampling_freq(self.mpx_rate)
        self.up_l.set_taps(firdes.low_pass(8, self.mpx_rate, 17e3, 14e3))
        self.up_r.set_taps(firdes.low_pass(8, self.mpx_rate, 17e3, 14e3))

    def get_freq(self):
        return self.freq

    def set_freq(self, freq):
        self.freq = freq
        self.fm_view.set_frequency_range(self.freq, self.mpx_rate)
        self.hackrf_sink.set_center_freq(self.freq, 0)

    def get_dev_hz(self):
        return self.dev_hz

    def set_dev_hz(self, dev_hz):
        self.dev_hz = dev_hz
        self.fm_mod.set_sensitivity((2*math.pi*self.dev_hz/self.mpx_rate))

    def get_audio_rate(self):
        return self.audio_rate

    def set_audio_rate(self, audio_rate):
        self.audio_rate = audio_rate

    def get_amp(self):
        return self.amp

    def set_amp(self, amp):
        self.amp = amp
        self.hackrf_sink.set_gain(self.amp, 0)




def main(top_block_cls=fm_stereo_tx, options=None):

    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()
    tb.flowgraph_started.set()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
