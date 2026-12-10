# Comparación de versiones: aplicar-correcciones-auditoria v0.1, v0.2 y v0.3

- **Fecha:** 2026-12-10
- **Archivos comparados:** `Context_Baseline/skills/aplicar-correcciones-auditoria_V0_1.skill`, `aplicar-correcciones-auditoriaV_02.skill`, `aplicar-correcciones-auditoria_v03.skill`
- **Método:** se extrajo cada paquete, se compararon los archivos uno a uno con diff, se revisó el uso de los términos y se ejecutaron las mismas pruebas sobre los tres scripts.
- **Relación con el informe anterior:** v0.1 es la versión diseccionada en `dissect_aplicar-correcciones-auditoria.md`.

**Resumen:** v0.2 reorganiza la skill a fondo y v0.3 solo pule v0.2; las fases A→B→C→D son iguales en las tres. v0.3 es la mejor en coherencia y en consistencia, pero conserva un fallo serio del modo ajuste que se arrastra desde v0.1 (H7).

| Versión | Archivos | Líneas | `SKILL.md` | Descripción |
|---|---|---|---|---|
| v0.1 | 4 | 643 | 219 | 850 car. |
| v0.2 | 4 | 880 | 262 | 955 car. |
| v0.3 | 4 | 915 | 271 | 991 car. (límite 1024) |

Las tres tienen el frontmatter válido y ninguna depende de archivos externos. El inventario marca `edicion-manual` como referencia sin resolver en v0.2 y v0.3, pero es un falso positivo: es un valor del campo `origen`, no un archivo.

## 1. Cómo afectan los cambios a la estructura y al flujo

### De v0.1 a v0.2: reorganización

Las fases A→B→C→D siguen igual. Cambian los puntos de control, los datos que se registran y el modo ajuste:

- **Preguntas.** Lo que en v0.1 era un subapartado dentro de la Fase A pasa a ser una sección propia, "Preguntas: solo al inicio", con una lista cerrada de causas para cada modo, lo que se hace si nadie responde y una lista de lo que no es motivo para preguntar. Ahora la sección aparece antes de la Fase A pero se aplica al terminar A1, así que el orden del texto ya no es el de ejecución (un puntero lo aclara).
- **Vocabulario.** Se añade una tabla con un solo significado por término (clase, gravedad, diagnóstico, extensión, resolución, confianza, origen, modo, estado, resultado).
- **Agrupación (A3).** Antes se agrupaba por tres criterios; ahora solo por causa raíz. "Mismo texto" y "dependencia" pasan a ser relaciones entre grupos, sin fusionarlos. Por eso un parche puede llevar varias decisiones (`decisiones` pasa a ser una lista).
- **Diagnóstico (A2).** Se añaden el diagnóstico "incompleto" y una regla para las omisiones: se corrigen cuando el propio documento las reclama y, si no, son "fuera de alcance".
- **Decisión (B).** Las decisiones directas también llevan confianza. Un `[PENDIENTE]` implica confianza baja y resultado "pendiente". Se amplían los criterios de "Revisar primero".
- **Parches (C).** El modo `todas` busca palabras completas, con un parche por forma (singular, plural, mayúscula inicial). Se añade `--contar` para fijar `esperado`. Si dos grupos tocan el mismo texto, va un solo parche con las decisiones de ambos.
- **Resultado (D1).** Ahora tiene valores definidos: resuelto, parcialmente resuelto, pendiente y no aplica.
- **Modo ajuste.** Se reescribe en 5 pasos, con un procedimiento para las ediciones manuales que se solapan o no con parches. Un cambio de comportamiento: v0.1 permitía modificar un parche; v0.2 obliga a anularlo y crear otro con un ID nuevo y la nota "reemplaza a P-xx".
- **Script.** Esquema v2: valida `id`, `decisiones`, `hallazgos` y `origen`, cuenta palabras completas, añade `--contar`, rechaza escribir sobre el original o sobre los parches, conserva el final de cada línea y sigue aceptando el esquema anterior.
- **`formatos.md`.** Usa un único caso de ejemplo (política de teletrabajo) compartido por el JSON y el registro, más un ejemplo de ajuste.

### De v0.2 a v0.3: pulido

