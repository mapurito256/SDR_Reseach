# Auditoría de coherencia interna — documentos de `Context_Baseline/`

**Fecha:** 2026-12-09
**Herramienta:** skill `hai-audit-docs` (modo *Internal*, *Audit only*)
**Alcance:** cada documento de `Context_Baseline/` auditado **por separado**, solo contra sí mismo. Excluidos: `skills/`, `Doc_Audits/`, `Figures/`.
**Acción:** solo auditoría. **No se editó ningún documento auditado.**

## Método y límites

- Cada documento se trata como un universo cerrado: se buscan conflictos directos, conflictos de alcance, deriva terminológica, conflictos de ciclo de vida/estado, conflictos de aceptación, señales de obsolescencia **declaradas en el propio documento**, redundancia, contenido mal ubicado y afirmaciones sin respaldo.
- **No** se compara un documento con otro ni con código o fuentes externas. Un documento coherente puede ser incorrecto; los valores normativos o técnicos no se verificaron contra la realidad.
- Las referencias a otros documentos se tratan solo como referencias: se señala cuando un término o artefacto se usa sin definirse dentro del documento (autocontención), no si el otro documento dice lo mismo.
- Una afirmación sin respaldo interno se marca como *sin respaldo* o *Needs evidence/decision*, no como falsa.
- Prioridades: **P0** daño grave / decisión errónea evidenciada · **P1** escenario, alcance o aceptación central materialmente erróneo · **P2** deriva, omisión, duplicación o terminología engañosa acotada · **P3** redacción o enlace menor · **NE/D** necesita evidencia o decisión.
- Responsable del defecto: **doc** (defecto del documento) · **interno** (conflicto entre partes del mismo documento) · **sin resolver** (requiere decisión del autor/autoridad).
- Las ubicaciones `L<n>` son números de línea del archivo `.md`; en los PDF, número de página.

## Resumen

| # | Documento | Veredicto | P0 | P1 | P2 | P3 | NE/D |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | `R0-REG-01_DECISION_ACCEPT_20261123.md` | Coherente; reparaciones menores | 0 | 0 | 2 | 2 | 0 |
| 2 | `REGULATORY_CHANGELOG_RGC_20261123.md` | Reparaciones necesarias | 0 | 0 | 3 | 3 | 0 |
| 3 | `CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md` | Coherente; reparaciones menores | 0 | 0 | 1 | 5 | 0 |
| 4 | `E01_20261123_reconstruction_review.md` | Reparaciones necesarias | 0 | 0 | 4 | 4 | 1 |
| 5 | `Admitted-Output Validity.md` | Reparaciones necesarias | 0 | 1 | 5 | 7 | 0 |
| 6 | `Prototype-development Engine.md` | Coherente; una contradicción real | 0 | 0 | 1 | 6 | 0 |
| 7 | `00_sdr_sensor_design.md` | Reparaciones necesarias | 0 | 0 | 8¹ | 12 | 0 |
| 8 | `Technical architecture and design.md` | Reparaciones necesarias (el más afectado) | 0 | 0 | 12 | 15 | 0 |
| 9 | `zz_Workflow.pdf` | Reparaciones necesarias | 0 | 0 | 3 | 7 | 0 |
| 10 | `01Predesign03-3.pdf` | Coherente en general; dos conflictos | 0 | 0 | 2 | 3 | 0 |
| | **Total** | | **0** | **1** | **41** | **64** | **1** |

¹ Uno de los P2 (L573 frente a RSL-9) es también NE/D.

Nota: los documentos 1 a 4 son registros cortos con fecha; su principal debilidad común es la autocontención (siglas y alias definidos en otros documentos). Los documentos 5 a 10 son técnicos o de proceso y concentran los conflictos de fondo.

---

## 1. `R0-REG-01_DECISION_ACCEPT_20261123.md`

**Veredicto:** coherente en su decisión central, con reparaciones menores de autocontención y precisión.
**Autoridad interna:** la sección *Operative decision* (L10–14) manda sobre la cabecera; *What is not approved* (L16–18) acota el alcance.

| Prioridad | Afirmación / ubicación | Evidencia / ubicación | Responsable | Impacto | Reparación |
|---|---|---|---|---|---|
| P2 | L7 "Referenced proposal: RGC-20261123 candidate quartet" junto a L3 "Decision: ACCEPT" | L8 y L27: solo se aprueba la *interpretación de alcance*, no el cuarteto de revisiones | interno | Leída sola, la cabecera sugiere que se aceptó el cuarteto completo | update: cabecera "Decision: ACCEPT (scope interpretation only)" o "Referenced proposal" → "Proposal from which the decided item is taken" |
| P2 | L5 "Authority: Designated project authority, by explicit instruction in this conversation" | No hay nombre, rol, identificador ni registro de la instrucción; "this conversation" no existe fuera del chat | doc | El registro de decisión no es trazable ni autocontenido | update: identificar a la autoridad (nombre/rol) y la evidencia de la instrucción (fecha, medio) |
| P3 | L20 encabezado "Controlled document consequences" | L22 habla de "working copy"; L27 dice que las revisiones no son baseline aprobado | interno | "Controlled" sugiere documentos bajo control de cambios aprobado | update: "Working-document consequences" |
| P3 | Términos sin definir: AOVM-2 (L14), MQR, MCC (L14), M-01–M-16 (L18), RSL (L18), E-01–E-05 (L18), Ctx 00 (L8), `zV`, `zX` (L24–25) | No se definen ni se enlazan dentro del registro | doc | El registro depende de otros documentos para entenderse | update: glosario breve o enlace a la fuente de cada término |

**Áreas confirmadas coherentes:** la distinción inventario regulatorio vs. salidas admitidas $\{P_c, s_c\}$ (L12) es consistente con L14 (no se admite ninguna salida nueva) y con L18 (Ctx 00 freeze OPEN). L8, L18 y L27 dicen lo mismo sobre el freeze.

---

## 2. `REGULATORY_CHANGELOG_RGC_20261123.md`

**Veredicto:** reparaciones necesarias. El documento quedó como registro histórico, pero la cabecera y varias listas no lo reflejan.
**Autoridad interna:** la nota de estado L5 (2026-12-09) es la señal más reciente y declara explícitamente que el resto describe el estado anterior a R0-REG-01.

| Prioridad | Afirmación / ubicación | Evidencia / ubicación | Responsable | Impacto | Reparación |
|---|---|---|---|---|---|
| P2 | L3 "R0-REG-01: proposed; no approval presumed" | L5: "R0-REG-01 was accepted on 23 November 2026" | interno (obsolescencia declarada) | La primera línea de estado contradice la nota que la sigue; un lector rápido se queda con el estado viejo | update: marcar L3 como "Historical status (pre-decision)" o anteponer "Superseded by L5" |
| P2 | L7–19: "Original files (unchanged)" y "Generated candidate revisions" listan exactamente los mismos cuatro nombres | Sin rutas, sufijos ni IDs de versión que distingan original y candidata | doc | Imposible saber qué archivo es cuál a partir del registro | update: identificar cada copia (ruta, sufijo o hash) |
| P2 | L21–26: cuatro revisiones nombradas "Workflow", "Design", "Validity", "Future R&D/archive" | La lista de archivos (L9–12) no contiene ningún "Future R&D/archive"; L48 usa `zV`/`zX` sin definir; el mapeo archivo ↔ revisión es implícito | interno (deriva terminológica) | No se puede determinar qué archivo recibió qué cambio (p. ej., si "Design" es `00_sdr_sensor_design.md` o `technical architecture and design.md`) | update: tabla explícita revisión ↔ archivo ↔ alias (`zV`, `zX`) |
| P3 | L41 E-05 incluye "explicit project-authority decisions, including R0-REG-01" | L5 dice que R0-REG-01 ya fue aceptado | interno (obsolescencia declarada) | E-05 aparece como completamente abierto respecto a una decisión ya tomada | update: anotar que la parte R0-REG-01 de E-05 se cerró el 23 nov 2026 (si E-05 sigue abierto por otras razones, decirlo) |
| P3 | L51 "excluded from this audit" | El documento se describe como "revision" (L1) y "record" (L5) | doc | Mezcla de denominación del propio documento | update: "excluded from this revision" |
| P3 | DI-05 (L52), Ctx 01 (L23), RSL-1/2/8 (L24) sin definir | — | doc | Autocontención | update: definir o enlazar |

