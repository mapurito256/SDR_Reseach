<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 3 de 19  |  anterior: zX-01_part1_context_and_architecture.md  |  siguiente: zX-02b_part2_reference_implementation_parameters.md
origen: "Technical architecture and design.md", líneas 144-761 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

# Part II — Candidate procedures and guidance

- **Channelization, Isolation & Tracking:** The conditioned wideband observation is analyzed to detect active FM broadcast channels within the monitored span. Detected channels are isolated and tracked over time to support stable downstream measurement. This detect-and-track stage is candidate material and does not apply to the admitted outputs, which measure every FRQ-001 allocation on the fixed channel grid of `00_sdr_sensor_design`.

  Its principal functions are:

  - *Wideband spectral survey:* estimation of spectral content over the monitored band to identify candidate FM emissions and their approximate center frequencies and occupied regions;

  - *Channel detection:* application of detection criteria to distinguish active broadcast channels from noise, interference, or spurious responses;

  - *Channel isolation:* extraction of individual FM channels through digital channelization, filtering, and frequency selection;

  - *Frequency tracking:* monitoring of the spectral position of each detected channel to compensate for drift, tuning offsets, or minor carrier variations;

  - *Persistence assessment:* evaluation of channel continuity and temporal presence to support occupancy estimation, event detection, and stable downstream demodulation.

- **Optional Per-Channel Demodulation & Identification:** When separately admitted for a measurement objective or used for non-required diagnostic support, an isolated FM channel may be demodulated to recover the signal products needed for modulation analysis. Auxiliary identification functions may be used to support station recognition, event attribution, or diagnostic interpretation, but they do not constitute current required measurement outputs.

  Its principal functions are:

  - *FM demodulation:* conversion of each isolated RF channel into its corresponding baseband representation for subsequent compliance analysis;

  - *Composite baseband recovery:* extraction of the FM multiplex signal components relevant to deviation analysis, pilot detection, stereo-related features, and other modulation-dependent measurements;

  - *Baseband conditioning:* preparation of the recovered signal through filtering, normalization, and related operations required by the adopted estimation methods;

  - *Auxiliary station identification:* use of identifying signal characteristics, such as spectral signatures, pilot structure, metadata cues, or program-dependent features, to support station recognition and event attribution;

  - *Secondary feature classification:* optional classification of non-primary signal attributes for diagnostic interpretation, anomaly screening, or evidentiary support.

# Controlled Measurement and Compliance Assessment Support Lifecycle

## Estimation Pipeline of Measurands

A measurand-estimation procedure instantiates the Measurement Processing Engine for a specifically defined quantity. Each procedure shall identify its measurand, required inputs, processing stages, calibration dependencies, validity conditions, quality indicators, uncertainty treatment, and retained evidence.

The procedure defined below provides a candidate/supporting reference implementation for estimating the carrier centre frequency of an FM broadcast signal. Carrier centre frequency is not a current required measurement output; this procedure does not expand the present occupancy/received-power Requirements Baseline and becomes normative only if that measurand is later explicitly admitted. The HackRF One is used as the reference acquisition platform; consequently, HackRF-specific settings and numerical defaults in this subsection describe only that reference implementation and shall not be interpreted as current baseline requirements unless independently admitted as acceptance criteria.

#### Measurand Definition

Within this candidate procedure, the primary estimated quantity is the RF carrier centre frequency

$$
\hat{f}_{c}.
$$

When an assigned or nominal channel frequency $f_{\mathrm{assigned}}$ is available, the corresponding frequency deviation is

$$
\Delta f_c
    =
    \hat{f}_{c}
    -
    f_{\mathrm{assigned}}.
$$

The measurement record shall distinguish the estimated frequency, frequency-reference correction, estimator-quality indicators, and any subsequent comparison against an applicable frequency tolerance.

#### Procedure Inputs

The minimum inputs to the procedure are:

- retained complex baseband samples $x[n]$;

- SDR local-oscillator frequency $f_{\mathrm{LO}}$;

- sampling frequency $f_s$;

- receiver gain and hardware configuration;

- observation start time and acquisition duration;

- assigned or expected channel frequency, when available;

- frequency-reference calibration state and correction;

- applicable acquisition-integrity indicators.

Absolute power calibration is not required solely to estimate carrier centre frequency. When calibrated power or power spectral density is reported as an additional measurand, a separately validated amplitude-calibration model shall be applied.

#### Reference Processing Sequence

