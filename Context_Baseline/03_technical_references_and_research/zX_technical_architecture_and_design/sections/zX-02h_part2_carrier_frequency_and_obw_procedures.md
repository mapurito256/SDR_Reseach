<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 10 de 19  |  anterior: zX-02g_part2_periodic_verification_revalidation.md  |  siguiente: zX-03a_part3_classification_mqr_mcc_contracts.md
origen: "Technical architecture and design.md", líneas 1994-2574 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

#### Reference Carrier-Frequency Estimation Procedure

The processing pipeline is specified for estimating the carrier centre frequency of an FM broadcast signal from complex baseband samples acquired with a HackRF One software-defined radio receiver. The implementation is organised as six sequential stages. The pipeline is explicitly designed to retain intermediate quantities so that spectral estimates, candidate selection, carrier estimates, and confidence scores remain auditable and can be reinterpreted if calibration metadata are updated.

- **Stage 1: Acquisition Configuration.** The acquisition stage constructs a validated hardware configuration for one HackRF capture session. In the notebook implementation, the receiver is configured with

$$
f_{\mathrm{LO}} = f_{\mathrm{target}} + f_{\mathrm{off}},
      \qquad
      f_{\mathrm{off}} = \frac{f_s}{4},
$$

so the observed FM channel is offset from the DC bin by one quarter of the sample rate. The configuration validator additionally requires

$$
|f_{\mathrm{off}}| \ge 300\,\text{kHz},
      \qquad
      |f_{\mathrm{off}}| + 150\,\text{kHz} < \frac{f_s}{2},
$$

so that the target FM allocation remains well separated from the DC region and inside the usable complex baseband span.

  The user-facing HackRF receive controls are:

  - RF amplifier state `amp_enable` (internal $+14$ dB front-end amplifier),

  - IF gain `if_gain_db` in 8 dB steps over $0$ to $40$ dB,

  - baseband gain `baseband_gain_db` in 2 dB steps over $0$ to $62$ dB.

  For compatibility with older naming, legacy fields `lna_gain_db` and `vga_gain_db` are accepted and mapped to IF gain and baseband gain respectively. The configuration records

$$
f_{\mathrm{target}},\quad f_{\mathrm{off}},\quad f_{\mathrm{LO}},\quad f_s,
$$

together with the individual gain settings and the total receiver gain

$$
G_{\mathrm{RX}} = G_{\mathrm{IF}} + G_{\mathrm{BB}}
      + \begin{cases}
          14\,\text{dB}, & \text{if RF amp is enabled},\\
          0, & \text{otherwise}.
      \end{cases}
$$

A warning is emitted when the total gain exceeds a warning level $G_{\mathrm{warn}}$, declared with the configuration; the notebook default of $32$ dB is unverified (UNV-1). The warning is informational and does not change an admitted output. For the starting gains of `00_sdr_sensor_design` (amplifier off, LNA $16$ dB, VGA $20$ dB) the total is $36$ dB, so a level below $36$ dB raises the warning on every capture of that baseline and carries no information; $G_{\mathrm{warn}}$ shall be declared at or above the total of the configuration in use. Clipping prevention is not enforced analytically at this stage.

  During capture, the HackRF is configured in the sequence sample-rate $\rightarrow$ frequency $\rightarrow$ gain chain. A short tuning settling pause is inserted after setting the LO. Raw interleaved `int8` I/Q data are collected, converted to complex baseband as

$$
x[n] = \frac{I[n] + jQ[n]}{128},
$$

and a warm-up segment of $131{,}072$ complex samples is discarded before the final retained block is formed. Clipping is detected directly from the raw ADC stream of the retained block by checking whether any sample equals $127$ or $-128$, and this boolean clipping outcome is propagated to later stages.

  In addition to hard-clipping detection, Stage 1 shall calculate the minimum retained-block ADC headroom before conversion to complex floating-point samples. Define

