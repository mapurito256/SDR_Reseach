Authoritative Project Boundary - Current Scope. The project is limited to calibrated screening and technical support to compliance assessment. The system may provide calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts, and other technical evidence to support review by the responsible regulatory personnel. It shall not independently establish formal regulatory compliance or non-compliance.

The complete Compliance-Grade / Conditional Compliance-Grade / MQR / MCC qualification framework is not required by the current project scope and shall not be incorporated as a system requirement. References to that framework in supporting technical sources shall be treated as design or assurance proposals outside the current Requirements Baseline unless a future documented stakeholder-approved scope change explicitly introduces formal compliance-grade measurement certification.

Calibration, traceability, uncertainty or quality characterization, acquisition integrity, measurement-validity checks, hardware limitations, and reviewable technical evidence remain applicable where source-supported and necessary for screening/support. This boundary does not establish any new operational facts or approve additional measurands.

Source role and interpretation. This document supplies supporting technical evidence within the Problem Baseline scope; it cannot expand that scope. Throughout this document, Compliance-Grade, Conditional Compliance-Grade, Measurand Qualification Register (MQR), Measurand Capability Certificate (MCC), and all associated certification, registry, validity, renewal, revocation, independent qualification, and formal-decision eligibility provisions are optional future assurance proposals, not current mandatory system requirements. References to formal regulatory decisions or certification-based state transitions describe that future proposal only, even where mandatory wording is retained. No local procedure, certificate, operator override, or validation result supersedes this boundary.

Compatible technical constraints and qualification evidence remain screening/support guidance, subject to source-supported requirements admission. Calibration certificates and calibration records provide measurement traceability; they do not imply MCC issuance or compliance-grade certification. Broader measurand lists, acquisition products, and reference configurations do not independently expand the current Problem Baseline scope.

Current Requirements-Admission Interpretation. For the current project, only FM channel occupancy and calibrated received power are admitted as required measurement outputs. Alternative acquisition settings, gain strategies, calibration hierarchies, hardwarecapability classifications, and additional measurands described in this document remain candidate implementation or validation evidence unless explicitly admitted into the versioned Requirements Baseline. The current operational baseline uses a deployment-validated sample rate, declared fixed receiver gain with acquisition-integrity checks, and only the minimum calibration/verification necessary for occupancy and calibrated received-power screening. AGC, additional measurands, and certification machinery remain non-baseline unless separately validated and explicitly admitted.

Definition ownership. The acquisition capture plan, estimators, occupancy detector, calibration model, and release rule of the two admitted outputs are defined in 00 sdr sensor design ; their validity framework is the Admitted-Output Validity Matrix in this document. Where this document's carrier-frequency procedure or operational provisions differ, those definitions prevail for the admitted outputs.

## Controlled Measurement and Compliance Assessment Support Lifecycle

## Estimation Pipeline of Measurands

A measurand-estimation procedure instantiates the Measurement Processing Engine for a specifically defined quantity. Each procedure shall identify its measurand, required inputs, processing stages, calibration dependencies, validity conditions, quality indicators, uncertainty treatment, and retained evidence.

The procedure defined below provides a candidate/supporting reference implementation for estimating the carrier centre frequency of an FM broadcast signal. Carrier centre frequency is not a current required measurement output; this procedure does not expand the present occupancy/received-power Requirements Baseline and becomes normative only if that measurand is later explicitly admitted. The HackRF One is used as the reference acquisition platform; consequently, HackRF-specific settings and numerical defaults in this subsection describe only that reference implementation and shall not be interpreted as current baseline requirements unless independently admitted as acceptance criteria.

Measurand Definition. Within this candidate procedure, the primary estimated quantity is the RF carrier centre frequency

<!-- formula-not-decoded -->

When an assigned or nominal channel frequency f assigned is available, the corresponding frequency deviation is

<!-- formula-not-decoded -->

The measurement record shall distinguish the estimated frequency, frequency-reference correction, estimator-quality indicators, and any subsequent comparison against an applicable frequency tolerance.

Procedure Inputs. The minimum inputs to the procedure are:

- ❼ retained complex baseband samples x [ n ];
- ❼ SDR local-oscillator frequency f LO ;
- ❼ sampling frequency f s ;
- ❼ receiver gain and hardware configuration;
- ❼ observation start time and acquisition duration;
- ❼ assigned or expected channel frequency, when available;

- ❼ frequency-reference calibration state and correction;
- ❼ applicable acquisition-integrity indicators.

Absolute power calibration is not required solely to estimate carrier centre frequency. When calibrated power or power spectral density is reported as an additional measurand, a separately validated amplitude-calibration model shall be applied.

Reference Processing Sequence. The reference carrier-frequency procedure is organized into six stages:

## Acquisition → Preprocessing → Spectral Estimation → Candidate Detection → Frequency Estimation

Each stage shall expose its relevant inputs, outputs, parameter values, and quality states so that the final result remains traceable to the retained observation.

- Stage 1: Acquisition Configuration and Integrity Validation. The acquisition stage constructs and records the SDR configuration used for one observation. The sampling frequency shall be a declared deployment parameter validated for sustained operation on the actual SDR/host configuration; a nominal hardware maximum rate alone is not evidence of acceptable sustained acquisition.

For the HackRF One reference implementation, offset tuning may be used to move the expected FM signal away from the receiver DC region:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

subject to validation that the complete analysis region remains inside the usable complex-baseband span.

The acquisition record shall contain, at minimum,

<!-- formula-not-decoded -->

together with individual gain settings, amplifier state, hardware identity, frequencyreference state, capture duration, and calibration identifiers. For the current occupancy/power baseline, the reference gain mode is declared fixed gain. AGC is nonbaseline and may be used only after separate validation and explicit requirements admission; a fixed gain setting does not replace the clipping and acquisition-integrity checks below.

