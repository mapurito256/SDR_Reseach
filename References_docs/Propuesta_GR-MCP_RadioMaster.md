# Propuesta: RadioMaster con GNU Radio y un servidor MCP

Análisis de `gr-mcp`, evaluación de viabilidad y plan de integración. El diagrama actualizado está en `radiomaster_workflow.pdf` (Parte II, Figura 2, páginas 7 a 12).

**Alcance de la evidencia.** El análisis de `gr-mcp` se hizo leyendo el código del commit `533bae4` (13 de junio de 2026). No se ejecutó su suite de pruebas: la instalación del paquete clonado fue bloqueada por los permisos de la sesión y no se forzó. Todo lo que dice "funciona" sobre el repositorio es lectura de código, no ejecución.

## 1. Hallazgo principal: el repositorio ya no es el que se propuso

`yoelbassin/gr-mcp` cambió. La rama `main` es ahora **Marconi** ("Claude Code for RF"), una reescritura cuya versión 1.0 es **solo simulación**. El proyecto original (POC) solo existe en el historial de git (commit `aa2b9da`).

| | POC (`aa2b9da`) | Marconi (`533bae4`, HEAD) |
|---|---|---|
| Enfoque | Editar flowgraphs de GNU Radio Companion | Operaciones de RF: capturar, analizar, simular, construir y correr pipelines |
| Herramientas MCP | 16: `make_block`, `connect_blocks`, `set_block_params`, `validate_flowgraph`, `execute_flowgraph`, `save_flowgraph`, etc. | 19: `list_blocks`, `validate_pipeline`, `run_pipeline`, `export_grc`, `simulate_scene`, `psd`, `find_signals`, `measure`, `spectrogram`, `constellation`, `transmit_capture`, etc. |
| Bloques disponibles | Cualquier bloque de GRC (incluye `osmosdr` y `soapy` si están instalados) | 17 tipos curados (fuentes, filtros, `nbfm_rx/tx`, sumideros a archivo/WAV) |
| Ejecución | `grcc` + subproceso con timeout | Backend GNU Radio en hilo, bloqueante, con timeout |
| Hardware | Alcanzable en principio, sin ningún control | **Ninguno** (`enumerate_devices()` devuelve `[]`; `DeviceInfo.kind` es el literal `"simulated"`) |
| Seguridad TX | Ninguna | `CONFIRM_TX`, pero solo sobre simulación |
| Formatos | `.grc` | SigMF, YAML, `.grc` |

## 2. Cómo funciona (arquitectura de Marconi)

Tres capas con dependencia estricta hacia abajo:

1. **Núcleo `src/marconi/`**, sin imports de `gnuradio`: modelos pydantic, operaciones, análisis (numpy/scipy), render (matplotlib), workspace, vocabulario de bloques.
2. **Servidor MCP `src/marconi/mcp/`**: adaptador FastMCP delgado por stdio, una herramienta por operación, errores estructurados.
3. **Plugin de Claude Code**: 6 *skills* (`survey-spectrum`, `simulate-scene`, `build-receiver`, `debug-no-signal`, `tx-experiment`, `escape-hatch`).

Punto clave para la integración: solo `backends/gnuradio_backend.py` importa GNU Radio, detrás de una interfaz `Backend` abstracta con dos métodos (`run_pipeline`, `enumerate_devices`). **Esa interfaz es el punto de extensión natural para hardware.** Los agentes intercambian rutas a artefactos (capturas SigMF), nunca arreglos de muestras.

**Dependencias:** Python ≥ 3.13, GNU Radio ≥ 3.10 instalado en el sistema, `fastmcp ≥ 2.0`, `numpy ≥ 2.4.6`, `scipy ≥ 1.17.1`, `matplotlib ≥ 3.11`, `pydantic`, `pyyaml`. Licencia GPL-3.0-or-later (un fork debe conservarla).

**Tu equipo ya cumple los requisitos de radio:** GNU Radio 3.10.12 con gr-osmosdr 0.2.6, gr-soapy, gr-uhd, SoapySDR 0.8.1 con módulo HackRF, y una HackRF One detectada (firmware `n_250816`). Python del sistema 3.13.5.

**Riesgo a probar primero (P0):** los bindings de GNU Radio de Debian viven en los paquetes del sistema, así que el entorno virtual debe verlos (`--system-site-packages`), y el `numpy ≥ 2.4.6` del venv debe ser compatible con esos bindings compilados. El `CLAUDE.md` del proyecto dice que en la máquina del autor GNU Radio sí se importa dentro del venv de `uv`, pero no dice cómo.

## 3. Viabilidad frente a los requisitos del entorno propuesto

