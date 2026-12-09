Authoritative Project Boundary - Current Scope. The project is limited to calibrated screening and technical support to compliance assessment. The system may provide calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts, and other technical evidence to support review by the responsible regulatory personnel. It shall not independently establish formal regulatory compliance or non-compliance.

The complete Compliance-Grade / Conditional Compliance-Grade / MQR / MCC qualification framework is not required by the current project scope and shall not be incorporated as a system requirement. References to that framework in supporting technical sources shall be treated as design or assurance proposals outside the current Requirements Baseline unless a future documented stakeholder-approved scope change explicitly introduces formal compliance-grade measurement certification.

Calibration, traceability, uncertainty or quality characterization, acquisition integrity, measurement-validity checks, hardware limitations, and reviewable technical evidence remain applicable where source-supported and necessary for screening/support. This boundary does not establish any new operational facts or approve additional measurands.

Source role and interpretation. This document supplies supporting technical evidence within the Problem Baseline scope; it cannot expand that scope. Throughout this document, Compliance-Grade, Conditional Compliance-Grade, Measurand Qualification Register (MQR), Measurand Capability Certificate (MCC), and all associated certification, registry, validity, renewal, revocation, independent qualification, and formal-decision eligibility provisions are optional future assurance proposals, not current mandatory system requirements. References to formal regulatory decisions or certification-based state transitions describe that future proposal only, even where mandatory wording is retained. No local procedure, certificate, operator override, or validation result supersedes this boundary.

Compatible technical constraints and qualification evidence remain screening/support guidance, subject to source-supported requirements admission. Calibration certificates and calibration records provide measurement traceability; they do not imply MCC issuance or compliance-grade certification. Broader measurand lists, acquisition products, and reference configurations do not independently expand the current Problem Baseline scope.

Current Requirements-Admission Interpretation. For the current project, only FM channel occupancy and calibrated received power are admitted as required measurement outputs. Alternative acquisition settings, gain strategies, calibration hierarchies, hardwarecapability classifications, and additional measurands described in this document remain candidate implementation or validation evidence unless explicitly admitted into the versioned Requirements Baseline. The current operational baseline uses a deployment-validated sample rate, declared fixed receiver gain with acquisition-integrity checks, and only the minimum calibration/verification necessary for occupancy and calibrated received-power screening. AGC, additional measurands, and certification machinery remain non-baseline unless separately validated and explicitly admitted.

Definition ownership. The acquisition capture plan, estimators, occupancy detector, calibration model, and release rule of the two admitted outputs are defined in 00 sdr sensor design ; their validity framework is the Admitted-Output Validity Matrix of z1 SpectrumSensingFM0 . Where this document restates either of them differently, those owners prevail.

## Screening Measurement Guidance and Optional Future ComplianceGrade Framework

## Measurement Capability, Platform Limitations, and Suitability

The HackRF One was selected for large-scale deployment on the basis of cost and reconfigurability. Its use as a primary sensor node entails a trade-off between cost-efficiency and metrological rigour that must be explicitly characterised before measurements are used for screening or technical support to compliance assessment.

Regulatory standards (e.g., FCC Part 73, ANE Resoluci´ on 105) often mandate out-ofband emission attenuation exceeding 80 dB, whereas the HackRF One's 8-bit ADC offers a theoretical dynamic range of only ≈ 48 dB (6 . 02 × 8 dB). In regulatory monitoring, the Effective Number of Bits (ENOB) is more critical than nominal bit depth: thermal noise, non-linearity, and input-power-dependent compression typically reduce practical resolution to ≈ 7 bits ( ≈ 42 dB), with further degradation at the band edges of the 20 MHz observation window. This limitation renders ACLR measurements and any measurand dependent on high dynamic range unreliable without external filtering and strict gain-staging.

To maintain metrological integrity, gain staging shall be validated against clipping and linearity for the intended signal environment. A 6 dB headroom target may be used as a reference implementation, but it is not a universal current-baseline threshold. For the current occupancy and calibrated received-power baseline, acquisitions use a declared fixed receiver-gain configuration, with gain settings and amplifier state recorded in the acquisition record. Measurement validity still depends on measured clipping and other acquisitionintegrity indicators; fixed gain alone is not evidence of a valid acquisition. AGC is retained only as a candidate alternative mode and is not part of the current Requirements Baseline unless separately validated and explicitly admitted.

If AGC is later admitted, its state shall be recorded and timestamped for every sample block; absence of this metadata shall trigger AGC STATE MISSING and shall preclude calibrated received-power reporting for the affected acquisition.

The hardware's wideband nature introduces three DSP-level pathologies that affect different parts of the compliance measurand set:

- ❼ DC spectral artifact. The LO leakage produces a narrowband spike at DC in the baseband spectrum. Offset tuning (setting f LO = f target + f off , f off = f s / 4) displaces the spike away from the measurement band and is the required mitigation for the single-target carrier-frequency pipeline. For the wideband captures that produce the admitted outputs, the DC artefact is controlled by the capture-plan rules of 00 sdr sensor design (DC guard and serving capture). acquisition complexity: precise mapping between the LO frequency, applied offset, and true RF frequency must be maintained and recorded in metadata.
- ❼ I/Q imbalance. Amplitude imbalance g and phase error φ between the I and Q channels produce a mirror image of the desired signal at - f offset in the baseband spectrum. The correction applied in the preprocessing stage (a 2 × 2 widely-linear matrix with scalar g and φ ) is frequency-independent. Across the 20 MHz observation bandwidth, the HackRF One's imbalance parameters are frequency-dependent; the scalar

correction leaves a residual imbalance at frequencies remote from the calibration tone. Nodes operating with channel targets more than approximately 5 MHz from the calibration tone frequency shall re-estimate g and φ at a tone within 500 kHz of the target channel, or shall bound the residual mirror power by measurement and record it as an uncertainty contributor. The corrected mirror power shall remain below - 40 dBc after correction. Compliance- purpose occupied-bandwidth estimation shall require an explicit VERIFIED PASS residual status at the target-channel frequency. Results exceeding the threshold shall trigger IQ RESIDUAL ; results for which the residual cannot be demonstrated shall trigger IQ RESIDUAL UNVERIFIED . Either condition shall invalidate occupied-bandwidth compliance estimation. For the admitted outputs in wideband captures, image contamination is controlled by the image-rejection characterization and the IMAGE SUSPECT rule of 00 sdr sensor design .

- ❼ Frequency-dependent noise floor. The receive chain exhibits a non-flat noise and gain profile across the observation bandwidth. For current occupancy screening, sufficient relative receiver-response and local noise-floor characterization is required to demonstrate that frequency-dependent response does not invalidate the detection rule. The Tier 2/Tier 3 labels used elsewhere in this document are optional organizational terminology rather than current baseline requirements. The detection margin ∆ det shall be established by the validated occupancy procedure from the locally verified noise floor. A provisional default may be used only during commissioning and shall not be treated as a validated screening threshold until site verification is complete.

Local-oscillator phase noise and the nominal ± 20 ppm crystal reference accuracy constrain frequency stability. Carrier-frequency error is not a current required measurement output, so a GPSDO is not a system-level requirement for the present occupancy/power baseline. If carrier-frequency error is later admitted and its required accuracy/stability cannot be demonstrated with the baseline reference and verification method, an external GPSDO or equivalent disciplined reference may then become a measurand-specific requirement. The stricter GPSDO-based classification logic retained elsewhere therefore applies only to that candidate/future measurement objective.

The Stage 4 harmonic-rejection test is retained as a validity gate for broader or future measurement objectives that explicitly depend on that test. It does not by itself suppress the two current occupancy/power screening outputs unless their active validated procedure explicitly requires harmonic rejection. Where the test is applicable but not yet implemented and validated, affected candidate outputs shall carry the HARMONIC UNVERIFIED fl ag. Sites may be assessed for intermodulation risk by examining the wideband PSD for candidate energy at harmonic offsets from strong in-band carriers; such an assessment is supporting evidence and does not substitute for an applicable validated test.

The class-based suppression rule associated with Table 2 belongs only to the optional future measurand-classification framework. It shall not suppress the two current outputs merely because a broader candidate measurand is unsupported. For the present occupancy/power baseline, measurement release is governed by the acquisition-integrity, calibration, and validity conditions stated under the Current Practical Capability Baseline below.

Current Practical Capability Baseline. For the present Requirements Baseline, capability claims are required only for the two admitted outputs:

- ❼ Channel occupancy: supported for screening when the acquisition configuration and sample rate are validated, the detection and local-noise-floor procedure is validated, and acquisition-integrity conditions are satisfied.
- ❼ Calibrated received power: supported for screening when the fixed gain state is known and logged, the amplitude calibration is valid for the applicable frequency/gain configuration and defined reference plane, and clipping/acquisition-integrity checks pass.

All other quantities discussed below are outside the current Requirements Baseline unless later explicitly admitted. 'Outside current baseline' shall not be interpreted as 'technically impossible'; hardware limitations may still be retained as supporting evidence for future admission decisions. The release conditions above are implemented by the Admitted-Output Validity Matrix of z1 SpectrumSensingFM0 , which assigns each flag's consequence for each output.

- Capability Classification by Primary Measurand Optional future assurance proposal - outside current scope. The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of 'shall', 'mandatory', 'normative', or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

Table 2 summarises an optional future capability classification for a broader measurand catalogue when the monitoring node is implemented using the HackRF One SDR receiver. The classification reflects the limitations imposed by the 8-bit ADC (effective ≈ 7 bits, ≈ 42 dB dynamic range), ± 20 ppm uncalibrated frequency reference, front-end linearity, and noise floor characteristics described in Section .

Within that optional future framework, the classification is a baseline . A node reaches Compliance-Grade for a given measurand only when:

1. every mandatory precondition listed for that measurand in Table 2 has been implemented;
2. each precondition has been independently validated by a competent party other than the implementer; and
3. a current Measurand Capability Certificate (MCC) covering that measurand has been issued and stored in the evidence layer.

For a measurand whose baseline capability classification is not Unsupported, the absence of a valid MCC shall place the measurand in Screening-Grade for regulatory-purpose use. A measurand whose baseline classification is Unsupported shall remain Unsupported until that baseline classification has been formally revised after the stated reclassification criteria have been satisfied.

The MCC shall be issued by one of the following:

