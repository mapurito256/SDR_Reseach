# CONTEXT_INDEX — Punto de entrada al contexto documental de `Context_Baseline/`

> **Naturaleza de este archivo.** Documento orquestador y de navegación, creado en la reorganización del
> 2026-12-09. **No es un documento de ingeniería del proyecto**: no define requisitos, no aprueba nada y no
> cambia la autoridad de ningún documento. Las asignaciones de autoridad que aparecen aquí se citan de los
> propios documentos (con su ubicación). Si este índice contradice a un documento del corpus, **prevalece el
> documento** y la diferencia es un defecto de este índice.

**Proyecto:** SDR-Based Spectrum Monitoring System for FM Broadcast Screening and Compliance Assessment Support
(HackRF One, Colombia, usuario previsto: ANE). Salidas admitidas actuales: $\mathcal{O}_{\mathrm{adm}}=\{P_c, s_c\}$.

**Cómo usar este índice (agente de IA):**
1. Lea §0 (estado actual) y §2 (quién manda sobre qué) antes de usar cualquier documento.
2. Seleccione el contexto con §4 según la etapa y la tarea; cargue solo las secciones indicadas.
3. Ante una contradicción, aplique §6; nunca la resuelva por su cuenta.
4. Antes de modificar algo en `Context_Baseline/`, cumpla §7.

---

## 0. Estado actual de aprobación (resumen citado, no normativo)

| Elemento | Estado | Fuente |
|:--|:--|:--|
| R0-REG-01 (distinción inventario regulatorio vs. salidas admitidas $\{P_c,s_c\}$) | **ACCEPTED**, 23 Nov 2026 | `05_records/decisions/R0-REG-01_DECISION_ACCEPT_20261123.md` |
| Congelamiento (freeze) de Ctx 00 / Project Definition Baseline | **OPEN / NOT APPROVED** | R0-REG-01; `05_records/evidence/CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md` (Gate assessment) |
| Trabajos de evidencia E-01…E-04 | **OPEN (avance parcial)** | CTX00 assessment; E-01 además en `05_records/evidence/E01_20261123_reconstruction_review.md` (E-01 OPEN, CTX00-FRZ-01 HOLD) |
| E-05 revisión independiente / decisión | **OPEN** | CTX00 assessment |
| Regulatory Source List (RSL-1…RSL-11) | **Borrador** (draft) hasta registrar ediciones vigentes y revisión humana de cláusulas | `00` sección 00-02 |
| Tabla de cobertura M-01…M-16 | **Candidata**, no aprobada ni completa | `00` sección 00-04; R0-REG-01 |
| Revisiones de trabajo | `00`/`zV`/`zX` = **A\***; `Workflow` = **H6 D5\***; aprobación completa de la línea base **pendiente** | `00` sección 00-01 (tabla *Documents of the set*) |
| AOVM-2 (matriz de validez) | Sin cambios por RGC-20261123 / R0-REG-01 | R0-REG-01; RGC changelog |
| Marco Compliance-Grade / MQR / MCC | Propuesta futura opcional, **fuera de alcance** | `zV` (*Source role and interpretation*); `zX` Parte III |

---

## 1. Estructura documental

```
Context_Baseline/
├── CONTEXT_INDEX.md                         ← este archivo (orquestador, no normativo)
├── 01_methodology_and_definition/           NIVEL 1 · Documentos madre de metodología y definición
│   ├── Workflow_prototype_development_engine.md
│   ├── Workflow_prototype_development_engine_compiled.pdf
│   └── 00_sdr_sensor_design/
│       ├── 00_sdr_sensor_design.md          ← documento madre (articula 11 secciones)
│       └── sections/00-01 … 00-11
├── 02_technical_specifications/             NIVEL 2 · Especificaciones técnicas complementarias
│   └── zV_admitted_output_validity.md
├── 03_technical_references_and_research/    NIVEL 3 · Referencias técnicas y propuestas de investigación
│   ├── zX_technical_architecture_and_design/
│   │   ├── zX_technical_architecture_and_design.md   ← documento madre (articula 19 secciones)
│   │   └── sections/zX-00 … zX-06
│   └── 01Predesign03-4_hackrf_r10_rpi5_sensing_node.pdf
├── 04_audit_and_quality_assurance/          NIVEL 4 · Procedimientos de auditoría y QA
│   ├── project_specific/auditing-sdr-measurands.md
│   └── generic/{spec-auditor_SKILL.md, document-consistency-check_SKILL.md, sync-docs_SKILL.md}
├── 05_records/                              NIVEL 5 · Registros de decisiones, cambios y evidencias
│   ├── decisions/R0-REG-01_DECISION_ACCEPT_20261123.md
│   ├── changes/REGULATORY_CHANGELOG_RGC_20261123.md
│   ├── evidence/{CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md, E01_20261123_reconstruction_review.md}
│   └── reviews/formatting_issues_00_sdr_sensor_design.md
└── _meta/                                   Soporte de la reorganización (no es contexto de ingeniería)
    ├── sectioning_manifest.json
    └── verify_context.py
```

