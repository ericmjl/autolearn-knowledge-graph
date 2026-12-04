"""Entity pages for the published wiki (phase 2b-2).

Reads the entity layer's source-of-truth files in the wiki repo
(knowledge-graph/entities/: extractions/*.json, aliases.json) and writes, into the staged content folder:
  Entities/index.md                 index grouped by entity type, with mention counts
  Entities/<Type>/index.md          one folder page per type
  Entities/<Type>/<slug>.md         one page per canonical entity
and appends an "Entities mentioned" section to each staged note page that has extracted entities.

Definitions (GM-9): knowledge-graph/entities/definitions.json holds a short definition per canonical entity,
written by Inkling from the passages that mention the entity and checked by a second Inkling pass. Only
definitions with verdict "supported" are shown, at the top of the entity page and as one line in the index lists.
Definitions are keyed by canonical entity id, so they follow aliases and merges (a merged entity keeps the
canonical id's page).

Only verified relations are shown (verifier verdict "supported"); quarantined relations (`uses`) are left out.
Everything is regenerated from the files on every sync, so the pages follow the backfill and repeated runs
produce the same output.
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

QUARANTINED_RELATIONS = {"uses"}
TYPE_ORDER = ["Concept", "Method", "Tool", "Dataset", "Metric", "Paper", "Organization", "Person"]
REL_PHRASE = {  # how to read "source RELATION target" on the source's page and on the target's page
    "improves_on": ("improves on", "improved on by"),
    "part_of": ("part of", "has part"),
    "proposed_by": ("proposed by", "proposed"),
    "evaluated_on": ("evaluated on", "used to evaluate"),
    "contrasts_with": ("contrasts with", "contrasts with"),
    "depends_on": ("depends on", "depended on by"),
    "measured_by": ("measured by", "measures"),
}
NOTE_FOLDER = {"evergreen": "Evergreen Notes", "source-note": "Source Notes"}


def _read_json(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _norm(s: str) -> str:
    s = (s or "").translate({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-",
                             "\u2014": "-", "\u2212": "-", "\u00a0": " "}).lower()
    s = re.sub(r"\([^)]*\)", " ", s)
    s = re.sub(r"[^\w\s.+#-]", " ", s)
    s = re.sub(r"^(the|a|an)\s+", "", s.strip())
    return re.sub(r"\s+", " ", s).strip()


_GENERIC_TAIL = {"agent", "agents", "method", "methods", "approach", "approaches", "technique", "techniques",
                 "framework", "frameworks", "system", "systems", "algorithm", "algorithms", "strategy",
                 "strategies", "pattern", "patterns", "pipeline", "pipelines"}


def _singular(s: str) -> str:
    s = re.sub(r"-+", " ", s)
    words = s.split()
    while len(words) > 1 and words[-1] in _GENERIC_TAIL:
        words = words[:-1]
    s = " ".join(words)
    if len(s) > 4 and s.endswith("s") and not s.endswith("ss"):
        return s[:-1]
    return s


def _key(s: str) -> str:
    return _singular(_norm(s))


def _yq(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def _esc(s: str) -> str:
    """Make text safe inside markdown: no wikilink brackets, no table pipes, one line."""
    s = re.sub(r"\s+", " ", s or "").strip()
    return s.replace("[[", "[").replace("]]", "]").replace("|", "\\|")


def load_entity_layer(wiki: Path) -> dict | None:
    ent_dir = wiki / "knowledge-graph" / "entities"
    aliases = _read_json(ent_dir / "aliases.json")
    if not aliases or "entities" not in aliases:
        return None
    ents = aliases["entities"]
    lookup = {}
    for eid, e in ents.items():
        lookup[_key(e["name"])] = eid
        for a in e.get("aliases", []):
            lookup.setdefault(_key(a), eid)
    mentions = defaultdict(list)      # eid -> [(note, kind, quote)]
    note_entities = defaultdict(list)  # note -> [eid]
    relations = []                     # dicts: s, rel, t, note, kind, quote
    extracted_notes = set()
    for p in sorted((ent_dir / "extractions").glob("*.json")):
        ex = _read_json(p)
        if not ex or "error" in ex:
            continue
        note, kind = ex["note"], ex.get("kind", "source-note")
        extracted_notes.add(note)
        local = {}
        for e in ex.get("entities", []):
            eid = lookup.get(_key(e["name"]))
            if eid is None:
                continue
            local[_key(e["name"])] = eid
            if eid not in note_entities[note]:
                note_entities[note].append(eid)
                mentions[eid].append((note, kind, e.get("quote", "")))
        for r in ex.get("relations", []):
            if r.get("relation") in QUARANTINED_RELATIONS or r.get("quarantined"):
                continue
            if r.get("verifier") != "supported":
                continue
            s = local.get(_key(r["source"])) or lookup.get(_key(r["source"]))
            t = local.get(_key(r["target"])) or lookup.get(_key(r["target"]))
            if not s or not t or s == t:
                continue
            relations.append({"s": s, "rel": r["relation"], "t": t, "note": note, "kind": kind,
                              "quote": r.get("quote", "")})
    defs = _read_json(ent_dir / "definitions.json") or {}
    definitions = {}
    for eid, d in (defs.get("definitions") or {}).items():
        if eid in ents and isinstance(d, dict) and d.get("verdict") == "supported" and (d.get("text") or "").strip():
            definitions[eid] = re.sub(r"\s+", " ", d["text"]).strip()
    return {"entities": ents, "mentions": mentions, "note_entities": note_entities, "relations": relations,
            "extracted_notes": extracted_notes, "definitions": definitions}


def entity_path(ents: dict, eid: str) -> str:
    return f"Entities/{ents[eid]['type']}/{eid}"


def note_link(note: str, kind: str, titles: dict) -> str:
    folder = NOTE_FOLDER.get(kind, "Source Notes")
    title = titles.get(note, note)
    return f"[[{folder}/{note}|{_esc(title)}]]"


def note_titles(wiki: Path) -> dict:
    titles = {}
    for folder in ("evergreen", "source-notes"):
        for p in (wiki / folder).glob("*.md"):
            text = p.read_text(encoding="utf-8")
            m = re.search(r'^title:\s*"?(.*?)"?\s*$', text[:4000], re.M)
            titles[p.stem] = m.group(1) if m else p.stem
    return titles


def render_entity_page(eid: str, data: dict, titles: dict) -> str:
    ents = data["entities"]
    e = ents[eid]
    lines = ["---", f"title: {_yq(e['name'])}", "---", ""]
    definition = data.get("definitions", {}).get(eid)
    if definition:
        lines += [_esc(definition), ""]
    lines += [f"**Type:** {e['type']}  "]
    aliases = [a for a in e.get("aliases", []) if _norm(a) != _norm(e["name"])]
    if aliases:
        lines.append(f"**Also called:** {', '.join(_esc(a) for a in sorted(set(aliases)))}  ")
    ms = sorted(data["mentions"].get(eid, []), key=lambda m: titles.get(m[0], m[0]).lower())
    lines.append(f"**Mentioned in:** {len({m[0] for m in ms})} note{'s' if len({m[0] for m in ms}) != 1 else ''}")
    lines += ["", "## Notes that mention it", ""]
    for note, kind, quote in ms:
        q = f' — "{_esc(quote)}"' if quote else ""
        lines.append(f"- {note_link(note, kind, titles)}{q}")
    out_rels, in_rels = [], []
    for r in data["relations"]:
        if r["s"] == eid:
            out_rels.append(r)
        elif r["t"] == eid:
            in_rels.append(r)
    lines += ["", "## Relations", ""]
    if not out_rels and not in_rels:
        lines.append("No verified relations yet.")
    for r in sorted(out_rels, key=lambda r: (r["rel"], ents[r["t"]]["name"].lower(), r["note"])):
        phrase = REL_PHRASE.get(r["rel"], (r["rel"].replace("_", " "),))[0]
        lines.append(f"- {phrase} [[{entity_path(ents, r['t'])}|{_esc(ents[r['t']]['name'])}]] — "
                     f"\"{_esc(r['quote'])}\" ({note_link(r['note'], r['kind'], titles)})")
    for r in sorted(in_rels, key=lambda r: (r["rel"], ents[r["s"]]["name"].lower(), r["note"])):
        phrase = REL_PHRASE.get(r["rel"], (None, r["rel"].replace("_", " ")))[1]
        lines.append(f"- {phrase} [[{entity_path(ents, r['s'])}|{_esc(ents[r['s']]['name'])}]] — "
                     f"\"{_esc(r['quote'])}\" ({note_link(r['note'], r['kind'], titles)})")
    lines += ["", "Relations are extracted from the notes by a model and kept only when a second model check "
              "found the quote supports them. The relation `uses` is held back for now.", ""]
    return "\n".join(lines)


def _def_suffix(data: dict, eid: str) -> str:
    d = data.get("definitions", {}).get(eid)
    if not d:
        return ""
    first = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"(])", d)[0]
    return f": {_esc(first)}"


def _counts(data: dict) -> dict:
    return {eid: len({m[0] for m in ms}) for eid, ms in data["mentions"].items()}


def render_type_index(typ: str, data: dict) -> str:
    ents, counts = data["entities"], _counts(data)
    ids = sorted((eid for eid in counts if ents[eid]["type"] == typ), key=lambda i: (-counts[i], ents[i]["name"].lower()))
    lines = ["---", f"title: {_yq(typ + ' entities')}", "---", "",
             f"{len(ids)} {typ} entities extracted from the wiki's notes. Sorted by how many notes mention them.", ""]
    for eid in ids:
        lines.append(f"- [[{entity_path(ents, eid)}|{_esc(ents[eid]['name'])}]] ({counts[eid]}){_def_suffix(data, eid)}")
    lines.append("")
    return "\n".join(lines)


def render_entities_index(data: dict) -> str:
    ents, counts = data["entities"], _counts(data)
    types = [t for t in TYPE_ORDER if any(ents[e]["type"] == t for e in counts)]
    types += sorted({ents[e]["type"] for e in counts} - set(types))
    n_rel = len(data["relations"])
    lines = ["---", 'title: "Entities"', "---", "",
             f"People, tools, methods, datasets, metrics and ideas that the wiki's notes talk about. "
             f"{len(counts)} entities from {len(data['extracted_notes'])} notes so far, with {n_rel} verified "
             f"relations between them. The list grows as more notes are processed.", "",
             "Each entity page lists the notes that mention it and its verified relations, each with the quote "
             "it comes from.", ""]
    for typ in types:
        ids = sorted((eid for eid in counts if ents[eid]["type"] == typ),
                     key=lambda i: (-counts[i], ents[i]["name"].lower()))
        lines += [f"## [[{'Entities/' + typ + '/index'}|{typ}]] ({len(ids)})", ""]
        for eid in ids:
            lines.append(f"- [[{entity_path(ents, eid)}|{_esc(ents[eid]['name'])}]] ({counts[eid]}){_def_suffix(data, eid)}")
        lines.append("")
    return "\n".join(lines)


def note_entities_section(note: str, data: dict) -> str:
    ents = data["entities"]
    ids = data["note_entities"].get(note, [])
    if not ids:
        return ""
    ids = sorted(ids, key=lambda i: (TYPE_ORDER.index(ents[i]["type"]) if ents[i]["type"] in TYPE_ORDER else 99,
                                     ents[i]["name"].lower()))
    lines = ["", "## Entities mentioned", ""]
    for eid in ids:
        lines.append(f"- [[{entity_path(ents, eid)}|{_esc(ents[eid]['name'])}]] ({ents[eid]['type']})")
    lines.append("")
    return "\n".join(lines)


def write_entity_pages(stage: Path, wiki: Path) -> dict:
    data = load_entity_layer(wiki)
    if data is None:
        return {"entities": 0}
    titles = note_titles(wiki)
    counts = _counts(data)
    root = stage / "Entities"
    root.mkdir(parents=True, exist_ok=True)
    (root / "index.md").write_text(render_entities_index(data), encoding="utf-8")
    n_pages = 0
    for eid in sorted(counts):
        typ_dir = root / ents_type(data, eid)
        typ_dir.mkdir(exist_ok=True)
        (typ_dir / f"{eid}.md").write_text(render_entity_page(eid, data, titles), encoding="utf-8")
        n_pages += 1
    for typ_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        (typ_dir / "index.md").write_text(render_type_index(typ_dir.name, data), encoding="utf-8")
    n_notes = 0
    for folder in NOTE_FOLDER.values():
        for p in sorted((stage / folder).glob("*.md")):
            sec = note_entities_section(p.stem, data)
            if not sec or p.name == "index.md":
                continue
            text = p.read_text(encoding="utf-8")
            if "\n## Entities mentioned\n" in text:
                continue
            p.write_text(text.rstrip("\n") + "\n" + sec, encoding="utf-8")
            n_notes += 1
    return {"entities": n_pages, "note_pages_with_entities": n_notes}


def ents_type(data: dict, eid: str) -> str:
    return data["entities"][eid]["type"]