- ❼ an accredited calibration laboratory whose scope covers the applicable measurand and frequency band; or
- ❼ an internal competence role whose competence criteria are documented in the qualitymanagement system and whose independence from the deployment team is demonstrated.

An internal competence role is acceptable only when its competence criteria are documented in the deploying organization's quality manual, the quality manual is referenced by number and revision in the MCC, and the role is organisationally separated from the deployment and operations teams. Internal-role MCCs shall be co-signed by a technical reviewer who is independent of the issuing role.

Each MCC shall record at minimum:

- ❼ node identifier and hardware configuration;
- ❼ the measurand and the capability class being attested;
- ❼ the list of preconditions satisfied, each with a reference to the validation evidence;
- ❼ the uncertainty value associated with the measurand under the current calibration state;
- ❼ the issuing party, the date of issue, and the validity period;
- ❼ the conditions that trigger early renewal.

MCC validity is time-bounded. The default validity period is twelve months. The twelve-month default is provisional and shall be justified in the MCC with reference to the frequency-reference holdover characteristics, the front-end drift characteristics, and the applicable regulatory framework's calibration interval. Where any of these is stricter, the stricter interval shall apply. Early renewal is mandatory whenever: a Tier 1 or Tier 2 calibration is performed; a hardware component of the receive chain is changed; a software change affects a stage that contributes to the measurand; or a site condition changes in a way that affects a Type B uncertainty contributor. The MCC identifier shall be recorded in the metadata of every measurement record produced under that certificate. Expiry or revocation of an MCC reverts the affected measurand to Screening-Grade.

Issued certificates shall be recorded in a controlled registry maintained by the issuing party. The registry shall provide a query interface that the monitoring system can use to verify the validity of a certificate identifier before relying on it. The registry shall be append-only and shall record issue, renewal, revocation, and expiry events with timestamps. Certificates whose identifiers are not present in the registry, or whose validity period has lapsed, shall be treated as invalid.

An optional future MCC template, not required for current screening, is provided in Annex .

For Unsupported measurands, the listed factors are hardware-imposed disqualifying limitations that cannot be resolved by calibration or software alone; the required platform capability is stated to guide upgrade decisions. For Screening-Grade measurands, the listed items are mandatory qualifications that must be satisfied before the measurand output is used for any monitoring purpose.

- Capability State Machine. Optional future assurance proposal - outside current scope. The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of 'shall', 'mandatory', 'normative', or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

The capability classification in Table 2 is a baseline eligibility ceiling , not the instantaneous regulatory-use state of a deployed measurand. The runtime capability state shall be determined from the applicable baseline eligibility ceiling, the current MCC, and the current satisfaction of the MCC's mandatory preconditions.

For each measurand, capability state shall be interpreted as follows:

- Unsupported. A measurand whose baseline eligibility ceiling is Unsupported for the active hardware/configuration shall remain Unsupported and shall not enter the MCC capability-state transitions below. A controlled reclassification of the baseline eligibility ceiling, after the applicable platform and validation criteria have been satisfied, is required before a runtime Screening-Grade, Conditional Compliance-Grade, or Compliance-Grade state can be assigned.
- Screening-Grade. No current valid MCC exists for the measurand, the validation evidence supporting the MCC has been invalidated, or a mandatory precondition for regulatorypurpose use is not satisfied and the MCC does not explicitly authorize continued conditional use under that condition. A Screening-Grade measurand shall not support a regulatory-purpose compliance determination.
- Conditional Compliance-Grade. A current valid MCC exists and explicitly attests Conditional Compliance-Grade capability for the measurand, or explicitly permits continued restricted use of a measurand whose normal state is Compliance-Grade while a declared operational precondition is temporarily degraded. Every condition and restriction stated in the MCC shall remain satisfied. Conditional Compliance-Grade shall never be entered without a current valid MCC.
- Compliance-Grade. A current valid MCC exists, the MCC explicitly attests ComplianceGrade capability for the measurand, and every mandatory precondition for that measurand is currently satisfied and demonstrable.

For a measurand whose baseline eligibility ceiling is not Unsupported, the absence, expiry, revocation, registry failure, or invalidity of the applicable MCC shall place the affected measurand in Screening-Grade for regulatory-purpose use. An Unsupported measurand remains Unsupported until its baseline eligibility ceiling is formally revised.

The capability state of each measurand shall follow Table 3. All transitions shall be logged with the triggering condition, timestamp, active MCC identifier when applicable, and - where a transition is manual - the identity of the authorising reviewer. The log shall be retained in the evidence layer for the lifetime of the node.

A transition to a lower capability state shall be automatic when its trigger is detected and shall not require operator confirmation. Restoration to Conditional Compliance-Grade or Compliance-Grade shall require a documented reviewer confirmation that the applicable MCCis current and registry-valid and that all state-specific preconditions have been satisfied. A measurand in Screening-Grade shall not be reported in regulatory-purpose outputs.

- Upgrade Paths and Hybrid Architectures Optional future assurance proposal - outside current scope. The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of 'shall', 'mandatory', 'normative', or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework. Deployments that require compliance-grade measurement of measurands currently classified as Screening-Grade or Unsupported in Table 2 shall implement one of the following strategies. The strategies differ in scope: Strategy 1 achieves compliance-grade coverage across all primary measurands; Strategy 2 achieves compliance-grade determination through array-level corroboration while retaining HackRF One screening nodes; Strategy 3 supports progression of a defined subset of measurands toward higher validated capability states on the HackRF One platform through hardware augmentation and validation; any ComplianceGrade or Conditional Compliance-Grade status remains subject to the applicable preconditions and the optional future qualification and certification framework. In all cases, measurands classified as Conditional Compliance-Grade remain subject to the preconditions specified in Table 2, regardless of which strategy is adopted.
1. Hardware Upgrade. Replace the HackRF One with a higher-performance SDR platform offering 12-16 bit ADC resolution, lower phase noise, improved SFDR, and a factory-calibrated or externally disciplined frequency reference. Candidate platforms include the Ettus Research USRP B200/B210 and the Airspy R2 or Airspy Mini (241800 MHz); equivalent instrumentation-grade receivers operating across the VHF-II band (87.5-108 MHz) are also acceptable. Full Tier 1 calibration of the replacement platform is mandatory prior to compliance-use declaration. Measurands classified as Conditional Compliance-Grade in Table 2 remain subject to their precondition lists even after a hardware upgrade.
2. Hybrid Screening and Validation Architecture. Deploy HackRF One nodes for wide-area screening and event detection (Screening-Grade), supported by a smaller number of compliance-grade validation nodes equipped with higher-capability instrumentation at strategic locations. When a screening node triggers an alert, the event shall be corroborated by a compliance-grade node before any formal regulatory determination is issued. Corroboration shall follow the array-level fusion rules defined in Section 5, including eligibility criteria, inter-node calibration verification, timing alignment, and consistency checks. A single-node screening alert that cannot be corroborated within the defined time window and uncertainty bounds shall be retained as a provisional alert and escalated to operator review; it shall not constitute a standalone compliance determination.

3. External Reference and Filtering Augmentation. Retain the HackRF One platform and augment each node with the following, all of which are mandatory for compliance-use declaration of the affected measurands:
2. ❼ External GPSDO providing a traceable 10 MHz reference and 1 PPS timing signal (required for carrier frequency error);
3. ❼ External preselector or tunable bandpass filter to improve dynamic range for adjacentchannel measurements;
4. ❼ Documented LNA with characterised gain and noise figure, inserted and calibrated as part of the Tier 1 receive-chain calibration;
5. ❼ Automated AGC state logging and gain-step calibration, with per-block metadata recording as specified in Section ;
6. ❼ Implementation and validation of the Stage 4 harmonic rejection function prior to compliance-use declaration in any environment where intermodulation products from co-channel or adjacent FM stations may produce spurious candidates.

This approach improves the technical capability of carrier frequency error and channel occupancy without by itself assigning either measurand a higher capability class, and may support occupied bandwidth progressing toward Conditional Compliance-Grade, subject to completion of all preconditions listed in Table 2, documented uncertainty characterisation under the GUM framework, and the applicable optional future qualification and certification requirements. Field strength and adjacent-channel emission remain Unsupported under this strategy; compliance-grade assessment of these measurands requires Strategy 1.

## Reference Requirements for Full Compliance-Grade Deployments

Optional future assurance proposal - outside current scope. The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of 'shall', 'mandatory', 'normative', or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholderapproved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

The following requirements apply to each measurand when compliance-grade or Conditional Compliance-Grade reporting is sought. Requirements for measurands classified as Unsupported on the baseline HackRF One platform (field strength, ACLR) are scoped to upgraded or augmented platforms as defined in the Upgrade Paths section; they do not imply that these measurands are achievable on the unaugmented HackRF One. All requirements are in addition to, not in substitution for, the preconditions listed in Table 2.

- Carrier Frequency Error and Stability. ❼ Reference clock traceability. The SDR master clock shall be disciplined by a GPS-Disciplined Oscillator (GPSDO) or equivalent traceable reference providing a fractional frequency accuracy of ± 1 × 10 - 9 or better. An external Rubidium oscillator is acceptable only when it is itself GPSsteered or carries a current calibration certificate traceable to a national frequency standard; a free-running Rubidium standard does not satisfy this requirement.

- ❼ Estimation algorithm. Carrier centre frequency shall be estimated using the Stage 5 pipeline specified in the Estimation Pipeline section (parabolic interpolation primary, power centroid and edge midpoint as supporting estimators). The power-weighted centroid may be used as the primary estimator only when the peak-parabolic method is flagged invalid by the Stage 5 validity logic.
- ❼
- Carrier-frequency tolerance selection and guard-band decision logic.

Let T f denote the maximum permitted absolute departure of the measured carrier or centre frequency from the assigned frequency. Before a carrier-frequency compliance decision is made, T f shall be resolved from the applicable controlled regulatory profile.

The regulatory profile shall identify, at minimum:

-

jurisdiction and competent authority;

-

regulatory instrument and specific provision;

-

applicable service and station class;

-

any condition governing applicability of the tolerance;

-

the numerical value of T f and its unit; and

-

the revision or effective date of the regulatory source.

For United States FM broadcast stations subject to 47 CFR ➜ 73.1545(b), the tolerance shall be selected according to authorized transmitter output power:

<!-- formula-not-decoded -->

For another jurisdiction, T f shall be the corresponding carrier-frequency tolerance specified by the applicable controlled regulatory profile. The FCC values above shall not be used as defaults outside their stated applicability.