### 1.1 Propósito de cada archivo

| Archivo | Alias | Tipo | Propósito |
|:--|:--|:--|:--|
| `01_…/Workflow_prototype_development_engine.md` | `Workflow` | Metodología (madre) | Ciclo de vida de ingeniería Ctx 00–03 → prototipo → verificación medida; líneas base; compuertas de preparación; deferred-item register; trazabilidad mínima; conectores de cambio R0–R3; base de evaluación de cumplimiento; controles mínimos y mecanismos condicionales de uso de LLM. |
| `01_…/Workflow_prototype_development_engine_compiled.pdf` | `Workflow` (render) | Render compilado (LaTeX) | Misma redacción que el `.md` y **las Figuras 1–3** (visión general, fase de definición con compuertas, construcción/verificación/enrutamiento de fallos), que en el `.md` son marcadores. Úselo solo para las figuras. |
| `01_…/00_sdr_sensor_design/00_sdr_sensor_design.md` | `00` | Definición (madre) | Articula las 11 secciones de `00`: definición del proyecto, glosario y conjunto documental, RSL, alcance, mensurandos, calibración, fases de implementación 0–6, verificación, riesgos, hitos. Ver su tabla de secciones. |
| `02_…/zV_admitted_output_validity.md` | `zV` | Especificación complementaria | Frontera autoritativa del proyecto (repetida), interpretación de admisión de requisitos, interfaz de cobertura regulatoria; compuertas, estados y contrato de transición de validez; **Admitted-Output Validity Matrix (AOVM-2)**; línea base de capacidad práctica. |
| `03_…/zX_technical_architecture_and_design/zX_…md` | `zX` | Referencia / investigación (madre) | Articula las 19 secciones de `zX`: arquitectura, procedimientos candidatos (frecuencia portadora, OBW 99 %), validación, operación, evidencia, verificación periódica, marco futuro Compliance-Grade/MQR/MCC, reformulaciones de `00`. **No vinculante.** |
| `03_…/01Predesign03-4_hackrf_r10_rpi5_sensing_node.pdf` | — | Propuesta de prediseño (jun. 2026) | Arquitectura de nodo HackRF One R10 + Raspberry Pi 5, 70 MHz–6 GHz: front-end RF modular, temporización GPSDO/PPS/trigger, pila de software, potencia/térmica, costos, limitaciones, recomendaciones de despliegue. No pertenece al conjunto documental controlado (no aparece en la tabla *Documents of the set*). |
| `04_…/project_specific/auditing-sdr-measurands.md` | — | Procedimiento de auditoría | Prompt de auditoría del corpus (Fases 0, A–D, veredicto y remediación) específico de este proyecto; mapea roles por contenido (Workflow, 00, zX, zV, capa de evidencia). |
| `04_…/generic/spec-auditor_SKILL.md` | — | Procedimiento QA genérico | Auditoría de especificaciones (categorías CAT-01…CAT-09, protocolo 3C, baseline de hallazgos, modo fix). |
| `04_…/generic/document-consistency-check_SKILL.md` | — | Procedimiento QA genérico | Extracción de hechos verificables y detección de contradicciones/deriva de nombres entre documentos; propuesta de documento dueño. |
| `04_…/generic/sync-docs_SKILL.md` | — | Procedimiento QA genérico | Sincronización por niveles autoritativo/derivado: citas faltantes, duplicados → punteros. |
| `05_…/decisions/R0-REG-01_DECISION_ACCEPT_20261123.md` | R0-REG-01 | Registro de decisión | Disposición ACCEPT de la autoridad designada del proyecto; qué se aprueba, qué no, consecuencias documentales. |
| `05_…/changes/REGULATORY_CHANGELOG_RGC_20261123.md` | RGC-20261123 | Registro de cambios | Revisión coordinada de evidencia regulatoria sobre los cuatro documentos; invariantes preservados; obligaciones E-01…E-05. |
| `05_…/evidence/CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md` | CTX00 | Registro de evidencia | Estado de E-01…E-05 y evaluación de compuerta Ctx 00 (freeze NOT APPROVED). |
| `05_…/evidence/E01_20261123_reconstruction_review.md` | E-01 | Registro de evidencia | Reconstrucción parcial del Apéndice A (ANE 111/377/581/675 de 2026), hallazgos E01-F01…F06, protocolo de revisión independiente. |
| `05_…/reviews/formatting_issues_00_sdr_sensor_design.md` | — | Registro de revisión | Problemas de redacción, formato Markdown y compilación de `00` (no evalúa contenido técnico). Sus números de línea refieren al `00` monolítico (ver §3.3). |
| `_meta/sectioning_manifest.json` | — | Meta | Mapa archivo original → secciones (rangos de líneas, SHA-256, encabezados) y nombres anteriores → actuales. |
| `_meta/verify_context.py` | — | Meta | Verifica integridad, reconstruye monolitos (`--rebuild`), mapea líneas originales (`--locate`) y comprueba que todo archivo esté indexado. |

