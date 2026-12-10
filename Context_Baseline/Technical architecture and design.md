# SDR-Based Spectrum Monitoring System for FM Broadcast Screening and Compliance-Assessment Support

**Definition ownership.** The acquisition capture plan, estimators, occupancy detector, calibration model, and release rule of the two admitted outputs are defined in `00_sdr_sensor_design`; their validity framework is the Admitted-Output Validity Matrix of `zV`. Where any other document of the set restates either of them differently, those owners prevail and the difference is a defect to be corrected.

**Scope fence.** This document supports the two admitted outputs of `00_sdr_sensor_design` and binds nothing for them. Parts II to V are candidate or future material: the reference carrier-frequency procedure, the capability and assurance framework, the decision logic, and the array-level material. A symbol, flag, state, or threshold of these parts that shares a name with one of `00_sdr_sensor_design` or `zV` (for example $\Delta_{\mathrm{det}}$, $V_{\min}$, or a validity flag) is defined for the admitted outputs by its owner, and its use here names a separate quantity of the candidate procedure unless the text points to the owner. A flag raised only by a candidate procedure is informational for the admitted outputs, as stated with the validity matrix of `zV`. No parameter set here changes the value, the validity state, or the release of an admitted output.

**Unverified statements.** (UNV-1) “The notebook” denotes the candidate reference implementation of the procedures of Part II; its name, path, and version are not recorded in the document set. Every statement that describes its behavior (the percentile correction, the gain warning, the clipping and headroom definitions, the flag set, and the I/Q helper) specifies what it shall do and is not a verified description until the notebook source and version are supplied. (UNV-2) The following external facts are stated without a check against their published text: the tolerances of 47 CFR §73.1545(b), the attribution of the 400 kHz bandwidth and the MPX reference to ITU-R BS.412, and the MAX2837 datasheet figures behind the dynamic-range and SFDR values.

## Regulatory evidence and future research interface

The candidate regulatory coverage/disposition matrix maintained in `00_sdr_sensor_design` includes possible transmitter-noise, PRA, audio/modulation, bandwidth, unwanted-emission and coverage-assessment obligations not implemented by the two admitted screening outputs. This repository may retain candidate methods, reference configurations and feasibility evidence for them, but no such work becomes a current measurand, threshold, validity gate, or compliance decision merely by appearing here. The effective Colombian source versions, amendments, applicability findings and scope dispositions are owned by the RSL and Ctx 00 review record; this document does not maintain an alternate authoritative source inventory. The R0-REG-01 separation of regulatory coverage and admitted outputs was ACCEPTED on 23 November 2026; candidate proposals retain their non-binding status until a controlled scope and requirements decision admits them.

# Part I — Context and architecture

## System Architecture and Design Methodology

- **Purpose and Scope.** This document describes the architecture, measurement framework, and candidate processing algorithms for a Software-Defined Radio (SDR) based FM broadcast screening and compliance-assessment support system. It is intended for:

  - RF engineers designing and deploying sensor nodes;

  - Regulatory bodies evaluating technical adequacy and metrological traceability;

  - Software developers implementing DSP processing pipelines;

  - System operators responsible for calibration, validation, and evidence archiving.

  This document is supporting architecture and measurement guidance, with an optional future assurance framework explicitly outside current scope. It is subject to the Authoritative Project Boundary and the source-role statement of `zV`. The framework addresses the complete monitoring chain with explicit treatment of calibration hierarchy, uncertainty propagation, node health, multi-node coordination, and audit-ready reporting.

- **Regulatory Context.** The **governing jurisdiction for this project is Colombia**, under the ANE framework identified in the approved Project Definition Baseline and `00_sdr_sensor_design` (CNABF / PTNFM within Resolución ANE 105 de 2020 and amendments in force on the Ctx 00 baseline date). The instruments, their editions and clauses, and the measurand or requirement each governs are recorded only in the Regulatory Source List of `00_sdr_sensor_design`. An instrument named in this document that is not admitted there does **not** establish current project applicability, controlling authority, or mandatory limits.

  For each deployment, the applicable regulatory basis shall be explicitly identified in the system configuration, measurement procedure, and reporting policy. All reported measurands, screening comparison outcomes, and technical assessments shall be traceable to the governing rule set, the calibration state of the measurement chain, and the documented processing and decision procedure used to produce the result.[^1]

## Functional Decomposition of the Monitoring System

The architecture figure summarizes the design considerations and identifies the principal hardware and software components and their interconnections.

> **Architecture figure.** The source references `fig:Architecture`, but its figure input is commented out. The diagram source is [`info_sdr_pipeline_zn/Figures/SDRArchitecture.tex`](../info_sdr_pipeline_zn/Figures/SDRArchitecture.tex) (label `fig:Architecture`, caption "Core Architectural Components").

- **RF Front-End (Hardware Layer):** The monitoring node employs a SDR receiver as the antenna-coupled RF front end for operation in the VHF-II broadcast band (87.5–108 MHz). This stage captures incident RF energy, tunes the band of interest, and produces digitized complex baseband samples for downstream processing. A VHF-II antenna interfaces to the SDR input, and an LNA may be added when required to compensate for feedline loss or weak received signals. The suitability of this front end is governed by instantaneous bandwidth, dynamic range, frequency-reference accuracy and stability, noise figure, and gain configuration, since these parameters bound the fidelity of derived compliance measurands.

- **Signal Acquisition and Digitization:** The SDR streams raw complex baseband (I/Q) samples to the embedded host processor through a high-speed USB interface. These samples represent the instantaneous tuned observation bandwidth and permit simultaneous inspection of multiple contiguous FM broadcast channels within a single acquisition window, reducing the need for sequential retuning. The selected sample rate shall be validated on the target platform to ensure sustained operation without dropped samples, taking into account USB throughput, host buffering, and processing load.

- **Software Processing Engine:** The software processing engine implements the end-to-end DSP pipeline for *FM broadcast compliance monitoring*. Its functions may include spectrum estimation, channelization, carrier detection, demodulation, occupancy assessment, feature extraction, alarm generation, and compliance-metric evaluation. The primary output of this layer is not user-traffic recovery, but reported measurands, decision outcomes, and supporting evidence suitable for regulatory review.

- **Data Management and Reporting Layer:** Processed outputs shall be stored in a structured backend using time-stamped records and associated metadata, including frequency, site, station identifier, measurement type, and the comparison states of the Output Package of `00_sdr_sensor_design`. This layer supports historical trend analysis, event review, audit-ready report generation, controlled remote access through an API and monitoring dashboard, and automated notifications when predefined thresholds are exceeded in accordance with the operational monitoring policy.

## Node-Level DSP Pipeline for FM Compliance Monitoring

The compliance monitoring pipeline transforms raw complex baseband observations into reported measurands, decision outcomes, and supporting evidence. However, the technical rigor of such a pipeline implementation is often challenged by the hardware-software interface.

![SDR-based FM broadcast compliance monitoring pipeline](Figures/processing_pipeline.png)

**Processing-pipeline figure.** Candidate SDR-based FM broadcast monitoring pipeline (reference implementation not verified; UNV-1). Raw I/Q samples are processed through six stages, from wideband acquisition and conditioning to reporting and evidence archiving, supporting review by regulatory personnel. Source: [`info_sdr_pipeline_zn/Figures/processing_pipeline.tex`](../info_sdr_pipeline_zn/Figures/processing_pipeline.tex), rendered 2026-12-09.

| **Parameter**                              | **Theoretical**                             | **Practical (HackRF One)**                                                    | **Impact on compliance (affected measurands)**                                                                                                                                                                                                            |
|:-------------------|:-----------------|:---------------------|:---------------------------------------|
| Dynamic range (ENOB-limited)               | 48.2 dB (8-bit)                             | 35–45 dB ($\approx 7$ bit effective)                                          | Insufficient for high-attenuation mask checks. Primary impact: ACLR, field strength.                                                                                                                                                                      |
| SFDR[^tab1-a]                              | $\approx 48$ dBFS                           | 50–55 dBc                                                                     | Limited ability to distinguish weak spurs near strong carriers. Primary impact: ACLR, occupied bandwidth near band edges.                                                                                                                                 |
| I/Q imbalance (scalar correction residual) | $\infty$ mirror rejection (ideal)          | ${<}{-}40$ dBc within $\pm 5$ MHz of cal. tone; degrades at band edges        | Mirror images bias spectral estimates and generate false candidates. Primary impact: carrier frequency estimation, occupied bandwidth. Frequency-dependent; re-calibration required per site channel (see Section “Measurement Capability, Platform Limitations, and Suitability”). |
| LO phase noise                             | ${<}{-}100$ dBc/Hz at 10 kHz offset (ideal) | $-80$ to $-85$ dBc/Hz at 10 kHz offset (stock XO)                             | Broadens spectral estimates and raises close-in noise floor. Primary impact: carrier frequency error, occupied bandwidth edge interpolation. Mitigated by GPSDO with low-phase-noise 10 MHz reference.                                                    |
| Sampling rate (sustained)                  | Up to 20 Msps                               | Reported practical guidance: 10–16 Msps                                       | Deployment rate shall be established by sustained validation on the actual SDR/host configuration; neither the 20 Msps maximum nor the 10–16 Msps guidance is a normative current baseline. Primary impact: acquisition coverage and occupancy scan plan. |
| Frequency reference accuracy               | N/A (XO-dependent)                          | $\pm 20$ ppm (stock XO)                                                       | $\pm 2$ kHz absolute error at 100 MHz; reaches the carrier-frequency compliance tolerance (2000 Hz) and leaves no margin without GPSDO. Primary impact: carrier frequency error.                                                                                                             |

**Table 1.** Theoretical vs. practical hardware performance of the HackRF One for regulatory FM monitoring. Affected measurands are identified to make the table actionable.

[^tab1-a]: Theoretical SFDR is expressed in dBFS (relative to full scale); practical SFDR is expressed in dBc (relative to a carrier tone). These are not directly comparable: a strong in-band carrier raises the apparent SFDR in dBc while the absolute spurious floor in dBm remains constrained by the 8-bit dynamic range. The dBFS figure governs compliance headroom calculations.

*Sources:* Dynamic range and SFDR values based on the MAX2837 datasheet and empirical HackRF One characterization. Phase noise figures are indicative; site measurement is recommended for compliance-critical deployments.

## Closed Monitoring-System Lifecycle

The complete framework forms the following controlled lifecycle:

$$
\boxed{
        \begin{array}{c}
            \text{Functional Architecture}
            \\
            \downarrow
            \\
            \text{Measurand Definition}
            \\
            \downarrow
            \\
            \text{Measurement Procedure}
            \\
            \downarrow
            \\
            \text{Controlled Parameters and Acceptance Gates}
            \\
            \downarrow
            \\
            \text{Validation and Performance Characterization}
            \\
            \downarrow
            \\
            \text{Commissioning and Operational Deployment}
            \\
            \downarrow
            \\
            \text{Observation and Measurement}
            \\
            \downarrow
            \\
            \text{Evidence Preservation}
            \\
            \downarrow
            \\
            \text{Regulatory Assessment}
            \\
            \downarrow
            \\
            \text{Periodic Verification and Surveillance}
            \\
            \downarrow
            \\
            \text{Corrective Action / Revalidation}
            \\
            \circlearrowleft
        \end{array}
    }
$$

The architecture therefore maintains explicit separation among:

$$
\boxed{
        \text{measurement}
        \neq
        \text{measurement validity}
        \neq
        \text{evidence completeness}
        \neq
        \text{procedure validation}
        \neq
        \text{node operational state}
        \neq
        \text{regulatory assessment}
    }
$$

This separation prevents implementation defaults, diagnostic scores, operational alarms, incomplete evidence, or hardware health states from being misinterpreted as regulatory findings.

The resulting framework defines a traceable path from RF acquisition through validated measurement and evidence-backed regulatory assessment while preserving explicit boundaries between automated technical processing and subsequent authorized regulatory action.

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

A measurand-estimation procedure instantiates the Measurement Processing Engine (the node-level processing chain of Part I, Node-Level DSP Pipeline) for a specifically defined quantity. Each procedure shall identify its measurand, required inputs, processing stages, calibration dependencies, validity conditions, quality indicators, uncertainty treatment, and retained evidence.

The procedure defined below provides a candidate/supporting reference implementation for estimating the carrier center frequency of an FM broadcast signal. Carrier center frequency is not a current required measurement output; this procedure does not expand the present occupancy/received-power Requirements Baseline and becomes normative only if that measurand is later explicitly admitted. The HackRF One is used as the reference acquisition platform; consequently, HackRF-specific settings and numerical defaults in this subsection describe only that reference implementation and shall not be interpreted as current baseline requirements unless independently admitted as acceptance criteria.

### Measurand Definition

Within this candidate procedure, the primary estimated quantity is the RF carrier center frequency

$$
\hat{f}_{c}.
$$

When an assigned or nominal channel frequency $f_{\mathrm{assigned}}$ is available, the corresponding carrier-frequency error (frequency offset; not the FM modulation deviation $\Delta f_{\max}$) is

$$
\Delta f_c
    =
    \hat{f}_{c}
    -
    f_{\mathrm{assigned}}.
$$

The measurement record shall distinguish the estimated frequency, frequency-reference correction, estimator-quality indicators, and any subsequent comparison against an applicable frequency tolerance.

### Procedure Inputs

The minimum inputs to the procedure are:

- retained complex baseband samples $x[n]$;

- SDR local-oscillator frequency $f_{\mathrm{LO}}$;

- sampling frequency $f_s$;

- receiver gain and hardware configuration;

- observation start time and acquisition duration;

- assigned or expected channel frequency, when available;

- frequency-reference calibration state and correction;

- applicable acquisition-integrity indicators.

Absolute power calibration is not required solely to estimate carrier center frequency. When calibrated power or power spectral density is reported as an additional measurand, a separately validated amplitude-calibration model shall be applied.

> **Resolution of the two descriptions of this procedure.** The carrier-frequency procedure is described twice: in this Reference Processing Sequence and in the Reference Carrier-Frequency Estimation Procedure (Stages 1–6). Where they differ, the following applies to both: (a) the carrier-frequency estimate does not require absolute amplitude calibration and may be computed in relative units; the calibrated PSD of Stage 3 and the valid calibration record it requires are mandatory only when calibrated power or PSD is reported; (b) a percentile noise baseline estimated from $K$ samples shall be divided by the small-sample factor $c_K(p)$ before it is used for occupancy protection or as a noise floor (Stage 4).

### Reference Processing Sequence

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

Writing $\widetilde{\mathbf{x}}_{\mathrm{IQ}}[n] = [\widetilde{x}_{I}[n],\widetilde{x}_{Q}[n]]^{\mathsf T}$, the corrected complex sample passed to downstream processing is $\widetilde{x}[n] = \widetilde{x}_{I}[n]+j\widetilde{x}_{Q}[n]$.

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

  For carrier-frequency estimation, spectral amplitudes may remain in relative units provided that detection and estimator definitions remain internally consistent. The percentile baseline above is corrected by $c_K(p)$ as stated in Stage 4 (see the resolution note under Procedure Inputs).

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

- occupied-region width $W_{\mathrm{occ}} = f[k_e]-f[k_s];$

- edge midpoint $f_{\mathrm{edge}} = \frac{f[k_s]+f[k_e]}{2};$

- excess-power centroid $f_{\mathrm{cent}}$;

- regional prominence;

- DC-proximity, mirror, clipping, or other artifact indicators.

Gap-closing widths, minimum-region widths, candidate-width ranges, detection margins, prominence thresholds, and deduplication distances are procedure parameters. Their numerical values shall be established through validation.

Any candidate-ranking score is an algorithm-selection mechanism and shall remain distinct from measurement validity or regulatory confidence.

Placeholder checks that do not execute a defined test shall be identified explicitly as unimplemented and shall not contribute to a validity decision.

- **Stage 5: Carrier Center-Frequency Estimation.**

  Stage 5 estimates the center frequency of the selected signal region using multiple complementary estimators.

### Peak-interpolation estimate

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

### Edge-midpoint estimate

$$
\hat{f}_{\mathrm{edge}}
          =
          \frac{
              f_{\mathrm{left}}
              +
              f_{\mathrm{right}}
          }{2}.
$$

where $f_{\mathrm{left}}=f[k_s]$ and $f_{\mathrm{right}}=f[k_e]$ are the frequencies of the first and last bins of the candidate region.

### Excess-power centroid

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

where $\mathcal{R}$ is the set of bins of the selected candidate region and $P_{\mathrm{excess}}(k)$ is the positive linear-power excess of bin $k$ above the noise floor (zero where the bin is below it).

### Estimator-Selection Contract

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

If no authorized estimator satisfies its validity conditions, the carrier-frequency estimate shall be marked unavailable and the measurement shall proceed to the measurement-validity logic with an estimator-failure condition.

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

### Frequency-reference correction

$$
\hat{f}_{c}
          =
          \hat{f}_{\mathrm{raw}}
          +
          \varepsilon_{\mathrm{ref}},
$$

where $\varepsilon_{\mathrm{ref}}$ is obtained from the current frequency-reference calibration state.

  The measured carrier-frequency error (offset from the assigned frequency) is

$$
\Delta f_c
          =
          \hat{f}_{c}
          -
          f_{\mathrm{assigned}}.
$$

### Repeatability assessment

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

### Measurement-uncertainty treatment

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

- estimated carrier center frequency;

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

## Reference-Implementation Parameters and Acceptance Specification

The reference implementation shall distinguish:

1.  externally imposed requirements;

2.  platform constraints;

3.  validated criteria;

4.  implementation defaults;

5.  diagnostic thresholds.

Every parameter shall belong to exactly one authority class. Implementation status is orthogonal to authority class; `UNIMPLEMENTED` shall not be used as an authority class.

- **`EXTERNAL_REQUIREMENT`:** Imposed by an identified external regulatory or measurement source.

- **`PLATFORM_CONSTRAINT`:** Determined by hardware, firmware, driver, or device interface.

- **`VALIDATED_CRITERION`:** Established through documented validation and used in measurement-validity logic.

- **`REFERENCE_DEFAULT`:** Nominal setting for the reference implementation.

- **`DIAGNOSTIC_THRESHOLD`:** Used for warnings, ranking, or diagnostic interpretation.

- **Implementation status `UNIMPLEMENTED`:** Tracked separately from authority class when a mechanism is represented in the design or interface but is not active as a validated measurement mechanism. This status may accompany any applicable authority class.

Each controlled parameter shall identify:

$$
\boxed{
        \text{identifier}
        +
        \text{value}
        +
        \text{units}
        +
        \text{authority class}
        +
        \text{range}
        +
        \text{source/validation}
        +
        \text{version}
    }
$$

Reference parameters may include:

- offset-tuning rule;

- DC separation;

- receiver gain limits;

- warm-up duration;

- FFT lengths;

- averaging counts;

- spectral-window selection;

- baseline percentile;

- baseline smoothing;

- detection margin;

- region-width limits;

- prominence threshold;

- mirror-test tolerance;

- candidate-ranking weights;

- interpolation-validity thresholds;

- repeatability warning limits;

- diagnostic confidence parameters.

## Validation and Performance Characterization of the Measurement Procedure

The carrier-center-frequency procedure shall be validated before its outputs are used as technical support to compliance assessment.

Validation applies to a defined configuration baseline

$$
\mathcal{B}_{\mathrm{meas}}
    =
    \{
    B_{\mathrm{HW}},
    B_{\mathrm{FW}},
    B_{\mathrm{SW}},
    B_{\mathrm{PROC}},
    B_{\mathrm{PARAM}},
    B_{\mathrm{CAL}}
    \}.
$$

### Validation Objectives

Validation shall determine whether the procedure:

1.  produces acceptable carrier-frequency error;

2.  provides adequate repeatability;

3.  correctly detects and selects the intended signal;

4.  identifies invalid or qualified measurement conditions;

5.  behaves predictably when fallback estimators are required;

6.  preserves measurement traceability;

7.  supports an adequate uncertainty model;

8.  rejects or qualifies observations outside the validated domain.

### Declared Validation Domain

The validation domain shall specify at least:

- RF frequency;

- input power;

- SNR;

- sample rate;

- receiver gain;

- modulation condition;

- observation duration;

- frequency-reference state;

- tuning offset;

- adjacent-channel and interference conditions.

It may be represented as a Cartesian product over the declared validation dimensions:

$$
\mathcal{D}_{\mathrm{val}}
    =
    \prod_{q\in\mathcal{Q}_{\mathrm{val}}}\mathcal{X}_q,
$$

where $\mathcal{Q}_{\mathrm{val}}$ indexes every validation dimension listed above and $\mathcal{X}_q$ is its declared set of tested values or conditions. No listed dimension shall be omitted from the domain representation.

Operational measurements outside this domain shall not automatically inherit the validated performance claim.