A reference default is Raw interleaved I/Q samples are converted to normalized complex samples according to the receiver representation. For signed 8-bit HackRF samples,

<!-- formula-not-decoded -->

A configurable settling or warm-up interval may be discarded after tuning, but its duration shall be recorded as an implementation parameter rather than embedded as a regulatory requirement.

Acquisition validation shall detect and propagate at least:

- ❼ ADC or sample clipping;
- ❼ sample loss or host-buffer overrun, when detectable;
- ❼ invalid receiver configuration;
- ❼ unavailable or invalid frequency-reference state.

Afixed receiver-gain value shall not by itself be treated as evidence that clipping cannot occur. Actual acquisition-integrity indicators shall control the corresponding validity state.

- Stage 2: Preprocessing and Receiver-Impairment Control. Preprocessing prepares the retained I/Q sequence for spectral analysis while preserving the original acquisition as evidence when required by the evidence retention policy.

The reference implementation comprises three operations:

- 2a. DC-region mitigation.

Residual receiver DC contamination may be suppressed when it can interfere with subsequent detection. For an FFT-based implementation, a narrow region around zero baseband frequency may be identified and reconstructed from adjacent spectral information.

The correction bandwidth, FFT length, interpolation rule, and affected frequency bins shall be retained as processing metadata.

DC correction shall never alter the definition of the RF frequency axis, and the uncorrected acquisition shall remain distinguishable from the corrected processing stream.

- 2b. I/Q imbalance correction.

When a valid I/Q calibration is available, a correction may be applied to the complex samples. For the matrix correction, define the real I/Q vector representation

<!-- formula-not-decoded -->

Writing ˜ x IQ [ n ] = [ ˜ x I [ n ] , ˜ x Q [ n ]] T , the corrected complex sample passed to downstream processing is ˜ x [ n ] = ˜ x I [ n ] + j ˜ x Q [ n ].

where g represents amplitude imbalance and ϕ represents phase error.

The calibration source and calibration-state identifier shall accompany the correction. Mirror-suppression measurements may be retained as diagnostics but shall not be interpreted as valid when no suitable evaluation reference is available.

- 2c. Relative spectral-baseline estimation.

A frequency-dependent relative baseline may be estimated from multiple windowed FFT frames:

<!-- formula-not-decoded -->

The percentile p , number of frames K , FFT length, window, smoothing operation, and occupancy-protection rule constitute procedure parameters.

Signal-containing bins should be excluded or down-weighted before the baseline is used for detection.

The Stage 2 output consists of the corrected processing stream, the relative spectral baseline, the preprocessing configuration, and all applicable receiver-impairment diagnostics.

- Stage 3: Spectral Estimation and RF Frequency Mapping. For M complete frames of length N FFT , a window-normalized power spectral-density estimate is

<!-- formula-not-decoded -->

with averaged estimate

<!-- formula-not-decoded -->

The selected FFT size, averaging count, window function, frequency resolution, and effective observation duration shall be recorded.

For an unshifted complex-baseband acquisition, the RF frequency corresponding to baseband bin k is

<!-- formula-not-decoded -->

If an explicit digital frequency translation is subsequently applied, its translation frequency shall be included exactly once in the frequency-axis transformation.

Offset tuning shall not be subtracted a second time merely because f LO was originally derived from f target + f off .

For carrier-frequency estimation, spectral amplitudes may remain in relative units provided that detection and estimator definitions remain internally consistent.

When absolute spectral level is required, a validated calibration model may be represented generically as

<!-- formula-not-decoded -->

where C amp ( f ) contains the applicable calibrated receiver and RF-path corrections.

- Stage 4: Signal-Region Detection and Candidate Validation. Stage 4 identifies occupied spectral regions rather than isolated spectral lines.

A frequency-dependent threshold may be constructed as

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

For each connected candidate region [ k s , k e ], the procedure may derive:

- ❼ peak frequency and spectral level;
- ❼ local baseline level;
- ❼ signal-to-baseline or SNR estimate;
- ❼ occupied-region width W occ = f [ k e ] - f [ k s ];
- ❼ edge midpoint f edge = f [ k s ]+ f [ k e ] 2 ;
- ❼ excess-power centroid f cent ;
- ❼ regional prominence;
- ❼ DC-proximity, mirror, clipping, or other artefact indicators.

Gap-closing widths, minimum-region widths, candidate-width ranges, detection margins, prominence thresholds, and deduplication distances are procedure parameters. Their numerical values shall be established through validation.

Any candidate-ranking score is an algorithm-selection mechanism and shall remain distinct from measurement validity or regulatory confidence.

Placeholder checks that do not execute a defined test shall be identified explicitly as unimplemented and shall not contribute to a validity decision.

- Stage 5: Carrier Centre-Frequency Estimation. Stage 5 estimates the centre frequency of the selected signal region using multiple complementary estimators.

with initial occupancy rule Peak-interpolation estimate. Let k ⋆ denote the selected local maximum and define the three linear spectral ordinates from the Stage 3 PSD estimate as

<!-- formula-not-decoded -->

Then

Edge-midpoint estimate.

Excess-power centroid.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

and, when the estimator validity conditions are satisfied,

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Estimator-Selection Contract. Estimator selection and fallback order shall be justified by validation over the expected modulation, SNR, receiver, and interference conditions and shall be implemented through a controlled, versioned estimator-selection contract

<!-- formula-not-decoded -->

For each validated operating domain, the contract shall define:

- ❼ the designated primary estimator;
- ❼ the ordered list of authorized fallback estimators;
- ❼ the validity conditions applicable to each estimator;
- ❼ the rule for handling disagreement among simultaneously valid estimators;
- ❼ the condition under which no estimator is accepted; and
- ❼ the estimator-selection rule identifier and revision.

The authorized estimator set for the reference implementation is

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

