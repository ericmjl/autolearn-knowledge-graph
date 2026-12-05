#!/usr/bin/env python3
"""
Knowledge Graph ETL Pipeline — run via `uv run` from project root.

Mode: seed       -> fetch articles, generate wiki notes, build KG (first run)
Mode: hourly     -> pick 2 random nodes, trace path, hypothesize new note, pipeline it
Mode: questions  -> process queued user questions through raw->wiki->kg pipeline

Usage:
    uv run python3 pipeline/etl_pipeline.py seed
    uv run python3 pipeline/etl_pipeline.py hourly
    uv run python3 pipeline/etl_pipeline.py questions
"""

import json
import os
import sys
import random
import hashlib
import datetime
import subprocess

BASE = os.environ.get("KG_BASE", os.path.expanduser("~/autolearn-knowledge-graph"))
sys.path.insert(0, BASE)
from pipeline.knowledge_ops import (
    read_graph, save_graph, find_node, add_node, add_edge,
    get_neighbor_edges, get_concept_ids, save_raw_article,
    save_wiki_note, get_queued_questions, mark_question_answered, _slugify
)


def run_seed(m):
    print("[seed] Starting seed pipeline...")
    # Step 1: Fetch articles will be done by opencode agent (web search).
    # This script expects a JSON file with raw article data to seed from.
    seed_file = os.path.join(BASE, "pipeline/seed_articles.jsonl")
    if not os.path.exists(seed_file):
        print("[seed] No seed articles found at pipeline/seed_articles.jsonl")
        print("[seed] Run 'uv run python3 pipeline/etl_pipeline.py search-seed' first.")
        return

    gdata = read_graph()
    raw_entries = []
    with open(seed_file) as f:
        for line in f:
            if line.strip():
                raw_entries.append(json.loads(line))

    for entry in raw_entries:
        url = entry["url"]
        title = entry["title"]
        content = entry.get("content", "")
        summary = entry.get("summary", "")

        content_hash = hashlib.sha256(content.encode()).hexdigest()[:16]
        ra = save_raw_article(url, title, content_hash)
        print(f"  [raw] Saved: {ra['id']}")

        ra_node = add_node(gdata, "RawArticle", title, {**ra})

    for entry in raw_entries:
        url = entry["url"]
        title = entry["title"]
        summary = entry.get("summary", "")

        # Main concept from title; optional sub-concepts from summary
        concepts = [{"label": title, "body": summary}]
        extra = _extract_concepts_from_summary(summary)
        for ec in extra:
            if ec["label"].lower() != title.lower():
                concepts.append(ec)

        note_title = f"{title}"
        note_slug = _slugify(note_title)

        for c in concepts:
            concept = add_node(gdata, "Concept", c["label"], {"source_note_id": note_slug})
            ra_label = entry["title"]
            ra_node = find_node(gdata, "RawArticle", match_label=ra_label)
            if ra_node:
                add_edge(gdata, "DERIVED_FROM", concept["id"], ra_node["id"], {
                    "reasoning": f"Extracted from article about {ra_label}"
                })

        note = save_wiki_note(note_slug, note_title, _build_evergreen_body(concepts), [e["url"] for e in raw_entries])
        enode = add_node(gdata, "EvergreenNote", note_title, {
            "slug": note_slug,
            "provenance_urls": [e["url"] for e in raw_entries],
            "llm_verified": False,
            "refutation_status": "untested"
        })
        for c in concepts:
            cid = _slugify(c["label"])
            add_edge(gdata, "SUPPORTS", enode["id"], cid)

    save_graph(gdata)
    print(f"[seed] Done. {len(raw_entries)} articles processed.")