$$
a_{\mathrm{pk}}
      =
      \max_n\left\{\frac{|I[n]|}{128},\frac{|Q[n]|}{128}\right\},
$$

and

$$
H_{\mathrm{ADC}}=-20\log_{10}(a_{\mathrm{pk}})\quad\text{dB},
$$

with $H_{\mathrm{ADC}}=+\infty$ when $a_{\mathrm{pk}}=0$. The acquisition stage shall produce two validity fields, of which `HEADROOM_LOW` is defined only when `ADC_CLIP` is not raised:

$$
\texttt{ADC\_CLIP}=\texttt{true}
      \quad\text{if any retained raw sample equals }127\text{ or }-128,
$$

and

$$
\texttt{HEADROOM\_LOW}=\texttt{true}
      \quad\text{if }H_{\mathrm{ADC}}<6~\mathrm{dB}\text{ and }\neg\texttt{ADC\_CLIP}.
$$

Compliance-purpose acquisition validity requires

$$
\neg\texttt{ADC\_CLIP}\;\land\;H_{\mathrm{ADC}}\geq6~\mathrm{dB}.
$$

The measured value of $H_{\mathrm{ADC}}$, not only the Boolean flag, shall be retained in the acquisition metadata. If `HEADROOM_LOW` or `ADC_CLIP` is asserted, any measurand for which receive-chain linearity is a mandatory precondition shall not support a final compliance determination from that acquisition. This gate belongs to the optional future framework; for the admitted outputs, the consequences of `ADC_CLIP` and `HEADROOM_LOW` are those of the Admitted-Output Validity Matrix of `zV`, where the $6$ dB value is a proposal.

- **Stage 2: Preprocessing.** The preprocessing stage operates on the retained complex baseband sequence and performs three sub-stages in fixed order: DC-spike mitigation, I/Q imbalance correction, and relative noise-floor estimation.

  1.  *DC-spike mitigation.* The notebook removes residual DC contamination by processing the signal in non-overlapping FFT blocks of length $N_{\mathrm{DC}}=4096$ by default. For each complete block, the spectrum is FFT-shifted, a symmetric guard region centred on the DC bin is identified, and the guarded samples are replaced by interpolated amplitude and phase derived from the adjacent non-guard context bins. With guard width $N_{\mathrm{guard}}=5$ and interpolation context $N_{\mathrm{ctx}}=4$, the guarded frequency span recorded in metadata is

$$
W_{\mathrm{DC}} =
              \frac{(2N_{\mathrm{guard}}+1)f_s}{N_{\mathrm{DC}}}.
$$

The implementation stores the mean pre-correction DC-bin power across the processed blocks as a diagnostic field. Any trailing remainder shorter than one FFT block is passed through unchanged.

  2.  *I/Q imbalance correction.* The corrected complex sequence is then passed through a $2\times 2$ widely-linear correction matrix derived from the current `IQCalibration` object:

$$
\tilde{\mathbf{x}}[n]
              =
              \mathbf{C}\,\mathbf{x}[n],
              \qquad
              \mathbf{C}
              =
              \begin{bmatrix}
                  1 & 0\\
                  -\sin\phi & \cos\phi/g
              \end{bmatrix},
$$

where $g$ and $\phi$ are defined by the impairment model stated with the I/Q correction of Stage 2 in Part I. The notebook also provides an `estimate_iq_calibration()` helper that estimates $g$ and $\phi$ from a reference tone, but the correction stage itself simply applies the supplied calibration.

      Mirror-rejection validity shall be represented explicitly by

$$
\texttt{iq\_residual\_status}
              \in
              \{\texttt{VERIFIED\_PASS},\texttt{VERIFIED\_FAIL},\texttt{UNVERIFIED}\}.
$$

When an explicit evaluation-tone offset is supplied, the notebook shall measure corrected mirror rejection and assign `VERIFIED_PASS` when

