<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 15 de 19  |  anterior: zX-04_part4_restatements_of_00.md  |  siguiente: zX-05b_part5_array_level_coordination.md
origen: "Technical architecture and design.md", líneas 3205-3348 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

# Part V — Mixed text

## 1. FM Measurement Catalogue and Traceability Requirements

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

Table [tab:fm_measurands_operational] is a technical catalogue. For the current project, only the calibrated-received-power and channel-occupancy rows are admitted required outputs; all other rows remain candidate/supporting quantities pending explicit requirements admission. The table retains their operational definitions, units, estimation methods, calibration dependencies, reporting cadence, and reference context for future evaluation.

| **Measurand**                                 | **Symbol**                             | **Definition**                                                                                                                                                             | **Units**                             | **Estimation method**                                                                                              | **Calibration dependency**                                                                                                  | **Reporting interval**                  | **Compliance reference**                                                                                                                                                    |
|:----------------------------------------------|:---------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------------------------------------|:-------------------------------------------------------------------------------------------------------------------|:----------------------------------------------------------------------------------------------------------------------------|:----------------------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Carrier frequency error                       | $\Delta f_c$                           | Difference between the estimated channel center frequency and the assigned frequency of the monitored FM station.                                                          | Hz                                    | Spectral peak, centroid, or model-based estimation referenced to the node frequency standard.                      | High; depends on frequency-reference accuracy, offset calibration, and drift compensation ($^{*}$).                         | Periodic and event-triggered            | Assigned-frequency tolerance specified by the applicable regulator or station license.                                                                                      |
| Calibrated received power                     | $P_c$                                  | Admitted output $P_c$, defined only in `00_sdr_sensor_design`.                                                                                                             | dBm                                   | The estimator of `00_sdr_sensor_design` (Channel power integration).                                               | High; requires gain calibration, front-end response correction, and a documented reference plane.                           | Periodic                                | No listed source sets a limit; a threshold, when one is named, is a configuration parameter of the Output Package of `00_sdr_sensor_design`, in dBm at the reference plane. |
| Field strength                                | $E$                                    | Electric field strength at the monitoring antenna location, inferred from the calibrated receive chain and antenna factor.                                                 | dB$\mu$V/m                            | Conversion from calibrated received level using antenna factor, cable loss, and front-end corrections.             | Very high; valid only when antenna factor and end-to-end chain calibration are available.                                   | Periodic                                | Applicable field-strength rule, coordination criterion, or service-limit criterion adopted by the jurisdiction.                                                             |
| Occupied bandwidth                            | $B_{\mathrm{occ}}$                     | Width of the frequency band containing a specified percentage of the total integrated mean emission power.                                                                 | kHz                                   | Direct $\beta\%$ occupied-bandwidth measurement on the recorded spectrum.                                          | Moderate; depends on frequency-response flatness, RBW/FFT configuration, and interference control within the analysis span. | Periodic                                | Occupied-bandwidth or spectral-containment rule defined by the governing standard or license condition.                                                                     |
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

  2.  when Compliance-Grade status was reached through the Conditional Compliance-Grade qualification path, the associated MCC is current, valid, applicable to the recorded hardware/configuration, and identified in the measurement metadata;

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

The uncertainty-aware treatment of formal compliance decisions is specified in the Compliance Decision Logic Contract below.