def run_hourly(m):
    """Pick two random concepts and print a suggestion for the agent.

    NOTE: This function does NOT write wiki notes or add graph nodes. The
    scheduled job agent (an LLM) is responsible for writing proper evergreen
    notes with real evidence and provenance. The pipeline only suggests concept
    pairs to connect — the agent does the creative work.
    """
    print("[hourly] Starting hourly cycle...")
    gdata = read_graph()
    concept_ids = get_concept_ids(gdata)
    if len(concept_ids) < 2:
        print("[hourly] Not enough concepts yet. Run seed first.")
        return

    a, b = random.sample(concept_ids, 2)
    path = bfs_path(gdata, a, b)

    node_a = find_node(gdata, "Concept", match_id=a)
    node_b = find_node(gdata, "Concept", match_id=b)

    print(f"  Picked: {node_a['label']} <-> {node_b['label']}")
    if path:
        lookup = {n["id"]: n for n in gdata["nodes"]}
        labels = [lookup.get(nid) for nid in path if lookup.get(nid)]
        labels = [lookup.get(nid).get("label") or lookup.get(nid).get("title") or lookup.get(nid).get("id") for nid in path if lookup.get(nid)]
        print(f"  Path: {' -> '.join(labels)}")

    print("  [hint] Write an evergreen note about a PRINCIPLE that connects")
    print(f"  these two concepts. Do NOT write 'How {node_a['label']} relates to")
    print(f"  {node_b['label']}'. Find the shared insight and title it as a claim.")
    print("  Search the web for evidence. Cite sources in provenance_urls.")
    print("[hourly] Done — agent must write the note manually.")


def _extract_concepts_from_summary(summary):
    import re
    # Split on sentences, take first 3 as concept hints
    sentences = [s.strip() for s in re.split(r'[.!?]+', summary) if len(s.strip()) > 20]
    concepts = []
    for i, sent in enumerate(sentences[:3]):
        # Try to find a noun phrase or key term (first capitalized words or after "is a"/"are")
        m = re.search(r'(?:is|are|defined as)\s+(a\s+)?(.+?)(?:[,.;]|$)', sent, re.I)
        if m:
            label = m.group(2).strip()[:60]
            # Truncate at first long run of words that are all lowercase (descriptive clause)
            parts = label.split()
            cleaned = []
            for w in parts:
                if len(w) < 5 and w.lower() in ('that', 'which', 'with', 'from', 'for', 'of', 'the', 'and', 'or', 'by', 'on'):
                    break
                cleaned.append(w)
            label = ' '.join(cleaned)[:60]
        else:
            # Take first meaningful chunk
            words = sent.split()[:5]
            cleaned = [w for w in words if len(w) > 2 and w.lower() not in ('the', 'a', 'an', 'is', 'are')]
            label = ' '.join(cleaned[:4])
        if not label:
            label = sent[:50]
        # Capitalize properly (don't .title() which uppercases every word)
        label = label[0].upper() + label[1:] if label else "Concept"
        concepts.append({"label": label, "body": sent})
    return concepts if concepts else [{"label": summary[:60], "body": summary}]


def _build_evergreen_body(concepts):
    lines = []
    for c in concepts:
        lines.append("## " + c["label"])
        lines.append(c["body"])
        lines.append("")
    return "\n".join(lines)


def _generate_hypothesis(node_a, node_b, path):
    """DEPRECATED: This function generated bad evergreen notes.

    Kept for reference only. The scheduled job agent must write notes manually
    following the rules in AGENTS.md. The old template produced:
    - Titles like 'How X relates to Y' (banned)
    - Bodies like 'This note explores the relationship...' (banned)
    - Compound concept nodes like 'X x Y' (banned)
    - Empty provenance_urls (banned)
    """
    raise NotImplementedError(
        "_generate_hypothesis is deprecated. The agent must write evergreen "
        "notes manually following AGENTS.md rules."
    )


def bfs_path(gdata, src_id, tgt_id, max_depth=6):
    from collections import deque
    visited = {src_id}
    queue = deque([(src_id, [src_id])])
    for _ in range(max_depth * 20):
        if not queue:
            return None
        current, path = queue.popleft()
        if current == tgt_id:
            return path
        edges = get_neighbor_edges(gdata, current)
        for e in edges:
            nbr = e["source"] if e["target"] == current else e["target"]

            if isinstance(nbr, str) and nbr not in visited:
                visited.add(nbr)
                queue.append((nbr, path + [nbr]))

    return None


def _extract_domain(u):
    return u.split("//")[1].split("/")[0] if "//" in u else u