The reference carrier-frequency procedure is organized into six stages:

$$
\boxed{
        \text{Acquisition}
        \rightarrow
        \text{Preprocessing}
        \rightarrow
        \text{Spectral Estimation}
        \rightarrow
        \text{Candidate Detection}
        \rightarrow
        \text{Frequency Estimation}
        \rightarrow
        \text{Validation and Result Assembly}
    }
$$

Each stage shall expose its relevant inputs, outputs, parameter values, and quality states so that the final result remains traceable to the retained observation.

- **Stage 1: Acquisition Configuration and Integrity Validation.**

  The acquisition stage constructs and records the SDR configuration used for one observation. The sampling frequency shall be a declared deployment parameter validated for sustained operation on the actual SDR/host configuration; a nominal hardware maximum rate alone is not evidence of acceptable sustained acquisition.

  For the HackRF One reference implementation, offset tuning may be used to move the expected FM signal away from the receiver DC region:

$$
f_{\mathrm{LO}}
          =
          f_{\mathrm{target}}
          +
          f_{\mathrm{off}}.
$$

A reference default is

$$
f_{\mathrm{off}}
          =
          \frac{f_s}{4},
$$

subject to validation that the complete analysis region remains inside the usable complex-baseband span.

  The acquisition record shall contain, at minimum,

$$
f_{\mathrm{target}},
          \qquad
          f_{\mathrm{off}},
          \qquad
          f_{\mathrm{LO}},
          \qquad
          f_s,
$$

together with individual gain settings, amplifier state, hardware identity, frequency-reference state, capture duration, and calibration identifiers. For the current occupancy/power baseline, the reference gain mode is declared fixed gain. AGC is non-baseline and may be used only after separate validation and explicit requirements admission; a fixed gain setting does not replace the clipping and acquisition-integrity checks below.

  Raw interleaved I/Q samples are converted to normalized complex samples according to the receiver representation. For signed 8-bit HackRF samples,

$$
x[n]
          =
          \frac{I[n]+jQ[n]}{128}.
$$

A configurable settling or warm-up interval may be discarded after tuning, but its duration shall be recorded as an implementation parameter rather than embedded as a regulatory requirement.

  Acquisition validation shall detect and propagate at least:

  - ADC or sample clipping;

  - sample loss or host-buffer overrun, when detectable;

  - invalid receiver configuration;

  - unavailable or invalid frequency-reference state.

  A fixed receiver-gain value shall not by itself be treated as evidence that clipping cannot occur. Actual acquisition-integrity indicators shall control the corresponding validity state.

- **Stage 2: Preprocessing and Receiver-Impairment Control.**

  Preprocessing prepares the retained I/Q sequence for spectral analysis while preserving the original acquisition as evidence when required by the evidence retention policy.

  The reference implementation comprises three operations:

  1.  *DC-region mitigation.*

      Residual receiver DC contamination may be suppressed when it can interfere with subsequent detection. For an FFT-based implementation, a narrow region around zero baseband frequency may be identified and reconstructed from adjacent spectral information.

      The correction bandwidth, FFT length, interpolation rule, and affected frequency bins shall be retained as processing metadata.

      DC correction shall never alter the definition of the RF frequency axis, and the uncorrected acquisition shall remain distinguishable from the corrected processing stream.

  2.  *I/Q imbalance correction.*

      When a valid I/Q calibration is available, a correction may be applied to the complex samples. For the matrix correction, define the real I/Q vector representation

$$
\mathbf{x}_{\mathrm{IQ}}[n]
                  =
                  \begin{bmatrix}
                      \Re\{x[n]\}\\
                      \Im\{x[n]\}
                  \end{bmatrix},
                  \qquad
                  \widetilde{\mathbf{x}}_{\mathrm{IQ}}[n]
                  =
                  \mathbf{C}\mathbf{x}_{\mathrm{IQ}}[n],
                  \qquad
                  \mathbf{C}
                  =
                  \begin{bmatrix}
                      1 & 0\\
                      -\sin\phi & \cos\phi/g
                  \end{bmatrix}.
$$

Writing $\widetilde{\mathbf{x}}_{\mathrm{IQ}}[n]
                  =
                  [\widetilde{x}_{I}[n],\widetilde{x}_{Q}[n]]^{\mathsf T}$, the corrected complex sample passed to downstream processing is $\widetilde{x}[n]
                  =
                  \widetilde{x}_{I}[n]+j\widetilde{x}_{Q}[n]$.

      where $g$ and $\phi$ are defined by the impairment that $\mathbf C$ inverts exactly. The in-phase component is unimpaired, and the received quadrature component is

