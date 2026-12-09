<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 14 de 19  |  anterior: zX-03c_part3_full_compliance_grade_requirements_and_decision_logic.md  |  siguiente: zX-05a_part5_measurement_catalogue.md
origen: "Technical architecture and design.md", líneas 3103-3204 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

# Part IV — Restatements of 00 and text with no owner

#### Metadata Requirements for Capability-Dependent Reporting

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

#### Uncertainty Budget and Reporting

For current calibrated screening and technical support, uncertainty or quality characterization shall be retained where source-supported and necessary to interpret the admitted measurement outputs; this does not activate the formal-decision uncertainty framework below or require the optional three-tier calibration hierarchy. For the admitted outputs the uncertainty is $U_{P,c}$ of the Output Package of `00_sdr_sensor_design`, and the occupancy output carries the state Uncertain and the statistic $U_c$ defined there. Under the optional future assurance proposal, each measurand entering the formal compliance-decision path shall be accompanied by a documented uncertainty evaluation in accordance with the Guide to the Expression of Uncertainty in Measurement (GUM) \[2\], traceable to the calibration and validation records applicable to that measurand and configuration.

The detailed uncertainty classification, uncertainty-aware formal compliance decisions, and re-evaluation requirements in the Uncertainty Budget Contract and Compliance Decision Logic Contract defined below apply only to that optional future formal-decision path.

## 2. System-Level Requirements for SDR-Based Monitoring Architectures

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

## Estimation Pipeline of Measurands

The estimation methods and acquisition/validity controls below are retained as screening/support guidance within the Project Definition Baseline scope. Any references to final compliance eligibility, MCCs, or certification prerequisites apply only to the optional future assurance proposal. Numerical estimates or validation results do not establish formal compliance or non-compliance.

#### Current Required Screening Outputs

For the current Requirements Baseline, the only required measurement outputs are channel occupancy and calibrated received power. Their screening computations shall not depend on capability classes, MCCs, or formal compliance-decision states.

The admitted outputs are produced from the wideband capture plan of `00_sdr_sensor_design`, not from the single-target acquisition of the reference carrier-frequency procedure below. Calibrated received power $P_c$, the released channel state $s_c$, and the duty-cycle statistics $D_c$ and $U_c$ are defined only in that document; this document restates no formula for them, and the names $O_T$ and $P_{\mathrm{occ}}$ used here denote $D_c$. Release of either output follows the Admitted-Output Validity Matrix of `zV`.