**Áreas confirmadas coherentes:** las fechas de ANE 675/2026 (resolución 30 sep, publicación 1 oct, vigencia desde la publicación; L30) son consistentes entre sí. L24 ("16-row ... not 16 approved compliance measurands") y L45–47 (invariantes) son coherentes con L56 (gobernanza). L33 y L51 delimitan con honestidad lo que no se verificó.

---

## 3. `CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md`

**Veredicto:** coherente; la tabla de gates (L42–52) concuerda con cada sección E-01…E-05. Reparaciones menores de estructura y terminología.
**Autoridad interna:** la tabla *Gate assessment* resume y debe coincidir con las secciones; lo hace.

| Prioridad | Afirmación / ubicación | Evidencia / ubicación | Responsable | Impacto | Reparación |
|---|---|---|---|---|---|
| P2 | Solo E-01 tiene "Closure requires" (L15) | E-02 (L23), E-03 (L29), E-04 (L36) y E-05 (L40) listan solo lo "Not achieved", sin criterio de cierre | doc (conflicto de aceptación) | Sin predicado de cierre no hay forma de decidir cuándo E-02…E-05 pasan a CLOSED | update: añadir "Closure requires" a E-02…E-05 |
| P3 | L5 y L46 "ACCEPTED" | L40 "R0-REG-01 was approved" | interno (deriva) | Dos verbos para el mismo estado | update: usar "accepted" en todo el documento |
| P3 | L46 basis "Explicit project-authority instruction" | No cita el identificador del registro de decisión | doc | Trazabilidad | update: citar el registro de la decisión |
| P3 | L54 "Project Definition Baseline" | Aparece una sola vez; su relación con "Ctx 00" no se declara | doc (terminología) | Ambigüedad sobre si es lo mismo que Ctx 00 | update: "Ctx 00 (Project Definition Baseline)" en la primera mención |
| P3 | L8 "uploaded documents"; L56 "reviewed in this turn" | Artefactos de conversación; no se dice qué documentos se subieron | doc | El registro no es autocontenido | update: listar los documentos usados y reemplazar "this turn" por la fecha |
| P3 | RSL, M-01–M-16, PRA, DCER, R0/R1 (L13, L19, L34, L65) sin definir | — | doc | Autocontención | update: glosario o enlace |

**Áreas confirmadas coherentes:** los estados E-01…E-04 = PARTIAL/OPEN y E-05 = OPEN coinciden entre secciones y tabla. L21 (no confundir 200 kHz de integración con ancho de banda ocupado, PRA/ERP con $P_c$, autorización con ocupación) es coherente con L30. Todas las resoluciones citadas en el texto (105/2020, 675/2026, 31/2025, 773/2023, SM.1268-5) tienen localizador en L58–63.

---

## 4. `E01_20261123_reconstruction_review.md`

**Veredicto:** reparaciones necesarias. Hay dos hallazgos que aplican el método que el propio documento desaconseja, y una cifra que no cuadra.
**Autoridad interna:** las comprobaciones deterministas (L39–50) y los hallazgos (L52–64) dependen del libro `E01_20261123_amendment_evidence_register.xlsx`; la nota L13 declara que ese libro no está disponible, así que todo lo que no se reprodujo queda como contenido declarado.

| Prioridad | Afirmación / ubicación | Evidencia / ubicación | Responsable | Impacto | Reparación |
|---|---|---|---|---|---|
| P2 | L54 E01-F01 (HIGH): HJE83/HJE79 "new" en recitales pero en tabla de modificación de potencia; HJA28 "incorporation" aunque ya estaba en febrero | L56 E01-F02: "Resolution 377/581 may contain intermediate changes … do not directly compare 111 against 675 as consecutive versions"; L49: HJE83/HJE79 no se hallaron en febrero; L58/L60: las tablas operativas de 377 Arts. 1–7 y 581 no se extrajeron | interno | F01 se clasifica como conflicto HIGH comparando febrero (111) con 675 directamente, justo lo que F02 prohíbe. Si 377/581 incorporaron HJE83/HJE79 o retiraron HJA28, el "conflicto" desaparece | update: aplicar a F01 la misma salvedad de F02 (validar 377/581 antes de clasificarlo) o reclasificar como NE/D |
| P2 | L24 hoja "QA Findings", count **11** | El documento solo presenta seis hallazgos, E01-F01 a E01-F06 (L54–64) | interno | No se sabe qué son los otros cinco ni si alguno es relevante | update: listar los 11 o explicar la diferencia |
| P2 | L68 el revisor debe recibir "a full February CSV, chronological amendment patch log, final consolidated row register, and machine-generated conflict list" | L62: la línea base no se exportó ni se parseó; L79: "full national final state not assembled"; L13: el libro no está disponible | interno (ciclo de vida) | El protocolo presupone entregables que el propio documento dice que no existen | update: marcar esos artefactos como "to be produced" con responsable, o separar "entregables existentes" de "entregables pendientes" |
| P2 | "Independent" con dos sentidos: L24 "Independent cross-document/computational checks"; L13 "reproduced independently"; L7/L82 "independent human source review not performed" | — | interno (deriva terminológica) | Un lector puede creer que hubo verificación independiente en el sentido del gate | update: reservar "independent" para la revisión humana; usar "automated" o "self-check" para las comprobaciones computacionales |
| P3 | L80 "Automated transcription/count QA: PASS … and the four selected February status checks" | L44: esos cuatro registros fueron "separately looked-up" (búsqueda puntual) | interno | No queda claro si la comprobación 4 fue automatizada o manual | update: "Transcription/count QA" sin "Automated", o precisar el método |
| P3 | L20 hoja "Feb Samples", count 10 | L49: diez de los 12 indicativos de 675 se hallaron en febrero; L44–48: cuatro registros de febrero para 377 | doc | No se sabe si los cuatro de la comprobación 4 están entre los diez | update: aclarar la composición de la hoja |
| P3 | Severidades HIGH/CRITICAL en L54–64 | No se define la escala | doc | Las severidades no son comparables ni auditables | update: definir la escala |
| NE/D | L11–24 contenido del libro y L54 valores de HJA28 (103.1 MHz, 1 kW, projected) | L13: el libro no está disponible; check 5 y F01–F06 no reproducidos | sin resolver | Las cifras de la tabla y los hallazgos no se pueden verificar desde el documento | resolve: recuperar o reconstruir el libro (ya lo indica L13) |
| P3 | CTX00-FRZ-01 (L84), RSL (L86), `zV`/`zX` (L86) sin definir | — | doc | Autocontención | update: definir o enlazar |

**Áreas confirmadas coherentes:** 81 + 17 = 98 (L41–43) coincide con la hoja "377 Status" (L17); 98 − 4 = 94 (L21) es correcto; la comprobación 4 trae dos casos en cada dirección, como declara L21; las 12 entradas de 675 (L18) coinciden con L49; los 19 indicativos de 581 (L19) coinciden con L60. La secuencia de enmiendas base → 377 → 581 → 675 es la misma en L5 y L72, y la fecha de referencia (L3) coincide con L74.

---

## 5. `Admitted-Output Validity.md`

