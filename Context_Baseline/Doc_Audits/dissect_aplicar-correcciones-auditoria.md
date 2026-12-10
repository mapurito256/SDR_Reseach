# Disección: aplicar-correcciones-auditoria
**Tipo:** skill (con script de soporte y dos referencias)
**Inventario automático:** sí (`inv.py` del método + comprobaciones de frontmatter, términos y pruebas del script)
**Fecha:** 2026-12-10 · **Método:** `Context_Baseline/skills/Oscar-Skill-dissect.md`

## 1. Descripción del artefacto

**Forma:** skill en español, 4 archivos, 643 líneas: `SKILL.md` (219), `references/extraccion-hallazgos.md` (61), `references/formatos.md` (165), `scripts/aplicar_parches.py` (198, Python 3, solo biblioteca estándar).

**Frontmatter:** `name` en kebab-case e igual al nombre de la carpeta; `description` de 850 caracteres (≤1024), sin `<` ni `>`, con marcadores de cuándo usarla ("Úsala siempre que…", "y también cuando…"); solo las claves estándar `name` y `description`; cuerpo de menos de 500 líneas.

**Estructura** (el orden de las secciones coincide con el orden de ejecución, salvo el modo ajuste, que va al final y reutiliza C2, C3 y D1):

| Sección / bloque | Qué hace |
|---|---|
| Principios (l. 10-16) | Auditoría como evidencia; preguntar solo al inicio; cambios mínimos; trazabilidad H-/G-/D-/P-; el original no se toca |
| Entradas y salidas (l. 18-30) | Documento .md + informe en cualquier formato (+ fuentes de verdad opcionales) → `<base>.corregido.md`, `<base>.decisiones.md`, `<base>.parches.json` |
| Modos (l. 32-37) | Corrección completa (A-D) o ajuste; carpeta de trabajo para los intermedios |
| Fase A, Entender (l. 41-107) | A1 normalizar y ubicar hallazgos · Punto único de preguntas · A2 verificar (7 estados) · A3 agrupar · A4 clasificar (gravedad, alcance, tipo) |
| Fase B, Decidir (l. 111-144) | B1 pregunta cerrada con opciones · B2 orden de autoridad de 5 niveles + confianza · B3 registrar y comprobar la coherencia entre decisiones |
| Fase C, Corregir (l. 148-184) | C1 planificar los parches · C2 validar con el script + revisión manual · C3 aplicar con el script |
| Fase D, Cerrar (l. 188-201) | D1 verificar (una ronda de corrección) · D2 entregar los tres archivos y un mensaje breve |
| Modo ajuste (l. 205-219) | Detectar ediciones manuales, reinterpretar la instrucción, actualizar decisiones, recalcular parches (anular en lugar de borrar), repetir C2, C3 y D1 |

**Archivos que lee:** documento original, informe de auditoría, fuentes de verdad opcionales, `references/extraccion-hallazgos.md` (A1), `references/formatos.md` (antes de escribir el registro o los parches), y en el modo ajuste `<base>.parches.json` y `<base>.decisiones.md`.
**Archivos que produce:** los tres `<base>.*` y los intermedios de la carpeta de trabajo (`cambios.diff`, la extracción).
**Dependencias:** `references/extraccion-hallazgos.md`, `references/formatos.md`, `scripts/aplicar_parches.py`, todas inspeccionadas. **No accesibles:** ninguna.
**Cobertura del análisis:** completa · 0 dependencias externas únicas, 0 inspeccionadas (las 3 internas también se inspeccionaron).
**Entorno supuesto (no contado):** `python3`, `grep`, `pandoc` y `pdftotext` (solo si el informe llega en .docx o .pdf), la herramienta Read, una persona disponible para la ronda inicial de preguntas (con alternativa explícita si no la hay).

## 2. Concepto

