#!/usr/bin/env python3
"""Integrity and navigation tool for Context_Baseline/.

Usage (from any directory):
  python3 Context_Baseline/_meta/verify_context.py            # integrity report
  python3 Context_Baseline/_meta/verify_context.py --rebuild 00 OUT.md
        # writes the monolithic document reassembled from its sections
  python3 Context_Baseline/_meta/verify_context.py --locate 00 266
        # maps a line number of the original monolithic file to section file + line

Keys of sectioned documents: 00, zX.
The manifest (_meta/sectioning_manifest.json) records the state at the
reorganization of 2026-12-09. MODIFIED means the file changed after that date;
it is not an error by itself, but it must match a controlled change (CONTEXT_INDEX.md §7).
"""
import hashlib, json, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = json.load(open(os.path.join(BASE, "_meta", "sectioning_manifest.json"), encoding="utf-8"))
END = "-->\n\n"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def section_body(path):
    t = open(path, encoding="utf-8", newline="").read()
    i = t.find(END)
    if i < 0:
        raise SystemExit(f"cabecera CONTEXT-SECTION no encontrada en {path}")
    return t[:i + len(END)], t[i + len(END):]


def rebuild(key):
    sp = MAN["splits"][key]
    return "".join(section_body(os.path.join(BASE, sp["dir"], s["file"]))[1] for s in sp["sections"])


def report():
    bad = 0
    print("== Archivos completos (movidos/renombrados)")
    for m in MAN["moves"]:
        p = os.path.join(BASE, m["to"])
        if not os.path.exists(p):
            print(f"  MISSING   {m['to']}"); bad += 1; continue
        st = "INTACT  " if sha(open(p, "rb").read()) == m["sha256"] else "MODIFIED"
        print(f"  {st}  {m['to']}")
    for key, sp in MAN["splits"].items():
        print(f"== Documento seccionado {key} ({sp['dir']})")
        if not os.path.exists(os.path.join(BASE, sp["dir"], sp["mother"])):
            print(f"  MISSING   documento madre {sp['mother']}"); bad += 1
        for s in sp["sections"]:
            p = os.path.join(BASE, sp["dir"], s["file"])
            if not os.path.exists(p):
                print(f"  MISSING   {s['file']}"); bad += 1; continue
            st = "INTACT  " if sha(section_body(p)[1].encode()) == s["sha256_body"] else "MODIFIED"
            print(f"  {st}  {s['file']}  (orig. líneas {s['orig_lines'][0]}-{s['orig_lines'][1]})")
        same = sha(rebuild(key).encode()) == sp["original_sha256"]
        print(f"  reconstrucción == original \"{sp['original_file']}\": {'SÍ' if same else 'NO (hay secciones modificadas)'}")
    # every file must be referenced from CONTEXT_INDEX.md
    idx_path = os.path.join(BASE, "CONTEXT_INDEX.md")
    idx = open(idx_path, encoding="utf-8").read() if os.path.exists(idx_path) else ""
    print("== Cobertura del índice (CONTEXT_INDEX.md)")
    missing = []
    for d, _, fs in os.walk(BASE):
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), BASE)
            if rel == "CONTEXT_INDEX.md" or "/sections/" in rel.replace(os.sep, "/") or "__pycache__" in rel:
                continue
            if os.path.basename(rel) not in idx:
                missing.append(rel)
    for r in missing:
        print(f"  NO INDEXADO  {r}")
    if not missing:
        print("  todos los archivos (salvo secciones, cubiertas por su documento madre) están referenciados")
    bad += len(missing)
    print(f"VERDICT: {'PASS' if bad == 0 else 'FAIL'}")
    return 0 if bad == 0 else 1


def locate(key, line):
    sp = MAN["splits"][key]
    for s in sp["sections"]:
        a, b = s["orig_lines"]
        if a <= line <= b:
            hdr, _ = section_body(os.path.join(BASE, sp["dir"], s["file"]))
            off = hdr.count("\n")
            print(f"{sp['dir']}/{s['file']}:{line - a + 1 + off}")
            return 0
    raise SystemExit(f"línea fuera de rango (1-{sp['original_lines']})")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(report())
    if a[0] == "--rebuild" and len(a) == 3:
        open(a[2], "w", encoding="utf-8", newline="").write(rebuild(a[1])); sys.exit(0)
    if a[0] == "--locate" and len(a) == 3:
        sys.exit(locate(a[1], int(a[2])))
    print(__doc__); sys.exit(2)