$$
P_{\mathrm{mirror}}-P_{\mathrm{wanted}}< -40~\mathrm{dBc},
$$

and `VERIFIED_FAIL` otherwise.

      When no evaluation tone is supplied, the system may reuse a previously recorded I/Q-residual verification only when that verification (1) references the active `IQCalibration` identifier, (2) applies to the current hardware and software configuration, (3) remains inside its declared validity interval, and (4) is traceable to the current MCC or its supporting evidence. If these conditions are not all satisfied, `iq_residual_status` shall be `UNVERIFIED`. Missing diagnostic information shall never be interpreted as a passing residual test.

      The compatibility flags shall be assigned as

$$
\texttt{IQ\_RESIDUAL}
              \iff
              \texttt{iq\_residual\_status}=\texttt{VERIFIED\_FAIL},
$$

and

$$
\texttt{IQ\_RESIDUAL\_UNVERIFIED}
              \iff
              \texttt{iq\_residual\_status}=\texttt{UNVERIFIED}.
$$

A compliance-purpose occupied-bandwidth result shall require `iq_residual_status`=`VERIFIED_PASS`. Both `VERIFIED_FAIL` and `UNVERIFIED` shall suppress that regulatory-purpose result.

  3.  *Relative noise-floor estimation.* The final preprocessing sub-stage estimates a *relative*, pre-calibration noise baseline. The corrected sequence is partitioned into up to $K=16$ complete, non-overlapping frames of length $N_{\mathrm{noise}}=4096$ by default. Each frame is windowed by a Blackman–Harris window normalized to unit RMS and transformed to the frequency domain. The frame power spectra $\{P_m(k)\}$ are accumulated, and the provisional baseline is formed from the per-bin percentile, with default percentile fraction $p=0.10$ (the 10th percentile), taken by linear interpolation between order statistics:

$$
N_{\mathrm{prov}}(k)
              =
              \operatorname{percentile}_{p}
              \{P_m(k)\}_{m=1}^{K}.
$$

The notebook then protects the baseline against signal occupancy. It forms the mean spectrum across the same frames, converts both the provisional percentile baseline and the mean spectrum to dB, and marks as occupied any bins where the mean exceeds the provisional baseline by more than $6$ dB. That occupied mask is dilated by $12$ bins on each side, the masked baseline is linearly interpolated across the remaining unmasked bins, and the result is smoothed by a reflected moving-average filter of width $33$ bins. If the protected mask would leave fewer than $10\%$ of bins unmasked, the notebook falls back to a smoothed version of the provisional baseline instead of interpolating through the mask.

      For noise alone, each per-frame periodogram bin is exponentially distributed, so the sample percentile of the $K$ frames actually used underestimates the mean noise density by the factor $c_K(p)$, the expected value of that percentile for unit-mean exponential variates. For linear interpolation at the position $h=(K-1)p$, with $r=\lfloor h\rfloor+1$ and $f=h-\lfloor h\rfloor$,

$$
c_K(p)=(1-f)\,e_r+f\,e_{r+1},\qquad e_r=\sum_{i=0}^{r-1}\frac{1}{K-i}.
$$

For $K=16$ and $p=0.10$, $c_K=0.1649$: the provisional baseline lies $7.8$ dB below the noise mean. The population value $-\ln(1-p)=0.105$ ($9.8$ dB) holds only as $K\to\infty$ and is not used. The provisional baseline shall be divided by $c_K(p)$ before the occupancy-protection comparison and before it is used as a noise floor. Without this correction, noise-only bins exceed the uncorrected baseline by about $7.8$ dB on average and are masked as occupied by the 6 dB rule. A different sample-percentile rule has a different $c_K$; the rule and the factor are recorded with the procedure parameters, and the notebook’s rule is unverified (UNV-1). A time percentile also cannot remove a continuously transmitting FM station, so this baseline is a supporting estimate for the carrier pipeline; the admitted occupancy output uses the receiver noise-response template and cross-channel floor of `00_sdr_sensor_design`. A time percentile also cannot remove a continuously transmitting FM station, so this baseline is a supporting estimate for the carrier pipeline; the admitted occupancy output uses the receiver noise-response template and cross-channel floor of `00_sdr_sensor_design`.

      The Stage 2 output therefore contains:

      - the DC-corrected and I/Q-corrected sample stream,

      - the inclusive DC guard-band width,

      - I/Q imbalance diagnostics,

      - a *relative* frequency-dependent noise-floor estimate `noise_floor_relative_db`,

      not yet a calibrated $\mathrm{dBm/Hz}$ baseline.