---

## 2. Jerarquía, autoridad y responsabilidad

### 2.1 Niveles

| Nivel | Carpeta | Autoridad | Puede ser contradicho por |
|:--|:--|:--|:--|
| 0 | (fuera del corpus) | Decisiones humanas registradas y evidencia objetiva de verificación; texto publicado de los instrumentos regulatorios | — |
| 1 | `01_methodology_and_definition/` | **Autoritativo** en su ámbito de propiedad (§2.2) | Nivel 0 |
| 2 | `02_technical_specifications/` | **Autoritativo** en su ámbito de propiedad (§2.2) | Nivel 0; frontera de alcance (que `zV` comparte con `00`) |
| 3 | `03_technical_references_and_research/` | **No vinculante** (“binds nothing”); material candidato o futuro | Niveles 0–2 |
| 4 | `04_audit_and_quality_assurance/` | Procedimientos: definen cómo auditar, **no** qué es correcto técnicamente | — (no compiten con 1–3 sobre contenido) |
| 5 | `05_records/` | Registran decisiones, estados y evidencias con fecha; una decisión registrada por la autoridad designada fija una disposición | Una decisión posterior registrada |

Fundamento citado: *“Human engineering decisions and objective verification evidence remain authoritative”* (`Workflow`, introducción); *“Model-generated content shall be treated as candidate engineering content until reviewed”* (`Workflow`, Minimum LLM Controls); roles de la tabla *Documents of the set* (`00` sección 00-01).

### 2.2 Matriz de propiedad (quién es dueño de qué)

| Objeto | Dueño | Ubicación |
|:--|:--|:--|
| Ciclo de vida, etapas Ctx 00–03, líneas base, compuertas, deferred-item register (reglas), trazabilidad mínima, R0–R3, control de cambios, reglas de uso de LLM | `Workflow` | `01_…/Workflow_prototype_development_engine.md` |
| Definición de $P_c$ y $s_c$: plan de captura, estimadores, detector de ocupación, modelo de calibración $C_{\text{cal}}$, regla de liberación | `00` | secciones 00-04, 00-05, 00-06 |
| Regulatory Source List (única lista del conjunto) y matriz candidata de cobertura/disposición | `00` (gobernado por Ctx 00 de `Workflow`) | secciones 00-02, 00-04 |
| Glosario y tabla del conjunto documental (alias y revisiones) | `00` | sección 00-01 |
| Compuertas y estados de validez, contrato de transición, **AOVM-2**, línea base de capacidad práctica | `zV` | `02_…/zV_admitted_output_validity.md` |
| Frontera autoritativa del proyecto (alcance actual) | `00` (00-03) y `zV` (inicio) — redacción presente en ambos | — |
| Procedimientos candidatos, marco futuro Compliance-Grade/MQR/MCC, guía de arquitectura | ninguno vinculante (`zX`) | `03_…/zX_…` |
| Disposición R0-REG-01 | Autoridad designada del proyecto | `05_…/decisions/` |
| Estado de E-01…E-05 y de la compuerta Ctx 00 | Registros de evidencia | `05_…/evidence/` |

