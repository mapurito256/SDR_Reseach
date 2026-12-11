#!/usr/bin/env python3
"""Aplica un archivo de parches (parches.json) a un documento Markdown original.

El documento original nunca se modifica: el resultado se escribe en otro archivo,
y el script se niega a escribir sobre el original o sobre el archivo de parches.
Antes de escribir nada, comprueba todos los parches activos:

  - "id" único y no vacío; "buscar" no vacío; "reemplazar" presente;
  - "decisiones" con al menos un ID y "hallazgos" como lista (vacía solo si
    "origen" es "edicion-manual");
  - coincidencia "unica": el texto de "buscar" aparece exactamente una vez
    (como subcadena);
  - coincidencia "todas": aparece exactamente "esperado" veces (entero >= 1),
    contando solo palabras completas: "empleado" no coincide dentro de "empleados";
  - ningún par de parches toca el mismo texto (solapamiento).

Si algo falla, informa el problema y no escribe ningún archivo.
Los parches con "estado": "anulado" se ignoran (sirven para el modo ajuste).

Los finales de línea del original se conservan línea por línea, también en
archivos que mezclan CRLF y LF. Escribe los saltos de línea de "buscar" y
"reemplazar" como \\n: el script encuentra el texto aunque el original use CRLF,
y escribe los saltos del reemplazo con el final de línea que el original usa en
ese punto (también cuando "buscar" ocupa una sola línea y "reemplazar" inserta
líneas nuevas).

Por compatibilidad, acepta también los nombres anteriores de los campos:
"modo" o "alcance" en lugar de "coincidencia", y "decision" en lugar de
"decisiones".

Uso:
  aplicar_parches.py ORIGINAL.md --contar "texto" [--contar "otro"]
  aplicar_parches.py ORIGINAL.md PARCHES.json --comprobar
  aplicar_parches.py ORIGINAL.md PARCHES.json --salida CORREGIDO.md [--diff CAMBIOS.diff]

--contar muestra cuántas veces aparece un texto (como subcadena y como palabra
completa) y en qué líneas; úsalo para fijar "esperado" con coincidencia "todas".

Códigos de salida: 0 todo bien, 1 errores en los parches, 2 error de uso,
lectura o escritura.
"""
import argparse
import difflib
import json
import os
import re
import sys

ORIGENES = ("skill", "persona", "edicion-manual")


def leer_documento(ruta):
    with open(ruta, "r", encoding="utf-8", newline="") as f:
        texto = f.read()
    bom = texto.startswith("﻿")
    return (texto[1:] if bom else texto), bom


def variantes(buscar):
    """Formas de "buscar" a probar: tal cual y, si tiene saltos LF, con CRLF."""
    formas = [buscar]
    if "\n" in buscar and "\r\n" not in buscar:
        formas.append(buscar.replace("\n", "\r\n"))
    return formas


def fin_de_linea(texto, indice):
    """Final de línea que usa el original en la línea donde empieza indice."""
    j = texto.find("\n", indice)
    if j < 0:
        j = texto.rfind("\n", 0, indice)
    if j < 0:
        return "\n"
    return "\r\n" if j > 0 and texto[j - 1] == "\r" else "\n"


def con_fin_de_linea(reemplazar, eol):
    return reemplazar.replace("\r\n", "\n").replace("\n", eol)


def patron_palabra(texto):
    izq = r"(?<!\w)" if re.match(r"\w", texto[0]) else ""
    der = r"(?!\w)" if re.match(r"\w", texto[-1]) else ""
    return re.compile(izq + re.escape(texto) + der)


def apariciones(texto, patron, palabra_completa):
    """Posiciones (inicio, fin) de las apariciones no solapadas de patron."""
    if palabra_completa:
        return [(m.start(), m.end()) for m in patron_palabra(patron).finditer(texto)]
    pos, encontradas = 0, []
    while True:
        i = texto.find(patron, pos)
        if i < 0:
            return encontradas
        encontradas.append((i, i + len(patron)))
        pos = i + len(patron)


def linea_de(texto, indice):
    return texto.count("\n", 0, indice) + 1


def pista_espacios(texto, patron):
    """Si el patrón coincide al ignorar diferencias de espacios, devuelve la línea."""
    partes = [re.escape(p) for p in patron.split()]
    if not partes:
        return None
    m = re.search(r"\s+".join(partes), texto)
    return linea_de(texto, m.start()) if m else None


def lista_de_ids(valor):
    if isinstance(valor, str):
        valor = [valor]
    if not isinstance(valor, list) or not all(isinstance(v, str) and v.strip() for v in valor):
        return None
    return valor


