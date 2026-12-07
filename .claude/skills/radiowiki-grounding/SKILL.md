---
name: radiowiki-grounding
description: Cómo consultar RadioWiki-GR (RAG BM25 sobre References_docs vía MCP radiowiki) y convertir los resultados en el contexto estructurado del paper (Constraint / Parameter / Example / Evidence). Usar al planificar o cuando falte un requisito, un valor normativo o una referencia.
---

# Anclaje en RadioWiki-GR

RadioWiki es la memoria de dominio del entorno. Contiene la especificación FM estéreo para Colombia
(`Pipeline_FM_Estereo_SDR_Colombia`), las recomendaciones UIT-R (BS.412, BS.643, BS.644, SM.1268,
SM.328), los papers RadioMaster y DeepRadio, el resumen del flujo y la propuesta GR-MCP.

## Método

1. **Descompón la tarea en preguntas concretas**: cada parámetro que necesitas fijar
   (desviación, piloto, preénfasis, ancho de banda, tasas, método de medida…).
2. **Consulta con términos específicos**, en español o inglés. Usa `source` para acotar:
   `search_wiki(query="nivel del piloto 19 kHz", source="Pipeline_FM")`,
   `search_wiki(query="maximum frequency deviation measurement method", source="SM.1268")`.
3. **Lee el contexto alrededor** de los mejores resultados con `get_chunk(chunk_id, context=1)`.
4. **Contrasta fuentes**: si dos documentos difieren, regístralo; el requisito colombiano prima
   sobre el valor por defecto de software.
5. **Si RadioWiki no lo contiene, dilo** ("sin evidencia en RadioWiki") y marca el valor como
   *decisión de diseño*. No inventes una cita.

## Salida: `context.md` con cuatro secciones

```
## Constraint   (requisitos PHY/regulatorios, con valor y unidad)
- |Δf| ≤ 75 kHz — PTNRS-FM 5.1.2 — [c12] Pipeline_FM_Estereo_SDR_Colombia.md
## Parameter    (valores elegidos para esta tarea: tasa, portadora, niveles)
- samp_rate = 480 kS/s — decisión de diseño (MPX hasta 53 kHz + margen)
## Example      (bloques GNU Radio o estructura de pipeline sugerida, si la hay)
## Evidence     (lista de chunk ids + fuente + frase clave)
```

Clasifica cada valor como *requisito colombiano*, *especificación UIT*, *decisión de diseño* o
*resultado medido* (contrato del agente, §9 de la especificación FM).