Fundamento citado: *Definition ownership* (`00` 00-01; `zV` *Purpose*; `zX` 00 preámbulo); *Scope fence* (`zX` zX-00); *Regulatory-coverage interface* (`zV`).

### 2.3 Responsabilidades del agente frente a cada nivel

- **Nivel 1–2:** fuente de verdad para su ámbito; citar sección y alias al usarlos.
- **Nivel 3:** usar solo como antecedente, alternativa o propuesta; toda afirmación tomada de `zX` o del PDF de prediseño se etiqueta como *candidata/no vinculante*. Ningún parámetro de `zX` cambia el valor, el estado de validez ni la liberación de una salida admitida (`zX` scope fence).
- **Nivel 4:** ejecutar como procedimiento; sus hallazgos son candidatos hasta revisión humana.
- **Nivel 5:** fuente del estado vigente de aprobaciones y evidencias; no reinterpretar un estado (OPEN, PARTIAL, HOLD, ACCEPTED) a partir del texto de otros documentos.

---

## 3. Relaciones y dependencias documentales

### 3.1 Grafo

```mermaid
graph TD
  WF["Workflow (N1)<br/>ciclo de vida, R0–R3"] -->|gobierna Ctx 00 y RSL| D00["00 (N1)<br/>definiciones P_c, s_c, RSL"]
  WF -->|gobierna cambios| ZV["zV (N2)<br/>AOVM-2, validez"]
  D00 <-->|definición ↔ validez| ZV
  ZV -->|frontera / source-role| ZX["zX (N3)<br/>candidato, futuro"]
  D00 -->|dueño de símbolos compartidos| ZX
  PD["Predesign PDF (N3)"] -.->|antecedente hardware| D00
  R0["R0-REG-01 (N5)"] -->|modificó working copies| WF & D00 & ZV & ZX
  RGC["RGC-20261123 (N5)"] -->|revisión coordinada| WF & D00 & ZV & ZX
  CTX["CTX00 E-01…E-05 (N5)"] -->|estado de| D00
  E01["E-01 review (N5)"] -->|detalle de| CTX
  FMT["formatting_issues (N5)"] -->|revisa forma de| D00
  AUD["auditing-sdr-measurands (N4)"] -->|audita| WF & D00 & ZV & ZX
  AUD -->|usa como soporte| R0 & RGC & CTX & E01
```

### 3.2 Dependencias por documento

| Documento | Depende de (debe leerse con) | Es requerido por |
|:--|:--|:--|
| `Workflow` | — (raíz metodológica); figuras en el PDF compilado | todos |
| `00` | `Workflow` (Ctx 00–03, R0–R3); `zV` (validez de sus salidas); registros N5 para el estado de RSL/E-0x | `zV`, `zX`, registros, auditoría |
| `zV` | `00` (definiciones de salidas y *Acquisition and calibration checks*); `Workflow` | `zX`, Ctx 01–03 |
| `zX` | `zX-00` (scope fence, siempre); `zV` (frontera y source-role); `00` (dueño de símbolos) | ninguno (no vinculante) |
| Predesign PDF | — | ninguno |
| R0-REG-01 | RGC-20261123 (propuesta referenciada) | `00`, `Workflow`, `zV`, `zX` (citan la decisión) |
| RGC changelog | los cuatro documentos | R0-REG-01 |
| CTX00 assessment | RSL y ledger E-0x de `00`; R0-REG-01 | E-01 review |
| E-01 review | CTX00 assessment; fuentes ANE externas | — |
| formatting_issues | `00` monolítico original | — |
| auditing-sdr-measurands | los cuatro documentos + capa de evidencia N5 | — |