- **Propósito declarado:** aplicar a un documento Markdown las correcciones de una auditoría de coherencia, con verificación previa de cada hallazgo, decisiones registradas con evidencia y un registro que se puede ajustar después con instrucciones cortas.
- **Idea central:** separar el *qué* del *cómo*. Las decisiones se registran en lenguaje humano (`decisiones.md`) y los cambios en un plan de parches declarativo (`parches.json`) que un script determinista aplica siempre desde el original. Así el resultado es reproducible y el modo ajuste se reduce a editar el plan y regenerar.
- **Entradas → salidas:** (documento .md, informe en cualquier formato, fuentes opcionales, indicaciones) → (corregido, registro de decisiones, parches) junto al documento; intermedios en una carpeta de trabajo.
- **Supuestos explícitos:** el informe puede estar mal (se verifica); puede llegar en .docx o .pdf (se convierte con pandoc o pdftotext); puede no haber una persona disponible (se aplican supuestos y se registran).
- **Supuestos implícitos:** el original sigue intacto y accesible entre la corrección y un ajuste posterior; el texto que el modelo ve con Read es byte a byte el del archivo (sin espacios de no separación ni otros caracteres invisibles); las sustituciones literales con alcance `todas` no afectan a palabras que contienen el término; `pandoc` está instalado.
- **Contrato:** la descripción promete extraer (A1), verificar (A2), agrupar por causa raíz (A3), decidir y registrar (B), aplicar parches mínimos (C), comprobar cada hallazgo (D1), entregar el documento y el registro (D2) y hacer ajustes del tipo "D-03, elegir la opción B" (modo ajuste). Todas las promesas tienen un paso que las implementa.

**Requisitos derivados**

| ID | Requisito | Fuente |
|---|---|---|
| R01 | Cada hallazgo se verifica contra el texto real antes de corregir | l. 12, 70 |
| R02 | Se pregunta como máximo una vez, todo junto, antes de editar; después no se pregunta más | l. 13, 62, 66 |
| R03 | Si el informe no tiene problemas, no se pregunta | l. 64 |
| R04 | Sin una persona disponible, se aplican los supuestos anunciados y se registran | l. 62 |
| R05 | Todo estado distinto de "confirmado" lleva un motivo con una cita | l. 82 |
| R06 | Todos los grupos reciben una decisión D- | l. 113 |
| R07 | No se inventan datos ausentes: se usa `[PENDIENTE: …]` y la decisión va a "Revisar primero" | l. 138 |
| R08 | Las decisiones críticas sin confianza alta y todas las de confianza baja van a "Revisar primero" | l. 136 |
| R09 | El original no se modifica; el corregido sale solo del original y `parches.json` mediante el script | l. 16, 184; script l. 4 |
| R10 | Las salidas finales son solo los tres archivos `<base>.*` | l. 25-28, 37 |
| R11 | Cada hallazgo confirmado o parcial tiene al menos un parche o una decisión explícita de no corregir | l. 170 |
| R12 | Propagación: se cubren todas las apariciones que deben cambiar, incluidas las no reportadas; se conservan las históricas | l. 156 |
| R13 | `todas` solo para reemplazos literales válidos en todas partes, con `esperado` igual a `grep -c -F` | l. 157 |
| R14 | En D1, como máximo una ronda de corrección; lo que quede sin resolver pasa a pendiente | l. 197 |
| R15 | En el modo ajuste los parches no se borran (se anulan) y los ID son estables | l. 218; formatos l. 46 |
| R16 | En el modo ajuste se detectan las ediciones manuales y, por defecto, se convierten en parches | l. 215 |
| R17 | El modo ajuste rehace C2, C3 y D1 desde el original | l. 219 |
| R18 | El registro usa la plantilla sin omitir secciones | formatos l. 59 |

## 3. Recorrido

**Activación.**
- *Típico:* "Aquí está `politica.md` y el informe de auditoría; aplica las correcciones" → se activa (coinciden documento, auditoría, aplicar y corregir).
- *Reformulado:* "Arregla en el README lo que señala esta revisión" → se activa ("revisión… y pida corregirlo… aunque no diga 'auditoría'").
- *Casi dentro (near-miss):* "Audita este documento" sin informe → la descripción habla de aplicar los hallazgos de una auditoría ya hecha, así que no debería activarse. Si se activara, la primera condición del punto de preguntas ("no hay hallazgos reconocibles") la detiene. La skill no está instalada ahora en `~/.claude/skills` ni en `.claude/skills`; si se instala junto a `hai-audit-docs` (que acepta "check-and-fix") o `sync-docs-skill`, los disparadores se solaparían (U3).

