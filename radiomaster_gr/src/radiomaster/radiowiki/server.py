"""MCP server `radiowiki`: simple RAG over References_docs (BM25).

Run: python -m radiomaster.radiowiki.server
"""
from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from radiomaster.common.audit import audited
from radiomaster.radiowiki import index as ix

S = "radiowiki"
mcp = FastMCP("radiowiki", instructions=(
    "RadioWiki-GR knowledge base (References_docs: FM stereo pipeline spec for Colombia, ITU-R "
    "recommendations, RadioMaster papers and workflow). Ground every plan in it: search_wiki with "
    "specific terms (Spanish and English both work), read neighbours with get_chunk, and cite the "
    "chunk ids/sources as Evidence."))
_IDX: ix.Index | None = None


def _idx() -> ix.Index:
    global _IDX
    if _IDX is None:
        _IDX = ix.Index()
    return _IDX


@mcp.tool()
@audited(S)
def search_wiki(query: str, k: int = 5, source: str = "") -> dict:
    """BM25 search. `source` filters by a substring of the file path
    (e.g. 'Pipeline_FM', 'BS.412', 'From Intent'). Returns chunks with id, score,
    source, heading and text."""
    return {"ok": True, "query": query, "results": _idx().search(query, k, source)}


@mcp.tool()
@audited(S)
def get_chunk(chunk_id: str, context: int = 1) -> dict:
    """A chunk plus `context` neighbouring chunks of the same document."""
    return {"ok": True, "chunks": _idx().neighbours(chunk_id, context)}


@mcp.tool()
@audited(S)
def list_sources() -> dict:
    """Indexed documents, chunk counts and build time."""
    d = _idx().d
    return {"ok": True, "built": d["built"], "chunks": d["N"], "sources": d["sources"]}


@mcp.tool()
@audited(S)
def rebuild_index() -> dict:
    """Re-index the sources listed in config/radiowiki.yaml (after adding documents)."""
    global _IDX
    r = ix.build()
    _IDX = None
    return {"ok": True, **r}


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