denote satisfaction of the validated conditions for estimator j . Selection shall proceed according to the ordered estimator list stored in S est . The first estimator in that list for which V j ( i ) = True shall be selected.

If no authorized estimator satisfies its validity conditions, the carrier- frequency estimate shall be marked unavailable and the measurement shall proceed to the measurementvalidity logic with an estimator-failure condition.

Whenever a non-primary estimator is selected, the measurement record shall contain:

- ❼ the selected estimator;
- ❼ the primary-estimator rejection reason;
- ❼ the fallback reason; and
- ❼ the active estimator-selection contract revision.

No implementation-default estimator order shall be used when a validated estimatorselection contract is absent. If the applicable validated contract is absent or cannot be resolved for the active operating domain, no estimator shall be selected and the carrier-frequency estimate shall be marked unavailable.

Let j ⋆ denote the estimator selected by the active contract. When an estimator is accepted, the uncorrected carrier estimate used by the downstream frequency-reference correction shall be defined as

<!-- formula-not-decoded -->

If no estimator is accepted, ˆ f raw shall remain undefined and no corrected carrier estimate shall be formed.

## Frequency-reference correction.

<!-- formula-not-decoded -->

where ε ref is obtained from the current frequency-reference calibration state.

The measured deviation from the assigned frequency is

<!-- formula-not-decoded -->

For observation i , let Repeatability assessment. For block or repeated-observation estimates { ˆ f c,i } ,

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The block construction rule, number of blocks, and minimum usable block count shall be declared as procedure parameters.

Measurement-uncertainty treatment. The record shall distinguish validated measurement uncertainty from heuristic estimator-consistency indicators.

A regulatory uncertainty value shall be reported only when supported by an established uncertainty model containing the relevant contributions and their method of combination.

- Stage 6: Measurement Validation, Quality Indicators, and Result Assembly. Stage 6 combines the acquisition, preprocessing, detection, estimation, and calibration states into one traceable measurement record.

Three output domains shall remain separate:

1. the measurement result;
2. the measurement-validity state;
3. diagnostic quality indicators.

Reference quality flags may include:

- ❼ DC PROXIMITY ;
- ❼ IQ RESIDUAL ;
- ❼ LOW SIGNAL QUALITY ;
- ❼ GAIN SATURATION ;
- ❼ SAMPLE LOSS ;
- ❼ BLOCK REPEATABILITY ;
- ❼ METHOD DISAGREEMENT ;
- ❼ FALLBACK ESTIMATOR USED ;
- ❼ UNCALIBRATED REFERENCE .

Each flag shall be classified as informational, measurement-qualifying, or measurementinvalidating.

A composite score may be retained as a diagnostic confidence index

<!-- formula-not-decoded -->

but shall not replace measurement uncertainty, override calibration validity, or be interpreted as a probability of regulatory compliance.

The final record shall contain, at minimum:

- ❼ acquisition identifier;
- ❼ assigned or expected frequency;
- ❼ estimated carrier centre frequency;
- ❼ deviation from assigned frequency;
- ❼ selected estimator and fallback state;
- ❼ candidate-region limits;
- ❼ occupied-region width;
- ❼ signal-quality indicator;
- ❼ repeatability statistic;
- ❼ validated uncertainty, when available;
- ❼ estimator-disagreement diagnostics;
- ❼ acquisition-integrity flags;
- ❼ calibration identifier and state;
- ❼ FFT, window, averaging, and observation metadata;
- ❼ software and procedure versions;
- ❼ measurement-validity state.

For M non-overlapping FFT frames,

<!-- formula-not-decoded -->

Total acquisition duration and effective measurement duration shall be reported separately when they differ.

## Reference-Implementation Parameters and Acceptance Specification

The reference implementation shall distinguish:

1. externally imposed requirements;
2. platform constraints;
3. validated criteria;

4. implementation defaults;
5. diagnostic thresholds.

Every parameter shall belong to exactly one authority class. Implementation status is orthogonal to authority class; UNIMPLEMENTED shall not be used as an authority class.

-

- EXTERNAL REQUIREMENT : Imposed by an identified external regulatory or measurement source.

-

PLATFORM CONSTRAINT : Determined by hardware, firmware, driver, or device interface.

-

-

- VALIDATED CRITERION : Established through documented validation and used in measurementvalidity logic.

REFERENCE DEFAULT : Nominal setting for the reference implementation.

-

DIAGNOSTIC THRESHOLD : Used for warnings, ranking, or diagnostic interpretation.

- Implementation status UNIMPLEMENTED : Tracked separately from authority class when a mechanism is represented in the design or interface but is not active as a validated measurement mechanism. This status may accompany any applicable authority class.

Each controlled parameter shall identify:

identifier + value + units + authority class + range + source/validation + version

Reference parameters may include:

- ❼ offset-tuning rule;
- ❼ DC separation;
- ❼ receiver gain limits;
- ❼ warm-up duration;
- ❼ FFT lengths;
- ❼ averaging counts;
- ❼ spectral-window selection;
- ❼ baseline percentile;
- ❼ baseline smoothing;
- ❼ detection margin;
- ❼ region-width limits;

- ❼ prominence threshold;
- ❼ mirror-test tolerance;
- ❼ candidate-ranking weights;
- ❼ interpolation-validity thresholds;
- ❼ repeatability warning limits;
- ❼ diagnostic confidence parameters.

Measurement-Acceptance Gates. The procedure shall evaluate deterministic gates before a measurement is released for regulatory assessment.