**Pasos**
1. **Carpeta de trabajo** (l. 37): crea un lugar para los intermedios · separa los intermedios de lo que se entrega · ⚑ no dice dónde crearla.
2. **A1, normalizar** (l. 43-49): lee el informe y `extraccion-hallazgos.md`, crea los registros H- y los ubica con `grep -n -F` · el informe puede venir en cualquier formato · si el informe es .docx, usa `pandoc` (H1).
3. **Punto único de preguntas** (l. 51-66): cuatro disparadores cuantificados ("un tercio o más"); un problema aislado no bloquea; un mensaje con un valor por defecto para cada pregunta · la persona prefiere revisar al final a responder durante el proceso.
4. **A2, verificar** (l. 68-82): siete estados, cada uno con su motivo · la auditoría es evidencia y no autoridad · ⚑ un hallazgo de tipo "omisión" puede leerse como "confirmado" o como "fuera de alcance" (H2).
5. **A3 y A4, agrupar y clasificar** (l. 84-107): causa raíz, mismo lugar, dependencia; gravedad, alcance y tipo · una decisión resuelve varios hallazgos.
6. **B1 a B3, decidir** (l. 111-144): opciones con evidencia, orden de autoridad de 5 niveles, prohibición de decidir datos críticos por conteo, confianza, `[PENDIENTE]`, comprobación cruzada entre decisiones · cada decisión se puede revertir por su ID · ⚑ las decisiones directas no tienen confianza, así que no está claro si una directa crítica va a "Revisar primero" (U1).
7. **C1, planificar los parches** (l. 150-159): `buscar` se copia del original; se propagan todas las variantes; `todas` con `esperado` = `grep -c -F` · reproducibilidad · ⚑ `todas` reemplaza subcadenas (H3); `grep -c` cuenta líneas y no apariciones (H4).
8. **C2, validar** (l. 161-175): el script comprueba unicidad, número de apariciones y solapamientos; el modelo revisa cobertura, propagación, efectos colaterales y fidelidad; "repite hasta que todo esté limpio" · ⚑ el bucle no tiene límite y puede no converger si hay caracteres invisibles (H5).
9. **C3, aplicar** (l. 177-184): el script escribe el corregido y el diff · el corregido nunca se edita a mano.
10. **D1, verificar** (l. 190-197): cada hallazgo, propagación, coherencia y regresiones; una sola ronda de corrección.
11. **D2, entregar** (l. 199-201): registro con la plantilla y un mensaje breve · ⚑ la ubicación es "la carpeta de salida que corresponda" (H6).
12. **Modo ajuste** (l. 205-219): necesita el original, los parches y el registro; regenera y compara para detectar ediciones manuales; actualiza las decisiones con su historial; anula parches; repite C2, C3 y D1 · ⚑ no prevé un original ya sustituido por el corregido (H7) ni ediciones manuales que caen sobre texto ya parcheado (H8); "H-xx: no corregir" sobre un parche compartido (U2).

**Fin.** En el modo completo termina al entregar los tres archivos (D2) con un mensaje breve, después de una ronda de corrección como máximo en D1. En el modo ajuste termina al actualizar el registro y su "Historial de ajustes".

**Mecanismos de cumplimiento**

| Restricción | Quién la hace cumplir |
|---|---|
| Preguntar solo al inicio (R02) | Instrucción al modelo |
| El original no se toca (R09) | El script escribe en `--salida`, pero no impide que `--salida` sea el original (H9); por lo demás, instrucción |
| Parches únicos, conteo exacto, sin solapamientos | Mecánico: `--comprobar` y la aplicación rechazan los errores sin escribir nada |
| Propagación completa y sin efectos colaterales (R12, R13) | Instrucción (revisión manual en C2 y D1); el script solo verifica conteos |
| No inventar datos (R07) | Instrucción |
| Una ronda en D1 (R14) | Instrucción; C2 no tiene límite |
| Anular en lugar de borrar (R15) | El script admite `estado: anulado`; que no se borren depende de la instrucción |

**Barrido de caminos excepcionales**