No hay cambios de estructura ni de flujo, solo correcciones de consistencia:

- "modo" se divide en `modo` (tipo de ejecución) y `coincidencia` (cómo busca un parche su texto). Esquema v3, compatible con los anteriores.
- Nuevo resultado "no corregido". Las columnas del resumen ahora suman el total de hallazgos recibidos, y los duplicados se cuentan en la columna del resultado que heredan.
- Valor por defecto para la causa "no hay hallazgos reconocibles" (no se modifica nada y se termina) y para el ajuste sin `corregido.md` (se regenera y se advierte que no se pudieron detectar ediciones manuales).
- Las entradas con ID propio en la auditoría se conservan como hallazgos aparte, para no perder ese ID al ajustar.
- B3 distingue dos formas de registro: con decisión, y breve (directa o edición manual).
- El script respeta el final de línea del original también cuando el reemplazo inserta líneas nuevas.
- Se corrigen los ejemplos: el conteo de "15 días hábiles", la columna "Ubicación declarada" y un ejemplo de "H-03: no corregir".

### Estado de los hallazgos de la disección anterior

v0.2 resolvió 7 de los 9 hallazgos y las dos preguntas abiertas que se podían resolver; quedan abiertos 3:

| Hallazgo (v0.1) | Estado en v0.3 |
|---|---|
| H2 omisiones, H3 `todas` por subcadena, H4 `grep -c`, H8 ediciones solapadas, H9 sobrescribir el original, U1 | Resueltos en v0.2 (H3 y H9 comprobados con pruebas) |
| H6 ubicación de las salidas | Casi resuelto: ahora hay un valor por defecto, "junto al documento original" |
| U2 "no corregir" con un parche compartido | Resuelto en v0.3 |
| **H7 original reemplazado por el corregido** | **Abierto, y es peor de lo que decía la disección.** Un parche que inserta texto conserva el texto de anclaje, así que al volver a aplicarlo el script termina sin error y **duplica el párrafo**. Comprobado: "Nuevo párrafo" aparece 2 veces. |
| H5 espacio de no separación | Abierto en las tres. `--contar "15 días"` da 0 aunque el texto exista con ese espacio. |
| H1 `pandoc` | Abierto (no está instalado en este equipo) |
| U3 competencia con otras skills | Sin cambios; no se puede comprobar sin instalar la skill |

### Pruebas de los scripts

Se ejecutaron las mismas pruebas con un documento CRLF que contiene "empleado", "empleados", "desempleado" y un espacio de no separación.

| Prueba | v0.1 | v0.2 | v0.3 |
|---|---|---|---|
| `todas` con `esperado` = palabras completas (2) | Rechaza (cuenta 4 subcadenas) | Correcto: solo "empleado" | Correcto: solo "empleado" |
| Insertar líneas en un archivo CRLF | Correcto | **Mezcla CRLF y LF** | Correcto |
| `buscar` con espacio normal frente a espacio de no separación | Error, pista que no se puede seguir | Igual | Igual |
| `--salida` igual al original | **Sobrescribe** (código 0) | Rechaza (código 2) | Rechaza (código 2) |
| Volver a aplicar un parche de inserción sobre el corregido | **Duplica el texto sin error** | **Igual** | **Igual** |

## 2. Puntuación de coherencia y consistencia

Cada dimensión se puntuó con 5 criterios de 1 a 5 y luego se pasó a escala 0–10. La puntuación es de criterio, apoyada en los defectos que se listan abajo.

- **Coherencia:** las promesas de la descripción se cumplen, las reglas no se contradicen, los casos excepcionales tienen salida, el script hace lo que dicen las instrucciones, y el modo ajuste se puede reproducir.
- **Consistencia:** cada término tiene un solo significado, los ejemplos cumplen las reglas, los archivos coinciden entre sí, el esquema coincide con el script, y las cuentas y resúmenes cuadran.

| Versión | Coherencia | Consistencia |
|---|---|---|
| v0.1 | **6,4** (16/25) | **6,0** (15/25) |
| v0.2 | **7,6** (19/25) | **8,0** (20/25) |
| v0.3 | **8,8** (22/25) | **9,6** (24/25) |

### Desglose por criterio

