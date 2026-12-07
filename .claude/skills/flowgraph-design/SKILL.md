---
name: flowgraph-design
description: Diseñar, validar y reparar flowgraphs de GNU Radio mediante el MCP gr_design (formato del spec JSON, búsqueda de bloques, tipos de puerto, reparación local con validación). Usar en las etapas Worker (E3) y Modulator (E4).
---

# Diseño de flowgraphs con gr_design

## Formato del spec (`create_flowgraph`)

```json
{
  "name": "identificador_python",
  "variables": {"samp_rate": 480000},
  "blocks": [
    {"name": "src", "id": "analog_sig_source_x",
     "params": {"type": "float", "samp_rate": "samp_rate", "waveform": "analog.GR_SIN_WAVE", "freq": 1000, "amp": 1.0}},
    {"name": "head", "id": "blocks_head", "params": {"type": "float", "num_items": "int(samp_rate*2)"}},
    {"name": "sink", "id": "blocks_file_sink", "params": {"type": "float", "file": "tono.f32"}}
  ],
  "connections": ["src:0 -> head:0", "head:0 -> sink:0"]
}
```

- Los valores son **expresiones GRC** (pueden usar variables y `int()`, operadores, etc.).
- `options` por defecto: `no_gui` + `run`. No uses bloques `qtgui_*`: la ejecución es headless.
- Parámetros de archivo: basta un nombre (`"tono.f32"`); se resuelve en `workspace/iq`. Una ruta
  absoluta se respeta. Una expresión que use una `variable` o un bloque `parameter`
  (p. ej. `"wav_path"` o `"out_dir + '/x.cf32'"`) se deja tal cual, sin reescribirla.
- Bloques `parameter` (`{"name": "dur_s", "id": "parameter", "params": {"type": "eng_float", "value": 0}}`)
  generan opciones de línea de comandos (`--dur-s`) en el `.py` compilado.
- Plantilla completa y probada: `radiomaster_gr/examples/fm_stereo_tone_spec.json`.
  Para partir de un `.grc` existente: `import_grc` + `export_spec`, editar y volver a crear.

## Procedimiento

1. Para cada función del plan: `search_blocks("palabras")` → `get_block_info(id)`.
   Fíjate en `params[].options` (enums válidos) y en el `dtype` de los puertos.
2. Escribe el spec y llama `create_flowgraph`. Lee `valid` y `errors`.
3. **Reparación local (≤ 10 intentos)**: corrige exactamente lo que dice cada error
   (tipo de puerto incompatible, parámetro obligatorio vacío, puerto inexistente) y vuelve a crear.
   Registra cada intento en `design.json`. Al décimo fallo, detente y devuelve los errores.
4. Con `valid: true`, `run_flowgraph(name, timeout_s)`: `status: ok` y `outputs` con `sidecar: true`.
5. Si la salida no corre a `samp_rate` (por ejemplo tras un resampler), pasa `sample_rate` a
   `run_flowgraph` para que el sidecar quede bien.

## Errores frecuentes

- `type` incoherente entre bloques conectados (float → complex) → `blocks_float_to_complex` o
  el `type` correcto en ambos extremos.
- Olvidar `blocks_head`: el run termina por timeout (`status: timeout`); el archivo se escribe pero
  con duración indeterminada.
- `analog_frequency_modulator_fc.sensitivity` = 2π·Δf_max / fs (rad/muestra por unidad de entrada).
- Para la HackRF, la TX necesita 2–20 MS/s: genera a la tasa cómoda (p. ej. 480 kS/s) y deja que
  el Operator use `interp` en `request_tx` (480 kS/s × 5 = 2,4 MS/s), o añade tú un
  `rational_resampler_xxx`.
- Bloques de hardware (`osmosdr_*`, `soapy_*`, `uhd_*`, `iio_*`, `rtlsdr_*`): `create_flowgraph`,
  `validate_flowgraph` y `compile_flowgraph` los **aceptan** (la respuesta trae `hardware_blocks` y
  `hardware_note`) para entregar un `.grc`/`.py` al humano, pero `run_flowgraph` y `start_flowgraph`
  los **rechazan**. Para simular o generar I/Q usa `blocks_file_sink`; la radio va por `sdr_gateway`.