### 3.3 Dependencias externas o ausentes del corpus

| Referencia | Citada en | Situación |
|:--|:--|:--|
| `Figures/engine-overview.tex`, `engine-definition.tex`, `engine-verification.tex` | `Workflow` | Ausentes como fuente; las figuras están renderizadas en `Workflow_prototype_development_engine_compiled.pdf` |
| `Figures/End2End.tex`, `Figures/Phase1.tex` | `00` (00-03, 00-05) | Ausentes |
| `E01_20261123_amendment_evidence_register.xlsx` | E-01 review | Ausente |
| “the notebook” (implementación de referencia, UNV-1) | `zX` | Ausente; nombre, ruta y versión no registrados |
| `Navaja_`, `gDissect_`, `technical-concept-extractor` | auditing-sdr-measurands | Ausentes (el prompt prevé su ausencia) |
| Textos oficiales ANE / MinTIC / UIT-R (URL) | `00` 00-02, registros N5 | Externos; son nivel 0 para hechos regulatorios |
| Números de línea del `00` original | formatting_issues | Usar `python3 Context_Baseline/_meta/verify_context.py --locate 00 <línea>` |

---

## 4. Criterios de consulta y selección de contexto

### 4.1 Núcleo mínimo (cargar siempre)

1. Este índice, §0 y §2.
2. `00` sección **00-01** (glosario, alias, revisiones) y **00-03** (frontera de alcance, regla de admisión).
3. `zV` **inicio del archivo** hasta *Purpose* inclusive (frontera, interpretación de admisión, interfaz de cobertura, propósito).

### 4.2 Por etapa de ingeniería (`Workflow`)

| Etapa | Cargar | Evitar / solo como antecedente |
|:--|:--|:--|
| **Ctx 00** — Project Definition Baseline, RSL, cobertura, freeze | `Workflow` (Project Definition Baseline, Compliance-assessment basis, R0-REG-01, Ctx 00 regulatory-evidence closure, Problem-definition validity); `00` 00-01, 00-02, 00-03, 00-04 (matriz de cobertura); N5 completo | `zX` salvo zX-00 (interfaz de evidencia regulatoria) |
| **Ctx 01** — Requirements Baseline | `Workflow` (Ctx 01 execution-readiness, Ctx 01 interface under R0-REG-01, deferred-item register); `00` 00-03, 00-04, 00-09; `zV` completo; R0-REG-01 | `zX` Parte III (futuro) |
| **Ctx 02** — Architecture and Design | `Workflow` (Ctx 02 technical-feasibility basis); `00` 00-04…00-08; `zV`; `zX` zX-00 + zX-01 + secciones de Parte II pertinentes; PDF de prediseño | Tomar umbrales/flags de `zX` como requisitos |
| **Ctx 03** — Build and Verification Specification | `Workflow` (Ctx 03 build-readiness, Minimum traceability, deferred-item register); `00` 00-05, 00-06, 00-09, 00-10; `zV` (AOVM-2) | `zX` Parte III |
| **Prototipo y verificación medida** | `Workflow` (Lifecycle Obligations: Prototype verification); `00` 00-05…00-09; `zV` | Evaluación de salida del LLM como sustituto de verificación |
| **Cambio controlado (R0–R3)** | `Workflow` (Ctx 03 build-readiness: conectores R0–R3 e invalidación; Regulatory coverage…: cambios de instrumento); documento dueño afectado; N5 | — |

### 4.3 Por tipo de tarea