def comprobar(texto, parches):
    errores, avisos, tramos, informe = [], [], [], []
    ids = set()
    for n, p in enumerate(parches, 1):
        if not isinstance(p, dict):
            errores.append(f"parche #{n}: no es un objeto JSON")
            continue
        pid = p.get("id")
        if not isinstance(pid, str) or not pid.strip():
            errores.append(f"parche #{n}: falta 'id'")
            pid = f"(parche #{n})"
        elif pid in ids:
            errores.append(f"{pid}: id repetido")
        ids.add(pid)
        if p.get("estado", "activo") == "anulado":
            informe.append(f"{pid}: anulado, se omite")
            continue
        if p.get("estado", "activo") != "activo":
            errores.append(f"{pid}: estado '{p.get('estado')}' no válido (usa 'activo' o 'anulado')")
            continue

        origen = p.get("origen", "skill")
        if origen not in ORIGENES:
            errores.append(f"{pid}: origen '{origen}' no válido (usa {', '.join(ORIGENES)})")
        decisiones = lista_de_ids(p.get("decisiones", p.get("decision")))
        if not decisiones:
            errores.append(f"{pid}: falta 'decisiones' (lista con al menos un ID D-)")
        hallazgos = p.get("hallazgos")
        if not isinstance(hallazgos, list) or not all(isinstance(h, str) and h.strip() for h in hallazgos):
            errores.append(f"{pid}: 'hallazgos' debe ser una lista de IDs")
        elif not hallazgos and origen != "edicion-manual":
            errores.append(f"{pid}: 'hallazgos' está vacío; solo se permite con origen 'edicion-manual'")

        buscar = p.get("buscar", "")
        reemplazar = p.get("reemplazar")
        coincidencia = p.get("coincidencia", p.get("modo", p.get("alcance", "unica")))
        if not isinstance(buscar, str) or not buscar:
            errores.append(f"{pid}: 'buscar' está vacío")
            continue
        if not isinstance(reemplazar, str):
            errores.append(f"{pid}: falta 'reemplazar' (usa \"\" para borrar)")
            continue
        if buscar == reemplazar:
            avisos.append(f"{pid}: 'buscar' y 'reemplazar' son iguales; el parche no cambia nada")
        if coincidencia not in ("unica", "todas"):
            errores.append(f"{pid}: coincidencia '{coincidencia}' no válida (usa 'unica' o 'todas')")
            continue

        encontrados = []
        for b in variantes(buscar):
            encontrados += [(i, f, con_fin_de_linea(reemplazar, fin_de_linea(texto, i)))
                            for i, f in apariciones(texto, b, coincidencia == "todas")]
        encontrados.sort()
        lineas = [linea_de(texto, i) for i, _, _ in encontrados]

        if coincidencia == "unica":
            if not encontrados:
                linea = pista_espacios(texto, buscar)
                extra = (f"; coincide si se ignoran espacios en la línea {linea}: copia el texto exacto"
                         if linea else "")
                errores.append(f"{pid}: el texto de 'buscar' no aparece en el original{extra}")
                continue
            if len(encontrados) > 1:
                errores.append(f"{pid}: el texto de 'buscar' aparece {len(encontrados)} veces "
                               f"(líneas {lineas}); amplíalo hasta que sea único o usa coincidencia 'todas'")
                continue
        else:
            esperado = p.get("esperado")
            if not isinstance(esperado, int) or isinstance(esperado, bool) or esperado < 1:
                errores.append(f"{pid}: coincidencia 'todas' necesita 'esperado', un entero mayor o igual a 1 "
                               "(cuéntalo con --contar)")
                continue
            if len(encontrados) != esperado:
                errores.append(f"{pid}: se esperaban {esperado} apariciones como palabra completa "
                               f"y hay {len(encontrados)} (líneas {lineas})")
                continue
        for i, f, r in encontrados:
            tramos.append((i, f, pid, r))
        informe.append(f"{pid}: OK, {len(encontrados)} aparición(es) en línea(s) {lineas}")

    tramos.sort()
    for a, b in zip(tramos, tramos[1:]):
        if b[0] < a[1]:
            errores.append(f"{a[2]} y {b[2]} se solapan cerca de la línea {linea_de(texto, b[0])}; "
                           "únelos en un solo parche (con las decisiones de ambos) o separa sus textos")
    return errores, avisos, tramos, informe