def run_questions():
    """Process queued questions.

    NOTE: This function does NOT write wiki notes. The agent must research
    each question, find evidence, and write a proper evergreen note manually.
    This function only marks questions as ready for the agent to process.
    """
    print("[questions] Checking for queued questions...")
    questions = get_queued_questions()

    if not questions:
        print("[questions] No queued questions.")
        return

    for q in questions:
        print(f"  Queued question for agent: {q['question']}")
        print(f"    Question ID: {q['id']}")
        print("    [hint] Research this question online, write a proper evergreen")
        print("    note with provenance, then mark it answered.")
    print(f"[questions] {len(questions)} question(s) awaiting agent processing.")


def _extract_concept_links(note_id, title, body, concept_nodes):
    """Return concept ids whose label or slug appears in the note text.

    Matches whole-word (case-insensitive) against the label, the slug written
    as a space-separated phrase, and the slug written with hyphens. Skips
    very short labels to avoid spurious hits on common words.
    """
    import re
    text = (title + "\n" + body).lower()
    linked = set()
    for c in concept_nodes:
        cid = c.get("id")
        label = c.get("label") or ""
        if not cid or cid == note_id or len(label) < 4:
            continue
        candidates = {label.lower(), cid.replace("-", " "), cid}
        for cand in candidates:
            if len(cand) < 4:
                continue
            pattern = r"\b" + re.escape(cand) + r"\b"
            if re.search(pattern, text):
                linked.add(cid)
                break
    return linked


DOMAIN_ANCHORS = {
    "agent", "agents", "agentic", "workflow", "workflows", "chaining",
    "chain", "routing", "route", "parallelization", "parallelize",
    "orchestrator", "orchestration", "evaluator", "evaluation", "eval",
    "optimizer", "optimization", "loop", "loops", "augmented",
    "augmentation", "llm", "llms", "mcp", "tool", "tools", "repo",
    "repository", "code", "generation", "benchmark", "benchmarks",
    "cost", "costs", "design", "aci", "rag", "framework", "frameworks",
    "tradeoff", "tradeoffs", "capability", "capabilities", "breadth",
    "context", "token", "tokens", "memory", "feedback", "complexity",
    "abstraction", "grounding", "visibility", "latency", "debt",
    "attack", "surface", "interface", "protocol", "harness", "retrieval",
    "fidelity", "precision", "reliability", "autonomy", "coordination",
    "decomposition", "integration", "observability", "opacity",
    "overhead", "preservation", "scaling", "stability",
    "standardization", "throughput", "verification", "traceability",
    "trace", "management", "comprehension",
}

_STOPWORDS = frozenset({
    "the", "a", "an", "is", "are", "was", "were", "be", "been", "being",
    "this", "that", "these", "those", "with", "without", "from", "into",
    "for", "of", "to", "in", "on", "at", "by", "as", "or", "and", "but",
    "if", "when", "while", "how", "what", "which", "who", "their", "its",
    "we", "they", "it", "can", "could", "should", "would", "may", "might",
    "must", "will", "has", "have", "had", "do", "does", "did", "not",
    "no", "such", "than", "then", "there", "here", "about", "because",
    "through", "during", "between", "against", "before", "after",
    "above", "below", "up", "down", "out", "off", "over", "under",
    "again", "further", "all", "any", "both", "each", "more", "most",
    "other", "some", "only", "own", "same", "so", "very", "just",
    "also", "now", "having", "make", "made", "makes", "get", "got",
    "use", "used", "uses", "using", "new", "one", "two", "three",
    "across", "via", "per", "yet", "still", "even", "often",
    "see", "seen", "sees", "attempt", "attempts", "receive", "receives",
    "enable", "enables", "reduce", "reduces", "add", "adds", "rely",
    "relies", "relied", "classify", "classifies", "dictate", "dictates",
    "mandate", "mandates", "require", "requires", "allow", "allows",
    "permit", "permits", "constrain", "constrains", "expand", "expands",
    "multiply", "multiplies", "increase", "increases", "decrease",
    "decreases", "improve", "improves", "degrade", "degrades", "prevent",
    "prevents", "drive", "drives", "bind", "binds", "steer", "steers",
    "amplify", "amplifies", "undermine", "undermines", "stabilize",
    "stabilizes", "mitigate", "mitigates", "compromise", "compromises",
    "preserve", "preserves", "optimizing", "maximize", "minimize",
    "leveraging", "scale", "scales", "depend", "depends", "obscure",
    "obscures", "enforce", "enforces", "ground", "grounds", "powered",
    "powering", "relies", "stabilize", "stabilizes",
})