**Veredicto:** reparaciones necesarias. La lógica de la matriz AOVM-2 (clases, precedencia, pasadas, motivo principal) es coherente; los problemas están en referencias a contenido que no existe en el documento, en la propiedad de la regla de liberación y en términos con dos sentidos.
**Autoridad interna:** la Tabla 1 (AOVM-2, L152–168) y el contrato de transición (L77–144) mandan sobre las secciones genéricas de gates; L172 declara que los disparadores condensados ceden ante la definición del propio flag.

| Prioridad | Afirmación / ubicación | Evidencia / ubicación | Responsable | Impacto | Reparación |
|---|---|---|---|---|---|
| P1 | L17 "additional measurands described in this document"; L212 "the remaining parts of this document (the carrier-frequency procedure, the validation program V1–V10, commissioning, the Verification Profile, operational eligibility, evidence integrity, and the assessment states)"; L222 "All other quantities discussed below" | El documento termina en L222: no contiene ninguna de esas partes ni nada "below" | doc | El documento declara como "candidate guidance" un contenido que no está; el lector no puede saber qué se excluye ni dónde está. Parece un extracto de un documento mayor sin ajustar las referencias | update: eliminar las referencias o indicar el documento donde está ese contenido; si el extracto es intencional, declararlo en la cabecera |
| P2 | L82–88: $S_{\mathrm{meas}} = \Phi_{\mathrm{valid}}(G_{A1},\ldots,G_{A7},F_1,\ldots,F_q)$ | L150: "A7 is a separate state domain and is not an input to measurement validity" (afirmación general, no limitada a las salidas admitidas) | interno | El contrato genérico incluye A7 como entrada y otra frase lo excluye en general | update: o limitar L150 a las salidas admitidas, o quitar $G_{A7}$ de $\Phi$ y de la lista de gates de validez (L45) |
| P2 | L27 "The … release rule of the two admitted outputs are defined in `00_sdr_sensor_design`"; L25 el documento "owns … the Admitted-Output Validity Matrix that decides whether each admitted output is released" | L194–202 define la liberación ("In this document an output is *released* when…") con condiciones propias | interno (propiedad) | Dos dueños declarados para la regla de liberación; si difieren, no se sabe cuál manda | update: decir explícitamente que L194–202 reproducen la regla de `00` y ceden ante ella (como hace L172 con los disparadores), o asignar la propiedad a este documento |
| P2 | L144: "a row whose Basis is Proposal is provisional until validated" y solo `HEADROOM_LOW` lleva Basis = Proposal (L159) | L204: $\Delta_{\mathrm{img}}$ (`IMAGE_SUSPECT`, DI-02) y $V_{\min}$ (`VACANT_SET_INSUFFICIENT`, DI-05) son valores *propuestos*; L206: $W_{\mathrm{DC}}$ (`DC_GUARD`, DI-01) no tiene valor propuesto | interno | Tres filas dependen de números no validados pero no se marcan como provisionales; la columna Basis subestima lo que está abierto | update: marcar esas filas (p. ej., "`00` … + DI-02 open") o ampliar la regla de L144 a filas con umbrales abiertos |
| P2 | L202 disposición `SUPPRESSED` "meaning that the power value is withheld and/or that the occupancy state is released as `Uncertain`" | L196: la ocupación $s_c$ se libera "in every record"; L198 "The occupancy state $s_c$ is always released" | interno (terminología) | Una salida "SUPPRESSED" que a la vez está "released" es contradictoria a primera lectura | update: renombrar la disposición de ocupación (p. ej., `RELEASED_UNCERTAIN`) o aclarar que `SUPPRESSED` se refiere al valor determinado, no al registro |
| P2 | "AOVM-2" con dos sentidos: revisión de la matriz (L168 "revision AOVM-2", L21 "AOVM-2 classes") y procedimiento de inyección de fallos (L144 "fault-injection procedure … (AOVM-2)", L200 "AOVM-2 injections") | — | interno (deriva) | Ambigüedad entre el artefacto y su método de verificación | update: p. ej., "AOVM-2" para la matriz y "AOVM-2 fault-injection verification" para el procedimiento |
| P3 | L27 "their validity framework is the Admitted-Output Validity Matrix of `zV`" | L148: "This subsection is the controlled validity matrix" — el documento se refiere a sí mismo con un alias no declarado | doc | El lector no sabe que `zV` es este documento | update: declarar el alias en la cabecera o usar el nombre del documento |
| P3 | L198 "every record is screening evidence by the Authoritative Project Boundary (`00_sdr_sensor_design`)" | L3–13: el propio documento tiene una sección "Authoritative Project Boundary — Current Scope" | interno | No queda claro si el límite pertenece a este documento o a `00` | update: citar la sección propia o declarar que es copia de la de `00` |
| P3 | L37 Gate A3: plantilla válida "for the frequency, gain state, and reference plane" | L162 `TEMPLATE_INVALID`: "for the capture's sample rate, FFT grid, window, and gain state" | interno | Condiciones de validez de la plantilla distintas en el gate y en el flag | update: alinear el texto del gate con el flag (L172 ya da precedencia al flag) |
| P3 | L35 Gate A2 incluye "corrupted acquisition" | La tabla no tiene flag para adquisición corrupta (sí para overflow, frames, clipping, headroom) | interno | Condición del gate sin flag que la materialice | update: mapear "corrupted acquisition" a un flag o retirarla del gate para las salidas admitidas |
| P3 | L37 "required" para la plantilla de ruido | L162: para potencia, `TEMPLATE_INVALID` es solo Q (la potencia se sigue liberando) | interno | "Required" sugiere invalidez que la tabla no aplica a la potencia | update: "required for occupancy; qualifying for power" |
| P3 | "Requirements Baseline" (L7, L17, L216) y "Project Definition Baseline" (L11, L13) | No se declara la relación entre ambos | doc (terminología) | Autocontención | update: una frase que relacione ambos baselines |
| P3 | Gates A5 y A6 (L41–43) | L150: no aplican a las salidas admitidas, que son las únicas del alcance actual (L17) | doc (contenido mal ubicado) | Definiciones sin uso en el alcance vigente | move: a la parte candidata, o marcarlas "candidate pipeline only" |

**Áreas confirmadas coherentes:** la precedencia `INVALID > NOT_EVALUABLE > QUALIFIED > VALID` es idéntica en L61–71 y L120–127 y se aplica igual en L132–138. Las 13 filas de la tabla coinciden con la regla de pasadas (filas 1–10 = pass 1; 11–12 = pass 2; fila 13 = none) de L178–184. El mapeo gate → flag de L150 coincide con los productores de la tabla. El ejemplo de L202 (ocupación `INVALID` por `IMAGE_SUSPECT` con potencia `QUALIFIED`) coincide con la fila L165. `HEADROOM_LOW`/DI-12 es consistente en L144, L159, L204 y L208.

---

## 6. `Prototype-development Engine.md`

**Veredicto:** coherente en su estructura de ciclo de vida; una contradicción real sobre la regla de invalidación y deriva terminológica menor.
**Autoridad interna:** el propio documento declara (L3) que es copia derivada de `zz_Workflow.pdf` y que el PDF gobierna; aquí solo se audita la coherencia del `.md` consigo mismo (el PDF se audita en la sección 9).

