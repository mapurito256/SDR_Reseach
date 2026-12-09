<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 2 de 19  |  anterior: zX-00_preamble_scope_fence.md  |  siguiente: zX-02a_part2_candidate_functions_and_estimation_pipeline.md
origen: "Technical architecture and design.md", líneas 11-143 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

# Part I — Context and architecture

# SDR-Based Spectrum Monitoring System for FM Broadcast Compliance Assessment

## System Architecture and Design Methodology

- **Purpose and Scope.** This document describes the architecture, measurement framework, and candidate processing algorithms for a Software-Defined Radio (SDR) based FM broadcast compliance monitoring system. It is intended for:

  - RF engineers designing and deploying sensor nodes;

  - Regulatory bodies evaluating technical adequacy and metrological traceability;

  - Software developers implementing DSP processing pipelines;

  - System operators responsible for calibration, validation, and evidence archiving.

  This document is supporting architecture and measurement guidance, with an optional future assurance framework explicitly outside current scope. It is subject to the Authoritative Project Boundary and the source-role statement of `zV`. The framework addresses the complete monitoring chain with explicit treatment of calibration hierarchy, uncertainty propagation, node health, multi-node coordination, and audit-ready reporting.

- **Regulatory Context.** The **governing jurisdiction for this project is Colombia**, under the ANE framework identified in the approved Project Definition Baseline and `00_sdr_sensor_design` (CNABF / PTNFM within Resolución ANE 105 de 2020 and amendments in force on the Ctx 00 baseline date). The instruments, their editions and clauses, and the measurand or requirement each governs are recorded only in the Regulatory Source List of `00_sdr_sensor_design`. An instrument named in this document that is not admitted there does **not** establish current project applicability, controlling authority, or mandatory limits.

  For each deployment, the applicable regulatory basis shall be explicitly identified in the system configuration, measurement procedure, and reporting policy. All reported measurands, screening comparison outcomes, and technical assessments shall be traceable to the governing rule set, the calibration state of the measurement chain, and the documented processing and decision procedure used to produce the result.[^1]

## 3. Functional Decomposition of the Monitoring System

The architecture figure summarizes the design considerations and identifies the principal hardware and software components and their interconnections.

> **Architecture figure.** The source references `fig:Architecture`, but its figure input is commented out and no diagram file was included in the upload.

- **RF Front-End (Hardware Layer):** The monitoring node employs a SDR receiver as the antenna-coupled RF front end for operation in the VHF-II broadcast band (87.5–108 MHz). This stage captures incident RF energy, tunes the band of interest, and produces digitized complex baseband samples for downstream processing. A VHF-II antenna interfaces to the SDR input, and an LNA may be added when required to compensate for feedline loss or weak received signals. The suitability of this front end is governed by instantaneous bandwidth, dynamic range, frequency-reference accuracy and stability, noise figure, and gain configuration, since these parameters bound the fidelity of derived compliance measurands.

- **Signal Acquisition and Digitization:** The SDR streams raw complex baseband (I/Q) samples to the embedded host processor through a high-speed USB interface. These samples represent the instantaneous tuned observation bandwidth and permit simultaneous inspection of multiple contiguous FM broadcast channels within a single acquisition window, reducing the need for sequential retuning. The selected sample rate shall be validated on the target platform to ensure sustained operation without dropped samples, taking into account USB throughput, host buffering, and processing load.

- **Software Processing Engine:** The software processing engine implements the end-to-end DSP pipeline for *FM broadcast compliance monitoring*. Its functions may include spectrum estimation, channelization, carrier detection, demodulation, occupancy assessment, feature extraction, alarm generation, and compliance-metric evaluation. The primary output of this layer is not user-traffic recovery, but reported measurands, decision outcomes, and supporting evidence suitable for regulatory review.

- **Data Management and Reporting Layer:** Processed outputs shall be stored in a structured backend using time-stamped records and associated metadata, including frequency, site, station identifier, measurement type, and the comparison states of the Output Package of `00_sdr_sensor_design`. This layer supports historical trend analysis, event review, audit-ready report generation, controlled remote access through an API and monitoring dashboard, and automated notifications when predefined thresholds are exceeded in accordance with the operational monitoring policy.

## 4. Node-Level DSP Pipeline for FM Compliance Monitoring

The compliance monitoring pipeline transforms raw complex baseband observations into reported measurands, decision outcomes, and supporting evidence. However, the technical rigor of such a pipeline implementation is often challenged by the hardware-software interface.

> **Processing-pipeline figure.** The source references `Figures/processing_pipeline.tex`, which was not included in the upload.

| **Parameter**                              | **Theoretical**                             | **Practical (HackRF One)**                                                    | **Impact on compliance (affected measurands)**                                                                                                                                                                                                            |
|:-------------------------------------------|:--------------------------------------------|:------------------------------------------------------------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Dynamic range (ENOB-limited)               | 48.2 dB (8-bit)                             | 35–45 dB ($\approx$7 bit effective)                                   | Insufficient for high-attenuation mask checks. Primary impact: ACLR, field strength.                                                                                                                                                                      |
| SFDR                                       | $\approx$48 dBFS                    | 50–55 dBc                                                                     | Limited ability to distinguish weak spurs near strong carriers. Primary impact: ACLR, occupied bandwidth near band edges.                                                                                                                                 |
| I/Q imbalance (scalar correction residual) | 0 dB mirror rejection (ideal)               | ${<}{-}40$ dBc within $\pm$5 MHz of cal. tone; degrades at band edges | Mirror images bias spectral estimates and generate false candidates. Primary impact: carrier frequency estimation, occupied bandwidth. Frequency-dependent; re-calibration required per site channel (see Section “Measurement Capability, Platform Limitations, and Suitability”).                                    |
| LO phase noise                             | ${<}{-}100$ dBc/Hz at 10 kHz offset (ideal) | $-80$ to $-85$ dBc/Hz at 10 kHz offset (stock XO)                             | Broadens spectral estimates and raises close-in noise floor. Primary impact: carrier frequency error, occupied bandwidth edge interpolation. Mitigated by GPSDO with low-phase-noise 10 MHz reference.                                                    |
| Sampling rate (sustained)                  | Up to 20 Msps                               | Reported practical guidance: 10–16 Msps                                       | Deployment rate shall be established by sustained validation on the actual SDR/host configuration; neither the 20 Msps maximum nor the 10–16 Msps guidance is a normative current baseline. Primary impact: acquisition coverage and occupancy scan plan. |
| Frequency reference accuracy               | N/A (XO-dependent)                          | $\pm$20 ppm (stock XO)                                                | $\pm$2 kHz absolute error at 100 MHz; exceeds carrier-frequency compliance tolerance without GPSDO. Primary impact: carrier frequency error.                                                                                                      |

Theoretical vs. practical hardware performance of the HackRF One for regulatory FM monitoring. Affected measurands are identified to make the table actionable.

**a** Theoretical SFDR is expressed in dBFS (relative to full scale); practical SFDR is expressed in dBc (relative to a carrier tone). These are not directly comparable: a strong in-band carrier raises the apparent SFDR in dBc while the absolute spurious floor in dBm remains constrained by the 8-bit dynamic range. The dBFS figure governs compliance headroom calculations.

*Sources:* Dynamic range and SFDR values based on the MAX2837 datasheet and empirical HackRF One characterisation. Phase noise figures are indicative; site measurement is recommended for compliance-critical deployments.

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