If the applicable tolerance cannot be uniquely resolved from the regulatory profile, no carrier-frequency compliance determination shall be issued and the result shall be reported as UNABLE TO CONCLUDE pending resolution of the governing criterion. Once T f has been resolved, the Guard-Band rule (7) shall be applied as

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

with all remaining cases classified as UNCERTAIN and handled according to the escalation procedure in Table 5.

- ❼ Uncertainty-driven escalation. As specified in Table 5, results in the uncertain zone shall trigger a repeated measurement cycle with 4 × extended averaging. If the result remains uncertain after three attempts, it shall be logged as UNRESOLVED and escalated to operator review.
- ❼ Reference drift monitoring. The GPSDO lock state and 1 PPS timing validity shall be recorded continuously. Any measurement acquired during a GPSDO unlock event shall be flagged UNCALIBRATED REFERENCE and classified as screeninggrade. Temperature of the SDR front-end shall be logged as a diagnostic field; if the node operates without a disciplined reference (e.g., during holdover), the estimated frequency drift based on the TCXO drift profile shall be recorded as an additional Type B uncertainty contribution.

- Calibrated Received Power. ❼ Reference plane traceability. The receive chain shall undergo Tier 1 laboratory calibration establishing absolute gain accuracy at the defined reference plane (antenna port or SDR input bulkhead). Tier 2 field verification shall confirm that the node has not drifted beyond acceptable limits relative to the Tier 1 state; Tier 2 alone does not establish absolute traceability.

- ❼ Shared-risk decision logic. Expanded uncertainty U ( k = 2) shall be computed in real time. Values falling within the U -interval of the applicable ERP or receivedpower limit shall be flagged for verification using a calibrated mobile unit or a compliance-grade co-located node, per Table 5.
- ❼ Integration method. Calibrated received power shall be computed as the RMSweighted PSD integral over the defined analysis bandwidth defined analysis bandwidth B (nominally 200 kHz for FM broadcast), after gain-state and frequencyresponse correction.

- Field Strength (upgraded or augmented platforms only). ❼ Scope. Field strength is classified Unsupported on the baseline HackRF One. The following requirements apply only to platforms satisfying the reclassification criteria stated in Table 2 (Field Strength row).

- ❼ Antenna factor application. Frequency-dependent antenna factors (AF) shall be applied to convert calibrated terminal power to field strength in dB µ V / m. The AF table shall be derived from a Tier 1 antenna calibration and shall cover the full operating bandwidth at the deployment site.
- ❼ Reference plane. The field-strength reference plane is the antenna terminals. All feedline losses and connector corrections shall be characterised and applied as part of the Tier 1 calibration.
- Occupied Bandwidth. ❼ Windowing. Blackman-Harris windowing shall be used for all occupied bandwidth measurements, consistent with the Stage 3 spectral estimation pipeline. Flat-top windowing shall not be used; its non-zero passband ripple introduces systematic bias in the power integration used for the β % boundary determination.
- ❼ RBW/ENBW treatment. The equivalent-noise- bandwidth effect of the analysis window shall be accounted for before the β % power boundary is computed. For the Stage 3 PSD estimator defined in this document, the normalization by f s ∑ n | w [ n ] | 2 produces spectral density in W / Hz (subsequently expressed in dBm / Hz); therefore no additional ENBW multiplier shall be applied in the Stage 4 99% integration. Any alternative estimator that returns RBW-integrated bin power shall be normalized to the same W / Hz interface before the boundary calculation.
- ❼ Adaptive resolution. If the β %(99%) boundary falls within 5 kHz of the regulatory mask limit, the system shall increase the FFT size to achieve finer bin resolution. Any change to the FFT size shall be logged in the measurement metadata and treated as a processing configuration change subject to version control, consistent with the Conditional Compliance precondition (1) in Table 2.
- ❼ I/Q residual gate. Before reporting a compliance-purpose occupied-bandwidth result, the system shall verify that iq residual status is VERIFIED PASS . A VERIFIED FAIL result shall assert IQ RESIDUAL ; an absent, stale, or otherwise inapplicable verification shall assert IQ RESIDUAL UNVERIFIED . Either condition shall invalidate the occupied-bandwidth result per Table 2 precondition (5).
- Adjacent-Channel and Out-of-Band Emission (upgraded platforms only). ❼ Scope. ACLR is classified Unsupported on the baseline HackRF One. The following requirements apply only to platforms satisfying the reclassification criteria stated in Table 2 (ACLR row).
- ❼ SFDR margin gate. Before any ACLR measurement is reported, the system shall verify that the platform's in-situ SFDR exceeds the applicable regulatory mask limit by at least 15 dB. If this condition is not met, the measurement shall be suppressed and flagged UNSUPPORTED .
- ❼ Integration bandwidth. The integration window shall be defined as 200 kHz centred on the adjacent or alternate channel carrier, consistent with the FM channel plan.

- ❼ Uncertain results. Uncertain ACLR results shall not support a non-compliance determination. Escalation shall follow the array-level coordination procedure in Section 5 using a higher-dynamic-range validation node where available.
- Peak Deviation and Multiplex Power. ❼ Demodulation bandwidth. FM demodulation shall use a minimum IF bandwidth of 400 kHz to capture high-order sidebands. This requirement is consistent with the measurement method defined in ITUR BS.412 for the applicable deviation and multiplex power indicators.
- ❼ MPX power reference. Integration of the multiplex signal power shall be reported in dBr relative to the 0 dBr reference level, defined as the power of the composite MPX signal at 75 kHz peak deviation of a 1 kHz sine tone, with the 19 kHz stereo pilot present at its nominal level. This definition shall be recorded in the measurement procedure.
- ❼ Sub-carrier verification. The 19 kHz pilot tone and 57 kHz RDS sub-carrier shall be independently verified in magnitude. Results shall be reported relative to the main carrier level and stored as supporting evidence.
- Channel Occupancy. ❼ Detection threshold. The occupancy threshold shall be a sitecalibrated offset above the locally verified noise floor, derived from the Tier 2 noise-floor verification required by Table 2 precondition (2). A fixed default offset shall not be used for Conditional Compliance-Grade reporting.
- ❼ Statistical reporting. Occupancy shall be reported as the fraction of observation windows in which the channel is declared occupied under the documented detection rule, together with a confidence interval derived from the characterised falsealarm and missed-detection probabilities. The reporting model shall be consistent with the statistical probability framework required by Table 2 precondition (3).
- ❼ Hysteresis and dwell. Temporal hysteresis shall be applied to prevent false occupancy triggers from intermittent burst signals. The hysteresis parameters shall be fixed in the version-controlled processing configuration per Table 2 precondition (4).

## Estimation Pipeline of Measurands

The estimation methods and acquisition/validity controls below are retained as screening/support guidance within the Problem Baseline scope. Any references to final compliance eligibility, MCCs, or certification prerequisites apply only to the optional future assurance proposal. Numerical estimates or validation results do not establish formal compliance or non-compliance.

Current Required Screening Outputs. For the current Requirements Baseline, the only required measurement outputs are channel occupancy and calibrated received power. Their screening computations shall not depend on capability classes, MCCs, or formal compliance-decision states.

The admitted outputs are produced from the wideband capture plan of 00 sdr sensor design , not from the single-target acquisition of the reference carrier-frequency procedure below. Calibrated received power is the canonical per-bin estimator defined there,

<!-- formula-not-decoded -->

the record shall retain B , the reference plane, the gain/amplifier state, and the amplitudecalibration record identifier.

Channel occupancy is the released state s c ∈ { Occupied , Free , Uncertain } produced by the detector and release rule defined there. Over a declared reporting interval,

<!-- formula-not-decoded -->

reported together with the fraction of Uncertain windows. The record shall retain the window counts, the observation-window duration, the revisit interval, and the identifier and version of the active detector configuration and validity matrix. Release of either output follows the Admitted-Output Validity Matrix of z1 SpectrumSensingFM0 .

Reference Carrier-Frequency Estimation Procedure. The processing pipeline is specified for estimating the carrier centre frequency of an FM broadcast signal from complex baseband samples acquired with a HackRF One software-defined radio receiver. The implementation is organised as six sequential stages. The pipeline is explicitly designed to retain intermediate quantities so that spectral estimates, candidate selection, carrier estimates, and confidence scores remain auditable and can be reinterpreted if calibration metadata are updated.

- Stage 1: Acquisition Configuration. The acquisition stage constructs a validated hardware configuration for one HackRF capture session. In the notebook implementation, the receiver is configured with

<!-- formula-not-decoded -->

so the observed FM channel is offset from the DC bin by one quarter of the sample rate. The configuration validator additionally requires

<!-- formula-not-decoded -->

so that the target FM allocation remains well separated from the DC region and inside the usable complex baseband span.

The user-facing HackRF receive controls are:

- ❼ RF amplifier state amp enable (internal +14 dB front-end amplifier),
- ❼ IF gain if gain db in 8 dB steps over 0 to 40 dB,

- ❼ baseband gain baseband gain db in 2 dB steps over 0 to 62 dB.

For compatibility with older naming, legacy fields lna gain db and vga gain db are accepted and mapped to IF gain and baseband gain respectively. The configuration records

<!-- formula-not-decoded -->

together with the individual gain settings and the total receiver gain

<!-- formula-not-decoded -->

A warning is emitted when the total gain exceeds the notebook warning level of 32 dB, but clipping prevention is not enforced analytically at this stage.

During capture, the HackRF is configured in the sequence sample-rate → frequency → gain chain. A short tuning settling pause is inserted after setting the LO. Raw interleaved int8 I/Q data are collected, converted to complex baseband as

<!-- formula-not-decoded -->

and a warm-up segment of 131 , 072 complex samples is discarded before the final retained block is formed. Clipping is detected directly from the raw ADC stream by checking whether any sample equals 127 or - 128, and this boolean clipping outcome is propagated to later stages.

In addition to hard-clipping detection, Stage 1 shall calculate the minimum retainedblock ADC headroom before conversion to complex floating-point samples. Define

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

with H ADC = + ∞ when a pk = 0. The acquisition stage shall produce two independent validity fields:

<!-- formula-not-decoded -->

and

<!-- formula-not-decoded -->

Compliance-purpose acquisition validity requires

<!-- formula-not-decoded -->

