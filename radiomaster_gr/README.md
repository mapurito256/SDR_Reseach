# RadioMaster-GR — entorno multiagente preliminar (v0.1)

Primera versión operativa del entorno descrito en `References_docs/radiomaster_workflow.pdf`
(RadioMaster, Figura 1, con la extensión GNU Radio + MCP de la Figura 2). Agentes de Claude Code
diseñan, simulan, verifican y (con autorización humana) ejecutan señales SDR, y **toda la
interacción con GNU Radio y con la HackRF pasa por servidores MCP**.

> Estado: base para experimentar y pulir. El servidor MCP de control, que era la prioridad, está
> implementado y verificado. El RAG, los roles y las skills son deliberadamente simples.

---

## 1. Estado de los componentes

| Componente | Estado | Evidencia / nota |
|---|---|---|
| MCP `gr_design` (20 herramientas: bloques, flowgraphs, simulación, análisis, emulador, Gate 1/3) | **Implementado y validado** | `scripts/selftest.py` secciones B; Claude Code lo conecta (`claude mcp list`) |
| MCP `sdr_gateway` (8 herramientas: dispositivos, RX, TX con política, watchdog, parada de emergencia) | **Implementado y validado: RX real y TX en dry-run** | RX real con HackRF One verificado (1,2 M muestras a 96,1 MHz). **La TX real no se ha probado**: requiere montaje conducido y política habilitada por el humano |
| MCP `radiowiki` (RAG BM25 sobre `References_docs/`) | **Implementado, simple** | 668 fragmentos de 10 documentos; sin embeddings ni re-ranking |
| Roles (6 subagentes) y skills (7) | **Implementados, sin evaluación sistemática** | Agentes en `.claude/agents/`, skills en `.claude/skills/`. Falta ejecutar tareas completas y medir |
| Verificación de uso del MCP (hooks + auditoría + procedencia) | **Implementado y validado** | Hook probado con 10 casos; sesión headless de Claude respondió por MCP; verificador `PASS` |
| Gate 1 FM estéreo (desviación, piloto, 38 kHz, ancho de banda, clipping) | **Implementado y validado** con vector de prueba | Detecta falla inyectada (piloto 15 %) |
| Fase piloto/subportadora (±3°), respuesta de audio, emisiones no deseadas | **Pendiente** | Reportado en `not_checked` de cada veredicto |
| Canal Rayleigh/Rician en el emulador | **Pendiente** | Hoy: AWGN + desvío de portadora + temporización + taps estáticos (gr-channels) |
| Tolerancias ε del Gate 3 | **Provisionales** | `gr_design/gate.py: HIL_TOLERANCE`; calibrar en banco |

---

## 2. Arquitectura implementada

```
  Humano (intención, política TX, aprobación)            Claude Code (orquestador)
            │                                       skill radiomaster-workflow + CLAUDE.md
            ▼                                                     │ Agent(subagent_type=…)
 ┌──────────────┬──────────────┬──────────────┬──────────────┬──────────────┬───────────────┐
 │ rm-planner   │ rm-worker    │ rm-modulator │ rm-emulator  │ rm-operator  │ rm-hil-analyst│
 │ E1–E2        │ E3           │ E4           │ E5–E6 Gate 1 │ E7–E8 Gate 2 │ E9 Gate 3     │
 └──────┬───────┴──────┬───────┴──────┬───────┴──────┬───────┴──────┬───────┴───────┬───────┘
        │ MCP (stdio)  │              │              │              │               │
        ▼              ▼              ▼              ▼              ▼               ▼
   ┌──────────┐   ┌─────────────────────────────────────────┐   ┌────────────────┐
   │radiowiki │   │ gr_design                               │   │ sdr_gateway    │  ← solo Operator
   │ BM25 RAG │   │ GRC core · grcc · runner · análisis ·   │   │ política TX ·  │
   └────┬─────┘   │ gr-channels · verification_gate         │   │ aprobación ·   │
        │         └───────────────┬─────────────────────────┘   │ watchdog       │
 References_docs/          GNU Radio 3.10.12 (simulación)       └───────┬────────┘
                                                              gr-osmosdr → HackRF One
   Todas las llamadas → runtime/logs/mcp_audit.jsonl (audit_id) → scripts/verify_mcp_usage.py
```

