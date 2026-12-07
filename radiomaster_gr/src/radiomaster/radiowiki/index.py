"""RadioWiki-GR: a deliberately simple RAG index.

Text extraction (markdown as-is minus embedded base64 images; PDF via pdftotext)
-> heading-aware chunks -> BM25 (pure Python, no extra deps). The index is a
JSON file in runtime/index/. Dense embeddings / reranking are pending.

Build:  python -m radiomaster.radiowiki.index
"""
from __future__ import annotations

import json
import math
import re
import subprocess
import time
import unicodedata
from collections import Counter
from pathlib import Path

import yaml

from radiomaster.common import paths

CFG_FILE = paths.CONFIG / "radiowiki.yaml"
INDEX_FILE = paths.INDEX / "radiowiki_bm25.json"

STOP = set("""a al algo como con de del el ella en entre es esta este esto la las lo los
mas o para pero por que se si sin sobre su sus un una uno y ya son ser fue han
the a an and are as at be by for from has have in is it its of on or that the this
to was were which with not can may shall should will these those than then there""".split())
_IMG = re.compile(r"!\[[^\]]*\]\(data:[^)]*\)")
_TOKEN = re.compile(r"[a-z0-9]+(?:[.\-][a-z0-9]+)*")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def tokenize(s: str) -> list[str]:
    return [t for t in _TOKEN.findall(norm(s)) if t not in STOP and len(t) > 1]


def _pdf_text(p: Path) -> str:
    r = subprocess.run(["pdftotext", "-enc", "UTF-8", str(p), "-"], capture_output=True, text=True, timeout=120)
    return r.stdout


def _chunks(text: str, size: int, overlap: int):
    """Split on markdown headings, then pack paragraphs into ~size chars."""
    heading = ""
    buf = ""
    for para in re.split(r"\n\s*\n", text):
        para = para.strip()
        if not para:
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", para)
        if m:
            if buf:
                yield heading, buf
                buf = ""
            heading = m.group(2)[:120]
            para = para[m.end():].strip()
            if not para:
                continue
        if len(buf) + len(para) > size and buf:
            yield heading, buf
            buf = buf[-overlap:] + "\n" + para
        else:
            buf = (buf + "\n\n" + para) if buf else para
        while len(buf) > 2 * size:          # very long paragraph (pdftotext output)
            yield heading, buf[:size]
            buf = buf[size - overlap:]
    if buf:
        yield heading, buf


def collect_files(cfg: dict) -> list[Path]:
    exts = set(cfg.get("extensions", [".md", ".pdf"]))
    excl = [paths.PROJECT_ROOT / e for e in cfg.get("exclude", [])]
    files = []
    for src in cfg["sources"]:
        root = paths.PROJECT_ROOT / src
        for p in sorted(root.rglob("*")):
            if p.is_file() and p.suffix.lower() in exts and not any(e in p.parents for e in excl):
                files.append(p)
    if cfg.get("prefer_markdown_over_pdf", True):
        md_stems = {p.stem for p in files if p.suffix == ".md"}
        files = [p for p in files if not (p.suffix == ".pdf" and p.stem in md_stems)]
    return files


def build() -> dict:
    cfg = yaml.safe_load(CFG_FILE.read_text())
    t0 = time.time()
    chunks, sources = [], []
    for p in collect_files(cfg):
        raw = _pdf_text(p) if p.suffix.lower() == ".pdf" else p.read_text(errors="replace")
        raw = _IMG.sub("", raw)
        raw = re.sub(r"<[^>]{1,200}>", " ", raw)        # stray html tags
        rel = str(p.relative_to(paths.PROJECT_ROOT))
        n0 = len(chunks)
        for i, (h, txt) in enumerate(_chunks(raw, cfg["chunk_chars"], cfg["overlap_chars"])):
            if len(txt.strip()) < 80:
                continue
            chunks.append({"id": f"c{len(chunks)}", "source": rel, "heading": h, "seq": i, "text": txt})
        sources.append({"source": rel, "chunks": len(chunks) - n0, "chars": len(raw)})
    df = Counter()
    for c in chunks:
        toks = tokenize(c["heading"] + " " + c["text"])
        c["tf"] = dict(Counter(toks))
        c["len"] = len(toks)
        df.update(set(toks))
    paths.ensure_dirs()
    idx = {"built": time.strftime("%Y-%m-%dT%H:%M:%S"), "config": cfg, "sources": sources,
           "N": len(chunks), "avgdl": sum(c["len"] for c in chunks) / max(1, len(chunks)),
           "df": dict(df), "chunks": chunks}
    INDEX_FILE.write_text(json.dumps(idx))
    return {"chunks": len(chunks), "sources": sources, "seconds": round(time.time() - t0, 1),
            "index_file": str(INDEX_FILE)}


class Index:
    def __init__(self) -> None:
        if not INDEX_FILE.exists():
            build()
        d = json.loads(INDEX_FILE.read_text())
        self.d, self.chunks, self.df, self.N, self.avgdl = d, d["chunks"], d["df"], d["N"], d["avgdl"]
        self.by_id = {c["id"]: c for c in self.chunks}

    def search(self, query: str, k: int = 5, source: str = "", k1: float = 1.5, b: float = 0.75) -> list[dict]:
        q = tokenize(query)
        scores = []
        for c in self.chunks:
            if source and source.lower() not in c["source"].lower():
                continue
            s = 0.0
            for t in q:
                f = c["tf"].get(t)
                if not f:
                    continue
                idf = math.log(1 + (self.N - self.df[t] + 0.5) / (self.df[t] + 0.5))
                s += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * c["len"] / self.avgdl))
            if s > 0:
                scores.append((s, c))
        scores.sort(key=lambda x: -x[0])
        return [{"id": c["id"], "score": round(s, 2), "source": c["source"], "heading": c["heading"],
                 "text": c["text"][:1600]} for s, c in scores[:k]]

    def neighbours(self, chunk_id: str, context: int = 1) -> list[dict]:
        c = self.by_id[chunk_id]
        same = [x for x in self.chunks if x["source"] == c["source"]]
        i = same.index(c)
        return [{"id": x["id"], "source": x["source"], "heading": x["heading"], "text": x["text"]}
                for x in same[max(0, i - context): i + context + 1]]


if __name__ == "__main__":
    print(json.dumps(build(), indent=2))