| Requisito | Estado | Observación |
|---|---|---|
| Diseño y validación programática de flowgraphs | Parcial | Marconi: 17 bloques. POC: cualquiera |
| Simulación y canal virtual | Parcial | Escenas de tono, ruido, FM e IQ; sin canal con desvanecimiento; sin BER/EVM |
| Análisis y métricas | Parcial | PSD, detección, ancho ocupado 99 %, SNR, ráfagas. Faltan desviación, nivel de piloto, EVM, BER, PAPR |
| Artefactos abiertos y trazables | Sí | SigMF, YAML, `.grc` |
| Transporte y errores | Sí | FastMCP/stdio, errores estructurados |
| FM estéreo o protocolos digitales | No | Sin bloques MPX; decodificación digital en la hoja de ruta (v1.1) |
| Recepción por hardware | No | Hoja de ruta v1.2 |
| Transmisión por hardware | No | `transmit_capture` solo añade un elemento a una escena simulada |
| Control seguro de TX | Débil | `confirmed` es un argumento de la herramienta: **el propio agente puede ponerlo en `True`** |
| Ejecución no bloqueante con parada | No | `run_pipeline` bloquea hasta terminar o hasta el timeout |
| Separación de privilegios entre agentes | No | Un servidor, un solo conjunto de herramientas |

**Veredicto.** Marconi es una buena base para la parte de **diseño, simulación y análisis**. No es un servidor de control de hardware y no puede serlo por configuración: el SDR Gateway, la compuerta de política, las métricas FM y el ejecutor no bloqueante son desarrollo nuevo.

**Ruta recomendada (A):** hacer fork de Marconi, añadir un backend de hardware tras su interfaz `Backend` y tomar del POC la idea de compilar y ejecutar un `.grc` arbitrario como proceso supervisado (`run_grc`).
Alternativas descartadas: (B) usar solo el POC, que es flexible pero llega al hardware sin ningún control; (C) servidor desde cero, que repite trabajo ya resuelto en Marconi.

## 4. Arquitectura propuesta

Se conservan los cuatro roles, RadioWiki, la compuerta de verificación y los lazos de corrección del artículo. Cambian cuatro cosas:

1. **GNU Radio reemplaza a MATLAB** como plataforma de DSP, de emulación (RadioEmulator) y de ejecución sobre hardware.
2. **Servidores MCP reemplazan el pool de herramientas con etiquetas `<Call>`.** Las herramientas tienen esquema y devuelven errores estructurados, de modo que el lazo de reparación local del Worker (≤ 10 iteraciones) lee problemas de validación legibles por máquina.
3. **Un SDR Gateway MCP es la única vía al radio**, tras una compuerta de política aplicada en el proceso del servidor.
4. **Una segunda compuerta con hardware en el lazo (HIL)** compara la medición real contra la predicción del emulador y devuelve diagnósticos al Planner.

### Tres servidores, separados por privilegio

| Servidor | Quién lo usa | Herramientas |
|---|---|---|
| RadioWiki MCP | Planner | `search_wiki` (por construir) |
| GR Design MCP (Marconi) | Worker, Modulator, Emulator, análisis HIL | **Existen:** las 19 de Marconi. **Por construir:** `emulate_link`, `compute_metrics`, `verification_gate`, `run_grc`, bloques MPX de FM estéreo |
| SDR Gateway MCP | **Solo el Operator** | Todas por construir: `list_devices`, `capture`, `transmit`, `start`/`stop`/`status`, `policy_check`, `emergency_stop` |

La separación importa: un agente que puede editar un flowgraph no debe poder, en la misma sesión, activar el transmisor.

### Roles y responsabilidades

| Rol | Responsabilidad en la extensión |
|---|---|
| Planner | Subtareas, cadena de herramientas MCP y plan de seguridad (portadora, tope de ganancia, duración, carga). Guarda diagnósticos de las compuertas 1 y 3 |
| Worker | Cliente MCP; llama `validate_pipeline`, repara en local. Sin herramientas de hardware |
| Modulator | Construye el flowgraph (`pipeline.yaml` → `.grc`) y la captura I/Q en SigMF |
| RadioEmulator-GR | Enlace virtual en GNU Radio (modelo de canal + herramientas de análisis); produce el vector de métricas simulado |
| Operator | Manifiesto de despliegue (dispositivo, portadora, ganancia, duración, hashes) y script de ejecución; único que llama al Gateway |
| Compuerta 2 (política TX) | Revisa lista de portadoras permitidas, topes y bandera "solo conducido" contra un archivo de política firmado por el humano; exige aprobación humana fuera de la sesión del agente |
| SDR Gateway | Es dueño del dispositivo: enumera, captura, transmite, arranca/detiene, vigila (watchdog) |
| Análisis HIL + compuerta 3 | Mide la emisión real en un lazo conducido y decide |
| Humano | Da la intención, firma la política, aprueba cada emisión y puede detener en cualquier momento |

### Compuertas de verificación (caso FM estéreo)

El criterio EVM/BER/PAPR del artículo se reemplaza por los de tu `Pipeline_FM_Estereo_SDR_Colombia`:

- Compuerta 1: `|Δf|máx ≤ 75 kHz`, piloto 8–10 %, residuo a 38 kHz ≤ 1 %, fase ±3°, ancho ocupado ≤ 256 kHz, sobre el enlace simulado.
- Compuerta 3: el vector medido en RF debe cumplir lo mismo **y** estar cerca del predicho por el emulador. La tolerancia ε entre ambos **no la da ninguna fuente**; se calibra en banco (fase P3).

Presupuesto de lazos: compuerta 1 conserva las 5 rondas del artículo; compuerta 3 tiene 3 emisiones, porque cada ronda irradia; compuerta 2 no itera (un rechazo de política detiene la ejecución).

### Etapas de ejecución

E0 intención y autorización humana → E1 RadioWiki → E2 plan → E3 ejecución y reparación local → E4 modulación → E5 emulación → E6 compuerta 1 → E7 pre-vuelo y compuerta 2 → E8 emisión a nivel reducido y captura (con watchdog) → E9 análisis HIL y compuerta 3 → resultado verificado (`.grc`, script, capturas SigMF, informe).

Orquestación sugerida para el prototipo: cada rol como subagente de Claude Code con una lista de herramientas permitidas que solo nombra las de su fila. Los mensajes entre roles son rutas a artefactos: *TaskSpec → Plan → Waveform → EmulationReport → DeployManifest → HILReport*. El artículo no define ningún formato de mensaje, así que estos esquemas son una decisión de diseño del prototipo.

## 5. Plan de implementación

| Fase | Alcance | Entregables | Criterio de aceptación |
|---|---|---|---|
| **P0** Base | Fork en `533bae4` | Entorno que vea GNU Radio del sistema; suite de pruebas; servidor registrado en Claude Code | La suite pasa; el agente completa el lazo FM simulado del README; `hackrf_tests/check_hackrf.sh` pasa |
| **P1** Paridad del emulador | Sustituir a RadioEmulator-MATLAB | `emulate_link`, `compute_metrics`, `verification_gate`; bloques MPX o `run_grc` sobre tu `fm_stereo_tx.grc` | Los vectores L=R y L=−R de tu documento (§8.1) dan las métricas esperadas; la compuerta 1 rechaza una falla inyectada |
| **P2** Recepción real | Backend de hardware solo RX | `list_devices`, `capture` con la HackRF vía SoapySDR; dispositivo `hackrf0` | Las mismas skills de sondeo funcionan con `hackrf0` en lugar de `sim0`; aún no existe herramienta de TX |
| **P3** TX con compuerta | Emisión controlada | `transmit`, `start`/`stop`/`status`, `emergency_stop`, watchdog, archivo de política, aprobación fuera de banda; montaje conducido con carga de 50 Ω y atenuadores; segundo receptor; calibrar ε | El Gateway rechaza portadora fuera de lista, ganancia sobre el tope, falta de aprobación y exceso de duración; una emisión al mínimo nivel sobre la carga queda medida |
| **P4** Multiagente | Orquestación completa | Cinco subagentes con listas de herramientas por rol; esquemas de traspaso; RadioWiki MCP | Una tarea FM estéreo en lenguaje natural pasa de extremo a extremo ejercitando las realimentaciones de las compuertas 1 y 3 con una falla inyectada |
| **P5** Evaluación | Estilo RadioBench reducido | Tareas explícitas, ambiguas y con restricciones físicas; ablaciones sin RadioWiki, sin compuerta 1, sin compuerta 3 | Tasas de éxito por nivel siguiendo el embudo CPR, HDR, SIR del artículo |

## 6. Seguridad y condiciones regulatorias

- Por defecto **solo conducido**: carga de 50 Ω o atenuación calibrada, sin antena. La emisión radiada requiere la autorización aplicable, como dice tu propio documento FM (§7 y §9).
- La compuerta de política vive **dentro del proceso del Gateway**; una instrucción en un prompt no es un control.
- La aprobación la da el humano fuera de la sesión del agente. El agente no puede suministrarla como argumento (el `confirmed=True` actual de Marconi no sirve para esto).
- Las condiciones de bloqueo de tu documento (§9, punto 5) se implementan como verificaciones: sin autorización, con asignación de portadora desconocida, con salida no adaptada, con control de picos fallido o sin evidencia RF suficiente.
- La ganancia se mantiene al mínimo hasta que la compuerta 3 pase a nivel reducido. La salida de la HackRF sin filtrar tiene armónicos; tu documento exige filtrado RF antes de cualquier antena.

## 7. Puntos abiertos

- Valor numérico de ε (tolerancia emulador vs. medición).
- Parámetros del modelo de canal del emulador.
- Modelo de embeddings e índice para RadioWiki-GR.
- Formato del archivo de política TX y esquemas de traspaso.
- Si la HackRF One (half-duplex) basta como receptor de medición o hace falta un segundo dispositivo. Se decide en P3.
- Compatibilidad de `numpy` y bindings de GNU Radio (P0).