$$
\check x_{Q}[n]=\frac{g}{\cos\phi}\bigl(x_{Q}[n]+x_{I}[n]\sin\phi\bigr),
$$

so that $\mathbf C\,[x_I,\check x_Q]^{\mathsf T}=[x_I,x_Q]^{\mathsf T}$; $g>0$ is the amplitude ratio of the quadrature branch, and $\phi$ is the phase error in radians, whose sign is fixed by the equation above. For small $\phi$ this agrees with the common model $\check x_Q=g(x_Q\cos\phi+x_I\sin\phi)$ to second order in $\phi$. Whether an estimator or a notebook helper uses this convention is unverified (UNV-1).

      The calibration source and calibration-state identifier shall accompany the correction. Mirror-suppression measurements may be retained as diagnostics but shall not be interpreted as valid when no suitable evaluation reference is available.

  3.  *Relative spectral-baseline estimation.*

      A frequency-dependent relative baseline may be estimated from multiple windowed FFT frames:

$$
N_{\mathrm{rel}}(k)
                  =
                  10\log_{10}\operatorname{percentile}_{p}
                  \{\hat{P}_m(k)\}_{m=1}^{K}
                  \quad\text{dB}.
$$

The relative baseline $N_{\mathrm{rel}}(k)$ is a level in dB relative to the unit of $\hat P_m(k)$ and implies no calibration. The percentile $p$, number of frames $K$, FFT length, window, smoothing operation, and occupancy-protection rule constitute procedure parameters.

      Signal-containing bins should be excluded or down-weighted before the baseline is used for detection.

  The Stage 2 output consists of the corrected processing stream, the relative spectral baseline, the preprocessing configuration, and all applicable receiver-impairment diagnostics.

- **Stage 3: Spectral Estimation and RF Frequency Mapping.**

  For $M$ complete frames of length $N_{\mathrm{FFT}}$, a window-normalized power spectral-density estimate is

$$
\hat{P}_m(k)
          =
          \frac{
              \left|
              \sum_{n=0}^{N_{\mathrm{FFT}}-1}
              x_m[n]w[n]e^{-j2\pi kn/N_{\mathrm{FFT}}}
              \right|^2
          }{
              f_s\sum_{n=0}^{N_{\mathrm{FFT}}-1}|w[n]|^2
          },
$$

with averaged estimate

$$
\hat{P}(k)
          =
          \frac{1}{M}
          \sum_{m=1}^{M}
          \hat{P}_m(k).
$$

The selected FFT size, averaging count, window function, frequency resolution, and effective observation duration shall be recorded.

  For an unshifted complex-baseband acquisition, the RF frequency corresponding to baseband bin $k$ is

$$
f_{\mathrm{RF},k}
          =
          f_{\mathrm{LO}}
          +
          f_{\mathrm{BB},k}.
$$

If an explicit digital frequency translation is subsequently applied, its translation frequency shall be included exactly once in the frequency-axis transformation.

  Offset tuning shall not be subtracted a second time merely because $f_{\mathrm{LO}}$ was originally derived from $f_{\mathrm{target}}+f_{\mathrm{off}}$.

  For carrier-frequency estimation, spectral amplitudes may remain in relative units provided that detection and estimator definitions remain internally consistent.

  When absolute spectral level is required, a validated calibration model may be represented generically as

$$
P_{\mathrm{cal}}(f)
          =
          P_{\mathrm{rel}}(f)
          +
          C_{\mathrm{cal}}(f),
$$

where $C_{\mathrm{cal}}(f)$, the calibration correction defined in `00_sdr_sensor_design`, contains the applicable calibrated receiver and RF-path corrections. Levels in this equation and in Stage 4 are in dB: $P_{\mathrm{rel}}(k)=10\log_{10}\hat P(k)$ and $P_{\mathrm{cal}}(k)=P_{\mathrm{rel}}(k)+C_{\mathrm{cal}}(f_k)$, where $\hat P(k)$ is the linear averaged estimate above.

- **Stage 4: Signal-Region Detection and Candidate Validation.**

  Stage 4 identifies above-threshold spectral regions rather than isolated spectral lines. In this candidate procedure “occupied” describes such a region; it never denotes the released state Occupied of `00_sdr_sensor_design`.

  A frequency-dependent threshold may be constructed as