### Reference Measurement Chain

Validation shall identify:

- reference signal source;

- reference frequency source;

- calibration identifiers;

- reference uncertainty;

- RF interconnection path;

- intermediate RF components;

- environmental conditions where relevant.

Let the reference frequency be

$$
f_{\mathrm{ref}}
$$

with standard uncertainty

$$
u_{\mathrm{ref}}.
$$

### Validation Test Classes

The minimum validation program shall include:

- **V1 — Frequency-Accuracy Characterization:** For observation $i$,

$$
e_i
          =
          \hat{f}_{c,i}
          -
          f_{\mathrm{ref},i}.
$$

Characterize mean error, standard deviation, and maximum absolute error.

- **V2 — Repeatability:** Use repeated independent acquisitions under nominally unchanged conditions.

- **V3 — SNR and Input-Level Sensitivity:** Measure candidate detection, measurement availability, frequency error, fallback rate, and invalidating conditions over the declared signal domain.

- **V4 — Receiver-Gain Robustness:** Identify inadequate-sensitivity, usable-gain, and overload regions.

- **V5 — Offset-Tuning and Frequency-Axis Validation:** Verify invariance of the reconstructed RF frequency under permitted tuning offsets and detect sign, indexing, or double-offset errors.

- **V6 — Modulation-Condition Robustness:** Compare estimator behavior under representative FM modulation conditions.

- **V7 — Adjacent-Signal and Interference Robustness:** Evaluate incorrect candidate selection, merging, carrier bias, edge bias, and centroid displacement.

- **V8 — DC and I/Q Artifact Validation:** Characterize artifact-detection effectiveness and false rejection.

- **V9 — Acquisition-Failure Detection:** Verify controlled clipping, sample-loss, or related integrity failures.

- **V10 — Fallback-Estimator Validation:** Establish the permitted operating domain, error, repeatability, and failure modes of every authorized fallback estimator.

### Performance Metrics

For condition $d$,

$$
P_{\mathrm{det}}(d)
    =
    \frac{
        N_{\mathrm{candidate\ detected}}
    }{
        N_{\mathrm{trials}}
    },
$$

$$
P_{\mathrm{meas}}(d)
    =
    \frac{
        N_{\mathrm{VALID}}
        +
        N_{\mathrm{QUALIFIED}}
    }{
        N_{\mathrm{trials}}
    },
$$

and

$$
P_{\mathrm{invalid}}(d)
    =
    \frac{
        N_{\mathrm{INVALID}}
    }{
        N_{\mathrm{trials}}
    }.
$$

Where false selection is possible,

$$
P_{\mathrm{false\ select}}(d)
    =
    \frac{
        N_{\mathrm{incorrect\ candidate}}
    }{
        N_{\mathrm{trials}}
    }.
$$

`NOT_EVALUABLE` observations shall not be silently removed from performance reporting.

### Measurement-Uncertainty Evaluation

A generic model may be expressed as

$$
\hat{f}_{c}
    =
    f_{\mathrm{obs}}
    +
    \delta_{\mathrm{ref}}
    +
    \delta_{\mathrm{proc}}
    +
    \delta_{\mathrm{bias}}.
$$

Where justified, a combined standard uncertainty may be written as

$$
u_c
    =
    \sqrt{
        u_{\mathrm{ref}}^2
        +
        u_{\mathrm{repeat}}^2
        +
        u_{\mathrm{resolution}}^2
        +
        u_{\mathrm{bias}}^2
        +
        u_{\mathrm{other}}^2
    }.
$$

Covariance terms shall be included when contributions are correlated.

Expanded uncertainty may be expressed as

$$
U=ku_c,
$$

with the coverage factor $k$ reported explicitly (here $k$ is the coverage factor, not the FFT bin index $k$ of the processing sequence).

### Validation States

Criterion-level states are

$$
\{
    \texttt{SATISFIED},
    \texttt{NOT\_SATISFIED},
    \texttt{NOT\_TESTED}
    \}.
$$

Procedure-level states are:

- **`VALIDATED`:** All mandatory criteria are satisfied throughout the declared validation domain.

- **`CONDITIONALLY_VALIDATED`:** All mandatory criteria are satisfied only within an explicitly documented restricted subset of the declared validation domain or under additional recorded operating restrictions.

- **`NOT_VALIDATED`:** One or more mandatory criteria are not satisfied.

- **`VALIDATION_INCOMPLETE`:** One or more mandatory criteria remain untested.

A missing test shall not be interpreted as successful validation. When more than one state applies, the state is the first that holds in the order `NOT_VALIDATED` > `VALIDATION_INCOMPLETE` > `CONDITIONALLY_VALIDATED` > `VALIDATED`; for example, a procedure with one failed criterion and one untested criterion is `NOT_VALIDATED`.

## Operational Monitoring Profile and Deployment Controls

The operational monitoring profile defines how a validated monitoring node is configured, commissioned, operated, supervised, maintained, and withdrawn from service.

Each deployment shall operate under an identified profile

$$
\mathcal{P}_{\mathrm{mon}}.
$$

The profile shall define:

- monitoring purpose and jurisdiction;

- service and frequency range;

- applicable measurands;

- approved hardware;

- software and parameter baseline;

- acquisition policy;

- calibration requirements;

- evidence-retention profile;

- communication and health requirements;

- applicable assessment rules.

### Verification Profile

Each operational monitoring profile shall reference a controlled Verification Profile

$$
\mathcal{P}_{\mathrm{ver}}.
$$

For every measurement capability permitted to enter the routine regulatory-assessment path, $\mathcal{P}_{\mathrm{ver}}$ shall define:

- verification class;

- verification method;

- required reference source;

- verification interval;

- warning interval or warning condition, when applicable;

- mandatory acceptance criteria;

- warning criteria;

- minimum number of valid verification observations;

- treatment of inconclusive verification;

- action required after verification failure;

- action required after verification expiry; and

- Verification Profile identifier and revision.

The interval shall be measured from the latest accepted verification event applicable to the active operational baseline. Let

$$
t_{\mathrm{last\_verify}}
$$

denote the time of the latest accepted verification and let

$$
\Delta t_{\mathrm{ver}}
$$

denote the required interval in the active Verification Profile. The verification becomes overdue when

$$
t_{\mathrm{now}}-t_{\mathrm{last\_verify}}>\Delta t_{\mathrm{ver}}.
$$

A value of $\Delta t_{\mathrm{ver}}$ shall not be supplied by an implementation default unless that value is explicitly authorized by the active Verification Profile. If no applicable active Verification Profile can be resolved, the verification state shall be `VERIFICATION_INCONCLUSIVE` and the affected capability shall not enter the routine regulatory-assessment path.

### Operational Baseline

$$
\mathcal{B}_{\mathrm{op}}
    =
    \{
    B_{\mathrm{HW}},
    B_{\mathrm{FW}},
    B_{\mathrm{SW}},
    B_{\mathrm{PROC}},
    B_{\mathrm{PARAM}},
    B_{\mathrm{CAL}},
    B_{\mathrm{PROFILE}}
    \}.
$$

An unapproved configuration shall not silently inherit the validated status of an approved baseline.

### Commissioning

Commissioning shall verify:

1.  node and hardware identity;

2.  RF-path installation;

3.  receiver configuration;

4.  software/procedure versions;

5.  parameter-set version;

6.  frequency-reference operation;

7.  calibration validity;

8.  time reference;

9.  sample-stream integrity;

10. absence of persistent overload;

11. evidence generation;

12. communication with supervision;

13. successful test observation.

The commissioning states are:

$$
\{
    \texttt{COMMISSIONED},
    \texttt{CONDITIONALLY\_COMMISSIONED},
    \texttt{NOT\_COMMISSIONED}
    \}.
$$

### Node Operational States

- **`OPERATIONAL`:** Approved configuration and mandatory measurement capabilities are available.

- **`DEGRADED`:** Limited capability remains available under explicit qualification.

- **`MAINTENANCE`:** The node is intentionally removed from routine monitoring.

- **`OUT_OF_SERVICE`:** The node shall not produce measurements for routine regulatory assessment.

- **`CONFIGURATION_MISMATCH`:** The active configuration differs from the approved baseline.

### Determination of the Node Operational State

The node state is the first of the following that holds, in this order. `CONFIGURATION_MISMATCH`: the identifier of the active configuration differs from that of the approved baseline. `OUT_OF_SERVICE`: a health condition classified `NODE_BLOCKING` is active. `MAINTENANCE`: an operator action recorded with the state has removed the node from routine monitoring; this state is never inferred from a health condition. `DEGRADED`: a health condition classified `MEASUREMENT_BLOCKING` or `QUALIFYING` is active, and the affected capability is declared by the active monitoring profile. `OPERATIONAL`: otherwise. A condition classified `MEASUREMENT_BLOCKING` or `QUALIFYING` that affects only a capability not declared by the active monitoring profile leaves the node `OPERATIONAL`, because no declared output depends on it, and is recorded with the node state. A condition classified `INFORMATIONAL` does not change the node state. The order and the mapping of health classes to states are defaults of this document.

### Acquisition Policies

Supported policies may include:

- `CONTINUOUS`;

- `PERIODIC`;

- `SCHEDULED`;

- `EVENT_TRIGGERED`;

- `OPERATOR_REQUESTED`.

The active acquisition mode shall be retained with each observation.

### Node Health Model

$$
\mathcal{H}
    =
    \{
    H_{\mathrm{RF}},
    H_{\mathrm{SDR}},
    H_{\mathrm{REF}},
    H_{\mathrm{TIME}},
    H_{\mathrm{HOST}},
    H_{\mathrm{STORE}},
    H_{\mathrm{COMM}},
    H_{\mathrm{SW}}
    \}.
$$

Each health condition shall be classified as:

- `INFORMATIONAL`;

- `QUALIFYING`;

- `MEASUREMENT_BLOCKING`;

- `NODE_BLOCKING`.

### Frequency-Reference Supervision

The frequency-reference state shall be represented as:

$$
\{
    \texttt{REFERENCE\_VALID},
    \texttt{REFERENCE\_DEGRADED},
    \texttt{REFERENCE\_INVALID}
    \}.
$$

A carrier-frequency measurement requiring calibration shall not receive `VALID` status when the reference is `REFERENCE_INVALID`.

### Degraded Operation

Node capability may be represented as

$$
\mathcal{C}_{\mathrm{node}}
    =
    \{
    C_{\mathrm{acquire}},
    C_{\mathrm{frequency}},
    C_{\mathrm{power}},
    C_{\mathrm{store}},
    C_{\mathrm{assess}},
    C_{\mathrm{communicate}}
    \}.
$$

Each capability may independently be available, qualified, or unavailable.

### No Automatic Regulatory Actuation

The system shall not independently establish formal regulatory compliance or non-compliance. This restriction applies even when all measurement, validation, and authorization checks pass.

A node may automatically acquire observations, process measurements, apply configured decision rules, generate evidence-backed alerts, and request review.

It shall not independently initiate enforcement, transmitter control, countermeasures, or other external regulatory actuation solely from an automated assessment result.

### Operational Measurement Eligibility

An observation may enter the routine regulatory measurement path only when all independently controlled lifecycle conditions required for that measurand are satisfied. Define

$$
E_{\mathrm{op}}
    =
    E_{\mathrm{profile}}
    \land
    E_{\mathrm{baseline}}
    \land
    E_{\mathrm{validation}}
    \land
    E_{\mathrm{domain}}
    \land
    E_{\mathrm{node}}
    \land
    E_{\mathrm{cal}}
    \land
    E_{\mathrm{verify}}
    \land
    E_{\mathrm{acq}}.
$$

The predicates shall be evaluated as follows:

- **$E_{\mathrm{profile}}$** True only when an approved operational monitoring profile is active.

- **$E_{\mathrm{baseline}}$** True only when the active hardware, firmware, software, procedure, parameter, calibration, and profile baseline matches an approved operational baseline.

- **$E_{\mathrm{validation}}$** True only when the applicable measurement procedure is `VALIDATED`, or is `CONDITIONALLY_VALIDATED` and the requested observation lies within the explicitly restricted validated domain.

- **$E_{\mathrm{domain}}$** True only when the observation conditions lie within the applicable declared validation domain or an explicitly validated extension.

- **$E_{\mathrm{node}}$** True for `OPERATIONAL` operation when the requested capability is available. For `DEGRADED` operation, it is True only when the requested capability is explicitly available or qualified and the active monitoring profile permits that qualified use. It is False for `MAINTENANCE`, `OUT_OF_SERVICE`, and `CONFIGURATION_MISMATCH`.

- **$E_{\mathrm{cal}}$** True only when all calibration states required by the measurand are current and valid.

- **$E_{\mathrm{verify}}$** True only when the verification state is `VERIFIED`, or `VERIFIED_WITH_WARNING` when the active Verification Profile explicitly permits continued use of the affected capability. It is False for `VERIFICATION_FAILED`, `VERIFICATION_INCONCLUSIVE`, and `VERIFICATION_OVERDUE`.

- **$E_{\mathrm{acq}}$** True only when acquisition conditions satisfy the applicable measurement-acceptance requirements.

The states `NOT_VALIDATED` and `VALIDATION_INCOMPLETE` shall set $E_{\mathrm{validation}}=\mathrm{False}$.

If

$$
E_{\mathrm{op}}=\mathrm{False},
$$

the observation may be retained for diagnostics or other explicitly authorized non-regulatory purposes but shall not enter the routine regulatory-assessment workflow.

## Evidence Management, Audit Trail, and Record Integrity

The evidence subsystem shall preserve the applicable provenance relationships across the lifecycle, including the following sequence when those stages occur:

$$
\boxed{
        \text{Observation}
        \rightarrow
        \text{Processing}
        \rightarrow
        \text{Measurement}
        \rightarrow
        \text{Assessment}
        \rightarrow
        \text{Operational Action}
    }
$$

without silently overwriting earlier records.

### Evidence Object Model

Evidence objects shall include the object types applicable to the observation lifecycle and required by the active evidence-retention profile, drawn from:

- **Observation Record:** Original acquisition and acquisition conditions.

- **Raw Observation Artifact:** Retained I/Q samples or declared retained subset.

- **Derived Processing Artifact:** PSD, baseline, candidate regions, estimator values, and diagnostics.

- **Measurement Record:** Measurand, applicable uncertainty or quality characterization, validity, calibration, and processing provenance.

- **Assessment Record:** Applicable regulatory requirement and decision rule when resolved; otherwise the unresolved-authority evidence or state that prevented resolution; and the assessment result.

- **Review or Action Record:** Authorized review, annotation, escalation, or disposition.

Each object shall have a unique identifier.

### Evidence Relationships

$$
\mathrm{measurement\_id}
    \longrightarrow
    \mathrm{observation\_id},
$$

$$
\mathrm{assessment\_id}
    \longrightarrow
    \mathrm{measurement\_id},
$$

$$
\mathrm{action\_id}
    \longrightarrow
    \mathrm{source\_record\_id}.
$$

The source record shall identify the retained assessment, verification, review, health, or other lifecycle record that triggered the action.

Derived artifacts shall also reference the processing execution that produced them.

### Time Reference

The system shall distinguish:

- acquisition time;

- processing time;

- measurement-record creation time;

- assessment time;

- operator-review or action time.

These shall not be collapsed into a single generic timestamp.

### Raw-I/Q Retention Classes

The monitoring profile may define:

- **`FULL_IQ`:** Complete retained acquisition.

- **`EVENT_IQ`:** I/Q retained for configured events.

- **`WINDOWED_IQ`:** Bounded interval surrounding an event.

- **`DERIVED_ONLY`:** Only approved derived evidence retained.

### Evidence Integrity

For evidence object $E_i$,

$$
h_i
    =
    H(E_i),
$$

where $H(\cdot)$ is an approved cryptographic hash function.

The record shall identify the hash algorithm, value, object identifier, object version, and generation time.

A hash establishes content integrity but does not by itself establish authorship or legal chain of custody.

### Immutability and Supersession

Retained evidence records shall not be silently overwritten.

A revised record shall preserve:

- the original;

- the replacement;

- the relationship between them;

- reason for supersession;

- responsible actor or subsystem;

- transition time.

### Reprocessing and Reinterpretation

Reprocessing the same observation shall generate a new measurement:

$$
M_1\neq M_2.
$$

Reinterpreting an existing measurement under a revised rule shall generate a new assessment while retaining the same measurement reference:

$$
A_1\rightarrow M,
    \qquad
    A_2\rightarrow M.
$$

### Evidence-Completeness States

- **`COMPLETE`:** All evidence required for the record by the active evidence-retention profile exists and applicable integrity checks succeed.

- **`PARTIAL`:** All mandatory evidence exists and applicable integrity checks succeed, but one or more non-mandatory evidence objects expected by the active profile are missing.

- **`INCOMPLETE`:** Mandatory evidence is unavailable.

- **`INTEGRITY_FAILURE`:** One or more mandatory integrity checks fail.

Measurement validity, evidence completeness, and regulatory assessment shall remain independent state domains.

## Regulatory Assessment and Decision Logic

This is a screening/support comparison workflow. For the two admitted outputs the limit, the decision rule, the assessment states, and the record fields are those of the Output Package of `00_sdr_sensor_design`, whose rule for an upper limit is the rule of this subsection; this subsection is guidance for other comparisons. Its states describe technical comparisons for responsible personnel; none is a formal regulatory compliance or non-compliance determination. Measurement validation and lifecycle qualification do not create Compliance-Grade status or require an MQR/MCC framework.

Regulatory assessment begins only after a traceable measurement record has been produced.

The assessment sequence is

$$
\boxed{
        \text{Measurement Record}
        \rightarrow
        \text{Applicability Check}
        \rightarrow
        \text{Regulatory Limit}
        \rightarrow
        \text{Uncertainty Treatment}
        \rightarrow
        \text{Assessment State}
    }
$$

### Assessment Inputs

The assessment input record shall identify the following when available. Any required item that cannot be resolved shall be explicitly marked unresolved so that the applicable unresolved or unavailable assessment state can be produced:

- measurement identifier;

- measurement-validity state;

- evidence-completeness state;

- measured value;

- measurement uncertainty where required;

- measurand definition;

- assigned or authorized channel information where applicable;

- jurisdiction;

- regulatory source;

- regulatory limit;

- decision rule;

- assessment-procedure version.

### Applicability Gate

The assessment layer shall confirm:

1.  jurisdiction;

2.  radio service;

3.  frequency band or channel;

4.  measurand;

5.  transmitter or station class where relevant;

6.  applicable operating conditions;

7.  effective regulatory version.

The applicability gate shall distinguish confirmed non-applicability from unresolved applicability.

If the authoritative applicability conditions have been identified and evaluated, and they demonstrate that the selected regulatory requirement does not apply to the observation, the result shall be

$$
\boxed{\texttt{ASSESSMENT\_NOT\_APPLICABLE}}.
$$

If applicability cannot be established because one or more required authoritative inputs are absent, ambiguous, conflicting, or otherwise unresolved, the result shall be

$$
\boxed{\texttt{ASSESSMENT\_UNRESOLVED}}.
$$

`ASSESSMENT_NOT_APPLICABLE` shall not be used as a substitute for missing applicability evidence. `ASSESSMENT_NOT_APPLICABLE` and `ASSESSMENT_UNRESOLVED` are terminal applicability outcomes for the current assessment evaluation; measurement-validity and evidence-completeness states remain recorded independently and shall not replace either outcome.

### Evidence-Completeness Gate

`COMPLETE` and `PARTIAL` evidence states may proceed to technical comparison because `PARTIAL` denotes only missing non-mandatory evidence. `INCOMPLETE` or `INTEGRITY_FAILURE` evidence shall produce

$$
\boxed{\texttt{ASSESSMENT\_UNAVAILABLE}}.
$$

The evidence-completeness state shall remain recorded independently from the measurement-validity and assessment states.

### Measurement-Validity Gate

`VALID` measurements may proceed to regulatory comparison.

`QUALIFIED` measurements may proceed only when the qualification does not conflict with the applicable decision rule.

`INVALID` or `NOT_EVALUABLE` measurements shall produce

$$
\boxed{\texttt{ASSESSMENT\_UNAVAILABLE}}.
$$

### Decision Rule

For an upper limit $L$, an example conservative rule is

$$
y+U\leq L.
$$

A result may be clearly outside the limit when

$$
y-U>L.
$$

When

$$
y-U
    \leq
    L
    <
    y+U,
$$

the outcome shall be treated as indeterminate unless the applicable authority defines another decision rule.

### Assessment States

The minimum assessment-state model is:

- **`WITHIN_LIMIT`:** The measurement satisfies the applicable limit under the declared decision rule.

- **`OUTSIDE_LIMIT`:** The measurement fails the applicable limit under the declared decision rule.

- **`INDETERMINATE`:** The measurement and uncertainty do not support an unambiguous classification.

