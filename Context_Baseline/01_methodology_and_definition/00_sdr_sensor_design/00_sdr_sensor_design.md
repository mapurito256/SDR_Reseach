# 00_sdr_sensor_design — Documento madre (articulador de secciones)

> **Naturaleza de este archivo.** Documento de navegación creado en la reorganización del 2026-12-09. No contiene contenido técnico propio ni modifica el del documento: el contenido íntegro está, literalmente y en orden, en `sections/`. La concatenación de los cuerpos de las secciones reproduce byte a byte el archivo original (verificable con `_meta/verify_context.py`). Ante cualquier discrepancia entre este resumen y una sección, prevalece la sección.

## Identidad y autoridad

| Campo | Valor |
|:--|:--|
| Alias en el conjunto documental | `00` (forma corta definida en la tabla *Documents of the set*, sección 00-01) |
| Rol declarado por el propio conjunto | *Owner of the definitions of the two admitted outputs* — Rev. **A\*** (working copy sincronizada de RGC-20261123; R0-REG-01 aceptada; aprobación completa de la línea base pendiente) |
| Nivel en CONTEXT_INDEX | Documento madre de definición del proyecto (nivel 1) |
| Archivo original | `00_sdr_sensor_design(1).md` (850 líneas), seccionado literalmente el 2026-12-09 |

## Dependencias

- **Aguas arriba:** `Workflow` (ciclo de vida Ctx 00–03, líneas base, control de cambios R0–R3) — `../Workflow_prototype_development_engine.md`.
- **Pares:** `zV` es dueño del marco de validez (AOVM-2) de las salidas que este documento define — `../../02_technical_specifications/zV_admitted_output_validity.md`.
- **Aguas abajo / consumidores:** `zX` reformula partes de este documento sin autoridad (Parte IV de zX); los registros de `05_records/` documentan decisiones y evidencias sobre su RSL y su matriz de cobertura.

## Secciones (orden de lectura = orden del original)

| # | Archivo | Líneas originales | Responsabilidad de la sección |
|:--|:--|:--|:--|
| 1 | [`00-01_front_matter_and_introduction.md`](sections/00-01_front_matter_and_introduction.md) | 1–60 | Título, abstract, rol en el ciclo de vida, propiedad de definiciones, glosario y tabla del conjunto documental (alias 00/zV/zX/Workflow y revisiones A*/D5*), objetivo, usuario previsto (ANE) y entorno operativo. |
| 2 | [`00-02_regulatory_sources.md`](sections/00-02_regulatory_sources.md) | 61–205 | Fuentes técnicas y regulatorias autoritativas, estado de revisión RGC-20261123, regla de versión, Regulatory Source List RSL-1…RSL-11 (única lista del conjunto), ledger de brechas E-01…E-05 y registro de localizadores primarios. |
| 3 | [`00-03_system_overview_and_scope.md`](sections/00-03_system_overview_and_scope.md) | 206–233 | Visión general del sistema, frontera autoritativa del proyecto (alcance actual) y regla de admisión de requisitos. |
| 4 | [`00-04_phase0_requirements_measurand_calibration.md`](sections/00-04_phase0_requirements_measurand_calibration.md) | 234–400 | Fase 0: definición del mensurando, matriz candidata de cobertura regulatoria y disposición (M-01…M-16), frontera de aprobación, Output Package y caracterización de hardware de la HackRF One. |
| 5 | [`00-05_phase1_sensor_build.md`](sections/00-05_phase1_sensor_build.md) | 401–462 | Fase 1: flowgraph del sensor, reglas del plan de captura, verificaciones de adquisición y calibración, checklist de puesta en banco. |
| 6 | [`00-06_phase2_dsp_pipeline_and_validation.md`](sections/00-06_phase2_dsp_pipeline_and_validation.md) | 463–618 | Fase 2: cadena DSP (PSD, potencia de canal, detector de ocupación, liberación) y validación contra referencias conocidas. |
| 7 | [`00-07_phase3-4_database_and_dashboard.md`](sections/00-07_phase3-4_database_and_dashboard.md) | 619–668 | Fases 3–4: base de datos de mediciones (tecnología, esquema, writer service) y dashboard web (paneles Grafana, reglas de alerta). |
| 8 | [`00-08_phase5-6_field_validation_and_multisensor.md`](sections/00-08_phase5-6_field_validation_and_multisensor.md) | 669–710 | Fases 5–6: protocolo y diagnósticos de validación en campo; despliegue multisensor (arquitectura, sincronización de tiempo, despliegue). |
| 9 | [`00-09_requirement_verification_procedures.md`](sections/00-09_requirement_verification_procedures.md) | 711–771 | Procedimientos de verificación de requisitos y deferred-item register del diseño. |
| 10 | [`00-10_risks_and_milestones.md`](sections/00-10_risks_and_milestones.md) | 772–821 | Registro de riesgos e hitos de implementación del prototipo. |
| 11 | [`00-11_references.md`](sections/00-11_references.md) | 822–850 | Referencias bibliográficas [1]…[n] citadas en todas las secciones de 00. |

