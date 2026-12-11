# Formatos de salida

1. [El caso de ejemplo](#el-caso-de-ejemplo)
2. [`<base>.parches.json`](#parchesjson)
3. [`<base>.decisiones.md`](#decisionesmd)

## El caso de ejemplo

Los dos formatos usan el mismo caso, para que los identificadores coincidan: una política de teletrabajo auditada por Control Interno.

| Hallazgo | ID de la auditoría | Problema | Diagnóstico | Grupo | Decisión | Parches |
|---|---|---|---|---|---|---|
| H-01 | A-02 | El plazo de pago del auxilio es 15 días hábiles en §4.3 y 30 en §7.1 (el resumen también dice 15, sin reportar) | parcial | G-01 | D-01 | P-01, P-02 |
| H-02 | A-03 | §2 dice "empleados" y no el término definido "colaboradores" (§8.1 también, sin reportar) | parcial | G-02 | D-02 | P-03, P-05 |
| H-03 | A-05 | §5.2 asigna la aprobación al Director de Talento Humano; el Anexo B, al jefe inmediato (el resumen también nombra al Director, sin reportar) | parcial | G-03 | D-03 | P-06 |
| H-04 | A-07 | "Falta definir 'equipo asignado'" | falso positivo | — | — | — |
| H-05 | A-08 | §6.3 dice "empleados" | confirmado | G-02 | D-02 | P-04 |

El control de cambios conserva dos menciones antiguas a propósito: "de 15 a 30 días hábiles" (v2.1) y "Versión inicial para empleados de planta" (v1.0). Por eso los cambios de "empleados" van en parches de coincidencia `unica` y no en uno `todas`.

## parches.json

Es el archivo del que se genera el documento corregido. `scripts/aplicar_parches.py` lo lee junto con el original. Fragmento del caso de ejemplo (P-01 y P-05; los demás parches siguen el mismo esquema):

```json
{
  "version": 4,
  "documento_original": "politica-teletrabajo.md",
  "parches": [
    {
      "id": "P-01",
      "decisiones": ["D-01"],
      "hallazgos": ["H-01"],
      "ubicacion": "§4.3, l. 42",
      "buscar": "El auxilio de conectividad se paga en un plazo de 15 días hábiles tras la solicitud.",
      "reemplazar": "El auxilio de conectividad se paga en un plazo de 30 días hábiles tras la solicitud.",
      "coincidencia": "unica",
      "estado": "activo",
      "origen": "skill",
      "nota": ""
    },
    {
      "id": "P-05",
      "decisiones": ["D-02"],
      "hallazgos": ["H-02"],
      "ubicacion": "§8.1, l. 86",
      "buscar": "cuando los empleados no cumplan los compromisos acordados",
      "reemplazar": "cuando los colaboradores no cumplan los compromisos acordados",
      "coincidencia": "unica",
      "estado": "activo",
      "origen": "skill",
      "nota": "Aparición no reportada por la auditoría"
    }
  ],
  "registro": {
    "hallazgos": [
      {"id": "H-01", "id_auditoria": "A-02", "diagnostico": "parcial", "grupo": "G-01", "resultado": "resuelto"},
      {"id": "H-02", "id_auditoria": "A-03", "diagnostico": "parcial", "grupo": "G-02", "resultado": "resuelto"},
      {"id": "H-03", "id_auditoria": "A-05", "diagnostico": "parcial", "grupo": "G-03", "resultado": "resuelto"},
      {"id": "H-04", "id_auditoria": "A-07", "diagnostico": "falso positivo", "grupo": null, "resultado": "no aplica"},
      {"id": "H-05", "id_auditoria": "A-08", "diagnostico": "confirmado", "grupo": "G-02", "resultado": "resuelto"}
    ],
    "grupos": [
      {"id": "G-01", "causa": "Plazo de pago del auxilio: 15 y 30 días hábiles", "gravedad": "crítica", "extension": "transversal", "resolucion": "con decisión"},
      {"id": "G-02", "causa": "\"empleados\" en lugar de \"colaboradores\"", "gravedad": "media", "extension": "transversal", "resolucion": "directa"},
      {"id": "G-03", "causa": "Aprobación: Director de Talento Humano o jefe inmediato", "gravedad": "crítica", "extension": "puntual", "resolucion": "con decisión"}
    ],
    "decisiones": [
      {"id": "D-01", "grupo": "G-01", "eleccion": "B. 30 días", "confianza": "alta", "origen": "skill"},
      {"id": "D-02", "grupo": "G-02", "eleccion": "\"colaboradores\"", "confianza": "alta", "origen": "skill"},
      {"id": "D-03", "grupo": "G-03", "eleccion": "A. Director de Talento Humano", "confianza": "media", "origen": "skill"}
    ]
  }
}
```

| Campo | Obligatorio | Contenido |
|---|---|---|
| `id` | sí | P-01, P-02… Estable: nunca se renumera ni se reutiliza |
| `decisiones` | sí | Lista con los ID de las decisiones que implementa (más de una si dos grupos tocan el mismo texto) |
| `hallazgos` | sí | Lista con los ID de los hallazgos que resuelve. Vacía solo con origen `edicion-manual` |
| `buscar` | sí | Texto exacto del original, copiado del archivo |
| `reemplazar` | sí | Texto nuevo. `""` borra el texto. Para insertar, repite el ancla y añade lo nuevo: `buscar: "Fin de §3."` → `reemplazar: "Fin de §3.\n\nNuevo párrafo."` |
| `coincidencia` | no | `unica` (por defecto): el texto debe aparecer exactamente una vez, como subcadena. `todas`: reemplaza todas las apariciones del texto como palabra completa |
| `esperado` | con `todas` | Número exacto de apariciones como palabra completa, mayor o igual a 1. Cuéntalo con `--contar`; si no coincide, el script no aplica nada |
| `estado` | no | `activo` (por defecto) o `anulado` (se ignora; en el modo ajuste se anula en lugar de borrar o modificar) |
| `origen` | no | `skill` (por defecto), `persona` (creado por una instrucción de ajuste) o `edicion-manual` (recoge una edición hecha a mano en el corregido) |
| `ubicacion`, `nota` | no | Para la persona; el script no los usa. En un parche que sustituye a otro, la nota dice "reemplaza a P-xx" |

En `buscar` y `reemplazar`, escribe los saltos de línea como `\n`. El script encuentra el texto aunque el original use CRLF, conserva el final de cada línea y escribe los saltos del reemplazo con el final de línea que el original usa en ese punto, también cuando el reemplazo inserta líneas nuevas. Los archivos de versiones anteriores del esquema (`decision` en singular, `modo` o `alcance` en lugar de `coincidencia`) se siguen aceptando.

**La clave `registro`** guarda lo mínimo para reconstruir `decisiones.md` si se pierde (SKILL.md, preguntas del ajuste, causa 1): cada hallazgo con su diagnóstico, grupo y resultado; cada grupo con su causa, gravedad, extensión y resolución; cada decisión con su elección, confianza y origen, también las de "no corregir", que no tienen parches. La skill la escribe en D2 y la actualiza en cada ajuste. El script la ignora: solo lee `parches`. Un archivo sin `registro` (esquema 3 o anterior) se sigue aceptando. En el ejemplo, `grupo` es `null` en los hallazgos que no forman grupo.

**Ejemplo aislado de la coincidencia `todas`**, ajeno al caso de arriba: en un procedimiento donde "Mesa de Ayuda" debe pasar a "Mesa de Servicio" en todas partes y sin excepciones, `--contar "Mesa de Ayuda"` da 4 apariciones como palabra completa. El parche lleva `"coincidencia": "todas"` y `"esperado": 4`.

## decisiones.md

Es el documento que la persona revisa. Está escrito para alguien que no vio el proceso: cada decisión se entiende sola, con su evidencia citada. Usa esta estructura y no omitas secciones; si una está vacía, dilo en una línea.

````markdown
# Registro de decisiones — Política de Teletrabajo

- **Documento original:** `politica-teletrabajo.md`
- **Auditoría:** `auditoria-teletrabajo.md`
- **Documento corregido:** `politica-teletrabajo.corregido.md`
- **Parches:** `politica-teletrabajo.parches.json`
- **Original convertido:** — (solo si el documento llegó en otro formato: `<base>.original.md` y el formato de origen)
- **Fecha:** 2026-12-10
- **Modo:** corrección completa

## Resumen

| Recibidos | Grupos | Decisiones | Parches activos | Resueltos | Parcialmente resueltos | Pendientes | No corregidos | No aplican |
|---|---|---|---|---|---|---|---|---|
| 5 | 3 | 3 | 6 | 4 | 0 | 0 | 0 | 1 |

- **Recibidos:** todos los hallazgos extraídos del informe. Es la suma de las cinco columnas de resultado.
- **Resueltos, Parcialmente resueltos, Pendientes, No corregidos y No aplican:** cuántos hallazgos tienen cada resultado (D1). Un hallazgo con un `[PENDIENTE]` cuenta como pendiente; uno con decisión de no corregirlo, como no corregido; uno con diagnóstico falso positivo, ya corregido, fuera de alcance, no ubicable o incompleto, como no aplica.
- **Duplicados:** se cuentan en la columna del resultado que heredan del hallazgo al que duplican, incluida "No aplican".

## Revisar primero

Decisiones de gravedad crítica sin confianza alta, de confianza baja o que insertan un `[PENDIENTE]`:

- **D-03** — El Anexo B pasa a decir que aprueba el Director de Talento Humano, como §5.2. Ninguna cláusula dice que el articulado prevalece sobre los anexos. Si debía aprobar el jefe inmediato, hay que cambiar §5.2 y el resumen en lugar del anexo.

(O bien: "Ninguna decisión requiere revisión prioritaria.")

## Cómo ajustar

Responde con instrucciones como estas y se rehará la corrección desde el original:

- `D-03: elegir la opción B`
- `H-03: no corregir`, o con el ID de la auditoría: `A-05: no corregir`
- `P-03: reemplazar por "todos los colaboradores vinculados por contrato…"`
- `El plazo correcto de pago del auxilio es 20 días hábiles`
- `H-04: corregir` (si no estás de acuerdo con su diagnóstico de falso positivo)

(Si los ID de la auditoría tienen la misma forma que los de este registro, por ejemplo "H-03", escríbelos con "auditoría" delante: `auditoría H-03: no corregir`. Sin esa palabra, el ID se refiere al de este registro.)

## 1. Validación de la entrada

La auditoría se interpretó sin necesidad de preguntas. Su metodología anuncia 5 observaciones y se extrajeron 5.

(Si hubo preguntas: cada pregunta, la respuesta recibida o el supuesto aplicado. Aquí se anotan también las cifras del informe que no cuadran con su detalle, si la auditoría usa ID con la forma de los de este registro, si el documento se convirtió a Markdown y, si el registro se reconstruyó, qué decisiones son reconstruidas y qué no se pudo recuperar.)

## 2. Hallazgos

| ID | ID auditoría | Ubicación real | Clase | Hallazgo | Gravedad (auditoría → asignada) | Diagnóstico | Grupo |
|---|---|---|---|---|---|---|---|
| H-01 | A-02 | §4.3 l. 42; §7.1 l. 76; resumen l. 11 | dato divergente | Plazo de pago del auxilio: 15 y 30 días hábiles | Alta → crítica | parcial | G-01 |
| H-02 | A-03 | §2 l. 22; §8.1 l. 86 | término inconsistente | "empleados" en lugar de "colaboradores" | Baja → media | parcial | G-02 |
| H-03 | A-05 | §5.2 l. 52; Anexo B l. 106; resumen l. 13 | contradicción | Responsable de la aprobación distinto | Alta → crítica | parcial | G-03 |
| H-04 | A-07 | §3 l. 28 | omisión | Falta definir "equipo asignado" | Baja → — | falso positivo | — |
| H-05 | A-08 | §6.3 l. 70 | término inconsistente | "empleados" en lugar de "colaboradores" | Baja → media | confirmado | G-02 |

**Detalle**

| ID | Ubicación declarada | Extracto de la auditoría | Texto citado | Corrección sugerida |
|---|---|---|---|---|
| H-01 | §4.3 y §7.1 | "El plazo de pago del auxilio de conectividad es de 15 días hábiles en §4.3 y de 30…" | "15 días hábiles"; "30 días hábiles" | Unificar el plazo |
| H-04 | §3 | "No se define el término 'equipo asignado', usado en §6.1." | — | Agregar la definición |

(Una fila por hallazgo; aquí se muestran dos.)

**Motivos de los diagnósticos distintos de "confirmado"**
- **H-01 · parcial:** el resumen, l. 11, también dice "pagados en 15 días hábiles"; la auditoría no lo reportó.
- **H-02 · parcial:** §8.1, l. 86, también dice "los empleados"; la auditoría no lo reportó.
- **H-03 · parcial:** el resumen, l. 13, también nombra como aprobador al Director de Talento Humano; la auditoría no lo reportó. Coincide con §5.2, así que solo cambiaría con la opción B de D-03.
- **H-04 · falso positivo:** la definición existe en §3, l. 28: "Equipo asignado: computador y periféricos entregados por la compañía…".

## 3. Grupos

| Grupo | Causa raíz | Hallazgos | Gravedad | Extensión | Resolución | Relación con otros grupos |
|---|---|---|---|---|---|---|
| G-01 | El plazo de pago del auxilio aparece como 15 y como 30 días hábiles | H-01 | crítica | transversal | con decisión | — |
| G-02 | Se usa "empleados" en lugar del término definido "colaboradores" | H-02, H-05 | media | transversal | directa | — |
| G-03 | La aprobación se asigna al Director de Talento Humano y al jefe inmediato | H-03 | crítica | puntual | con decisión | — |

(La relación se escribe así: "mismo texto que G-05 (P-08)" o "depende de G-01".)

## 4. Decisiones

### D-01 · G-01 · Plazo de pago del auxilio

- **Pregunta:** ¿el auxilio se paga en 15 o en 30 días hábiles?
- **Opciones:**
  - **A. 15 días** — §4.3, l. 42: "…en un plazo de 15 días hábiles"; resumen, l. 11. Cambiaría §7.1.
  - **B. 30 días** — §7.1, l. 76: "…dentro de los 30 días hábiles"; control de cambios v2.1: "Se amplía el plazo… de 15 a 30 días hábiles". Cambiaría §4.3 y el resumen.
- **Elección:** B
- **Fundamento:** nivel 3. El control de cambios declara de forma explícita el valor vigente.
- **Confianza:** alta
- **Si está mal:** los colaboradores esperarían el doble del plazo real.
- **Origen:** skill
- **Parches:** P-01, P-02. La fila v2.1 del control de cambios conserva "de 15 a 30" porque es historial.

### D-02 · G-02 · "empleados" → "colaboradores" (directa)

- **Corrección:** "empleados" → "colaboradores" en §2, §6.3 y §8.1 (aparición no reportada). Se conserva "Versión inicial para empleados de planta" en el control de cambios, porque es historial.
- **Fundamento:** nivel 3. §3 define "Colaborador" como el término del documento.
- **Confianza:** alta
- **Origen:** skill
- **Parches:** P-03, P-04, P-05

(Una decisión directa sin nivel de autoridad que la respalde, por ejemplo una errata, cita en el fundamento la evidencia que hace única la corrección: "**Fundamento:** directa. §4.1 escribe 'conectividad' y la l. 44 dice 'conectivdad'; no hay otra lectura posible." Si el documento la comprueba así, la confianza es alta.)

### D-03 · G-03 · Responsable de la aprobación

- **Pregunta:** ¿quién aprueba la solicitud?
- **Opciones:**
  - **A. Director de Talento Humano** — §5.2, l. 52: "La aprobación final corresponde al Director de Talento Humano". Cambiaría el Anexo B.
  - **B. Jefe inmediato** — Anexo B, l. 106: "Aprobado por: Jefe inmediato". Cambiaría §5.2 y el resumen (l. 13).
- **Elección:** A
- **Fundamento:** nivel 3, por inferencia. §5.2 es la sección normativa y el anexo es un formato que la implementa; §5.1 reserva al jefe inmediato el visto bueno, que ya tiene su fila en el anexo. Ninguna cláusula lo declara de forma explícita.
- **Confianza:** media
- **Si está mal:** las solicitudes llegarían a un aprobador equivocado.
- **Origen:** skill
- **Parches:** P-06

## 5. Parches

| Parche | Hallazgos | Decisiones | Ubicación | Antes | Después | Estado |
|---|---|---|---|---|---|---|
| P-01 | H-01 | D-01 | §4.3, l. 42 | "…plazo de 15 días hábiles…" | "…plazo de 30 días hábiles…" | activo |
| P-02 | H-01 | D-01 | Resumen, l. 11 | "…pagados en 15 días hábiles" | "…pagados en 30 días hábiles" (no reportada) | activo |
| P-03 | H-02 | D-02 | §2, l. 22 | "todos los empleados con contrato…" | "todos los colaboradores con contrato…" | activo |
| P-04 | H-05 | D-02 | §6.3, l. 70 | "Los empleados no deben…" | "Los colaboradores no deben…" | activo |
| P-05 | H-02 | D-02 | §8.1, l. 86 | "…cuando los empleados no cumplan…" | "…cuando los colaboradores no cumplan…" (no reportada) | activo |
| P-06 | H-03 | D-03 | Anexo B, l. 106 | "Aprobado por: Jefe inmediato" | "Aprobado por: Director de Talento Humano" | activo |

Los textos largos se abrevian con "…"; el texto exacto está en `politica-teletrabajo.parches.json`. Los parches anulados en un ajuste siguen en esta tabla con estado "anulado".

## 6. Resultado

| Hallazgo | Decisión | Parches | Resultado | Comprobación |
|---|---|---|---|---|
| H-01 | D-01 | P-01, P-02 | resuelto | El resumen, §4.3 y §7.1 dicen 30 días hábiles |
| H-02 | D-02 | P-03, P-05 | resuelto | §2 y §8.1 dicen "colaboradores" |
| H-03 | D-03 | P-06 | resuelto | §5.2, el resumen y el Anexo B indican al Director de Talento Humano |
| H-04 | — | — | no aplica | Falso positivo |
| H-05 | D-02 | P-04 | resuelto | §6.3 dice "colaboradores" |

Valores de la columna Resultado: resuelto · parcialmente resuelto (di qué falta) · pendiente (di por qué) · no corregido (di qué decisión lo dejó así) · no aplica.

**Búsquedas de propagación** (`--contar` sobre el corregido)
- "15 días hábiles": 0 apariciones.
- "de 15 a 30": 1 aparición, en el control de cambios v2.1 (se conserva a propósito).
- "empleados" (palabra completa): 1 aparición, en el control de cambios v1.0 (se conserva a propósito).
- "Jefe inmediato" en el Anexo B: solo en la fila del visto bueno.

**Regresiones:** el diff contiene solo los 6 reemplazos planificados.

**Pendientes:** ninguno. (O bien: lista con el motivo de cada uno.)

## 7. Historial de ajustes

| Fecha | Instrucción | ID afectados | Cambio |
|---|---|---|---|
| — | — | — | Sin ajustes todavía |
````

## Cómo se ve un ajuste

Cada caso parte del registro sin ajustes; por eso, cuando un caso crea un parche nuevo, es P-07.

Si la persona responde `D-03: elegir la opción B`:
- D-03 cambia su elección a B, con origen "persona", confianza alta y la línea `- **Historial:** 2026-12-12 — antes: A (skill) → ahora: B (persona)`.
- P-06 pasa a estado "anulado". Se crean P-07 (§5.2: "Director de Talento Humano" → "jefe inmediato") y P-08 (resumen), ambos con la nota "reemplaza a P-06" y origen "persona".
- El historial de ajustes gana la fila `| 2026-12-12 | D-03: elegir la opción B | D-03, P-06, P-07, P-08 | Aprueba el jefe inmediato; se corrigen §5.2 y el resumen en lugar del Anexo B |`.

Si en cambio responde `H-03: no corregir` (o `A-05: no corregir`), D-03 pasa a la elección "no corregir" con origen "persona", P-06 se anula y H-03 queda con resultado "no corregido". H-03 forma solo su grupo, así que la instrucción no es ambigua. En el resumen, Resueltos baja a 3 y No corregidos sube a 1.

Si responde `H-05: no corregir`, la instrucción es ambigua, porque G-02 también tiene a H-02. Antes de tocar nada se pregunta: "¿No corregir todo G-02 (H-02 y H-05) o solo §6.3, que dejaría 'empleados' y 'colaboradores' en el documento? Si no hay respuesta, la instrucción no se aplica." Si la persona elige solo §6.3, P-04 se anula, H-05 queda "no corregido" y D-02 gana la línea `- **Excepción (persona):** H-05 no se corrige; el término conserva dos formas`.

Si responde `P-04: reemplazar por "Los colaboradores no podrán…"`, el texto nuevo mantiene el término de D-02 y solo cambia la redacción. Se aplica solo a ese parche: P-04 se anula, P-07 lo reemplaza con origen `persona`, y D-02 conserva su elección y gana la línea `- **Excepción (persona):** P-07: "Los colaboradores no podrán…"`.

Si responde `P-06: reemplazar por "Aprobado por: Director de Talento Humano o su delegado"`, la instrucción es ambigua aunque D-03 tenga un solo parche: el texto nuevo añade un aprobador, así que cambia el dato que D-03 unificó, y §5.2 (l. 52) y el resumen (l. 13) seguirían diciendo solo "Director". Antes de tocar nada se pregunta: "¿Solo el Anexo B admite delegado, y §5.2 y el resumen quedan como están, o el aprobador pasa a ser 'Director de Talento Humano o su delegado' en todo el documento? Si no hay respuesta, la instrucción no se aplica." Si elige todo el documento, D-03 pasa a "Otra (persona): Director de Talento Humano o su delegado", P-06 se anula y P-07, P-08 y P-09 cubren el Anexo B, §5.2 y el resumen. Si elige solo el anexo, P-07 reemplaza a P-06 y D-03 gana la línea `- **Excepción (persona):** P-07: "Aprobado por: Director de Talento Humano o su delegado"; el dato conserva dos valores`.

Si responde `H-04: corregir`, el diagnóstico de H-04 pasa de "falso positivo" a "confirmado (persona)". La corrección sugerida ("agregar la definición") no se puede aplicar, porque §3 ya la tiene, y el hallazgo no dice qué falta; la instrucción es ambigua y se pregunta: "¿Qué debe decir la definición de 'equipo asignado' en §3? Si no hay respuesta, H-04 sigue como falso positivo." Con la respuesta, H-04 forma G-04 con D-04 (origen "persona") y P-07, y su resultado pasa a "resuelto".

Si la persona editó el corregido a mano y decide conservar la edición, se registra una decisión nueva, por ejemplo **D-04 · edición manual**, con resolución "edición manual", origen `edicion-manual`, confianza alta y el fragmento antes y después como evidencia. Su parche lleva `"origen": "edicion-manual"` y `"hallazgos": []`. Si la edición se solapa con un parche activo, ese parche se anula y el nuevo hereda sus hallazgos y decisiones, más D-04.

Notas:
- Usa la ubicación real que encontraste, no la que declaró la auditoría. Si difieren, el diagnóstico es "parcial" y el motivo lo dice.
- Cita con fragmentos cortos, lo justo para que la evidencia se reconozca.
- En el modo ajuste, conserva las secciones y actualiza solo lo afectado.
- Una decisión reconstruida (falta el registro anterior) lleva la línea `- **Reconstruida:** sin la pregunta ni las opciones originales`, en lugar de "Pregunta" y "Opciones".
- En un registro reconstruido, un campo que no se pudo recuperar (diagnóstico, gravedad, confianza…) se escribe `— (no recuperable)`. Es distinto de una sección vacía, que se dice en una línea: la sección existe y tiene filas, pero les falta ese dato.
- Una decisión crítica que ninguna fuente resuelve (SKILL.md, B2) lleva la elección "pendiente: ninguna fuente decide", con sus opciones completas, y aparece en "Revisar primero".