- **Stage 3: Spectral Estimation.** Stage 3 computes the calibrated wideband power spectral density used by the downstream detector and carrier estimator. The implementation requires

$$
N_{\mathrm{FFT}} \ge 8192,
      \qquad
      N_{\mathrm{FFT}} \text{ power-of-two},
      \qquad
      M \ge 4
$$

complete non-overlapping averaging frames. The default configuration is $N_{\mathrm{FFT}}=8192$, $M=16$, and a Blackman–Harris analysis window. A boxcar window is explicitly rejected because the notebook treats its sidelobe suppression as inadequate for FM monitoring.

  For each complete frame $m$, the PSD estimate is computed as

$$
\hat{P}_m(k)
      =
      \frac{\left|
          \sum_{n=0}^{N_{\mathrm{FFT}}-1}
          x_m[n]\,w[n]\,e^{-j2\pi kn/N_{\mathrm{FFT}}}
          \right|^2}
      {f_s\sum_{n=0}^{N_{\mathrm{FFT}}-1}|w[n]|^2},
$$

and Welch averaging yields

$$
\hat{P}(k)=\frac{1}{M}\sum_{m=1}^{M}\hat{P}_m(k).
$$

The resulting average is first represented in $\mathrm{dBFS/Hz}$, then converted to calibrated $\mathrm{dBm/Hz}$ using the active amplitude- calibration record for the recorded receiver-gain state, amplifier state, frequency, and defined measurement reference plane:

$$
\widehat{P}_{\mathrm{cal}}(k)
      =
      \widehat{P}_{\mathrm{dBFS/Hz}}(k)
      +
      C_{\mathrm{cal}}\!\left(
      f_k,\,
      G_{\mathrm{IF}},\,
      G_{\mathrm{BB}},\,
      \texttt{amp\_enable},\,
      \texttt{calibration\_id}
      \right).
$$

The correction $C_{\mathrm{cal}}$, the calibration correction defined in `00_sdr_sensor_design` (its gain argument $g$ there is the set $G_{\mathrm{IF}}, G_{\mathrm{BB}}, \texttt{amp\_enable}$ here), shall be obtained from a valid calibration record applicable to that configuration and reference plane; it shall not be inferred solely from nominal configured gain values or from a fixed nominal source level. Any scalar and per-bin frequency-response corrections used by the calibration record shall be applied consistently, and the calibration record identifier and reference plane shall be retained with the result.

  The Stage 3 RF frequency axis is constructed as

$$
f_k
      =
      f_{\mathrm{baseband},k}
      +
      f_{\mathrm{LO}}.
$$

The retained I/Q samples remain referenced to $f_{\mathrm{LO}}$; no digital frequency translation by $f_{\mathrm{off}}$ is applied in Stages 1–2. Therefore $f_{\mathrm{off}}$ shall not be subtracted again when mapping the baseband FFT grid to RF frequency. This RF frequency axis is used by both Stage 4 and Stage 5.

  The Stage 2 relative noise floor is then resampled from the Stage 2 FFT grid to the Stage 3 FFT grid by frequency interpolation. The calibrated Stage 3 noise floor is formed by applying the Stage 2 density offset

$$
-10\log_{10}(f_s\,N_{\mathrm{noise}})
$$

