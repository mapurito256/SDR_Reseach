<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 11 de 19  |  anterior: zX-02h_part2_carrier_frequency_and_obw_procedures.md  |  siguiente: zX-03b_part3_capability_state_and_upgrade_paths.md
origen: "Technical architecture and design.md", líneas 2575-2740 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

# Part III — Future assurance framework

#### Classification Framework:

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework. The capability-classification obligation itself is part of this optional future framework and is not a current system requirement unless explicitly admitted through that scope change.

The SDR monitoring system shall classify each measurand based on hardware-constrained measurement quality. This classification dictates permissible regulatory use and defines required validation, calibration, and uncertainty characterization.

Four capability classes are defined:

- **Compliance-Grade.** The measurand may be used directly to support formal regulatory compliance determinations, provided that all calibration, validation, and uncertainty requirements specified in this document are satisfied. The hardware platform, processing implementation, and end-to-end measurement chain have been validated to meet the applicable regulatory tolerance and uncertainty limits.

- **Screening-Grade.** The measurand may be used for anomaly detection, event screening, situational awareness, or preliminary assessment, but it shall not be used as the sole basis for a formal non-compliance determination without corroboration from a compliance-grade measurement or independent validation. Screening-grade measurements may trigger alerts, operator review, or deployment of higher-capability instrumentation, and may supply technical evidence for personnel review, without independently establishing formal compliance or non-compliance.

- **Conditional Compliance-Grade.** The measurand is potentially capable of reaching Compliance-Grade status on the deployed hardware platform, but the required qualification has not yet been completed or certified. This class is a qualification state, not a formal-decision-eligible state. Records acquired while the measurand remains Conditional Compliance-Grade shall have the same regulatory-use restrictions as Screening-Grade records. The measurand shall transition to Compliance-Grade only after all mandatory requirements in the applicable Measurand Qualification Register (MQR) entry have been independently validated and a valid Measurand Capability Certificate (MCC) has been issued for the applicable hardware and configuration. These preconditions belong only to the optional future certification proposal; they are not current project requirements.[^2]

- **Unsupported.** The measurand cannot be reliably estimated with the deployed hardware configuration. The output shall be suppressed by the Capability Validation & Suppression Gate defined in Section 4 and flagged `UNSUPPORTED` in the measurement record. Attempting to measure an unsupported quantity may produce outputs that are numerically valid but metrologically meaningless or systematically biased beyond correction; such outputs shall not be released.

#### Measurand Qualification Register and MCC Contract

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

#### Uncertainty Budget Contract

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

#### Compliance Decision Logic Contract

**Optional future assurance proposal — outside current scope.** The certification and formal-decision provisions in this passage are retained as a future design proposal only. Their use of “shall”, “mandatory”, “normative”, or eligibility conditions specifies the proposed framework, not current project obligations. Adoption requires the documented stakeholder-approved scope change stated in the Authoritative Project Boundary; calibration or validation alone does not activate that framework.

Each formal compliance decision shall record at minimum:

- measured value $x$;

- applicable reference value or limit $T$;

- reported uncertainty quantity $U$ or the uncertainty quantity required by the selected decision rule;

- applicable regulatory profile and rule identifier;

- limit type;

- decision-rule version; and

- final decision state.

The canonical formal decision states are `COMPLIANT`, `NON_COMPLIANT`, `UNCERTAIN`, and `UNABLE_TO_CONCLUDE`.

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

When another decision rule is required by regulation, licence condition, measurement standard, or approved controlled procedure, that rule shall take precedence over `GB-01`. The regulatory profile shall identify the rule unambiguously, and the decision record shall retain its identifier and revision.