| Tarea | Secciones principales | Complementarias |
|:--|:--|:--|
| Fuentes regulatorias, RSL, enmiendas ANE | `00` 00-02 | CTX00, E-01 review, RGC changelog |
| Definir/implementar $P_c$ (potencia calibrada) | `00` 00-04, 00-06 | `zV` (AOVM-2); 00-05 (checks de adquisición y calibración) |
| Definir/implementar $s_c$ (ocupación) | `00` 00-06 (detector, liberación `sec:release`) | `zV`; 00-09 |
| Calibración y caracterización HackRF | `00` 00-04 (HackRF One Hardware Characterization), 00-05 | `zX` zX-05c (limitaciones de plataforma, candidato) |
| Validez y liberación de salidas | `zV` | `00` 00-05, 00-06 |
| Flowgraph / captura / puesta en banco | `00` 00-05 | `zX` zX-01; PDF de prediseño |
| Base de datos y dashboard | `00` 00-07 | `zX` zX-02e (gestión de evidencia, candidato) |
| Validación en campo y multisensor | `00` 00-08 | `zX` zX-05b; PDF de prediseño (temporización) |
| Verificación de requisitos, deferred items | `00` 00-09; `Workflow` (Deferred-item register) | `zX` zX-02c |
| Riesgos e hitos | `00` 00-10 | — |
| Mensurandos no admitidos (frecuencia portadora, OBW, desviación, etc.) | `zX` zX-00 + zX-02a, zX-02b, zX-02h | `00` 00-04 (matriz de cobertura); `zV` (*Current Requirements-Admission Interpretation*) |
| Marco futuro Compliance-Grade / MQR / MCC | `zX` zX-00 + zX-03a, zX-03b, zX-03c | `zV` (*Source role and interpretation*) |
| Selección de hardware / front-end / nodo | PDF de prediseño | `00` 00-04, 00-08; `zV` (*Current Requirements-Admission Interpretation*) |
| Auditoría del corpus | `04_…/project_specific/auditing-sdr-measurands.md` + los cuatro documentos + N5 | skills genéricas de `04_…/generic/` |
| Formato / compilación de `00` | formatting_issues; `--rebuild 00` | — |
| Uso de LLM en el proceso | `Workflow` (Engineering Artifacts and LLM Support …) | — |

### 4.4 Reglas de selección

- **S-1.** Cargue el documento dueño antes que cualquier reformulación (`zX` Parte IV, resúmenes, este índice).
- **S-2.** Toda sección de `zX` se carga junto con **zX-00**.
- **S-3.** Para el *estado* de algo (aprobado, abierto, parcial) consulte `05_records/` y §0, no el cuerpo de los documentos.
- **S-4.** Cargue secciones, no documentos completos, salvo `Workflow` y `zV` (no seccionados por tener una sola responsabilidad y tamaño moderado). Use el documento madre para elegir secciones.
- **S-5.** Si necesita referencias bibliográficas o notas al pie, añada 00-11 o zX-06.
- **S-6.** El PDF de prediseño y `zX` nunca son fuente de requisitos, umbrales o decisiones de liberación.

---

## 5. Tensiones observadas (registradas, no resueltas)

Se listan para que el agente no las resuelva por inferencia. Su resolución corresponde al control de cambios de `Workflow`.

| ID | Observación | Documentos |
|:--|:--|:--|
| T-1 | El encabezado del changelog RGC-20261123 dice “R0-REG-01: proposed; no approval presumed” y “WORKING CANDIDATE — unapproved”; el registro R0-REG-01 y los cuerpos de `00`, `Workflow`, `zV`, `zX` la dan por ACCEPTED (23 Nov 2026). | RGC changelog; R0-REG-01 |
| T-2 | El changelog RGC cita archivos `Workflow.md`, `00_sdr_sensor_design.md`, `technical architecture and design.md`, con nombres distintos a los del corpus; la correspondencia se resuelve por alias (§1.1). | RGC changelog |
| T-3 | El PDF de prediseño propone 70 MHz–6 GHz y una estrategia coordinada de ganancia (atenuador/LNA con histéresis); `zV` establece ganancia fija declarada y AGC fuera de la línea base, y `00` enfatiza el sensado calibrado de ganancia fija. | Predesign PDF; `zV`; `00` |
| T-4 | El `.md` de `Workflow` contiene marcadores en lugar de las Figuras 1–3; el PDF compilado las contiene. Una comparación automática de texto (2026-12-09) no encontró diferencias fuera de fórmulas, tablas y figuras; no hay verificación formal de igualdad de revisión. | `Workflow` md/pdf |
| T-5 | `sync-docs_SKILL.md` define niveles con rutas (`docs/constitution.md`, `requirements/mvp/…`) inexistentes en este corpus; no hay correspondencia definida con los niveles de §2. | sync-docs |
| T-6 | Los problemas listados en formatting_issues (ref. sin resolver, títulos sin numerar, etc.) siguen presentes: la reorganización no modificó contenido. | formatting_issues; `00` |

