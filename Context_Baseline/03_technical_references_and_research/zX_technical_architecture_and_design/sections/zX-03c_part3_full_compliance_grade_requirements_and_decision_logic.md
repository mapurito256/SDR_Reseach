<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 13 de 19  |  anterior: zX-03b_part3_capability_state_and_upgrade_paths.md  |  siguiente: zX-04_part4_restatements_of_00.md
origen: "Technical architecture and design.md", líneas 2869-3102 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Reference Requirements for Full Compliance-Grade Deployments

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

<a id="sec:reference-requirements"></a>

The following requirements apply to each measurand when compliance-grade or Conditional Compliance-Grade reporting is sought. Requirements for measurands classified as Unsupported on the baseline HackRF One platform (field strength, ACLR) are scoped to upgraded or augmented platforms as defined in the Upgrade Paths section; they do not imply that these measurands are achievable on the unaugmented HackRF One. All requirements are in addition to, not in substitution for, the preconditions listed in Table 2.

- **Carrier Frequency Error and Stability.**

  - *Reference clock traceability.* The SDR master clock shall be disciplined by a GPS-Disciplined Oscillator (GPSDO) or equivalent traceable reference providing a fractional frequency accuracy of $\pm1\times10^{-9}$ or better. An external Rubidium oscillator is acceptable only when it is itself GPS-steered or carries a current calibration certificate traceable to a national frequency standard; a free-running Rubidium standard does not satisfy this requirement.

  - *Estimation algorithm.* Carrier centre frequency shall be estimated using the Stage 5 pipeline specified in the Estimation Pipeline section (parabolic interpolation primary, power centroid and edge midpoint as supporting estimators). The power-weighted centroid may be used as the primary estimator only when the peak-parabolic method is flagged invalid by the Stage 5 validity logic.

  - *Carrier-frequency tolerance selection and guard-band decision logic.*

    Let $T_f$ denote the maximum permitted absolute departure of the measured carrier or centre frequency from the assigned frequency. Before a carrier-frequency compliance decision is made, $T_f$ shall be resolved from the applicable controlled regulatory profile.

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

    Once $T_f$ has been resolved, the Guard-Band rule [eq:guard-band-rule] shall be applied as

$$
|f_\mathrm{cal}-f_\mathrm{target}| + U \leq T_f
            \quad\Longrightarrow\quad
            \texttt{COMPLIANT},
$$

$$
|f_\mathrm{cal}-f_\mathrm{target}| - U > T_f
            \quad\Longrightarrow\quad
            \texttt{NON\mbox{-}COMPLIANT},
$$

with all remaining cases classified as `UNCERTAIN` and handled according to the escalation procedure in Table 4.

  - *Uncertainty-driven escalation.* As specified in Table 4, results in the uncertain zone shall trigger a repeated measurement cycle with $4\times$ extended averaging. If the result remains uncertain after three attempts, it shall be logged as `UNRESOLVED` and escalated to operator review.

  - *Reference drift monitoring.* The GPSDO lock state and 1 PPS timing validity shall be recorded continuously. Any measurement acquired during a GPSDO unlock event shall be flagged `UNCALIBRATED_REFERENCE` and classified as screening-grade. Temperature of the SDR front-end shall be logged as a diagnostic field; if the node operates without a disciplined reference (e.g., during holdover), the estimated frequency drift based on the TCXO drift profile shall be recorded as an additional Type B uncertainty contribution.

- **Field Strength (upgraded or augmented platforms only).**

  - *Scope.* Field strength is classified Unsupported on the baseline HackRF One. The following requirements apply only to platforms satisfying the reclassification criteria stated in Table 2 (Field Strength row).

  - *Antenna factor application.* Frequency-dependent antenna factors (AF) shall be applied to convert calibrated terminal power to field strength in $\mathrm{dB\mu V/m}$. The AF table shall be derived from a Tier 1 antenna calibration and shall cover the full operating bandwidth at the deployment site.

  - *Reference plane.* The field-strength reference plane is the antenna terminals. All feedline losses and connector corrections shall be characterised and applied as part of the Tier 1 calibration.

