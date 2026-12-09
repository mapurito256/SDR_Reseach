<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: 00_sdr_sensor_design — Project Design Document
documento_madre: ../00_sdr_sensor_design.md
seccion: 5 de 11  |  anterior: 00-04_phase0_requirements_measurand_calibration.md  |  siguiente: 00-06_phase2_dsp_pipeline_and_validation.md
origen: "00_sdr_sensor_design(1).md", líneas 401-462 (corte literal, sin cambios)
autoridad: AUTORITATIVO (dueño): definiciones de las salidas admitidas P_c y s_c, plan de captura, estimadores, detector de ocupación, modelo de calibración, regla de liberación y Regulatory Source List.
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Phase 1 – Sensor Build (HackRF One + GNU Radio)

#### Flowgraph

A capture-based flowgraph acquires a validated instantaneous bandwidth per capture; channel selection, filtering, and power integration happen in the DSP stage (Phase 2). The sample rate is a declared deployment parameter and shall be validated for sustained operation on the actual SDR/host configuration, including acceptable sample-loss and host-buffer-overrun performance. The flowgraph figure shows the block topology. Table 1.8 gives the current baseline and a non-normative 20 MS/s coverage example.

> **Flowgraph figure.** The source file references `Figures/Phase1.tex`, which was not included in the upload.

| **Parameter** | **Value** | **Note** |
|:----------------|:-------------------------------------------|:-----------------------------------------------------------------------------|
| Sample rate | Validated deployment value | 20 MS/s is a candidate hardware setting, not a guaranteed sustained baseline |
| Capture centres | Derived from validated usable span | 93/103 MHz example must also satisfy the capture-plan rules below |
| Baseband filter | Consistent with validated sample rate/span | Must preserve required FM analysis region |
| LNA gain | 16 dB starting point | Fixed, site-tunable, explicitly logged |
| VGA gain | 20 dB starting point | Fixed, site-tunable, explicitly logged |
| RF amp | Off (0 dB) starting point | Enable only after overload/linearity validation |

HackRF source parameters (Phase 1).

The number of captures and their centre frequencies shall be derived from the validated usable span while covering 87.5–108 MHz with the required margin. If sustained 20 MS/s operation is demonstrated, the 93/103 MHz two-capture arrangement remains a permitted reference implementation only if it also satisfies the capture-plan rules below; otherwise additional captures may be used.

#### Capture-plan rules

