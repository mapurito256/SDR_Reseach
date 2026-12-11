# Extraer hallazgos de un informe en cualquier formato

Un **hallazgo** es una afirmación del informe de que algo del documento está mal, es inconsistente, falta o debería cambiar, idealmente con dónde está y por qué. La forma visual del informe (tabla, lista, prosa) no importa; lo que importa es encontrar cada afirmación de ese tipo. Las recomendaciones también son hallazgos, aunque no señalen un defecto concreto: se extraen y el diagnóstico (A2) decide qué pasa con ellas.

## Qué extraer de cada hallazgo

Son los mismos campos que pide A1 en el SKILL.md, y todos pasan al registro:

| Campo | Cómo obtenerlo |
|---|---|
| ID | Siempre H-01, H-02… en orden de aparición en el informe |
| ID de la auditoría | El identificador del informe tal cual ("A-07", "#12", "4.2.1", "Hallazgo 7"), o vacío si no tiene. Si tiene la forma de los ID de la skill ("H-03", "D-01"), anótalo para "Validación de la entrada" (SKILL.md, A1) |
| Ubicación declarada | Sección, número de línea, título, tabla o anexo, tal como lo dice el informe |
| Texto citado | Lo que el informe cita del documento, entre comillas o en bloque de código |
| Problema | Una oración: qué está mal |
| Clase | contradicción · término inconsistente · referencia rota · dato divergente · omisión · ambigüedad · numeración o formato · otro |
| Gravedad según la auditoría | Tal cual, en la escala que use (crítico/alto, P1, 🔴, "bloqueante"). Si no da ninguna, déjala vacía |
| Corrección sugerida | Si la propone |
| Extracto de la auditoría | Una copia corta del texto del hallazgo, para que la persona pueda contrastar tu interpretación |

## Cómo reconocerlos en cada formato

**Tabla.** Normalmente cada fila es un hallazgo. Identifica qué columna cumple cada papel aunque los nombres varíen ("Evidencia" puede ser el texto citado; "Recomendación", la corrección sugerida). Si una celda lista varias ubicaciones con problemas distintos, sepáralos.

**Lista.** Cada viñeta o número de primer nivel suele ser un hallazgo, y las subviñetas, su detalle (ubicación, evidencia, recomendación). Si una viñeta reúne varios problemas independientes ("Además, en §6…"), sepáralos.

**Prosa.** Busca las oraciones que señalan un defecto o piden un cambio: "se contradice", "no coincide", "en cambio", "debería", "falta", "no existe", "se usa indistintamente", "remite a… que no existe", "sugiero", "conviene". Un párrafo puede contener varios hallazgos. Una misma idea repetida sin ID propio, como en un resumen que adelanta el detalle, es un solo hallazgo: quédate con la versión del detalle.

**Mixto.** Muchos informes traen un resumen con cifras, una tabla y luego comentarios en prosa. Extrae de todas las partes. Si el mismo problema aparece en dos partes sin ID propio (un resumen y su detalle), es un solo hallazgo. Si cada aparición tiene su propio ID en la auditoría, extráelas por separado aunque se repitan: A2 marcará como duplicado la segunda, y la persona podrá seguir usando ambos ID al ajustar.

## Qué no es un hallazgo

- La metodología, la cobertura o los criterios de la auditoría.
- Los resúmenes estadísticos ("se encontraron 12 inconsistencias"). Sirven para comprobar que no te faltó ninguno: si el informe dice 12 y extrajiste 10, vuelve a leerlo. Si después de releer la cifra sigue sin cuadrar, anótalo en "Validación de la entrada"; no es motivo para preguntar.
- Los aspectos positivos ("la sección 3 está bien estructurada").

## Dos casos que se confunden

| Caso | Ejemplo | Qué es | Qué pasa |
|---|---|---|---|
| Recomendación sin defecto concreto | "Considerar una revisión anual"; "agregar un procedimiento de seguridad" | Hallazgo | Diagnóstico "fuera de alcance"; no provoca preguntas |
| Pedido de corregir sin decir qué ni dónde | "Revisar la coherencia general del documento" | Hallazgo incompleto | Provoca una pregunta al inicio; si no se aclara, diagnóstico "incompleto" y no se corrige |

Ambos cuentan en el total de hallazgos recibidos.

## Problemas del informe

Mientras extraes, anota lo que alimenta las causas de pregunta del SKILL.md: hallazgos incompletos, citas o secciones que no existen en el documento (después de los reintentos de A1) y afirmaciones del informe que se contradicen. No preguntes todavía; termina la extracción y la ubicación, y decide entonces con la lista de causas del SKILL.md.

## Ejemplos

**Tabla**

| # | Sección | Observación | Severidad |
|---|---|---|---|
| 3 | 4.2 y 7.1 | El plazo de reembolso es 15 días en 4.2 y 30 en 7.1 | Alta |

→ H-01 · ID de la auditoría "3" · ubicación "4.2 y 7.1" · clase dato divergente · problema "plazo de reembolso con dos valores" · gravedad según la auditoría "Alta".

**Prosa**

> En la sección de objetivos se habla de "trabajadores", mientras que el resto del documento usa "colaboradores"; además, el punto 5.3 remite al "Anexo C", que no existe. Sugiero también incluir una fecha de próxima revisión.

→ Tres hallazgos, sin ID de la auditoría: H-01, término inconsistente en la sección de objetivos; H-02, referencia rota en §5.3 al Anexo C; H-03, recomendación de añadir una fecha de revisión (será "fuera de alcance").

**Lista con subviñetas**

> - **Inconsistencia de responsables**
>   - §2 asigna la aprobación al Gerente de TI; §6 al Comité de Seguridad.
>   - Recomendación: unificar según la matriz RACI.

→ H-01: contradicción entre §2 y §6 sobre quién aprueba, con la corrección sugerida "según la matriz RACI". Comprueba si el documento tiene esa matriz.