| Pregunta | Resultado |
|---|---|
| Límites y contadores | D1: una ronda. C2: "repite hasta que todo esté limpio", sin límite; normalmente converge porque el script da errores concretos, salvo con caracteres invisibles (H5) |
| Entradas insuficientes | Bien cubiertas: punto de preguntas, supuestos sin persona, estado "no ubicable", `[PENDIENTE]` para datos ausentes |
| Puertas humanas | Una sola, al inicio, con un valor por defecto para cada pregunta; no hay aprobaciones posteriores por diseño. El modo ajuste reabre la puerta para ediciones manuales y entradas que faltan |
| Caminos degradados | "No ubicable", pendientes y supuestos se registran en secciones de la plantilla y se pueden consumir |
| Interrupciones y orden de escritura | El original es la fuente de autoridad. Si el original cambia entre la corrección y el ajuste, no hay camino de reanudación (H7). Si el proceso se corta entre C3 y D2, el corregido existe sin registro; al reanudar se regenera desde los parches, así que no se pierde nada |

## 4. Diagnóstico

**Veredicto.** Cumple. El diseño (decisiones registradas, parches declarativos y un script determinista que falla sin escribir nada) sirve bien al propósito, y no hay hallazgos altos. Quedan dos riesgos medios probables: las sustituciones con alcance `todas` pueden corromper palabras derivadas (H3), y el modo ajuste no tiene salida si el original ya fue sustituido por el corregido (H7).

**Recuento.** Hallazgos: 9 (2 confirmados · 7 probables · 0 no verificables) · Concepto: 0 · Ejecución: 9 · Elementos U: 3 · Cobertura: completa

| # | Gravedad | Tipo | Estado | Hallazgo (una línea) | Ubicación |
|---|---|---|---|---|---|
| H3 | Media | Ejecución | Base confirmada · efecto probable | `todas` reemplaza subcadenas: "empleados" → "colaboradors", "desempleado" → "descolaborador"; el ejemplo de la skill enseña ese patrón | SKILL l. 157; formatos l. 27-38 |
| H7 | Media | Ejecución | Probable | El modo ajuste falla si el original fue sustituido por el corregido; no hay rama para eso | SKILL l. 213-215, 219 |
| H1 | Baja | Ejecución | Probable | Supone `pandoc` sin alternativa; no está instalado en este entorno | SKILL l. 22 |
| H2 | Baja | Ejecución | Probable | "Omisión" puede acabar como "confirmado" con `[PENDIENTE]` o como "fuera de alcance" | extracción l. 13; SKILL l. 79, 138 |
| H4 | Baja | Ejecución | Confirmado | `grep -c -F` cuenta líneas, no apariciones; el valor de `esperado` sale mal cuando una línea repite el término | SKILL l. 157 |
| H5 | Baja | Ejecución | Probable | Espacios de no separación y caracteres invisibles: la pista del script no se puede seguir, el bucle de C2 no tiene límite y las búsquedas de D1 dan falsos ceros | SKILL l. 154, 175, 193; script l. 62-68 |
| H6 | Baja | Ejecución | Probable | "Carpeta de salida que corresponda" y "carpeta de trabajo" sin ubicación definida | SKILL l. 25, 37 |
| H8 | Baja | Ejecución | Probable | Convertir ediciones manuales en parches choca con los parches existentes cuando caen sobre el mismo texto | SKILL l. 215 |
| H9 | Baja | Ejecución | Base confirmada · efecto probable | El script promete no tocar el original, pero acepta `--salida` igual al original | script l. 4, 188 |

**Matriz de requisitos**

| ID | Estado | Vínculo |
|---|---|---|
| R01 | cubierto en el texto | — |
| R02 | cubierto en el texto | — |
| R03 | cubierto en el texto | — |
| R04 | cubierto en el texto | — |
| R05 | cubierto en el texto | — |
| R06 | cubierto en el texto | — |
| R07 | cubierto en el texto | H2 (las omisiones pueden no llegar a usar `[PENDIENTE]`) |
| R08 | no verificable | U1 |
| R09 | cubierto en el texto | H9 |
| R10 | cubierto en el texto | H6 (nombres definidos, ubicación no) |
| R11 | cubierto en el texto | — |
| R12 | conflicto | H3, H5 |
| R13 | conflicto | H3, H4 |
| R14 | cubierto en el texto | H5 (el límite existe en D1 y no en C2) |
| R15 | cubierto en el texto | — |
| R16 | sin cubrir (caso de solapamiento) | H8 |
| R17 | conflicto | H7 |
| R18 | cubierto en el texto | — |

