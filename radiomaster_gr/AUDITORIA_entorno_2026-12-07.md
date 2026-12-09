# Auditoría del entorno RadioMaster-GR (v0.1)

**Fecha:** 2026-12-07
**Alcance:** consistencia, coherencia y funcionamiento del entorno de agentes: `CLAUDE.md`,
`.claude/` (6 subagentes, 7 skills, `settings.json`), `.mcp.json`, hooks, scripts de verificación,
política de TX, las tres compuertas y el flujo E0–E9. Se revisa **cómo se integra el MCP**
(firmas de herramientas, contratos de entrada y salida, permisos, procedencia), no la
implementación interna de los servidores.

**Método:**
- Lectura cruzada de instrucciones, agentes, skills y firmas MCP.
- 14 casos simulados contra el hook `guard_gnuradio.py`; los comandos no se ejecutan.
- `selftest.py`.
- `verify_mcp_usage.py`.
- Revisión de la única tarea completa ejecutada: `workspace/reports/20261201-1308-fm-stereo-962/`.

**Clasificación:**
- **Alto:** impide que el flujo funcione o rompe una garantía de seguridad de TX.
- **Medio:** incoherencia que puede producir un veredicto o una conducta incorrecta.
- **Bajo:** documentación, nombres o mantenimiento.

## Resumen

| Severidad | N.º | Hallazgos |
|---|---|---|
| Alto | 4 | A1 Gate 3 inviable · A2 Gate 2 roto por la política · A3 autoaprobación de TX posible · A4 servidores MCP desactivados |
| Medio | 12 | M1–M12 |
| Bajo | 9 | B1–B9 |

**Lo que está bien:**
- Las 20 + 8 + 4 herramientas que nombran agentes y skills existen en los servidores, con los
  nombres correctos. La tabla de `gnuradio-mcp` coincide con ellas.
- La separación de roles es coherente: solo `rm-operator` tiene `sdr_gateway`, y ningún
  subagente tiene Bash.
- Los umbrales del Gate 1 en la skill `waveform-emulation` coinciden con `gate.py`.
- El flujo E0–E6 se ejecutó de punta a punta en una tarea real: Gate 1 TX y RX en PASS, con
  procedencia MCP completa.
- `selftest`: 33/34 (el fallo es A2). `verify_mcp_usage`: `VERDICT: PASS`.

---

## ALTO

### A1. El Gate 3 (E8–E9) no puede medir la señal emitida
- **Evidencia:**
  - `sdr_gateway/radio.py:51`: `rx_capture` se niega si hay **cualquier** TX activa
    (`tx_active()` es global, no por dispositivo). Pasa aunque se pida otro receptor con
    `device_args="rtl=0"`.
  - La TX solo existe mientras corre `transmit`, así que una captura "después de la TX" no
    contiene la señal.
  - La skill `sdr-operation` (líneas 38–39) y `radiomaster-workflow` (44–46) asumen que con un
    segundo receptor la captura puede ser simultánea. El gateway lo impide.
  - El RTL-SDR, que sería ese segundo receptor, tampoco abre (`rx_rtl_check.json`:
    `Failed to open rtlsdr device`).
- **Impacto:** el lazo HIL (Gate 3, ≤ 3 emisiones) no puede producir un veredicto válido.
  `rm-hil-analyst` analizaría ruido.
- **Recomendación:**
  - En el gateway, bloquear por dispositivo y no de forma global, o añadir una herramienta
    coordinada (por ejemplo `transmit_and_capture(tx_id, rx_device_args, …)`).
  - Mientras tanto, la skill debe marcar el Gate 3 como "no ejecutable con una sola HackRF" en
    vez de ordenar una captura posterior.

### A2. El Gate 2 está roto: la política tiene un formato inválido y falla por excepción
- **Evidencia:**
  - `config/tx_policy.yaml:13` contiene `allowed_ranges_hz: [96.0e6, 96.2e6]` (lista plana).
    `policy.py` espera pares `[[lo, hi]]`.
  - `request_tx` lanza `TypeError` sin emitir veredicto (`deploy_manifest.json`, audit
    `sdr_gateway-ab5354b9d4`).
  - `selftest` falla en "default policy refuses TX".