- **`ASSESSMENT_UNAVAILABLE`:** The underlying measurement is unsuitable for comparison.

- **`ASSESSMENT_NOT_APPLICABLE`:** The selected regulatory requirement does not apply.

- **`ASSESSMENT_UNRESOLVED`:** Insufficient authoritative information exists to determine the applicable requirement or decision rule.

  For the admitted outputs the states produced are `WITHIN_LIMIT`, `OUTSIDE_LIMIT`, `INDETERMINATE`, `ASSESSMENT_UNAVAILABLE`, and, while no limit is configured, `NOT_CONFIGURED`; `ASSESSMENT_NOT_APPLICABLE` and `ASSESSMENT_UNRESOLVED` are not produced for them.

These states shall not be represented as formal regulatory compliance or non-compliance determinations, legal findings, or enforcement decisions by the system.

### Authorization Boundary

Detection of an RF emission and measurement of its technical characteristics shall remain separate from determination of transmitter authorization.

Absence of a station from a local database shall not independently establish unauthorized operation.

Where authoritative licensing information is unavailable, the system may record

$$
\boxed{\texttt{AUTHORIZATION\_UNRESOLVED}}.
$$

### Alert Generation

Alerts may be generated from assessment or operational states, including:

- repeated `OUTSIDE_LIMIT` assessments;

- persistent `INDETERMINATE` results;

- recurring calibration failures;

- unresolved authorization state.

An alert is an operational notification and shall not constitute automatic regulatory enforcement.

## Periodic Verification, Surveillance, and Revalidation

Validation and commissioning do not establish indefinitely that field performance remains unchanged.

The monitoring lifecycle therefore includes:

$$
\boxed{
        \text{Validation}
        \rightarrow
        \text{Commissioning}
        \rightarrow
        \text{Operation}
        \rightarrow
        \text{Verification}
        \rightarrow
        \begin{cases}
            \text{Continue Operation},\\
            \text{Corrective Action},\\
            \text{Revalidation}.
        \end{cases}
    }
$$

### Verification Classes

- **Routine Operational Check:** Frequent automated or operator-assisted health verification.

- **Intermediate Performance Verification:** Controlled measurement against a known reference.

- **Formal Revalidation:** Structured repetition of relevant validation activities following a material change or performance failure.

### Intermediate Verification

For known reference frequency $f_{\mathrm{ver}}$,

$$
e_{\mathrm{ver}}
    =
    \hat{f}_{c}
    -
    f_{\mathrm{ver}}.
$$

Where frequency-error verification is required by the active Verification Profile, the criterion shall be expressed as

$$
|e_{\mathrm{ver}}|
    \leq
    L_{\mathrm{ver}},
$$

where $L_{\mathrm{ver}}$ shall be taken from the active Verification Profile and shall be traceable to validated performance and the measurement objective.

For repeated verification observations,

$$
\overline{e}_{\mathrm{ver}}
    =
    \frac{1}{R}
    \sum_{r=1}^{R}
    e_{\mathrm{ver},r},
$$

$$
s_{\mathrm{ver}}
    =
    \operatorname{std}
    \{
    e_{\mathrm{ver},1},
    \ldots,
    e_{\mathrm{ver},R}
    \}.
$$

### Verification States

- **`VERIFIED`:** All mandatory criteria are satisfied.

- **`VERIFIED_WITH_WARNING`:** Mandatory criteria remain satisfied but one or more warning conditions are active.

- **`VERIFICATION_FAILED`:** At least one mandatory criterion is not satisfied.

- **`VERIFICATION_INCONCLUSIVE`:** Available evidence is insufficient to evaluate the criteria.

- **`VERIFICATION_OVERDUE`:** The required verification interval has expired.

### Determination of the Verification State

The verification state is the first of the following that holds, in this order: `VERIFICATION_FAILED` (the latest completed verification left a mandatory criterion unsatisfied, until a later verification satisfies it), `VERIFICATION_INCONCLUSIVE` (the latest completed verification had insufficient evidence), `VERIFICATION_OVERDUE` (the interval has expired without a completed verification), `VERIFIED_WITH_WARNING` (the criteria are satisfied and a warning condition is active), and `VERIFIED`. Expiry of the interval is retained as a separate indicator, so that when the state is `VERIFICATION_FAILED` or `VERIFICATION_INCONCLUSIVE` an expired interval remains visible and its obligation is not lost behind the state. All states other than the two `VERIFIED` states make $E_{\mathrm{verify}}$ false.

### Failed-Verification Response

$$
\boxed{
        \text{Failure Detection}
        \rightarrow
        \text{Capability Restriction}
        \rightarrow
        \text{Cause Investigation}
        \rightarrow
        \text{Corrective Action}
        \rightarrow
        \text{Verification}
        \rightarrow
        \text{Return-to-Service Decision}
    }
$$

### Retrospective Impact Assessment

Let

$$
t_{\mathrm{last\_valid}}
$$

denote the most recent acceptable verification and

$$
t_{\mathrm{fail}}
$$

the failure-detection time.

The initial review interval is

$$
\mathcal{T}_{\mathrm{review}}
    =
    [
    t_{\mathrm{last\_valid}},
    t_{\mathrm{fail}}
    ].
$$

Potentially affected measurements shall not be silently deleted or rewritten.

Retrospective states may include:

- `UNAFFECTED`;

- `POTENTIALLY_AFFECTED`;

- `AFFECTED`;

- `REPROCESSED`.

### Return-to-Service Gate

Return to service requires

$$
E_{\mathrm{return}}
    =
    E_{\mathrm{corrective}}
    \land
    E_{\mathrm{baseline}}
    \land
    E_{\mathrm{validation}}
    \land
    E_{\mathrm{cal}}
    \land
    E_{\mathrm{verify}}
    \land
    E_{\mathrm{evidence}}.
$$

For this gate, $E_{\mathrm{corrective}}$ is True only when the required corrective-action record is complete and its closure is authorized; $E_{\mathrm{baseline}}$, $E_{\mathrm{validation}}$, $E_{\mathrm{cal}}$, and $E_{\mathrm{verify}}$ shall use the explicit state mappings defined for operational eligibility; and $E_{\mathrm{evidence}}$ is True only when the required return-to-service evidence state is `COMPLETE`. Successful corrective action alone shall not restore an affected capability.

Only when

$$
E_{\mathrm{return}}=\mathrm{True}
$$

may the affected capability return to its approved operational state. A successful return-to-service decision does not by itself make a later observation eligible; each observation shall still satisfy $E_{\mathrm{op}}$.

### Revalidation Scope

Revalidation shall be classified as:

- **No Revalidation Required:** The validated chain is unchanged and post-correction verification confirms restoration.

- **Targeted Revalidation:** An identifiable subset of measurement functions or operating conditions is affected.

- **Full Revalidation:** The fundamental measurement model, hardware path, calibration method, estimator architecture, validity logic, or claimed operating domain has changed materially.

### Lifecycle-State Separation

The framework shall maintain independently:

$$
\boxed{
        \begin{array}{ll}
            \text{Procedure validation}
            &
            \{
            \texttt{VALIDATED},
            \texttt{CONDITIONALLY\_VALIDATED},
            \texttt{NOT\_VALIDATED},
            \texttt{VALIDATION\_INCOMPLETE}
            \}
            \\[2ex]
            \text{Node operation}
            &
            \{
            \texttt{OPERATIONAL},
            \texttt{DEGRADED},
            \texttt{MAINTENANCE},
            \texttt{OUT\_OF\_SERVICE},
            \texttt{CONFIGURATION\_MISMATCH}
            \}
            \\[2ex]
            \text{Verification}
            &
            \{
            \texttt{VERIFIED},
            \texttt{VERIFIED\_WITH\_WARNING},
            \texttt{VERIFICATION\_FAILED},
            \texttt{VERIFICATION\_INCONCLUSIVE},
            \texttt{VERIFICATION\_OVERDUE}
            \}
            \\[2ex]
            \text{Measurement validity}
            &
            \{
            \texttt{VALID},
            \texttt{QUALIFIED},
            \texttt{INVALID},
            \texttt{NOT\_EVALUABLE}
            \}
            \\[2ex]
            \text{Evidence}
            &
            \{
            \texttt{COMPLETE},
            \texttt{PARTIAL},
            \texttt{INCOMPLETE},
            \texttt{INTEGRITY\_FAILURE}
            \}
            \\[2ex]
            \text{Regulatory assessment}
            &
            \{
            \texttt{WITHIN\_LIMIT},
            \texttt{OUTSIDE\_LIMIT},
            \texttt{INDETERMINATE},
            \texttt{ASSESSMENT\_UNAVAILABLE},
            \texttt{ASSESSMENT\_NOT\_APPLICABLE},
            \texttt{ASSESSMENT\_UNRESOLVED}
            \}
        \end{array}
    }
$$

No state shall be inferred automatically from another unless an explicit transition rule has been defined. The rules for the node and verification states are those stated with their definitions; the measurement-validity state of the admitted outputs follows the matrix of `zV`.

### Reference Carrier-Frequency Estimation Procedure

The processing pipeline is specified for estimating the carrier center frequency of an FM broadcast signal from complex baseband samples acquired with a HackRF One software-defined radio receiver. The implementation is organized as six sequential stages. The pipeline is explicitly designed to retain intermediate quantities so that spectral estimates, candidate selection, carrier estimates, and confidence scores remain auditable and can be reinterpreted if calibration metadata are updated.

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

  1.  *DC-spike mitigation.* The notebook removes residual DC contamination by processing the signal in non-overlapping FFT blocks of length $N_{\mathrm{DC}}=4096$ by default. For each complete block, the spectrum is FFT-shifted, a symmetric guard region centered on the DC bin is identified, and the guarded samples are replaced by interpolated amplitude and phase derived from the adjacent non-guard context bins. With guard width $N_{\mathrm{guard}}=5$ and interpolation context $N_{\mathrm{ctx}}=4$, the guarded frequency span recorded in metadata is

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

For $K=16$ and $p=0.10$, $c_K=0.1649$: the provisional baseline lies $7.8$ dB below the noise mean. The population value $-\ln(1-p)=0.105$ ($9.8$ dB) holds only as $K\to\infty$ and is not used. The provisional baseline shall be divided by $c_K(p)$ before the occupancy-protection comparison and before it is used as a noise floor. Without this correction, noise-only bins exceed the uncorrected baseline by about $7.8$ dB on average and are masked as occupied by the 6 dB rule. A different sample-percentile rule has a different $c_K$; the rule and the factor are recorded with the procedure parameters, and the notebook’s rule is unverified (UNV-1). A time percentile also cannot remove a continuously transmitting FM station, so this baseline is a supporting estimate for the carrier pipeline; the admitted occupancy output uses the receiver noise-response template and cross-channel floor of `00_sdr_sensor_design`.

The Stage 2 output therefore contains:

- the DC-corrected and I/Q-corrected sample stream,

- the inclusive DC guard-band width,

- I/Q imbalance diagnostics,

- a *relative* frequency-dependent noise-floor estimate `noise_floor_relative_db`,

not yet a calibrated $\mathrm{dBm/Hz}$ baseline.

- **Stage 3: Spectral Estimation.** Stage 3 computes the calibrated wideband power spectral density used by the downstream detector and carrier estimator. Calibration is mandatory only when calibrated power or PSD is reported; for the carrier-frequency estimate alone the same stage may run in relative units (resolution note under Procedure Inputs). The implementation requires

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

The resulting average is first represented in $\mathrm{dBFS/Hz}$, then converted to calibrated $\mathrm{dBm/Hz}$ using the active amplitude-calibration record for the recorded receiver-gain state, amplifier state, frequency, and defined measurement reference plane:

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

**99% occupied-bandwidth estimation (part of Stage 4; Stage 4 continues after it).**

  The Stage 4 threshold-region width $W_{\mathrm{region}}$ is a candidate-detection quantity and shall not be used as the regulatory occupied-bandwidth measurand.

  For every candidate accepted for occupied-bandwidth evaluation, define an analysis-bin set $\mathcal{K}$ containing the detected candidate region and its existing left and right Stage 4 shoulder intervals. Let

$$
\Delta f_{\mathrm{bin}}=\frac{f_s}{N_{\mathrm{FFT}}}.
$$

Because Stage 3 returns power spectral density in $\mathrm{dBm/Hz}$, convert the calibrated PSD and calibrated noise floor to linear spectral-density units:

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

  The Stage 4 candidate center frequency stored in the candidate object is *the edge midpoint*, not the peak-bin frequency and not the centroid. A bandwidth-out-of-range flag is raised when

$$
W_{\mathrm{region}} \notin [40\,\text{kHz},\,400\,\text{kHz}].
$$

A candidate is considered a valid carrier only when it is not marked as an artifact, is not in DC proximity, is not width-rejected, and has

$$
\Pi \ge 10\,\text{dB}.
$$

The notebook includes three artifact checks:

  1.  *DC proximity:* on the RF frequency axis defined by Stage 3, the zero-baseband-frequency artifact is centered at $f_{\mathrm{LO}}$, not at $f_{\mathrm{target}}$. Stage 4 shall therefore evaluate DC proximity about $f_{\mathrm{LO}}$ using the Stage 2-derived DC guard width $W_{\mathrm{DC}}$ (or an explicitly equivalent recorded guard). A test centered on $f_{\mathrm{target}}$ shall not be used for an offset-tuned acquisition.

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

  - **WBFM-aware repeatability diagnostic.** Legacy per-frame instantaneous frequency statistics are intentionally disabled in the current notebook because they are not physically meaningful for WBFM carrier-center estimation. The fields `frame_frequency_estimates_hz`, `frame_std_hz`, `frame_mean_hz`, and `frame_inconsistency_flag` are retained for compatibility but are set to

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

  - **Final estimator selection.** The notebook selects the final raw estimate as follows. This order (and the same cascade used for block repeatability) is the proposed content of the estimator-selection contract $\mathcal{S}_{\text{est}}$; it does not apply while no validated contract exists (Estimator-Selection Contract):

    1.  use the peak-parabolic estimate if valid;

    2.  otherwise use the centroid if finite;

    3.  otherwise use the edge midpoint.

    A fallback flag and a fallback-reason string are emitted whenever the peak-parabolic estimate is invalid.

  - **Frequency correction and deviation.** The final calibrated estimate is

$$
\hat{f}_{\mathrm{cal}}
            =
            \hat{f}_{\mathrm{raw}} + \varepsilon_{\mathrm{ref}},
$$

where $\varepsilon_{\mathrm{ref}}$ is the residual frequency-calibration correction supplied through `FrequencyCalibration` (the same quantity as in Frequency-reference correction, Part II). No additional offset-tuning subtraction is applied in Stage 5 because the Stage 3 axis is already expressed in RF frequency by adding $f_{\mathrm{LO}}$ to the baseband frequency grid.

The reported carrier-frequency error (offset from the assigned frequency) is

$$
\Delta f_c = \hat{f}_{\mathrm{cal}} - f_{\mathrm{target}},
$$

where $f_{\mathrm{target}}$ is the target channel frequency; when it is the assigned frequency, $f_{\mathrm{target}}=f_{\mathrm{assigned}}$ and $\Delta f_c$ is the quantity of Measurand Definition.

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

- **Stage 6 — Confidence Scoring and Result Assembly.** The notebook computes a composite confidence scalar

$$
C\in[0,1]
$$

from six normalized sub-scores:

$$
C
      =
      0.25\,c_{\mathrm{agree}}
      +
      0.25\,c_{\mathrm{block}}
      +
      0.15\,c_{\mathrm{geom}}
      +
      0.15\,c_{\mathrm{region}}
      +
      0.10\,c_{\mathrm{margin}}
      +
      0.10\,c_{\mathrm{cal}}.
$$

The six sub-scores are defined exactly as follows.

  - **Agreement score $c_{\mathrm{agree}}$.** The notebook computes the method spread as the range of the finite values among

$$
\hat{f}_{\mathrm{peak}},\quad
            \hat{f}_{\mathrm{cent}},\quad
            \hat{f}_{\mathrm{edge}},
$$

and then sets

$$
c_{\mathrm{agree}}
            =
            \exp\!\left(
            -\left(
            \frac{\Delta f_{\mathrm{spread}}}{1500\,\text{Hz}}
            \right)^2
            \right).
$$

- **Block-repeatability score $c_{\mathrm{block}}$.** Using the Stage 5 block-repeatability standard deviation,

$$
c_{\mathrm{block}}
            =
            \exp\!\left(
            -\left(
            \frac{\sigma_{\mathrm{block}}}{500\,\text{Hz}}
            \right)^2
            \right).
$$

- **Peak-geometry score $c_{\mathrm{geom}}$.** This score combines the local parabolic-peak prominence and the absolute sub-bin offset:

$$
c_{\mathrm{geom}}
            =
            \operatorname{clip}\!\left(
            \frac{\Pi_{\mathrm{local}}}{2\,\text{dB}},\,0,\,1
            \right)
            \cdot
            \exp\!\left(
            -\left(
            \frac{|\delta|}{0.7}
            \right)^4
            \right).
$$

- **Region-definition score $c_{\mathrm{region}}$.** The score starts at $1$ and is multiplied by $0.7$ for each missing edge, multiplied by another $0.7$ if the threshold-region width $W_{\mathrm{region}}$ lies outside the notebook ideal interval

$$
[80\,\text{kHz},\,250\,\text{kHz}],
$$

and finally multiplied by the asymmetry penalty

$$
\exp\!\left(
            -\left(
            \frac{|\,\hat{f}_{\mathrm{edge}}-\hat{f}_{\mathrm{cent}}\,|}
            {5000\,\text{Hz}}
            \right)^2
            \right).
$$

- **Baseline-margin score $c_{\mathrm{margin}}$.** The Stage 5 peak-above-baseline margin is mapped as

$$
c_{\mathrm{margin}}
            =
            \operatorname{clip}\!\left(
            \frac{\Pi_{\mathrm{baseline}} - 6\,\text{dB}}{10\,\text{dB}},
            0,1
            \right).
$$

- **Calibration score $c_{\mathrm{cal}}$.** The calibration-quality term is

$$
c_{\mathrm{cal}}
            =
            \exp\!\left(
            -\left(
            \frac{u_{\mathrm{cal}}}{1000\,\text{Hz}}
            \right)^2
            \right).
$$