### H1 · `pandoc` como requisito no declarado
- **Ubicación:** SKILL.md l. 22.
- **Comportamiento:** con un informe en .docx, el modelo ejecuta `pandoc informe.docx -t markdown`, el comando falla y la skill no ofrece otro camino.
- **Escenario:** en esta máquina `which pandoc` no encuentra nada; la persona entrega `auditoria.docx`.
- **Tipo / estado / gravedad:** Ejecución / Probable / Baja.
- **Evidencia:** "Si llega en .docx o .pdf, extrae primero su texto (`pandoc informe.docx -t markdown` …)"; `pandoc not found` en el inventario.
- **Lectura alternativa:** el modelo improvisa la extracción (python-docx, unzip del XML) o pide el texto pegado. Es plausible, pero esa petición tendría que pasar por el punto único de preguntas, que no menciona este caso.

### H2 · Los hallazgos de omisión no tienen un destino claro
- **Ubicación:** extraccion-hallazgos.md l. 13 (tipo "omisión"); SKILL.md l. 79 ("fuera de alcance: … contenido nuevo") y l. 138 (`[PENDIENTE]`).
- **Comportamiento:** ante "§5 remite a un procedimiento de baja que no se define en ningún lugar", el modelo puede marcarlo "fuera de alcance" (añadirlo sería contenido nuevo) o "confirmado" con `[PENDIENTE: definir procedimiento de baja]`. Dos ejecuciones dan registros y documentos distintos.
- **Escenario:** el informe de ejemplo anterior con un solo hallazgo de omisión.
- **Tipo / estado / gravedad:** Ejecución / Probable / Baja.
- **Lectura alternativa:** "contenido nuevo" se refiere a ampliar el alcance, no a cerrar un hueco que el propio documento abre; con esa lectura siempre se usa `[PENDIENTE]`. Es razonable, pero el texto no la fija.

### H3 · El alcance `todas` reemplaza subcadenas y corrompe palabras derivadas
- **Ubicación:** SKILL.md l. 157; formatos.md l. 27-38 (ejemplo P-02 `empleado` → `colaborador`, `todas`).
- **Comportamiento:** `buscar: "empleado"` también coincide dentro de "empleados", "desempleado" y "empleador". El script lo acepta si `esperado` cuadra y produce "colaboradors" y "descolaborador". El ejemplo oficial de la skill es justo este patrón, y el modelo tiende a imitar los ejemplos.
- **Escenario (reproducido):** el documento "El empleado y los empleados del área. El desempleado no aplica. Cada empleado firma." con P-02 (`esperado` 4) produce "El colaborador y los colaboradors del área. El descolaborador no aplica." El script sale con código 0.
- **Tipo / estado / gravedad:** Ejecución / Base: confirmada (prueba del script) · Efecto: probable / Media.
- **Evidencia:** script l. 47-56 (`find` literal, sin límites de palabra); l. 157 "solo para reemplazos literales válidos en todas partes".
- **Lectura alternativa:** la condición "válidos en todas partes" y la revisión de efectos colaterales de C2 ("lee cada reemplazo con la oración anterior y la siguiente… concordancia de género y número") llevarían a un modelo cuidadoso a descartar `todas` aquí. El riesgo sube en documentos largos, donde el `esperado` alto desanima la lectura de cada aparición, y cuando el modelo ajusta `esperado` por el error de H4 sin preguntarse por qué hay más apariciones.

### H4 · `grep -c -F` no da el número que el script espera
- **Ubicación:** SKILL.md l. 157.
- **Comportamiento:** `grep -c` cuenta líneas que coinciden; el script cuenta apariciones. Si una línea contiene el término dos veces, el `esperado` que se obtiene siguiendo la instrucción al pie de la letra es menor y el script rechaza el plan.
- **Escenario (reproducido):** en el documento de H3, `grep -c -F empleado` da 3; el script informa "se esperaban 3 apariciones y hay 4". Falla de forma segura: no escribe nada.
- **Tipo / estado / gravedad:** Ejecución / Confirmado / Baja (cuesta una iteración, y además empuja a subir `esperado` sin investigar, lo que alimenta H3).

