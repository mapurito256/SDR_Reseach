---
name: radiomaster-workflow
description: Orquesta una tarea completa de RadioMaster-GR (intención → RAG → plan → diseño → modulación → emulación y Gate 1 → despliegue con Gate 2 → captura y Gate 3 → informe) delegando en los subagentes rm-planner, rm-worker, rm-modulator, rm-emulator, rm-operator y rm-hil-analyst. Usar cuando se pida generar, simular, verificar o transmitir una señal de radio.
---

# Flujo RadioMaster-GR (orquestador)

Eres el orquestador. No diseñas ni mides tú mismo: delegas cada etapa en su subagente (herramienta
Agent con `subagent_type`) y pasas entre ellos **rutas a artefactos**, no datos crudos.
Referencia: `References_docs/radiomaster_workflow.pdf` (Figura 1 original, Figura 2 extendida).
Lee también `.claude/skills/gnuradio-mcp/SKILL.md`.

## Carpeta de la tarea

Crea `radiomaster_gr/workspace/reports/<task_id>/` (task_id = `AAAAMMDD-HHMM-<slug>`) y anota la
hora de inicio. Cada rol escribe ahí su artefacto:

| Etapa | Rol | Artefacto |
|---|---|---|
| E0 Intake | orquestador | `task.json` (intención, restricciones, criterio de éxito, ¿hay TX?) |
| E1–E2 RAG + plan | `rm-planner` | `context.md` (Constraint / Parameter / Example / Evidence), `plan.json` |
| E3 Diseño | `rm-worker` | `design.json` (spec, nombre del .grc, validación, audit_ids) |
| E4 Modulación | `rm-modulator` | `waveform.json` (archivo .cf32, tasa, métricas TX, Gate 1 en stage=tx) |
| E5–E6 Emulación + Gate 1 | `rm-emulator` | `emulation_report.json` (canal, métricas RX, veredicto, diagnósticos) |
| E7 Pre-vuelo + Gate 2 | `rm-operator` | `deploy_manifest.json` (tx_id, parámetros RF, estado de aprobación) |
| E8 Emisión + captura | `rm-operator` | `hil_capture.json` (capturas RX con audit_id) |
| E9 Gate 3 | `rm-hil-analyst` | `hil_report.json` (métricas RF vs. predichas, veredicto) |
| Cierre | orquestador | `final_report.md` |

## Secuencia y lazos

1. **E0.** Precisa la intención. Si es ambigua en algo que cambia el resultado (frecuencia,
   protocolo, si se transmite o solo se simula), pregunta. Por defecto: **solo simulación**.
2. **E1–E2 → rm-planner.** Recibe `task.json` y devuelve el plan con evidencia de RadioWiki.
3. **E3 → rm-worker.** Construye y valida el flowgraph. Reparación local ≤ 10 intentos.
4. **E4 → rm-modulator.** Genera el I/Q de TX y aplica Gate 1 en `stage="tx"`.
5. **E5–E6 → rm-emulator.** Canal virtual y Gate 1 en `stage="rx"`.
   Si falla, los diagnósticos vuelven a **rm-planner** (re-plan) y se repite E2–E6. **Máximo 5 rondas.**
6. **Si la tarea es solo simulación, salta al cierre.**
7. **E7 → rm-operator.** `policy_show`, `request_tx`. Si la política rechaza: **fin**; informa
   las violaciones al humano (Gate 2 no itera). Si queda `pending_approval`: muestra al humano
   el comando de aprobación (`human_action`) que devolvió el gateway y **espera** a que confirme
   que lo ejecutó.
8. **E8 → rm-operator.** `transmit` (Claude Code pedirá además permiso al humano), captura de
   medición (`rx_capture`), `tx_status`. La HackRF es half-duplex: sin un segundo receptor no hay
   captura simultánea a la emisión; regístralo como limitación.
9. **E9 → rm-hil-analyst.** Gate 3 con `predicted` = métricas del emulador. Si falla, los
   diagnósticos van a rm-planner. **Máximo 3 emisiones.**
10. **Cierre.** Ejecuta `radiomaster_gr/scripts/verify_mcp_usage.py --since <inicio>` y escribe
    `final_report.md`: resultado, veredicto de cada compuerta, rondas usadas, artefactos,
    audit_ids clave, veredicto de verificación MCP y limitaciones.

## Reglas del orquestador

- Al delegar, entrega a cada subagente la ruta de la carpeta de la tarea, los artefactos de
  entrada y qué debe devolver. Los subagentes no ven esta conversación.
- No ejecutes tú las herramientas de hardware: solo `rm-operator`.
- Nunca apruebes una TX ni edites la política: eso le corresponde al humano.