The measured value of H ADC , not only the Boolean flag, shall be retained in the acquisition metadata. If HEADROOM LOW or ADC CLIP is asserted, any measurand for which receive-chain linearity is a mandatory precondition shall not support a final compliance determination from that acquisition. This gate belongs to the optional future framework; for the admitted outputs, the consequences of ADC CLIP and HEADROOM LOW are those of the Admitted-Output Validity Matrix of z1 .

and

- Stage 2: Preprocessing. The preprocessing stage operates on the retained complex baseband sequence and performs three sub-stages in fixed order: DC-spike mitigation, I/Q imbalance correction, and relative noise-floor estimation.
- 2a. DC-spike mitigation. The notebook removes residual DC contamination by processing the signal in non-overlapping FFT blocks of length N DC = 4096 by default. For each complete block, the spectrum is FFT-shifted, a symmetric guard region centred on the DC bin is identified, and the guarded samples are replaced by interpolated amplitude and phase derived from the adjacent non-guard context bins. With guard width N guard = 5 and interpolation context N ctx = 4, the guarded frequency span recorded in metadata is

<!-- formula-not-decoded -->

The implementation stores the mean pre-correction DC-bin power across the processed blocks as a diagnostic field. Any trailing remainder shorter than one FFT block is passed through unchanged.

- 2b. I/Q imbalance correction. The corrected complex sequence is then passed through a 2 × 2 widely-linear correction matrix derived from the current IQCalibration object:

<!-- formula-not-decoded -->

where g is the amplitude-imbalance factor and ϕ is the phase error in radians. The notebook also provides an estimate iq calibration() helper that estimates g and ϕ from a reference tone, but the correction stage itself simply applies the supplied calibration.

Mirror-rejection validity shall be represented explicitly by

<!-- formula-not-decoded -->

When an explicit evaluation-tone offset is supplied, the notebook shall measure corrected mirror rejection and assign VERIFIED PASS when

<!-- formula-not-decoded -->

and VERIFIED FAIL otherwise.

When no evaluation tone is supplied, the system may reuse a previously recorded I/Q-residual verification only when that verification (1) references the active IQCalibration identifier, (2) applies to the current hardware and software configuration, (3) remains inside its declared validity interval, and (4) is traceable to the current MCC or its supporting evidence. If these conditions are not all satisfied, iq residual status shall be UNVERIFIED . Missing diagnostic information shall never be interpreted as a passing residual test.

The compatibility flags shall be assigned as

<!-- formula-not-decoded -->

and

```
IQ RESIDUAL UNVERIFIED ⇐⇒ iq residual status = UNVERIFIED .
```

Acompliance-purpose occupied-bandwidth result shall require iq residual status = VERIFIED Both VERIFIED FAIL and UNVERIFIED shall suppress that regulatory-purpose result.

- 2c. Relative noise-floor estimation. The final preprocessing sub-stage estimates a relative , pre-calibration noise baseline. The corrected sequence is partitioned into up to K = 16 complete, non-overlapping frames of length N noise = 4096 by default. Each frame is windowed by a Blackman-Harris window normalized to unit RMS and transformed to the frequency domain. The frame power spectra { P m ( k ) } are accumulated, and the provisional baseline is formed from the per-bin percentile, with default percentile p = 10:

<!-- formula-not-decoded -->

The notebook then protects the baseline against signal occupancy. It forms the mean spectrum across the same frames, converts both the provisional percentile baseline and the mean spectrum to dB, and marks as occupied any bins where the mean exceeds the provisional baseline by more than 6 dB. That occupied mask is dilated by 12 bins on each side, the masked baseline is linearly interpolated across the remaining unmasked bins, and the result is smoothed by a reflected moving-average filter of width 33 bins. If the protected mask would leave fewer than 10% of bins unmasked, the notebook falls back to a smoothed version of the provisional baseline instead of interpolating through the mask.

For noise alone, each per-frame periodogram bin is exponentially distributed, so the per-bin p -th percentile underestimates the mean noise density by the factor

- ln(1 - p ); for p = 10 the provisional baseline lies about 9.8 dB below the noise mean. The provisional baseline shall therefore be divided by - ln(1 - p ) before the occupancy-protection comparison and before it is used as a noise floor. Without this correction, noise-only bins exceed the uncorrected baseline by about 9.8 dB on average and are masked as occupied by the 6 dB rule. A time percentile also cannot remove a continuously transmitting FM station, so this baseline is a supporting estimate for the carrier pipeline; the admitted occupancy output uses the receiver noise-response template and cross-channel floor of 00 sdr sensor design .

The Stage 2 output therefore contains:

- ❼ the DC-corrected and I/Q-corrected sample stream,
- ❼ the inclusive DC guard-band width,
- ❼ I/Q imbalance diagnostics,
- ❼ a relative frequency-dependent noise-floor estimate noise floor relative db ,

not yet a calibrated dBm / Hz baseline.

- Stage 3: Spectral Estimation. Stage 3 computes the calibrated wideband power spectral density used by the downstream detector and carrier estimator. The implementation requires

<!-- formula-not-decoded -->

complete non-overlapping averaging frames. The default configuration is N FFT = 8192, M = 16, and a Blackman-Harris analysis window. A boxcar window is explicitly rejected because the notebook treats its sidelobe suppression as inadequate for FM monitoring.

For each complete frame m , the PSD estimate is computed as

<!-- formula-not-decoded -->

and Welch averaging yields

<!-- formula-not-decoded -->

The resulting average is first represented in dBFS / Hz, then converted to calibrated dBm / Hz using the active amplitude- calibration record for the recorded receiver-gain state, amplifier state, frequency, and defined measurement reference plane:

<!-- formula-not-decoded -->

The correction C amp shall be obtained from a valid calibration record applicable to that configuration and reference plane; it shall not be inferred solely from nominal configured gain values or from a fixed nominal source level. Any scalar and per-bin frequencyresponse corrections used by the calibration record shall be applied consistently, and the calibration record identifier and reference plane shall be retained with the result.

The Stage 3 RF frequency axis is constructed as

<!-- formula-not-decoded -->

The retained I/Q samples remain referenced to f LO ; no digital frequency translation by f off is applied in Stages 1-2. Therefore f off shall not be subtracted again when mapping the baseband FFT grid to RF frequency. This RF frequency axis is used by both Stage 4 and Stage 5.

The Stage 2 relative noise floor is then resampled from the Stage 2 FFT grid to the Stage 3 FFT grid by frequency interpolation. The calibrated Stage 3 noise floor is formed by applying the Stage 2 density offset

-

<!-- formula-not-decoded -->

and the same active amplitude-calibration correction C amp ( f k , . . . ) used for the Stage 3 PSD at each frequency bin, yielding the stored field noise floor calibrated dbm hz . The notebook also retains the resampled relative baseline separately as noise floor relative db Shape and finiteness checks are applied to both arrays before Stage 3 returns.

.

- Stage 4: Channel Candidate Detection. Stage 4 does not search for isolated spectral lines. Instead, it detects occupied above-threshold regions in the calibrated PSD. A smoothed baseline threshold is formed from the calibrated noise floor:

<!-- formula-not-decoded -->

For current occupancy screening, ∆ det shall be supplied by the active validated occupancy procedure from the locally verified noise floor. The notebook value

<!-- formula-not-decoded -->

and the 6-20 dB configuration bounds are provisional commissioning/configuration guidance only; they shall not be treated as a validated current-baseline threshold unless the active occupancy procedure explicitly validates and adopts them. In the admitted occupancy detector of 00 sdr sensor design , the per-bin threshold built with ∆ det serves only noise-reference protection and artefact attribution; the occupancy decision is the cross-channel test on the normalized channel excess E c . reflected moving-average filter of width 9 bins.

The occupied-mask rule is

<!-- formula-not-decoded -->

Short gaps in that mask are closed when their width does not exceed the equivalent of 15 kHz. Regions shorter than the equivalent of 40 kHz are discarded.

For each surviving region [ k s , k e ], the notebook computes:

- ❼ peak bin and peak power inside the region;
- ❼ median calibrated noise floor over the region;
- ❼ region SNR SNR peak , defined as peak power minus regional median noise floor;
- ❼ threshold-region width
- ❼ edge midpoint

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

- ❼ power centroid obtained from the positive linear-power excess above the calibrated noise floor across the region;
- ❼ shoulder power, defined as the maximum PSD in the left or right outer shoulder windows extending up to ± 400 kHz beyond the region;
- ❼ region prominence

<!-- formula-not-decoded -->

99% Occupied-Bandwidth Estimation. The Stage 4 threshold-region width W region is a candidate-detection quantity and shall not be used as the regulatory occupiedbandwidth measurand.

For every candidate accepted for occupied-bandwidth evaluation, define an analysis-bin set K containing the detected candidate region and its existing left and right Stage 4 shoulder intervals. Let

<!-- formula-not-decoded -->

Because Stage 3 returns power spectral density in dBm / Hz, convert the calibrated PSD and calibrated noise floor to linear spectral- density units:

<!-- formula-not-decoded -->

Define the non-negative signal spectral density and integrated bin power as

<!-- formula-not-decoded -->

For the Stage 3 PSD normalization used in this document, no additional ENBW multiplier shall be applied at this point. If an alternative spectral estimator returns RBWintegrated bin power rather than power spectral density, that estimator shall first be normalized to the same W / Hz interface.

Let

<!-- formula-not-decoded -->

The lower and upper occupied-bandwidth boundaries shall be obtained by frequency interpolation at the cumulative-power levels

<!-- formula-not-decoded -->

and the 99% occupied bandwidth shall be

<!-- formula-not-decoded -->

If Q ≤ 0, either boundary cannot be determined, or either boundary falls at the outer limit of the analysis interval, the result shall be invalid. The system shall assert OBW WINDOW TRUNCATED when the analysis interval is insufficient, or an applicable computation-error flag when the failure has another cause.

The quantities

<!-- formula-not-decoded -->

shall be retained separately. Only B 99 shall be propagated as the regulatory-purpose occupied-bandwidth measurand.

The Stage 4 candidate centre frequency stored in the candidate object is the edge midpoint , not the peak-bin frequency and not the centroid. A bandwidth-out-of-range flag is raised when

<!-- formula-not-decoded -->

A candidate is considered a valid carrier only when it is not marked as an artifact, is not in DC proximity, is not width-rejected, and has

<!-- formula-not-decoded -->

The notebook includes three artefact checks:

- (i) DC proximity: on the RF frequency axis defined by Stage 3, the zero-basebandfrequency artifact is centred at f LO , not at f target . Stage 4 shall therefore evaluate DC proximity about f LO using the Stage 2-derived DC guard width W DC (or an explicitly equivalent recorded guard). A test centred on f target shall not be used for an offset-tuned acquisition.
- (ii) Mirror-image test: I/Q mirror candidates shall be compared about the LO reflection axis

<!-- formula-not-decoded -->

A candidate is marked as a mirror only when its paired reflected candidate lies within 5 kHz of the expected mirror location, differs in peak power by at least 6 dB, and has sufficiently similar bandwidth (minimum width ratio 0 . 5).

- (iii) Harmonic test: the harmonic-rejection test shall identify candidate regions that are integer-multiple replicas of a stronger in-band candidate when that test is required by the active measurand or site-validation procedure. In that case, the candidate shall carry HARMONIC UNVERIFIED until the test has been implemented and validated for the site. For the two current occupancy/power screening outputs, Stage 4 shall not set HARMONIC UNVERIFIED solely because the optional harmonic test is absent; the flag applies to a current output only when its active validated procedure explicitly requires harmonic rejection.

Each candidate is ranked by the notebook score

<!-- formula-not-decoded -->

where

and

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Candidates closer than 100 kHz are deduplicated by keeping the higher-scored candidate. The return list is ordered as all valid carriers in descending score, followed by invalid candidates in descending score, and is truncated to at most 8 entries.

- Stage 5: Carrier-Frequency Estimation. Stage 5 estimates the carrier frequency from the primary valid candidate returned by Stage 4 unless a different candidate is explicitly supplied.

- Primary estimator: peak-centric parabolic interpolation.

The primary estimator is a three-point parabolic interpolation around the peak bin inside the selected occupied region. The notebook accepts the Stage 4 threshold array only for shape validation and API compatibility; it is not used as a Stage 5 peak-validity gate. The validity logic is purely geometric and local.

Let k ⋆ be the maximum-PSD bin inside the region. The estimator first requires that k ⋆ is not on the global spectral boundary and that the peak is a local maximum in the dB domain:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The quadratic refinement is then carried out in linear power :

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The curvature must be finite, non-degenerate, and concave ( d &lt; 0). The raw sub-bin offset must satisfy

<!-- formula-not-decoded -->

If so, it is clipped conservatively into

<!-- formula-not-decoded -->

before the refined frequency is reported:

<!-- formula-not-decoded -->

If any of the above checks fails, the peak-parabolic method is marked invalid and Stage 5 falls back to a supporting estimator.

- Supporting estimators.

Two supporting estimators are always computed on the calibrated spectral arrays:

- ❼ Edge midpoint: Stage 5 recomputes the left and right threshold crossings using the calibrated PSD and the calibrated Stage 4 threshold, linearly interpolates both crossings, and reports the midpoint frequency and interpolated edge bandwidth.
- ❼ Power centroid: Stage 5 computes a power centroid using the positive linearpower excess above the calibrated noise floor within the selected region.

with local prominence

## - Optional phase-domain refinement.

The notebook preserves API switches for MUSIC and Pisarenko refinement but intentionally leaves phase-domain refinement disabled in the compliance-tuned Stage 5 path. The corresponding return field is therefore None .

## - WBFM-aware repeatability diagnostic.

Legacy per-frame instantaneous frequency statistics are intentionally disabled in the current notebook because they are not physically meaningful for WBFM carrier-centre estimation. The fields frame frequency estimates hz , frame std hz , frame mean hz , and frame inconsistency flag are retained for compatibility but are set to

<!-- formula-not-decoded -->

respectively, where ˆ f primary fallback equals the peak-parabolic estimate when that estimate is valid, and otherwise equals the centroid estimate.

Instead, repeatability is measured across repeated averaged PSD estimates built from non-overlapping blocks of the Stage 3 frame spectra. The block count defaults to 4, limited by however many frame spectra are available. Within each block, the stored per-frame PSDs are converted from dB to linear power, averaged, converted back to dB, and re-estimated by the same Stage 5 method cascade: peak-parabolic → centroid → edge midpoint → fallback frequency. The resulting list { ˆ f block ,i } yields

<!-- formula-not-decoded -->

A block-repeatability warning flag is raised when

<!-- formula-not-decoded -->

To ensure consistency with the stored Stage 3 frame spectra, the block repeatability estimator converts the calibrated Stage 3 noise floor and threshold back to the frame-relative domain by subtracting the same active amplitude-calibration correction C amp ( f k , . . . ) elementwise before applying the repeated-estimation cascade.

## - Final estimator selection.

The notebook selects the final raw estimate as follows:

- (i) use the peak-parabolic estimate if valid;
- (ii) otherwise use the centroid if finite;
- (iii) otherwise use the edge midpoint.

Afallback flag and a fallback-reason string are emitted whenever the peak-parabolic estimate is invalid.

## - Frequency correction and deviation.

The final calibrated estimate is

<!-- formula-not-decoded -->

where ε cal is the residual frequency-calibration correction supplied through FrequencyCalibrat No additional offset-tuning subtraction is applied in Stage 5 because the Stage 3 axis is already expressed in RF frequency by adding f LO to the baseband frequency grid.

The reported carrier deviation from the assigned frequency is

<!-- formula-not-decoded -->

- Uncertainty estimate.

The Stage 5 residual-frequency uncertainty is a conservative maximum of:

- ❼ a minimum interpolation residual equal to 5% of the FFT bin spacing,
- ❼ the supplied calibration uncertainty,
- ❼ the block-repeatability standard deviation,
- ❼ pairwise disagreement terms between the available Stage 5 methods.

Formally, the notebook returns

<!-- formula-not-decoded -->

with the peak-related terms included only when the peak-parabolic estimate is valid.

The quantity u f returned by this estimator is a provisional estimator-disagreement diagnostic. It shall not be interpreted as the combined standard uncertainty u c , expanded uncertainty U , or a substitute for a complete uncertainty budget. Stage 5 shall additionally emit the uncertainty evidence required by the uncertaintybudget engine. For carrier-frequency estimation this shall include, where applicable: calibration standard uncertainty and its source record; block-repeatability statistics and the number of independent observations; FFT-bin spacing and interpolation-resolution information; estimator-disagreement diagnostics; referencesource uncertainty; and any environmental or drift contribution required by the active MCC. Each emitted item shall identify its evidence source and whether it is intended for Type A evaluation, Type B evaluation, or diagnostic use only. A diagnostic term shall not enter u c unless the uncertainty-budget procedure defines and justifies it as an uncertainty contribution.

- Stage 6 - Confidence Scoring and Result Assembly. The notebook computes a composite confidence scalar

<!-- formula-not-decoded -->

from six normalized sub-scores:

<!-- formula-not-decoded -->

The six sub-scores are defined exactly as follows.

- Agreement score c agree .

The notebook computes the method spread as the range of the finite values among

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

and then sets

- Block-repeatability score c block .

Using the Stage 5 block-repeatability standard deviation,

<!-- formula-not-decoded -->

- Peak-geometry score c geom .

This score combines the local parabolic-peak prominence and the absolute sub-bin offset:

<!-- formula-not-decoded -->

- Region-definition score c region .

The score starts at 1 and is multiplied by 0 . 7 for each missing edge, multiplied by another 0 . 7 if the threshold-region width W region lies outside the notebook ideal interval

<!-- formula-not-decoded -->

and finally multiplied by the asymmetry penalty

<!-- formula-not-decoded -->

- Baseline-margin score c margin .

The Stage 5 peak-above-baseline margin is mapped as

<!-- formula-not-decoded -->

- Calibration score c cal .

The calibration-quality term is

<!-- formula-not-decoded -->

The Stage 6 quality-flag word is assembled from the carrier estimate, the preprocessing result, and the acquisition result. The notebook may set:

- ❼ DC PROXIMITY ,
- ❼ IQ RESIDUAL ,
- ❼ IQ RESIDUAL UNVERIFIED ,
- ❼ LOW SNR when the peak-referenced SNR peak &lt; 10 dB (diagnostic; not a release criterion),
- ❼ GAIN SATURATION when raw-sample clipping was detected (alias of the canonical ADC CLIP ),
- ❼ HEADROOM LOW when H ADC &lt; 6 dB,
- ❼ BLOCK REPEATABILITY ,
- ❼ METHOD DISAGREEMENT ,
- ❼ FALLBACK ESTIMATOR USED ,
- ❼ AGC STATE MISSING ,
- ❼ HARMONIC UNVERIFIED ,
- ❼ UNCALIBRATED REFERENCE .

A reference is treated as uncalibrated when the reference-source field is empty or one of { uncalibrated , unknown , none } , or when the calibration-state identifier is empty or one of { default , unknown , none } .

When more than one flag that is independently suppressive under the active measurand contract is set on the same measurement record, the record shall log all set flags. The reason field shall list those flags in the following order of precedence: GAIN SATURATION , HEADROOM LOW , AGC STATE MISSING , LOW SNR . This ordering selects the primary reported reason; it does not by itself make a diagnostic flag a suppression criterion. For the current occupancy/power baseline, suppression shall follow the Admitted-Output Validity Matrix of z1 SpectrumSensingFM0 . 6 dB headroom diagnostic shall not become a universal current-baseline rejection threshold solely by appearing in this flag list. For current FM occupancy release, LOW SNR is informational only. Release of the Free state is governed by OCC-002 as defined in 00 sdr sensor design : Free requires a valid observation with no detection, a release margin M c = P req ,c - P nf,c ≥ 10 dB computed from the channel-integrated noise level, and a detection threshold not above P req ,c . That document holds the single statement of the ANE basis for the 10 dB value; this document does not restate it. The peak-referenced SNR peak of Stage 4 is not interchangeable with the channel-integrated quantities used there.

When HARMONIC UNVERIFIED is applicable under the active measurand or site-validation procedure, the affected output shall be suppressed and the suppression shall be recorded with the flag and the governing deployment-site assessment. The flag shall not by itself suppress the two current occupancy/power screening outputs unless their active validated procedure explicitly requires harmonic rejection. Under the optional future framework, regulatory-purpose outputs whose qualification requires the harmonic test remain suppressed until that test has been implemented and validated for the site and the site assessment has been archived.

The flag may be cleared only when the harmonic test has been implemented and validated against a synthetic intermodulation case, and the validation record has been archived under the site's evidence retention policy. The validation record shall state the test vector, the expected outcome, and the observed outcome.