def _phrase_candidates(text):
    """Return lowercase bigrams/trigrams from text containing a domain anchor.

    Rejects any phrase containing a stopword anywhere (not just at edges),
    so junk like 'retrieval and in-context' or 'calls with retrieval' dies.
    """
    import re
    words = re.findall(r"[a-z][a-z0-9-]+", text.lower())
    out = []
    for size in (2, 3):
        for i in range(len(words) - size + 1):
            gram = words[i:i + size]
            if any(w in _STOPWORDS for w in gram):
                continue
            if not any(w in DOMAIN_ANCHORS for w in gram):
                continue
            if any(len(w) < 3 for w in gram):
                continue
            out.append(" ".join(gram))
    return out


_ACRONYM_EXPANSIONS = {
    "mcp": "model context protocol",
    "rag": "retrieval augmented generation",
    "llm": "large language model",
    "llms": "large language model",
    "aci": "agent computer interface",
    "api": "application programming interface",
    "rags": "retrieval augmented generation",
}


def _expand_acronyms(phrase):
    """Replace acronyms with their expansions; return space-joined words."""
    out = []
    for w in phrase.split():
        out.append(_ACRONYM_EXPANSIONS.get(w, w))
    return " ".join(out)


def _singularize(phrase):
    out = []
    for w in phrase.split():
        if w.endswith("s") and not w.endswith("ss") and len(w) > 3 and w.lower() not in {"this", "thus"}:
            out.append(w[:-1])
        else:
            out.append(w)
    return " ".join(out)


def _concept_word_set(phrase):
    """Normalize a phrase to a set of comparison tokens.

    Singularizes, expands acronyms, drops stopwords.
    """
    expanded = _expand_acronyms(phrase.lower())
    singular = _singularize(expanded)
    return set(w for w in singular.split() if w not in _STOPWORDS and len(w) >= 2)


def _is_redundant(candidate_label, existing_labels):
    """True if candidate is too similar to any existing label.

    Checks: substring (either direction) and token-set overlap >= 0.67.
    """
    cand_str = candidate_label.lower()
    cand_words = _concept_word_set(candidate_label)
    if not cand_words:
        return True
    for lbl in existing_labels:
        lbl_str = lbl.lower()
        if cand_str in lbl_str or lbl_str in cand_str:
            return True
        lbl_words = _concept_word_set(lbl)
        if not lbl_words:
            continue
        overlap = len(cand_words & lbl_words)
        max_len = max(len(cand_words), len(lbl_words))
        if max_len > 0 and overlap / max_len >= 0.67:
            return True
    return False


