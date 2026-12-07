---
name: gnuradio-mcp
description: OBLIGATORIA para cualquier operación con GNU Radio, flowgraphs (.grc), I/Q, SDR o la HackRF. Define qué servidor MCP usar para cada operación (gr_design, sdr_gateway, radiowiki), qué está prohibido y cómo comprobar que todo pasó por MCP.
---

# GNU Radio y SDR solo a través de MCP

En este entorno **toda** interacción con GNU Radio y con el hardware SDR se hace con las
herramientas MCP. No hay excepciones por comodidad ni por velocidad.

## Qué servidor usar

| Necesito… | Servidor | Herramientas |
|---|---|---|
| Saber si GNU Radio responde | `gr_design` | `gr_status` |
| Encontrar bloques y sus parámetros | `gr_design` | `search_blocks`, `get_block_info` |
| Crear / editar / validar un flowgraph | `gr_design` | `create_flowgraph`, `export_spec`, `import_grc`, `set_block_params`, `validate_flowgraph`, `inspect_flowgraph`, `list_flowgraphs` |
| Ejecutar una simulación | `gr_design` | `run_flowgraph` (acotado), `start_flowgraph` / `flowgraph_status` / `stop_flowgraph` |
| Medir una señal | `gr_design` | `iq_summary`, `fm_metrics`, `plot_signal` |
| Canal virtual (RadioEmulator) | `gr_design` | `emulate_link` |
| Decidir Gate 1 / Gate 3 | `gr_design` | `verification_gate` |
| Ver dispositivos SDR | `sdr_gateway` | `list_devices` |
| Capturar del aire / del lazo conducido | `sdr_gateway` | `rx_capture` |
| Transmitir | `sdr_gateway` | `policy_show` → `request_tx` → (el humano aprueba) → `transmit` → `tx_status` / `stop_tx` / `emergency_stop` |
| Conocimiento de dominio | `radiowiki` | `search_wiki`, `get_chunk`, `list_sources` |

## Prohibido (un hook lo bloquea y lo registra)

- Ejecutar `grcc`, `gnuradio-companion`, `hackrf_*`, `osmocom_*`, `uhd_*`, `SoapySDRUtil`, `rtl_*` desde Bash.
- Ejecutar scripts `.py` que importen `gnuradio`, `osmosdr` o `SoapySDR`, o `python -c` con esos imports.
- Escribir a mano archivos `.grc`: se crean con `create_flowgraph` (o se importan con `import_grc`).
- Ejecutar el script de aprobación de TX o tocar `radiomaster_gr/runtime/approvals/`,
  `radiomaster_gr/config/tx_policy.yaml` o los logs de auditoría: son del humano.
- Reintentar un `request_tx` rechazado cambiando números para esquivar la política.

Si una herramienta MCP no alcanza para la tarea, **detente y reporta la brecha** (qué faltó y
para qué). No la resuelvas por fuera del MCP: las brechas son el insumo para ampliar el servidor.

## Reglas prácticas

1. Empieza con `gr_status`. Si falla, el MCP no está conectado: repórtalo y no sigas.
2. Antes de usar un bloque nuevo, llama `get_block_info`. Casi todos necesitan `type` (complex/float…).
3. Toda simulación debe ser finita: pon un `blocks_head` antes del `blocks_file_sink`.
4. Los nombres de archivo relativos van a `radiomaster_gr/workspace/iq` (I/Q) y a
   `workspace/flowgraphs` (.grc).
5. Cada resultado trae `audit_id`. Cítalos en los informes como evidencia.
6. Los flowgraphs con bloques de hardware (osmosdr/soapy/uhd/iio/rtlsdr) se pueden crear, validar
   y compilar en `gr_design` (entrega al humano para GNU Radio Companion), pero **no se ejecutan**
   ahí: el Modulator produce un `.cf32` y el Operator lo transmite con `sdr_gateway`.
7. Plantilla probada: `radiomaster_gr/examples/fm_stereo_tone_spec.json` (FM estéreo, piloto 9 %).

## Verificación final (siempre)

Al terminar cualquier tarea que tocó GNU Radio, ejecuta

```
radiomaster_gr/scripts/verify_mcp_usage.py --since <hora de inicio, YYYY-MM-DDTHH:MM>
```

y reporta el `VERDICT`. `FAIL` significa que hay artefactos sin procedencia MCP: identifica cuáles y por qué.