- Gate A1 - Configuration Validity: Supported receiver configuration, valid frequency span, and complete configuration metadata are required.
- Gate A2 - Acquisition Integrity: Clipping, sample loss, buffer overrun, or corrupted acquisition shall be classified according to the active validated measurement-validity matrix. No acquisition-integrity condition shall be assigned a qualifying or invalidating consequence solely by implementation default.
- Gate A3 - Calibration Validity: A valid frequency-reference state is required for screening carrier-frequency comparison.
- Gate A4 - Spectral-Estimate Validity: Sufficient samples, complete FFT frames, finite spectral values, valid frequency mapping, and processing metadata are required.
- Gate A5 - Candidate Validity: At least one signal region shall satisfy the active candidatevalidation criteria.
- Gate A6 - Estimator Validity: A finite estimate satisfying the selected estimator's validity conditions is required.
- Gate A7 - Evidence Completeness: The mandatory evidence defined by the active operational monitoring profile shall be available.

Measurement-Validity States. The measurement procedure shall assign one of:

-

- VALID : All mandatory measurement gates are satisfied.

-

-

-

- QUALIFIED : The measurement remains usable but one or more non-invalidating conditions shall accompany the result.
- INVALID : A configuration, acquisition, processing, or integrity failure prevents the result from being treated as a valid measurement.
- NOT EVALUABLE : The declared measurand or required calibration cannot be established adequately.

The precedence is

<!-- formula-not-decoded -->

where ' &gt; ' denotes control precedence.

A diagnostic confidence score shall not alter this precedence.

Measurement-Validity Transition Contract. Measurement-validity state shall be determined by a controlled transition function

<!-- formula-not-decoded -->

where G Ai are measurement-acceptance-gate results and F j are active quality conditions or flags.

Each evaluated gate outcome and active flag condition shall resolve to exactly one control class under the active validated validity matrix. The applicable class may depend on validated triggering thresholds or severity conditions:

## { INFORMATIONAL , QUALIFYING , INVALIDATING , NOT EVALUABLE } .

The controlled validity matrix shall define, for every gate or flag:

- ❼ triggering condition;
- ❼ control class;
- ❼ affected measurand or processing stage;
- ❼ resulting minimum measurement-validity state;
- ❼ clearing or recovery condition; and
- ❼ validation source or criterion identifier.

The state shall then be assigned using the following precedence:

<!-- formula-not-decoded -->

## Accordingly:

- ❼ any active INVALIDATING condition shall produce INVALID ;
- ❼ in the absence of an invalidating condition, any active NOT EVALUABLE condition shall produce NOT EVALUABLE ;
- ❼ in the absence of the above, any active QUALIFYING condition shall produce QUALIFIED ;
- ❼ otherwise the measurement shall be VALID .

Informational conditions shall not alter the measurement-validity state. The classification of a quality flag shall not be inferred from its name; it shall be taken only from the active validated validity matrix. If the applicable validated validity matrix is absent, inactive, or cannot resolve an active gate or flag condition, the measurement shall not be released for regulatory assessment and shall be assigned NOT EVALUABLE . The measurement record shall retain the validity-matrix identifier and revision used to obtain the state.

## Admitted-Output Validity Matrix

The measurement-validity states, their precedence, and the transition contract defined above apply to the two admitted outputs. Each output is evaluated separately for every channel and full-band scan. This subsection is the controlled validity matrix those definitions require; its identifier and revision shall be stored with every record as validity matrix rev .

For the admitted outputs, this matrix replaces the suppression dispositions of z0 SpectrumSensingFM0 , the release conditions and flag precedence of z2 SpectrumSensingFM0 , and any implementation default. Gates A5 and A6 (candidate and estimator validity) do not apply to them. Gate A3 covers both the amplitude-calibration record and the receiver noise-response template used by the occupancy detector.

The occupancy release input v c of 00 sdr sensor design equals 1 exactly when the occupancy validity state is VALID or QUALIFIED . A calibrated-power value is released for screening only when the power validity state is VALID or QUALIFIED , with its qualifying flags carried in the record; an IMAGE SUSPECT power value also records the image residual as an uncertainty contributor. INVALID and NOT EVALUABLE records are retained as evidence and are not released. Flags raised in a capture that does not serve a channel do not apply to values taken from a capture that serves it.

Classes marked as proposals are open items in the deferred-item register until validated. Until then they apply as declared here, so that no admitted-output flag is left unresolved and none receives a consequence by implementation default.

For the admitted outputs, the remaining parts of this document (the carrier-frequency procedure, the validation programme V1-V10, commissioning, the Verification Profile, operational eligibility, evidence integrity, and the assessment states) are candidate guidance until admitted. The periodic-verification obligation for the admitted outputs is stated in 00 sdr sensor design .

## Validation and Performance Characterization of the Measurement Procedure

The carrier-centre-frequency procedure shall be validated before its outputs are used as technical support to compliance assessment.

Validation applies to a defined configuration baseline

<!-- formula-not-decoded -->

Validation Objectives. Validation shall determine whether the procedure:

1. produces acceptable carrier-frequency error;

Table 1: Admitted-Output Validity Matrix (revision AOVM-1). INV: INVALIDATING ; NE: NOT EVALUABLE ; Q: QUALIFYING ; I: INFORMATIONAL .