| Prioridad | Afirmación / ubicación | Evidencia / ubicación | Responsable | Impacto | Reparación |
|---|---|---|---|---|---|
| P2 | L47: tras un retorno por R0/R1, "every Ctx 02 or Ctx 03 artifact that depends on the item **shall be marked invalid and shall satisfy its readiness conditions again**"; lo mismo para prototipos y evidencia | L87: un artefacto invalidado queda inválido "until it is re-established … **or** the human reviewer, who is not the author of the correction, confirms that it is unaffected" | interno | L47 no admite la excepción de confirmación por revisor que L87 sí admite; según qué sección se lea, el retrabajo es obligatorio u opcional | update: añadir a L47 "subject to the confirmation rule for connectors R0–R3" o remitir a L87 |
| P3 | L125–131: "shall contain: 1. …; **and** 2. …; 3. …" | El "and" tras el ítem 1 indica que la lista tenía dos ítems y se le añadió un tercero | doc | Redacción; puede leerse como lista cerrada en el ítem 2 | update: quitar el "and" tras 1 y ponerlo antes de 3 |
| P3 | L123 "This paragraph replaces the earlier all-measurands output obligation …" | El texto anterior no está en el documento; es historial de cambios dentro de texto normativo | doc (contenido mal ubicado) | El lector no puede saber qué obligación se reemplazó | move: a un registro de cambios o nota al pie |
| P3 | L83 Figura 3 "closing with a formal post-verification review step" | L149 pie de la Figura 3: "closing with critical reflection on the verified prototype" | interno (deriva) | Dos nombres para el mismo paso final | update: un solo nombre |
| P3 | Nombres de la cadena de artefactos: L16–26 (6 eslabones: … Prototype → Measured Verification); L155–163 (5 ítems: "Prototype and recorded verification evidence"); L175 Tabla 1 "Prototype Verification Evidence"; L20 "Architecture and Design" vs L159 "Architecture and Design Baseline" | — | interno (deriva) | Cadena con distinto número de eslabones y nombres según la sección | update: unificar nombres y explicar que "Prototype" y "Measured Verification" se agrupan en el artefacto 5 |
| P3 | L63 "an item may remain open only if its responsible stage is verification" | L7 y L59: las etapas responsables son Ctx 00–03; "verification" no está definida como etapa | doc | Valor de "responsible stage" fuera del conjunto definido | update: "responsible stage is the build-and-verification phase (Figure 3)" |
| P3 | Alias y siglas sin definir: `Workflow` (L3), `zV` (L117), RSL (L137, sin "(RSL)" en L127), E-01–E-05 y M-01–M-16 (L137), AOVM-2 / MQR / MCC (L123), $P_d/P_{fa}$ (L183) | — | doc | Autocontención | update: definir en la primera mención |

**Áreas confirmadas coherentes:** las reglas de diferimiento (L41–47), del registro (L59–65) y de build readiness (L69–81) son coherentes entre sí: lo que va por R0/R1 no se "reroutea" (L61) y Ctx 03 solo deja abiertos ítems de verificación (L63, L79). La excepción de proporcionalidad para la lista regulatoria (L133) está declarada de forma explícita frente al chequeo proporcional de L141. R0-REG-01 se describe igual en L51, L123 y L137 (aprueba la interpretación de dos salidas; Ctx 00 sigue OPEN). $\mathcal{O}_{\mathrm{adm}}=\{P_c,s_c\}$ es consistente en L117 y L121.

---

## 7. `00_sdr_sensor_design.md`

**Veredicto:** reparaciones necesarias, pero el núcleo técnico es sólido. Las definiciones de $P_c$, $s_c$, del detector, de la regla de liberación, del paquete de salida, del registro de diferidos y de la verificación de AOVM-2 son coherentes entre sí, y los cálculos internos que se comprobaron cuadran. Los defectos están en la regla de inclusión de la lista regulatoria, en el ejemplo de plan de capturas, en una colisión de símbolos y en una etapa de cierre imposible.
**Autoridad interna:** el glosario (L18–47) fija la regla "un término, una grafía, un sitio de definición"; las fórmulas de Phase 2 se declaran definiciones únicas (L501, L524, L573); el registro de diferidos (L761–783) es el destino de todo valor "proposed/provisional" (L763).