---

## 6. Reglas de precedencia ante contradicciones

Las reglas P-1…P-8 se citan de los documentos; P-9 y P-10 son reglas de uso de este contexto.

| Regla | Enunciado | Fuente |
|:--|:--|:--|
| **P-1** | Las decisiones humanas registradas y la evidencia objetiva prevalecen sobre cualquier texto o salida de un modelo; la salida de un LLM es candidata y nunca decide aceptación. | `Workflow` (introducción; Minimum LLM Controls) |
| **P-2** | La frontera autoritativa del proyecto (screening calibrado y soporte técnico; sin determinación formal de cumplimiento) no es superada por ningún procedimiento local, certificado, override de operador ni resultado de validación. Solo cambia por R0. | `zV` (*Source role and interpretation*); `00` 00-03; `Workflow` (R0) |
| **P-3** | Para las definiciones de $P_c$, $s_c$ (captura, estimadores, detector, calibración, liberación) prevalece `00`; para su validez prevalece `zV` (AOVM-2). Una reformulación distinta en otro documento es un **defecto a corregir en el no-dueño**. | *Definition ownership* (`00`, `zV`, `zX`) |
| **P-4** | `zX` no vincula nada; un símbolo, bandera, estado o umbral de `zX` que comparta nombre con uno de `00`/`zV` lo define su dueño. Una bandera levantada solo por un procedimiento candidato es informativa para las salidas admitidas. | `zX` *Scope fence* |
| **P-5** | Lo aguas abajo debe ser consistente con lo aguas arriba aprobado (Project Definition → Requirements → Architecture → Build & Verification Spec → Prototype → Verification). | `Workflow` (*Engineering lifecycle backbone*) |
| **P-6** | La RSL de `00` es la única lista de fuentes regulatorias; ningún otro documento mantiene una lista alternativa. Para hechos regulatorios prevalece el texto publicado; la lectura de un asistente no es revisión humana independiente. | `00` 00-02; `zX` preámbulo; RGC changelog |
| **P-7** | Identificar un mensurando en el inventario regulatorio no lo admite como salida ni impone capacidades; $\mathcal{O}_{\mathrm{adm}}=\{P_c,s_c\}$ hasta una decisión controlada. | `Workflow` (*Regulatory coverage versus admitted outputs*); R0-REG-01 |
| **P-8** | Las revisiones de trabajo (A\*, D5\*) no son una línea base aprobada por el solo hecho de que R0-REG-01 haya sido aceptada; el freeze de Ctx 00 sigue OPEN. | R0-REG-01 (*Controlled document consequences*) |
| **P-9** | El contenido de una sección prevalece sobre su documento madre, sobre este índice y sobre las cabeceras `CONTEXT-SECTION`. | Regla de este índice |
| **P-10** | Contradicción no cubierta por P-1…P-9: **no resolver**. Registrar la contradicción (documentos, cláusula, tipo de conflicto, dueño o compuerta), conservar ambas redacciones y escalar al revisor humano para su enrutamiento por R0–R3. | `Workflow` (R0–R3; el revisor humano decide); auditing-sdr-measurands (*Shared Conventions*: “Preserve and link conflicts; do not merge or correct them”) |

---

## 7. Condiciones para modificar el contexto

### 7.1 Contenido técnico (niveles 1–3)

- **C-1.** Un cambio de contenido técnico solo procede como **cambio controlado** de `Workflow`: se identifica la etapa (R0–R3) y se aplica la regla de invalidación de lo aguas abajo; decide el revisor humano, que no es el autor de la corrección.
- **C-2.** Un agente puede **proponer** cambios (candidatos), nunca aplicarlos como aprobados, ni cambiar estados de aprobación, el estado de lectura de una entrada RSL o la AOVM-2.
- **C-3.** El cambio se hace en el **documento dueño** (§2.2) y en la **sección** correspondiente, no en el documento madre ni en una reformulación.
- **C-4.** Un cambio a un instrumento de la RSL (nueva edición, enmienda, derogación) vuelve por R0 si altera el alcance o el conjunto de mensurandos, y por R1 si solo altera un límite, tolerancia o método (`Workflow`).