and the same active amplitude-calibration correction $C_{\mathrm{cal}}(f_k,\ldots)$ used for the Stage 3 PSD at each frequency bin, yielding the stored field `noise_floor_calibrated_dbm_hz`. The notebook also retains the resampled relative baseline separately as `noise_floor_relative_db`. Shape and finiteness checks are applied to both arrays before Stage 3 returns.

- **Stage 4: Channel Candidate Detection.** Stage 4 does not search for isolated spectral lines. Instead, it detects above-threshold regions in the calibrated PSD. A smoothed baseline threshold is formed from the calibrated noise floor:

$$
T(k)=\widetilde{N}_{\mathrm{cal}}(k)+\Delta_{\mathrm{det}}.
$$

In this candidate procedure $\Delta_{\mathrm{det}}$ is a parameter of the candidate region detection of Stage 4 only; it is distinct from the per-bin margin of the same name in the admitted occupancy detector of `00_sdr_sensor_design`, which is defined and owned there. The notebook value

$$
\Delta_{\mathrm{det}} = 8\,\text{dB}
$$

and the $6$–$20$ dB configuration bounds are provisional commissioning/configuration guidance only; they shall not be treated as a validated current-baseline threshold. The role of the per-bin margin in the admitted occupancy detector is stated only in `00_sdr_sensor_design`; this document does not restate it. The threshold itself is smoothed by a reflected moving-average filter of width $9$ bins.

  The occupied-mask rule is

$$
\hat{P}_{\mathrm{cal}}(k) > T(k).
$$

Short gaps in that mask are closed when their width does not exceed the equivalent of $15$ kHz. Regions shorter than the equivalent of $40$ kHz are discarded.

  For each surviving region $[k_s,k_e]$, the notebook computes:

  - peak bin and peak power inside the region;

  - median calibrated noise floor over the region;

  - region SNR $\mathrm{SNR}_{\mathrm{peak}}$, defined as peak power minus regional median noise floor;

  - threshold-region width

$$
W_{\mathrm{region}} = f[k_e]-f[k_s];
$$

- edge midpoint

$$
f_{\mathrm{edge}} = \tfrac12\bigl(f[k_s]+f[k_e]\bigr);
$$

- power centroid obtained from the positive linear-power excess above the calibrated noise floor across the region;

  - shoulder power, defined as the maximum PSD in the left or right outer shoulder windows extending up to $\pm 400$ kHz beyond the region;

  - region prominence

$$
\Pi = P_{\mathrm{peak}} - P_{\mathrm{shoulder}}.
$$

#### 99% Occupied-Bandwidth Estimation.

  The Stage 4 threshold-region width $W_{\mathrm{region}}$ is a candidate-detection quantity and shall not be used as the regulatory occupied-bandwidth measurand.

  For every candidate accepted for occupied-bandwidth evaluation, define an analysis-bin set $\mathcal{K}$ containing the detected candidate region and its existing left and right Stage 4 shoulder intervals. Let

$$
\Delta f_{\mathrm{bin}}=\frac{f_s}{N_{\mathrm{FFT}}}.
$$

Because Stage 3 returns power spectral density in $\mathrm{dBm/Hz}$, convert the calibrated PSD and calibrated noise floor to linear spectral- density units:

$$
P_k=10^{(\widehat{P}_{\mathrm{cal}}(k)-30)/10},
      \qquad
      N_k=10^{(N_{\mathrm{cal}}(k)-30)/10}
      \quad[\mathrm{W/Hz}].
$$

Define the non-negative signal spectral density and integrated bin power as

$$
S_k=\max(P_k-N_k,0),
      \qquad
      q_k=S_k\,\Delta f_{\mathrm{bin}}.
$$

For the Stage 3 PSD normalization used in this document, no additional ENBW multiplier shall be applied at this point. If an alternative spectral estimator returns RBW-integrated bin power rather than power spectral density, that estimator shall first be normalized to the same $\mathrm{W/Hz}$ interface.

  Let