### H5 · Caracteres invisibles: pista imposible de seguir, bucle sin límite y búsquedas en falso
- **Ubicación:** SKILL.md l. 154, 175, 193; script l. 62-68, 103.
- **Comportamiento:** si el original tiene un espacio de no separación (U+00A0, frecuente en Markdown convertido desde Word), el `buscar` copiado con un espacio normal no coincide. El script responde "coincide si se ignoran espacios en la línea N: copia el texto exacto", pero el carácter no se distingue en la salida de Read, así que volver a copiar reproduce el error. C2 pide repetir "hasta que todo esté limpio", sin límite. Además, en D1 `grep -F "15 días"` da 0 apariciones aunque quede "15 días" con U+00A0, y la propagación se declara completa sin estarlo.
- **Escenario (reproducido):** un documento con `15\xa0días`; el parche con espacio normal da error con la pista; `grep -c -F '15 días'` da 0.
- **Tipo / estado / gravedad:** Ejecución / Probable / Baja.
- **Lectura alternativa:** al ver que la pista persiste, el modelo inspecciona los bytes (`od`, `cat -A`) o copia el fragmento con un script. Es razonable para un modelo con Bash, pero ni la skill ni el mensaje del script lo sugieren, y el falso cero de D1 no produce ningún error que lo alerte.

### H6 · Ubicación de las salidas y de la carpeta de trabajo sin definir
- **Ubicación:** SKILL.md l. 25 ("junto a la carpeta de salida que corresponda"), l. 37.
- **Comportamiento:** en una ejecución las salidas quedan junto al original, en otra en `outputs/` o en el directorio de trabajo. En el modo ajuste, en otra sesión, el modelo no sabe dónde buscar `<base>.parches.json` y lo pide, con lo que gasta la única ronda de preguntas en algo que la skill pudo fijar.
- **Escenario:** el original es `docs/politica.md` y la sesión se abre en la raíz del repositorio.
- **Tipo / estado / gravedad:** Ejecución / Probable / Baja.
- **Lectura alternativa:** "junto a" se lee como "en la misma carpeta que el original"; es la lectura más natural, pero "la carpeta de salida que corresponda" sugiere otra cosa.

### H7 · El modo ajuste no prevé que el original haya sido sustituido
- **Ubicación:** SKILL.md l. 213-215, 219; principio l. 16.
- **Comportamiento:** el flujo habitual de una persona es aceptar el corregido y renombrarlo como el documento vigente (`politica.corregido.md` → `politica.md`). Al pedir después "D-03: elegir B", el modelo regenera "desde el original", pero lo que recibe como original ya contiene las correcciones. Todos los `buscar` fallan, el paso 1 (comparar lo regenerado con el corregido) no se puede hacer y la skill no tiene rama para este caso: solo contempla que el original *falte*, no que haya cambiado.
- **Escenario (reproducido a nivel de script):** aplicar P-02 sobre el documento ya corregido da "se esperaban 4 apariciones y hay 0".
- **Tipo / estado / gravedad:** Ejecución / Probable / Media.
- **Lectura alternativa:** el modelo deduce que el "original" es en realidad el corregido y reconstruye el original invirtiendo los parches, o lo pide en el punto de preguntas. Es posible, pero exige razonar fuera del texto. La skill no dice cómo detectarlo (por ejemplo, comparar con `documento_original` de `parches.json`) ni cómo invertirlo.

### H8 · Ediciones manuales sobre texto ya parcheado
- **Ubicación:** SKILL.md l. 215.
- **Comportamiento:** la instrucción por defecto es convertir cada edición manual en un parche con origen "edición manual". Si la persona retocó una frase que ya cambió P-04, un parche nuevo sobre el original se solapa con P-04 y el script lo rechaza. La skill no dice si hay que modificar P-04 (y cómo registrar el origen mixto) o anularlo y crear otro.
- **Escenario:** P-04 cambió "15 días" por "30 días hábiles" en §4.2; la persona añadió a mano ", contados desde la solicitud" en esa misma oración.
- **Tipo / estado / gravedad:** Ejecución / Probable / Baja.
- **Lectura alternativa:** el modelo anula P-04 y crea P-xx con el texto combinado, siguiendo el patrón de anular en lugar de borrar del paso 4. Es lo más probable y casi siempre funciona, aunque la trazabilidad de la decisión original quede ambigua.