### 7.2 Registros (nivel 5)

- **C-5.** Los registros no se reescriben: una nueva decisión, cambio o evidencia es un **archivo nuevo** en la subcarpeta correspondiente (`decisions/`, `changes/`, `evidence/`, `reviews/`), con el patrón `<ID>_<TIPO>_<AAAAMMDD>.md` usado por los registros existentes.
- **C-6.** Un registro nuevo que cambie un estado de §0 obliga a actualizar §0 citando ese registro.

### 7.3 Estructura (reorganización, índice y meta)

- **C-7.** Las secciones solo se dividen o fusionan en límites de encabezado, de forma literal; luego se actualizan el documento madre y `_meta/sectioning_manifest.json`.
- **C-8.** Las cabeceras `<!-- CONTEXT-SECTION … -->` deben conservarse (el verificador las usa para separar cuerpo y cabecera).
- **C-9.** Todo archivo nuevo se clasifica en un nivel (§2.1), se añade a §1.1, a §3.2 y, si aplica, a §4.
- **C-10.** Tras cualquier cambio en `Context_Baseline/` ejecutar `python3 Context_Baseline/_meta/verify_context.py` y conservar `VERDICT: PASS`. Un estado `MODIFIED` es esperable tras un cambio controlado y debe corresponder a un registro de `05_records/`.
- **C-11.** Este índice no puede reasignar autoridad: cualquier cambio en §2 o §6 debe citar la cláusula del documento que lo sustenta.

---

## 8. Registro de la reorganización (2026-12-09)

Alcance: cambio de ubicación, nombres de archivo, seccionamiento literal y adición de archivos de navegación. **No se modificó el contenido interno de ningún documento** (verificable: todos los archivos completos y la reconstrucción de `00` y `zX` coinciden por SHA-256 con los originales; ver `_meta/sectioning_manifest.json`).

| Ruta anterior | Ruta actual |
|:--|:--|
| `Prototype-development Engine.md` | `01_methodology_and_definition/Workflow_prototype_development_engine.md` |
| `zz_Workflow-1.pdf` | `01_methodology_and_definition/Workflow_prototype_development_engine_compiled.pdf` |
| `00_sdr_sensor_design(1).md` | `01_methodology_and_definition/00_sdr_sensor_design/` (madre + 11 secciones) |
| `Admitted-Output Validity.md` | `02_technical_specifications/zV_admitted_output_validity.md` |
| `Technical architecture and design.md` | `03_technical_references_and_research/zX_technical_architecture_and_design/` (madre + 19 secciones) |
| `01Predesign03-4.pdf` | `03_technical_references_and_research/01Predesign03-4_hackrf_r10_rpi5_sensing_node.pdf` |
| `skills/Auditing-SDR_.md` | `04_audit_and_quality_assurance/project_specific/auditing-sdr-measurands.md` |
| `skills/spec-auditor_SKILL.md` | `04_audit_and_quality_assurance/generic/spec-auditor_SKILL.md` |
| `skills/document-consistency-check_SKILL.md` | `04_audit_and_quality_assurance/generic/document-consistency-check_SKILL.md` |
| `skills/sync-docs_SKILL.md` | `04_audit_and_quality_assurance/generic/sync-docs_SKILL.md` |
| `R0-REG-01_DECISION_ACCEPT_20261123.md` | `05_records/decisions/R0-REG-01_DECISION_ACCEPT_20261123.md` |
| `REGULATORY_CHANGELOG_RGC_20261123.md` | `05_records/changes/REGULATORY_CHANGELOG_RGC_20261123.md` |
| `CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md` | `05_records/evidence/CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md` |
| `E01_20261123_reconstruction_review.md` | `05_records/evidence/E01_20261123_reconstruction_review.md` |
| `formatting_issues_00_sdr_sensor_design(1).md` | `05_records/reviews/formatting_issues_00_sdr_sensor_design.md` |

Documentos no seccionados y motivo: `Workflow` (≈30 KB, una sola responsabilidad: ciclo de vida y su control), `zV` (≈31 KB, una sola responsabilidad: marco de validez), registros (cortos y atómicos), skills (deben conservarse íntegras para poder ejecutarse como procedimiento), PDFs (binarios).