- **Occupied Bandwidth.**

  - *Windowing.* Blackman-Harris windowing shall be used for all occupied bandwidth measurements, consistent with the Stage 3 spectral estimation pipeline. Flat-top windowing shall not be used; its non-zero passband ripple introduces systematic bias in the power integration used for the $\beta\%$ boundary determination.

  - *RBW/ENBW treatment.* The equivalent-noise- bandwidth effect of the analysis window shall be accounted for before the $\beta\%$ power boundary is computed. For the Stage 3 PSD estimator defined in this document, the normalization by $f_s\sum_n |w[n]|^2$ produces spectral density in $\mathrm{W/Hz}$ (subsequently expressed in $\mathrm{dBm/Hz}$); therefore no additional ENBW multiplier shall be applied in the Stage 4 99% integration. Any alternative estimator that returns RBW-integrated bin power shall be normalized to the same $\mathrm{W/Hz}$ interface before the boundary calculation.

  - *Adaptive resolution.* If the $\beta\%$ (99%) boundary falls within 5 kHz of the regulatory mask limit, the system shall increase the FFT size to achieve finer bin resolution. Any change to the FFT size shall be logged in the measurement metadata and treated as a processing configuration change subject to version control, consistent with the Conditional Compliance precondition (1) in Table 2.

  - *I/Q residual gate.* Before reporting a compliance-purpose occupied-bandwidth result, the system shall verify that `iq_residual_status` is `VERIFIED_PASS`. A `VERIFIED_FAIL` result shall assert `IQ_RESIDUAL`; an absent, stale, or otherwise inapplicable verification shall assert `IQ_RESIDUAL_UNVERIFIED`. Either condition shall invalidate the occupied-bandwidth result per Table 2 precondition (5).

- **Adjacent-Channel and Out-of-Band Emission (upgraded platforms only).**

  - *Scope.* ACLR is classified Unsupported on the baseline HackRF One. The following requirements apply only to platforms satisfying the reclassification criteria stated in Table 2 (ACLR row).

  - *SFDR margin gate.* Before any ACLR measurement is reported, the system shall verify that the platform’s in-situ SFDR exceeds the applicable regulatory mask limit by at least 15 dB. If this condition is not met, the measurement shall be suppressed and flagged `UNSUPPORTED`.

  - *Integration bandwidth.* The integration window shall be defined as 200 kHz centred on the adjacent or alternate channel carrier, consistent with the FM channel plan.

  - *Uncertain results.* Uncertain ACLR results shall not support a non-compliance determination. Escalation shall follow the array-level coordination procedure in Section “Measurement Capability, Platform Limitations, and Suitability” using a higher-dynamic-range validation node where available.

- **Peak Deviation and Multiplex Power.**

  - *Demodulation bandwidth.* FM demodulation shall use a minimum IF bandwidth of 400 kHz to capture high-order sidebands. This requirement is consistent with the measurement method defined in ITU-R BS.412 for the applicable deviation and multiplex power indicators.

  - *MPX power reference.* Integration of the multiplex signal power shall be reported in dBr relative to the 0 dBr reference level, defined as the power of the composite MPX signal at 75 kHz peak deviation of a 1 kHz sine tone, with the 19 kHz stereo pilot present at its nominal level. This definition shall be recorded in the measurement procedure.

  - *Sub-carrier verification.* The 19 kHz pilot tone and 57 kHz RDS sub-carrier shall be independently verified in magnitude. Results shall be reported relative to the main carrier level and stored as supporting evidence.

#### Handoff to Compliance Decision Logic

This handoff is part of the optional future proposal only. Current-project records go to screening comparison and personnel review, never to an independent formal regulatory determination.

Once the controlled `UncertaintyBudget` is `COMPLETE`, the decision-ready measurement record shall be passed to Section “Measurement Capability, Platform Limitations, and Suitability”.

No compliance decision shall be made within the uncertainty-budget procedure itself. Selection and application of the Simple Threshold or Guard-Band decision rule belongs exclusively to Section “Measurement Capability, Platform Limitations, and Suitability”.

## Compliance Decision Logic and Uncertainty Handling

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

<a id="sec:decision-logic"></a>

The decision engine shall consume only measurement records carrying the same controlled uncertainty-budget snapshot used to derive the reported expanded uncertainty $U$. A final regulatory-purpose compliance determination shall require `budget_status`=`COMPLETE`. The value of $U$ used by any uncertainty-aware rule shall be the expanded uncertainty stored in that measurement record; a Stage 5 provisional uncertainty diagnostic shall not be substituted for $U$.