| Prioridad | Afirmación / ubicación | Evidencia / ubicación | Responsable | Impacto | Reparación |
|---|---|---|---|---|---|
| P2 | L84: la RSL "names every instrument that **sets a limit, tolerance, or measurement method** … or that governs how a measured value is expressed or relied on"; IEC 62106, IEEE 802.22 y la documentación HackRF quedan fuera "so they are not entries" por no cumplir ese criterio | RSL-3 (L110 "sets no limit"), RSL-6 (L137 "None: planning reference; no limit … is used"), RSL-7 (L146 "None in Colombia"), RSL-8 (L155 contexto de atribución) y RSL-2 (L101 "listed by a recorded choice") tampoco lo cumplen y sí son entradas | interno | La regla de inclusión se aplica de forma desigual: excluye referencias técnicas e incluye otras que no fijan nada | update: ampliar el criterio de L84 (p. ej., "o que enmarca/contextualiza una entrada") o mover RSL-3/6/7/8 a una lista de referencias de contexto |
| P2 | L72: "Every instrument used by the project is recorded in the Regulatory Source List below" | L72 mismo párrafo: ITU-R BS.412, SM.1268, documentación HackRF, IEC 62106 e IEEE 802.22 son fuentes usadas; L84 excluye tres de ellas de la RSL | interno | Afirmación absoluta contradicha dos líneas después | update: "Every regulatory instrument used…" |
| P2 | L433 y Tabla 1.8 (L425): el arreglo 93/103 MHz "remains a permitted reference implementation only if it also satisfies the capture-plan rules" | L439: "The 93/103 MHz example … cannot be met" | interno (obsolescencia demostrada en el propio documento) | El documento conserva como ejemplo permitido un arreglo que él mismo demuestra imposible | update: sustituir el ejemplo de L425/L433 por el de 95/101 MHz, o decir "not permitted (see capture-plan rules)" |
| P2 | L439: "two captures with LOs at 95 and 101 MHz and a usable span of at least 8 MHz on each side of the LO serve every channel; **a third capture or shifted centres are then required**" | La primera mitad afirma que dos capturas bastan; la segunda exige una tercera | interno | Instrucción contradictoria sobre el plan de capturas, que es requisito de FRQ-001 | update: la frase final probablemente quiso decir "otherwise (usable span below 8 MHz), a third capture…"; corregir la conexión lógica |
| P2 | L182 RSL-11 rige "how the expanded uncertainty $U_c$ and its coverage factor are expressed" | L268–271: $U_c$ es la **fracción de exploraciones Uncertain**; la incertidumbre de potencia es $U_{P,c}$ (L333) | interno (colisión de símbolos) | El mismo símbolo nombra dos magnitudes distintas, en un documento cuyo glosario exige una sola grafía por término | update: en RSL-11 usar $U_{P,c}$ (o $U_{\text{cal}}$) |
| P2 | Tabla 1.11 DI-05 ($V_{\min}$): Stage **Ctx 02**; cierre "after the site check of **Phase 5** on the intended sites" | L763: los ítems de Ctx 02 se cierran o reencaminan antes del gate Ctx 02→03; L682–686: Phase 5 es la validación de campo, posterior a la construcción | interno (ciclo de vida) | La condición de cierre solo puede cumplirse después del gate en el que el ítem debe estar cerrado | update: o cambiar la condición a un chequeo de sitio previo al build (p. ej., inventario de asignaciones de los sitios previstos), o cambiar la etapa y justificar el reencaminamiento |
| P2 | Tabla 1.5: M-09 "candidate 3.31/**5.1.12**"; M-03/M-04 "5.1.3"; M-08 "5.1.8"; M-11 "5.2.3"; M-12 "5.2.4–5.2.5"; M-13 "3.53/5.2.6" | RSL-1 "Clauses used" (L91) no incluye 5.1.3, 5.1.12, 5.2.3, 5.2.4–5.2.5 ni 3.53; Tabla 1.4 (L280) asigna la intensidad de campo a "3.31 and **5.1.8.1**" | interno | Dos asignaciones de numeral para la misma magnitud, y la Tabla 1.5 cita numerales que la RSL, declarada "the only source-list owner" (L289), no registra | update: añadir los numerales candidatos a RSL-1 como "candidate, not read" o alinear M-09 con la Tabla 1.4 |
| P2 / NE-D | L573: el Manual de ANE "defines" un rango de 8–12 dB y "also identifies FM/BC 88 MHz–108 MHz as requiring band-specific background-noise treatment" | L165 RSL-9: "Read from published text: **No**: cited as quoted …; not read in this review" | interno (afirmación sin respaldo) | La única base declarada de OCC-002 describe con detalle el contenido de una fuente que el propio documento dice no haber leído | resolve: leer la fuente (E-04) o redactar L573 en condicional ("as quoted in …") hasta que RSL-9 se lea |
| P3 | L30 y L84: cada entrada de la RSL tiene **seis** campos | L80 (Version Rule) exige **siete** atributos (autoridad, identificador, versión, **fecha de vigencia**, numerales, magnitud, si se leyó) | interno | "Effective date" no tiene campo propio en las entradas | update: añadir el campo o fusionarlo explícitamente con "Edition or date applied" en L80 |
| P3 | L47 "H6 D5\*" para `Workflow` | L43 Tabla 1.2: "D5\*" | interno | Dos identificadores de revisión para el mismo documento | update: unificar |
| P3 | L20: "Each term below has one spelling and **one definition site**" | L28: $C_{\text{cal}}$ "Defined in `00`, Phase 0 **and** Phase 2"; L813–833: segunda lista de terminología dentro del mismo documento (redefine p. ej. "Served channel", ya definido en L437) | interno | La regla del glosario no se cumple dentro del propio documento | update: fusionar la lista *Terminology* con el glosario y dar un solo sitio a $C_{\text{cal}}$ |
| P3 | Símbolo $k$ usado como índice de bin (L484, L506–521: $S_j(k)$, $T_j(k)$) y como multiplicador del umbral (L537 $k\hat\sigma_j$, DI-04) | Mismo bloque de ecuaciones | interno (colisión de símbolos) | Lectura ambigua de las ecuaciones del detector | update: renombrar el multiplicador (p. ej., $\kappa$) |
| P3 | Tabla 1.10 PWR-001 → "DI-08 to DI-11, DI-15" | Tabla 1.11: DI-10 y DI-11 gobiernan "Output package", no PWR-001 | interno | Mapeo verificación ↔ diferidos impreciso | update: alinear la columna "Governs" o el rango de la Tabla 1.10 |
| P3 | Tabla 1.5: M-06 "Outside **receiver capability** boundary", M-07 "Outside **current system** boundary" | Tabla 1.4 (L280–281): ambos "Outside the system boundary" | interno (deriva) | Tres nombres para una sola disposición | update: usar "outside the system boundary" |
| P3 | L672 "Channel silent" usa $T_{\text{on-air}}$ y ">90% duty cycle"; L678 "declared margin" | Sin valor ni entrada en el registro de diferidos (L763 exige registrar todo valor sin fijar) | doc | Alerta sin parámetros | update: dar valor o crear un DI |
| P3 | L698 "licensed stations" | L350 y L101: se distingue asignación, estado proyectado y autorización; "licensed" no se define | interno (terminología) | Reintroduce la confusión que L350 advierte | update: "assigned stations" (o definir "licensed") |
| P3 | L792 "log drift trend in `health`" | Tabla 1.9 (L644): el esquema `health` no tiene ningún campo de frecuencia/deriva | interno | Mitigación sin campo donde registrarse | update: añadir el campo o cambiar la mitigación |
| P3 | Tabla 1.7 MAP-001 "±5 kHz **at 100 MHz**" | L617: el procedimiento lo verifica en ≥5 canales, incluidos el más bajo y el más alto de la banda | interno | El objetivo dice una frecuencia y la verificación cubre la banda | update: "±5 kHz across FRQ-001" |
| P3 | L182 RSL-11 rige "the OCC-001 reporting" | L614: OCC-001 se reporta con intervalos de Clopper–Pearson, no con incertidumbre expandida GUM | interno | Atribución de norma imprecisa | update: limitar RSL-11 a PWR-001 / $U_{P,c}$ |
| P3 | L789 "periodic periodic verification"; L47 "CGBS" y L776 "D2-OI-1" sin definir | — | doc | Redacción / autocontención | update |

**Áreas confirmadas coherentes (comprobadas):** el presupuesto de almacenamiento (L722): 25 campos = 8 numéricos + 2 booleanos + 15 cadenas; R = 546 B (474 B sin los campos de límite); 103 × 546 B × 17 280 ≈ 0,97 GB/día (0,84 GB sin límites); 7 días ≈ 6,8 GB, todo correcto. Las cifras de Clopper–Pearson (L614: 19/20 → límite inferior ≈ 75 %; L744: 20/20 y 14/20 se solapan) también son correctas. Los cinco estados de comparación de potencia y los cuatro de ocupación coinciden con la Tabla 1.6. Las 15 entradas DI de la Tabla 1.11 cubren todos los valores marcados como proposed/provisional en el cuerpo (Δ_img, V_min, Δ_det, ε_C, 6 dB, ±3 dB, MAP-001, forma de $U_{P,c}$); la excepción es la alerta de L672. Las condiciones de liberación Free (L559, L569, L735) coinciden. El documento revela él mismo las brechas de la RSL (L188: resoluciones de 2025 y 406/2026). Todas las anclas internas (`#signal-processing-chain`, `#risk-register`, `#writer-service`, `#deployment`, `#requirement-verification-procedures`, `#hackrf-one-hardware-characterization`) existen, y las fuentes de figuras (`../info_sdr_pipeline_zn/Figures/End2End.tex`, `Phase1.tex`) están en el repositorio.

---

## 8. `Technical architecture and design.md`

**Veredicto:** reparaciones necesarias. Es el documento con más defectos internos. Las ecuaciones que se comprobaron son correctas, y las cláusulas que delimitan el alcance (L3–11) son claras. Los problemas son estructurales: el mismo procedimiento está descrito dos veces con reglas distintas, la Etapa 6 está separada de las demás por tres partes del documento, hay referencias cruzadas que apuntan a la sección equivocada, y el marco futuro (Parte III) se contradice a sí mismo sobre cuándo existe la clase Conditional Compliance-Grade.
**Autoridad interna:** la *Scope fence* (L5) y la cláusula de propiedad (L3) mandan sobre todo el documento: nada de lo que dice obliga a las salidas admitidas. L7 (UNV-1/UNV-2) declara que toda descripción del *notebook* es una especificación de lo que *debe* hacer, no una descripción verificada.