A measurement record carrying the AGC STATE MISSING fl ag shall not be used for calibrated received power reporting. The suppression shall be recorded in the measurement record together with the flag, and the underlying acquisition shall be retained as evidence under the applicable retention policy. The AGC STATE MISSING fl ag shall be set automatically by the acquisition stage whenever AGC is enabled and the AGC state has not been recorded and timestamped for every sample block.

The capability-class gate in this paragraph applies only when the optional future capability-classification framework has been activated by the documented scope change required by the Authoritative Project Boundary. It shall not be a current recordfinalization condition for the two admitted occupancy/power screening outputs, whose release is governed by the Current Practical Capability Baseline and their active validated procedures.

Within the optional future framework, the declared capability class of each measurand (Compliance-Grade, Conditional Compliance-Grade, Screening-Grade, or Unsupported) shall be recorded in the measurement metadata. A measurand whose runtime state is Screening-Grade may be retained in the measurement record as screening evidence, but it shall be suppressed from formal regulatory-purpose decision outputs and shall not produce a compliance determination. A measurand whose declared class is Unsupported shall be suppressed from the applicable result output and logged with the value UNSUPPORTED and the reason. A Conditional Compliance-Grade measurand may be propagated to the future formal-decision path only when its current MCC is registry-valid and every condition and restriction stated by that MCC for conditional use is satisfied. Suppressed measurands shall not be propagated to that formal-decision path and shall not produce a compliance determination.

Within the optional future capability-classification framework, when a measurand is suppressed by the capability-class gate and the suppression affects an active compliance case or an open alert, the system shall generate a state-change notification to the responsible operator. The notification shall record the measurand, the node, the affected case or alert identifier, the reason for suppression, and the timestamp. Suppression without notification is not permitted for any measurand that is currently referenced by an open case or alert.

Before a current screening result leaves Stage 6, the result assembly shall attach the uncertainty or quality evidence required by its active validated procedure together with the applicable calibration, reference-source, and validity metadata. Capabilitystate and MCC-linked metadata are required only when the optional future capabilityclassification framework is active.

Stage 6 shall not assign the authoritative combined standard uncertainty u c , effective degrees of freedom ν eff , coverage factor k , expanded uncertainty U , or final uncertaintybudget status.

The Stage 6 output is a measurement-and-evidence record. Current-project records may proceed to screening reporting and personnel review without a COMPLETE formaldecision UncertaintyBudget , subject to the uncertainty/quality characterization required by their active screening procedure. Propagation to the optional future compliancedecision layer requires the uncertainty-budget procedure in Section to have produced a COMPLETE controlled UncertaintyBudget for the measurand.

The final Stage 6 result package described below belongs to this reference carrierfrequency/support pipeline. It does not redefine the two required current-project outputs established by the Current Practical Capability Baseline. Fields associated with non-admitted measurands are candidate or supporting outputs unless later admitted through the versioned Requirements Baseline.

- ❼ the calibrated carrier estimate and its deviation from target,
- ❼ SNR, threshold-region width W region , 99% occupied bandwidth B 99 , occupiedbandwidth boundaries f L , f H , edge bandwidth, and noise-floor-at-peak,
- ❼ the full confidence breakdown,
- ❼ DC and I/Q diagnostics,
- ❼ Stage 5 estimator details and disagreement fields,
- ❼ FFT and averaging metadata,
- ❼ calibration metadata and reference source,
- ❼ measured ADC headroom H ADC and the ADC CLIP / HEADROOM LOW validity state,
- ❼ the uncertainty-evidence bundle required by Section ,
- ❼ the capability class, when the optional future classification framework is active, and any applicable suppression flags,
- ❼ an observation-window duration.

When Stage 6 is supplied with explicit Stage 3 FFT size and averaging-frame count, the observation window is computed as

<!-- formula-not-decoded -->

otherwise it defaults to the retained acquisition length divided by the sample rate.

## Uncertainty Budget and Reporting

Uncertainty evaluation, calibration traceability, evidence completeness, and re-evaluation remain screening/support guidance. The detailed Compliance-Grade budget contract, MCC dependencies, and formal-decision handoff below are optional future assurance provisions, not mandatory screening certification. Missing or unreliable uncertainty shall remain visible and shall limit screening claims appropriately.

Uncertainty Classification. Measurement uncertainty shall be evaluated and reported in accordance with the Guide to the Expression of Uncertainty in Measurement (GUM, JCGM 100:2008). Every reported compliance measurand shall be accompanied by a documented, itemised uncertainty budget that identifies all contributing sources, their type, their standard uncertainty value, and the calibration tier from which they are derived. The budget shall be archived with the measurement record and shall be traceable to the calibration certificate of the node that produced the result.

Uncertainty contributions are classified as follows.

- Type A uncertainty ( u A ). Evaluated by statistical analysis of repeated observations under repeatability conditions. Type A contributions include thermal noise, digitisation jitter, environmental fluctuations, and algorithmic repeatability. The standard uncertainty is the experimental standard deviation of the mean of n repeated observations:

<!-- formula-not-decoded -->

The number of observations n shall be sufficient to make the Type A contribution statistically meaningful; a minimum of n = 10 independent estimates is recommended for compliance-grade measurands.

- Type B uncertainty ( u B ). Evaluated by means other than statistical analysis, including calibration certificates, manufacturer specifications, prior measurement data, engineering judgement, and physical modelling. Type B contributions include calibration residuals, reference-standard uncertainty, gain non-linearity, frequency-response flatness, and temperature drift. The standard uncertainty for a Type B contributor with stated limits ± a and assumed distribution p is:

<!-- formula-not-decoded -->

The assumed distribution shall be stated and justified in the uncertainty budget for each contributor.

When a finite effective number of degrees of freedom is required for coverage-factor selection, the Welch-Satterthwaite relationship shall be applied to mutually independent standard-uncertainty contributions v i = c i u i , where u i is the standard uncertainty of the corresponding input quantity and c i is its sensitivity coefficient:

<!-- formula-not-decoded -->

where u 2 c = ∑ i v 2 i for the independent case. Contributions having ν i = ∞ contribute zero to the denominator. When material correlations are present, the covariance model defined below shall be used and the simple independent-component Welch-Satterthwaite expression shall not be applied without a documented correlation treatment.

For a Type A standard uncertainty obtained from n independent observations using the sample standard deviation,

<!-- formula-not-decoded -->

For a Type B standard uncertainty, ν i shall not be assigned from the assumed probabilitydistribution shape alone. The following rules shall apply:

1. If the source calibration or reference record provides an applicable number of degrees of freedom, that value shall be used and its source recorded.
2. If the evaluator assigns a documented relative uncertainty r i to the evaluated standard uncertainty itself,

<!-- formula-not-decoded -->

then the associated degrees of freedom may be estimated as

<!-- formula-not-decoded -->

The basis for r i shall be recorded in the uncertainty budget.

3. When a Type B standard uncertainty obtained from an assumed distribution and fixed bounds is treated as exactly known for the purpose of the uncertainty model,

<!-- formula-not-decoded -->

4. If neither a source value nor a defensible estimate of ν i is available, the system shall not invent an arbitrary degrees-of-freedom value. The uncertainty budget shall instead be flagged INCOMPLETE until the treatment is documented.

The previous fixed fallback value ν i = 3 shall not be used unless that value is explicitly supported by the source calibration record or by a documented uncertainty evaluation.

Combined and Expanded Uncertainty. The combined standard uncertainty u c is obtained by combining all Type A and Type B standard uncertainty components. When all contributions are mutually independent, the combination reduces to a root-sum-square:

<!-- formula-not-decoded -->

When two or more Type B contributors share a common physical cause - for example, gain non-linearity and frequency-response flatness both arising from the same front-end hardware

- the independence assumption is not valid. In such cases the full GUM covariance form shall be used:

<!-- formula-not-decoded -->

where c i and c j are the applicable sensitivity coefficients and r ( u i , u j ) is the estimated correlation coefficient between contributions u i and u j . The presence and magnitude of significant correlations shall be assessed and documented in the uncertainty budget. If correlations are unknown, they shall be assumed to be zero with a documented justification; this assumption shall be flagged as a limitation in the associated compliance record.

The expanded uncertainty U is obtained by multiplying the combined standard uncertainty by a coverage factor k :

<!-- formula-not-decoded -->

For regulatory reporting, k = 2 shall be used as the default, corresponding to an approximately 95% confidence interval under a normal distribution. When a finite effective number of degrees of freedom is required, ν eff shall be evaluated using the independent-component Welch-Satterthwaite expression above, or a documented covariance-aware extension when material correlations are present. The coverage factor k shall then be selected from the t -distribution at the 95.45% level for ν eff degrees of freedom. Where the applicable Type B contributors are treated as having ν i = ∞ , their terms vanish from the Welch-Satterthwaite denominator. The value of k actually used shall be recorded in every compliance report alongside U .

Authoritative Uncertainty-Budget Construction. The uncertainty-budget procedure shall consume the Stage 6 measurement-and-evidence record and construct one controlled UncertaintyBudget for each measurand.

The budget shall contain, at minimum:

- ❼ measurand identifier and measured value x ;
- ❼ component identifier for every uncertainty contribution;
- ❼ standard uncertainty u i and its units;
- ❼ Type A or Type B classification;
- ❼ assumed distribution where applicable;

- ❼ sensitivity coefficient c i ;
- ❼ degrees of freedom ν i , including ν i = ∞ where justified;
- ❼ correlation or covariance information;
- ❼ evidence or calibration-record reference;
- ❼ combined standard uncertainty u c ;
- ❼ effective degrees of freedom ν eff , where finite;
- ❼ coverage factor k ;
- ❼ expanded uncertainty

<!-- formula-not-decoded -->

- ❼ budget identifier and status.

The budget status shall be exactly one of

## { COMPLETE , INCOMPLETE , INVALID } .

INCOMPLETE denotes missing mandatory evidence or an unresolved uncertainty treatment. INVALID denotes an internally inconsistent, failed, or otherwise unusable budget.

A final regulatory-purpose compliance determination shall require

<!-- formula-not-decoded -->

If a mandatory uncertainty contribution, sensitivity coefficient, degrees-of-freedom treatment, correlation treatment, or source record is unavailable, the measurement may be retained as evidence but shall not be propagated as a final compliance determination.