## Notas de lectura

- Las referencias internas tipo *Table 1.x*, *Section 1.9/1.10* y las etiquetas `[sec:release]`, `[sec:writer]`, `[sec:cal]`, `[sec:deploy]` no están resueltas en el original (ver `05_records/reviews/formatting_issues_00_sdr_sensor_design.md`, ítems 6–8). Localícelas por encabezado con la tabla de abajo. El ancla `<a id="sec:release">` está en la sección 00-06.
- Las figuras `Figures/End2End.tex` (sección 00-03) y `Figures/Phase1.tex` (sección 00-05) no forman parte del corpus.
- Las referencias bibliográficas `[n]` de todas las secciones están en 00-11.
- Los números de línea citados por otros documentos (p. ej. el informe de formato) se refieren al archivo monolítico original. Para mapearlos: `python3 Context_Baseline/_meta/verify_context.py --locate 00 <línea>`. Para regenerar el monolito (p. ej. para compilar con Pandoc): `--rebuild 00 <salida.md>`.

## Mapa de encabezados por sección

Encabezados tal como aparecen en el original; `Hn` indica el nivel (`#`×n).

### 00-01_front_matter_and_introduction.md

- `H1` Project Design Document
- `H2` Introduction
- `H3` Lifecycle Role of This Document
- `H4` Definition ownership
- `H3` Glossary and Document Set
- `H3` Objective
- `H3` Intended User
- `H3` Operational Environment

### 00-02_regulatory_sources.md

- `H3` Authoritative Technical and Regulatory Sources
- `H4` Regulatory-evidence revision status (RGC-20261123)
- `H3` Regulatory Source Version Rule
- `H3` Regulatory Source List
- `H4` RSL-1
- `H4` RSL-2
- `H4` RSL-3
- `H4` RSL-4
- `H4` RSL-5
- `H4` RSL-6
- `H4` RSL-7
- `H4` RSL-8
- `H4` RSL-9
- `H4` RSL-10
- `H4` RSL-11
- `H4` Regulatory-source gap ledger (Ctx 00, OPEN)
- `H4` Primary-source locator and review trail (working register)

### 00-03_system_overview_and_scope.md

- `H3` System Overview
- `H3` Scope
- `H4` Authoritative Project Boundary — Current Scope
- `H4` Requirements-Admission Rule

### 00-04_phase0_requirements_measurand_calibration.md

- `H2` Phase 0 — Requirements, Measurand Definition, and Calibration
- `H3` Measurand Definition
- `H4` Regulatory coverage and project disposition matrix (candidate)
- `H4` Coverage interpretation and approval boundary
- `H4` Output Package
- `H3` HackRF One Hardware Characterization

### 00-05_phase1_sensor_build.md

- `H2` Phase 1 – Sensor Build (HackRF One + GNU Radio)
- `H4` Flowgraph
- `H4` Capture-plan rules
- `H4` Acquisition and calibration checks
- `H4` Bench Bring-up Checklist

### 00-06_phase2_dsp_pipeline_and_validation.md

- `H2` Phase 2 — DSP Pipeline and Validation
- `H3` Signal Processing Chain
- `H3` Validation Against Known References

### 00-07_phase3-4_database_and_dashboard.md

- `H2` Phase 3 — Measurement Database
- `H3` Technology Choice
- `H3` Schema
- `H3` Writer Service
- `H2` Phase 4 — Web Dashboard
- `H3` Grafana Panels
- `H3` Alerting Rules

### 00-08_phase5-6_field_validation_and_multisensor.md

- `H2` Phase 5 — Field Validation
- `H3` Protocol
- `H3` Field-Validation Diagnostics
- `H2` Phase 6 — Multi-Sensor Deployment
- `H3` Architecture
- `H3` Time Synchronization
- `H3` Deployment

### 00-09_requirement_verification_procedures.md

- `H2` Requirement Verification Procedures
- `H4` Deferred-item register

### 00-10_risks_and_milestones.md

- `H2` Risk Register
- `H2` Prototype Implementation Milestones

### 00-11_references.md

- `H2` References