def _mint_new_concepts(gdata, note_data, min_frequency=8, max_new=5):
    """Scan note bodies for repeated noun phrases; mint Concept nodes.

    note_data: list of (slug, title, body_text). A phrase must appear in at
    least min_frequency distinct notes, contain a domain anchor, have no
    stopwords, and not be semantically redundant with an existing Concept
    (substring or token-overlap >= 0.67 after acronym expansion) to be minted.
    Returns count.
    """
    from collections import Counter, defaultdict
    import datetime

    existing = [n for n in gdata["nodes"] if n.get("type") == "Concept"]
    existing_labels = [(c.get("label") or "") for c in existing]
    existing_keys = set()
    for lbl in existing_labels:
        existing_keys.add(_slugify(lbl))
        existing_keys.add(lbl.lower())

    phrase_counts = Counter()
    phrase_notes = defaultdict(set)
    for slug, title, body in note_data:
        text = (title + "\n" + body).lower()
        seen = set()
        for phrase in _phrase_candidates(text):
            if phrase in seen:
                continue
            seen.add(phrase)
            phrase_counts[phrase] += 1
            phrase_notes[phrase].add(slug)

    ranked = sorted(
        phrase_counts.items(),
        key=lambda kv: (-kv[1], -len(kv[0]))
    )

    created = 0
    now = datetime.datetime.utcnow().isoformat() + "Z"
    for phrase, count in ranked:
        if created >= max_new or count < min_frequency:
            break
        if phrase in existing_keys or _slugify(phrase) in existing_keys:
            continue
        label = " ".join(
            w if w in _ACRONYM_EXPANSIONS else w.capitalize()
            for w in phrase.split()
        )
        if _is_redundant(label, existing_labels):
            continue
        slug = _slugify(label)
        if slug in existing_keys:
            continue
        gdata["nodes"].append({
            "id": slug,
            "type": "Concept",
            "label": label,
            "created_at": now,
            "discovered": True,
            "discovery_count": count,
            "source_notes": sorted(phrase_notes[phrase])[:10],
        })
        existing_labels.append(label)
        existing_keys.add(slug)
        existing_keys.add(phrase)
        created += 1
        print(f"  [concept] +{label} (in {count} notes)")
    return created


def run_prune_concepts(min_count=8):
    """Remove noise Concept nodes discovered by the auto-extractor.

    Removes a Concept node (and all its edges) if it is:
      (a) discovered AND discovery_count < min_count (regardless of edges —
          the next sync re-mints any that are genuinely frequent now), OR
      (b) discovered AND semantically redundant to a higher-count Concept, OR
      (c) legacy (discovered=False/missing) AND has zero SUPPORTS edges.
    """
    print(f"[prune] Scanning concepts (min_count={min_count})...")
    gdata = read_graph()
    concepts = [n for n in gdata["nodes"] if n.get("type") == "Concept"]

    discovered = [c for c in concepts if c.get("discovered")]
    legacy = [c for c in concepts if not c.get("discovered")]
    discovered.sort(key=lambda c: -(c.get("discovery_count") or 0))

    keep_labels = []
    remove_ids = set()

    for c in discovered:
        lbl = c.get("label") or ""
        count = c.get("discovery_count") or 0
        if count < min_count:
            remove_ids.add(c["id"])
            continue
        if _is_redundant(lbl, keep_labels):
            remove_ids.add(c["id"])
            continue
        keep_labels.append(lbl)

    edge_count_by_node = {}
    for e in gdata["edges"]:
        if e.get("type") == "SUPPORTS":
            edge_count_by_node[e.get("source")] = edge_count_by_node.get(e.get("source"), 0) + 1
            edge_count_by_node[e.get("target")] = edge_count_by_node.get(e.get("target"), 0) + 1
    for c in legacy:
        if edge_count_by_node.get(c["id"], 0) == 0:
            remove_ids.add(c["id"])

    if not remove_ids:
        print("[prune] Nothing to remove.")
        return 0

    print(f"  [prune] Removing {len(remove_ids)} of {len(concepts)} concepts "
          f"({len(concepts) - len(remove_ids)} survivors).")
    gdata["nodes"] = [n for n in gdata["nodes"] if n["id"] not in remove_ids]
    gdata["edges"] = [
        e for e in gdata["edges"]
        if e.get("source") not in remove_ids and e.get("target") not in remove_ids
    ]
    save_graph(gdata)
    print(f"[prune] Done. Removed {len(remove_ids)} concept nodes + dangling edges.")
    return len(remove_ids)


def run_sync():
    """Sync raw/, source-notes/, evergreen/ into graph.json (see pipeline/kg_sync.py)."""
    from pipeline.kg_sync import run_sync as _sync
    _sync()