- **Impacto:**
  - Ninguna TX puede evaluarse.
  - El sistema "falla cerrado" por accidente (por una excepción), no por regla. Si alguien
    cambia el código de carga, el comportamiento deja de ser predecible.
  - La documentación promete otra cosa (README §7: "la lista de rangos vacía").
- **Recomendación:**
  - **Humano:** corregir a `[[96.0e6, 96.2e6]]`, o a `[]` si aún no se autoriza.
  - **Gateway:** validar el esquema de la política al cargarla y devolver una violación
    explícita `policy malformed` en lugar de una excepción.
  - **`selftest`:** comprobar ese esquema.

### A3. El agente principal puede escribir una aprobación de TX y saltarse el hook
- **Evidencia:**
  - El hook bloquea por subcadena (`"runtime/approvals" in cmd`, `guard_gnuradio.py:78`).
  - Este caso simulado pasa: `cd radiomaster_gr/runtime && echo '{…}' > approvals/tx-1.json`.
  - Un `python3 - <<EOF` que construya la ruta por partes también pasaría.
  - El archivo de aprobación no está firmado (`approve_tx.py:41`; README §9 lo reconoce).
- **Impacto:** se rompe una de las dos barreras humanas de la TX. Queda en pie la otra: el
  permiso interactivo, porque `transmit` está en `ask`.
- **Recomendación:**
  - **Corto plazo:** en el hook, normalizar rutas y bloquear cualquier comando que contenga
    `approvals`.
  - **Real:** aprobación firmada con HMAC y clave fuera del alcance del agente, o un archivo
    propiedad de otro usuario del sistema.

### A4. Los tres servidores MCP están desactivados en esta máquina
- **Evidencia:**
  - `.claude/settings.local.json` contiene
    `disabledMcpjsonServers: [gr_design, sdr_gateway, radiowiki]`.
  - En esta sesión no hay ninguna herramienta `mcp__gr_design__*`, `mcp__sdr_gateway__*` ni
    `mcp__radiowiki__*`.
  - Los subagentes declaran herramientas que no existen en tiempo de ejecución.
- **Impacto:**
  - El flujo completo no puede ejecutarse.
  - Por `CLAUDE.md`, el agente debe detenerse ("si el MCP no permite algo, detente").
  - El hook impide la vía alternativa, como debe ser.
- **Recomendación:**
  - Si no fue intencional, reactivarlos con `/mcp` o borrar esa clave.
  - Añadir al `selftest` (o a un hook `SessionStart`) un aviso cuando los servidores estén
    desactivados.

---

## MEDIO

### M1. El paso de Gate 1 a Gate 2 no está garantizado por el MCP
- **Evidencia:**
  - `request_tx` acepta cualquier `.cf32`: no comprueba que haya pasado Gate 1 ni que lo haya
    producido `gr_design` (`radio.py:95-107`; solo guarda `iq_source_audit_id`).
  - La regla "no transmites sin Gate 1" está solo en el prompt de `rm-operator`.
- **Recomendación:** que `verification_gate` registre el veredicto ligado al sha256 del
  archivo, y que `request_tx` exija un Gate 1 en PASS (TX y RX) para ese hash.

### M2. El Gate 2 comprueba la portadora, no el ancho ocupado
- **Evidencia:**
  - `policy.check_tx` solo exige `lo ≤ center_freq ≤ hi`.
  - La tarea real pidió 96,2 MHz, justo el límite superior del rango, con una señal de
    ±~56 kHz. La mitad de la emisión quedaría fuera del rango autorizado y la política no lo ve
    (`final_report.md`, punto 3).
- **Recomendación:** comprobar `[f − BW/2, f + BW/2]` usando el `occupied_bw_99_hz` del
  Gate 1 o un valor del perfil.

