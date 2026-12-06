"""Sync the Learn Anything-style folders into knowledge-graph/data/graph.json.

Node types written here: RawArticle (raw/*.md, id "raw-<stem>"), SourceNote (source-notes/*.md),
EvergreenNote (evergreen/*.md). Edges: SUMMARIZES (SourceNote -> RawArticle),
SYNTHESIZES (EvergreenNote -> each input), SUPPORTS (note -> Concept, auto-linked from text), and the typed
links from evergreen frontmatter `links`: CORROBORATES (rel "supports"; SUPPORTS already means note -> Concept),
EXTENDS, CONTRADICTS, SUPERSEDES (EvergreenNote -> target note, with `why`).
Concept, ResearchQuestion, RELATED_TO, PART_OF edges are left as they are.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from note_links import flatten_prose_links  # noqa: linked mentions count as plain words for concept matching
from kg_lib import RAW_DIR, SRC_DIR, EVG_DIR, list_md, read_md, stem, evergreen_body, now_iso  # noqa
from pipeline.knowledge_ops import read_graph, save_graph  # noqa

MANAGED = {"RawArticle", "SourceNote", "EvergreenNote"}
TYPED_EDGE = {"supports": "CORROBORATES", "extends": "EXTENDS", "contradicts": "CONTRADICTS", "supersedes": "SUPERSEDES"}
DERIVED_EDGES = ("SUMMARIZES", "SYNTHESIZES") + tuple(TYPED_EDGE.values())
BANNED_CONCEPT_IDS = {"building-effective-agent", "building-effective-agents", "evergreen-note", "evergreen-notes",
                      "knowledge-representation", "zettelkasten"}


def collect():
    items = []
    for p in list_md(RAW_DIR):
        fm, body = read_md(p)
        st = stem(p)
        items.append({"id": "raw-" + st, "type": "RawArticle", "label": fm.get("title", st), "title": fm.get("title", st),
                      "url": fm.get("url"), "hash_sha256": fm.get("url_sha256"), "fetched_at": fm.get("fetched_at"),
                      "fetch_status": fm.get("fetch_status"), "domain": (fm.get("url") or "").split("/")[2] if "//" in (fm.get("url") or "") else "",
                      "path": f"raw/{st}.md", "_text": ""})
    for p in list_md(SRC_DIR):
        fm, body = read_md(p)
        st = stem(p)
        items.append({"id": st, "type": "SourceNote", "label": fm.get("title", st), "title": fm.get("title", st),
                      "raw": fm.get("raw"), "url": fm.get("url"), "created_at": fm.get("created_at"),
                      "updated_at": fm.get("updated_at"), "path": f"source-notes/{st}.md", "_text": body})
    for p in list_md(EVG_DIR):
        fm, body = read_md(p)
        st = stem(p)
        items.append({"id": st, "type": "EvergreenNote", "label": fm.get("title", st), "title": fm.get("title", st),
                      "slug": st, "inputs": fm.get("inputs") or [], "provenance_urls": fm.get("provenance_urls") or [],
                      "created_at": fm.get("created_at"), "updated_at": fm.get("updated_at"),
                      "refutation_status": fm.get("refutation_status", "untested"), "llm_verified": False,
                      "merged_from": fm.get("merged_from") or [], "path": f"evergreen/{st}.md",
                      **{k: fm[k] for k in ("links", "status", "superseded_by", "disputed_with") if fm.get(k)},
                      "_text": flatten_prose_links(evergreen_body(body))})
    return items


def run_sync():
    from pipeline.etl_pipeline import _mint_new_concepts, _extract_concept_links
    print("[sync] Syncing raw/, source-notes/, evergreen/ to graph.json...")
    g = read_graph()
    items = collect()
    ids = {i["id"] for i in items}
    dup = len(ids) != len(items)
    if dup:
        raise SystemExit("[sync] ERROR: duplicate node ids across folders")
    # drop managed nodes whose files are gone
    gone = {n["id"] for n in g["nodes"] if n.get("type") in MANAGED and n["id"] not in ids}
    if gone:
        g["nodes"] = [n for n in g["nodes"] if n["id"] not in gone]
        g["edges"] = [e for e in g["edges"] if e.get("source") not in gone and e.get("target") not in gone]
        print(f"  [remove] {len(gone)} nodes whose files are gone")
    notes = [(i["id"], i["title"], i["_text"]) for i in items if i["type"] != "RawArticle"]
    minted = _mint_new_concepts(g, notes)
    # auto-minted concepts must not be paper titles or note-system meta concepts
    bad = {n["id"] for n in g["nodes"] if n.get("type") == "Concept" and n.get("discovered")
           and n["id"] in BANNED_CONCEPT_IDS}
    if bad:
        g["nodes"] = [n for n in g["nodes"] if n["id"] not in bad]
        g["edges"] = [e for e in g["edges"] if e.get("source") not in bad and e.get("target") not in bad]
        minted -= len(bad)
    by_id = {n["id"]: n for n in g["nodes"]}
    added = 0
    for it in items:
        node = {k: v for k, v in it.items() if not k.startswith("_")}
        if it["id"] in by_id:
            for k in ("links", "status", "superseded_by", "disputed_with"):
                by_id[it["id"]].pop(k, None)  # re-derived from frontmatter every sync
            by_id[it["id"]].update(node)
        else:
            node["created_at"] = node.get("created_at") or now_iso()
            g["nodes"].append(node)
            by_id[it["id"]] = node
            added += 1
    # structural edges are re-derived from files every sync
    g["edges"] = [e for e in g["edges"] if e.get("type") not in DERIVED_EDGES]
    ekeys = {(e.get("type"), e.get("source"), e.get("target")) for e in g["edges"]}
    def add(t, s, d, **kw):
        if (t, s, d) not in ekeys and s in by_id and d in by_id and s != d:
            g["edges"].append({"type": t, "source": s, "target": d, **kw})
            ekeys.add((t, s, d))
            return 1
        return 0
    n_struct = 0
    for it in items:
        if it["type"] == "SourceNote" and it.get("raw"):
            n_struct += add("SUMMARIZES", it["id"], "raw-" + it["raw"])
        if it["type"] == "EvergreenNote":
            for i in it["inputs"]:
                n_struct += add("SYNTHESIZES", it["id"], i)
            for ln in it.get("links") or []:
                if not isinstance(ln, dict):
                    continue
                if ln.get("rel") in TYPED_EDGE:
                    n_struct += add(TYPED_EDGE[ln["rel"]], it["id"], ln.get("to"), why=ln.get("why", ""), relation=ln["rel"])
    concepts = [n for n in g["nodes"] if n.get("type") == "Concept"]
    n_sup = 0
    for it in items:
        if it["type"] == "RawArticle":
            continue
        for cid in _extract_concept_links(it["id"], it["title"], it["_text"], concepts):
            n_sup += add("SUPPORTS", it["id"], cid, reasoning="auto-linked: concept mentioned in note text", auto=True)
    # drop edges pointing at nodes that no longer exist
    live = set(by_id)
    before = len(g["edges"])
    g["edges"] = [e for e in g["edges"] if e.get("source") in live and e.get("target") in live]
    save_graph(g)
    print(f"[sync] Done. {len(items)} files ({added} new nodes), {minted} new concepts, {n_struct} structural "
          f"edges, {n_sup} new SUPPORTS edges, {before - len(g['edges'])} dangling edges dropped.")


if __name__ == "__main__":
    run_sync()