$$
Q=\sum_{k\in\mathcal{K}}q_k,
      \qquad
      C_j=\sum_{\substack{k\in\mathcal{K}\\k\le j}}q_k.
$$

The lower and upper occupied-bandwidth boundaries shall be obtained by frequency interpolation at the cumulative-power levels

$$
C(f_L)=0.005Q,
      \qquad
      C(f_H)=0.995Q,
$$

and the 99% occupied bandwidth shall be

$$
B_{99}=f_H-f_L.
$$

If $Q\le0$, either boundary cannot be determined, or either boundary falls at the outer limit of the analysis interval, the result shall be invalid. The system shall assert `OBW_WINDOW_TRUNCATED` when the analysis interval is insufficient, or an applicable computation-error flag when the failure has another cause.

  The quantities

$$
W_{\mathrm{region}},\qquad B_{99},\qquad f_L,\qquad f_H
$$

shall be retained separately. Only $B_{99}$ shall be propagated as the regulatory-purpose occupied-bandwidth measurand.

  The Stage 4 candidate centre frequency stored in the candidate object is *the edge midpoint*, not the peak-bin frequency and not the centroid. A bandwidth-out-of-range flag is raised when

$$
W_{\mathrm{region}} \notin [40\,\text{kHz},\,400\,\text{kHz}].
$$

A candidate is considered a valid carrier only when it is not marked as an artifact, is not in DC proximity, is not width-rejected, and has

$$
\Pi \ge 10\,\text{dB}.
$$

The notebook includes three artefact checks:

  1.  *DC proximity:* on the RF frequency axis defined by Stage 3, the zero-baseband-frequency artifact is centred at $f_{\mathrm{LO}}$, not at $f_{\mathrm{target}}$. Stage 4 shall therefore evaluate DC proximity about $f_{\mathrm{LO}}$ using the Stage 2-derived DC guard width $W_{\mathrm{DC}}$ (or an explicitly equivalent recorded guard). A test centred on $f_{\mathrm{target}}$ shall not be used for an offset-tuned acquisition.

  2.  *Mirror-image test:* I/Q mirror candidates shall be compared about the LO reflection axis

$$
f_{\mathrm{refl}} = f_{\mathrm{LO}},
              \qquad
              f_{\mathrm{mirror}} = 2f_{\mathrm{LO}}-f.
$$

A candidate is marked as a mirror only when its paired reflected candidate lies within $5$ kHz of the expected mirror location, differs in peak power by at least $6$ dB, and has sufficiently similar bandwidth (minimum width ratio $0.5$).

  3.  *Harmonic test:* the harmonic-rejection test shall identify candidate regions that are integer-multiple replicas of a stronger in-band candidate when that test is required by the active measurand or site-validation procedure. In that case, the candidate shall carry `HARMONIC_UNVERIFIED` until the test has been implemented and validated for the site. For the two current occupancy/power screening outputs, Stage 4 shall not set `HARMONIC_UNVERIFIED` solely because the optional harmonic test is absent; where the flag is set on a record of a current output, it is informational (`zV`).

  Each candidate is ranked by the notebook score

$$
S
      =
      0.45\,S_{\mathrm{prox}}
      +
      0.25\,S_{\mathrm{snr}}
      +
      0.20\,S_{\mathrm{width}}
      +
      0.10\,S_{\mathrm{prom}},
$$

where

$$
S_{\mathrm{prox}}
      =
      \exp\!\left(
      -\frac{|f_c-f_{\mathrm{target}}|}{150\,\text{kHz}}
      \right),
$$

$$
S_{\mathrm{snr}} = \operatorname{clip}\!\left(\frac{\mathrm{SNR}}{25},0,1\right),
      \qquad
      S_{\mathrm{width}} =
      \begin{cases}
          1, & W_{\mathrm{region}} \in [100,250]\,\text{kHz},\\
          0, & \text{otherwise},
      \end{cases}