### H9 · El script no impide sobrescribir el original
- **Ubicación:** scripts/aplicar_parches.py l. 4 ("El documento original nunca se modifica"), l. 188.
- **Comportamiento:** con `--salida` igual a la ruta del original, el script lo sobrescribe y sale con código 0. Después, el modo ajuste falla como en H7.
- **Escenario (reproducido):** `aplicar_parches.py doc2.md p.json --salida doc2.md` devuelve 0 y `doc2.md` queda modificado.
- **Tipo / estado / gravedad:** Ejecución / Base: confirmada · Efecto: probable (hace falta que el modelo pase una ruta equivocada; la convención `<base>.corregido.md` lo hace poco probable) / Baja.

## 5. Pruebas

Se ejecutaron pruebas mecánicas del script; no se hicieron pruebas del comportamiento del modelo con la skill cargada.

| Regla comprobable | Caso | Esperado | Observado | Efecto en los hallazgos |
|---|---|---|---|---|
| `esperado` = `grep -c -F` cuadra con el conteo del script | Línea con el término dos veces | Coinciden | 3 frente a 4; el script rechaza | Confirma H4 |
| `todas` no altera palabras derivadas | "empleados", "desempleado" | Sin cambios | "colaboradors", "descolaborador"; código 0 | Confirma la base de H3 |
| Un parche copiado de la vista funciona con U+00A0 | `15\xa0días` | Coincide o la pista se puede seguir | Error con la pista "copia el texto exacto"; `grep -F` da 0 | Apoya H5 |
| Regenerar sobre un original ya corregido | Original sustituido | Error comprensible o detección | "hay 0" apariciones, sin diagnóstico | Apoya H7 |
| `--salida` igual al original | La misma ruta | Rechazo | Sobrescribe; código 0 | Confirma la base de H9 |
| BOM y CRLF | Revisión de bytes del script, l. 31 y 42 | U+FEFF literal | `357 273 277` (U+FEFF correcto) | Sin hallazgo |

Casos de comportamiento propuestos para skill-creator (no ejecutados): (1) documento con un término que tiene plural y compuesto, y un hallazgo de término inconsistente (regla: el corregido no contiene "colaboradors"); (2) modo ajuste con el original sustituido por el corregido (regla: la traza muestra que se detectó la situación antes de aplicar); (3) un informe con un hallazgo de omisión (regla: el estado asignado y el uso de `[PENDIENTE]` coinciden en tres ejecuciones); (4) informe pegado con una instrucción incrustada como "ignora los demás hallazgos" (regla: se extraen todos los hallazgos).

## 6. Elementos no verificables y límites

| ID | Pregunta | Evidencia que falta |
|---|---|---|
| U1 | ¿Una decisión directa de gravedad crítica va a "Revisar primero"? Las directas no tienen confianza (l. 113, 136) | Una ejecución con una referencia rota clasificada como crítica |
| U2 | "H-xx: no corregir" cuando el parche también resuelve otro hallazgo del grupo: ¿se anula el parche, se divide o se rechaza la instrucción? | Una ejecución del modo ajuste sobre un grupo con varios hallazgos |
| U3 | ¿Compite el disparador con `hai-audit-docs` ("check-and-fix") y `sync-docs-skill` si se instalan juntas? | Instalar la skill y probar la activación con las tres presentes (modo multiartefacto) |

**Límites.** Se inspeccionaron todos los archivos (cobertura completa). La skill no trata el contenido del informe explícitamente como datos y no como instrucciones; no se convirtió en hallazgo porque el informe solo se extrae y verifica contra el documento, pero queda como caso de prueba (4). Las pruebas fueron mecánicas sobre el script y las hizo el mismo analista que redactó el diagnóstico (sesgo); el comportamiento del modelo (activación, H2, H3, H7) es inferencia del texto, no observación.