def run_sync_legacy():
    """LEGACY (pre-2026-11-20 flat wiki/). Sync wiki/ notes into graph.json without generating new content.

    Pipeline: parse all wiki files, mint new Concept nodes from repeated
    noun phrases (so the ontology grows over time), then add/update
    EvergreenNote nodes and auto-wire SUPPORTS edges from each note to
    every Concept whose label or slug appears in the note text. Removes
    graph nodes/edges for deleted wiki files. The only write path the
    hourly job should use.
    """
    import glob as globmod
    import re

    print("[sync] Syncing wiki/ to graph.json...")
    gdata = read_graph()
    wiki_files = globmod.glob(os.path.join(BASE, "wiki", "*.md"))
    wiki_slugs = set()
    parsed = []

    for wf in wiki_files:
        slug = os.path.splitext(os.path.basename(wf))[0]
        wiki_slugs.add(slug)
        with open(wf) as f:
            content = f.read()
        fm_match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
        if not fm_match:
            print(f"  [skip] {slug}: no frontmatter")
            continue
        fm = fm_match.group(1)
        body_text = content[fm_match.end():]
        title_match = re.search(r'^title:\s*(.+)$', fm, re.MULTILINE)
        title = title_match.group(1).strip().strip('"\'') if title_match else slug
        prov_match = re.search(r'^provenance_urls:\s*(.+)$', fm, re.MULTILINE)
        prov_raw = prov_match.group(1).strip() if prov_match else "[]"
        try:
            provenance = json.loads(prov_raw) if prov_raw else []
        except json.JSONDecodeError:
            provenance = []
        sources_match = re.findall(r'^\s+-\s+(.+)$', fm, re.MULTILINE)
        if not provenance and sources_match:
            provenance = sources_match
        parsed.append((slug, title, body_text, provenance))

    print(f"  [scan] {len(parsed)} notes parsed; mining concept candidates...")
    new_concepts = _mint_new_concepts(gdata, [(s, t, b) for (s, t, b, _) in parsed])
    if new_concepts:
        print(f"  [scan] Minted {new_concepts} new Concept nodes.")

    concept_nodes = [n for n in gdata["nodes"] if n.get("type") == "Concept"]
    edge_counts = {"added": 0, "skipped_self": 0}

    for slug, title, body_text, provenance in parsed:
        existing = find_node(gdata, "EvergreenNote", match_id=slug)
        if not existing:
            enode = add_node(gdata, "EvergreenNote", title, {
                "slug": slug,
                "provenance_urls": provenance,
                "llm_verified": False,
                "refutation_status": "untested"
            }, id_override=slug)
            print(f"  [add] {slug}")
        else:
            existing["title"] = title
            existing["label"] = title
            existing["provenance_urls"] = provenance
            enode = existing
            print(f"  [update] {slug}")

        linked = _extract_concept_links(enode["id"], title, body_text, concept_nodes)
        for cid in linked:
            if cid == enode["id"]:
                edge_counts["skipped_self"] += 1
                continue
            add_edge(gdata, "SUPPORTS", enode["id"], cid, {
                "reasoning": "auto-linked: concept mentioned in note text",
                "auto": True
            })
            edge_counts["added"] += 1

    existing_note_ids = {
        n["id"] for n in gdata["nodes"] if n.get("type") == "EvergreenNote"
    }
    orphan_notes = existing_note_ids - wiki_slugs
    for orphan in orphan_notes:
        gdata["nodes"] = [n for n in gdata["nodes"] if n.get("id") != orphan]
        gdata["edges"] = [
            e for e in gdata["edges"]
            if e.get("source") != orphan and e.get("target") != orphan
        ]
        print(f"  [remove] {orphan}: wiki file deleted")

    save_graph(gdata)
    print(f"[sync] Done. {len(wiki_slugs)} notes, {new_concepts} new concepts, "
          f"{edge_counts['added']} SUPPORTS edges wired.")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "hourly"
    print(f"Pipeline mode: {mode}, time={datetime.datetime.utcnow().isoformat()}")

    if mode == "seed":
        run_seed(mode)
    elif mode == "hourly":
        run_hourly(mode)
    elif mode == "questions":
        run_questions()
    elif mode == "sync":
        run_sync()
    elif mode == "prune-concepts":
        min_c = int(sys.argv[2]) if len(sys.argv) > 2 else 8
        run_prune_concepts(min_count=min_c)
    else:
        print("Unknown mode:", mode)