The completed uncertainty budget shall be attached to the Stage 6 measurement-andevidence record to form the decision-ready measurement record.

The value of U propagated to the decision layer shall be the expanded uncertainty stored in that same controlled budget snapshot. A Stage 5 diagnostic such as u f shall not be substituted for U .

Periodic Re-Evaluation. The uncertainty budget for each deployed node and each reported measurand shall be re-evaluated whenever any of the following conditions occurs:

- ❼ A Tier 1 or Tier 2 calibration is performed or a calibration certificate is renewed;
- ❼ A hardware change is made to any component of the receive chain, including antenna, feedline, LNA, filter, or SDR unit;
- ❼ A software or firmware update affects any stage of the processing pipeline that contributes to the measurand estimate;
- ❼ Tier 2 field verification reveals a drift exceeding the defined warning limit;

- ❼ Environmental conditions at the deployment site change in a way that may affect any Type B contributor (e.g., seasonal temperature range, installation of nearby transmitters).

Re-evaluation results shall be archived with a timestamp, the triggering condition, and the revised uncertainty budget. If the revised expanded uncertainty U exceeds the guard-band width for any compliance-grade measurand, the affected measurand shall be downgraded to Screening-Grade until the uncertainty is reduced to an acceptable level or the decision rule is revised under documented authority.

Table 4 provides the normative summary view for the uncertainty budget of any compliancegrade measurand. All displayed entries shall be populated for measurands classified as Compliance-Grade or Conditional Compliance-Grade. The controlled UncertaintyBudget record defined in this subsection is the authoritative budget artifact and shall additionally retain, for each component, the assumed distribution where applicable, degrees of freedom, correlation/covariance treatment, units, and evidence reference, together with the budget identifier and status. The absence of those fields from the compact display table does not waive the controlled-budget requirements defined above. Screening-grade measurands may report a simplified qualitative assessment, provided it is clearly marked as such.

For each Type B contributor, the assumed probability distribution (rectangular, triangular, or normal) shall be stated and justified in the budget. The value of k actually used shall be recorded alongside U in every compliance report, together with ν eff when the WelchSatterthwaite formula is applied.

Worked Example: Carrier-Frequency Error Uncertainty. The numeric values in this example are illustrative only. They are not defaults and shall not be adopted without node-specific characterisation. Every compliance-grade uncertainty budget shall use the values from the applicable MCC and shall cite the corresponding Tier 1 and Tier 2 calibration records.

For the carrier-frequency measurand on a GPSDO-disciplined node with f s = 2 MHz and N FFT = 8192 (bin spacing ∆ f bin = 244 Hz), the following budget applies.

| Source                                   | Type              | Value (Hz)                 | Contribution (Hz)               |
|------------------------------------------|-------------------|----------------------------|---------------------------------|
| Block repeatability ( u block )          | A                 | 500                        | 500                             |
| Thermal noise at SNR > 20 dB ( u noise ) | A                 | 200                        | 200                             |
| Frequency reference (GPSDO) ( u ref )    | B                 | 10                         | 10                              |
| Calibration residual ( u cal )           | B                 | 100                        | 100                             |
| Interpolation resolution ( u interp )    | B                 | 0 . 05 · 244 ≈ 12          | 12                              |
| Environmental drift ( u drift )          | B                 | 50                         | 50                              |
| Combined standard uncertainty u c :      | Coverage Expanded | factor k : uncertainty U : | √∑ u 2 i ≈ 550 2 2 · 550 ≈ 1100 |

The carrier-frequency error shall be reported as, for example, ∆ f c = +2 . 3 kHz, U = 1 . 1 kHz (coverage factor k = 2, approximately 95% confidence level). Metadata shall include the individual uncertainty components, the calibration-state identifier, the reference source, the observation timestamp, and the processing-software version.

Handoff to Compliance Decision Logic. This handoff is part of the optional future proposal only. Current-project records go to screening comparison and personnel review, never to an independent formal regulatory determination.

Once the controlled UncertaintyBudget is COMPLETE , the decision-ready measurement record shall be passed to Section .

No compliance decision shall be made within the uncertainty-budget procedure itself. Selection and application of the Simple Threshold, Guard-Band, or Shared-Risk decision rule belongs exclusively to Section .

## Compliance Decision Logic and Uncertainty Handling

Optional future assurance proposal - outside current scope. The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of 'shall', 'mandatory', 'normative', or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholderapproved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

The decision engine shall consume only measurement records carrying the same controlled uncertainty-budget snapshot used to derive the reported expanded uncertainty U . A final regulatory-purpose compliance determination shall require budget status = COMPLETE . The value of U used by any uncertainty-aware rule shall be the expanded uncertainty stored in that measurement record; a Stage 5 provisional uncertainty diagnostic shall not be substituted for U .

Three decision frameworks are supported. The applicable rule for each primary measurand is specified in Table 5. The rule shall be selected before measurement begins, documented in the compliance procedure, and shall not be changed between measurement cycles for the same station and measurand pair without a configuration change record.

- Simple Threshold Rule (zero guard band).

<!-- formula-not-decoded -->

where x ref is the regulatory reference point (e.g., assigned carrier frequency, 0 dBm reference level) and T is the applicable regulatory threshold. This rule does not account for measurement uncertainty and shall be used only when:

- ❼ U &lt; 0 . 1 T , so that uncertainty is negligible relative to the threshold, or
- ❼ the regulatory framework explicitly requires an uncertainty-blind comparison.

It shall not be applied when U ≥ 0 . 1 T without documented justification and explicit authority from the responsible regulatory body.

- Conservative Guard-Band Rule (ISO 14253-1).

<!-- formula-not-decoded -->

This rule minimises the risk of false compliance by requiring the worst-case bound | x - x ref | + U to remain within the limit. Results falling in the uncertain zone [ T - U, T + U ] shall be handled per Table 5.

- Shared-Risk Rule (equal false-accept and false-reject risk). Define:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The uncertain zone is the symmetric annular region ( T - U ) &lt; | x - x ref | ≤ ( T + U ); points on the boundary | x - x ref | = T + U are assigned to NON-COMPLIANT . This rule is appropriate when the economic or operational consequences of false acceptance and false rejection are comparable.

Measurand-Specific Decision Rules. The formal decision labels and normative defaults below are confined to the optional future framework. If these comparison methods inform current screening, outputs must be labelled as within-limit, outside-limit, or uncertain screening observations, not COMPLIANT or NON-COMPLIANT regulatory findings.

Table 5 specifies the default decision rule and the handling procedure for uncertain outcomes for each primary compliance measurand. The table is normative; deviations require documented authority.

No measurand-specific handling procedure shall override the mathematical outcome of its selected decision rule by converting UNCERTAIN directly to COMPLIANT . A repeated measurement may change the decision only after the measurand value and its applicable expanded uncertainty have been recomputed and the selected decision rule has been re-evaluated. A diagnostic resolution criterion may determine whether a repeat measurement is useful, but it shall not act as an independent acceptance criterion.

Policy Override and Escalation. Optional future assurance proposal - outside current scope. The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of 'shall', 'mandatory', 'normative', or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

When a measurand result remains in the uncertain zone after all handling procedures in Table 5 have been exhausted, the system shall execute the following escalation sequence:

1. Record the result with UNRESOLVED status, including the measurand value, expanded uncertainty U , decision rule applied, number of repeated attempts, and the reason the uncertain zone could not be resolved.
2. Generate an escalation alert containing all supporting evidence: the bounded raw I/Q excerpt associated with the triggering acquisition window, the calibrated PSD estimate, the itemised uncertainty budget, and the current calibration state of the node.
3. Suspend automated compliance determination for the affected station and measurand pair. The suspension shall be time-bounded: if operator review or validation instrumentation deployment has not resolved the result within the interval defined in the system operating procedure (default: 72 hours), the result shall be automatically escalated to the responsible regulatory authority with UNRESOLVED status.
4. Where resolution requires deployment of a higher-capability validation node, the deployment and corroboration procedure shall follow the array-level fusion rules defined in Section 5, including eligibility criteria, inter-node calibration verification, and consistency checks.
5. Continue monitoring and archiving all other measurands for the affected station throughout the suspension period.

The escalation workflow, time bounds, notification recipients, and authority for manual override shall be documented in the system operating procedure and access-control policy. Any manual override of an UNRESOLVED result shall be recorded with the identity of the authorising operator, the justification, and any supporting evidence, and shall be retained in the audit archive.

## Annex A - Measurand Capability Certificate (MCC) Template

Optional future assurance proposal - outside current scope. The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of 'shall', 'mandatory', 'normative', or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholderapproved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

The following template is normative only within the optional future certification proposal; it is not a current project requirement. Each field shall be completed for every issued MCC. Fields marked (C) are the minimum required for the certificate to be considered valid.

| Field                                   | Content                                                                                                   |
|-----------------------------------------|-----------------------------------------------------------------------------------------------------------|
| MCC identifier (C)                      | Unique string assigned by the issuer                                                                      |
| Issuing party (C)                       | Laboratory name or internal role, with accred- itation or competence reference                            |
| Issue date (C)                          | ISO 8601 date                                                                                             |
| Validity period (C)                     | Start and end date; default 12 months                                                                     |
| Node identifier (C)                     | Serial number or asset tag                                                                                |
| Hardware configuration (C)              | SDR model, ADC resolution, antenna, feedline, LNA, filter, frequency reference                            |
| Measurand (C)                           | Name as defined in Section 3                                                                              |
| Capability class attested (C)           | Compliance-Grade or Conditional Compliance- Grade                                                         |
| Preconditions satisfied (C)             | Enumerated list, each with a reference to its validation evidence                                         |
| Uncertainty value (C)                   | Expanded uncertainty U with coverage factor k and reported measurand units                                |
| Calibration state (C)                   | Tier 1 record identifier; Tier 2 most recent ver- ification date and result; Tier 3 baseline identi- fier |
| Reference source                        | Frequency-reference type and lock state at time of issue                                                  |
| Triggering conditions for re- newal (C) | Enumerated list                                                                                           |
| Issuer signature (C)                    | Name, role, signature                                                                                     |
| Independent reviewer signa-             | Name, role, signature, independence declara- tion                                                         |
| ture (C if internal issuer)             |                                                                                                           |

A certificate missing any field marked (C) shall be treated as invalid, and the affected measurand shall revert to Screening-Grade.

