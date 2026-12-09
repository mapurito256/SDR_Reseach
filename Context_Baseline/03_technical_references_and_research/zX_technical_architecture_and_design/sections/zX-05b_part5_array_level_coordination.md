<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 16 de 19  |  anterior: zX-05a_part5_measurement_catalogue.md  |  siguiente: zX-05c_part5_capability_platform_limitations.md
origen: "Technical architecture and design.md", líneas 3349-3428 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## 5. Array-Level Coordination for Distributed Regulatory Monitoring

Current array operation is the aggregation by `sensor_id` of Phase 6 of `00_sdr_sensor_design` (SCL-001). The inter-node calibration model, the cross-node consistency analysis, and the aggregation rule of this section are candidate material and bind nothing until a document defines them with an owner and a verification activity. All formal regulatory conclusions, formal fusion eligibility, and certification-dependent states in this section belong only to the optional future assurance proposal. Timing, calibration, health, consistency, and evidence controls remain relevant to reliable screening aggregation.

In a distributed regulatory monitoring deployment, the sensor array shall be treated as a coordinated measurement system rather than as a collection of independent SDR nodes. Each node may acquire, preprocess, and estimate local measurands independently, but any array-level conclusion shall be formed only after the participating nodes have been brought into a common calibration, timing, reference, and health framework. This layer is necessary to ensure that multi-node conclusions remain technically comparable, metrologically defensible, and auditable under regulatory review.

- **Inter-node calibration.** Each node shall retain the calibration and verification records applicable to the measurands admitted for joint use. The optional primary, field, and relative calibration hierarchy may be used only when separately adopted; it is not required for current screening. The array shall additionally maintain an inter-node calibration model that quantifies residual differences between nodes for the measurands intended for joint use. This model shall include, at minimum, frequency-reference offset, gain bias, passband-shape deviation, timestamp offset, and any site-dependent correction needed to compare measurements across locations. Inter-node calibration shall be verified periodically using a shared reference signal, a transportable reference source, or a controlled over-the-air reference transmission. Array-level screening aggregation shall use only nodes whose residual mismatch remains within predefined acceptance limits for the relevant measurand.

- **Timing alignment.** All nodes contributing to common event detection, occupancy estimation, or corroborated compliance decisions shall operate against a common time base traceable to UTC or another approved reference. Timestamp uncertainty, holdover behavior, synchronization-loss state, and timing-validation results shall be recorded in metadata. For array processing, observations shall be aligned to a documented common epoch and window definition, with explicit tolerance on allowable inter-node skew. If the required timing tolerance is exceeded, the affected node may continue local monitoring, but it shall be excluded from time-critical multi-node conclusions until synchronization is restored.

- **Common reference distribution.** The array shall distribute or derive a common frequency and time reference appropriate to the target measurement class. For carrier-frequency compliance, the use of a disciplined external reference shall be preferred where the node-local oscillator is otherwise insufficiently stable for the required tolerance. The reference architecture shall specify the reference source, distribution method, holdover strategy, fault detection, and the procedure followed when a node loses reference lock. Any measurement obtained during reference loss shall be flagged according to its impact on metrological validity and may be downgraded to screening-only use where required.

- **Sensor health coordination.** The array management layer shall continuously supervise node health using both hardware and measurement-quality indicators. These shall include SDR connectivity, sample-loss status, gain state, clipping, DC contamination, I/Q residuals, thermal alarms, storage availability, network reachability, calibration validity, synchronization state, and reference-lock state. Health supervision shall classify each node as at least one of the following: operational for screening/support, degraded, or unavailable (formal compliance-use states belong only to the future assurance proposal). Array-level conclusions shall only use nodes whose health state is compatible with the uncertainty and decision rule of the associated measurand.

- **Cross-node consistency checks.** When multiple nodes observe the same licensed emission or event, the system shall perform cross-node consistency analysis before reporting an aggregated screening observation for personnel review. The consistency checks shall compare jointly used admitted measurands after correcting for known site, antenna, and propagation differences. At minimum, current screening should evaluate consistency of event time, occupancy declaration, and calibrated received power when jointly used; carrier-frequency, spectral, modulation, or other indicators apply only when their corresponding measurands have been admitted. Persistent disagreement beyond the documented uncertainty or quality limits shall trigger the outcome selected by the documented screening aggregation rule: exclusion of the outlying node, classification of the event as uncertain, or escalation for operator review. Under the optional future assurance proposal, formal fusion shall use the applicable AFP conflict-resolution rule. Cross-node agreement shall strengthen confidence, but disagreement shall never be silently averaged away.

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