The Stage 6 quality-flag word is assembled from the carrier estimate, the preprocessing result, and the acquisition result. The notebook may set:

  - `DC_PROXIMITY`,

  - `IQ_RESIDUAL`,

  - `IQ_RESIDUAL_UNVERIFIED`,

  - `LOW_SNR` when the peak-referenced $\mathrm{SNR}_{\mathrm{peak}}<10$ dB (diagnostic; not a release criterion),

  - `GAIN_SATURATION` when raw-sample clipping was detected (alias of the canonical `ADC_CLIP`),

  - `HEADROOM_LOW` when $H_{\mathrm{ADC}}<6$ dB and `ADC_CLIP` is not raised,

  - `BLOCK_REPEATABILITY`,

  - `METHOD_DISAGREEMENT`,

  - `FALLBACK_ESTIMATOR_USED`,

  - `AGC_STATE_MISSING`,

  - `HARMONIC_UNVERIFIED`,

  - `UNCALIBRATED_REFERENCE`.

  A reference is treated as uncalibrated when the reference-source field is empty or one of {`uncalibrated`, `unknown`, `none`}, or when the calibration-state identifier is empty or one of {`default`, `unknown`, `none`}.

  When more than one flag is set on the same measurement record, the record shall log all set flags. For the admitted outputs the primary reported reason is selected by the rule of the Admitted-Output Validity Matrix of `zV` (the first active flag, in table order, of the class that fixed the state), and suppression follows that matrix. For other measurands the reason field shall list the set flags in the order `GAIN_SATURATION`, `HEADROOM_LOW`, `AGC_STATE_MISSING`, `LOW_SNR`; this ordering selects the primary reported reason and does not by itself make a diagnostic flag a suppression criterion. In particular, the notebook $6$ dB headroom diagnostic shall not become a universal current-baseline rejection threshold solely by appearing in this flag list. For current FM occupancy release, `LOW_SNR` is informational only. Release of the Free state is governed by OCC-002 as defined in `00_sdr_sensor_design`: Free requires a valid observation with no detection, a release margin $M_c=P_{\mathrm{req},c}-P_{nf,c}\ge 10$ dB computed from the channel-integrated noise level, and a detection threshold not above $P_{\mathrm{req},c}$. That document holds the single statement of the ANE basis for the 10 dB value; this document does not restate it. The peak-referenced $\mathrm{SNR}_{\mathrm{peak}}$ of Stage 4 is not interchangeable with the channel-integrated quantities used there.

  When `HARMONIC_UNVERIFIED` is applicable under the active measurand or site-validation procedure of a non-admitted measurand, the affected output shall be suppressed and the suppression shall be recorded with the flag and the governing deployment-site assessment. On the two current occupancy/power screening outputs the flag is informational (`zV`) and does not suppress them. Under the optional future framework, regulatory-purpose outputs whose qualification requires the harmonic test remain suppressed until that test has been implemented and validated for the site and the site assessment has been archived.

  The flag may be cleared only when the harmonic test has been implemented and validated against a synthetic intermodulation case, and the validation record has been archived under the site’s evidence retention policy. The validation record shall state the test vector, the expected outcome, and the observed outcome.

  Where AGC is admitted under the optional future framework, a measurement record carrying the `AGC_STATE_MISSING` flag shall not be used for calibrated received power reporting. The suppression shall be recorded in the measurement record together with the flag, and the underlying acquisition shall be retained as evidence under the applicable retention policy. The `AGC_STATE_MISSING` flag shall be set automatically by the acquisition stage whenever AGC is enabled and the AGC state has not been recorded and timestamped for every sample block. In the current baseline AGC is not admitted: AGC enabled raises `CONFIG_INVALID` (`zV`), and `AGC_STATE_MISSING` is informational.

  The capability-class gate in this paragraph applies only when the optional future capability-classification framework has been activated by the documented scope change required by the Authoritative Project Boundary. It shall not be a current record-finalization condition for the two admitted occupancy/power screening outputs, whose release is governed by the Admitted-Output Validity Matrix of `zV`.

  Within the optional future framework, the declared capability class of each measurand (Compliance-Grade, Conditional Compliance-Grade, Screening-Grade, or Unsupported) shall be recorded in the measurement metadata. A measurand whose runtime state is `Screening-Grade` may be retained in the measurement record as screening evidence, but it shall be suppressed from formal regulatory-purpose decision outputs and shall not produce a compliance determination. A measurand whose declared class is `Unsupported` shall be suppressed from the applicable result output and logged with the value `UNSUPPORTED` and the reason. A Conditional Compliance-Grade measurand carries Screening-Grade restrictions and is not propagated to the future formal-decision path; it may enter the screening and alerting path. Suppressed measurands shall not be propagated to that formal-decision path and shall not produce a compliance determination.

  Within the optional future capability-classification framework, when a measurand is suppressed by the capability-class gate and the suppression affects an active compliance case or an open alert, the system shall generate a state-change notification to the responsible operator. The notification shall record the measurand, the node, the affected case or alert identifier, the reason for suppression, and the timestamp. Suppression without notification is not permitted for any measurand that is currently referenced by an open case or alert.

  Before a current screening result leaves Stage 6, the result assembly shall attach the uncertainty or quality evidence required by its active validated procedure together with the applicable calibration, reference-source, and validity metadata. Capability-state and MCC-linked metadata are required only when the optional future capability-classification framework is active.

  Stage 6 shall not assign the authoritative combined standard uncertainty $u_c$, effective degrees of freedom $\nu_\mathrm{eff}$, coverage factor $k$, expanded uncertainty $U$, or final uncertainty-budget status.

  The Stage 6 output is a measurement-and-evidence record. Current-project records may proceed to screening reporting and personnel review without a `COMPLETE` formal-decision `UncertaintyBudget`, subject to the uncertainty/quality characterization required by their active screening procedure. Propagation to the optional future compliance-decision layer requires the uncertainty-budget procedure in Section “Uncertainty Budget and Reporting” to have produced a `COMPLETE` controlled `UncertaintyBudget` for the measurand.

  The final Stage 6 result package described below belongs to this reference carrier-frequency/support pipeline. It does not redefine the two required current-project outputs established by the Current Practical Capability Baseline. Fields associated with non-admitted measurands are candidate or supporting outputs unless later admitted through the versioned Requirements Baseline.

  - the calibrated carrier estimate and its deviation from target,

  - SNR, threshold-region width $W_{\mathrm{region}}$, 99% occupied bandwidth $B_{99}$, occupied-bandwidth boundaries $f_L,f_H$, edge bandwidth, and noise-floor-at-peak,

  - the full confidence breakdown,

  - DC and I/Q diagnostics,

  - Stage 5 estimator details and disagreement fields,

  - FFT and averaging metadata,

  - calibration metadata and reference source,

  - measured ADC headroom $H_{\mathrm{ADC}}$ and the `ADC_CLIP`/`HEADROOM_LOW` validity state,

  - the uncertainty-evidence bundle required by Section “Uncertainty Budget and Reporting”,

  - the capability class, when the optional future classification framework is active, and any applicable suppression flags,

  - an observation-window duration.

  When Stage 6 is supplied with explicit Stage 3 FFT size and averaging-frame count, the observation window is computed as

$$
T_{\mathrm{obs}}
      =
      \frac{N_{\mathrm{FFT}}\,M}{f_s};
$$

otherwise it defaults to the retained acquisition length divided by the sample rate.

# Part III — Future assurance framework

## Classification Framework

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework. The capability-classification obligation itself is part of this optional future framework and is not a current system requirement unless explicitly admitted through that scope change.

The SDR monitoring system shall classify each measurand based on hardware-constrained measurement quality. This classification dictates permissible regulatory use and defines required validation, calibration, and uncertainty characterization.

Four capability classes are defined:

- **Compliance-Grade.** The measurand may be used directly to support formal regulatory compliance determinations, provided that all calibration, validation, and uncertainty requirements specified in this document are satisfied. The hardware platform, processing implementation, and end-to-end measurement chain have been validated to meet the applicable regulatory tolerance and uncertainty limits.

- **Screening-Grade.** The measurand may be used for anomaly detection, event screening, situational awareness, or preliminary assessment, but it shall not be used as the sole basis for a formal non-compliance determination without corroboration from a compliance-grade measurement or independent validation. Screening-grade measurements may trigger alerts, operator review, or deployment of higher-capability instrumentation, and may supply technical evidence for personnel review, without independently establishing formal compliance or non-compliance.

- **Conditional Compliance-Grade.** The measurand is potentially capable of reaching Compliance-Grade status on the deployed hardware platform, but the required qualification has not yet been completed or certified. This class is a qualification state, not a formal-decision-eligible state. Records acquired while the measurand remains Conditional Compliance-Grade shall have the same regulatory-use restrictions as Screening-Grade records. The measurand shall transition to Compliance-Grade only after all mandatory requirements in the applicable Measurand Qualification Register (MQR) entry have been independently validated and a valid Measurand Capability Certificate (MCC) has been issued for the applicable hardware and configuration. No MCC is required for this class; an MCC is required only for Compliance-Grade. These preconditions belong only to the optional future certification proposal; they are not current project requirements.[^2]