| Prioridad | Afirmación / ubicación | Evidencia / ubicación | Responsable | Impacto | Reparación |
|---|---|---|---|---|---|
| P2 | Procedimiento de frecuencia portadora descrito dos veces: L176–754 (Parte II, "Reference Processing Sequence") y L1983–2562 + L3432–3626 ("Reference Carrier-Frequency Estimation Procedure"), con reglas distintas: (a) L224 "Absolute power calibration is not required solely to estimate carrier center frequency" y L419 "spectral amplitudes may remain in relative units", frente a L2170/L2200/L2216, donde la Etapa 3 "computes the calibrated wideband PSD" y $C_{\text{cal}}$ "shall be obtained from a valid calibration record"; (b) L363 línea base por percentil **sin** corrección, frente a L2156: "The provisional baseline **shall be divided by $c_K(p)$**… Without this correction, noise-only bins … are masked as occupied" | — | interno (duplicación con conflicto) | Según la descripción que se siga, la calibración de amplitud es opcional u obligatoria, y la línea base se corrige o no (sin corrección, según L2156, el propio método marca ruido como ocupado) | merge: una sola descripción del procedimiento; resolver (a) y (b) de forma explícita |
| P2 | L602: "No implementation-default estimator order shall be used when a validated estimator-selection contract is absent … no estimator shall be selected" | L2507–2513: orden fijo del *notebook* (peak → centroid → edge); L2491 usa la misma cascada; L7 (UNV-1) dice que esas descripciones especifican "what it shall do" | interno | El documento prohíbe un orden por defecto y a la vez especifica uno | update: que L2507–2513 diga que ese orden es el contenido propuesto de $\mathcal{S}_{\text{est}}$ y no aplica sin contrato validado |
| P2 | 9 referencias cruzadas a "Section 'Measurement Capability, Platform Limitations, and Suitability'" apuntan a contenido que está en otra sección: reglas de fusión de arreglo (L2840, L3048) y procedimiento de coordinación de arreglo (L2948, L3022), que están en *Array-Level Coordination* (L3326); destino de la lógica de decisión (L2962, L2964), que está en *Compliance Decision Logic and Uncertainty Handling* (L2966); escalamiento (L3021), que está en *Policy Override and Escalation* (L3036); procedimiento de presupuesto de incertidumbre (L3592, L3612), que está en *Uncertainty Budget and Reporting* (L3628) | Las otras 7 referencias al mismo título (L59, L2734, L2790–2796, L2850) sí apuntan a contenido de esa sección | doc (enlaces rotos) | El lector llega a una sección que no contiene lo prometido; parece un error al convertir referencias LaTeX | update: corregir los 9 destinos |
| P2 | Parte III: L2578 Conditional Compliance-Grade = "the required qualification **has not yet been completed or certified**"; L2632: los registros con calificación inválida pasan a "Conditional Compliance-Grade or Screening-Grade"; Tabla 2 (L2781, L2784) asigna la clase CCG **de base** a ancho de banda ocupado y ocupación | L2810: "Conditional Compliance-Grade shall **never be entered without a current valid MCC**"; L2744/L2814: "the absence … of the applicable MCC shall place the affected measurand in **Screening-Grade**"; L3290 exige MCC solo si se llegó a Compliance-Grade "through the Conditional path", mientras L2742 lo exige siempre | interno | El marco futuro no permite decidir cuándo una magnitud es CCG: la definición dice "sin certificar" y la máquina de estados exige un certificado | resolve: elegir una semántica (CCG como techo de base sin MCC, o como estado de ejecución con MCC) y alinear L2578, L2632, L2744, L2810 y L3290 |
| P2 | L2774: para las magnitudes Screening-Grade, los ítems de la Tabla 2 "are mandatory qualifications that must be satisfied before the measurand output is used **for any monitoring purpose**" | La potencia recibida calibrada es Screening-Grade en la Tabla 2 (L2779) y es salida admitida; L5: "No parameter set here changes the value, the validity state, or the release of an admitted output"; L2779 remite a `zV` | interno | Leída literalmente, L2774 condiciona el uso actual de $P_c$ a requisitos del marco futuro | update: añadir "under the optional future framework" a L2774 |
| P2 | L2784 (Tabla 2, ocupación): "the **Stage 4 default margin of 8 dB** shall not be used for compliance reporting…"; L3424: "The detection margin $\Delta_\text{det}$ shall be established by the validated occupancy procedure" (en contexto de "current occupancy screening") | L2244–2250: el $\Delta_\text{det}$ de la Etapa 4 es solo del procedimiento candidato, y el del detector admitido "is stated only in `00_sdr_sensor_design`; this document does not restate it"; L3170 lo repite | interno | Mezcla el margen del procedimiento candidato con el del detector admitido de ocupación, justo lo que L5 y L2244 prohíben | update: en L2784 y L3424 nombrar el parámetro candidato y remitir el detector admitido a su dueño |
| P2 | "Frequency deviation" / "deviation" para la desviación de la portadora respecto de la frecuencia asignada: L192 "the corresponding frequency deviation is $\Delta f_c$", L626, L2527 | L3222: $\Delta f_c$ = "Carrier frequency error"; L3200 y L3227: "peak deviation" $\Delta f_{\max}$ = desviación de modulación FM | interno (colisión terminológica) | En FM, "frequency deviation" es la desviación de modulación; usar el término para el error de portadora confunde dos magnitudes del catálogo | update: "frequency offset" o "carrier-frequency error" en L192, L626, L2527 |
| P2 | Etapa 6 del procedimiento (L3432–3626) | Las etapas 1–5 están en L1983–2562; entre ambas quedan las Partes III, IV y V; la Etapa 6 aparece dentro de "Measurement Capability, Platform Limitations, and Suitability" | doc (contenido mal ubicado) | El procedimiento no se puede leer de forma continua | move: llevar la Etapa 6 a continuación de la Etapa 5 |
| P2 | L3328: el material de arreglo es "candidate material and bind nothing" | L3332: "Array-level screening aggregation **shall** use only nodes whose residual mismatch remains within predefined acceptance limits"; L3334, L3338, L3340 imponen "shall" a la agregación de *screening* actual | interno | Material declarado no vinculante redactado como requisito para el alcance vigente | update: marcar L3330–3340 como candidatas ("would", o "under a future aggregation rule") |
| P2 | L53: pipeline "Implemented … to enable **automated regulatory assessment**" | L144: "explicit boundaries between automated technical processing and subsequent authorized regulatory action"; L1337 "shall not independently establish formal regulatory compliance"; L7: la implementación de referencia no está verificada (UNV-1) | interno | El pie de figura afirma implementación y evaluación regulatoria automática, en contra del límite que el propio documento declara | update: "Candidate … pipeline … supporting personnel review" |
| P2 | L1089–1095: estados de validación de procedimiento (`VALIDATED`, `CONDITIONALLY_VALIDATED`, `NOT_VALIDATED`, `VALIDATION_INCOMPLETE`) | Un procedimiento con un criterio no satisfecho y otro no probado cumple a la vez `NOT_VALIDATED` y `VALIDATION_INCOMPLETE`; no hay orden de precedencia (a diferencia de los estados de nodo, L1257, y de verificación, L1814); L1981 dice que solo nodo y verificación tienen regla | doc (conflicto de ciclo de vida) | Asignación de estado ambigua | update: añadir orden de precedencia |
| P2 | L1257: `DEGRADED` exige "the affected capability is declared by the active monitoring profile"; si no lo está, "`OPERATIONAL`: otherwise" | — | doc | Un nodo con una condición `MEASUREMENT_BLOCKING` activa sobre una capacidad no declarada queda `OPERATIONAL` | update: definir el estado para ese caso (p. ej., `DEGRADED` por defecto o `OUT_OF_SERVICE`) |
| P3 | L2156: la frase "A time percentile also cannot remove a continuously transmitting FM station, … `00_sdr_sensor_design`." está **repetida literalmente** dos veces seguidas | — | doc | Error de edición | remove: una de las dos |
| P3 | Estados de decisión formal: L2688 canon `COMPLIANT`, `NON_COMPLIANT`, `UNCERTAIN`, `UNABLE_TO_CONCLUDE` | L2913, L2980, L2999: `NON-COMPLIANT` (guion); L2918, L3018, L3021, L3042: `UNRESOLVED`, que no está en el canon | interno (deriva) | Grafías y estados fuera del conjunto canónico | update |
| P3 | L3108 y L3324: "the Uncertainty Budget Contract and Compliance Decision Logic Contract **defined below**" | Están **arriba**, en la Parte III (L2634, L2668) | doc | Referencia de posición obsoleta | update: "defined in Part III" |
| P3 | L2772: "An optional future MCC template … is provided in “”." | Referencia vacía; la plantilla está en el Anexo A (L3054) | doc (enlace roto) | — | update: "Annex A" |
| P3 | L2794 y L2796: notas "**d**" y "**e**" de la Tabla 2 | La tabla solo invoca las notas a, b y c | doc | Notas huérfanas | update: vincularlas o eliminarlas |
| P3 | L2790: la sección destino contiene "the full GPSDO requirement" | L3426: "a GPSDO is not a system-level requirement for the present occupancy/power baseline" | interno | La remisión promete un requisito que el destino niega para el alcance vigente | update: "the conditional GPSDO rule" |
| P3 | L62: ±2 kHz a 100 MHz "**exceeds** carrier-frequency compliance tolerance" | L2891: la tolerancia de referencia es 2000 Hz; ±2 kHz la **iguala** | interno | Redacción imprecisa | update: "reaches or exceeds" o "leaves no margin" |
| P3 | L59: rechazo de imagen ideal "0 dB mirror rejection (ideal)" | L59 práctico "<−40 dBc"; el rechazo ideal es infinito, no 0 dB | doc | Valor ideal invertido | update: "∞ (ideal)" |
| P3 | Símbolos: $k$ como índice de bin (L386 y ss.) y como factor de cobertura (L1070, L3726); $\varepsilon_\text{ref}$ (L621) frente a $\varepsilon_\text{cal}$ (L2522); $f_\text{assigned}$ (L629) frente a $f_\text{target}$ (L2530) para la misma diferencia; $B_\text{occ}$ (L3225) frente a $B_{99}$ (L2338); $f_\text{left}/f_\text{right}$ (L528) frente a $f[k_s]/f[k_e]$ (L463) | — | interno (deriva) | Lectura ambigua de las ecuaciones | update: unificar notación |
| P3 | L3558 `HEADROOM_LOW` "when $H_\text{ADC}<6$ dB" | L2064: definición "if $H_\text{ADC}<6$ dB **and** $\neg$`ADC_CLIP`" | interno | Definición incompleta en la segunda mención | update |
| P3 | L3574: "the reason field shall list the **independently suppressive flags** in the order … `LOW_SNR`" | L3554: `LOW_SNR` es "diagnostic; not a release criterion" | interno | `LOW_SNR` aparece como "suppressive" y como diagnóstico | update: "the flags, in the order…" |
| P3 | Ejemplo resuelto (L3833–3847): $k=2$ con repetibilidad de bloques Tipo A | L2491: 4 bloques por defecto (ν = 3); L3729: con ν_eff finito, $k$ se toma de la t de Student al 95,45 %; L3646 recomienda n ≥ 10 | interno | El ejemplo no aplica la regla de cobertura del propio documento | update: declarar ν supuesto (o n ≥ 10) en el ejemplo |
| P3 | Estructura: encabezado de nivel 1 L176 dentro de la Parte II y L3406 dentro de la Parte V; viñetas de etapas del pipeline repartidas entre L148–174 (Parte II) y L3132–3158 (Parte IV); encabezado "### 99% Occupied-Bandwidth Estimation" (L2290) inserto a mitad de la Etapa 4, que continúa en L2351 | — | doc | Navegación difícil | move: reorganizar (encaja con la reconstrucción del procedimiento) |
| P3 | L1 título "… FM Broadcast **Compliance Assessment**"; L17 "compliance monitoring system" | L5, L27: documento de soporte, *screening*, que no obliga a nada | interno | El título contradice el rol declarado | update: título alineado con "screening and compliance-assessment support" |
| P3 | Sin definir o sin referencia: "Measurement Processing Engine" (L180), $P_\text{excess}$ y $\mathcal{R}$ (L541), AFP usado (L3340) antes de definirse (L3346), ISO 14253-1 (L2992) ausente de las referencias (L3849–3853), figura de arquitectura comentada (L37, declarado) | — | doc | Autocontención | update |