$$
T(k)
          =
          \widetilde{N}(k)
          +
          \Delta_{\mathrm{det}},
$$

where $\widetilde N(k)$ is the Stage 2 baseline $N_{\mathrm{rel}}(k)$ smoothed over frequency, in dB, and $\Delta_{\mathrm{det}}$ is a margin in dB, so that $T(k)$ is a level in dB. When levels are calibrated, $P_{\mathrm{cal}}$ and the calibrated baseline $\widetilde N_{\mathrm{cal}}$ replace $P_{\mathrm{rel}}$ and $\widetilde N$. In linear units the rule reads $\hat P(k)>10^{\Delta_{\mathrm{det}}/10}\,\widetilde N_{\mathrm{lin}}(k)$; the margin is never added to a linear density. The initial occupancy rule is

$$
P_{\mathrm{rel}}(k)>T(k).
$$

For each connected candidate region $[k_s,k_e]$, the procedure may derive:

  - peak frequency and spectral level;

  - local baseline level;

  - signal-to-baseline or SNR estimate;

  - occupied-region width $W_{\mathrm{occ}}
                =
                f[k_e]-f[k_s];$

  - edge midpoint $f_{\mathrm{edge}}
                =
                \frac{f[k_s]+f[k_e]}{2};$

  - excess-power centroid $f_{\mathrm{cent}}$;

  - regional prominence;

  - DC-proximity, mirror, clipping, or other artefact indicators.

  Gap-closing widths, minimum-region widths, candidate-width ranges, detection margins, prominence thresholds, and deduplication distances are procedure parameters. Their numerical values shall be established through validation.

  Any candidate-ranking score is an algorithm-selection mechanism and shall remain distinct from measurement validity or regulatory confidence.

  Placeholder checks that do not execute a defined test shall be identified explicitly as unimplemented and shall not contribute to a validity decision.

- **Stage 5: Carrier Centre-Frequency Estimation.**

  Stage 5 estimates the centre frequency of the selected signal region using multiple complementary estimators.

  #### Peak-interpolation estimate.

  Let $k^\star$ denote the selected local maximum and define the three linear spectral ordinates from the Stage 3 PSD estimate as

$$
p_{-1}=\hat{P}(k^\star-1),
          \qquad
          p_0=\hat{P}(k^\star),
          \qquad
          p_{+1}=\hat{P}(k^\star+1).
$$

Then

$$
d
          =
          p_{-1}
          -
          2p_0
          +
          p_{+1},
$$

$$
\delta
          =
          \frac{1}{2}
          \frac{p_{-1}-p_{+1}}{d},
$$

and, when the estimator validity conditions are satisfied,

$$
\hat{f}_{\mathrm{peak}}
          =
          f[k^\star]
          +
          \delta\Delta f_{\mathrm{bin}}.
$$

#### Edge-midpoint estimate.

$$
\hat{f}_{\mathrm{edge}}
          =
          \frac{
              f_{\mathrm{left}}
              +
              f_{\mathrm{right}}
          }{2}.
$$

#### Excess-power centroid.

$$
\hat{f}_{\mathrm{cent}}
          =
          \frac{
              \sum_{k\in\mathcal{R}}
              f_kP_{\mathrm{excess}}(k)
          }{
              \sum_{k\in\mathcal{R}}
              P_{\mathrm{excess}}(k)
          }.
$$

#### Estimator-Selection Contract.

  Estimator selection and fallback order shall be justified by validation over the expected modulation, SNR, receiver, and interference conditions and shall be implemented through a controlled, versioned estimator-selection contract

$$
\mathcal{S}_{\mathrm{est}}.
$$

For each validated operating domain, the contract shall define:

  - the designated primary estimator;

  - the ordered list of authorized fallback estimators;

  - the validity conditions applicable to each estimator;

  - the rule for handling disagreement among simultaneously valid estimators;

  - the condition under which no estimator is accepted; and

  - the estimator-selection rule identifier and revision.

  The authorized estimator set for the reference implementation is

$$
\mathcal{E}
          =
          \{
          \hat f_{\mathrm{peak}},
          \hat f_{\mathrm{edge}},
          \hat f_{\mathrm{cent}}
          \}.
$$

For observation $i$, let

$$
V_j(i)\in\{\mathrm{True},\mathrm{False}\}
$$