$$

and

$$
S_{\mathrm{prom}}=\operatorname{clip}\!\left(\frac{\Pi}{20\,\text{dB}},0,1\right).
$$

Candidates closer than $100$ kHz are deduplicated by keeping the higher-scored candidate. The return list is ordered as all valid carriers in descending score, followed by invalid candidates in descending score, and is truncated to at most $8$ entries.

- **Stage 5: Carrier-Frequency Estimation.** Stage 5 estimates the carrier frequency from the primary valid candidate returned by Stage 4 unless a different candidate is explicitly supplied.

  - **Primary estimator: peak-centric parabolic interpolation.** The primary estimator is a three-point parabolic interpolation around the peak bin inside the selected occupied region. The notebook accepts the Stage 4 threshold array only for shape validation and API compatibility; it is *not* used as a Stage 5 peak-validity gate. The validity logic is purely geometric and local.

    Let $k^\star$ be the maximum-PSD bin inside the region. The estimator first requires that $k^\star$ is not on the global spectral boundary and that the peak is a local maximum in the dB domain:

$$
y_0 \ge y_{-1},
            \qquad
            y_0 \ge y_{+1},
$$

with local prominence

$$
y_0 - \max(y_{-1},y_{+1}) \ge 0.5\,\text{dB}.
$$

The quadratic refinement is then carried out in *linear power*:

$$
p_{-1}=10^{y_{-1}/10},\qquad
            p_0=10^{y_0/10},\qquad
            p_{+1}=10^{y_{+1}/10},
$$

$$
d = p_{-1} - 2p_0 + p_{+1},
            \qquad
            \delta = \frac{1}{2}\frac{p_{-1}-p_{+1}}{d}.
$$

The curvature must be finite, non-degenerate, and concave ($d<0$). The raw sub-bin offset must satisfy

$$
|\delta| \le 1.
$$

If so, it is clipped conservatively into

$$
\delta \in [-0.5,\,+0.5]
$$

before the refined frequency is reported:

$$
\hat{f}_{\mathrm{peak}}
            =
            f[k^\star] + \delta\,\Delta f_{\mathrm{bin}}.
$$

If any of the above checks fails, the peak-parabolic method is marked invalid and Stage 5 falls back to a supporting estimator.

  - **Supporting estimators.** Two supporting estimators are always computed on the calibrated spectral arrays:

    - *Edge midpoint:* Stage 5 recomputes the left and right threshold crossings using the calibrated PSD and the calibrated Stage 4 threshold, linearly interpolates both crossings, and reports the midpoint frequency and interpolated edge bandwidth.

    - *Power centroid:* Stage 5 computes a power centroid using the positive linear-power excess above the *calibrated* noise floor within the selected region.

  - **Optional phase-domain refinement.** The notebook preserves API switches for MUSIC and Pisarenko refinement but intentionally leaves phase-domain refinement disabled in the compliance-tuned Stage 5 path. The corresponding return field is therefore `None`.

  - **WBFM-aware repeatability diagnostic.** Legacy per-frame instantaneous frequency statistics are intentionally disabled in the current notebook because they are not physically meaningful for WBFM carrier-centre estimation. The fields `frame_frequency_estimates_hz`, `frame_std_hz`, `frame_mean_hz`, and `frame_inconsistency_flag` are retained for compatibility but are set to

$$
[\ ],\quad 0,\quad \hat{f}_{\mathrm{primary\_fallback}},\quad \texttt{False},
$$

respectively, where $\hat{f}_{\mathrm{primary\_fallback}}$ equals the peak-parabolic estimate when that estimate is valid, and otherwise equals the centroid estimate.

    Instead, repeatability is measured across repeated *averaged* PSD estimates built from non-overlapping blocks of the Stage 3 frame spectra. The block count defaults to $4$, limited by however many frame spectra are available. Within each block, the stored per-frame PSDs are converted from dB to linear power, averaged, converted back to dB, and re-estimated by the same Stage 5 method cascade: peak-parabolic $\rightarrow$ centroid $\rightarrow$ edge midpoint $\rightarrow$ fallback frequency. The resulting list $\{\hat{f}_{\mathrm{block},i}\}$ yields