Two decision frameworks are supported. The applicable rule for each primary measurand is specified in Table 4. The rule shall be selected before measurement begins, documented in the compliance procedure, and shall not be changed between measurement cycles for the same station and measurand pair without a configuration change record.

- **Simple Threshold Rule (zero guard band).**

$$
\label{eq:simple-threshold}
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

- **Conservative Guard-Band Rule (ISO 14253-1).**

$$
\label{eq:guard-band-rule}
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

This rule minimises the risk of false compliance by requiring the worst-case bound $|x - x_{\mathrm{ref}}| + U$ to remain within the limit. Results falling in the uncertain zone $[T - U,\; T + U]$ shall be handled per Table 4. This rule is the two-sided deviation criterion of `GB-01`; for an upper or a lower limit the one-sided criteria of `GB-01` apply.

- **Shared-Risk Rule (withdrawn).** The construction earlier given for this rule used the acceptance zone and the rejection zone of the Conservative Guard-Band Rule, so it was that rule under another name and did not balance false-accept and false-reject risk. It is withdrawn. A rule that balances the two risks needs a probability model of the measured quantity, which this document does not define.

#### Measurand-Specific Decision Rules

The formal decision labels and normative defaults below are confined to the optional future framework and do not apply to the two admitted outputs, whose comparisons are those of the Output Package of `00_sdr_sensor_design`. If these comparison methods inform current screening, outputs must be labelled as within-limit, outside-limit, or uncertain screening observations, not COMPLIANT or NON-COMPLIANT regulatory findings. <a id="sec:measurand-decision-rules"></a>

Table 4 specifies the default decision rule and the handling procedure for uncertain outcomes for each primary compliance measurand. The table is normative; deviations require documented authority.

| **Measurand**                    | **Default rule**                | **Handling of `UNCERTAIN` result**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|:---------------------------------|:--------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Carrier Frequency Error          | Guard-Band                      | Trigger repeated measurement with $4\times$ extended averaging. If uncertain after 3 attempts, log as `UNRESOLVED` and escalate to operator.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Calibrated Received Power        | Guard-Band (one-sided, `GB-01`) | Flag for field-strength verification using a calibrated mobile unit or compliance-grade co-located node. Do not issue a violation notice based solely on an uncertain received-power result.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Field Strength                   | N/A — Unsupported               | No compliance determination is made. Result shall be suppressed and flagged `UNSUPPORTED` in all reports.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Occupied Bandwidth               | Guard-Band                      | Repeat the measurement using doubled FFT size and recompute the 99% occupied bandwidth $B_{99}$, its complete uncertainty budget, and expanded uncertainty $U$. Reapply Equation [eq:guard-band-rule] to the repeated result. If the repeated result is `COMPLIANT` or `NON-COMPLIANT`, report that decision with the revised FFT and uncertainty metadata. If it remains `UNCERTAIN`, record `UNRESOLVED` and escalate under Section “Measurement Capability, Platform Limitations, and Suitability”. The quantity $2U$ may be retained as a resolution diagnostic but shall not, by itself, convert an `UNCERTAIN` result to `COMPLIANT`. |
| Adjacent-Channel Leakage         | Guard-Band                      | Uncertain ACLR results shall not support a non-compliance determination. Escalate per the array-level coordination procedure in Section “Measurement Capability, Platform Limitations, and Suitability” using a higher-dynamic-range validation node.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Peak Deviation / Multiplex Power | Guard-Band                      | Repeat measurement with extended demodulation window. If uncertain after 3 attempts, escalate to operator. Do not issue violation notice on uncertain result alone.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Channel Occupancy                | Guard-Band                      | Report occupancy as a statistical estimate $P_{\mathrm{occ}}$ with a 95% confidence interval derived from the characterised false-alarm and missed-detection probabilities. Uncertain results below the confidence threshold shall not support a non-compliance determination.                                                                                                                                                                                                                                                                                                                                                                                                   |

Measurand-Specific Compliance Decision Rules

**a** Field Strength is Unsupported on the baseline HackRF One platform (Table 2). This row applies to upgraded platforms meeting the reclassification criteria.

**b** Any change to FFT size shall be logged as a processing configuration change and is subject to version control per Table 2 precondition (1) for occupied bandwidth.

