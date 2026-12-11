---
name: aplicar-correcciones-auditoria
description: Aplica a un documento Markdown (o convertible a Markdown) las correcciones de una auditoría de coherencia y consistencia (contradicciones, datos o términos que no coinciden, referencias rotas, ambigüedades, numeración o formato, omisiones que rompen la coherencia). Extrae los hallazgos de un informe en cualquier formato (tabla, lista o texto), los contrasta con el documento, los agrupa por causa raíz, decide y registra cada corrección con su evidencia, aplica parches mínimos y comprueba el resultado. Entrega el documento corregido y un registro de decisiones ajustable con instrucciones simples, como "D-03, elegir la opción B". Úsala siempre que alguien entregue un documento con una auditoría, revisión, informe de hallazgos u observaciones y pida corregirlo o aplicar los hallazgos, aunque no diga "auditoría", y cuando pida cambiar decisiones de una corrección hecha con esta skill. Las observaciones que no son de coherencia (contenido nuevo, estilo, cambios de política) se registran como fuera de alcance.
---

# Aplicar correcciones de una auditoría

Recibe un documento Markdown y el informe de una auditoría de coherencia hecha sobre él, y devuelve el documento corregido junto con un registro de cada decisión tomada y su evidencia.

## Principios

- **La auditoría es evidencia, no autoridad.** Puede equivocarse en una cita, en una ubicación o en el diagnóstico. Cada hallazgo se contrasta con el texto real antes de corregir nada.
- **Solo se pregunta al inicio de cada ejecución.** Si las entradas tienen problemas que impiden saber qué corregir, se pregunta una sola vez, todo junto, antes de tocar nada. Después no se pregunta más: se decide y se registra. La persona prefiere revisar un registro completo al final que contestar preguntas durante el proceso, así que cada decisión y cada diagnóstico deben poder encontrarse, entenderse y revertirse con una instrucción corta.
- **Cambios mínimos.** Se corrige lo que señala el hallazgo y lo que esa corrección arrastra (otras apariciones del mismo dato). No se reescribe el estilo ni se "mejora" texto que nadie señaló: cada cambio no pedido es un cambio que la persona tiene que descubrir y revisar.
- **Todo es rastreable.** Cada cambio sigue la cadena hallazgo → decisión → parche → resultado, con identificadores propios y estables: H-01 (hallazgo), G-01 (grupo), D-01 (decisión), P-01 (parche).
- **El original no se toca.** El documento corregido siempre se genera desde el original más `parches.json`, con `scripts/aplicar_parches.py`, que se niega a escribir sobre el original. Así el resultado es reproducible y el modo ajuste puede rehacerlo entero.

## Vocabulario

Cada palabra tiene un solo significado en esta skill y en sus archivos:

| Palabra | Qué describe | Valores |
|---|---|---|
| **clase** | El tipo de defecto que señala un hallazgo | contradicción · término inconsistente · referencia rota · dato divergente · omisión · ambigüedad · numeración o formato · otro |
| **gravedad** | El efecto en el lector si queda sin corregir | crítica · alta · media · baja |
| **diagnóstico** | Qué resultó al contrastar el hallazgo con el documento (A2) | confirmado · parcial · falso positivo · duplicado · ya corregido · fuera de alcance · no ubicable · incompleto |
| **extensión** | Cuánto texto toca la corrección | puntual · local · transversal |
| **resolución** | Cómo se decide la corrección de un grupo o de una edición manual | directa · con decisión · edición manual |
| **confianza** | Qué tan respaldada está una decisión | alta · media · baja |
| **origen** | Quién tomó una decisión o creó un parche | skill · persona · edicion-manual |
| **modo** | Qué tipo de ejecución es | corrección completa · ajuste |
| **coincidencia** | Cómo busca un parche su texto | unica · todas |
| **estado** | Si un parche se aplica | activo · anulado |
| **resultado** | Cómo quedó cada hallazgo tras corregir (D1) | resuelto · parcialmente resuelto · pendiente · no corregido · no aplica |

"Alcance" se usa solo en "fuera de alcance": lo que esta skill no corrige.