$$
\sigma_{\mathrm{block}} = \operatorname{std}\{\hat{f}_{\mathrm{block},i}\},
            \qquad
            \mu_{\mathrm{block}} = \operatorname{mean}\{\hat{f}_{\mathrm{block},i}\}.
$$

A block-repeatability warning flag is raised when

$$
\sigma_{\mathrm{block}} > 1000\,\text{Hz}.
$$

To ensure consistency with the stored Stage 3 frame spectra, the block repeatability estimator converts the calibrated Stage 3 noise floor and threshold back to the frame-relative domain by subtracting the same active amplitude-calibration correction $C_{\mathrm{cal}}(f_k,\ldots)$ elementwise before applying the repeated-estimation cascade.

  - **Final estimator selection.** The notebook selects the final raw estimate as follows:

    1.  use the peak-parabolic estimate if valid;

    2.  otherwise use the centroid if finite;

    3.  otherwise use the edge midpoint.

    A fallback flag and a fallback-reason string are emitted whenever the peak-parabolic estimate is invalid.

  - **Frequency correction and deviation.** The final calibrated estimate is

$$
\hat{f}_{\mathrm{cal}}
            =
            \hat{f}_{\mathrm{raw}} + \varepsilon_{\mathrm{cal}},
$$

where $\varepsilon_{\mathrm{cal}}$ is the residual frequency-calibration correction supplied through `FrequencyCalibration`. No additional offset-tuning subtraction is applied in Stage 5 because the Stage 3 axis is already expressed in RF frequency by adding $f_{\mathrm{LO}}$ to the baseband frequency grid.

    The reported carrier deviation from the assigned frequency is

$$
\Delta f = \hat{f}_{\mathrm{cal}} - f_{\mathrm{target}}.
$$

- **Uncertainty estimate.** The Stage 5 residual-frequency uncertainty is a conservative maximum of:

    - a minimum interpolation residual equal to $5\%$ of the FFT bin spacing,

    - the supplied calibration uncertainty,

    - the block-repeatability standard deviation,

    - pairwise disagreement terms between the available Stage 5 methods.

    Formally, the notebook returns

$$
u_f
            =
            \max\!\Bigl(
            0.05\,\Delta f_{\mathrm{bin}},
            \ u_{\mathrm{cal}},
            \ \sigma_{\mathrm{block}},
            \ |\hat{f}_{\mathrm{peak}}-\hat{f}_{\mathrm{cent}}|,
            \ |\hat{f}_{\mathrm{peak}}-\hat{f}_{\mathrm{edge}}|,
            \ |\hat{f}_{\mathrm{edge}}-\hat{f}_{\mathrm{cent}}|
            \Bigr),
$$

with the peak-related terms included only when the peak-parabolic estimate is valid.

    The quantity $u_f$ returned by this estimator is a provisional estimator-disagreement diagnostic. It shall not be interpreted as the combined standard uncertainty $u_c$, expanded uncertainty $U$, or a substitute for a complete uncertainty budget.

    Stage 5 shall additionally emit the uncertainty evidence required by the uncertainty-budget engine. For carrier-frequency estimation this shall include, where applicable: calibration standard uncertainty and its source record; block-repeatability statistics and the number of independent observations; FFT-bin spacing and interpolation-resolution information; estimator-disagreement diagnostics; reference-source uncertainty; and any environmental or drift contribution required by the active MCC. Each emitted item shall identify its evidence source and whether it is intended for Type A evaluation, Type B evaluation, or diagnostic use only. A diagnostic term shall not enter $u_c$ unless the uncertainty-budget procedure defines and justifies it as an uncertainty contribution.