**Coherencia**

| Criterio | v0.1 | v0.2 | v0.3 |
|---|---|---|---|
| Promesas de la descripción implementadas | 5 | 5 | 5 |
| Reglas sin contradicción | 3 | 4 | 5 |
| Casos excepcionales con salida | 3 | 3 | 3 |
| Script ↔ instrucciones | 3 | 4 | 5 |
| Modo ajuste reproducible | 2 | 3 | 4 |
| **Total** | **16** | **19** | **22** |

**Consistencia**

| Criterio | v0.1 | v0.2 | v0.3 |
|---|---|---|---|
| Terminología unívoca | 2 | 3 | 5 |
| Ejemplos ↔ reglas | 2 | 4 | 5 |
| Archivos entre sí | 3 | 5 | 4 |
| Esquema ↔ script | 4 | 5 | 5 |
| Cuentas y resúmenes | 4 | 3 | 5 |
| **Total** | **15** | **20** | **24** |

### Defectos que explican la puntuación

**v0.1**
- Coherencia: la regla de `todas` y su propio ejemplo (`empleado`→`colaborador`) producen "colaboradors" y "descolaborador". `grep -c` no cuenta lo mismo que el script. El script dice que nunca toca el original, pero lo sobrescribe si se le pide. El modo ajuste no define qué hacer con ediciones manuales solapadas ni con parches compartidos. Una decisión directa crítica no tiene confianza, así que no se sabe si va a "Revisar primero".
- Consistencia: términos con varios sentidos. "alcance" tiene 3 (extensión, fuera de alcance, campo del parche); "estado", "tipo" y "verificación" tienen 2 cada uno. Los ejemplos de `parches.json` y de `decisiones.md` usan IDs que no coinciden entre sí. La tabla del esquema marca `decision` y `hallazgos` como obligatorios, pero el script no los comprueba.

**v0.2**
- Coherencia: "H-xx: no corregir" no tiene ningún valor de resultado válido; es una regresión, porque v0.1 tenía "no resuelto". La causa "no hay hallazgos reconocibles" no tiene valor por defecto, aunque la regla exige uno para cada pregunta. Al insertar líneas en un archivo CRLF, el resultado mezcla finales de línea (comprobado). El ajuste sin `corregido.md` no tiene camino. Al fusionar hallazgos repetidos se pierden IDs de la auditoría que la persona podría usar para ajustar.
- Consistencia: la tabla de vocabulario declara "cada palabra tiene un solo significado", pero "modo" significa a la vez el tipo de ejecución y la forma de búsqueda del parche. El ejemplo dice "'15 días hábiles': 1 aparición", y es falso: "de 15 a 30 días hábiles" no contiene esa cadena. Los duplicados de hallazgos que no aplican no tienen columna en el resumen, así que las columnas no suman el total.

**v0.3**
- Coherencia: quedan H7 (ahora con duplicación silenciosa), el espacio de no separación y `pandoc`. El ciclo de validación de C2 ("repite hasta que todo esté limpio") sigue sin límite de repeticiones.
- Consistencia: un solo detalle. Dice que las decisiones directas "no necesitan B1 ni B2", pero el fundamento y la confianza que deben registrar se definen en B2.

## Recomendación

v0.3 es la versión a usar. Lo más urgente es H7: hay que detectar que el "original" ya contiene los parches antes de regenerar, por ejemplo con una suma de verificación del original guardada en `parches.json` que el script compruebe. Después, convendría que el script detecte o normalice los espacios de no separación y que la skill ofrezca otra vía si no hay `pandoc`. La descripción ya tiene 991 de los 1024 caracteres permitidos, así que no admite casi nada más.

## Límites

- Las pruebas son mecánicas, sobre los scripts. No se probó el comportamiento del modelo con la skill cargada; lo que se dice de la activación y de cómo interpreta las instrucciones es inferencia del texto.
- Las pruebas las hizo el mismo analista que puntuó (sesgo).
- Los paquetes extraídos y los archivos de prueba quedaron en una carpeta temporal de la sesión (`/tmp/claude-1001/s/972683570024/scratchpad/versions` y `/tmp/claude-1001/s/972683570024/scratchpad/probe2`), que puede borrarse.