Table 1: Theoretical vs. practical hardware performance of the HackRF One for regulatory FM monitoring. Affected measurands are identified to make the table actionable.

| Parameter                                  | Theoretical                             | Practical (HackRF One)                                         | Impact on compliance (affected measurands)                                                                                                                                                                                                                |
|--------------------------------------------|-----------------------------------------|----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Dynamic range (ENOB-limited)               | 48.2 dB (8-bit)                         | 35-45 dB ( ≈ 7 bit effective)                                  | Insufficient for high-attenuation mask checks. Primary impact: ACLR, field strength.                                                                                                                                                                      |
| SFDR a                                     | ≈ 48 dBFS a                             | 50-55 dBc a                                                    | Limited ability to distinguish weak spurs near strong carriers. Primary impact: ACLR, occupied bandwidth near band edges.                                                                                                                                 |
| I/Q imbalance (scalar correction residual) | 0 dB mirror re- jection (ideal)         | < - 40 dBc within ± 5 MHz of cal. tone; degrades at band edges | Mirror images bias spectral estimates and generate false candidates. Primary impact: carrier frequency estimation, occupied bandwidth. Frequency-dependent; re-calibration required per site channel (see Section ).                                      |
| LO phase noise                             | < - 100 dBc/Hz at 10 kHz offset (ideal) | - 80 to - 85 dBc/Hz at 10 kHz offset (stock XO)                | Broadens spectral estimates and raises close-in noise floor. Primary impact: carrier frequency error, occupied bandwidth edge interpolation. Mitigated by GPSDO with low-phase-noise 10 MHz reference.                                                    |
| Sampling rate (sustained)                  | Up to 20 Msps                           | Reported prac- tical guidance: 10-16 Msps                      | Deployment rate shall be established by sustained validation on the actual SDR/host configuration; neither the 20 Msps maximum nor the 10-16 Msps guidance is a normative current baseline. Primary impact: acquisition coverage and occupancy scan plan. |
| Frequency refer- ence accuracy             | N/A (XO- dependent)                     | ± 20 ppm (stock XO)                                            | ± 2 kHz absolute error at 100 MHz; exceeds carrier-frequency compliance tolerance without GPSDO. Primary impact: carrier frequency error.                                                                                                                 |

Table 2: Measurement Capability Matrix for HackRF One-Based Monitoring Node. Classifications are baseline values; see paragraph above for reclassification conditions.

| Measurand                   | Capability Class              | Qualification, Preconditions, or Limiting Factors a                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|-----------------------------|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Carrier Fre- quency Error   | Screening- Grade              | External GPSDO required as the sole path to compliance-grade; post-hoc calibration alone is in- sufficient to correct in-situ thermal drift. Tier 1 cal- ibration of frequency reference mandatory. Resid- ual uncertainty shall be characterised and re- ported. Measurements acquired without a locked GPSDO shall be flagged UNCALIBRATED REFERENCE and treated as screening-grade regardless of other configuration. b                                                                                                                                                                                                                                                                                                                                         |
| Calibrated Re- ceived Power | Screening- Grade              | The active receiver gain state and amplifier state shall be recorded for the acquisition. If AGC is admitted and enabled, its state shall additionally be recorded and timestamped for every sample block; measurements acquired with AGC enabled but without this metadata shall not be used for power reporting. Tier 1 and Tier 2 calibration of gain chain mandatory. Absolute power accuracy limited by gain quantisation ( ± 2-8 dB steps) and front-end uncertainty. Valid only when hard clip- ping is absent, measured ADC headroom is at least 6 dB, and gain state is recorded. Within the cur- rent scope, release of calibrated received power fol- lows the Admitted-Output Validity Matrix of z1 ( ADC CLIP invalidating, HEADROOM LOW qualifying). |
| Field Strength              | Unsupported                   | Disqualifying limitations: (i) dynamic range of 35- 45 dB is insufficient for weak-signal monitoring in the presence of strong co-channel or adjacent in- terference; (ii) no factory antenna-factor charac- terisation is available for the HackRF One receive chain. Reclassification requires a platform with ≥ 12-bit ADC, full end-to-end Tier 1 calibration including antenna factor, feedline loss, and envi- ronmental correction, and a validated site-specific antenna pattern.                                                                                                                                                                                                                                                                          |
| Occupied Band- width        | Conditional Compliance- Grade | Mandatory preconditions - all must be satisfied and attested by calibration certificate: (1) FFT size, window function, and percentile method doc- umented and version-controlled. (2) Frequency- response flatness validated by Tier 3 calibration across the full analysis span, with residual ripple < 0 . 5 dB. (3) RBW equivalent characterised and recorded in measurement metadata. (4) Interfer- ence control within analysis span verified against a defined co-channel rejection criterion. (5) I/Q imbalance correction residual verified < - 40 dBc at the target channel frequency and recorded as 38                                                                                                                                                 |

Table 3: Capability State Machine for a Single Measurand

| From                         | To                           | Trigger                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|------------------------------|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Screening-Grade              | Conditional Compliance-Grade | All mandatory preconditions are imple- mented and independently validated; a cur- rent MCCis present and registry-valid; and that MCC explicitly attests Conditional Compliance-Grade capability for the mea- surand.                                                                                                                                                                                                                                                                                                                                        |
| Screening-Grade              | Compliance-Grade             | All mandatory preconditions are imple- mented and independently validated; a cur- rent MCCis present and registry-valid; and that MCC explicitly attests Compliance- Grade capability for the measurand.                                                                                                                                                                                                                                                                                                                                                     |
| Compliance-Grade             | Conditional Compliance-Grade | A mandatory operational precondition temporarily degrades while the MCC re- mains current and valid, and the MCC ex- plicitly permits continued restricted use un- der that degraded condition. If the MCC does not permit such continued use, the transition shall instead be to Screening- Grade.                                                                                                                                                                                                                                                          |
| Conditional Compliance-Grade | Compliance-Grade             | The applicable MCC attests Compliance- Grade capability, every mandatory precon- dition has been restored and independently verified, and the MCC remains current and registry-valid.                                                                                                                                                                                                                                                                                                                                                                        |
| Conditional Compliance-Grade | Screening-Grade              | The MCC expires, is revoked, is absent from the registry, is found invalid, a manda- tory condition for conditional use is no longer satisfied, or the supporting valida- tion evidence is invalidated.                                                                                                                                                                                                                                                                                                                                                      |
| Compliance-Grade             | Screening-Grade              | The MCC expires, is revoked, is absent from the registry, is found invalid, or a hardware, software, calibration, or site change invalidates the supporting valida- tion evidence.                                                                                                                                                                                                                                                                                                                                                                           |
| Any non- Unsupported state   | Screening-Grade              | A hardware, software, calibration, or site condition change invalidates the current validation evidence. Change detection shall be implemented at least at the follow- ing points: (i) hardware configuration se- rial numbers and firmware versions are recorded at each acquisition and compared against the MCC; (ii) software version hashes are compared against the version recorded in the MCC; and (iii) site meta- data (antenna, feedline, LNA, filter, envi- ronmental) is compared against the MCC at each scheduled verification. A mismatch 39 |

Table 4: Uncertainty Budget Template for Compliance Measurands

| Uncertainty Source        | Type   | Standard Uncertainty   | Sensitivity Coeff.   | Contribution to u c   |
|---------------------------|--------|------------------------|----------------------|-----------------------|
| Measurement repeatability | A      | u repeat               | 1                    | u repeat              |
| Thermal noise             | A      | u noise                | 1                    | u noise               |
| Calibration uncertainty   | B      | u cal                  | 1                    | u cal                 |
| Frequency reference drift | B      | u ref                  | 1                    | u ref                 |
| Gain quantization         | B      | u gain                 | c gain               | c gain · u gain       |
| Temperature effect        | B      | u temp                 | c temp               | c temp · u temp       |
| Algorithm resolution      | B      | u algo                 | 1                    | u algo                |

Combined standard uncertainty

u

c

Effective degrees of freedom

ν

eff

Coverage factor

:

Eqs. (3)-(4)

:

Welch-Satterthwaite

k

:

t

-distribution at 95.45%

Expanded uncertainty

U

(95.45%):

k

·

u

c

Table 5: Measurand-Specific Compliance Decision Rules

b

| Measurand                        | Default rule        | Handling of UNCERTAIN result                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|----------------------------------|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Carrier Frequency Error          | Guard-Band          | Trigger repeated measurement with 4 × ex- tended averaging. If uncertain after 3 at- tempts, log as UNRESOLVED and escalate to operator.                                                                                                                                                                                                                                                                                                                                                                                                                |
| Calibrated Re- ceived Power      | Shared-Risk         | Flag for field-strength verification using a calibrated mobile unit or compliance-grade co-located node. Do not issue a viola- tion notice based solely on an uncertain received-power result.                                                                                                                                                                                                                                                                                                                                                          |
| Field Strength                   | N/A - Unsupported a | No compliance determination is made. Result shall be suppressed and flagged UNSUPPORTED in all reports.                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Occupied Band- width             | Guard-Band          | Repeat the measurement using doubled FFT size and recompute the 99% occu- pied bandwidth B 99 , its complete uncer- tainty budget, and expanded uncertainty U . Reapply Equation (7) to the re- peated result. If the repeated result is COMPLIANT or NON-COMPLIANT , report that decision with the revised FFT and uncer- tainty metadata. If it remains UNCERTAIN , record UNRESOLVED and escalate under Sec- tion . The quantity 2 U may be retained as a resolution diagnostic but shall not, by itself, convert an UNCERTAIN result to COMPLIANT . |
| Adjacent-Channel Leakage         | Guard-Band          | Uncertain ACLR results shall not support a non-compliance determination. Escalate per the array-level coordination procedure in Section 5 using a higher-dynamic-range validation node.                                                                                                                                                                                                                                                                                                                                                                 |
| Peak Deviation / Multiplex Power | Guard-Band          | Repeat measurement with extended de- modulation window. If uncertain after 3 at- tempts, escalate to operator. Do not issue violation notice on uncertain result alone.                                                                                                                                                                                                                                                                                                                                                                                 |
| Channel Occu- pancy              | Guard-Band c        | Report occupancy as a statistical estimate P occ with a 95% confidence interval de- rived from the characterised false-alarm and missed-detection probabilities. Uncer- tain results below the confidence threshold shall not support a non-compliance deter- mination.                                                                                                                                                                                                                                                                                 |