| Canonical (aliases)              | flag                             | Producer                         | Trigger                                                                                                                                  | Occ.   | Power   | Basis                                                |
|----------------------------------|----------------------------------|----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|--------|---------|------------------------------------------------------|
| RX OVERFLOW ( SAMPLE LOSS )      |                                  | Driver stack, writer             | Receive overflow during the scan                                                                                                         | INV    | INV     | 00 writer                                            |
| FRAME DROPPED                    |                                  | Writer                           | Sequence gap in published frames                                                                                                         | INV    | INV     | 00 writer                                            |
| ADC CLIP ( GAIN SATURATION       | )                                | Acquisition                      | Aretained raw sample equals 127 or - 128                                                                                                 | INV    | INV     | 00 gain chain                                        |
| HEADROOM LOW                     |                                  | Acquisition                      | H ADC < 6 dB without clip- ping                                                                                                          | I      | Q       | Proposal                                             |
| GAIN STATE MISSING               |                                  | Acquisition                      | Gain or amplifier state ab- sent from the record                                                                                         | INV    | INV     | 00 gain chain                                        |
| CONFIG INVALID                   |                                  | Gate A1                          | Unsupported configuration, incomplete metadata, or AGC enabled while non- baseline                                                       | INV    | INV     | Gate A1                                              |
| CAL INVALID                      |                                  | Calibration supervision          | No active valid calibration record (amplitude correction and noise-response template) for the frequency, gain state, and reference plane | NE     | NE      | 00 power cal- ibration                               |
| DC GUARD                         |                                  | Capture plan                     | Channel allocation intersects the capture's DC guard                                                                                     | INV    | INV     | 00 capture- plan rules                               |
| IMAGE SUSPECT                    |                                  | Capture plan                     | Expected image residual ex- ceeds P nf,c - ∆ img                                                                                         | INV    | Q       | 00 capture- plan rules                               |
| VACANT SET INSUFFICIENT Detector | VACANT SET INSUFFICIENT Detector | VACANT SET INSUFFICIENT Detector | &#124;V j &#124; < V min in the capture                                                                                                  | NE     | I       | 00 detector                                          |
| LOW SNR                          |                                  | z2 Stage 4                       | SNR peak < 10 dB                                                                                                                         | I      | I       | Diagnostic                                           |
| HARMONIC UNVERIFIED z2 Stage 4   | HARMONIC UNVERIFIED z2 Stage 4   | HARMONIC UNVERIFIED z2 Stage 4   | Harmonic test required but not validated                                                                                                 | I      | I       | z2 , unless the active proce- dure requires the test |

2. provides adequate repeatability;
3. correctly detects and selects the intended signal;
4. identifies invalid or qualified measurement conditions;
5. behaves predictably when fallback estimators are required;
6. preserves measurement traceability;
7. supports an adequate uncertainty model;
8. rejects or qualifies observations outside the validated domain.

Declared Validation Domain. The validation domain shall specify at least:

- ❼ RF frequency;
- ❼ input power;
- ❼ SNR;
- ❼ sample rate;
- ❼ receiver gain;
- ❼ modulation condition;
- ❼ observation duration;
- ❼ frequency-reference state;
- ❼ tuning offset;
- ❼ adjacent-channel and interference conditions.

It may be represented as a Cartesian product over the declared validation dimensions:

<!-- formula-not-decoded -->

where Q val indexes every validation dimension listed above and X q is its declared set of tested values or conditions. No listed dimension shall be omitted from the domain representation.

Operational measurements outside this domain shall not automatically inherit the validated performance claim.

## Reference Measurement Chain. Validation shall identify:

- ❼ reference signal source;
- ❼ reference frequency source;
- ❼ calibration identifiers;
- ❼ reference uncertainty;
- ❼ RF interconnection path;
- ❼ intermediate RF components;
- ❼ environmental conditions where relevant.

Let the reference frequency be f ref u ref .

Validation Test Classes. The minimum validation programme shall include:

- V1 - Frequency-Accuracy Characterization: For observation i ,

<!-- formula-not-decoded -->

Characterize mean error, standard deviation, and maximum absolute error.

- V2 - Repeatability: Use repeated independent acquisitions under nominally unchanged conditions.
- V3 - SNR and Input-Level Sensitivity: Measure candidate detection, measurement availability, frequency error, fallback rate, and invalidating conditions over the declared signal domain.
- V4 - Receiver-Gain Robustness: Identify inadequate-sensitivity, usable-gain, and overload regions.
- V5 - Offset-Tuning and Frequency-Axis Validation: Verify invariance of the reconstructed RF frequency under permitted tuning offsets and detect sign, indexing, or double-offset errors.
- V6 - Modulation-Condition Robustness: Compare estimator behaviour under representative FM modulation conditions.

with standard uncertainty

- V7 - Adjacent-Signal and Interference Robustness: Evaluate incorrect candidate selection, merging, carrier bias, edge bias, and centroid displacement.
- V8 - DC and I/Q Artefact Validation: Characterize artefact-detection effectiveness and false rejection.
- V9 - Acquisition-Failure Detection: Verify controlled clipping, sample-loss, or related integrity failures.
- V10 - Fallback-Estimator Validation: Establish the permitted operating domain, error, repeatability, and failure modes of every authorized fallback estimator.

Performance Metrics. For condition d ,

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Where false selection is possible,

<!-- formula-not-decoded -->

NOT EVALUABLE observations shall not be silently removed from performance reporting.

## Measurement-Uncertainty Evaluation. A generic model may be expressed as

<!-- formula-not-decoded -->

Where justified, a combined standard uncertainty may be written as

<!-- formula-not-decoded -->

Covariance terms shall be included when contributions are correlated. Expanded uncertainty may be expressed as

<!-- formula-not-decoded -->

with the coverage factor k reported explicitly.

and

## Validation States. Criterion-level states are

{ SATISFIED , NOT SATISFIED , NOT TESTED } .

Procedure-level states are:

VALIDATED : All mandatory criteria are satisfied throughout the declared validation domain.

CONDITIONALLY VALIDATED : All mandatory criteria are satisfied only within an explicitly documented restricted subset of the declared validation domain or under additional recorded operating restrictions.

-

-

-

NOT VALIDATED : One or more mandatory criteria are not satisfied.

-

VALIDATION INCOMPLETE : One or more mandatory criteria remain untested.

A missing test shall not be interpreted as successful validation.

## Operational Monitoring Profile and Deployment Controls

The operational monitoring profile defines how a validated monitoring node is configured, commissioned, operated, supervised, maintained, and withdrawn from service.

Each deployment shall operate under an identified profile

P mon .

The profile shall define:

- ❼ monitoring purpose and jurisdiction;
- ❼ service and frequency range;
- ❼ applicable measurands;
- ❼ approved hardware;
- ❼ software and parameter baseline;
- ❼ acquisition policy;
- ❼ calibration requirements;
- ❼ evidence-retention profile;
- ❼ communication and health requirements;
- ❼ applicable assessment rules.