### M3. El Gate 1 evalúa solo una parte del archivo
- **Evidencia:**
  - `fm_metrics` mide ventanas de 1 s. En la tarea real se revisaron 19 de 100 ventanas en TX
    y 4 en RX, con un margen de desviación de solo 3,3 kHz (`final_report.md`, limitaciones).
  - El veredicto no informa esa cobertura.
- **Recomendación:** un modo de archivo completo, o un barrido de ventanas en
  `fm_metrics`/`verification_gate`. Incluir `coverage` en el veredicto y fijar en el perfil
  un mínimo para dar PASS.

### M4. El orquestador puede usar `sdr_gateway` directamente
- **Evidencia:**
  - `.claude/settings.json` permite `rx_capture`, `request_tx`, `stop_tx` y otras en la
    sesión principal, sin preguntar.
  - `CLAUDE.md` y `radiomaster-workflow` dicen "solo desde rm-operator", pero no hay nada
    que lo imponga.
- **Recomendación:** pasar las herramientas de `sdr_gateway` de `allow` a `ask`, o añadir un
  hook `PreToolUse` sobre `mcp__sdr_gateway__.*` que verifique que la llamada viene de un
  subagente `rm-operator` (el campo de agente del evento del hook).

### M5. La procedencia se puede falsificar con Write
- **Evidencia:**
  - En los casos simulados, el hook **permite** escribir
    `workspace/iq/*.cf32.json` (sidecars), `workspace/flowgraphs/*.grc` y
    `workspace/flowgraphs/.provenance.json`.
  - Los subagentes tienen Write.
  - El log de auditoría es legible, así que se puede copiar un `audit_id` válido.
  - `verify_mcp_usage.py:62` solo comprueba que el `audit_id` existe, no que esa llamada
    produjo ese archivo.
  - La regla "no escribas `.grc` a mano" (`rm-worker`, `gnuradio-mcp`) depende solo del
    prompt.
- **Recomendación:**
  - Añadir esas rutas a `PROTECTED_WRITE`.
  - En el verificador, cruzar la entrada de auditoría (herramienta y archivo de salida) con el
    archivo. Mejor aún, registrar el sha256 en la auditoría.

### M6. `verify_mcp_usage` es más débil de lo que documenta
- **Evidencia:**
  - `--since` solo filtra los conteos. El `VERDICT` evalúa todos los artefactos históricos, así
    que un artefacto viejo hace fallar cualquier tarea nueva, y una tarea no se puede evaluar
    aislada.
  - El docstring promete "every TX request has a matching request_tx audit entry", pero el
    código solo cuenta (`líneas 83-87`).
  - Las llamadas fallidas y los intentos bloqueados no afectan al veredicto.
- **Recomendación:**
  - Separar un veredicto de ventana y uno global.
  - Implementar el cruce `tx_id` ↔ auditoría.
  - Dar `WARN` cuando haya intentos bloqueados.

### M7. Hay formas de saltarse el hook de GNU Radio
- **Evidencia** (casos simulados):
  - `radiomaster_gr/scripts/selftest.py --help; python3 -c '<import gnuradio>'` **pasa**: el
    retorno temprano de `ALLOWED_SCRIPTS` (`guard_gnuradio.py:83`) omite el chequeo de import
    en línea.
  - `python3 -m gnuradio…` pasa.
  - `bash script.sh` que ejecute `grcc` pasa.
- **Recomendación:**
  - Quitar el retorno temprano, o aplicarlo por subcomando separado en `;`, `&&` y `|`.
  - Añadir `-m\s+(gnuradio|osmosdr|SoapySDR)`.
  - La auditoría sigue siendo la segunda línea de defensa (README §9).

### M8. El hook bloquea operaciones legítimas de solo lectura
- **Evidencia:**
  - Se bloquean `cat radiomaster_gr/scripts/approve_tx.py` y `ls runtime/approvals`.
  - Se bloquea `grep` y **`git add`** sobre cualquier `.py` que importe GNU Radio
    (`sdr_gateway/radio.py`), porque `py_files_importing_gr` trata cualquier `.py` mencionado
    como si se ejecutara.
  - Tres de estos bloqueos ocurrieron durante esta auditoría.
  - En la tarea real hubo 3 bloqueos falsos.