The admitted outputs are produced from these wideband captures; the offset-tuned single-target acquisition of `zX` is the reference for the candidate carrier-frequency procedure only. The validated usable span of capture $j$ is the range of offsets $[-a_j,+b_j]$ about $f_{\text{LO},j}$ stated in the active calibration record, and its served span is the corresponding frequency range. Each capture $j$ has a DC guard of declared width $W_{\text{DC}}$ centred at its LO frequency $f_{\text{LO},j}$, and an I/Q image map $f \mapsto 2f_{\text{LO},j}-f$. A channel is *served* by capture $j$ only when its allocation $f_c\pm100\,\mathrm{kHz}$ lies inside the validated usable span and does not intersect the DC guard, and the image of the allocation, $2f_{\text{LO},j}-f_c\pm100\,\mathrm{kHz}$, also lies inside the validated usable span; serving is a property of the capture plan and does not depend on the signals present. The plan assigns each channel of FRQ-001 to exactly one capture that serves it, the *home capture* of the channel; the channel is evaluated, and enters the vacant set, in that capture only. *Image contamination* of channel $c$ in its home capture $j$ means that the expected image residual $P_{\text{img},c}=P_{c'}-\mathrm{IRR}_j(f_{c'}-f_{\text{LO},j})$, from the spectral content at the image location $f_{c'}=2f_{\text{LO},j}-f_c$, whether or not it lies in a channel of FRQ-001 (its estimate $P_{c'}$ is the uncorrected band power over $B_c$ centred at $f_{c'}$ in the spectrum of capture $j$ itself, before any validity gating, plus $C_{\text{cal}}(f_c,g)$ of the home channel, so that no correction is extrapolated outside the calibrated band), exceeds $P_{nf,c}-\Delta_{\text{img}}$; it is a condition of one scan, raised as `IMAGE_SUSPECT`, and not a property of the plan. The test is not evaluated, and `IMAGE_SUSPECT` is not raised, when the capture floor is not established ($|\mathcal{V}_j|<V_{\min}$, which includes an empty set, so that $P_{nf,c}$ is undefined) or `CAL_INVALID` is active; the matrix then gives the power value at least the state `QUALIFIED` through the flag that left the floor unestablished (`zV`), and, when the floor is unestablished, the image term $r_c$ of its uncertainty is still evaluated (not when `CAL_INVALID` is active, the power value being `NOT_EVALUABLE` then). $\mathrm{IRR}_j$ is the image-rejection ratio after I/Q correction, characterized across the usable span for the declared gain state and stored in the calibration record; between characterized offsets the lower of the two neighbouring values is taken; before item DI-02 closes the calibration record declares $\mathrm{IRR}_j$, and a capture for which it declares none serves no channel; `zX` supplies no bound. A channel that the plan assigns to a capture that does not serve it for the reason of the span or of the image is a plan failure, checked at the start of each scan (`CONFIG_INVALID`) and at each activation of a calibration record, and the plan is verified against FRQ-001 (i). A span or image failure is of scan scope, because the plan itself is not valid; a guard failure is a channel condition (`DC_GUARD`).

The capture plan shall serve every channel of FRQ-001 in every full-band scan. A channel that the plan assigns to a capture whose DC guard its allocation intersects (a plan that no longer serves it, for example after $W_{\text{DC}}$ is revised) raises `DC_GUARD` in that capture until the plan assigns it to a capture that serves it. Because the channel allocations are contiguous, any LO frequency inside the band falls within some allocation, so each channel whose allocation contains or abuts an in-band LO must be served by another capture. The 93/103 MHz example would need each capture to serve the channel at the other LO from an offset of more than 10 MHz, beyond the Nyquist edge of a 20 MS/s capture, so it cannot be met; two captures with LOs at 95 and 101 MHz and a usable span of at least 8 MHz on each side of the LO serve every channel; a third capture or shifted centres are then required, and the resulting scan plan is verified against SCN-001. $W_{\text{DC}}$ and $\Delta_{\text{img}}$ (proposed 6 dB) are items DI-01 and DI-02 of the deferred-item register. Until they close, $\Delta_{\text{img}}$ has its proposed value and $W_{\text{DC}}$ the positive value that the capture-plan record declares, which the plan shall declare. The capture-plan record holds the LO frequencies, the assignment of channels to captures, and the values of $W_{\text{DC}}$, $\Delta_{\text{img}}$ and $V_{\min}$ in force.

#### Acquisition and calibration checks

The tests below raise the flags of the Admitted-Output Validity Matrix of `zV`, which holds their names, scopes, classes, clear conditions, and the order in which they are evaluated; this paragraph holds the tests only. For capture $j$, let $a_{\mathrm{pk},j}$ be the largest value of $|I[n]|/128$ and $|Q[n]|/128$ over the retained block and $H_{\mathrm{ADC},j}=-20\log_{10}a_{\mathrm{pk},j}$ dB, with $H_{\mathrm{ADC},j}=+\infty$ when $a_{\mathrm{pk},j}=0$; the value of $H_{\mathrm{ADC},j}$ is retained in the capture metadata.

`ADC_CLIP`. 
Any retained raw sample of the capture equals $127$ or $-128$.

`HEADROOM_LOW`. 
$H_{\mathrm{ADC},j}<6\,\mathrm{dB}$ and `ADC_CLIP` is not raised. The 6 dB value and the occupancy class of this flag are a proposal of the matrix and item DI-12 of the deferred-item register.

`GAIN_STATE_MISSING`. 
The LNA gain, the VGA gain, or the amplifier state of the capture is absent from its record, unknown, or not traceable to it.

`SPECTRUM_INVALID`. 
The averaged periodogram of the capture holds fewer than $M$ complete FFT frames, or a non-finite PSD value in the allocation of a channel assigned to the capture.

`CONFIG_INVALID`. 
Checked at the start of each scan: the sample rate, FFT size, window, or averaging count is not that of the active calibration record; AGC is enabled; or the configuration metadata are incomplete, which includes a capture-plan record that declares no positive value of $W_{\text{DC}}$, an active record that states no averaging count or no usable span, and a channel assigned to a capture that does not serve it for the reason of the span or of the image under the active record. With no active calibration record, the comparison with the record and the plan check are not made and are not counted as failed; the flags that need the record are raised as their triggers state (`CAL_INVALID`, `TEMPLATE_INVALID`), and the other checks of this item are still made.

`CAL_INVALID`. 
The capture has no active valid amplitude correction $C_{\text{cal}}(f,g)$ for its frequencies, gain state, and reference plane, or periodic verification has found that the active correction can no longer be demonstrated, including the lapse of the verification interval (criterion under Power Calibration).

`TEMPLATE_INVALID`. 
The capture has no active valid noise-response template $S_j(k)$ for its sample rate, FFT grid, window, and gain state.

The flags `DC_GUARD` and `IMAGE_SUSPECT` are raised by the capture-plan rules above, and `VACANT_SET_INSUFFICIENT` by the detector (Phase 2). `RX_OVERFLOW` and `FRAME_DROPPED` are raised by the writer rules (Section [sec:writer]). *Limitation.* The tests of this paragraph see the digitized samples only. An overload before the converter, such as compression of the front end by a strong signal inside or outside the band, does not necessarily clip or lower the headroom of the samples, and no flag detects it at run time. The states `VALID` and `QUALIFIED` hold only for input levels within those over which the usable dynamic range was characterized. The overload is bounded by the characterization of the usable dynamic range and compression behavior for the deployed gain configuration (Section [sec:cal]), by the validation of the admitted outputs under the intended signal environment, and by the overload checks of the risk register (Section 1.10); it remains a limitation of the admitted outputs.

#### Bench Bring-up Checklist

1. `hackrf_info` and `hackrf_transfer -r` CLI smoke test (driver and USB integrity).

2. Flowgraph runs 60 s with no receive-overflow (sample-loss) indications reported by the driver stack and no dropped frames detected by the writer.

3. Log, per full-band scan, the receive-overflow count reported by the driver stack and the dropped-frame count detected by the writer (Section [sec:writer]) for watchdog and validity use (Section 1.10).

