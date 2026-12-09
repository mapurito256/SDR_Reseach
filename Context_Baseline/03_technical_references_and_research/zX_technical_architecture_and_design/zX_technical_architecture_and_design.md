# zX — Technical architecture and design — Documento madre (articulador de secciones)

> **Naturaleza de este archivo.** Documento de navegación creado en la reorganización del 2026-12-09. No contiene contenido técnico propio ni modifica el del documento: el contenido íntegro está, literalmente y en orden, en `sections/`. La concatenación de los cuerpos de las secciones reproduce byte a byte el archivo original (verificable con `_meta/verify_context.py`). Ante cualquier discrepancia entre este resumen y una sección, prevalece la sección.

## Identidad y autoridad

| Campo | Valor |
|:--|:--|
| Alias en el conjunto documental | `zX` (forma corta definida en la tabla *Documents of the set* de `00`) |
| Rol declarado por el propio conjunto | *Supporting guidance, candidate procedures, future assurance proposals, restatements of 00; binds nothing* — Rev. **A\*** |
| Nivel en CONTEXT_INDEX | Referencia técnica y propuesta de investigación (nivel 3) — **no vinculante** |
| Archivo original | `Technical architecture and design.md` (3885 líneas), seccionado literalmente el 2026-12-09 |

## Dependencias

- **Subordinado a:** la *Authoritative Project Boundary* y el *source-role statement* de `zV`; las definiciones de `00`; el ciclo de vida de `Workflow`.
- **Regla de lectura obligatoria:** el *Scope fence* de la sección zX-00 rige la interpretación de todas las demás secciones: un símbolo, bandera, estado o umbral de las Partes II–V que comparta nombre con uno de `00` o `zV` (p. ej. $\Delta_{\mathrm{det}}$, $V_{\min}$) lo define su dueño.
- **Consumidores:** etapas Ctx 02 (arquitectura) y futuras decisiones de admisión de mensurandos, siempre como material candidato.

## Secciones (orden de lectura = orden del original)