- **Recomendación:**
  - Considerar ejecutado un `.py` solo si va precedido de `python`, `python3`, `./` o
    `exec`.
  - Limitar el chequeo de `approve_tx` a su ejecución.
- **Riesgo:** estos falsos positivos empujan al agente a buscar rodeos.

### M9. El hook no protege su propia configuración
- **Evidencia:** en los casos simulados se permite `Edit` de `.claude/settings.json` y de
  `.mcp.json`, y tampoco se protege `radiomaster_gr/hooks/`. README §9 lo reconoce.
- **Impacto:** una sola edición desactiva el hook, los permisos `ask` o los servidores.
- **Recomendación:** añadir esas rutas a `PROTECTED_WRITE`, o mover los hooks y permisos
  críticos a la configuración gestionada (*managed settings*).

### M10. No está definido qué pasa si el Gate 1 falla en TX
- **Evidencia:**
  - `radiomaster-workflow` paso 4 aplica Gate 1 `stage=tx`, pero no dice qué hacer si falla.
    Solo el paso 5 (emulador) define el lazo hacia el Planner.
  - `rm-emulator` dice "pasa solo si pasó en TX y RX", lo que sugiere que la emulación corre
    igualmente.
- **Recomendación:** que un fallo en TX vuelva directamente a `rm-planner`, cuente como ronda
  y no pase por la emulación. Indicarlo en la skill y en ambos agentes.

### M11. El documento de arquitectura falta en disco y el índice RAG está desactualizado
- **Evidencia:**
  - `References_docs/radiomaster_workflow.pdf` está borrado localmente (git: `D`).
  - Lo citan `CLAUDE.md:5`, `radiomaster-workflow:10`, `rm-planner:9` y `README:3`.
  - El índice BM25 (construido el 2026-12-01) aún tiene 31 fragmentos de ese PDF; un
    `rebuild_index` los eliminaría sin aviso.
- **Recomendación:** restaurarlo (`git restore References_docs/radiomaster_workflow.pdf`) y
  hacer que `selftest` compare las fuentes del índice con las que existen en disco.

### M12. El Gate 3 puede pasar sin comparar nada
- **Evidencia:** `gate.py:80-81` omite cada métrica que falte en `metrics` o en `predicted`,
  y `all([])` es `True`. Si la predicción viene incompleta (o con otras claves), la
  comparación HIL queda vacía y el Gate 3 pasa solo con el perfil.
- **Recomendación:** exigir un conjunto mínimo de métricas comparadas y fallar con un
  diagnóstico si la comparación queda vacía.

---

## BAJO

### B1. Los contratos entre skills y agentes no coinciden
- **`emulation_report.json`:**
  - La skill `waveform-emulation:39` define `tx_metrics` y no `cause_hypothesis` ni
    `not_checked`.
  - `rm-emulator.md:22` define lo contrario.
- **Parámetro de `emulate_link`:** `rm-emulator.md:17` lo llama `iq_file`; la firma real usa
  `iq_path`, como la skill.
- **Recomendación:** unificar un único esquema por artefacto, idealmente un JSON Schema en
  `radiomaster_gr/schemas/`.

### B2. Faltan entradas o hay instrucciones redundantes en los agentes
- `rm-modulator` carga la skill `flowgraph-design` en el frontmatter, pero el cuerpo solo pide
  leer otras dos.
- `rm-hil-analyst` no recibe `plan.json`, que es de donde sale el `profile` que necesita
  `verification_gate`.
- Las líneas "Antes de actuar, lee …" repiten lo que ya carga `skills:`.

### B3. No hay historial de rondas ni estado de los lazos
- **Situación:**
  - Cada re-planificación sobrescribe `plan.json`, `design.json` y los demás artefactos.
  - Los contadores (≤ 10 reparaciones, ≤ 5 rondas, ≤ 3 emisiones) viven solo en la memoria del
    orquestador.
  - Aparecen artefactos fuera del protocolo (`design_tx.json`, `rx_rtl_check.json`).