- **Unsupported.** The measurand cannot be reliably estimated with the deployed hardware configuration. The output shall be suppressed by the Capability Validation & Suppression Gate defined in [Section “FM Measurement Catalogue and Traceability Requirements”](#fm-measurement-catalogue-and-traceability-requirements) and flagged `UNSUPPORTED` in the measurement record. Attempting to measure an unsupported quantity may produce outputs that are numerically valid but metrologically meaningless or systematically biased beyond correction; such outputs shall not be released.

## Measurand Qualification Register and MCC Contract

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

For every measurand classified as Conditional Compliance-Grade, the system shall maintain a controlled Measurand Qualification Register (MQR). The MQR shall provide the authoritative qualification contract for transition to Compliance-Grade status.

For each applicable measurand, the MQR shall identify at minimum:

- measurand identifier and applicable hardware configuration;

- required calibration state and calibration records;

- required hardware augmentation, where applicable;

- required validation or characterization procedure;

- applicable acceptance criterion or a reference to the controlled procedure defining that criterion;

- maximum permissible measurement uncertainty, or a reference to the governing regulatory profile defining that limit;

- required evidence artifacts;

- validation result;

- validation authority or responsible technical role;

- validity interval or re-evaluation condition; and

- conditions requiring suspension or revocation of the qualification.

A Measurand Capability Certificate (MCC) shall be issued only when all mandatory requirements in the applicable MQR entry have been demonstrated as satisfied. The MCC shall contain at minimum:

- unique MCC identifier;

- measurand identifier;

- hardware platform and configuration identifier;

- applicable MQR revision;

- supporting calibration and validation record identifiers;

- authorized transition to Compliance-Grade;

- issue date and validity state;

- expiry or re-evaluation condition, where applicable; and

- issuing or approving technical role.

If any mandatory qualification requirement is not demonstrated, expires, becomes invalid, or is affected by a configuration change requiring revalidation, the MCC shall not authorize Compliance-Grade use. New measurement records acquired while qualification is invalid shall be classified as Conditional Compliance-Grade or Screening-Grade according to the applicable MQR state and shall remain ineligible for formal compliance decisions until qualification is restored.

## Uncertainty Budget Contract

The detailed formal-decision budget contract below is optional future assurance. Its uncertainty contributors, calibration evidence, coverage information, and re-evaluation triggers remain useful screening/support guidance; current screening does not require an MQR or MCC.

Every measurand entering the formal compliance-decision path shall have an associated measurement uncertainty evaluation appropriate to the reported result and the governing measurement procedure.

The uncertainty record shall identify at minimum:

- measurand and measurement result;

- relevant uncertainty contributors;

- standard uncertainty assigned to each contributor;

- treatment of correlation, where applicable;

- combined standard uncertainty $u_c$;

- coverage factor $k$, where expanded uncertainty is used;

- expanded uncertainty $U = k u_c$, or the alternative uncertainty quantity explicitly required by the governing procedure;

- coverage interpretation associated with the reported uncertainty;

- calibration and validation records supporting the uncertainty components;

- uncertainty-budget revision; and

- conditions requiring re-evaluation.

The applicable regulatory profile, MQR entry, or controlled measurement procedure shall identify any maximum allowable uncertainty, required coverage convention, and re-evaluation interval applicable to the regulatory decision. A measurement shall not enter the formal compliance-decision path when the required uncertainty evaluation is absent, expired, invalidated by configuration change, or incompatible with the applicable measurement procedure.

Re-evaluation of the uncertainty budget shall also be required when a material change occurs in the receiver chain, calibration state, reference source, processing implementation, measurement procedure, or another contributor capable of changing the uncertainty result.

## Compliance Decision Logic Contract

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

Each formal compliance decision shall record at minimum:

- measured value $x$;

- applicable reference value or limit $T$;

- reported uncertainty quantity $U$ or the uncertainty quantity required by the selected decision rule;

- applicable regulatory profile and rule identifier;

- limit type;

- decision-rule version; and

- final decision state.

The canonical formal decision states are `COMPLIANT`, `NON_COMPLIANT`, `UNCERTAIN`, and `UNABLE_TO_CONCLUDE`. `UNRESOLVED`, used in the escalation rules below, is not a decision state: it is an escalation status recorded with an `UNCERTAIN` decision that repeated measurement did not resolve.

The controlled regulatory profile shall select the decision rule authorized for each measurand. If the criterion, limit, required uncertainty quantity, or decision rule cannot be uniquely resolved, the result shall be `UNABLE_TO_CONCLUDE`; no compliance conclusion shall be inferred from an undefined criterion.

The following guard-band rule, identified as `GB-01`, is available when explicitly selected by the applicable regulatory profile or controlled measurement procedure.

*Upper-limit criterion.* For a requirement of the form $x \leq T$:

$$
x + U \leq T \Rightarrow \texttt{COMPLIANT},
    \qquad
    x - U > T \Rightarrow \texttt{NON\_COMPLIANT},
$$

with all remaining cases classified as `UNCERTAIN`.

*Lower-limit criterion.* For a requirement of the form $x \geq T$:

$$
x - U \geq T \Rightarrow \texttt{COMPLIANT},
    \qquad
    x + U < T \Rightarrow \texttt{NON\_COMPLIANT},
$$

with all remaining cases classified as `UNCERTAIN`.

*Two-sided deviation criterion.* For a requirement of the form $|x-x_{\mathrm{ref}}| \leq T$:

$$
|x-x_{\mathrm{ref}}| + U \leq T \Rightarrow \texttt{COMPLIANT},
$$

$$
|x-x_{\mathrm{ref}}| - U > T \Rightarrow \texttt{NON\_COMPLIANT},
$$

with all remaining cases classified as `UNCERTAIN`.

An `UNCERTAIN` result shall not be converted to `COMPLIANT` or `NON_COMPLIANT` solely because the uncertainty interval is considered small. A later formal decision may be issued only after additional valid evidence or a repeated measurement satisfies the selected decision rule.

When another decision rule is required by regulation, license condition, measurement standard, or approved controlled procedure, that rule shall take precedence over `GB-01`. The regulatory profile shall identify the rule unambiguously, and the decision record shall retain its identifier and revision.

## Capability Classification by Primary Measurand

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

Table 2 summarizes an optional future capability classification for a broader measurand catalogue when the monitoring node is implemented using the HackRF One SDR receiver. The classification reflects the limitations imposed by the 8-bit ADC (effective $\approx 7$ bits, $\approx 42$ dB dynamic range), $\pm20$ ppm uncalibrated frequency reference, front-end linearity, and noise floor characteristics described in Section “Measurement Capability, Platform Limitations, and Suitability”.

Within that optional future framework, the classification is a *baseline*. A node reaches Compliance-Grade for a given measurand only when:

1.  every mandatory precondition listed for that measurand in Table 2 has been implemented;

2.  each precondition has been independently validated by a competent party other than the implementer; and

3.  a current *Measurand Capability Certificate* (MCC) covering that measurand has been issued and stored in the evidence layer.

For a measurand whose baseline capability classification is not Unsupported, the absence of a valid MCC removes Compliance-Grade eligibility: the measurand is Conditional Compliance-Grade if its baseline class is Compliance-Grade or Conditional Compliance-Grade, and Screening-Grade otherwise; in either case its records carry the regulatory-use restrictions of Screening-Grade. A measurand whose baseline classification is Unsupported shall remain Unsupported until that baseline classification has been formally revised after the stated reclassification criteria have been satisfied.

The MCC shall be issued by one of the following:

- an accredited calibration laboratory whose scope covers the applicable measurand and frequency band; or

- an internal competence role whose competence criteria are documented in the quality-management system and whose independence from the deployment team is demonstrated.

An internal competence role is acceptable only when its competence criteria are documented in the deploying organization’s quality manual, the quality manual is referenced by number and revision in the MCC, and the role is organisationally separated from the deployment and operations teams. Internal-role MCCs shall be co-signed by a technical reviewer who is independent of the issuing role.

Each MCC shall record at minimum:

- node identifier and hardware configuration;

- the measurand and the capability class being attested;

- the list of preconditions satisfied, each with a reference to the validation evidence;

- the uncertainty value associated with the measurand under the current calibration state;

- the issuing party, the date of issue, and the validity period;

- the conditions that trigger early renewal.

MCC validity is time-bounded. The default validity period is twelve months. The twelve-month default is provisional and shall be justified in the MCC with reference to the frequency-reference holdover characteristics, the front-end drift characteristics, and the applicable regulatory framework’s calibration interval. Where any of these is stricter, the stricter interval shall apply. Early renewal is mandatory whenever: a Tier 1 or Tier 2 calibration is performed; a hardware component of the receive chain is changed; a software change affects a stage that contributes to the measurand; or a site condition changes in a way that affects a Type B uncertainty contributor. The MCC identifier shall be recorded in the metadata of every measurement record produced under that certificate. Expiry or revocation of an MCC reverts the affected measurand to Screening-Grade.

Issued certificates shall be recorded in a controlled registry maintained by the issuing party. The registry shall provide a query interface that the monitoring system can use to verify the validity of a certificate identifier before relying on it. The registry shall be append-only and shall record issue, renewal, revocation, and expiry events with timestamps. Certificates whose identifiers are not present in the registry, or whose validity period has lapsed, shall be treated as invalid.

An optional future MCC template, not required for current screening, is provided in Annex A.

For Unsupported measurands, the listed factors are hardware-imposed disqualifying limitations that cannot be resolved by calibration or software alone; the required platform capability is stated to guide upgrade decisions. For Screening-Grade measurands, the listed items are, under the optional future framework, mandatory qualifications that must be satisfied before the measurand output is used for any monitoring purpose; they do not change the release of an admitted output, which follows `zV`.

| **Measurand**                           | **Capability Class**             | **Qualification, Preconditions, or Limiting Factors**[^tab2-a]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|:-------------------|:---------------------|:---------------------------------------------------------|
| Carrier Frequency Error[^tab2-b]        | **Screening-Grade**              | External GPSDO required as the sole path to compliance-grade; post-hoc calibration alone is insufficient to correct in-situ thermal drift. Tier 1 calibration of frequency reference mandatory. Residual uncertainty shall be characterized and reported. Measurements acquired without a locked GPSDO shall be flagged `UNCALIBRATED_REFERENCE` and treated as screening-grade regardless of other configuration.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Calibrated Received Power               | **Screening-Grade**              | The active receiver gain state and amplifier state shall be recorded for the acquisition. If AGC is admitted and enabled, its state shall additionally be recorded and timestamped for every sample block; measurements acquired with AGC enabled but without this metadata shall not be used for power reporting. Tier 1 and Tier 2 calibration of the gain chain are terms of the optional future framework; in the current scope the amplitude correction $C_{\mathrm{cal}}$ of `00_sdr_sensor_design` applies. Absolute power accuracy is limited by gain quantization (${\pm}2$–$8$ dB steps) and front-end uncertainty. Within the current scope, release of calibrated received power follows the Admitted-Output Validity Matrix of `zV`: `ADC_CLIP`, a missing gain state, and an invalid calibration record are not released; `HEADROOM_LOW` (a proposal at $6$ dB) qualifies.                                                                                                                                                                                   |
| Field Strength                          | **Unsupported**                  | Disqualifying limitations: (i) dynamic range of 35–45 dB is insufficient for weak-signal monitoring in the presence of strong co-channel or adjacent interference; (ii) no factory antenna-factor characterization is available for the HackRF One receive chain. Reclassification requires a platform with $\geq 12$-bit ADC, full end-to-end Tier 1 calibration including antenna factor, feedline loss, and environmental correction, and a validated site-specific antenna pattern.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Occupied Bandwidth[^tab2-c]             | **Conditional Compliance-Grade** | Mandatory preconditions — all must be satisfied and attested by calibration certificate: (1) FFT size, window function, and percentile method documented and version-controlled. (2) Frequency-response flatness validated by Tier 3 calibration across the full analysis span, with residual ripple ${<}\,0.5$ dB. (3) RBW equivalent characterized and recorded in measurement metadata. (4) Interference control within analysis span verified against a defined co-channel rejection criterion. (5) I/Q imbalance correction residual verified ${<}{-}40$ dBc at the target channel frequency and recorded as `VERIFIED_PASS`; results exceeding this threshold shall trigger `IQ_RESIDUAL`, and missing or stale verification shall trigger `IQ_RESIDUAL_UNVERIFIED`. Either status shall invalidate compliance-purpose bandwidth estimates. (6) Cross-validation against reference instrumentation (minimum one traceable signal generator sweep) completed and archived prior to first compliance-use deployment.                                                   |
| Adjacent-Channel / Out-of-Band Emission | **Unsupported**                  | Disqualifying limitations: SFDR of 50–55 dBc is insufficient for regulatory emission masks requiring more attenuation than that (illustrative figure: 70 dB); the gap cannot be closed by calibration. Reclassification requires an external preselector or SAW filter *and* a 14–16 bit ADC front-end; both are required, not optional.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Peak Deviation / Multiplex Power        | **Screening-Grade**              | FM demodulator linearity and deviation calibration required. Multiplex-power estimation valid only when baseband conditioning (de-emphasis, pilot extraction) is validated against a reference modulation analyzer. Pilot and RDS sub-carrier magnitudes shall be verified independently.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Channel Occupancy Over Time[^tab2-d][^tab2-e] | **Conditional Compliance-Grade** | Mandatory preconditions — all must be satisfied and attested by calibration certificate: (1) Detection threshold shall be a site-calibrated offset above the locally verified noise floor; the default region-detection margin $\Delta_{\mathrm{det}}$ of 8 dB of the candidate Stage 4 procedure shall not be used for compliance reporting prior to Tier 2 noise-floor verification (the margin of the admitted occupancy detector is owned by `00_sdr_sensor_design`). (2) Tier 2 noise-floor verification completed and recorded at each deployment site before compliance-use declaration. (3) False-alarm rate and missed-detection probability characterized under site noise conditions and recorded in the measurement procedure. (4) Temporal resolution, revisit interval, and hysteresis parameters fixed in the processing configuration and version-controlled. (5) Stage 4 harmonic rejection function implemented and validated before compliance-use declaration at any site where intermodulation products from co-channel or adjacent FM stations may produce spurious candidates. (6) Decision rule, including threshold derivation method, recorded in metadata for every reported occupancy value.          |

**Table 2.** Measurement Capability Matrix for HackRF One–Based Monitoring Node. Classifications are baseline values; see paragraph above for reclassification conditions.

[^tab2-a]: For Compliance-Grade and Conditional Compliance-Grade measurands, entries are mandatory preconditions. For Screening-Grade measurands, entries are mandatory qualifications. For Unsupported measurands, entries describe disqualifying hardware limitations and the minimum platform capability required for reclassification. Every suppressed measurand shall be logged with the capability class `UNSUPPORTED` in the metadata record. The suppression is mandatory and does not require operator confirmation.

[^tab2-b]: See Section “Measurement Capability, Platform Limitations, and Suitability” for the conditional GPSDO rule, and Stage 6 of the Reference Carrier-Frequency Estimation Procedure for the `UNCALIBRATED_REFERENCE` flag specification.

[^tab2-c]: See Section “Measurement Capability, Platform Limitations, and Suitability” for the I/Q imbalance frequency-dependence constraint and re-calibration rule when the target channel is more than 5 MHz from the calibration tone.

[^tab2-d]: See Section “Measurement Capability, Platform Limitations, and Suitability” (Frequency-dependent noise floor) for the calibration requirement of the candidate Stage 4 detection margin.

[^tab2-e]: See Section “Measurement Capability, Platform Limitations, and Suitability” for the harmonic rejection deployment constraint and site-assessment procedure, and Stage 6 of the Reference Carrier-Frequency Estimation Procedure for the `HARMONIC_UNVERIFIED` flag.

## Capability State Machine

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

The capability classification in Table 2 is a *baseline eligibility ceiling*, not the instantaneous regulatory-use state of a deployed measurand. The runtime capability state shall be determined from the applicable baseline eligibility ceiling, the current MCC, and the current satisfaction of the MCC’s mandatory preconditions.

For each measurand, capability state shall be interpreted as follows:

- **Unsupported.** A measurand whose baseline eligibility ceiling is Unsupported for the active hardware/configuration shall remain Unsupported and shall not enter the MCC capability-state transitions below. A controlled reclassification of the baseline eligibility ceiling, after the applicable platform and validation criteria have been satisfied, is required before a runtime Screening-Grade, Conditional Compliance-Grade, or Compliance-Grade state can be assigned.

- **Screening-Grade.** The baseline eligibility ceiling of the measurand is Screening-Grade, or the validation evidence supporting its qualification has been invalidated by a hardware, software, calibration, or site change. A Screening-Grade measurand shall not support a regulatory-purpose compliance determination.

- **Conditional Compliance-Grade.** The baseline eligibility ceiling of the measurand is Conditional Compliance-Grade or Compliance-Grade, its validation evidence is not invalidated, and no current valid MCC attests Compliance-Grade capability, or a mandatory operational precondition of a Compliance-Grade measurand is temporarily degraded. No MCC is required for this state. Records acquired in it carry the regulatory-use restrictions of Screening-Grade (Classification Framework).

- **Compliance-Grade.** A current valid MCC exists, the MCC explicitly attests Compliance-Grade capability for the measurand, and every mandatory precondition for that measurand is currently satisfied and demonstrable.

For a measurand whose baseline eligibility ceiling is not Unsupported, the absence, expiry, revocation, registry failure, or invalidity of the applicable MCC removes Compliance-Grade: the measurand is Conditional Compliance-Grade if its ceiling allows it and its validation evidence is not invalidated, and Screening-Grade otherwise; in either case regulatory-purpose use carries Screening-Grade restrictions. An Unsupported measurand remains Unsupported until its baseline eligibility ceiling is formally revised.

The capability state of each measurand shall follow Table 3. All transitions shall be logged with the triggering condition, timestamp, active MCC identifier when applicable, and — where a transition is manual — the identity of the authorizing reviewer. The log shall be retained in the evidence layer for the lifetime of the node.

| **From**                     | **To**                       | **Trigger**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|:---------------------|:---------------------|:-------------------------------------------------------|
| Screening-Grade              | Conditional Compliance-Grade | The baseline eligibility ceiling is Conditional Compliance-Grade or Compliance-Grade, and the validation evidence invalidated by a change has been re-established. No MCC is required.                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Screening-Grade              | Compliance-Grade             | All mandatory preconditions are implemented and independently validated; a current MCC is present and registry-valid; and that MCC explicitly attests Compliance-Grade capability for the measurand.                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Compliance-Grade             | Conditional Compliance-Grade | A mandatory operational precondition temporarily degrades, or the MCC expires, is revoked, is absent from the registry, or is found invalid, while the validation evidence remains valid.                                                                                                                                                                                                                                                                                                                                                       |
| Conditional Compliance-Grade | Compliance-Grade             | The applicable MCC attests Compliance-Grade capability, every mandatory precondition has been restored and independently verified, and the MCC remains current and registry-valid.                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Conditional Compliance-Grade | Screening-Grade              | A hardware, software, calibration, or site change invalidates the supporting validation evidence.                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Compliance-Grade             | Screening-Grade              | A hardware, software, calibration, or site change invalidates the supporting validation evidence.                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Any non-Unsupported state    | Screening-Grade              | A hardware, software, calibration, or site condition change invalidates the current validation evidence. Change detection shall be implemented at least at the following points: (i) hardware configuration serial numbers and firmware versions are recorded at each acquisition and compared against the MCC; (ii) software version hashes are compared against the version recorded in the MCC; and (iii) site metadata (antenna, feedline, LNA, filter, environmental) is compared against the MCC at each scheduled verification. A mismatch shall trigger the transition unless the MCC explicitly identifies that change as non-invalidating. |

**Table 3.** Capability State Machine for a Single Measurand

A transition to a lower capability state shall be automatic when its trigger is detected and shall not require operator confirmation. Restoration to Conditional Compliance-Grade shall require a documented reviewer confirmation that the validation evidence has been re-established; restoration to Compliance-Grade shall additionally require confirmation that the applicable MCC is current and registry-valid and that all state-specific preconditions have been satisfied. A measurand in Screening-Grade shall not be reported in regulatory-purpose outputs.

## Upgrade Paths and Hybrid Architectures

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

Deployments that require compliance-grade measurement of measurands currently classified as Screening-Grade or Unsupported in Table 2 shall implement one of the following strategies. The strategies differ in scope: Strategy 1 achieves compliance-grade coverage across all primary measurands; Strategy 2 achieves compliance-grade determination through array-level corroboration while retaining HackRF One screening nodes; Strategy 3 supports progression of a defined subset of measurands toward higher validated capability states on the HackRF One platform through hardware augmentation and validation; any Compliance-Grade or Conditional Compliance-Grade status remains subject to the applicable preconditions and the optional future qualification and certification framework. In all cases, measurands classified as Conditional Compliance-Grade remain subject to the preconditions specified in Table 2, regardless of which strategy is adopted.

1.  **Hardware Upgrade.** Replace the HackRF One with a higher-performance SDR platform offering 12–16 bit ADC resolution, lower phase noise, improved SFDR, and a factory-calibrated or externally disciplined frequency reference. Candidate platforms include the Ettus Research USRP B200/B210 and the Airspy R2 or Airspy Mini (24–1800 MHz); equivalent instrumentation-grade receivers operating across the VHF-II band (87.5–108 MHz) are also acceptable. Full Tier 1 calibration of the replacement platform is mandatory prior to compliance-use declaration. Measurands classified as Conditional Compliance-Grade in Table 2 remain subject to their precondition lists even after a hardware upgrade.

2.  **Hybrid Screening and Validation Architecture.** Deploy HackRF One nodes for wide-area screening and event detection (Screening-Grade), supported by a smaller number of compliance-grade validation nodes equipped with higher-capability instrumentation at strategic locations. When a screening node triggers an alert, the event shall be corroborated by a compliance-grade node before any formal regulatory determination is issued. Corroboration shall follow the array-level fusion rules defined in Section “Array-Level Coordination for Distributed Regulatory Monitoring”, including eligibility criteria, inter-node calibration verification, timing alignment, and consistency checks. A single-node screening alert that cannot be corroborated within the defined time window and uncertainty bounds shall be retained as a provisional alert and escalated to operator review; it shall not constitute a standalone compliance determination.

3.  **External Reference and Filtering Augmentation.** Retain the HackRF One platform and augment each node with the following, all of which are mandatory for compliance-use declaration of the affected measurands:

    - External GPSDO providing a traceable 10 MHz reference and 1 PPS timing signal (required for carrier frequency error);

    - External preselector or tunable bandpass filter to improve dynamic range for adjacent-channel measurements;

    - Documented LNA with characterized gain and noise figure, inserted and calibrated as part of the Tier 1 receive-chain calibration;

    - Automated AGC state logging and gain-step calibration, with per-block metadata recording as specified in Section “Measurement Capability, Platform Limitations, and Suitability”;

    - Implementation and validation of the Stage 4 harmonic rejection function prior to compliance-use declaration in any environment where intermodulation products from co-channel or adjacent FM stations may produce spurious candidates.

    This approach improves the technical capability of carrier frequency error and channel occupancy without by itself assigning either measurand a higher capability class, and may support occupied bandwidth progressing toward Conditional Compliance-Grade, subject to completion of all preconditions listed in Table 2, documented uncertainty characterization under the GUM framework, and the applicable optional future qualification and certification requirements. Field strength and adjacent-channel emission remain Unsupported under this strategy; compliance-grade assessment of these measurands requires Strategy 1.

## Reference Requirements for Full Compliance-Grade Deployments

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

The following requirements apply to each measurand when compliance-grade or Conditional Compliance-Grade reporting is sought. Requirements for measurands classified as Unsupported on the baseline HackRF One platform (field strength, ACLR) are scoped to upgraded or augmented platforms as defined in the Upgrade Paths section; they do not imply that these measurands are achievable on the unaugmented HackRF One. All requirements are in addition to, not in substitution for, the preconditions listed in Table 2.

- **Carrier Frequency Error and Stability.**

  - *Reference clock traceability.* The SDR master clock shall be disciplined by a GPS-Disciplined Oscillator (GPSDO) or equivalent traceable reference providing a fractional frequency accuracy of $\pm1\times10^{-9}$ or better. An external Rubidium oscillator is acceptable only when it is itself GPS-steered or carries a current calibration certificate traceable to a national frequency standard; a free-running Rubidium standard does not satisfy this requirement.

  - *Estimation algorithm.* Carrier center frequency shall be estimated using the Stage 5 pipeline specified in the Estimation Pipeline section (parabolic interpolation primary, power centroid and edge midpoint as supporting estimators). The power-weighted centroid may be used as the primary estimator only when the peak-parabolic method is flagged invalid by the Stage 5 validity logic.

  - *Carrier-frequency tolerance selection and guard-band decision logic.*

    Let $T_f$ denote the maximum permitted absolute departure of the measured carrier or center frequency from the assigned frequency. Before a carrier-frequency compliance decision is made, $T_f$ shall be resolved from the applicable controlled regulatory profile.

    The regulatory profile shall identify, at minimum:

    - jurisdiction and competent authority;

    - regulatory instrument and specific provision;

    - applicable service and station class;

    - any condition governing applicability of the tolerance;

    - the numerical value of $T_f$ and its unit; and

    - the revision or effective date of the regulatory source.

    For United States FM broadcast stations subject to 47 CFR §73.1545(b), the tolerance shall be selected according to authorized transmitter output power:

$$
T_f =
            \begin{cases}
                2000~\mathrm{Hz},
                & P_{\mathrm{TPO}} > 10~\mathrm{W},\\[2mm]
                3000~\mathrm{Hz},
                & P_{\mathrm{TPO}} \leq 10~\mathrm{W}.
            \end{cases}
$$

For another jurisdiction, $T_f$ shall be the corresponding carrier-frequency tolerance specified by the applicable controlled regulatory profile. The FCC values above shall not be used as defaults outside their stated applicability.

If the applicable tolerance cannot be uniquely resolved from the regulatory profile, no carrier-frequency compliance determination shall be issued and the result shall be reported as `UNABLE_TO_CONCLUDE` pending resolution of the governing criterion.

Once $T_f$ has been resolved, the [Guard-Band rule](#compliance-decision-logic-and-uncertainty-handling) shall be applied as

$$
|f_\mathrm{cal}-f_\mathrm{target}| + U \leq T_f
            \quad\Longrightarrow\quad
            \texttt{COMPLIANT},
$$

$$
|f_\mathrm{cal}-f_\mathrm{target}| - U > T_f
            \quad\Longrightarrow\quad
            \texttt{NON\text{-}COMPLIANT},
$$

with all remaining cases classified as `UNCERTAIN` and handled according to the escalation procedure in Table 4.

  - *Uncertainty-driven escalation.* As specified in Table 4, results in the uncertain zone shall trigger a repeated measurement cycle with $4\times$ extended averaging. If the result remains uncertain after three attempts, it shall be logged as `UNRESOLVED` and escalated to operator review.

  - *Reference drift monitoring.* The GPSDO lock state and 1 PPS timing validity shall be recorded continuously. Any measurement acquired during a GPSDO unlock event shall be flagged `UNCALIBRATED_REFERENCE` and classified as screening-grade. Temperature of the SDR front-end shall be logged as a diagnostic field; if the node operates without a disciplined reference (e.g., during holdover), the estimated frequency drift based on the TCXO drift profile shall be recorded as an additional Type B uncertainty contribution.

- **Field Strength (upgraded or augmented platforms only).**

  - *Scope.* Field strength is classified Unsupported on the baseline HackRF One. The following requirements apply only to platforms satisfying the reclassification criteria stated in Table 2 (Field Strength row).

  - *Antenna factor application.* Frequency-dependent antenna factors (AF) shall be applied to convert calibrated terminal power to field strength in $\mathrm{dB\mu V/m}$. The AF table shall be derived from a Tier 1 antenna calibration and shall cover the full operating bandwidth at the deployment site.

  - *Reference plane.* The field-strength reference plane is the antenna terminals. All feedline losses and connector corrections shall be characterized and applied as part of the Tier 1 calibration.

- **Occupied Bandwidth.**

  - *Windowing.* Blackman-Harris windowing shall be used for all occupied bandwidth measurements, consistent with the Stage 3 spectral estimation pipeline. Flat-top windowing shall not be used; its non-zero passband ripple introduces systematic bias in the power integration used for the $\beta\%$ boundary determination.

  - *RBW/ENBW treatment.* The equivalent-noise-bandwidth effect of the analysis window shall be accounted for before the $\beta\%$ power boundary is computed. For the Stage 3 PSD estimator defined in this document, the normalization by $f_s\sum_n |w[n]|^2$ produces spectral density in $\mathrm{W/Hz}$ (subsequently expressed in $\mathrm{dBm/Hz}$); therefore no additional ENBW multiplier shall be applied in the Stage 4 99% integration. Any alternative estimator that returns RBW-integrated bin power shall be normalized to the same $\mathrm{W/Hz}$ interface before the boundary calculation.

  - *Adaptive resolution.* If the $\beta\%$ (99%) boundary falls within 5 kHz of the regulatory mask limit, the system shall increase the FFT size to achieve finer bin resolution. Any change to the FFT size shall be logged in the measurement metadata and treated as a processing configuration change subject to version control, consistent with the Conditional Compliance precondition (1) in Table 2.

  - *I/Q residual gate.* Before reporting a compliance-purpose occupied-bandwidth result, the system shall verify that `iq_residual_status` is `VERIFIED_PASS`. A `VERIFIED_FAIL` result shall assert `IQ_RESIDUAL`; an absent, stale, or otherwise inapplicable verification shall assert `IQ_RESIDUAL_UNVERIFIED`. Either condition shall invalidate the occupied-bandwidth result per Table 2 precondition (5).

- **Adjacent-Channel and Out-of-Band Emission (upgraded platforms only).**

  - *Scope.* ACLR is classified Unsupported on the baseline HackRF One. The following requirements apply only to platforms satisfying the reclassification criteria stated in Table 2 (ACLR row).

  - *SFDR margin gate.* Before any ACLR measurement is reported, the system shall verify that the platform’s in-situ SFDR exceeds the applicable regulatory mask limit by at least 15 dB. If this condition is not met, the measurement shall be suppressed and flagged `UNSUPPORTED`.

  - *Integration bandwidth.* The integration window shall be defined as 200 kHz centered on the adjacent or alternate channel carrier, consistent with the FM channel plan.

  - *Uncertain results.* Uncertain ACLR results shall not support a non-compliance determination. Escalation shall follow the array-level coordination procedure in Section “Array-Level Coordination for Distributed Regulatory Monitoring” using a higher-dynamic-range validation node where available.

- **Peak Deviation and Multiplex Power.**

  - *Demodulation bandwidth.* FM demodulation shall use a minimum IF bandwidth of 400 kHz to capture high-order sidebands. This requirement is consistent with the measurement method defined in ITU-R BS.412 for the applicable deviation and multiplex power indicators.

  - *MPX power reference.* Integration of the multiplex signal power shall be reported in dBr relative to the 0 dBr reference level, defined as the power of the composite MPX signal at 75 kHz peak deviation of a 1 kHz sine tone, with the 19 kHz stereo pilot present at its nominal level. This definition shall be recorded in the measurement procedure.

  - *Sub-carrier verification.* The 19 kHz pilot tone and 57 kHz RDS sub-carrier shall be independently verified in magnitude. Results shall be reported relative to the main carrier level and stored as supporting evidence.

### Handoff to Compliance Decision Logic

This handoff is part of the optional future proposal only. Current-project records go to screening comparison and personnel review, never to an independent formal regulatory determination.

Once the controlled `UncertaintyBudget` is `COMPLETE`, the decision-ready measurement record shall be passed to Section “Compliance Decision Logic and Uncertainty Handling”.

No compliance decision shall be made within the uncertainty-budget procedure itself. Selection and application of the Simple Threshold or Guard-Band decision rule belongs exclusively to Section “Compliance Decision Logic and Uncertainty Handling”.

## Compliance Decision Logic and Uncertainty Handling

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

The decision engine shall consume only measurement records carrying the same controlled uncertainty-budget snapshot used to derive the reported expanded uncertainty $U$. A final regulatory-purpose compliance determination shall require `budget_status`=`COMPLETE`. The value of $U$ used by any uncertainty-aware rule shall be the expanded uncertainty stored in that measurement record; a Stage 5 provisional uncertainty diagnostic shall not be substituted for $U$.

Two decision frameworks are supported. The applicable rule for each primary measurand is specified in Table 4. The rule shall be selected before measurement begins, documented in the compliance procedure, and shall not be changed between measurement cycles for the same station and measurand pair without a configuration change record.

- **Simple Threshold Rule (zero guard band).**

$$
          \mathrm{Decision} =
          \begin{cases}
              \texttt{COMPLIANT}, & |x - x_{\mathrm{ref}}| \leq T, \\
              \texttt{NON\text{-}COMPLIANT}, & |x - x_{\mathrm{ref}}| > T,
          \end{cases}
$$

where $x_{\mathrm{ref}}$ is the regulatory reference point (e.g., the assigned carrier frequency) and $T$ is the applicable regulatory threshold. This rule does **not** account for measurement uncertainty and shall be used only when:

  - $U < 0.1\,T$, so that uncertainty is negligible relative to the threshold, or

  - the regulatory framework explicitly requires an uncertainty-blind comparison.

  It shall not be applied when $U \geq 0.1\,T$ without documented justification and explicit authority from the responsible regulatory body.

- **Conservative Guard-Band Rule (ISO 14253-1 \[3\]).**

$$
          \mathrm{Decision} =
          \begin{cases}
              \texttt{COMPLIANT},
              & |x - x_{\mathrm{ref}}| + U \leq T, \\
              \texttt{NON\text{-}COMPLIANT},
              & |x - x_{\mathrm{ref}}| - U > T, \\
              \texttt{UNCERTAIN},
              & \text{otherwise.}
          \end{cases}
$$

This rule minimizes the risk of false compliance by requiring the worst-case bound $|x - x_{\mathrm{ref}}| + U$ to remain within the limit. Results falling in the uncertain zone $[T - U,\; T + U]$ shall be handled per Table 4. This rule is the two-sided deviation criterion of `GB-01`; for an upper or a lower limit the one-sided criteria of `GB-01` apply.

- **Shared-Risk Rule (withdrawn).** The construction earlier given for this rule used the acceptance zone and the rejection zone of the Conservative Guard-Band Rule, so it was that rule under another name and did not balance false-accept and false-reject risk. It is withdrawn. A rule that balances the two risks needs a probability model of the measured quantity, which this document does not define.

### Measurand-Specific Decision Rules

The formal decision labels and normative defaults below are confined to the optional future framework and do not apply to the two admitted outputs, whose comparisons are those of the Output Package of `00_sdr_sensor_design`. If these comparison methods inform current screening, outputs must be labeled as within-limit, outside-limit, or uncertain screening observations, not `COMPLIANT` or `NON_COMPLIANT` regulatory findings.

Table 4 specifies the default decision rule and the handling procedure for uncertain outcomes for each primary compliance measurand. The table is normative; deviations require documented authority.

| **Measurand**                    | **Default rule**                | **Handling of `UNCERTAIN` result**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|:---------------------------------|:--------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Carrier Frequency Error          | Guard-Band                      | Trigger repeated measurement with $4\times$ extended averaging. If uncertain after 3 attempts, log as `UNRESOLVED` and escalate to operator.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Calibrated Received Power        | Guard-Band (one-sided, `GB-01`) | Flag for field-strength verification using a calibrated mobile unit or compliance-grade co-located node. Do not issue a violation notice based solely on an uncertain received-power result.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Field Strength[^tab4-a]          | N/A — Unsupported               | No compliance determination is made. Result shall be suppressed and flagged `UNSUPPORTED` in all reports.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Occupied Bandwidth[^tab4-b]      | Guard-Band                      | Repeat the measurement using doubled FFT size and recompute the 99% occupied bandwidth $B_{99}$, its complete uncertainty budget, and expanded uncertainty $U$. Reapply the [Guard-Band rule](#compliance-decision-logic-and-uncertainty-handling) to the repeated result. If the repeated result is `COMPLIANT` or `NON_COMPLIANT`, report that decision with the revised FFT and uncertainty metadata. If it remains `UNCERTAIN`, record `UNRESOLVED` and escalate under Section “Policy Override and Escalation”. The quantity $2U$ may be retained as a resolution diagnostic but shall not, by itself, convert an `UNCERTAIN` result to `COMPLIANT`. |
| Adjacent-Channel Leakage         | Guard-Band                      | Uncertain ACLR results shall not support a non-compliance determination. Escalate per the array-level coordination procedure in Section “Array-Level Coordination for Distributed Regulatory Monitoring” using a higher-dynamic-range validation node.                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Peak Deviation / Multiplex Power | Guard-Band                      | Repeat measurement with extended demodulation window. If uncertain after 3 attempts, escalate to operator. Do not issue violation notice on uncertain result alone.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Channel Occupancy[^tab4-c]       | Guard-Band                      | Report occupancy as a statistical estimate $P_{\mathrm{occ}}$ with a 95% confidence interval derived from the characterized false-alarm and missed-detection probabilities. Uncertain results below the confidence threshold shall not support a non-compliance determination.                                                                                                                                                                                                                                                                                                                                                                                                   |

**Table 4.** Measurand-Specific Compliance Decision Rules

[^tab4-a]: Field Strength is Unsupported on the baseline HackRF One platform (Table 2). This row applies to upgraded platforms meeting the reclassification criteria.

[^tab4-b]: Any change to FFT size shall be logged as a processing configuration change and is subject to version control per Table 2 precondition (1) for occupied bandwidth.

[^tab4-c]: Channel Occupancy is inherently statistical. The Guard-Band rule is applied to the estimated duty cycle $D_c$ of `00_sdr_sensor_design` against the policy-defined occupancy threshold, with $U$ derived from the characterized false-alarm and missed-detection probabilities. The Simple Threshold rule shall not be used for Conditional Compliance-Grade occupancy reporting.

No measurand-specific handling procedure shall override the mathematical outcome of its selected decision rule by converting `UNCERTAIN` directly to `COMPLIANT`. A repeated measurement may change the decision only after the measurand value and its applicable expanded uncertainty have been recomputed and the selected decision rule has been re-evaluated. A diagnostic resolution criterion may determine whether a repeat measurement is useful, but it shall not act as an independent acceptance criterion.

### Policy Override and Escalation

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

When a measurand result remains in the uncertain zone after all handling procedures in Table 4 have been exhausted, the system shall execute the following escalation sequence:

1.  Record the result with `UNRESOLVED` status, including the measurand value, expanded uncertainty $U$, decision rule applied, number of repeated attempts, and the reason the uncertain zone could not be resolved.

2.  Generate an escalation alert containing all supporting evidence: the bounded raw I/Q excerpt associated with the triggering acquisition window, the calibrated PSD estimate, the itemized uncertainty budget, and the current calibration state of the node.

3.  Suspend automated compliance determination for the affected station and measurand pair. The suspension shall be time-bounded: if operator review or validation instrumentation deployment has not resolved the result within the interval defined in the system operating procedure (default: 72 hours), the result shall be automatically escalated to the responsible regulatory authority with `UNRESOLVED` status.

4.  Where resolution requires deployment of a higher-capability validation node, the deployment and corroboration procedure shall follow the array-level fusion rules defined in Section “Array-Level Coordination for Distributed Regulatory Monitoring”, including eligibility criteria, inter-node calibration verification, and consistency checks.

5.  Continue monitoring and archiving all other measurands for the affected station throughout the suspension period.

The escalation workflow, time bounds, notification recipients, and authority for manual override shall be documented in the system operating procedure and access-control policy. Any manual override of an `UNRESOLVED` result shall be recorded with the identity of the authorizing operator, the justification, and any supporting evidence, and shall be retained in the audit archive.

## Annex A — Measurand Capability Certificate (MCC) Template

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

The following template is normative only within the optional future certification proposal; it is not a current project requirement. Each field shall be completed for every issued MCC. Fields marked (C) are the minimum required for the certificate to be considered valid.

| **Field**                                             | **Content**                                                                                           |
|:------------------------------------------------------|:------------------------------------------------------------------------------------------------------|
| MCC identifier (C)                                    | Unique string assigned by the issuer                                                                  |
| Issuing party (C)                                     | Laboratory name or internal role, with accreditation or competence reference                          |
| Issue date (C)                                        | ISO 8601 date                                                                                         |
| Validity period (C)                                   | Start and end date; default 12 months                                                                 |
| Node identifier (C)                                   | Serial number or asset tag                                                                            |
| Hardware configuration (C)                            | SDR model, ADC resolution, antenna, feedline, LNA, filter, frequency reference                        |
| Measurand (C)                                         | Name as defined in [Section “FM Measurement Catalogue and Traceability Requirements”](#fm-measurement-catalogue-and-traceability-requirements) |
| Capability class attested (C)                         | Compliance-Grade                                                                                      |
| Preconditions satisfied (C)                           | Enumerated list, each with a reference to its validation evidence                                     |
| Uncertainty value (C)                                 | Expanded uncertainty $U$ with coverage factor $k$ and reported measurand units                        |
| Calibration state (C)                                 | Tier 1 record identifier; Tier 2 most recent verification date and result; Tier 3 baseline identifier |
| Reference source                                      | Frequency-reference type and lock state at time of issue                                              |
| Triggering conditions for renewal (C)                 | Enumerated list                                                                                       |
| Issuer signature (C)                                  | Name, role, signature                                                                                 |
| Independent reviewer signature (C if internal issuer) | Name, role, signature, independence declaration                                                       |

A certificate missing any field marked (C) shall be treated as invalid, and the affected measurand shall revert to Screening-Grade.

# Part IV — Restatements of 00 and text with no owner

## Metadata Requirements for Capability-Dependent Reporting

For current screening, retain hardware/configuration, calibration, uncertainty/quality, augmentation, and processing metadata. Certification-class and MCC fields below apply only to the optional future assurance proposal; no MQR or MCC is required for screening.

Every reported measurand shall include in its metadata record:

- Capability class, only when the optional future assurance proposal is active,

- Hardware platform identifier and configuration (ADC resolution, gain state, reference source),

- Applicable calibration/verification state and calibration record identifier; calibration tier(s) only when the optional three-tier hierarchy is used,

- Measurand Capability Certificate identifier, only when the optional future assurance proposal is active,

- Measurement uncertainty or, for current screening, the applicable uncertainty/quality characterization or disclaimer (for the admitted outputs, the uncertainty and comparison fields of the Output Package of `00_sdr_sensor_design`),

- Any hardware augmentation applied (external GPSDO, LNA, filter),

- Software version and processing-method identifier (stored as `sw_version` for the admitted outputs).

Every current record is screening evidence by the Authoritative Project Boundary. Reports, dashboards, and assessment summaries shall identify the records as screening/support evidence, and no override or independent validation authorizes a formal system determination within current scope. No per-record screening label is stored. The label `FOR_SCREENING_ONLY` of earlier text is not a stored value. The word screening has four distinct uses: the capability class Screening-Grade, the report label above, the processing disposition `SCREENING_ONLY`, which is derived from the validity states, and the node-health class.

## Uncertainty Budget and Reporting (Part IV)

For current calibrated screening and technical support, uncertainty or quality characterization shall be retained where source-supported and necessary to interpret the admitted measurement outputs; this does not activate the formal-decision uncertainty framework below or require the optional three-tier calibration hierarchy. For the admitted outputs the uncertainty is $U_{P,c}$ of the Output Package of `00_sdr_sensor_design`, and the occupancy output carries the state Uncertain and the statistic $U_c$ defined there. Under the optional future assurance proposal, each measurand entering the formal compliance-decision path shall be accompanied by a documented uncertainty evaluation in accordance with the Guide to the Expression of Uncertainty in Measurement (GUM) \[2\], traceable to the calibration and validation records applicable to that measurand and configuration.

The detailed uncertainty classification, uncertainty-aware formal compliance decisions, and re-evaluation requirements in the Uncertainty Budget Contract and Compliance Decision Logic Contract defined in Part III apply only to that optional future formal-decision path.

## System-Level Requirements for SDR-Based Monitoring Architectures

- *Reconfigurability and Flexibility:* The SDR platform shall support changes in signal-processing parameters and admitted monitoring objectives without hardware redesign. Functions required by the current Requirements Baseline shall be implemented in software to permit controlled adaptation and integration of validated processing methods. Demodulation, extension to adjacent bands, and other functions tied to non-admitted measurands or objectives remain candidate capabilities unless explicitly admitted. Any software or firmware change affecting measurement outputs shall be documented, version-controlled, and revalidated.

- *Cost and Deployability:* The monitoring node shall be economically deployable at scale while preserving the performance required for regulatory use. Low-cost SDR hardware and embedded processing platforms may be used, provided they do not compromise frequency accuracy, calibration validity, or operational reliability. The final architecture shall be justified on the basis of both technical adequacy and total deployment cost.

- *Remote Monitoring and Data Transport:* The system shall support remote transmission of measurement metadata, system-health information, and authorized derived products to a centralized server through IP-based networks. The architecture shall support continuous or scheduled delivery, local buffering during link outages, and reliable upload upon reconnection. Data products, transport rates, retention policies, and latency constraints shall be defined according to the monitoring mission, legal requirements, and available network capacity.

- *Cybersecurity and Access Control:* Data in transit shall be protected using authenticated encryption, and stored records shall be protected according to the system security policy. Administrative and operator access shall be controlled through authenticated and authorized mechanisms. Audit logs shall record configuration changes, software updates, user actions, and remotely triggered monitoring operations.

- *Multi-Channel Monitoring Capacity:* The DSP pipeline shall support concurrent processing of the admitted FM channel occupancy and calibrated received-power outputs across multiple FM broadcast channels within the instantaneous observation bandwidth and tuning constraints of the SDR front-end and processing platform. The concurrent channel count is the one fixed by FRQ-001 and SCN-001 of `00_sdr_sensor_design` (every channel of the allocation measured on every scan); benchmarking on the deployment hardware verifies that this count is sustained and does not set it. Validation shall document processor utilization, memory consumption, storage throughput, end-to-end latency, and the maximum sustainable channel count without sample loss or measurement degradation.

- *Measurement Integrity, Calibration, and Traceability:* The monitoring architecture shall preserve the metrological integrity of all reported measurands. The receive chain, including antenna, RF front-end, SDR, timing reference, and processing stages, shall support calibration, periodic verification, documented uncertainty, and reproducible performance across deployed nodes. All reported measurands, screening comparisons, alerts, and archived evidence shall be traceable to the acquisition record, receiver configuration, timing reference, calibration state, processing configuration, uncertainty characterization, and applicable regulatory rule. Any change affecting the measurement chain shall require revalidation of the corresponding calibration and reporting functions.

For current occupancy and calibrated received-power screening, the mandatory calibration contract is limited to: a defined received-power reference plane; amplitude correction appropriate to frequency and the active fixed-gain state; calibration/verification identity and validity state; acquisition-integrity checks including clipping; a validated occupancy detection/noise-floor procedure; and periodic verification sufficient to detect material drift. The three-tier hierarchy below is retained only as an optional organizational model for broader or future measurement objectives and is not a current project requirement.

- *Tier 1: Primary (Laboratory) Calibration.* Each monitoring node shall undergo initial end-to-end calibration in a controlled laboratory environment, traceable to national or international standards. This calibration shall establish the absolute accuracy of the measurement reference plane, typically the antenna port, and shall characterize frequency response, power accuracy, linearity, and relevant environmental sensitivities. A unique calibration certificate and electronic calibration record shall be maintained for each node.

- *Tier 2: Secondary (Field) Verification.* Each node shall undergo periodic in situ verification to confirm that performance remains within acceptable limits relative to the primary calibration state. This procedure may use an internal reference source or a stable external signal. It need not re-establish absolute traceability, but shall provide a reliable check against predefined warning and alarm limits. Failure shall trigger a maintenance alert and suspend compliance use until resolved.

- *Tier 3: Relative (Channel) Calibration.* For measurements that do not require absolute power accuracy, a relative calibration across the observation bandwidth shall be maintained to control gain and phase distortion in spectral measurements. This calibration may be implemented through equalization filters, pilot-based methods, or passband characterization established during primary calibration.

- **Wideband Acquisition & Conditioning:** Raw I/Q samples are acquired from the SDR front end together with receiver-configuration and timing metadata. This stage establishes the wideband observation used by all downstream analyses.

  Its principal functions are:

  - *Hardware configuration:* initialization of SDR operating parameters, including center frequency, sample rate, gain state, and front-end amplification settings;

  - *Sample streaming:* transfer of raw complex baseband samples from the SDR device to the embedded host processor through the USB interface;

  - *Buffer management:* temporary storage and flow control to reduce the risk of sample loss during sustained acquisition;

  - *Metadata association:* tagging of captured data with timing, configuration, and calibration-state information;

  - *Signal conditioning:* preliminary preparation of the wideband observation, including DC-offset handling (for the admitted outputs, exclusion of the DC guard band rather than mitigation), optional digital frequency translation, and other conditioning steps required before channelization and spectral analysis.

- **Reporting & Evidence Archiving:** The final stage stores reported results, selected signal products, and decision records in a structured backend for later retrieval, review, and audit.

  Its principal functions are:

  - *Measurement persistence:* storage of reported measurands, decision outcomes, and associated metadata in a structured backend;

  - *Evidence preservation:* retention of selected supporting artifacts, such as PSD estimates, spectrograms, demodulated excerpts, and event-linked channel records;

  - *Compliance reporting:* generation of summaries, station-level assessment records, and historical trend outputs suitable for operational monitoring and formal review;

  - *Alert-log management:* archival of alert histories, event markers, severity levels, and operator-facing notifications;

  - *Controlled access and retrieval:* provision of structured mechanisms for querying, visualizing, and exporting stored results in accordance with the monitoring policy and access-control model.

- **Calibrated Received Power.**

  - *Reference plane traceability.* The receive chain shall undergo Tier 1 laboratory calibration establishing absolute gain accuracy at the defined reference plane (antenna port or SDR input bulkhead). Tier 2 field verification shall confirm that the node has not drifted beyond acceptable limits relative to the Tier 1 state; Tier 2 alone does not establish absolute traceability.

  - *Uncertainty-aware comparison.* For the admitted output $P_c$ the uncertainty $U_{P,c}$, the limit, and the comparison are those of the Output Package of `00_sdr_sensor_design`; a limit stated as ERP or EIRP does not apply to $P_c$. Under the optional future framework, expanded uncertainty $U$ ($k=2$) shall be computed in real time, and values whose $U$-interval contains a limit expressed in the quantity of $P_c$ (dBm at the receiver reference plane) shall be flagged for verification using a calibrated mobile unit or a compliance-grade co-located node, per Table 4.

  - *Integration method.* Calibrated received power shall be computed by the estimator defined in `00_sdr_sensor_design` (Channel power integration) over the analysis bandwidth $B$ (nominally 200 kHz for FM broadcast), with the calibration correction $C_{\mathrm{cal}}$ applied per bin.

- **Channel Occupancy.**

  - *Admitted occupancy output.* For the admitted occupancy output the detection threshold, the occupancy statistics, and the release rule are defined only in `00_sdr_sensor_design`; this document restates none of them. The preconditions on threshold, statistics, and hysteresis that apply to the optional future assurance proposal are those of the Channel Occupancy Over Time row of Table 2.

## Estimation Pipeline of Measurands (Part IV)

The estimation methods and acquisition/validity controls below are retained as screening/support guidance within the Project Definition Baseline scope. Any references to final compliance eligibility, MCCs, or certification prerequisites apply only to the optional future assurance proposal. Numerical estimates or validation results do not establish formal compliance or non-compliance.

### Current Required Screening Outputs

For the current Requirements Baseline, the only required measurement outputs are channel occupancy and calibrated received power. Their screening computations shall not depend on capability classes, MCCs, or formal compliance-decision states.

The admitted outputs are produced from the wideband capture plan of `00_sdr_sensor_design`, not from the single-target acquisition of the reference carrier-frequency procedure below. Calibrated received power $P_c$, the released channel state $s_c$, and the duty-cycle statistics $D_c$ and $U_c$ are defined only in that document; this document restates no formula for them, and the names $O_T$ and $P_{\mathrm{occ}}$ used here denote $D_c$. Release of either output follows the Admitted-Output Validity Matrix of `zV`.

# Part V — Mixed text

## FM Measurement Catalogue and Traceability Requirements

For SDR-based FM broadcast monitoring, a *measurand* is a defined physical or derived quantity reported by the monitoring system. Within the current Requirements Baseline, calibrated received power and channel occupancy are the only required measurement outputs. The broader quantities catalogued below are retained as candidate or supporting technical definitions and do not become current project requirements unless explicitly admitted through a controlled baseline revision.

- **Candidate compliance measurands and screening outputs:** This catalogue mixes candidate regulatory quantities with admitted screening outputs; receiver-plane power and categorical occupancy are not thereby statutory numerical measurands. Regulatory applicability requires source review recorded in the controlled Regulatory Source List and Ctx 00 disposition. Entries may include:

  - carrier frequency or frequency offset relative to the assigned channel, evaluated against the jurisdiction-, service-, and station-class-specific carrier-frequency departure tolerance $T_f$ established by the applicable controlled regulatory profile;

  - calibrated received power or spectral power at a defined reference plane within the observation bandwidth (accuracy governed by PWR-001 in the Requirements Baseline and measured with the estimator defined in `00_sdr_sensor_design`; no separate target is set here);

  - field strength, when supported by antenna-factor characterization and end-to-end calibration of the receive chain ($\pm3.5$ dB, a figure with no source in the document set and not a requirement);

  - occupied bandwidth and related spectral-containment indicators;

  - adjacent-channel leakage or out-of-band emission level;

  - modulation-related quantities, including peak deviation and, where required, multiplex power;

  - channel occupancy over time, including persistence metrics derived from a documented detection rule.

- **Secondary Observables:** Secondary observables support interpretation, diagnosis, and audit review. They shall not be treated as standalone formal compliance determinations in the current project. They may include:

  - demodulated audio excerpts;

  - baseband or multiplex spectrum snapshots;

  - spectrograms and time-frequency visualizations;

  - anomaly scores or classifier outputs produced by statistical or machine-learning methods;

  - the supporting observables, statistics and metadata defined in `00_sdr_sensor_design` (noise floor, duty cycle, scan timestamp, calibration/validity state).

- **Measurement Conditions, Metadata, and Traceability:** Each reported measurand shall be stored together with its measurement conditions and associated metadata, including observation bandwidth, center frequency, sample rate, receiver gain state, antenna configuration, reference plane, calibration state, calibration record identifier, site identifier, timestamp reference, and processing-software version. For derived quantities, the processing method, averaging interval, uncertainty characterization, decision rule, and applicable regulatory threshold shall also be recorded to support verification, reproducibility, inter-node comparison, and technical review.

The following table is a technical catalogue. For the current project, only the calibrated-received-power and channel-occupancy rows are admitted required outputs; all other rows remain candidate/supporting quantities pending explicit requirements admission. The table retains their operational definitions, units, estimation methods, calibration dependencies, reporting cadence, and reference context for future evaluation.

| **Measurand**                                 | **Symbol**                             | **Definition**                                                                                                                                                             | **Units**                             | **Estimation method**                                                                                              | **Calibration dependency**                                                                                                  | **Reporting interval**                  | **Compliance reference**                                                                                                                                                    |
|:----------------------------------------------|:---------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------------------------------------|:-------------------------------------------------------------------------------------------------------------------|:----------------------------------------------------------------------------------------------------------------------------|:----------------------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Carrier frequency error                       | $\Delta f_c$                           | Difference between the estimated channel center frequency and the assigned frequency of the monitored FM station.                                                          | Hz                                    | Spectral peak, centroid, or model-based estimation referenced to the node frequency standard.                      | High; depends on frequency-reference accuracy, offset calibration, and drift compensation ($^{*}$).                         | Periodic and event-triggered            | Assigned-frequency tolerance specified by the applicable regulator or station license.                                                                                      |
| Calibrated received power                     | $P_c$                                  | Admitted output $P_c$, defined only in `00_sdr_sensor_design`.                                                                                                             | dBm                                   | The estimator of `00_sdr_sensor_design` (Channel power integration).                                               | High; requires gain calibration, front-end response correction, and a documented reference plane.                           | Periodic                                | No listed source sets a limit; a threshold, when one is named, is a configuration parameter of the Output Package of `00_sdr_sensor_design`, in dBm at the reference plane. |
| Field strength                                | $E$                                    | Electric field strength at the monitoring antenna location, inferred from the calibrated receive chain and antenna factor.                                                 | dB$\mu$V/m                            | Conversion from calibrated received level using antenna factor, cable loss, and front-end corrections.             | Very high; valid only when antenna factor and end-to-end chain calibration are available.                                   | Periodic                                | Applicable field-strength rule, coordination criterion, or service-limit criterion adopted by the jurisdiction.                                                             |
| Occupied bandwidth                            | $B_{\mathrm{occ}}$                     | Width of the frequency band containing a specified percentage of the total integrated mean emission power (estimated as $B_{99}$ by the candidate procedure).                                                                 | kHz                                   | Direct $\beta\%$ occupied-bandwidth measurement on the recorded spectrum.                                          | Moderate; depends on frequency-response flatness, RBW/FFT configuration, and interference control within the analysis span. | Periodic                                | Occupied-bandwidth or spectral-containment rule defined by the governing standard or license condition.                                                                     |
| Adjacent-channel / out-of-band emission level | $L_{\mathrm{adj}}$, $L_{\mathrm{OOB}}$ | Emission level measured in adjacent-channel or out-of-band regions, reported either relative to the in-band reference level or at the calibrated receiver reference plane. | dBc or dBm                            | Spectral integration or peak-envelope evaluation in predefined offset bands relative to the assigned carrier.      | High; requires dynamic-range validation, front-end linearity, and spectral calibration.                                     | Periodic and event-triggered            | Emission-mask or attenuation rule adopted by the regulator, evaluated for the stated offset region and reference level.                                                     |
| Peak deviation / multiplex-related indicator  | $\Delta f_{\max}$, $P_{\mathrm{MPX}}$  | Maximum instantaneous frequency deviation and, where required, a multiplex-related modulation quantity derived from the FM baseband or demodulated composite signal.       | kHz, dBr, or other adopted MPX metric | FM demodulation followed by deviation estimation and multiplex-power measurement using the adopted method.         | High; depends on demodulator linearity, deviation calibration, and composite-baseband conditioning.                         | Windowed estimate with periodic summary | Applicable deviation or multiplex-power rule under the adopted monitoring procedure.                                                                                        |
| Channel occupancy over time                   | $D_c$                                  | Supporting statistic $D_c$ of `00_sdr_sensor_design`, defined there; Uncertain scans are reported separately as $U_c$.                                                     | %                                     | Threshold-, energy-, or feature-based detection over repeated observation windows with a defined revisit strategy. | Moderate; depends on threshold calibration, noise-floor estimation, and decision logic.                                     | Rolling summary                         | The released state $s_c$ is compared with the assignment reference (Output Package of `00_sdr_sensor_design`).                                                              |

- **Compliance Measurand Estimation:** For each monitored channel (for the admitted outputs, each channel of the FRQ-001 allocation of `00_sdr_sensor_design`), the system computes the operationally defined measurands admitted by the current Requirements Baseline. In current scope, calibrated received power and channel occupancy are the required estimation outputs; the remaining estimator functions listed below (excluding *Result association*, which applies to each reported measurand) are candidate modules and shall remain inactive unless their corresponding measurand is explicitly admitted. The available estimation functions are:

  - *Carrier-frequency estimation:* determination of channel center frequency and its deviation relative to the assigned broadcast frequency, referenced to the adopted frequency standard and calibration state;

  - *Power-related estimation:* computation of calibrated received power, spectral power, or other amplitude-related quantities at the defined reference plane, subject to the applicable gain and frequency-response corrections;

  - *Bandwidth and spectral-containment estimation:* evaluation of occupied bandwidth and related spectral-containment indicators from the recorded spectrum using the adopted analysis bandwidth and decision rule;

  - *Adjacent- and out-of-band emission analysis:* measurement of spectral leakage or emission level in adjacent-channel and out-of-band regions relative to the in-band reference level or other stated compliance reference;

  - *Modulation-related estimation:* extraction of deviation-based and multiplex-related quantities from the demodulated baseband or composite signal;

  - *Occupancy estimation:* determination of channel occupancy over time using the documented detection rule, observation window, and revisit strategy;

  - *Result association:* association of each reported measurand with the relevant processing configuration, averaging interval, calibration state, and metadata.

- **Capability Validation & Suppression Gate:** In current scope this stage determines screening eligibility or suppression. The formal-decision branch and MCC checks below belong only to the optional future assurance proposal and are inactive in the current project. It is the capability and suppression gate for non-admitted measurands. For the two admitted outputs, the dispositions are derived separately for each output from the validity state of that output assigned by the Admitted-Output Validity Matrix of `zV`: `SCREENING_ONLY` when that state is `VALID` or `QUALIFIED`, and `SUPPRESSED` when it is `INVALID` or `NOT_EVALUABLE`. The gate adds no independent criteria for them.

  For current screening of non-admitted measurands, the gate shall evaluate, at minimum:

  - calibration validity;

  - uncertainty or quality-characterization availability, where applicable;

  - receiver gain-state metadata;

  - measurement-specific validation prerequisites;

  - reference-lock and timing state, where relevant; and

  - all active suppression flags.

  Under the optional future assurance proposal, the gate shall additionally evaluate capability class and MCC validity, when applicable.

  Each suppression flag shall have a defined producer, set condition, clear condition, scope, and regulatory consequence. The registry of the flags of the two admitted outputs is the Admitted-Output Validity Matrix of `zV`; the minimum registry of the flags of other measurands is:

  - **`UNSUPPORTED`** Produced by the capability classification of the optional future framework or by a measurand-specific gate, per record. Set when a non-admitted measurand cannot be reliably produced with the deployed hardware/configuration under its applicable measurement contract. The affected output shall be suppressed from current screening release. Under the optional future assurance proposal, the same condition also excludes the record from formal compliance decision processing and array-level formal fusion. The flag may be cleared for subsequent measurements only after the applicable measurement capability has been revalidated.

  - **`GAIN_STATE_MISSING`** For the admitted outputs the flag is defined in the matrix of `zV`. For other measurands it is set by the acquisition stage, for the capture, when the receiver gain state required to establish the measurement gain state is absent, unknown, or not traceable to the acquisition record. The flag shall suppress affected amplitude-dependent measurands from current screening release and, under the optional future assurance proposal, from formal compliance use. It shall be cleared only for a measurement record acquired with valid gain-state metadata or otherwise recovered under a controlled procedure that demonstrates equivalent traceability.

  - **`HARMONIC_UNVERIFIED`** For the admitted outputs the flag is informational (`zV`). For other measurands it is set by Stage 4 of the candidate pipeline, per record, when harmonic, image, intermodulation, or related receiver-generated-response validation is required by the applicable MQR entry, regulatory profile, or controlled site-validation procedure but has not been demonstrated as current and valid. The flag shall apply only to the measurands and operating conditions for which that validation is a mandatory prerequisite. It shall be cleared only after the required validation has been successfully completed and the supporting record has been associated with the affected hardware/configuration state.

  For a non-admitted measurand the gate shall produce exactly one processing disposition; for the admitted outputs one disposition is derived for each output (`zV`):

  - **`FORMAL_DECISION_ELIGIBLE`** Optional future state only; unavailable in current scope even if the proposed eligibility conditions are satisfied.

  - **`SCREENING_ONLY`** The output remains technically useful for screening, alerting, diagnosis, or corroboration but is not eligible for a formal compliance determination.

  - **`SUPPRESSED`** One or more conditions make release or regulatory use of the measurand invalid under the applicable capability or measurement contract. For the admitted outputs the disposition follows the validity state of each output: the power value is withheld and/or the occupancy state is released as `Uncertain`, according to the output whose state is `INVALID` or `NOT_EVALUABLE`.

  For the admitted outputs the active flags and the validity states are stored with the measurement record, and the processing dispositions, one per output, are derived from them; the flags, states, and dispositions shall be consumed by both the Decision Logic stage and the Array-Level Coordination stage. A later correction to system state shall not silently change the disposition derived for an earlier measurement; any re-evaluation shall be explicitly versioned and traceable.

- **Decision Logic & Alerting:** The estimated measurands are compared against applicable regulatory limits, license conditions, or monitoring rules. For the two admitted outputs the limit, the comparison rule, the states, and the record fields are those of the Output Package of `00_sdr_sensor_design`; the rest of this stage applies to the other measurands. When threshold exceedances or anomalous conditions are detected, the system generates alerts and records the supporting decision context.

  The decision layer shall distinguish between formal-compliance eligibility and screening/alert eligibility.

  No current-project record is eligible for an independent formal compliance decision. Under the optional future assurance proposal only, formal eligibility would additionally require all of the following conditions:

  1.  its recorded capability class is **Compliance-Grade**;

  2.  the MCC that attests Compliance-Grade capability is current, valid, applicable to the recorded hardware/configuration, and identified in the measurement metadata;

  3.  all calibration and validation records required for that capability state are current;

  4.  the applicable uncertainty evaluation is available;

  5.  the governing regulatory threshold and decision rule are resolvable; and

  6.  no unresolved suppressive flag applies to the measurement record.

  A Conditional Compliance-Grade or Screening-Grade record shall not by itself enter the formal compliance-decision path. Such records may enter the screening and alerting path for anomaly detection, operator review, corroboration requests, or deployment of higher-capability instrumentation.

  An Unsupported record shall be excluded from formal compliance decision logic, array-level formal fusion, and regulatory reporting, and shall carry the `UNSUPPORTED` state.

  The term `Supported` shall not be used as a capability class. The canonical capability classes are Compliance-Grade, Conditional Compliance-Grade, Screening-Grade, and Unsupported.

  Its principal functions are:

  - *Compliance-rule matching:* comparison of each estimated measurand against the applicable thresholds, license requirements, or monitoring criteria;

  - *Decision logic execution:* application of the adopted decision rules to classify the screening comparison as `WITHIN_LIMIT`, `OUTSIDE_LIMIT`, or `INDETERMINATE` (or `ASSESSMENT_UNAVAILABLE` when the measurement is unsuitable for comparison), without establishing formal compliance or non-compliance;

  - *Threshold exceedance detection:* identification of events in which one or more measurands depart from their permitted range;

  - *Anomaly handling:* processing of abnormal system or signal conditions that merit operator attention even when a formal violation is not established;

  - *Alert generation:* creation of notifications, warning flags, or event markers for operator review;

  - *Decision-context recording:* storage of supporting measurands, timestamps, processing parameters, rule set, and relevant metadata required to justify the alert or compliance decision.

  For current screening, the rule evaluation stage shall apply, for the admitted outputs, the comparisons of the Output Package of `00_sdr_sensor_design` and the Alerting Rules of that document, and, for other measurands, the rule named in the screening procedure of that measurand. Its output shall remain a screening comparison or alert and shall not establish formal compliance or non-compliance.

  Only under the optional future formal-decision path shall a measurand be evaluated using the uncertainty-aware decision rule identified by the applicable controlled regulatory profile. If that future-path profile does not uniquely identify an authorized decision rule, no formal compliance conclusion shall be issued and the result shall be classified as `UNABLE_TO_CONCLUDE`.

The uncertainty-aware treatment of formal compliance decisions is specified in the Compliance Decision Logic Contract of Part III.

## Array-Level Coordination for Distributed Regulatory Monitoring

Current array operation is the aggregation by `sensor_id` of Phase 6 of `00_sdr_sensor_design` (SCL-001). The inter-node calibration model, the cross-node consistency analysis, and the aggregation rule of this section are candidate material and bind nothing until a document defines them with an owner and a verification activity. All formal regulatory conclusions, formal fusion eligibility, and certification-dependent states in this section belong only to the optional future assurance proposal. Timing, calibration, health, consistency, and evidence controls remain relevant to reliable screening aggregation. The requirements below (“shall”) describe the candidate aggregation rule; they apply only when a future aggregation rule adopts them, and do not bind the current Phase 6 aggregation.

In a distributed regulatory monitoring deployment, the sensor array shall be treated as a coordinated measurement system rather than as a collection of independent SDR nodes. Each node may acquire, preprocess, and estimate local measurands independently, but any array-level conclusion shall be formed only after the participating nodes have been brought into a common calibration, timing, reference, and health framework. This layer is necessary to ensure that multi-node conclusions remain technically comparable, metrologically defensible, and auditable under regulatory review.

- **Inter-node calibration.** Each node shall retain the calibration and verification records applicable to the measurands admitted for joint use. The optional primary, field, and relative calibration hierarchy may be used only when separately adopted; it is not required for current screening. The array shall additionally maintain an inter-node calibration model that quantifies residual differences between nodes for the measurands intended for joint use. This model shall include, at minimum, frequency-reference offset, gain bias, passband-shape deviation, timestamp offset, and any site-dependent correction needed to compare measurements across locations. Inter-node calibration shall be verified periodically using a shared reference signal, a transportable reference source, or a controlled over-the-air reference transmission. Under a future aggregation rule, array-level screening aggregation would use only nodes whose residual mismatch remains within predefined acceptance limits for the relevant measurand.

- **Timing alignment.** All nodes contributing to common event detection, occupancy estimation, or corroborated compliance decisions shall operate against a common time base traceable to UTC or another approved reference. Timestamp uncertainty, holdover behavior, synchronization-loss state, and timing-validation results shall be recorded in metadata. For array processing, observations shall be aligned to a documented common epoch and window definition, with explicit tolerance on allowable inter-node skew. If the required timing tolerance is exceeded, the affected node may continue local monitoring, but it shall be excluded from time-critical multi-node conclusions until synchronization is restored.

- **Common reference distribution.** The array shall distribute or derive a common frequency and time reference appropriate to the target measurement class. For carrier-frequency compliance, the use of a disciplined external reference shall be preferred where the node-local oscillator is otherwise insufficiently stable for the required tolerance. The reference architecture shall specify the reference source, distribution method, holdover strategy, fault detection, and the procedure followed when a node loses reference lock. Any measurement obtained during reference loss shall be flagged according to its impact on metrological validity and may be downgraded to screening-only use where required.

- **Sensor health coordination.** The array management layer shall continuously supervise node health using both hardware and measurement-quality indicators. These shall include SDR connectivity, sample-loss status, gain state, clipping, DC contamination, I/Q residuals, thermal alarms, storage availability, network reachability, calibration validity, synchronization state, and reference-lock state. Health supervision shall classify each node as at least one of the following: operational for screening/support, degraded, or unavailable (formal compliance-use states belong only to the future assurance proposal). Array-level conclusions shall only use nodes whose health state is compatible with the uncertainty and decision rule of the associated measurand.

- **Cross-node consistency checks.** When multiple nodes observe the same licensed emission or event, a future aggregation rule would require cross-node consistency analysis before reporting an aggregated screening observation for personnel review. The consistency checks shall compare jointly used admitted measurands after correcting for known site, antenna, and propagation differences. At minimum, current screening should evaluate consistency of event time, occupancy declaration, and calibrated received power when jointly used; carrier-frequency, spectral, modulation, or other indicators apply only when their corresponding measurands have been admitted. Persistent disagreement beyond the documented uncertainty or quality limits shall trigger the outcome selected by the documented screening aggregation rule (Array Fusion Profile, AFP, defined below): exclusion of the outlying node, classification of the event as uncertain, or escalation for operator review. Under the optional future assurance proposal, formal fusion shall use the applicable AFP conflict-resolution rule. Cross-node agreement shall strengthen confidence, but disagreement shall never be silently averaged away.

- **Contribution of multiple nodes to one regulatory conclusion.**

  **Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

  In current scope, aggregation and cross-node consistency support personnel review only. The formal AFP eligibility, corroboration count, and formal decision-state mapping below do not authorize a current regulatory determination. Array-level regulatory conclusions shall be produced only under a controlled Array Fusion Profile (AFP). The AFP provides the measurand-specific parameters and deterministic fusion function required by the fusion contract defined here.

  For each measurand eligible for array-level fusion, the AFP shall identify at minimum:

  - measurand identifier and AFP revision;

  - eligibility requirements for participating nodes;

  - whether the measurand is fusible or shall remain node-local;

  - minimum number of independent eligible nodes $N_{\min}$;

  - maximum permitted observation-time separation $\Delta t_{\max}$;

  - required synchronization accuracy;

  - uncertainty-compatibility criterion;

  - inter-node calibration residual-mismatch acceptance limits, or a controlled reference defining those limits;

  - site-, antenna-, propagation-, or geometry-dependent corrections, where required;

  - corroboration rule;

  - deterministic mapping from admissible node-level decision states and consistency outcomes to exactly one array-level fusion state;

  - conflict-resolution rule; and

  - numerical weighting method, if numerical estimate fusion is authorized.

  No array-level formal regulatory conclusion shall be issued for a measurand unless a valid AFP entry exists for that measurand. Absence of a valid AFP shall produce the array-level state `UNABLE_TO_CONCLUDE` and shall not be interpreted as evidence of compliance or non-compliance.

  A node result shall be eligible to contribute to an array-level formal decision only when:

  1.  the local processing disposition is `FORMAL_DECISION_ELIGIBLE`;

  2.  the node calibration state is current;

  3.  the node synchronization state satisfies the applicable AFP requirement;

  4.  no unresolved suppressive flag applies;

  5.  the local uncertainty result is valid; and

  6.  all measurand-specific AFP eligibility requirements are satisfied.

  Screening-only records may be archived as supporting evidence but shall not contribute to the minimum corroboration count $N_{\min}$ for a formal array-level compliance determination.

  Let $N_e$ denote the number of eligible nodes remaining after application of the AFP eligibility, temporal-alignment, correction, and uncertainty-compatibility requirements. If $N_e < N_{\min}$, the array shall not issue a formal fused compliance conclusion and shall record `INSUFFICIENT_CORROBORATION`.

  If $N_e \geq N_{\min}$, the array shall apply the deterministic fusion mapping identified by the AFP. The mapping shall return exactly one of the following states: `COMPLIANT`, `NON_COMPLIANT`, `UNCERTAIN`, `UNABLE_TO_CONCLUDE`, or `INSUFFICIENT_CORROBORATION`. The AFP shall define the treatment of mixed or conflicting node-level states explicitly; conflicting evidence shall not be silently averaged into a definitive compliance conclusion.

  Where numerical estimate fusion is authorized, weighting shall be performed only according to the weighting method explicitly identified in the AFP. No implicit weighting based solely on node count, received signal level, or implementation convenience shall be used.

  The fused decision record shall preserve the AFP identifier and revision, participating and excluded nodes, exclusion reasons, local decision states, calibration states, synchronization states, uncertainties, applicable corrections, weighting values where applicable, consistency-check result, and final fusion state.

- **Array-level traceability and evidence.** Every aggregated screening observation, and any future formal fused decision, shall preserve the full chain of evidence linking the array result to the underlying node records. The archived record shall identify the participating nodes, their calibration states, synchronization states, health states, local uncertainties or quality information, aggregation or fusion weights where applicable, consistency-check outcomes, and the aggregation- or fusion-rule version used to form the final result. This ensures that the array result remains auditable and can be reconstructed during technical or legal review.

- **Degraded-mode operation.** The framework shall explicitly distinguish between full array operation and degraded array operation. Loss of one node, loss of common reference, excessive timing skew, or calibration expiry shall not necessarily halt all monitoring, but it shall automatically restrict which measurement classes remain valid. In degraded mode, the system may continue screening, situational awareness, or evidence collection, while suspending array-level compliance determinations that depend on the missing capability.

# Screening Measurement Guidance and Optional Future Compliance-Grade Framework

## Measurement Capability, Platform Limitations, and Suitability

The HackRF One was selected for large-scale deployment on the basis of cost and reconfigurability. Its use as a primary sensor node entails a trade-off between cost-efficiency and metrological rigor that must be explicitly characterized before measurements are used for screening or technical support to compliance assessment.

Regulatory emission masks for FM broadcast require out-of-band attenuation of several tens of dB; 70 dB is used in this document as an illustrative figure, with no instrument or clause cited for it, whereas the HackRF One’s 8-bit ADC offers a theoretical dynamic range of only $\approx$ 48 dB ($6.02 \times 8$ dB). In regulatory monitoring, the Effective Number of Bits (ENOB) is more critical than nominal bit depth: thermal noise, non-linearity, and input-power-dependent compression typically reduce practical resolution to $\approx$ 7 bits ($\approx$ 42 dB), with further degradation at the band edges of the 20 MHz observation window. This limitation renders ACLR measurements and any measurand dependent on high dynamic range unreliable without external filtering and strict gain-staging.

To maintain metrological integrity, gain staging shall be validated against clipping and linearity for the intended signal environment. A 6 dB headroom target may be used as a reference implementation, but it is not a universal current-baseline threshold. For the current occupancy and calibrated received-power baseline, acquisitions use a declared fixed receiver-gain configuration, with gain settings and amplifier state recorded in the acquisition record. Measurement validity still depends on measured clipping and other acquisition-integrity indicators; fixed gain alone is not evidence of a valid acquisition. AGC is retained only as a candidate alternative mode and is not part of the current Requirements Baseline unless separately validated and explicitly admitted.

If AGC is later admitted, its state shall be recorded and timestamped for every sample block; absence of this metadata shall trigger `AGC_STATE_MISSING` and shall preclude calibrated received-power reporting for the affected acquisition.

The hardware’s wideband nature introduces three DSP-level pathologies that affect different parts of the compliance measurand set:

- **DC spectral artifact.** The LO leakage produces a narrowband spike at DC in the baseband spectrum. Offset tuning (setting $f_\mathrm{LO} = f_\mathrm{target} + f_\mathrm{off}$, $f_\mathrm{off} = f_s/4$) displaces the spike away from the measurement band and is the required mitigation for the single-target carrier-frequency pipeline. For the wideband captures that produce the admitted outputs, the DC artifact is controlled by the capture-plan rules of `00_sdr_sensor_design` (DC guard and serving capture). This increases acquisition complexity: precise mapping between the LO frequency, applied offset, and true RF frequency must be maintained and recorded in metadata.

- **I/Q imbalance.** Amplitude imbalance $g$ and phase error $\varphi$ between the I and Q channels produce a mirror image of the desired signal at $-f_\mathrm{offset}$ in the baseband spectrum. The correction applied in the preprocessing stage (a $2{\times}2$ widely-linear matrix with scalar $g$ and $\varphi$) is frequency-independent. Across the 20 MHz observation bandwidth, the HackRF One’s imbalance parameters are frequency-dependent; the scalar correction leaves a residual imbalance at frequencies remote from the calibration tone. Nodes operating with channel targets more than approximately 5 MHz from the calibration tone frequency **shall** re-estimate $g$ and $\varphi$ at a tone within 500 kHz of the target channel, or shall bound the residual mirror power by measurement and record it as an uncertainty contributor. The corrected mirror power **shall** remain below $-40$ dBc after correction. Compliance-purpose occupied-bandwidth estimation shall require an explicit `VERIFIED_PASS` residual status at the target-channel frequency. Results exceeding the threshold shall trigger `IQ_RESIDUAL`; results for which the residual cannot be demonstrated shall trigger `IQ_RESIDUAL_UNVERIFIED`. Either condition shall invalidate occupied-bandwidth compliance estimation. For the admitted outputs in wideband captures, image contamination is controlled by the image-rejection characterization and the `IMAGE_SUSPECT` rule of `00_sdr_sensor_design`.

- **Frequency-dependent noise floor.** The receive chain exhibits a non-flat noise and gain profile across the observation bandwidth. For current occupancy screening, sufficient relative receiver-response and local noise-floor characterization is required to demonstrate that frequency-dependent response does not invalidate the detection rule. The Tier 2/Tier 3 labels used elsewhere in this document are optional organizational terminology rather than current baseline requirements. The region-detection margin $\Delta_\mathrm{det}$ of the candidate Stage 4 procedure shall be established from the locally verified noise floor; the margin of the admitted occupancy detector is owned by `00_sdr_sensor_design` and is not restated here. A provisional default may be used only during commissioning and shall not be treated as a validated screening threshold until site verification is complete.

Local-oscillator phase noise and the nominal $\pm$ 20 ppm crystal reference accuracy constrain frequency stability. Carrier-frequency error is not a current required measurement output, so a GPSDO is not a system-level requirement for the present occupancy/power baseline. If carrier-frequency error is later admitted and its required accuracy/stability cannot be demonstrated with the baseline reference and verification method, an external GPSDO or equivalent disciplined reference may then become a measurand-specific requirement. The stricter GPSDO-based classification logic retained elsewhere therefore applies only to that candidate/future measurement objective.

The Stage 4 harmonic-rejection test is retained as a validity gate for broader or future measurement objectives that explicitly depend on that test. It does not suppress the two current occupancy/power screening outputs; the flag is informational on them (`zV`). Where the test is applicable but not yet implemented and validated, affected candidate outputs shall carry the `HARMONIC_UNVERIFIED` flag. Sites may be assessed for intermodulation risk by examining the wideband PSD for candidate energy at harmonic offsets from strong in-band carriers; such an assessment is supporting evidence and does not substitute for an applicable validated test.

The class-based suppression rule associated with Table 2 belongs only to the optional future measurand-classification framework. It shall not suppress the two current outputs merely because a broader candidate measurand is unsupported. For the present occupancy/power baseline, measurement release is governed by the Admitted-Output Validity Matrix of `zV`.

## Uncertainty Budget and Reporting

Uncertainty evaluation, calibration traceability, evidence completeness, and re-evaluation remain screening/support guidance. The detailed Compliance-Grade budget contract, MCC dependencies, and formal-decision handoff below are optional future assurance provisions, not mandatory screening certification. Missing or unreliable uncertainty shall remain visible and shall limit screening claims appropriately.

### Uncertainty Classification

Measurement uncertainty shall be evaluated and reported in accordance with the *Guide to the Expression of Uncertainty in Measurement* (GUM, JCGM 100:2008). Every reported compliance measurand shall be accompanied by a documented, itemized uncertainty budget that identifies all contributing sources, their type, their standard uncertainty value, and the calibration tier from which they are derived. The budget shall be archived with the measurement record and shall be traceable to the calibration certificate of the node that produced the result.

Uncertainty contributions are classified as follows.

- **Type A uncertainty ($u_A$).** Evaluated by statistical analysis of repeated observations under repeatability conditions. Type A contributions include thermal noise, digitization jitter, environmental fluctuations, and algorithmic repeatability. The standard uncertainty is the experimental standard deviation of the mean of $n$ repeated observations:

$$
          u_A = \frac{s}{\sqrt{n}},
          \quad
          s = \sqrt{\frac{1}{n-1}\sum_{i=1}^{n}(x_i - \bar{x})^2}.
$$

The number of observations $n$ shall be sufficient to make the Type A contribution statistically meaningful; a minimum of $n=10$ independent estimates is recommended for compliance-grade measurands.

- **Type B uncertainty ($u_B$).** Evaluated by means other than statistical analysis, including calibration certificates, manufacturer specifications, prior measurement data, engineering judgment, and physical modeling. Type B contributions include calibration residuals, reference-standard uncertainty, gain non-linearity, frequency-response flatness, and temperature drift. The standard uncertainty for a Type B contributor with stated limits $\pm a$ and assumed distribution $p$ is:

$$
          u_B =
          \begin{cases}
              a / \sqrt{3}, & \text{rectangular distribution,} \\
              a / \sqrt{6}, & \text{triangular distribution,} \\
              a / 2, & \text{normal distribution at } k=2.
          \end{cases}
$$

The assumed distribution shall be stated and justified in the uncertainty budget for each contributor.

When a finite effective number of degrees of freedom is required for coverage-factor selection, the Welch–Satterthwaite relationship shall be applied to mutually independent standard-uncertainty contributions $v_i=c_i u_i$, where $u_i$ is the standard uncertainty of the corresponding input quantity and $c_i$ is its sensitivity coefficient:

$$
\nu_\mathrm{eff}
=
\frac{u_c^4}
{\displaystyle\sum_i \frac{v_i^4}{\nu_i}},
$$

where $u_c^2=\sum_i v_i^2$ for the independent case. Contributions having $\nu_i=\infty$ contribute zero to the denominator. When material correlations are present, the covariance model defined below shall be used and the simple independent-component Welch–Satterthwaite expression shall not be applied without a documented correlation treatment.

For a Type A standard uncertainty obtained from $n$ independent observations using the sample standard deviation,

$$
\nu_i=n-1.
$$

For a Type B standard uncertainty, $\nu_i$ shall not be assigned from the assumed probability-distribution shape alone. The following rules shall apply:

1.  If the source calibration or reference record provides an applicable number of degrees of freedom, that value shall be used and its source recorded.

2.  If the evaluator assigns a documented relative uncertainty $r_i$ to the evaluated standard uncertainty itself,

$$
r_i=\frac{\Delta u_i}{u_i},
$$

then the associated degrees of freedom may be estimated as

$$
\nu_i\approx\frac{1}{2r_i^2}.
$$

The basis for $r_i$ shall be recorded in the uncertainty budget.

3.  When a Type B standard uncertainty obtained from an assumed distribution and fixed bounds is treated as exactly known for the purpose of the uncertainty model,

$$
\nu_i=\infty.
$$

4.  If neither a source value nor a defensible estimate of $\nu_i$ is available, the system shall not invent an arbitrary degrees-of-freedom value. The uncertainty budget shall instead be flagged `INCOMPLETE` until the treatment is documented.

The previous fixed fallback value $\nu_i=3$ shall not be used unless that value is explicitly supported by the source calibration record or by a documented uncertainty evaluation.

### Combined and Expanded Uncertainty

The combined standard uncertainty $u_c$ is obtained by combining all Type A and Type B standard uncertainty components. When all contributions are mutually independent, the combination reduces to a root-sum-square:

$$
    u_c = \sqrt{\sum_{i} (c_{A,i}u_{A,i})^2 + \sum_{j} (c_{B,j}u_{B,j})^2}.
$$

When two or more Type B contributors share a common physical cause — for example, gain non-linearity and frequency-response flatness both arising from the same front-end hardware — the independence assumption is not valid. In such cases the full GUM covariance form shall be used:

$$
    u_c^2 = \sum_{i} (c_i u_i)^2
    + 2\sum_{i}\sum_{j>i} r(u_i, u_j)\,c_i c_j\,u_i\,u_j,
$$

where $c_i$ and $c_j$ are the applicable sensitivity coefficients and $r(u_i, u_j)$ is the estimated correlation coefficient between contributions $u_i$ and $u_j$. The presence and magnitude of significant correlations shall be assessed and documented in the uncertainty budget. If correlations are unknown, they shall be assumed to be zero with a documented justification; this assumption shall be flagged as a limitation in the associated compliance record.

The expanded uncertainty $U$ is obtained by multiplying the combined standard uncertainty by a coverage factor $k$ (in this subsection $k$ is the coverage factor, not the FFT bin index of Part II):

$$
    U = k \cdot u_c.
$$

For regulatory reporting, $k = 2$ shall be used as the default, corresponding to an approximately 95% confidence interval under a normal distribution. When a finite effective number of degrees of freedom is required, $\nu_\mathrm{eff}$ shall be evaluated using the independent-component Welch–Satterthwaite expression above, or a documented covariance-aware extension when material correlations are present. The coverage factor $k$ shall then be selected from the $t$-distribution at the 95.45% level for $\nu_\mathrm{eff}$ degrees of freedom. Where the applicable Type B contributors are treated as having $\nu_i=\infty$, their terms vanish from the Welch–Satterthwaite denominator. The value of $k$ actually used shall be recorded in every compliance report alongside $U$.

### Authoritative Uncertainty-Budget Construction

The uncertainty-budget procedure shall consume the Stage 6 measurement-and-evidence record and construct one controlled `UncertaintyBudget` for each measurand.

The budget shall contain, at minimum:

- measurand identifier and measured value $x$;

- component identifier for every uncertainty contribution;

- standard uncertainty $u_i$ and its units;

- Type A or Type B classification;

- assumed distribution where applicable;

- sensitivity coefficient $c_i$;

- degrees of freedom $\nu_i$, including $\nu_i=\infty$ where justified;

- correlation or covariance information;

- evidence or calibration-record reference;

- combined standard uncertainty $u_c$;

- effective degrees of freedom $\nu_\mathrm{eff}$, where finite;

- coverage factor $k$;

- expanded uncertainty

$$
U=k\,u_c;
$$

- budget identifier and status.

The budget status shall be exactly one of

$$
\{
\texttt{COMPLETE},
\texttt{INCOMPLETE},
\texttt{INVALID}
\}.
$$

`INCOMPLETE` denotes missing mandatory evidence or an unresolved uncertainty treatment. `INVALID` denotes an internally inconsistent, failed, or otherwise unusable budget.

A final regulatory-purpose compliance determination shall require

$$
\texttt{budget\_status}=\texttt{COMPLETE}.
$$

If a mandatory uncertainty contribution, sensitivity coefficient, degrees-of-freedom treatment, correlation treatment, or source record is unavailable, the measurement may be retained as evidence but shall not be propagated as a final compliance determination.

The completed uncertainty budget shall be attached to the Stage 6 measurement-and-evidence record to form the decision-ready measurement record.

The value of $U$ propagated to the decision layer shall be the expanded uncertainty stored in that same controlled budget snapshot. A Stage 5 diagnostic such as $u_f$ shall not be substituted for $U$.

### Periodic Re-Evaluation

The uncertainty budget for each deployed node and each reported measurand shall be re-evaluated whenever any of the following conditions occurs:

- A Tier 1 or Tier 2 calibration is performed or a calibration certificate is renewed;

- A hardware change is made to any component of the receive chain, including antenna, feedline, LNA, filter, or SDR unit;

- A software or firmware update affects any stage of the processing pipeline that contributes to the measurand estimate;

- Tier 2 field verification reveals a drift exceeding the defined warning limit;

- Environmental conditions at the deployment site change in a way that may affect any Type B contributor (e.g., seasonal temperature range, installation of nearby transmitters).

Re-evaluation results shall be archived with a timestamp, the triggering condition, and the revised uncertainty budget. If the revised expanded uncertainty $U$ exceeds the guard-band width for any compliance-grade measurand, the affected measurand shall be downgraded to Screening-Grade until the uncertainty is reduced to an acceptable level or the decision rule is revised under documented authority.

Table 5 provides the normative summary view for the uncertainty budget of any compliance-grade measurand. All displayed entries shall be populated for measurands classified as Compliance-Grade or Conditional Compliance-Grade. The controlled `UncertaintyBudget` record defined in this subsection is the authoritative budget artifact and shall additionally retain, for each component, the assumed distribution where applicable, degrees of freedom, correlation/covariance treatment, units, and evidence reference, together with the budget identifier and status. The absence of those fields from the compact display table does not waive the controlled-budget requirements defined above. Screening-grade measurands may report a simplified qualitative assessment, provided it is clearly marked as such.

| **Uncertainty Source**                               | **Type** | **Standard Uncertainty** | **Sensitivity Coeff.** | **Contribution to $u_c$**                                                                                                                                                                                                                                                                                         |
|:-----------------------------|:------|:----------------:|:---------------:|:---------------------------|
| Measurement repeatability                            | A        | $u_{\text{repeat}}$      | 1                      | $u_{\text{repeat}}$                                                                                                                                                                                                                                                                                               |
| Thermal noise                                        | A        | $u_{\text{noise}}$       | 1                      | $u_{\text{noise}}$                                                                                                                                                                                                                                                                                                |
| Calibration uncertainty                              | B        | $u_{\text{cal}}$         | 1                      | $u_{\text{cal}}$                                                                                                                                                                                                                                                                                                  |
| Frequency reference drift                            | B        | $u_{\text{ref}}$         | 1                      | $u_{\text{ref}}$                                                                                                                                                                                                                                                                                                  |
| Gain quantization                                    | B        | $u_{\text{gain}}$        | $c_{\text{gain}}$      | $c_{\text{gain}} \cdot u_{\text{gain}}$                                                                                                                                                                                                                                                                           |
| Temperature effect                                   | B        | $u_{\text{temp}}$        | $c_{\text{temp}}$      | $c_{\text{temp}} \cdot u_{\text{temp}}$                                                                                                                                                                                                                                                                           |
| Algorithm resolution                                 | B        | $u_{\text{algo}}$        | 1                      | $u_{\text{algo}}$                                                                                                                                                                                                                                                                                                 |
| **Combined standard uncertainty $u_c$:**             |          |                          |                        | Eqs. in [Combined and Expanded Uncertainty](#combined-and-expanded-uncertainty)                                                                                                                                                                                                                                   |
| **Effective degrees of freedom $\nu_\mathrm{eff}$:** |          |                          |                        | Welch-Satterthwaite                                                                                                                                                                                                                                                                                               |
| **Coverage factor $k$:**                             |          |                          |                        | $t$-distribution at 95.45%                                                                                                                                                                                                                                                                                        |
| **Expanded uncertainty $U$ (95.45%):**               |          |                          |                        | $k \cdot u_c$                                                                                                                                                                                                                                                                                                     |

**Table 5.** Uncertainty Budget Template for Compliance Measurands

For each Type B contributor, the assumed probability distribution (rectangular, triangular, or normal) shall be stated and justified in the budget. The value of $k$ actually used shall be recorded alongside $U$ in every compliance report, together with $\nu_\mathrm{eff}$ when the Welch-Satterthwaite formula is applied.

### Worked Example: Carrier-Frequency Error Uncertainty

The numeric values in this example are illustrative only. They are not defaults and shall not be adopted without node-specific characterization. Every compliance-grade uncertainty budget shall use the values from the applicable MCC and shall cite the corresponding Tier 1 and Tier 2 calibration records.

For the carrier-frequency measurand on a GPSDO-disciplined node with $f_s = 2$ MHz and $N_{\mathrm{FFT}} = 8192$ (bin spacing $\Delta f_{\mathrm{bin}} = 244$ Hz), the following budget applies. The example assumes that $u_{\text{block}}$ comes from at least $n=10$ independent blocks with a large effective number of degrees of freedom, so that $k=2$ applies; with the default of 4 blocks ($\nu=3$), $k$ shall be taken from the Student $t$ distribution at 95.45 % (Combined and Expanded Uncertainty).

| **Source**                                          | **Type** |       **Value (Hz)**        |      **Contribution (Hz)**      |
|:----------------------------------------------------|:---------|:---------------------------:|:-------------------------------:|
| Block repeatability ($u_{\text{block}}$)            | A        | 500                         | 500                             |
| Thermal noise at SNR $>$ 20 dB ($u_{\text{noise}}$) | A        | 200                         | 200                             |
| Frequency reference (GPSDO) ($u_{\text{ref}}$)      | B        | 10                          | 10                              |
| Calibration residual ($u_{\text{cal}}$)             | B        | 100                         | 100                             |
| Interpolation resolution ($u_{\text{interp}}$)      | B        | $0.05 \cdot 244 \approx 12$ | 12                              |
| Environmental drift ($u_{\text{drift}}$)            | B        | 50                          | 50                              |
| Combined standard uncertainty $u_c$:                |          |                             | $\sqrt{\sum u_i^2} \approx 550$ |
| Coverage factor $k$:                                |          |                             | 2                               |
| Expanded uncertainty $U$:                           |          |                             | $2 \cdot 550 \approx 1100$      |

The carrier-frequency error shall be reported as, for example, $\Delta f_c = +2.3$ kHz, $U = 1.1$ kHz (coverage factor $k = 2$, approximately 95% confidence level). Metadata shall include the individual uncertainty components, the calibration-state identifier, the reference source, the observation timestamp, and the processing-software version.

# References

1.  S. Bradner, “Key words for use in RFCs to indicate requirement levels,” IETF, RFC 2119 (BCP 14), March 1997.

2.  Joint Committee for Guides in Metrology, “Evaluation of measurement data — Guide to the expression of uncertainty in measurement,” JCGM 100:2008.

3.  ISO 14253-1, “Geometrical product specifications (GPS) — Inspection by measurement of workpieces and measuring equipment — Part 1: Decision rules for verifying conformity or nonconformity with specifications.” Edition not recorded; not read in this review (UNV-2).

[^1]: Throughout this document, the key words “shall”, “shall not”, “should”, “should not”, and “may” are to be interpreted as described in RFC 2119 \[1\]. The force of “shall” is subject to the Authoritative Project Boundary: future assurance provisions are not current project obligations.

[^2]: While the above standard classes exist for professional equipment, this ad hoc class is suitable for low-cost SDR boards with several limitations.