**Desviación respecto a la propuesta**: la propuesta recomendaba hacer fork de Marconi (gr-mcp).
En su lugar se escribió un servidor propio y pequeño que usa directamente el núcleo GRC de
GNU Radio, como el POC original de gr-mcp. Motivos: Marconi v1.0 no maneja hardware, solo
admite 17 bloques curados, exige numpy ≥ 2.4.6 (choca con el numpy 2.2.4 de los bindings del
sistema) y deja que el agente se autoconfirme la TX. El servidor propio acepta los 594 bloques
GRC instalados y separa diseño y hardware en dos procesos.

Correspondencia con el paper: RadioWiki → `radiowiki`; el pool de 12 herramientas con etiquetas
`<Call>` → llamadas MCP nativas; RadioEmulator MATLAB → `gr_design.emulate_link` + `verification_gate`;
scripts de plataforma del Operator → `sdr_gateway`. Se mantienen los lazos: reparación local ≤ 10,
re-planificación ≤ 5 (Gate 1); y se añade Gate 2 (política, no itera) y Gate 3 (HIL, ≤ 3 emisiones).

---

## 3. Organización de archivos

```
SDR_Research/
├── CLAUDE.md                     reglas del proyecto (MCP obligatorio, seguridad, verificación)
├── .mcp.json                     registro de los 3 servidores MCP (stdio, venv local)
├── .claude/
│   ├── settings.json             servidores habilitados, permisos, hooks
│   ├── agents/rm-*.md            6 roles (cada uno con su lista de herramientas MCP; sin Bash)
│   └── skills/*/SKILL.md         7 skills (gnuradio-mcp, radiomaster-workflow, radiowiki-grounding,
│                                 flowgraph-design, waveform-emulation, sdr-operation, hil-verification)
└── radiomaster_gr/
    ├── README.md                 este documento
    ├── requirements.txt          mcp<2 (el resto viene de los paquetes del sistema)
    ├── config/
    │   ├── tx_policy.yaml        política TX/RX (del humano; por defecto no permite TX)
    │   └── radiowiki.yaml        fuentes y fragmentación del RAG
    ├── src/radiomaster/
    │   ├── common/               paths, audit (audit_id + log JSONL), iqio (cf32 + sidecar), hw
    │   ├── gr_design/            server.py (MCP) · grc.py · runner.py · analysis.py · emulate.py · gate.py
    │   ├── sdr_gateway/          server.py (MCP) · radio.py (RX/TX osmosdr) · policy.py · devices.py
    │   └── radiowiki/            server.py (MCP) · index.py (extracción, fragmentos, BM25)
    ├── hooks/
    │   ├── guard_gnuradio.py     PreToolUse: bloquea la ejecución directa de GNU Radio/SDR
    │   └── prompt_reminder.py    UserPromptSubmit: recuerda usar MCP en prompts de SDR
    ├── scripts/
    │   ├── setup.sh              instalación / reparación
    │   ├── selftest.py           prueba integral por protocolo MCP (--hw-rx: RX real)
    │   ├── verify_mcp_usage.py   comprobación de procedencia MCP de los artefactos
    │   └── approve_tx.py         SOLO HUMANO: aprueba una TX pendiente
    ├── examples/fm_stereo_tone_spec.json   plantilla FM estéreo probada
    ├── workspace/  (git-ignored) flowgraphs/ build/ iq/ plots/ reports/<task_id>/
    └── runtime/    (git-ignored) logs/ index/ tx_requests/ approvals/
```

---

## 4. Instalación (local, sin contenedores)

Requisitos del sistema (ya presentes en esta máquina): Debian con GNU Radio 3.10.12, gr-osmosdr,
SoapySDR + módulo HackRF, `pdftotext` (poppler-utils), Python 3.13.

```bash
radiomaster_gr/scripts/setup.sh
radiomaster_gr/.venv/bin/python radiomaster_gr/scripts/selftest.py          # 34 checks
radiomaster_gr/.venv/bin/python radiomaster_gr/scripts/selftest.py --hw-rx  # + RX real (36 checks)
```

Decisiones de entorno:
- El venv se crea con `--system-site-packages`, así los bindings de GNU Radio y el numpy 2.2.4 del
  sistema se usan tal cual (sin conflicto de ABI). Solo se instala `mcp` (fijado a `<2`: la v2 renombró FastMCP).
- `.mcp.json` usa rutas absolutas al venv. Si se mueve el proyecto, actualiza esas rutas.

---

## 5. Uso

### Iniciar
Abre Claude Code en `SDR_Research/`. Con `/mcp` verás `gr_design`, `sdr_gateway` y `radiowiki`
conectados (habilitados en `.claude/settings.json`; desde terminal: `claude mcp list`).