Verification Profile. Each operational monitoring profile shall reference a controlled Verification Profile

<!-- formula-not-decoded -->

For every measurement capability permitted to enter the routine regulatory- assessment path, P ver shall define:

- ❼ verification class;
- ❼ verification method;
- ❼ required reference source;
- ❼ verification interval;
- ❼ warning interval or warning condition, when applicable;
- ❼ mandatory acceptance criteria;
- ❼ warning criteria;
- ❼ minimum number of valid verification observations;
- ❼ treatment of inconclusive verification;
- ❼ action required after verification failure;
- ❼ action required after verification expiry; and
- ❼ Verification Profile identifier and revision.

The interval shall be measured from the latest accepted verification event applicable to the active operational baseline. Let

t last verify

denote the time of the latest accepted verification and let

<!-- formula-not-decoded -->

denote the required interval in the active Verification Profile. The verification becomes overdue when

<!-- formula-not-decoded -->

A value of ∆ t ver shall not be supplied by an implementation default unless that value is explicitly authorized by the active Verification Profile. If no applicable active Verification Profile can be resolved, the verification state shall be VERIFICATION INCONCLUSIVE and the affected capability shall not enter the routine regulatory-assessment path.

## Operational Baseline.

<!-- formula-not-decoded -->

An unapproved configuration shall not silently inherit the validated status of an approved baseline.

## Commissioning. Commissioning shall verify:

1. node and hardware identity;
2. RF-path installation;
3. receiver configuration;
4. software/procedure versions;
5. parameter-set version;
6. frequency-reference operation;
7. calibration validity;
8. time reference;
9. sample-stream integrity;
10. absence of persistent overload;
11. evidence generation;
12. communication with supervision;
13. successful test observation.

The commissioning states are:

{ COMMISSIONED , CONDITIONALLY COMMISSIONED , NOT COMMISSIONED } .

## Node Operational States.

-

- OPERATIONAL : Approved configuration and mandatory measurement capabilities are available.

-

DEGRADED : Limited capability remains available under explicit qualification.

-

- MAINTENANCE : The node is intentionally removed from routine monitoring.

-

-

- OUT OF SERVICE : The node shall not produce measurements for routine regulatory assessment.

CONFIGURATION MISMATCH : The active configuration differs from the approved baseline.

Acquisition Policies. Supported policies may include:

- ❼ CONTINUOUS ;
- ❼ PERIODIC ;
- ❼ SCHEDULED ;
- ❼ EVENT TRIGGERED ;
- ❼ OPERATOR REQUESTED .

The active acquisition mode shall be retained with each observation.

## Node Health Model.

<!-- formula-not-decoded -->

Each health condition shall be classified as:

- ❼ INFORMATIONAL ;
- ❼ QUALIFYING ;
- ❼ MEASUREMENT BLOCKING ;
- ❼ NODE BLOCKING .

Frequency-Reference Supervision. The frequency-reference state shall be represented as:

{ REFERENCE VALID , REFERENCE DEGRADED , REFERENCE INVALID } .

A carrier-frequency measurement requiring calibration shall not receive VALID status when the reference is REFERENCE INVALID .

Degraded Operation. Node capability may be represented as

<!-- formula-not-decoded -->

Each capability may independently be available, qualified, or unavailable.

No Automatic Regulatory Actuation. The system shall not independently establish formal regulatory compliance or non-compliance. This restriction applies even when all measurement, validation, and authorization checks pass.

A node may automatically acquire observations, process measurements, apply configured decision rules, generate evidence-backed alerts, and request review.

It shall not independently initiate enforcement, transmitter control, countermeasures, or other external regulatory actuation solely from an automated assessment result.

Operational Measurement Eligibility. An observation may enter the routine regulatory measurement path only when all independently controlled lifecycle conditions required for that measurand are satisfied. Define

<!-- formula-not-decoded -->

The predicates shall be evaluated as follows:

-

E profile True only when an approved operational monitoring profile is active.

-

-

-

-

-

- E baseline True only when the active hardware, firmware, software, procedure, parameter, calibration, and profile baseline matches an approved operational baseline.
- E validation True only when the applicable measurement procedure is VALIDATED , or is CONDITIONALLY VAL and the requested observation lies within the explicitly restricted validated domain.
- E domain True only when the observation conditions lie within the applicable declared validation domain or an explicitly validated extension.
- E node True for OPERATIONAL operation when the requested capability is available. For DEGRADED operation, it is True only when the requested capability is explicitly available or qualified and the active monitoring profile permits that qualified use. It is False for MAINTENANCE , OUT OF SERVICE , and CONFIGURATION MISMATCH .
- E cal True only when all calibration states required by the measurand are current and valid.

-

-

- E verify True only when the verification state is VERIFIED , or VERIFIED WITH WARNING when the active Verification Profile explicitly permits continued use of the affected capability. It is False for VERIFICATION FAILED , VERIFICATION INCONCLUSIVE , and VERIFICATION OVERDUE .
- E acq True only when acquisition conditions satisfy the applicable measurement-acceptance requirements.

The states NOT VALIDATED and VALIDATION INCOMPLETE shall set E validation = False. If

<!-- formula-not-decoded -->

the observation may be retained for diagnostics or other explicitly authorized non-regulatory purposes but shall not enter the routine regulatory-assessment workflow.

## Evidence Management, Audit Trail, and Record Integrity

The evidence subsystem shall preserve the applicable provenance relationships across the lifecycle, including the following sequence when those stages occur:

<!-- formula-not-decoded -->

without silently overwriting earlier records.

Evidence Object Model. Evidence objects shall include the object types applicable to the observation lifecycle and required by the active evidence-retention profile, drawn from:

- Observation Record: Original acquisition and acquisition conditions.