## Entradas y salidas

**Entradas**
- El documento auditado, en Markdown. Si llega en otro formato, conviértelo (`pandoc documento.docx -t gfm -o <base>.original.md`, `pdftotext -layout documento.pdf <base>.original.md`) y trabaja sobre la conversión: es el original del que salen los parches. Advierte en "Validación de la entrada" y en el mensaje final que el corregido es Markdown y que la conversión pudo perder formato.
- El informe de auditoría, en cualquier formato: archivo Markdown o de texto, texto pegado en la conversación, tabla, lista o prosa. Si llega en .docx o .pdf, extrae primero su texto (`pandoc informe.docx -t markdown`, `pdftotext -layout informe.pdf -`).
- Opcional: fuentes de verdad (otro documento que manda sobre ciertos datos) e indicaciones de la persona ("el anexo B es la fuente oficial de los tiempos").

**Salidas**, con el nombre base del documento (`politica.md` → `politica`), en la carpeta de salida que corresponda o, si no hay una, junto al documento original:
- `<base>.corregido.md`: el documento con las correcciones.
- `<base>.decisiones.md`: el registro para la persona (hallazgos, grupos, decisiones con evidencia, parches, resultado e instrucciones para ajustar).
- `<base>.parches.json`: los parches en formato máquina. Permite reaplicar y ajustar.
- Solo si el documento se convirtió: `<base>.original.md`, la conversión. Es el original de los parches y el modo ajuste lo necesita para reproducir el corregido.

Lee `references/formatos.md` antes de escribir el registro o los parches: contiene la plantilla del registro y el esquema de `parches.json`. Crea también una carpeta de trabajo para los archivos intermedios (extracción de hallazgos, diff); las salidas finales son solo las de arriba.

## Modos