| # | Archivo | Líneas originales | Responsabilidad de la sección |
|:--|:--|:--|:--|
| 1 | [`zX-00_preamble_scope_fence.md`](sections/zX-00_preamble_scope_fence.md) | 1–10 | Preámbulo: propiedad de definiciones, scope fence (Partes II–V candidatas/futuras), declaraciones no verificadas UNV-1/UNV-2 e interfaz de evidencia regulatoria e investigación futura. |
| 2 | [`zX-01_part1_context_and_architecture.md`](sections/zX-01_part1_context_and_architecture.md) | 11–143 | Parte I: propósito y alcance, contexto regulatorio, descomposición funcional, pipeline DSP de nodo y ciclo de vida cerrado del sistema de monitoreo. |
| 3 | [`zX-02a_part2_candidate_functions_and_estimation_pipeline.md`](sections/zX-02a_part2_candidate_functions_and_estimation_pipeline.md) | 144–761 | Parte II: funciones candidatas (canalización, demodulación opcional) y pipeline de estimación de mensurandos (frecuencia portadora de referencia: entradas, secuencia, selección de estimador, repetibilidad). |
| 4 | [`zX-02b_part2_reference_implementation_parameters.md`](sections/zX-02b_part2_reference_implementation_parameters.md) | 762–845 | Parte II: parámetros de la implementación de referencia y especificación de aceptación. |
| 5 | [`zX-02c_part2_validation_and_performance.md`](sections/zX-02c_part2_validation_and_performance.md) | 846–1104 | Parte II: validación y caracterización de desempeño del procedimiento (objetivos, dominio, cadena de referencia, clases de prueba, métricas, incertidumbre, estados de validación). |
| 6 | [`zX-02d_part2_operational_monitoring_profile.md`](sections/zX-02d_part2_operational_monitoring_profile.md) | 1105–1400 | Parte II: perfil operativo de monitoreo y controles de despliegue (perfil de verificación, comisionamiento, estados y salud del nodo, supervisión de referencia de frecuencia, operación degradada, elegibilidad). |
| 7 | [`zX-02e_part2_evidence_management.md`](sections/zX-02e_part2_evidence_management.md) | 1401–1552 | Parte II: gestión de evidencia, trazabilidad de auditoría e integridad de registros (modelo de objetos, referencia de tiempo, retención I/Q, inmutabilidad, reprocesamiento). |
| 8 | [`zX-02f_part2_regulatory_assessment_decision_logic.md`](sections/zX-02f_part2_regulatory_assessment_decision_logic.md) | 1553–1730 | Parte II: evaluación regulatoria y lógica de decisión candidata (compuertas de aplicabilidad, completitud y validez; regla de decisión; frontera de autorización; alertas). |
| 9 | [`zX-02g_part2_periodic_verification_revalidation.md`](sections/zX-02g_part2_periodic_verification_revalidation.md) | 1731–1993 | Parte II: verificación periódica, vigilancia y revalidación (clases, estados, respuesta a fallos, impacto retrospectivo, retorno a servicio, separación de estados). |
| 10 | [`zX-02h_part2_carrier_frequency_and_obw_procedures.md`](sections/zX-02h_part2_carrier_frequency_and_obw_procedures.md) | 1994–2574 | Parte II: procedimiento detallado de estimación de frecuencia portadora de referencia y estimación del ancho de banda ocupado al 99 %. |
| 11 | [`zX-03a_part3_classification_mqr_mcc_contracts.md`](sections/zX-03a_part3_classification_mqr_mcc_contracts.md) | 2575–2740 | Parte III (futuro, fuera de alcance): marco de clasificación de capacidad, contrato MQR/MCC, contrato de presupuesto de incertidumbre y contrato de lógica de decisión de cumplimiento. |
| 12 | [`zX-03b_part3_capability_state_and_upgrade_paths.md`](sections/zX-03b_part3_capability_state_and_upgrade_paths.md) | 2741–2868 | Parte III (futuro): clasificación de capacidad por mensurando primario, máquina de estados de capacidad y rutas de mejora/arquitecturas híbridas. |
| 13 | [`zX-03c_part3_full_compliance_grade_requirements_and_decision_logic.md`](sections/zX-03c_part3_full_compliance_grade_requirements_and_decision_logic.md) | 2869–3102 | Parte III (futuro): requisitos de referencia para despliegues compliance-grade completos, lógica de decisión con incertidumbre y Anexo A (plantilla MCC). |
| 14 | [`zX-04_part4_restatements_of_00.md`](sections/zX-04_part4_restatements_of_00.md) | 3103–3204 | Parte IV: reformulaciones de 00 y texto sin dueño (metadatos por capacidad, incertidumbre y reporte, requisitos de sistema). |
| 15 | [`zX-05a_part5_measurement_catalogue.md`](sections/zX-05a_part5_measurement_catalogue.md) | 3205–3348 | Parte V (texto mixto): catálogo de mediciones FM y requisitos de trazabilidad. |
| 16 | [`zX-05b_part5_array_level_coordination.md`](sections/zX-05b_part5_array_level_coordination.md) | 3349–3428 | Parte V (texto mixto): coordinación a nivel de arreglo para monitoreo distribuido. |
| 17 | [`zX-05c_part5_capability_platform_limitations.md`](sections/zX-05c_part5_capability_platform_limitations.md) | 3429–3650 | Parte V (texto mixto): guía de medición de screening, capacidad de medición, limitaciones de plataforma e idoneidad. |
| 18 | [`zX-05d_part5_uncertainty_budget_and_reporting.md`](sections/zX-05d_part5_uncertainty_budget_and_reporting.md) | 3651–3876 | Parte V (texto mixto): presupuesto de incertidumbre y reporte. |
| 19 | [`zX-06_references_and_footnotes.md`](sections/zX-06_references_and_footnotes.md) | 3877–3885 | Referencias [1]…[n] y notas al pie [^1], [^2] usadas en todas las secciones de zX. |

## Notas de lectura

- Cargue siempre zX-00 junto con cualquier otra sección de zX: contiene el scope fence y las declaraciones no verificadas UNV-1 ("the notebook") y UNV-2.
- Las notas al pie `[^1]` (usada en zX-01) y `[^2]` (usada en zX-03a) y las referencias `[n]` están en zX-06.
- Las referencias internas por número (*Section 4*, etc.) remiten a la numeración del documento original; use la tabla de encabezados de abajo.
- Mapeo de líneas del original: `python3 Context_Baseline/_meta/verify_context.py --locate zX <línea>`; monolito: `--rebuild zX <salida.md>`.

## Mapa de encabezados por sección

Encabezados tal como aparecen en el original; `Hn` indica el nivel (`#`×n).

### zX-00_preamble_scope_fence.md

- `H4` Regulatory evidence and future research interface

### zX-01_part1_context_and_architecture.md

- `H1` Part I — Context and architecture
- `H1` SDR-Based Spectrum Monitoring System for FM Broadcast Compliance Assessment
- `H2` System Architecture and Design Methodology
- `H2` 3. Functional Decomposition of the Monitoring System
- `H2` 4. Node-Level DSP Pipeline for FM Compliance Monitoring
- `H2` Closed Monitoring-System Lifecycle

### zX-02a_part2_candidate_functions_and_estimation_pipeline.md

- `H1` Part II — Candidate procedures and guidance
- `H1` Controlled Measurement and Compliance Assessment Support Lifecycle
- `H2` Estimation Pipeline of Measurands
- `H4` Measurand Definition
- `H4` Procedure Inputs
- `H4` Reference Processing Sequence
- `H4` Edge-midpoint estimate.
- `H4` Excess-power centroid.
- `H4` Estimator-Selection Contract.
- `H4` Repeatability assessment.