- Raw Observation Artifact: Retained I/Q samples or declared retained subset.

- Derived Processing Artifact: PSD, baseline, candidate regions, estimator values, and diagnostics.
- Measurement Record: Measurand, applicable uncertainty or quality characterization, validity, calibration, and processing provenance.
- Assessment Record: Applicable regulatory requirement and decision rule when resolved; otherwise the unresolved-authority evidence or state that prevented resolution; and the assessment result.

- Review or Action Record: Authorized review, annotation, escalation, or disposition.

Each object shall have a unique identifier.

## Evidence Relationships.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The source record shall identify the retained assessment, verification, review, health, or other lifecycle record that triggered the action.

Derived artifacts shall also reference the processing execution that produced them.

## Time Reference. The system shall distinguish:

- ❼ acquisition time;
- ❼ processing time;
- ❼ measurement-record creation time;
- ❼ assessment time;
- ❼ operator-review or action time.

These shall not be collapsed into a single generic timestamp.

Raw-I/Q Retention Classes. The monitoring profile may define:

-

FULL IQ : Complete retained acquisition.

-

EVENT IQ : I/Q retained for configured events.

-

WINDOWED IQ : Bounded interval surrounding an event.

-

DERIVED ONLY : Only approved derived evidence retained.

Evidence Integrity. For evidence object E i ,

<!-- formula-not-decoded -->

where H ( · ) is an approved cryptographic hash function.

The record shall identify the hash algorithm, value, object identifier, object version, and generation time.

A hash establishes content integrity but does not by itself establish authorship or legal chain of custody.

Immutability and Supersession. Retained evidence records shall not be silently overwritten.

A revised record shall preserve:

- ❼ the original;
- ❼ the replacement;
- ❼ the relationship between them;
- ❼ reason for supersession;
- ❼ responsible actor or subsystem;
- ❼ transition time.

Reprocessing and Reinterpretation. Reprocessing the same observation shall generate a new measurement:

̸

<!-- formula-not-decoded -->

Reinterpreting an existing measurement under a revised rule shall generate a new assessment while retaining the same measurement reference:

<!-- formula-not-decoded -->

## Evidence-Completeness States.

-

COMPLETE : All evidence required for the record by the active evidence-retention profile exists and applicable integrity checks succeed.

-

-

PARTIAL : All mandatory evidence exists and applicable integrity checks succeed, but one or more non-mandatory evidence objects expected by the active profile are missing.

INCOMPLETE : Mandatory evidence is unavailable.

-

INTEGRITY FAILURE : One or more mandatory integrity checks fail.

Measurement validity, evidence completeness, and regulatory assessment shall remain independent state domains.

## Regulatory Assessment and Decision Logic

This is a screening/support comparison workflow. Its states describe technical comparisons for responsible personnel; none is a formal regulatory compliance or non-compliance determination. Measurement validation and lifecycle qualification do not create Compliance-Grade status or require an MQR/MCC framework.

Regulatory assessment begins only after a traceable measurement record has been produced.

The assessment sequence is

Measurement Record → Applicability Check → Regulatory Limit → Uncertainty Treatment → Assessm

Assessment Inputs. The assessment input record shall identify the following when available. Any required item that cannot be resolved shall be explicitly marked unresolved so that the applicable unresolved or unavailable assessment state can be produced:

- ❼ measurement identifier;
- ❼ measurement-validity state;
- ❼ evidence-completeness state;
- ❼ measured value;
- ❼ measurement uncertainty where required;
- ❼ measurand definition;
- ❼ assigned or authorized channel information where applicable;
- ❼ jurisdiction;
- ❼ regulatory source;
- ❼ regulatory limit;
- ❼ decision rule;
- ❼ assessment-procedure version.

## Applicability Gate. The assessment layer shall confirm:

1. jurisdiction;
2. radio service;
3. frequency band or channel;
4. measurand;
5. transmitter or station class where relevant;
6. applicable operating conditions;
7. effective regulatory version.

The applicability gate shall distinguish confirmed non-applicability from unresolved applicability.

If the authoritative applicability conditions have been identified and evaluated, and they demonstrate that the selected regulatory requirement does not apply to the observation, the result shall be

## ASSESSMENT NOT APPLICABLE

.

If applicability cannot be established because one or more required authoritative inputs are absent, ambiguous, conflicting, or otherwise unresolved, the result shall be

## ASSESSMENT UNRESOLVED

.

ASSESSMENT NOT APPLICABLE shall not be used as a substitute for missing applicability evidence. ASSESSMENT NOT APPLICABLE and ASSESSMENT UNRESOLVED are terminal applicability outcomes for the current assessment evaluation; measurement-validity and evidencecompleteness states remain recorded independently and shall not replace either outcome.

Evidence-Completeness Gate. COMPLETE and PARTIAL evidence states may proceed to technical comparison because PARTIAL denotes only missing non-mandatory evidence. INCOMPLETE or INTEGRITY FAILURE evidence shall produce

## ASSESSMENT UNAVAILABLE

.

The evidence-completeness state shall remain recorded independently from the measurementvalidity and assessment states.

Measurement-Validity Gate. VALID measurements may proceed to regulatory comparison.

QUALIFIED measurements may proceed only when the qualification does not conflict with the applicable decision rule.

INVALID or NOT EVALUABLE measurements shall produce

## ASSESSMENT UNAVAILABLE

.

Decision Rule. For an upper limit L , an example conservative rule is

<!-- formula-not-decoded -->

A result may be clearly outside the limit when

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

the outcome shall be treated as indeterminate unless the applicable authority defines another decision rule.

Assessment States. The minimum assessment-state model is:

-

WITHIN LIMIT : The measurement satisfies the applicable limit under the declared decision rule.

-

-

-

OUTSIDE LIMIT : The measurement fails the applicable limit under the declared decision rule.