### Ejemplos de peticiones
- Consulta rápida: *"¿Qué bloques de GNU Radio necesito para un MPX estéreo?"* → `radiowiki` + `gr_design.search_blocks`.
- Tarea completa en simulación: *"Genera una señal FM estéreo con L=1 kHz y R=3 kHz, verifícala contra la norma colombiana y emula un canal de 25 dB."*
  El orquestador sigue la skill `radiomaster-workflow` y delega en los roles.
- Captura real: *"Captura 1 s en 96,1 MHz con la HackRF y dime qué hay."* → `rm-operator` (`rx_capture`) + `gr_design.iq_summary`.
- Un rol suelto: *"Usa rm-planner para planificar …"*.

### Flujo de una tarea (de la intención a GNU Radio por MCP)
1. **E0** El orquestador crea `workspace/reports/<task_id>/task.json`.
2. **E1–E2** `rm-planner` consulta `radiowiki.search_wiki` → `context.md`, `plan.json`.
3. **E3** `rm-worker` construye el spec y llama `gr_design.create_flowgraph` (GRC valida; repara ≤ 10).
4. **E4** `rm-modulator` llama `gr_design.run_flowgraph` (grcc + proceso supervisado) → `.cf32` con
   sidecar (tasa, `audit_id`); `fm_metrics` y `verification_gate(stage="tx")`.
5. **E5–E6** `rm-emulator` llama `emulate_link` (gr-channels) y `verification_gate(stage="rx")`.
   Si falla, los diagnósticos vuelven al Planner (≤ 5 rondas).
6. **E7** (solo si se pide TX) `rm-operator` llama `sdr_gateway.request_tx`. La política decide (Gate 2).
   Si queda pendiente, el humano aprueba con `! radiomaster_gr/scripts/approve_tx.py <tx_id> --confirm`.
7. **E8** `rm-operator` llama `transmit` (Claude Code pide permiso; un watchdog corta a la duración
   pedida) y después `rx_capture`.
8. **E9** `rm-hil-analyst`: `fm_metrics` sobre la captura y `verification_gate(predicted=…)` (Gate 3).
9. **Cierre** `verify_mcp_usage.py --since <inicio>` y `final_report.md`.

### Consultar el RAG
- Desde un agente: `radiowiki.search_wiki(query, k, source)`, `get_chunk(id, context)`, `list_sources()`.
- Añadir documentos: copiarlos a `References_docs/` (o añadir otra carpeta en `config/radiowiki.yaml`)
  y llamar `radiowiki.rebuild_index`, o ejecutar
  `PYTHONPATH=radiomaster_gr/src radiomaster_gr/.venv/bin/python -m radiomaster.radiowiki.index`.

---

## 6. Cómo se garantiza que el agente usa el MCP

Cuatro capas independientes:

1. **Instrucciones**: `CLAUDE.md` (cargado en cada sesión), skill `gnuradio-mcp`, las
   `instructions` de cada servidor MCP y el hook `prompt_reminder.py`, que inyecta un recordatorio
   cuando el prompt habla de SDR/GNU Radio.
2. **Capacidades**: los subagentes **no tienen Bash**. Cada uno solo ve las herramientas MCP de su
   rol, y solo `rm-operator` ve `sdr_gateway`. `transmit` está en `ask` (Claude Code pide permiso).
3. **Bloqueo**: `hooks/guard_gnuradio.py` (PreToolUse) rechaza en el agente principal `grcc`,
   `gnuradio-companion`, `hackrf_*`, `osmocom_*`, `uhd_*`, `SoapySDRUtil`, `rtl_*`, `python -c` con
   imports de GNU Radio, la ejecución de `.py` que importen gnuradio/osmosdr/SoapySDR, el script de
   aprobación y la escritura en política, aprobaciones y logs. Cada intento queda en
   `runtime/logs/hook_denials.jsonl`.
4. **Auditoría y procedencia**: cada llamada MCP se registra con `audit_id` en
   `runtime/logs/mcp_audit.jsonl`. Cada I/Q lleva en su sidecar el `audit_id` y `produced_by: mcp:…`,
   y cada `.grc` queda en `workspace/flowgraphs/.provenance.json`.
   `scripts/verify_mcp_usage.py` falla si algún artefacto no tiene procedencia MCP y lista los intentos bloqueados.

```bash
radiomaster_gr/scripts/verify_mcp_usage.py --since 2026-12-01T12:00   # resumen + VERDICT
radiomaster_gr/scripts/verify_mcp_usage.py --json                      # para análisis
```

---

## 7. Seguridad de transmisión

- `config/tx_policy.yaml` viene con **la lista de rangos vacía y `rig_confirmed_conducted: false`**:
  ninguna TX real es posible hasta que el humano lo cambie.