denote satisfaction of the validated conditions for estimator $j$. Selection shall proceed according to the ordered estimator list stored in $\mathcal{S}_{\mathrm{est}}$. The first estimator in that list for which $V_j(i)=\mathrm{True}$ shall be selected.

  If no authorized estimator satisfies its validity conditions, the carrier- frequency estimate shall be marked unavailable and the measurement shall proceed to the measurement-validity logic with an estimator-failure condition.

  Whenever a non-primary estimator is selected, the measurement record shall contain:

  - the selected estimator;

  - the primary-estimator rejection reason;

  - the fallback reason; and

  - the active estimator-selection contract revision.

  No implementation-default estimator order shall be used when a validated estimator-selection contract is absent. If the applicable validated contract is absent or cannot be resolved for the active operating domain, no estimator shall be selected and the carrier-frequency estimate shall be marked unavailable.

  Let $j^\star$ denote the estimator selected by the active contract. When an estimator is accepted, the uncorrected carrier estimate used by the downstream frequency-reference correction shall be defined as

$$
\hat f_{\mathrm{raw}}
          =
          \hat f_{j^\star}.
$$

If no estimator is accepted, $\hat f_{\mathrm{raw}}$ shall remain undefined and no corrected carrier estimate shall be formed.

  #### Frequency-reference correction.

$$
\hat{f}_{c}
          =
          \hat{f}_{\mathrm{raw}}
          +
          \varepsilon_{\mathrm{ref}},
$$

where $\varepsilon_{\mathrm{ref}}$ is obtained from the current frequency-reference calibration state.

  The measured deviation from the assigned frequency is

$$
\Delta f_c
          =
          \hat{f}_{c}
          -
          f_{\mathrm{assigned}}.
$$

#### Repeatability assessment.

  For block or repeated-observation estimates $\{\hat{f}_{c,i}\}$,

$$
\overline{f}_{c}
          =
          \operatorname{mean}
          \{
          \hat{f}_{c,i}
          \},
$$

$$
s_{\mathrm{rep}}
          =
          \operatorname{std}
          \{
          \hat{f}_{c,i}
          \}.
$$

The block construction rule, number of blocks, and minimum usable block count shall be declared as procedure parameters.

  #### Measurement-uncertainty treatment.

  The record shall distinguish validated measurement uncertainty from heuristic estimator-consistency indicators.

  A regulatory uncertainty value shall be reported only when supported by an established uncertainty model containing the relevant contributions and their method of combination.

- **Stage 6: Measurement Validation, Quality Indicators, and Result Assembly.**

  Stage 6 combines the acquisition, preprocessing, detection, estimation, and calibration states into one traceable measurement record.

  Three output domains shall remain separate:

  1.  the measurement result;

  2.  the measurement-validity state;

  3.  diagnostic quality indicators.

  Reference quality flags may include:

  - `DC_PROXIMITY`;

  - `IQ_RESIDUAL`;

  - `LOW_SNR`;

  - `GAIN_SATURATION`;

  - `SAMPLE_LOSS`;

  - `BLOCK_REPEATABILITY`;

  - `METHOD_DISAGREEMENT`;

  - `FALLBACK_ESTIMATOR_USED`;

  - `UNCALIBRATED_REFERENCE`.

  Each flag shall be classified as informational, qualifying, not evaluable, or invalidating. For the admitted outputs the class of each flag is that of the Admitted-Output Validity Matrix of `zV`, and the flags of this pipeline are informational there.

  A composite score may be retained as a diagnostic confidence index

$$
C_{\mathrm{diag}}\in[0,1],
$$

but shall not replace measurement uncertainty, override calibration validity, or be interpreted as a probability of regulatory compliance.

  The final record shall contain, at minimum:

  - acquisition identifier;

  - assigned or expected frequency;

  - estimated carrier centre frequency;

  - deviation from assigned frequency;

  - selected estimator and fallback state;

  - candidate-region limits;

  - occupied-region width;

  - signal-quality indicator;

  - repeatability statistic;

  - validated uncertainty, when available;

  - estimator-disagreement diagnostics;

  - acquisition-integrity flags;

  - calibration identifier and state;

  - FFT, window, averaging, and observation metadata;

  - software and procedure versions;

  - measurement-validity state.

  For $M$ non-overlapping FFT frames,

$$
T_{\mathrm{PSD}}
          =
          \frac{
              M N_{\mathrm{FFT}}
          }{
              f_s
          }.
$$

Total acquisition duration and effective measurement duration shall be reported separately when they differ.