**Áreas confirmadas coherentes (comprobadas):** la interpolación parabólica ($\delta=\tfrac12(p_{-1}-p_{+1})/d$, L506 y L2450) es correcta. $c_K(p)$ para K = 16, p = 0,1 da 0,1649 → −7,8 dB, y la cifra poblacional −ln(0,9) = 0,105 → −9,8 dB (L2156) también es correcta. La normalización de densidad $-10\log_{10}(f_s N_\text{noise})$ con ventana de RMS unitario (L2236) es consistente con L2191. En el ejemplo resuelto, $u_c$ ≈ 550 Hz y $U$ ≈ 1100 Hz, y la separación de bin de 244 Hz para 2 MHz / 8192, son correctas. Las fórmulas GUM (L3641–3729) también lo son. La regla de decisión de L1657–1677 particiona sin huecos; `GB-01` (L2694–2724) y la *Conservative Guard-Band Rule* (L2992–3006) coinciden. Las anclas `#compliance-decision-logic-and-uncertainty-handling`, `#fm-measurement-catalogue-and-traceability-requirements` y `#combined-and-expanded-uncertainty` existen. Las salvedades sobre el *notebook* (UNV-1) y sobre fuentes externas no leídas (UNV-2, L3194, L3412) se declaran de forma consistente.

---

## 9. `zz_Workflow.pdf`

**Veredicto:** reparaciones necesarias. El texto del PDF coincide en contenido con su copia Markdown (sección 6), así que hereda sus hallazgos de texto. Tiene además defectos propios de maquetación y de coherencia entre las figuras y el texto.
**Autoridad interna:** el texto normativo (pp. 1–5, 8–10) define artefactos y reglas; las figuras (pp. 4, 6, 7) los ilustran y su pie (p. 4) dice que remiten a "the full output names".
*Ubicaciones por número de página del PDF (10 páginas). Texto extraído con `pdftotext` y verificado visualmente en las pp. 1 y 6.*

| Prioridad | Afirmación / ubicación | Evidencia / ubicación | Responsable | Impacto | Reparación |
|---|---|---|---|---|---|
| P2 | p. 1, "Engineering lifecycle backbone. The engine **shall preserve** the following development chain: Project Definition → … → Prototype → Meas" | La línea se corta en el margen derecho: el último eslabón ("Measured Verification") no se imprime (verificado en la página renderizada) | doc (maquetación) | La cadena que el documento obliga a preservar aparece incompleta en la fuente canónica | update: partir la ecuación en dos líneas o reducirla |
| P2 | Nombres de las salidas de las etapas en el texto: Ctx 02 → "Architecture and Design Baseline" (p. 8), Ctx 03 → "Build and Verification Specification" (pp. 1, 3: "Connector A carries the Ctx 03 Build and Verification Specification") | Fig. 2 (p. 6): Ctx 02 → "Selected Architecture + Implementation Plan"; Ctx 03 se llama "Executable Implementation Contract" y su salida "Executable Prototype Build Package", que es también lo que transporta el conector A (pp. 6–7); Fig. 1 (p. 4) "Build Package", y su pie dice "see Figures 2–3 for the full output names" | interno (texto ↔ figuras) | Los nombres "completos" a los que remite el pie no coinciden con los artefactos definidos en el texto; no se sabe si son el mismo artefacto | update: rotular las figuras con los nombres del texto, o declarar la equivalencia |
| P2 | p. 2: tras un retorno por R0/R1, los artefactos dependientes "shall be marked invalid and shall satisfy its readiness conditions again" | p. 3: permanecen inválidos "until … re-established … **or** the human reviewer, who is not the author of the correction, confirms that it is unaffected" | interno | Igual que en la sección 6: una regla de invalidación sin excepción y otra con excepción | update: remitir la regla de la p. 2 a la de la p. 3 |
| P3 | p. 3 "closing with a formal post-verification review step" | Fig. 3 (p. 7): caja "Critical Reflection"; pie "closing with critical reflection" | interno (deriva) | — | update: un solo nombre |
| P3 | p. 4: lista "shall contain: 1. …; and 2. …; 3. …" | — | doc | Igual que en la sección 6 | update |
| P3 | p. 4: "This paragraph replaces the earlier all-measurands output obligation" | Historial de cambios dentro de texto normativo; el texto reemplazado no está | doc | — | move: a un registro de cambios |
| P3 | Cadena de artefactos: p. 1 (6 eslabones), p. 8 lista (5) y Tabla 1 ("Prototype Verification Evidence") | — | interno (deriva) | — | update |
| P3 | p. 2: "an item may remain open only if its responsible stage is verification" | Las etapas definidas son Ctx 00–03 (p. 1) | doc | — | update |
| P3 | pp. 3 y 5: "00 sdr sensor design" | Se perdieron los guiones bajos del nombre del documento al componer (los demás nombres conservan su forma) | doc (maquetación) | El nombre del documento citado no coincide con el identificador real | update: escapar los `_` en LaTeX |
| P3 | Alias y siglas sin definir: `zV` (p. 3), RSL (p. 5), E-01–E-05, M-01–M-16 (p. 5), AOVM-2, MQR, MCC (p. 4), $P_d/P_{fa}$ (p. 9); el documento no lleva identificador de revisión ni fecha | — | doc | Autocontención; un documento canónico sin revisión no se puede citar con precisión | update |