def aplicar(texto, tramos):
    salida, cursor = [], 0
    for inicio, fin, _, reemplazo in tramos:
        salida.append(texto[cursor:inicio])
        salida.append(reemplazo)
        cursor = fin
    salida.append(texto[cursor:])
    return "".join(salida)


def contar(texto, consultas):
    for q in consultas:
        sub = apariciones(texto, q, False)
        pal = apariciones(texto, q, True)
        print(f"'{q}': {len(sub)} como subcadena, {len(pal)} como palabra completa")
        for i, _ in pal:
            n = linea_de(texto, i)
            linea = texto.splitlines()[n - 1].strip()
            print(f"  l. {n}: {linea[:100]}")


def misma_ruta(a, b):
    try:
        return os.path.exists(a) and os.path.exists(b) and os.path.samefile(a, b)
    except OSError:
        return os.path.realpath(a) == os.path.realpath(b)


def main():
    ap = argparse.ArgumentParser(description="Aplica parches.json a un documento Markdown original.")
    ap.add_argument("original")
    ap.add_argument("parches", nargs="?")
    ap.add_argument("--salida", help="ruta del documento corregido")
    ap.add_argument("--diff", help="ruta donde guardar el diff unificado")
    ap.add_argument("--comprobar", action="store_true", help="solo comprueba; no escribe nada")
    ap.add_argument("--contar", action="append", metavar="TEXTO", help="cuenta apariciones de TEXTO")
    args = ap.parse_args()

    try:
        texto, bom = leer_documento(args.original)
    except (OSError, UnicodeDecodeError) as e:
        print(f"ERROR de lectura: {e}", file=sys.stderr)
        return 2

    if args.contar:
        contar(texto, args.contar)
        return 0
    if not args.parches:
        ap.error("indica el archivo de parches, o usa --contar")
    if not args.comprobar and not args.salida:
        ap.error("indica --salida o usa --comprobar")

    protegidos = [args.original, args.parches]
    for nombre, ruta in (("--salida", args.salida), ("--diff", args.diff)):
        if ruta and any(misma_ruta(ruta, p) for p in protegidos):
            print(f"ERROR: {nombre} apunta al original o al archivo de parches; elige otra ruta",
                  file=sys.stderr)
            return 2
        if ruta and not args.comprobar:
            carpeta = os.path.dirname(os.path.abspath(ruta))
            if not os.path.isdir(carpeta):
                print(f"ERROR: la carpeta de {nombre} no existe: {carpeta}", file=sys.stderr)
                return 2
    if args.salida and args.diff and os.path.abspath(args.salida) == os.path.abspath(args.diff):
        print("ERROR: --salida y --diff no pueden ser el mismo archivo", file=sys.stderr)
        return 2

    try:
        with open(args.parches, "r", encoding="utf-8") as f:
            datos = json.load(f)
    except (OSError, json.JSONDecodeError, UnicodeDecodeError) as e:
        print(f"ERROR de lectura: {e}", file=sys.stderr)
        return 2
    parches = datos.get("parches") if isinstance(datos, dict) else None
    if not isinstance(parches, list):
        print("ERROR: el JSON debe tener una lista 'parches'", file=sys.stderr)
        return 2

    errores, avisos, tramos, informe = comprobar(texto, parches)
    for linea in informe:
        print(linea)
    for a in avisos:
        print(f"AVISO {a}")
    if errores:
        for e in errores:
            print(f"ERROR {e}")
        print(f"\n{len(errores)} error(es). No se escribió ningún archivo.")
        return 1

    corregido = aplicar(texto, tramos)
    diff = list(difflib.unified_diff(
        texto.splitlines(keepends=True), corregido.splitlines(keepends=True),
        fromfile=args.original, tofile=args.salida or "corregido"))
    cambiadas = sum(1 for l in diff if l.startswith(("+", "-")) and not l.startswith(("+++", "---")))
    activos = len({t[2] for t in tramos})
    print(f"\n{activos} parche(s) válidos, {len(tramos)} reemplazo(s), {cambiadas} línea(s) de diff.")

    if args.comprobar:
        print("Comprobación correcta. No se escribió ningún archivo.")
        return 0
    try:
        with open(args.salida, "w", encoding="utf-8", newline="") as f:
            f.write(("﻿" if bom else "") + corregido)
        print(f"Documento corregido: {args.salida}")
        if args.diff:
            with open(args.diff, "w", encoding="utf-8", newline="") as f:
                f.writelines(diff)
            print(f"Diff: {args.diff}")
    except OSError as e:
        print(f"ERROR de escritura: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