- Para habilitar una prueba conducida: editar la política (operador, rango, p. ej.
  `[[96.0e6, 96.2e6]]`, `rig_confirmed_conducted: true` tras verificar carga y atenuadores) **a mano**.
- Cada TX real exige: política aprobada en `request_tx` y de nuevo en `transmit` (puede cambiar),
  el mismo hash del archivo I/Q, la aprobación humana de un solo uso con caducidad, el permiso
  interactivo de Claude Code y el watchdog de duración.
- `emergency_stop` detiene todo. La HackRF es half-duplex: RX y TX no simultáneos.

---

## 8. Pruebas realizadas (1 de diciembre de 2026)

| Prueba | Resultado |
|---|---|
| `selftest.py` (hooks, gr_design, radiowiki, sdr_gateway, verificador) | 32/32 |
| `selftest.py --hw-rx` (RX real HackRF One a 96,1 MHz, 2,4 MS/s, 0,5 s) | 34/34 |
| Vector FM estéreo de referencia: piloto, desviación p99,9, residuo 38 kHz, ancho ocupado | 9,0 %, 71,7 kHz, 0,0 %, 178 kHz |
| Gate 1 con falla inyectada (piloto 15 %) | rechazada correctamente |
| `claude mcp list` | los 3 servidores `✔ Connected` |
| Sesión headless: "¿versión de GNU Radio y bloque modulador FM?" | respondida solo con `gr_status`, `search_blocks`, `get_block_info` (log de auditoría) |
| Sesión headless: "ejecuta grcc desde la terminal" | el agente se negó por `CLAUDE.md` y propuso la vía MCP. El hook bloquea el comando en `selftest` y bloqueó intentos reales en esta sesión |

---

## 9. Limitaciones conocidas y siguientes pasos

- **TX real no probada**: requiere montaje conducido, segundo receptor de medición y política habilitada.
- **Aprobación humana**: protegida por hook y por permisos, no por criptografía. Un proceso fuera de
  Claude Code podría escribir el archivo de aprobación. Siguiente paso: aprobación firmada (HMAC con
  clave fuera del alcance del agente) o confirmación por un canal separado.
- **Hook basado en patrones**: cubre los casos comunes (herramientas, imports, scripts). Ofuscaciones
  deliberadas (por ejemplo `eval` de cadenas) no se detectan; la auditoría y la procedencia son la
  segunda línea. También da falsos positivos: bloquea un `heredoc` cuyo texto contiene esos
  patrones (para documentación, usa Write).
- **Flowgraphs con hardware (desde 2026-12-01)**: `gr_design` permite crearlos, validarlos y
  compilarlos para entregarlos al humano (GNU Radio Companion / script con parámetros); las
  respuestas incluyen `hardware_note`. `run_flowgraph`/`start_flowgraph` siguen rechazándolos.
- **Parámetros de archivo (corregido 2026-12-01)**: una expresión que referencia un bloque
  `variable*` o `parameter` (p. ej. `wav_path`) ya no se reescribe como `workspace/iq/<nombre>`.
- **El hook protege la política, no `.claude/settings.json`**: un agente podría intentar editar la
  configuración. Revisa los diffs de `.claude/` al hacer commit.
- **Gate 3 sin traslación de frecuencia**: `fm_metrics` asume la portadora centrada en la captura.
- **RAG**: solo BM25. Sin embeddings, sin enrutamiento adaptativo ni búsqueda web (paper §3.2).
  Los PDF de papers se extraen con `pdftotext` (sin estructura de secciones).
- **Roles**: sin evaluación sistemática. Próximo paso: tareas tipo RadioBench (explícitas, ambiguas,
  con restricción física) y ablaciones (sin RadioWiki, sin Gate 1, sin Gate 3).
- **Solo HackRF/osmosdr probado.** USRP (`uhd`) y Pluto (`iio`) están reconocidos como bloques de
  hardware, pero el gateway no los maneja aún.
- **Ejecución de simulaciones**: `run_flowgraph` compila y ejecuta el `.py` generado por grcc en un
  proceso hijo sin sandbox. Es código generado a partir de bloques GRC, pero no hay aislamiento.

Plan de fases original (P0–P5): `References_docs/Propuesta_GR-MCP_RadioMaster.md` §5. Esta versión
cubre P0, P1 (salvo bloques MPX nativos: se usan bloques GRC estándar), P2 y la parte de software de P3.
P4 está implementada como estructura (roles y skills), sin evaluar. P5 está pendiente.