### zX-02b_part2_reference_implementation_parameters.md

- `H2` Reference-Implementation Parameters and Acceptance Specification

### zX-02c_part2_validation_and_performance.md

- `H2` Validation and Performance Characterization of the Measurement Procedure
- `H4` Validation Objectives
- `H4` Declared Validation Domain
- `H4` Reference Measurement Chain
- `H4` Validation Test Classes
- `H4` Performance Metrics
- `H4` Measurement-Uncertainty Evaluation
- `H4` Validation States

### zX-02d_part2_operational_monitoring_profile.md

- `H2` Operational Monitoring Profile and Deployment Controls
- `H4` Verification Profile
- `H4` Operational Baseline
- `H4` Commissioning
- `H4` Node Operational States
- `H4` Determination of the Node Operational State
- `H4` Acquisition Policies
- `H4` Node Health Model
- `H4` Frequency-Reference Supervision
- `H4` Degraded Operation
- `H4` No Automatic Regulatory Actuation
- `H4` Operational Measurement Eligibility

### zX-02e_part2_evidence_management.md

- `H2` Evidence Management, Audit Trail, and Record Integrity
- `H4` Evidence Object Model
- `H4` Evidence Relationships
- `H4` Time Reference
- `H4` Raw-I/Q Retention Classes
- `H4` Evidence Integrity
- `H4` Immutability and Supersession
- `H4` Reprocessing and Reinterpretation
- `H4` Evidence-Completeness States

### zX-02f_part2_regulatory_assessment_decision_logic.md

- `H2` Regulatory Assessment and Decision Logic
- `H4` Assessment Inputs
- `H4` Applicability Gate
- `H4` Evidence-Completeness Gate
- `H4` Measurement-Validity Gate
- `H4` Decision Rule
- `H4` Assessment States
- `H4` Authorization Boundary
- `H4` Alert Generation

### zX-02g_part2_periodic_verification_revalidation.md

- `H2` Periodic Verification, Surveillance, and Revalidation
- `H4` Verification Classes
- `H4` Intermediate Verification
- `H4` Verification States
- `H4` Determination of the Verification State
- `H4` Failed-Verification Response
- `H4` Retrospective Impact Assessment
- `H4` Return-to-Service Gate
- `H4` Revalidation Scope
- `H4` Lifecycle-State Separation

### zX-02h_part2_carrier_frequency_and_obw_procedures.md

- `H4` Reference Carrier-Frequency Estimation Procedure
- `H4` 99% Occupied-Bandwidth Estimation.

### zX-03a_part3_classification_mqr_mcc_contracts.md

- `H1` Part III — Future assurance framework
- `H4` Classification Framework:
- `H4` Measurand Qualification Register and MCC Contract
- `H4` Uncertainty Budget Contract
- `H4` Compliance Decision Logic Contract

### zX-03b_part3_capability_state_and_upgrade_paths.md

- `H4` Capability Classification by Primary Measurand
- `H4` Capability State Machine
- `H4` Upgrade Paths and Hybrid Architectures

### zX-03c_part3_full_compliance_grade_requirements_and_decision_logic.md

- `H2` Reference Requirements for Full Compliance-Grade Deployments
- `H4` Handoff to Compliance Decision Logic
- `H2` Compliance Decision Logic and Uncertainty Handling
- `H4` Measurand-Specific Decision Rules
- `H4` Policy Override and Escalation
- `H2` Annex A — Measurand Capability Certificate (MCC) Template

### zX-04_part4_restatements_of_00.md

- `H1` Part IV — Restatements of 00 and text with no owner
- `H4` Metadata Requirements for Capability-Dependent Reporting
- `H4` Uncertainty Budget and Reporting
- `H2` 2. System-Level Requirements for SDR-Based Monitoring Architectures
- `H2` Estimation Pipeline of Measurands
- `H4` Current Required Screening Outputs

### zX-05a_part5_measurement_catalogue.md

- `H1` Part V — Mixed text
- `H2` 1. FM Measurement Catalogue and Traceability Requirements

### zX-05b_part5_array_level_coordination.md

- `H2` 5. Array-Level Coordination for Distributed Regulatory Monitoring

### zX-05c_part5_capability_platform_limitations.md

- `H1` Screening Measurement Guidance and Optional Future Compliance-Grade Framework
- `H2` Measurement Capability, Platform Limitations, and Suitability

### zX-05d_part5_uncertainty_budget_and_reporting.md

- `H2` Uncertainty Budget and Reporting
- `H4` Uncertainty Classification
- `H4` Combined and Expanded Uncertainty
- `H4` Authoritative Uncertainty-Budget Construction
- `H4` Periodic Re-Evaluation
- `H4` Worked Example: Carrier-Frequency Error Uncertainty

### zX-06_references_and_footnotes.md

- `H1` References