**Áreas confirmadas coherentes:** las mismas que en la sección 6 (reglas de diferimiento, registro y build readiness; excepción explícita de proporcionalidad para la RSL; descripción uniforme de R0-REG-01). Además, las rutas de defecto de la Fig. 3 (R0 → Ctx 00 problema/alcance, R1 requisito, R2 diseño, R3 implementación) coinciden con el texto de la p. 3, y la Fig. 2 dibuja solo los gates Ctx 01→02 y Ctx 02→03, como declara el texto (p. 1).

---

## 10. `01Predesign03-3.pdf`

**Veredicto:** coherente en general; dos conflictos reales (alimentación y cobertura del LNA) y defectos menores de maquetación e identificación.
**Autoridad interna:** las tablas de especificación (Tablas 1–9) y la sección de diseño de potencia (p. 8) mandan sobre las notas de diseño.
*Ubicaciones por número de página del PDF (13 páginas).*

| Prioridad | Afirmación / ubicación | Evidencia / ubicación | Responsable | Impacto | Reparación |
|---|---|---|---|---|---|
| P2 | p. 8: "A **5 V/5 A USB-C supply** or a properly rated PoE+ power path is recommended **for the complete node**" | p. 8, Tabla 8: potencia **pico** total 26,5 W, mientras 5 V × 5 A = 25 W; p. 8: envolvente recomendada 25–30 W; p. 9: "The supply should be sized **above the estimated peak load**"; p. 3 (Tabla 2) y p. 4: la fuente de 5 V/5 A es para la Pi, y "system-level power should be budgeted separately" | interno | La fuente recomendada para el nodo completo queda por debajo del pico que el propio documento estima, contradiciendo su regla de dimensionamiento | update: recomendar una fuente ≥ 30 W para el nodo (o separar la alimentación de la Pi y la del front-end) |
| P2 | p. 1 (tabla de propiedades): rango objetivo **70 MHz–6 GHz**; Fig. 1 coloca el LNA ZX60-33LN-S+ en la ruta común | p. 5, Tabla 5: ZX60-33LN-S+ cubre **0,5–4 GHz**; el LNA opcional AGLNA035082 cubre 3–4 GHz | interno (omisión) | No hay LNA para 70–500 MHz (incluida la banda FM de 88–108 MHz) ni para 4–6 GHz, y el documento no lo declara | update: declarar la brecha en la Tabla 5 / Tabla 10 o añadir un LNA para VHF y para 4–6 GHz |
| P3 | p. 5, Tabla 4, fila 4,0–6,0 GHz: "…bands below 6 GH"; p. 6, Tabla 6, fila 10 MHz: "verify SDR lock and res…" | Texto cortado en el margen derecho (verificado en la página 6 renderizada) | doc (maquetación) | Se pierde parte del requisito de validación de la referencia de 10 MHz | update: ajustar el ancho de columna |
| P3 | p. 12: "A GPSDO is **optional** for basic indoor spectral surveys and occupancy monitoring" | pp. 5–6: "In the proposed laboratory prototype, the GPSDO provides a stable 10 MHz reference…"; el GPSDO figura en la Fig. 1, en la Tabla 8 y en el BOM (Tabla 9) | interno | No queda claro si el prototipo de laboratorio incluye el GPSDO o no | update: decir "included in the reference configuration; optional for basic surveys" |
| P3 | Documento sin fecha, revisión, autor ni estado (solo el nombre de archivo "03-3" sugiere una versión) | — | doc | No se puede citar ni controlar la revisión | update: bloque de control del documento |

**Áreas confirmadas coherentes (comprobadas):** la Tabla 8 suma bien (típico 7 + 2 + 0,5 + 0,1 + 0,1 + 1 + 0,5 + 1 = 12,2 W; pico 15 + 3 + 0,8 + 0,2 + 0,5 + 2 + 2 + 3 = 26,5 W), y también la Tabla 9 (núcleo 300 + 80 + 5 = 385 USD; total 1 030 USD, coherente con el "~$1,000" de la p. 1). Las antenas (70–700 MHz y 0,7–6 GHz) y el banco de preselectores (p. 5) cubren sin huecos el rango objetivo. La recomendación de 10–15 Msps es la misma en las pp. 2, 3, 4 y 11, y la limitación ">6 GHz" (Tabla 10) es coherente con el rango declarado. La conclusión ("laboratory-grade … rather than … compliance-grade", p. 13) coincide con la Tabla 10.

---

## Orden de reparación sugerido

1. **`Admitted-Output Validity.md`, P1:** resolver las referencias a contenido inexistente (L17, L212, L222). Hoy el documento declara como "candidate guidance" partes que no contiene.
2. **Conflictos que cambian una decisión técnica:** el plan de capturas 93/103 y 95/101 MHz y la etapa de cierre de DI-05 en `00_sdr_sensor_design.md`; la doble descripción del procedimiento de portadora y el orden de estimadores en `Technical architecture and design.md`; la regla de invalidación R0/R1 (Workflow `.md` y PDF); la alimentación del nodo en `01Predesign03-3.pdf`.
3. **Propiedad y autoridad:** el dueño de la regla de liberación (`Admitted-Output Validity.md`), la regla de inclusión de la RSL (`00`) y la semántica de Conditional Compliance-Grade (Parte III de `Technical architecture…`).
4. **Enlaces y referencias:** las 9 referencias cruzadas mal dirigidas y la referencia vacía de `Technical architecture…`; la cabecera obsoleta de `REGULATORY_CHANGELOG…`.
5. **Deriva terminológica y de símbolos** ($U_c$, $k$, "deviation", "independent", AOVM-2, `SUPPRESSED`) y, al final, los P3 de redacción y maquetación.

## Decisiones sin resolver (requieren autor o autoridad)

- `E01_20261123_reconstruction_review.md`: recuperar o reconstruir el libro `.xlsx`; sin él, la tabla de hojas y E01-F01…F06 no se pueden verificar.
- `00_sdr_sensor_design.md` L573 / RSL-9: leer el Manual de ANE antes de mantener la descripción de su contenido como base única de OCC-002.
- `Technical architecture and design.md`, Parte III: elegir la semántica de Conditional Compliance-Grade (techo de base sin MCC o estado con MCC).
- `R0-REG-01_DECISION_ACCEPT_20261123.md`: identificar a la autoridad de proyecto y la evidencia de su instrucción.

## Cambios realizados

Ninguno en los documentos auditados (modo *audit only*). El único archivo creado es este informe.