- **Corrección completa** (por defecto): fases A a D.
- **Ajuste**: la persona pide cambiar algo de una corrección anterior ("D-03: elegir la opción B", "no corrijas H-12", "el plazo correcto es 20 días"). Ve a [Modo ajuste](#modo-ajuste).

## Preguntas: solo al inicio

Cada ejecución tiene un único momento para preguntar, después de reunir y examinar las entradas y antes de cambiar nada. Las causas dependen del modo y son solo las de estas dos listas.

**En una corrección completa** (se evalúan al terminar A1):
1. **No hay hallazgos reconocibles**, o el informe no parece ser una auditoría de este documento. Si no hay respuesta, no se modifica nada: se informa el motivo y se termina.
2. **Hallazgo incompleto**: pide corregir algo sin decir qué ni dónde ("revisar la coherencia general"). Basta uno. Si no hay respuesta, se diagnostica "incompleto" y no se corrige.
3. **Otra versión**: entre los hallazgos que citan texto o nombran una sección, un tercio o más no se encuentran en el documento, ni siquiera con los reintentos de A1. Los hallazgos que no citan ni ubican nada no cuentan en este cálculo. Si no hay respuesta, se corrige solo lo comprobable y el resto queda "no ubicable".
4. **Informe incoherente**: afirma cosas contradictorias sobre lo que dice el documento (en un punto dice que §3 indica 30 días y en otro que indica 60), o da dos instrucciones incompatibles como obligatorias. Si no hay respuesta, se sigue lo que el documento permite comprobar.

**En un ajuste** (se evalúan en el paso 1 del modo ajuste):
1. **Falta una entrada.** Sin el original (o `<base>.original.md`, si hubo conversión) o sin `parches.json` no se puede seguir: pídelos y detente. Si falta `<base>.decisiones.md`, por defecto se reconstruye:
   - Si `parches.json` tiene la clave `registro` (ver `references/formatos.md`), de ella salen los hallazgos con su diagnóstico, grupo y resultado, los grupos y las decisiones con su elección, confianza y origen, incluidas las de "no corregir".
   - Si no la tiene, de `parches.json` salen los parches (también los anulados), las decisiones que implementan, los hallazgos que cubren y el cambio que hacen. Si la auditoría está disponible, se rehacen A1 y A2 sobre el original para recuperar los hallazgos con sus mismos ID y sus diagnósticos, marcados "(reconstruido)". Un hallazgo confirmado o parcial sin parche activo queda con resultado "no corregido" y el motivo "no recuperable".
   - En los dos casos, la pregunta y las opciones no se recuperan, porque solo estaban en el registro. Cada decisión reconstruida lleva la línea `- **Reconstruida:** sin la pregunta ni las opciones originales`. Los campos que no se pueden recuperar se escriben `— (no recuperable)`; el resumen cuenta solo lo recuperado y lo dice en una línea. "Validación de la entrada" lista las decisiones reconstruidas y lo que no se recuperó.
2. **Ediciones manuales**: el corregido no coincide con lo que generan los parches. Por defecto, se conservan como parches de origen `edicion-manual`.
3. **Instrucción ambigua.** Por defecto, esa instrucción no se aplica y queda registrada como no aplicada. Es ambigua en estos casos:
   - una instrucción por contenido corresponde a más de una decisión o a ninguna ("el plazo es 20 días" cuando el documento tiene dos plazos), o dos instrucciones se contradicen;
   - pide no corregir un hallazgo (`H-05: no corregir`) cuyo grupo tiene otros hallazgos. Puede querer decir todo el grupo, o solo esa ubicación, que dejaría el dato con dos valores. La pregunta ofrece las dos opciones;
   - reemplaza el texto de un parche (`P-04: reemplazar por …`) y el texto nuevo cambia el dato, término o referencia que la decisión unificó, no solo la redacción. Da igual que la decisión tenga uno o varios parches: el dato también está en las apariciones que no necesitaron parche porque ya tenían el valor elegido. La pregunta ofrece dos opciones: solo esa ubicación, que queda como excepción con dos valores, o todo el dato, que se trata como un valor propio y se propaga;
   - pide corregir un hallazgo (`H-04: corregir`) y la corrección no se puede deducir del hallazgo, de la corrección sugerida ni del documento; o el hallazgo es "fuera de alcance" y la instrucción no trae el texto. La pregunta pide el texto;
   - elige una opción (`D-03: elegir la opción B`) de una decisión reconstruida, que ya no tiene sus opciones.

   No es ambigua una instrucción de no corregir un hallazgo que ya tiene resultado "no aplica" o "no corregido": no cambia nada y se anota en el historial de ajustes.

**No son causas para preguntar**, y se registran sin detenerse:
- un hallazgo aislado que no se puede ubicar (menos de un tercio): diagnóstico "no ubicable";
- que el documento no esté en Markdown: se convierte y se advierte (ver "Entradas y salidas");
- dos recomendaciones distintas para un mismo problema: es una decisión de la fase B;
- cifras del resumen del informe que no cuadran con el detalle: se anotan en "Validación de la entrada";
- recomendaciones generales sin un defecto concreto ("considerar una revisión anual"): diagnóstico "fuera de alcance";
- en un ajuste, que falte `<base>.corregido.md`: se regenera desde el original y los parches, y en el registro y en el mensaje final se advierte que no se pudieron detectar ediciones manuales.

**Cómo preguntar:** un solo mensaje con todas las preguntas numeradas. Cada una dice el problema, los ID afectados y qué harás si no hay respuesta. Después espera, sin editar nada. Si trabajas sin una persona disponible (ejecución programada o automática), aplica esos supuestos y regístralos como tales. Si no hay ninguna causa, no preguntes: indica en una línea que las entradas se pudieron interpretar y continúa. Preguntas, respuestas y supuestos van a la sección "Validación de la entrada" del registro.

---

## Fase A — Entender

### A1. Recibir y normalizar los hallazgos

Lee el informe completo y `references/extraccion-hallazgos.md`, que explica cómo reconocer hallazgos en tablas, listas y prosa.

Convierte cada hallazgo en un registro con estos campos:
- **ID**: siempre H-01, H-02… en orden de aparición.
- **ID de la auditoría**: el identificador del informe, tal cual ("A-07", "#12", "4.2.1"), o vacío. La persona puede usar cualquiera de los dos en sus instrucciones de ajuste. Un ID con la forma de los de esta skill (H-, G-, D- o P- seguido de un número) siempre se refiere al de la skill. Si la auditoría usa esa misma forma ("H-03", "D-01"), anótalo en "Validación de la entrada": en las instrucciones, sus ID se escriben con la palabra "auditoría" delante (`auditoría H-03: no corregir`).
- **Ubicación declarada**: dónde dice el informe que está el problema.
- **Texto citado**: lo que el informe cita del documento.
- **Problema**: una oración sobre qué está mal.
- **Clase**: ver el vocabulario.
- **Gravedad según la auditoría**: tal cual, o vacía.
- **Corrección sugerida**: si el informe la propone.
- **Extracto de la auditoría**: una copia corta del texto del hallazgo, para que la persona pueda contrastar tu interpretación.

Todos estos campos pasan al registro. Extrae como hallazgo propio cada entrada que tenga su propio ID en la auditoría, aunque repita otra: A2 la diagnosticará como duplicado y su ID seguirá disponible para ajustar. Fusiona solo las repeticiones sin ID propio, como un resumen que repite el detalle.

Luego ubica cada hallazgo en el documento: busca el texto citado con `grep -n -F` y, si no hay cita, la sección por su título o número. Las citas de una auditoría suelen diferir del original en espacios, comillas rectas o tipográficas, mayúsculas o puntos suspensivos. Antes de dar una cita por inexistente, reintenta con `grep -n -i -F` sobre un fragmento distintivo de 3 a 6 palabras, sin comillas ni "…", y después busca la sección que declara la auditoría. Solo no existe si tampoco así aparece. Anota la sección y las líneas reales.

Con esto termina A1: evalúa ahora las causas de [Preguntas: solo al inicio](#preguntas-solo-al-inicio) para la corrección completa.

### A2. Diagnosticar cada hallazgo

Lee el texto real alrededor de cada ubicación; no te fíes de la cita de la auditoría. Asigna un diagnóstico:

| Diagnóstico | Significa |
|---|---|
| confirmado | El problema existe tal como se describe |
| parcial | El problema existe, pero la auditoría se equivocó en la ubicación, la cita o la extensión, o no reportó todas sus apariciones |
| falso positivo | El texto no tiene el problema que se describe |
| duplicado | Es el mismo problema que otro hallazgo, en la misma ubicación (indica cuál). El mismo problema en otra ubicación no es duplicado: es otro hallazgo del mismo grupo (A3) |
| ya corregido | El documento ya no tiene el problema |
| fuera de alcance | Pide algo que no es una corrección de coherencia: contenido nuevo, cambiar una política, preferencias de estilo, recomendaciones generales sin un defecto concreto |
| no ubicable | No se encuentra ni la cita ni la sección |
| incompleto | No dice qué está mal ni dónde, y la pregunta inicial no lo aclaró |

**Omisiones.** Una omisión es de coherencia, y se corrige, cuando el propio documento la reclama: un anexo al que remite y no existe, un término que usa sin definir, una tabla a la que le falta un caso que el resto del documento sí trata. Si el contenido que falta se puede tomar del propio documento o de las fuentes, se completa; si no, se marca con `[PENDIENTE: …]` (ver B2). Pedir algo que el documento no necesita para ser coherente (una sección nueva, una política nueva) es contenido nuevo: fuera de alcance.

Todo diagnóstico distinto de "confirmado" lleva una línea de motivo con la cita que lo prueba. Al diagnosticar, busca también otras apariciones del mismo dato o término que la auditoría no reportó y anótalas en el hallazgo; se tratan al planificar los parches.

### A3. Agrupar por causa raíz

Agrupa los hallazgos confirmados y parciales que tengan **la misma causa raíz**: un mismo dato, término o referencia con varias versiones. Varios hallazgos con una sola causa se resuelven con una sola decisión. Cada grupo recibe un ID (G-01…) y una línea que dice su causa raíz ("El plazo de pago del auxilio aparece como 15 y como 30 días hábiles"). Un hallazgo sin otro con su misma causa forma su propio grupo.

Los duplicados no forman grupo: van con el hallazgo al que duplican y comparten su resultado.

Registra además dos relaciones **entre grupos**, sin fusionarlos, para que cada uno se pueda ajustar por separado:
- **Mismo texto**: sus parches tocarían el mismo fragmento. Esos cambios irán en un único parche que lleva las decisiones de ambos grupos (C1).
- **Dependencia**: lo que se decida en un grupo determina cómo se corrige el otro. Decide primero el grupo del que depende el otro; en un ajuste, revisa los dependientes.

### A4. Clasificar cada grupo

**Gravedad**:
- **crítica**: lleva a una acción equivocada con consecuencias (cifras, plazos, montos, obligaciones, responsables, requisitos legales o de seguridad).
- **alta**: una contradicción o ambigüedad que obliga a adivinar en un punto importante.
- **media**: confunde, pero se resuelve con el contexto (términos inconsistentes, referencias rotas).
- **baja**: forma (numeración, formato, erratas que no cambian el sentido).

**Extensión**: **puntual** (una frase o celda), **local** (una sección) o **transversal** (varias secciones o un dato repetido).

**Resolución**:
- **directa**: hay una sola corrección razonable (errata, referencia a una sección que existe con otro número).
- **con decisión**: hay más de una corrección razonable.
- **edición manual**: solo en el modo ajuste, para una edición que la persona hizo a mano en el corregido y se conserva (paso 2 del modo ajuste). No sale de A4.

Conserva la gravedad que asignó la auditoría como referencia y registra cuándo la cambias. La gravedad fija el orden de trabajo; la extensión indica cuánto cuidado necesita la validación del parche.

---

## Fase B — Decidir

Todos los grupos reciben una decisión (D-01…), para que la persona pueda ajustarlos por su ID. Las de resolución directa no necesitan B1, porque no hay opciones que formular. De B2 aplican la confianza, la regla de `[PENDIENTE: definir …]` y los criterios de "Revisar primero", con estas reglas propias:
- **Fundamento**: el nivel de autoridad que respalda la corrección, si hay uno (la definición de §3 para un término). Si no lo hay, la evidencia que la hace única: la sección existe con otro número, la palabra bien escrita aparece en otro punto del documento. Una decisión directa nunca usa el nivel 5, porque no hay opciones que comparar.
- **Confianza**: alta si el propio documento comprueba esa única corrección; media si hace falta inferirla.

Se registran en forma breve (B3). Las demás siguen B1 a B3 completos.

### B1. Formular la decisión

Escribe una pregunta cerrada con 2 a 4 opciones. Cada opción lleva su evidencia (citas con sección y línea) y lo que arrastra (qué más cambia si se elige). Incluye "no corregir" solo si es una opción real.

### B2. Resolver con el orden de autoridad

Elige la opción mejor respaldada por la primera fuente que la resuelva:

1. **Indicaciones de la persona**, en la solicitud o en sus respuestas a las preguntas iniciales.
2. **Fuentes de verdad** que haya entregado.
3. **Lo que el propio documento declara o permite inferir que manda**: cláusulas de prevalencia ("en caso de discrepancia prevalece el anexo"), la sección de definiciones para los términos, las secciones normativas sobre los ejemplos y resúmenes, la sección más específica sobre la general, el control de cambios para saber qué es lo más reciente.
4. **La recomendación de la auditoría**, si no contradice lo anterior.
5. **Menor impacto**: la opción que cambia menos texto y menos significado. No se aplica a los grupos de gravedad crítica.

**Empate**: dos o más opciones tienen el mismo respaldo en el nivel más alto que las distingue de las demás. En un grupo que no es crítico, decide el nivel 5. Si el nivel 5 tampoco las distingue (cambian lo mismo), no elijas: aplica la regla de `[PENDIENTE]` de los grupos críticos, descrita a continuación.

Que un valor aparezca más veces no lo hace correcto: suele indicar que se copió. El menor impacto tiende a favorecer al valor más repetido, así que en datos críticos equivale a decidir por conteo. Por eso, si un grupo de gravedad crítica no se resuelve con los niveles 1 a 4, no elijas entre los valores. Cada aparición del dato recibe un parche con `[PENDIENTE: <valor A> o <valor B>, ver D-xx]`, para que el lector vea las dos versiones. La elección se registra como "pendiente: ninguna fuente decide", con las opciones completas y su evidencia, para que la persona elija con una instrucción como `D-01: elegir la opción B`. La confianza es baja y el hallazgo queda con resultado "pendiente".

**Confianza**:
- **alta**: resuelta por los niveles 1 a 3 con una declaración explícita que nombra el caso, o decisión directa cuya única corrección comprueba el propio documento.
- **media**: inferencia razonable a partir de los niveles 1 a 4, sin una declaración explícita, o decisión directa que exige inferir la corrección.
- **baja**: resuelta por el nivel 5, o empate que termina en `[PENDIENTE]`.

Si corregir exige un dato que ni el documento ni las fuentes contienen (un responsable, una cifra, una fecha), no lo inventes. Inserta un marcador visible, `[PENDIENTE: definir <qué>]`, y deja la confianza en baja. El hallazgo tendrá resultado "pendiente".

**Revisar primero.** Van a esa sección del registro: las decisiones de gravedad crítica sin confianza alta, todas las de confianza baja y todas las que insertan un `[PENDIENTE]`.

### B3. Registrar y validar

Registra cada decisión con la plantilla de `references/formatos.md`:
- **con decisión**: pregunta, opciones con evidencia, elección, fundamento (qué nivel de autoridad la resolvió), confianza, qué pasa si está mal, origen y parches;
- **directa** y **edición manual**: forma breve, con la corrección, el fundamento, la confianza, el origen y los parches. No llevan opciones porque solo hay una corrección razonable o la hizo la persona.

Después compara todas las decisiones entre sí, también las breves: dos decisiones no pueden suponer hechos incompatibles (D-01 trata §4 como la que manda y D-03 la contradice). Si lo hacen, corrige una y deja constancia.

---

## Fase C — Corregir

### C1. Planificar los parches

Escribe `<base>.parches.json` según `references/formatos.md`. Reglas:

- **Copia "buscar" del original**, leyendo el archivo con Read o `grep`; no lo reescribas de memoria ni lo copies de la auditoría, porque basta un espacio distinto para que no coincida. Hazlo lo bastante largo para que sea único: una oración completa o una fila de tabla.
- **Cambio mínimo**: conserva la redacción vecina y la estructura Markdown (mismo número de columnas en las tablas, mismos marcadores de lista, mismos niveles de título).
- **Propagación**: por cada dato, término o referencia que cambie, busca en todo el original sus variantes ("15 días", "quince días", "15 días hábiles", el singular, el plural, la mayúscula inicial y los sinónimos del término) y cubre con un parche cada aparición que deba cambiar, incluidas las que la auditoría no reportó. Indícalo en la nota del parche ("aparición no reportada"). Deja sin cambiar las menciones que deban conservar el valor antiguo, como el historial de versiones, y anótalo.
- **Coincidencia "todas"** solo cuando todas las apariciones deben cambiar igual, sin excepciones. Busca palabras completas: "empleado" no coincide dentro de "empleados", así que usa un parche por forma (singular, plural, mayúscula inicial). Fija `esperado` con `aplicar_parches.py ORIGINAL --contar "texto"`, en la columna "palabra completa". Si alguna aparición debe conservarse, no uses "todas": haz un parche `unica` por cada aparición que cambia.
- **Mismo texto**: si dos grupos tocan el mismo fragmento, escribe un solo parche con las decisiones y los hallazgos de ambos.
- **Títulos renombrados**: actualiza también los enlaces internos (`#ancla`) y las referencias cruzadas que apunten a ellos.
- Un parche puede resolver varios hallazgos, y un hallazgo puede necesitar varios parches.

### C2. Validar el plan

Ejecuta la comprobación, que revisa los campos obligatorios, que cada texto sea único, el número de apariciones y los solapamientos:

```bash
python3 <ruta-de-la-skill>/scripts/aplicar_parches.py ORIGINAL.md BASE.parches.json --comprobar
```

Luego comprueba tú lo que el script no puede ver:
- **Cobertura**: cada hallazgo confirmado o parcial tiene al menos un parche, o una decisión explícita de no corregirlo.
- **Propagación**: con `--contar`, los valores antiguos solo aparecen donde deben quedar.
- **Efectos colaterales**: lee cada reemplazo con la oración anterior y la siguiente. Revisa la concordancia de género y número, la numeración y que no cambie el sentido del texto vecino.
- **Fidelidad**: cada parche implementa exactamente sus decisiones.

Corrige `parches.json` y repite hasta que todo esté limpio.

### C3. Aplicar

```bash
python3 <ruta-de-la-skill>/scripts/aplicar_parches.py ORIGINAL.md BASE.parches.json \
  --salida BASE.corregido.md --diff <carpeta-de-trabajo>/cambios.diff
```

El script conserva el final de cada línea del original y se niega a escribir sobre el original o sobre los parches. No edites el corregido a mano: cualquier cambio va como parche, para que el modo ajuste pueda reproducirlo.

---

## Fase D — Cerrar

### D1. Comprobar el resultado

- **Cada hallazgo**: relee su ubicación en el corregido y asígnale un resultado con una línea de comprobación:
  - **resuelto**;
  - **parcialmente resuelto**: se corrigió una parte; di cuál falta;
  - **pendiente**: queda un `[PENDIENTE]` o no se pudo resolver tras la ronda de corrección; di por qué;
  - **no corregido**: el problema existe, pero su decisión fue no corregirlo (por la skill o por instrucción de la persona); di qué decisión;
  - **no aplica**: su diagnóstico no fue confirmado ni parcial.

  Los duplicados toman el resultado del hallazgo al que duplican, cualquiera que sea (también "no aplica"), y se cuentan en esa columna del resumen.
- **Propagación**: cuenta en el corregido los valores y términos antiguos con `--contar` y anota el resultado ("'15 días hábiles': 0 apariciones").
- **Coherencia de lo tocado**: cada dato que cambió tiene ahora un solo valor en todo el documento, salvo los `[PENDIENTE]` y las excepciones que la persona pidió en un ajuste, que se anotan.
- **Regresiones**: revisa el diff; no debe haber cambios fuera de lo planificado.

Si algo falla, haz una sola ronda de corrección (ajusta `parches.json` y vuelve a aplicar desde el original). Lo que siga sin resolver queda como pendiente, con su motivo.

### D2. Entregar

Escribe `<base>.decisiones.md` con la plantilla y completa la clave `registro` de `<base>.parches.json` (hallazgos, grupos y decisiones; ver `references/formatos.md`), para que un ajuste pueda reconstruir el registro si se pierde. El script no lee esa clave, así que no hace falta volver a aplicar. Entrega los archivos de salida. El mensaje final es breve:
- cuántos hallazgos tienen cada resultado: resueltos, parcialmente resueltos, pendientes, no corregidos y no aplican, con el motivo de los que no aplican en una frase;
- cuántas decisiones están en "Revisar primero";
- las advertencias, si las hay: supuestos aplicados sin respuesta, conversión del documento a Markdown y ediciones manuales que no se pudieron detectar;
- un ejemplo de cómo ajustar una decisión.

---

## Modo ajuste

Se activa cuando la persona pide cambiar algo de una corrección anterior, por ID (propio o de la auditoría) o por contenido:
- `D-03: elegir la opción B`
- `H-12: no corregir` (o `A-07: no corregir`, con el ID de la auditoría; `auditoría H-07: no corregir` si sus ID tienen la forma de los de la skill)
- `P-07: reemplazar por "colaborador"`
- `El plazo correcto es 20 días hábiles`
- `H-04: corregir` (para un hallazgo que la skill diagnosticó como falso positivo, duplicado, ya corregido, fuera de alcance, no ubicable o incompleto)

1. **Reúne las entradas**: el documento original, `<base>.parches.json`, `<base>.decisiones.md` y `<base>.corregido.md`; la auditoría ayuda, pero no es imprescindible. Regenera el corregido en la carpeta de trabajo desde el original y los parches, y compáralo con `<base>.corregido.md` para detectar ediciones manuales. Interpreta cada instrucción y relaciónala con los ID que afecta; si viene por contenido, busca la decisión que la gobierna. Evalúa entonces las causas de pregunta del ajuste ([Preguntas: solo al inicio](#preguntas-solo-al-inicio)).
2. **Integra las ediciones manuales**, si las hay y se conservan. Registra una decisión nueva por edición, con resolución "edición manual", origen `edicion-manual`, confianza alta y el fragmento antes y después como evidencia. Para cada fragmento editado:
   - si no toca ningún parche activo, crea un parche nuevo con origen `edicion-manual`, `hallazgos: []` y la nueva decisión;
   - si se solapa con un parche activo, márcalo `anulado` y crea uno nuevo que reemplace el texto del original por el texto editado, con los hallazgos y las decisiones del anulado más la nueva decisión, y la nota "reemplaza a P-xx".
3. **Actualiza las decisiones afectadas.** Registra la nueva elección con origen "persona", confianza alta y la fecha, y conserva la anterior en el historial. La instrucción de la persona es la máxima autoridad y basta como evidencia. Según el tipo de instrucción:
   - **Un valor propio para el dato** ("el plazo es 20 días"): la elección es "Otra (persona): <valor>" y se propaga a todas las apariciones, como en C1.
   - **El texto de un parche** (`P-07: reemplazar por …`): primero comprueba si el texto nuevo solo cambia la redacción o también el dato, término o referencia que la decisión unificó. Si cambia el dato, la instrucción es ambigua (preguntas del ajuste, causa 3), tenga la decisión uno o varios parches. Si solo cambia la redacción, se aplica solo a ese parche: si la decisión no tiene otros parches, la elección es "Otra (persona): <texto>"; si tiene otros, la elección no cambia y la decisión gana la línea `- **Excepción (persona):** P-xx: <texto>`. Si la persona respondió a la pregunta que quería cambiar todo el dato, se trata como un valor propio (punto anterior); si quería solo esa ubicación, se aplica a ese parche y la decisión gana la línea `- **Excepción (persona):** P-xx: <texto>; el dato conserva dos valores`.
   - **Corregir un hallazgo** (`H-04: corregir`): el diagnóstico pasa a "confirmado (persona)" y el anterior queda en el historial. Rehaz A3 y A4 para ese hallazgo: se une al grupo que tenga su misma causa raíz o forma uno nuevo con una decisión nueva (origen "persona"). La corrección sale del hallazgo, de su corrección sugerida o del documento; si es "fuera de alcance", solo del texto que dé la persona. Si no se puede deducir, la instrucción es ambigua (causa 3). Si era un duplicado, deja de heredar el resultado y se trata como un hallazgo más de su grupo.
   - **No corregir una decisión**, o un hallazgo que forma solo su grupo: la elección es "no corregir", sus parches se anulan y sus hallazgos pasan a resultado "no corregido". Si la persona respondió que solo quería excluir una ubicación de un grupo, se anulan o rehacen solo los parches de esa ubicación. Ese hallazgo queda "no corregido" y la decisión gana la línea `- **Excepción (persona):** H-xx no se corrige; el dato conserva dos valores`.
4. **Recalcula los parches.** No modifiques un parche activo: márcalo `"estado": "anulado"` y crea otro con un ID nuevo, origen `persona` y la nota "reemplaza a P-xx". Así el registro conserva qué se aplicó antes. Si un parche anulado cubría también hallazgos o decisiones que no cambian, por ejemplo un parche de "mismo texto" de dos grupos, el parche nuevo los sigue cubriendo y conserva lo que esas decisiones cambiaban. Revisa los grupos con dependencia (A3): un cambio de decisión puede arrastrar otros. Registra esas consecuencias.
5. **Repite C2, C3 y D1** desde el original y actualiza el registro: decisiones, parches, resultado, resumen e "Historial de ajustes", y también la clave `registro` de `parches.json`. Termina con D2: el mensaje final dice qué instrucciones se aplicaron, cuáles no y por qué.
