# SDR_Research — RadioMaster-GR

Investigación sobre agentes de IA para sistemas SDR. El entorno multiagente preliminar
**RadioMaster-GR** vive en `radiomaster_gr/` (documentación: `radiomaster_gr/README.md`).
Arquitectura de referencia: `References_docs/radiomaster_workflow.pdf` (Figura 2).

## Regla principal: GNU Radio y SDR solo a través de MCP

- Toda operación con GNU Radio (bloques, flowgraphs `.grc`, simulación, análisis de I/Q) se hace
  con el servidor MCP **`gr_design`**.
- Toda operación con hardware SDR (HackRF: descubrir, capturar, transmitir) se hace con el
  servidor MCP **`sdr_gateway`**, y solo desde el rol `rm-operator`.
- El conocimiento de dominio (especificación FM, UIT-R, papers) se consulta con **`radiowiki`**.
- **Prohibido** desde Bash: `grcc`, `gnuradio-companion`, `hackrf_*`, `osmocom_*`, `uhd_*`,
  `SoapySDRUtil`, scripts o `python -c` que importen `gnuradio`/`osmosdr`/`SoapySDR`. Un hook
  (`radiomaster_gr/hooks/guard_gnuradio.py`) lo bloquea y lo registra.
- Si el MCP no permite algo, detente y reporta la brecha; no lo hagas por fuera.
- Detalle operativo: `.claude/skills/gnuradio-mcp/SKILL.md`.

## Tareas completas

Para generar, simular, verificar o transmitir una señal, sigue
`.claude/skills/radiomaster-workflow/SKILL.md` y delega en los subagentes `rm-planner`,
`rm-worker`, `rm-modulator`, `rm-emulator`, `rm-operator` y `rm-hil-analyst`.
Por defecto, las tareas son **solo simulación**.

## Seguridad de transmisión

- `radiomaster_gr/config/tx_policy.yaml` y la aprobación de TX son del humano. Por defecto no se
  autoriza ninguna TX. Nunca edites la política ni ejecutes el script de aprobación.
- Montaje conducido (carga de 50 Ω / atenuadores). La emisión radiada requiere autorización.

## Verificación

Al terminar cualquier tarea con GNU Radio: `radiomaster_gr/scripts/verify_mcp_usage.py --since <inicio>`
y reporta el `VERDICT`. Prueba de todo el entorno:
`radiomaster_gr/.venv/bin/python radiomaster_gr/scripts/selftest.py [--hw-rx]`.

## Idioma

El usuario escribe en español; responde en español.