**c** Channel Occupancy is inherently statistical. The Guard-Band rule is applied to the estimated duty cycle $D_c$ of `00_sdr_sensor_design` against the policy-defined occupancy threshold, with $U$ derived from the characterised false-alarm and missed-detection probabilities. The Simple Threshold rule shall not be used for Conditional Compliance-Grade occupancy reporting.

No measurand-specific handling procedure shall override the mathematical outcome of its selected decision rule by converting `UNCERTAIN` directly to `COMPLIANT`. A repeated measurement may change the decision only after the measurand value and its applicable expanded uncertainty have been recomputed and the selected decision rule has been re-evaluated. A diagnostic resolution criterion may determine whether a repeat measurement is useful, but it shall not act as an independent acceptance criterion.

#### Policy Override and Escalation

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

<a id="sec:policy-escalation"></a>

When a measurand result remains in the uncertain zone after all handling procedures in Table 4 have been exhausted, the system shall execute the following escalation sequence:

1.  Record the result with `UNRESOLVED` status, including the measurand value, expanded uncertainty $U$, decision rule applied, number of repeated attempts, and the reason the uncertain zone could not be resolved.

2.  Generate an escalation alert containing all supporting evidence: the bounded raw I/Q excerpt associated with the triggering acquisition window, the calibrated PSD estimate, the itemised uncertainty budget, and the current calibration state of the node.

3.  Suspend automated compliance determination for the affected station and measurand pair. The suspension shall be time-bounded: if operator review or validation instrumentation deployment has not resolved the result within the interval defined in the system operating procedure (default: 72 hours), the result shall be automatically escalated to the responsible regulatory authority with `UNRESOLVED` status.

4.  Where resolution requires deployment of a higher-capability validation node, the deployment and corroboration procedure shall follow the array-level fusion rules defined in Section “Measurement Capability, Platform Limitations, and Suitability”, including eligibility criteria, inter-node calibration verification, and consistency checks.

5.  Continue monitoring and archiving all other measurands for the affected station throughout the suspension period.

The escalation workflow, time bounds, notification recipients, and authority for manual override shall be documented in the system operating procedure and access-control policy. Any manual override of an `UNRESOLVED` result shall be recorded with the identity of the authorising operator, the justification, and any supporting evidence, and shall be retained in the audit archive.

## Annex A — Measurand Capability Certificate (MCC) Template

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

<a id="annex:mcc-template"></a>

The following template is normative only within the optional future certification proposal; it is not a current project requirement. Each field shall be completed for every issued MCC. Fields marked (C) are the minimum required for the certificate to be considered valid.

| **Field**                                             | **Content**                                                                                           |
|:------------------------------------------------------|:------------------------------------------------------------------------------------------------------|
| MCC identifier (C)                                    | Unique string assigned by the issuer                                                                  |
| Issuing party (C)                                     | Laboratory name or internal role, with accreditation or competence reference                          |
| Issue date (C)                                        | ISO 8601 date                                                                                         |
| Validity period (C)                                   | Start and end date; default 12 months                                                                 |
| Node identifier (C)                                   | Serial number or asset tag                                                                            |
| Hardware configuration (C)                            | SDR model, ADC resolution, antenna, feedline, LNA, filter, frequency reference                        |
| Measurand (C)                                         | Name as defined in Section 3                                                                          |
| Capability class attested (C)                         | Compliance-Grade or Conditional Compliance-Grade                                                      |
| Preconditions satisfied (C)                           | Enumerated list, each with a reference to its validation evidence                                     |
| Uncertainty value (C)                                 | Expanded uncertainty $U$ with coverage factor $k$ and reported measurand units                        |
| Calibration state (C)                                 | Tier 1 record identifier; Tier 2 most recent verification date and result; Tier 3 baseline identifier |
| Reference source                                      | Frequency-reference type and lock state at time of issue                                              |
| Triggering conditions for renewal (C)                 | Enumerated list                                                                                       |
| Issuer signature (C)                                  | Name, role, signature                                                                                 |
| Independent reviewer signature (C if internal issuer) | Name, role, signature, independence declaration                                                       |

A certificate missing any field marked (C) shall be treated as invalid, and the affected measurand shall revert to Screening-Grade.