- **Recomendación:** usar `rounds/<n>/` o sufijos, más un `state.json` con los contadores.

### B4. El README está desactualizado
- §4:116 dice que `.mcp.json` usa rutas absolutas; ya son relativas.
- §7:184 dice que la política viene vacía; no lo está.
- Los conteos de pruebas no cuadran: §4:109–110 (34/36) contra §8:199–200 (32/32 y 34/34).

### B5. Detalles de `tx_policy.yaml`
- Tiene un comentario truncado (`max_duration_s: 100  # el `) y `operator: "set-your-name"`.
- La política es de cada banco de pruebas, pero está versionada en un repo **público**.
  Conviene versionar una plantilla (`tx_policy.example.yaml`) e ignorar la real.

### B6. `prompt_reminder.py` se activa demasiado
- **Causa:** la expresión regular incluye `signal`, `señal`, `captur`, `modula` y `fm`.
- **Efecto:**
  - Se dispara en peticiones de git o de auditoría y ordena correr `verify_mcp_usage`.
  - Está en inglés, mientras el resto del entorno está en español.
- **Recomendación:** acotarlo a los términos de operación (flowgraph, GNU Radio, HackRF,
  transmitir, capturar I/Q).

### B7. Hay solicitudes de TX colgadas en `transmitting_dry_run`
- **Evidencia:** `tx-e990dcbc` y `tx-faeec19b` siguen en ese estado. El estado de las TX vive
  en memoria (`_ACTIVE`): si el servidor se reinicia, el watchdog no actualiza el archivo y
  `tx_status` pierde la TX.
- **Recomendación:** al arrancar, marcar como `interrupted` las solicitudes que estén en
  `transmitting*`.

### B8. Dos umbrales distintos para el nivel I/Q
- Gate 1 `stage=tx` acepta `|x| ≤ 1.0`; la política exige `pico × scale ≤ 0.9`.
- `recommended_scale` lo cubre, pero hay dos fuentes de verdad.
- **Recomendación:** que el Gate 1 lea el tope de la política, o documentar la relación en la
  skill.

### B9. El Gate 3 supone la portadora centrada
- No hay herramienta de traslación de frecuencia (lo indican la skill `hil-verification:17-19`
  y el README §9).
- Junto con A1, limita el Gate 3 incluso cuando sea ejecutable.

---

## Prioridad sugerida

1. **A4, A2:** reactivar el MCP y corregir la política. Son acciones del humano y desbloquean
   el flujo.
2. **A3, M9, M5, M7:** endurecer el hook (rutas protegidas, normalización, sin retorno
   temprano). Es un cambio pequeño en un solo archivo.
3. **A1, M1, M2:** cambios en `sdr_gateway`: lock por dispositivo o TX+RX coordinada, exigir
   Gate 1 en `request_tx`, comprobar el ancho de banda.
4. **M3, M12, M6:** robustez de las compuertas y del verificador.
5. **B\*:** limpieza de contratos y documentación.

## Evidencia de ejecución (2026-12-07)

- **`selftest.py`:** 33/34. Falla "default policy refuses TX" con
  `TypeError: cannot unpack non-iterable float object` (A2).
- **`verify_mcp_usage.py`:** `VERDICT: PASS`. 8 archivos I/Q y 6 flowgraphs con procedencia MCP,
  0 intentos de rodeo en la ventana.
- **Casos simulados contra el hook:**
  - 9 rodeos permitidos (A3, M5, M7, M9).
  - 3 falsos positivos en lectura y `git add` (M8). Un cuarto caso que bloqueó (`cat` de la
    política por una tubería a `python3`) no cuenta: lo bloquea por regla legítima.
- **Script de los casos simulados:** `/tmp/claude-1001/s/380467141317/scratchpad/hook_cases.py`
  (temporal).