INDETERMINATE : The measurement and uncertainty do not support an unambiguous classification.

ASSESSMENT UNAVAILABLE : The underlying measurement is unsuitable for comparison.

-

ASSESSMENT NOT APPLICABLE : The selected regulatory requirement does not apply.

-

ASSESSMENT UNRESOLVED : Insufficient authoritative information exists to determine the applicable requirement or decision rule.

These states shall not be represented as formal regulatory compliance or non-compliance determinations, legal findings, or enforcement decisions by the system.

Authorization Boundary. Detection of an RF emission and measurement of its technical characteristics shall remain separate from determination of transmitter authorization.

Absence of a station from a local database shall not independently establish unauthorized operation.

Where authoritative licensing information is unavailable, the system may record

## AUTHORIZATION UNRESOLVED

.

When Alert Generation. Alerts may be generated from assessment or operational states, including:

- ❼ repeated OUTSIDE LIMIT assessments;
- ❼ persistent INDETERMINATE results;
- ❼ recurring calibration failures;
- ❼ unresolved authorization state.

An alert is an operational notification and shall not constitute automatic regulatory enforcement.

## Periodic Verification, Surveillance, and Revalidation

Validation and commissioning do not establish indefinitely that field performance remains unchanged.

The monitoring lifecycle therefore includes:

| Validation → Commissioning → Operation → Verification →   |      Continue Operation , Corrective Action , Revalidation .   |
|-----------------------------------------------------------|---------------------------------------------------------------------|

## Verification Classes.

- Routine Operational Check: Frequent automated or operator-assisted health verification.

- Intermediate Performance Verification: Controlled measurement against a known reference.

- Formal Revalidation: Structured repetition of relevant validation activities following a material change or performance failure.

Intermediate Verification. For known reference frequency f ver ,

<!-- formula-not-decoded -->

Where frequency-error verification is required by the active Verification Profile, the criterion shall be expressed as

<!-- formula-not-decoded -->

where L ver shall be taken from the active Verification Profile and shall be traceable to validated performance and the measurement objective.

For repeated verification observations,

## Verification States.

-

-

-

-

-

VERIFIED : All mandatory criteria are satisfied.

VERIFIED WITH WARNING : Mandatory criteria remain satisfied but one or more warning conditions are active.

VERIFICATION FAILED :

At least one mandatory criterion is not satisfied.

VERIFICATION INCONCLUSIVE :

Available evidence is insufficient to evaluate the criteria.

VERIFICATION OVERDUE :

The required verification interval has expired.

## Failed-Verification Response.

<!-- formula-not-decoded -->

## Retrospective Impact Assessment. Let

t last valid

denote the most recent acceptable verification and

t fail

<!-- formula-not-decoded -->

Potentially affected measurements shall not be silently deleted or rewritten. Retrospective states may include:

- ❼ UNAFFECTED ;
- ❼ POTENTIALLY AFFECTED ;
- ❼ AFFECTED ;
- ❼ REPROCESSED .

the failure-detection time.

The initial review interval is

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## Return-to-Service Gate. Return to service requires

<!-- formula-not-decoded -->

For this gate, E corrective is True only when the required corrective-action record is complete and its closure is authorized; E baseline , E validation , E cal , and E verify shall use the explicit state mappings defined for operational eligibility; and E evidence is True only when the required return-to-service evidence state is COMPLETE . Successful corrective action alone shall not restore an affected capability.

Only when

<!-- formula-not-decoded -->

may the affected capability return to its approved operational state. A successful returnto-service decision does not by itself make a later observation eligible; each observation shall still satisfy E op .

## Revalidation Scope. Revalidation shall be classified as:

- No Revalidation Required: The validated chain is unchanged and post-correction verification confirms restoration.
- Targeted Revalidation: An identifiable subset of measurement functions or operating conditions is affected.
- Full Revalidation: The fundamental measurement model, hardware path, calibration method, estimator architecture, validity logic, or claimed operating domain has changed materially.

## Lifecycle-State Separation. The framework shall maintain independently:

| Procedure validation   | { VALIDATED , CONDITIONALLY VALIDATED , NOT VALIDATED , VALIDATION INCOMPL   |
|------------------------|------------------------------------------------------------------------------|
| Node operation         | { OPERATIONAL , DEGRADED , MAINTENANCE , OUT OF SERVICE , CONFIGURATION MISM |
| Verification           | { VERIFIED , VERIFIED WITH WARNING , VERIFICATION FAILED , VERIFICATION IN   |
| Measurement validity   | { VALID , QUALIFIED , INVALID , NOT EVALUABLE }                              |
| Evidence               | { COMPLETE , PARTIAL , INCOMPLETE , INTEGRITY FAILURE }                      |
| Regulatory assessment  | { WITHIN LIMIT , OUTSIDE LIMIT , INDETERMINATE , ASSESSMENT UNAVAILABLE , AS |

No state shall be inferred automatically from another unless an explicit transition rule has been defined.

## Closed Monitoring-System Lifecycle

The complete framework forms the following controlled lifecycle:

Functional Architecture

↓

Measurand Definition

↓

Measurement Procedure

↓

Controlled Parameters and Acceptance Gates

↓

Validation and Performance Characterization

↓

Commissioning and Operational Deployment

↓

Observation and Measurement

↓

Evidence Preservation

↓

Regulatory Assessment

↓

Periodic Verification and Surveillance

↓

Corrective Action / Revalidation

⟲

The architecture therefore maintains explicit separation among:

̸

̸

̸

̸

measurement = measurement validity = evidence completeness = procedure validation = node operation

This separation prevents implementation defaults, diagnostic scores, operational alarms, incomplete evidence, or hardware health states from being misinterpreted as regulatory findings.

The resulting framework defines a traceable path from RF acquisition through validated measurement and evidence-backed regulatory assessment while preserving explicit boundaries between automated technical processing and subsequent authorized regulatory action.