"""Entity layer (phase 1 prototype): extract entities and typed relations from notes with Inkling.

Source of truth is markdown/JSON in the repo:
  knowledge-graph/entities/extractions/<stem>.json   one file per note, written after the quote check
  knowledge-graph/entities/aliases.json              reviewable alias map and merge candidates
The prototype Ladybug store is derived from those files and lives outside the live graph store.

CLI (run from pipeline/kgindex with `uv run python -m kgindex.entities ...`):
  sample  --n 20 --seed 7 --out sample.json          pick a mixed sample of source notes and evergreens
  extract --notes sample.json [--workers 2]          extract, checkpointing one file per note (resumable)
  canon                                              build aliases.json from the extractions
  build                                              build the prototype graph store from the files
  stats                                              counts, timings, token usage
"""
import argparse
import difflib
import hashlib
import json
import os
import random
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]   # this checkout (worktree-safe), not kg_lib.BASE
os.environ.setdefault("KG_BASE", str(REPO))

from . import config  # noqa: E402,F401  (sets sys.path for kg_lib, HF_HOME)
import kg_lib as K  # noqa: E402

PROMPT_VERSION = "e3"
CHECKS_VERSION = "c3"
URL = "http://localhost:8101/v1/chat/completions"
MODEL = "inkling-2-mini"

ENTITY_TYPES = ["Concept", "Method", "Tool", "Paper", "Person", "Organization", "Dataset", "Metric"]
REL_TYPES = ["uses", "improves_on", "part_of", "proposed_by", "evaluated_on", "contrasts_with", "depends_on",
             "measured_by"]
PREFIX = "ent:"

# Phase 2b decision (Eric): `uses` is held out of the entity graph and the site until it is re-verified.
# The candidates stay in the extraction JSON (relations list) marked "quarantined": true.
QUARANTINED_RELATIONS = {"uses"}

ENT_DIR = Path(os.environ.get("KG_ENTITIES_DIR", str(REPO / "knowledge-graph" / "entities")))
EXTRACT_DIR = ENT_DIR / "extractions"
ALIASES = ENT_DIR / "aliases.json"
ENTITY_STORE_DIR = Path(os.environ.get("KG_ENTITY_LADYBUG_DIR", os.path.expanduser("~/.cache/kg-wiki/ladybug-entities")))

SCHEMA = {
    "type": "object",
    "properties": {
        "entities": {"type": "array", "items": {
            "type": "object",
            "properties": {"name": {"type": "string"},
                           "type": {"type": "string", "enum": ENTITY_TYPES},
                           "quote": {"type": "string"}},
            "required": ["name", "type", "quote"]}},
        "relations": {"type": "array", "items": {
            "type": "object",
            "properties": {"source": {"type": "string"},
                           "relation": {"type": "string", "enum": REL_TYPES},
                           "target": {"type": "string"},
                           "quote": {"type": "string"}},
            "required": ["source", "relation", "target", "quote"]}},
    },
    "required": ["entities", "relations"],
}

PROMPT = """You extract a small knowledge graph from one note in a wiki about agentic engineering and agentic data science.

Entity types:
- Concept: an idea, principle, problem, failure mode or property (e.g. "cognitive debt", "verifier drift").
- Method: a technique, algorithm, pattern or prompting strategy (e.g. "ReAct", "chain-of-thought prompting").
- Tool: software, a library, a framework, a product or a model (e.g. "marimo", "GPT-4o", "MCP").
- Paper: an external paper, article or blog post that the note discusses or cites. Titles of other notes in this wiki
  (for example a linked evergreen title such as "High-level trace patterns, not raw transcripts, make ...") are NOT Papers.
- Person: a named person.
- Organization: a company, lab or group.
- Dataset: a dataset or benchmark (e.g. "GSM8K", "SWE-bench").
- Metric: a measure used to score something (e.g. "kappa", "accuracy", "F1", "AUROC", "pass@1"). Metrics are never Methods.

Relation types (read "source RELATION target"):
- uses: source uses, calls or is built on target.
- improves_on: source does better than, or extends, target.
- part_of: source is a component or stage of target.
- proposed_by: source was introduced by target (a Person or Organization).
- evaluated_on: source was tested or measured on target (a Dataset or benchmark).
- contrasts_with: source and target are set against each other or are alternatives.
- depends_on: source needs target to work.
- measured_by: source is evaluated or scored with target, and target is a Metric.

Rules:
1. Extract only specific named things that the note discusses. At most 12 entities and 12 relations.
2. Use the shortest common name for each entity (e.g. "ReAct", not "ReAct agents with CoT"). Do not extract generic words ("the agent", "the model", "evaluation") or whole sentences.
3. Every entity and every relation needs a "quote": a span copied VERBATIM from the note, character for character. Copy a whole sentence or clause (about 8 to 40 words) around the entity, not just the name. The quote for an entity must contain the entity's name. The quote for a relation must contain BOTH endpoint names and state the relation between them. Quotes are checked automatically against the note text and against the endpoint names; failing items are thrown away.
4. source and target of a relation must be names from your entities list.
5. Do not invent relations that the note does not state. A relation must be ASSERTED by the quote, not just suggested
   because both names appear in it.

Negative examples (do NOT extract these):
- Quote: "NSFOCUS reports on the August 10, 2026 paper by MATS Research". No relation: reporting on a paper is not "uses".
- Quote: "the best-performing Gemini 3.1 Pro shows exact match 0.849 versus kappa 0.511". No relation "Gemini 3.1 Pro uses kappa":
  kappa is a metric reported for the model, not something it uses.
- Quote: "over 96 percent of SWE-Bench no-interaction cases show the reasoning never mentioning the solution". No relation
  "LLM-as-a-judge evaluated_on SWE-Bench": the quote does not say the judge was evaluated on SWE-Bench.
- Quote: "HarnessOpt-Bench: Evaluating LLMs at Harness Optimization". No relation: a title alone asserts nothing.

Note id: {stem}
Note kind: {kind}

NOTE TEXT:
<<<
{text}
>>>
"""


# ---------------------------------------------------------------- note text
def note_text(stem, notes=None):
    """Title + body of a note, frontmatter removed, link lists kept (they name sources)."""
    notes = notes if notes is not None else _notes()
    kind, fm, body = notes[stem]
    title = str(fm.get("title", stem))
    # The trailing link sections describe note-to-note links ("Note A builds on Note B"), not entities.
    body = re.split(r"^## (?:What this builds on|How it relates)\s*$", body, flags=re.M)[0]
    return kind, f"{title}\n\n{body.strip()}"


_NOTES = None


def _notes(refresh=False):
    global _NOTES
    if _NOTES is None or refresh:
        from .corpus import load_notes
        _NOTES = load_notes()
    return _NOTES


# ---------------------------------------------------------------- quote check
_QUOTES = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
                         "\u2013": "-", "\u2014": "-", "\u2212": "-", "\u00a0": " "})


def norm_quote(s):
    s = (s or "").translate(_QUOTES)
    s = s.replace("**", "").replace("__", "").replace("`", "").replace("*", "")
    s = re.sub(r"\[\[([^\]|]*\|)?([^\]]*)\]\]", r"\2", s)  # [[a|b]] -> b
    s = re.sub(r"\s+", " ", s)
    return s.strip().strip('"').strip()


def quote_in(quote, text):
    q = norm_quote(quote)
    if len(q) < 3:
        return False
    return q.lower() in norm_quote(text).lower()


def content_words(s):
    toks = (w.strip(".-+#") for w in re.findall(r"[\w.+#-]+", norm_quote(s).lower()))
    return [w for w in toks if w and w not in STOP]


STOP = {"the", "a", "an", "of", "and", "or", "to", "in", "on", "for", "with", "is", "are", "that", "this",
        "it", "as", "by", "be", "its", "than", "from", "at", "but", "not", "which", "when", "can"}


def name_in_quote(name, quote):
    """Every content word of the entity name (or its singular) appears in the quote."""
    qw = set(content_words(quote)) | {singular(w) for w in content_words(quote)}
    nw = content_words(name)
    return bool(nw) and all(w in qw or singular(w) in qw for w in nw)


# ---------------------------------------------------------------- name normalization
def norm_name(s):
    s = (s or "").translate(_QUOTES).lower()
    s = re.sub(r"\([^)]*\)", " ", s)           # drop parenthetical glosses
    s = re.sub(r"[^\w\s.+#-]", " ", s)
    s = re.sub(r"^(the|a|an)\s+", "", s.strip())
    s = re.sub(r"\s+", " ", s).strip()
    return s


def slug(s):
    s = norm_name(s)
    s = re.sub(r"[^\w.+#-]+", "-", s).strip("-")
    return s or "x"


_SUFFIX = re.compile(r"(mini|nano|small|large|lite|pro|max|plus|flash|turbo|\d)")


def variant_conflict(a, b):
    """True when one name is the other plus a version/size suffix (GPT-4o vs GPT-4o-mini)."""
    a, b = norm_name(a), norm_name(b)
    if a == b:
        return False
    short, long_ = sorted([a, b], key=len)
    if not long_.startswith(short):
        return False
    rest = long_[len(short):].strip(" -_.")
    return bool(rest) and bool(_SUFFIX.search(rest))


GENERIC_TAIL = {"agent", "agents", "method", "methods", "approach", "approaches", "technique", "techniques",
                "framework", "frameworks", "system", "systems", "algorithm", "algorithms", "strategy",
                "strategies", "pattern", "patterns", "pipeline", "pipelines"}


def singular(s):
    """Drop a trailing generic noun ("ReAct agents" -> "react") and a plural s; hyphens count as spaces."""
    s = re.sub(r"-+", " ", s)
    words = s.split()
    while len(words) > 1 and words[-1] in GENERIC_TAIL:
        words = words[:-1]
    s = " ".join(words)
    if len(s) > 4 and s.endswith("s") and not s.endswith("ss"):
        return s[:-1]
    return s


# ---------------------------------------------------------------- Inkling call
def _loads_lenient(content):
    """Parse the JSON object in content; repair the common slips (trailing commas, stray text)."""
    m = re.search(r"\{.*\}", content, re.S)
    txt = m.group(0) if m else content
    try:
        return json.loads(txt)
    except json.JSONDecodeError:
        fixed = re.sub(r",\s*([\]}])", r"\1", txt)
        return json.loads(fixed)


def chat(prompt, max_tokens=12000, timeout=900, retries=2, schema=None):
    body = {"model": MODEL, "messages": [{"role": "user", "content": prompt}], "temperature": 0,
            "max_tokens": max_tokens, "reasoning_effort": "low",
            "response_format": {"type": "json_schema", "json_schema": {"name": "entities", "schema": schema or SCHEMA}}}
    last, raw_content, totals = None, "", {"seconds": 0.0, "attempts": 0, "completion_tokens_all": 0}
    for attempt in range(retries + 1):
        t0 = time.time()
        try:
            req = urllib.request.Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req, timeout=timeout))
            msg = r["choices"][0]["message"]
            content = msg.get("content") or ""
            raw_content = content
            usage = r.get("usage") or {}
            totals["attempts"] += 1
            totals["seconds"] += time.time() - t0
            totals["completion_tokens_all"] += usage.get("completion_tokens") or 0
            out = _loads_lenient(content)
            return out, {"prompt_tokens": usage.get("prompt_tokens"), "completion_tokens": usage.get("completion_tokens"),
                         "reasoning_tokens": usage.get("reasoning_tokens"),
                         "finish_reason": r["choices"][0].get("finish_reason"),
                         "attempts": totals["attempts"], "seconds": round(totals["seconds"], 1),
                         "completion_tokens_all": totals["completion_tokens_all"]}
        except Exception as e:
            last = e
            if totals["attempts"] == attempt:  # network error before a response
                totals["attempts"] += 1
                totals["seconds"] += time.time() - t0
            time.sleep(3)
    return {"error": str(last)[:300], "raw_content": raw_content[:6000]}, {
        "seconds": round(totals["seconds"], 1), "attempts": totals["attempts"],
        "completion_tokens_all": totals["completion_tokens_all"]}



# ---------------------------------------------------------------- typing fixes
METRIC_RE = re.compile(
    r"^(?:cohens? )?kappa$|^(?:exact[- ]match )?accuracy$|^f1(?:[- ]score)?$|^(?:test[- ]retest )?reliability$"
    r"|^auroc$|^auc$|^(?:precision|recall)$|^pass\s*@?\s*\d+$|^pacc$|^rho$|^spearman.*$|^pearson.*$|^bleu$|^rouge(?:-\w)?$"
    r"|^worstlift$|^rellift95(?:\(b\))?$|^exact[- ]match$", re.I)


def _norm_title(s):
    s = (s or "").replace("Notes on: ", "").lower()
    s = re.sub(r"\[\[([^\]|]*\|)?([^\]]*)\]\]", r"\2", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


_EVG_TITLES = None


def evergreen_titles():
    """Normalized titles of evergreen notes. An evergreen is the wiki's own synthesis, not an external paper."""
    global _EVG_TITLES
    if _EVG_TITLES is None:
        out = set()
        for st, (kind, fm, _) in _notes().items():
            if kind == "evergreen":
                t = _norm_title(str(fm.get("title", st)))
                if len(t) >= 12:
                    out.add(t)
        _EVG_TITLES = out
    return _EVG_TITLES


COUNT_LIKE = re.compile(r"\b(calls|passes|steps|iterations|attempts|rounds|tokens|runs)\b", re.I)


def retitle_type(name, typ):
    n = _norm_title(name)
    if typ == "Metric" and COUNT_LIKE.search(n) and not re.search(r"\b(rate|score|accuracy|ratio)\b", n, re.I):
        return "Concept"   # a count of events ("evaluation calls", "case passes") is not a metric
    if METRIC_RE.match(n.replace(" ", "")) or METRIC_RE.match(n):
        return "Metric"
    if typ == "Paper" and len(n) >= 12:
        for t in evergreen_titles():
            if n == t or (len(n) >= 20 and (t.startswith(n) or n.startswith(t))):
                return "Concept"   # a wiki note title, not an external paper
    return typ

# ---------------------------------------------------------------- validation
AGENTIVE = {"Person", "Organization"}
SIGNATURE = {  # relation: (allowed source types or None, allowed target types or None)
    "proposed_by": (set(ENTITY_TYPES) - AGENTIVE, AGENTIVE),
    "evaluated_on": (None, {"Dataset", "Tool"}),
}


def signature_violation(rel, src_type, tgt_type):
    src_ok, tgt_ok = SIGNATURE.get(rel, (None, None))
    if src_ok is not None and src_type not in src_ok:
        return f"{rel} source is {src_type}"
    if tgt_ok is not None and tgt_type not in tgt_ok:
        return f"{rel} target is {tgt_type}"
    return None


def validate(raw, text):
    """Apply type checks and the verbatim-quote check. Returns (entities, relations, dropped)."""
    dropped, flipped, retyped = [], [], []
    ents, by_norm = [], {}
    for e in raw.get("entities") or []:
        if not isinstance(e, dict):
            continue
        name, typ, q = str(e.get("name", "")).strip(), str(e.get("type", "")).strip(), str(e.get("quote", ""))
        if not name or typ not in ENTITY_TYPES:
            dropped.append({"kind": "entity", "item": e, "reason": "bad name or type"})
            continue
        if not quote_in(q, text):
            dropped.append({"kind": "entity", "item": e, "reason": "quote not in note"})
            continue
        if not name_in_quote(name, q):
            dropped.append({"kind": "entity", "item": e, "reason": "quote does not name the entity"})
            continue
        fixed = retitle_type(name, typ)
        if fixed != typ:
            retyped.append({"name": name, "from": typ, "to": fixed})
        typ = fixed
        key = singular(norm_name(name))
        if key in by_norm:
            continue
        rec = {"name": name, "type": typ, "quote": q.strip()}
        by_norm[key] = rec
        ents.append(rec)
    rels, seen = [], set()
    for r in raw.get("relations") or []:
        if not isinstance(r, dict):
            continue
        s, rel, t, q = (str(r.get(k, "")).strip() for k in ("source", "relation", "target", "quote"))
        rel = rel.lower().replace(" ", "_").replace("-", "_")
        if rel not in REL_TYPES:
            dropped.append({"kind": "relation", "item": r, "reason": "unknown relation"})
            continue
        ks, kt = singular(norm_name(s)), singular(norm_name(t))
        if ks not in by_norm or kt not in by_norm:
            dropped.append({"kind": "relation", "item": r, "reason": "endpoint not an extracted entity"})
            continue
        if ks == kt:
            dropped.append({"kind": "relation", "item": r, "reason": "self relation"})
            continue
        if rel == "proposed_by" and by_norm[ks]["type"] in AGENTIVE and by_norm[kt]["type"] not in AGENTIVE:
            # "Moonshot AI proposed_by Kimi" -> "Kimi proposed_by Moonshot AI"
            s, t, ks, kt = t, s, kt, ks
            flipped.append({"source": s, "relation": rel, "target": t})
        why = signature_violation(rel, by_norm[ks]["type"], by_norm[kt]["type"])
        if why:
            dropped.append({"kind": "relation", "item": r, "reason": why})
            continue
        if not quote_in(q, text):
            dropped.append({"kind": "relation", "item": r, "reason": "quote not in note"})
            continue
        if not (name_in_quote(by_norm[ks]["name"], q) and name_in_quote(by_norm[kt]["name"], q)):
            dropped.append({"kind": "relation", "item": r, "reason": "quote does not name both endpoints"})
            continue
        key = (ks, rel, kt)
        if rel == "contrasts_with":
            key = tuple(sorted([ks, kt])) + (rel,)
        if key in seen:
            continue
        seen.add(key)
        rels.append({"source": by_norm[ks]["name"], "relation": rel, "target": by_norm[kt]["name"], "quote": q.strip()})
    return ents, rels, dropped, flipped, retyped



def split_sections(text, max_chars=2200):
    """Split a note at its ## headings; split a long section further at claim bullets."""
    parts = re.split(r"(?=^## )", text, flags=re.M)
    out = []
    for part in parts:
        if len(part) <= max_chars:
            out.append(part)
            continue
        bullets = re.split(r"(?=^- \*\*)", part, flags=re.M)
        cur = ""
        for b in bullets:
            if cur and len(cur) + len(b) > max_chars:
                out.append(cur)
                cur = b
            else:
                cur += b
        if cur:
            out.append(cur)
    return [o for o in out if o.strip()]


def extract_chunked(stem, kind, text):
    chunks = split_sections(text)
    ents, rels, secs, comp, errors = [], [], 0.0, 0, []
    for i, ch in enumerate(chunks):
        wait_out_window()
        raw, meta = chat(PROMPT.format(stem=stem, kind=kind, text=ch), retries=1)
        secs += meta.get("seconds") or 0
        comp += meta.get("completion_tokens_all") or meta.get("completion_tokens") or 0
        if "error" in raw:
            errors.append({"chunk": i, "error": raw["error"]})
            continue
        ents += raw.get("entities") or []
        rels += raw.get("relations") or []
    out = {"entities": ents, "relations": rels}
    if errors and len(errors) == len(chunks):
        out["error"] = f"all {len(chunks)} chunks failed"
    return out, {"seconds": round(secs, 1), "chunks": len(chunks), "chunk_errors": errors,
                 "completion_tokens_all": comp}

def in_hourly_window(now=None):
    now = now or datetime.now()
    return now.minute < 5


def wait_out_window():
    while in_hourly_window():
        time.sleep(20)


def extract_note(stem, force=False):
    out_path = EXTRACT_DIR / f"{stem}.json"
    if out_path.exists() and not force:
        old = json.loads(out_path.read_text())
        if old.get("prompt_version") == PROMPT_VERSION and "error" not in old \
                and old.get("note_sha") == current_sha(stem):
            return old, True
    kind, text = note_text(stem)
    sha = hashlib.sha256(text.encode()).hexdigest()[:16]
    wait_out_window()
    raw, meta = chat(PROMPT.format(stem=stem, kind=kind, text=text), retries=1)
    mode = "whole"
    if "error" in raw:
        # Fallback: the model sometimes spends its whole budget reasoning. Extract section by section.
        raw2, meta2 = extract_chunked(stem, kind, text)
        meta = {**meta2, "seconds": round((meta.get("seconds") or 0) + (meta2.get("seconds") or 0), 1),
                "whole_note_error": raw["error"]}
        raw, mode = raw2, "chunked"
    rec = {"note": stem, "kind": kind, "prompt_version": PROMPT_VERSION, "model": MODEL, "mode": mode,
           "note_sha": sha, "extracted_at": datetime.now().astimezone().isoformat(timespec="seconds"), **meta}
    if "error" in raw:
        rec["error"] = raw["error"]
        rec["raw_content"] = raw.get("raw_content", "")
    else:
        ents, rels, dropped, flipped, retyped = validate(raw, text)
        rec.update({"entities": ents, "relations": rels, "dropped": dropped, "direction_flipped": flipped,
                    "retyped": retyped,
                    "raw_counts": {"entities": len(raw.get("entities") or []), "relations": len(raw.get("relations") or [])}})
    EXTRACT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, indent=1, ensure_ascii=False))
    tmp.replace(out_path)
    return rec, False


def revalidate_saved():
    """Re-apply the current checks to saved extractions (kept + dropped items), without calling Inkling."""
    notes = _notes()
    changed = []
    for p in sorted(EXTRACT_DIR.glob("*.json")):
        rec = json.loads(p.read_text())
        if "error" in rec or rec["note"] not in notes:
            continue
        _, text = note_text(rec["note"], notes)
        raw = {"entities": list(rec.get("entities", [])) + [d["item"] for d in rec.get("dropped", []) if d["kind"] == "entity"],
               "relations": list(rec.get("relations", [])) + list(rec.get("rejected_by_verifier", []))
               + [d["item"] for d in rec.get("dropped", []) if d["kind"] == "relation"]}
        rec.pop("rejected_by_verifier", None)   # verifier verdicts are re-applied by apply-verification
        before = (len(rec.get("entities", [])), len(rec.get("relations", [])))
        ents, rels, dropped, flipped, retyped = validate(raw, text)
        rec.update({"entities": ents, "relations": rels, "dropped": dropped, "direction_flipped": flipped,
                    "retyped": retyped,
                    "checks_version": CHECKS_VERSION})
        p.write_text(json.dumps(rec, indent=1, ensure_ascii=False))
        after = (len(ents), len(rels))
        if before != after or flipped:
            changed.append({"note": rec["note"], "before": before, "after": after, "flipped": len(flipped)})
    return changed


# ---------------------------------------------------------------- sample
def pick_sample(n=20, seed=7):
    notes = _notes()
    src = sorted(s for s, (k, _, _) in notes.items() if k == "source-note")
    evg = sorted(s for s, (k, _, _) in notes.items() if k == "evergreen")
    rng = random.Random(seed)
    fixed = ["notes-on-llm-wiki-v2-what-breaks-at-scale"]
    s = [x for x in fixed if x in src] + rng.sample([x for x in src if x not in fixed], n // 2 - len(fixed))
    e = rng.sample(evg, n - len(s))
    return s + e


# ---------------------------------------------------------------- canonicalization
def load_extractions():
    out = []
    for p in sorted(EXTRACT_DIR.glob("*.json")):
        r = json.loads(p.read_text())
        if "error" not in r:
            out.append(r)
    return out


def load_aliases():
    if ALIASES.exists():
        return json.loads(ALIASES.read_text())
    return {"version": 1, "entities": {}, "merge_candidates": []}


COMPAT = {  # types that may be merged with each other
    "Concept": {"Concept", "Method"}, "Method": {"Method", "Concept", "Tool"}, "Tool": {"Tool", "Method"},
    "Paper": {"Paper"}, "Person": {"Person"}, "Organization": {"Organization"}, "Dataset": {"Dataset"},
}


def string_sim(a, b):
    a, b = singular(norm_name(a)), singular(norm_name(b))
    r = difflib.SequenceMatcher(None, a, b).ratio()
    ta, tb = set(a.split()), set(b.split())
    j = len(ta & tb) / max(1, len(ta | tb))
    return max(r, j)


class Embedder:
    def __init__(self):
        from .graph_ladybug import embedder
        self.f = embedder()
        self.cache = {}

    def vec(self, s):
        if s not in self.cache:
            import math
            v = self.f(s)
            n = math.sqrt(sum(x * x for x in v)) or 1.0
            self.cache[s] = [x / n for x in v]
        return self.cache[s]

    def cos(self, a, b):
        return sum(x * y for x, y in zip(self.vec(a), self.vec(b)))


def canonicalize(extractions, aliases=None, embed=None, str_thr=0.90, cos_thr=0.92, exact_thr=0.97,
                 cand_str=0.75, cand_cos=0.86):
    """Assign every extracted entity mention to a canonical entity id.

    Returns (aliases, mentions) where mentions is a list of dicts with note, surface, type, quote, id.
    Existing alias entries (including reviewed ones) are kept; new surfaces are matched against them.
    """
    aliases = aliases or {"version": 1, "entities": {}, "merge_candidates": []}
    ents = aliases.setdefault("entities", {})
    lookup = {}  # normalized surface -> id
    for eid, e in ents.items():
        lookup[singular(norm_name(e["name"]))] = eid
        for a in e.get("aliases", []):
            lookup[singular(norm_name(a))] = eid
    rejected = {tuple(sorted(p)) for p in aliases.get("rejected_merges", [])}
    candidates = []
    mentions = []
    for ex in extractions:
        for e in ex.get("entities", []):
            surface, typ = e["name"], e["type"]
            key = singular(norm_name(surface))
            how = "alias"
            eid = lookup.get(key)
            if eid is None:
                best = None
                for oid, o in ents.items():
                    if o["type"] not in COMPAT.get(typ, {typ}):
                        continue
                    names = [o["name"]] + o.get("aliases", [])
                    ss = max(string_sim(surface, n) for n in names)
                    if any(variant_conflict(surface, n) for n in names):
                        continue
                    cs = embed.cos(surface, o["name"]) if embed else 0.0
                    score = (ss, cs)
                    if best is None or score > best[0]:
                        best = (score, oid)
                if best is not None:
                    (ss, cs), oid = best
                    pair = tuple(sorted([slug(surface), oid]))
                    auto = (ss >= exact_thr) or (ss >= str_thr and cs >= cos_thr)
                    if auto and pair not in rejected:
                        eid, how = oid, f"auto-merge string={ss:.2f} cos={cs:.2f}"
                    elif (ss >= cand_str or cs >= cand_cos) and pair not in rejected:
                        candidates.append({"a": surface, "b": ents[oid]["name"], "b_id": oid,
                                           "string": round(ss, 3), "cosine": round(cs, 3), "note": ex["note"]})
                if eid is None:
                    base = slug(surface)
                    eid = base
                    i = 2
                    while eid in ents:
                        eid = f"{base}-{i}"
                        i += 1
                    ents[eid] = {"name": surface, "type": typ, "aliases": [], "status": "auto"}
                    lookup[key] = eid
                    how = "new"
            if eid in ents and norm_name(surface) != norm_name(ents[eid]["name"]) and surface not in ents[eid]["aliases"]:
                ents[eid]["aliases"].append(surface)
                lookup[key] = eid
            mentions.append({"note": ex["note"], "kind": ex["kind"], "surface": surface, "type": typ,
                             "quote": e["quote"], "id": eid, "how": how})
    # de-duplicate candidate pairs
    seen, uniq = set(), []
    for c in candidates:
        k = tuple(sorted([norm_name(c["a"]), c["b_id"]]))
        if k not in seen:
            seen.add(k)
            uniq.append(c)
    old = aliases.get("merge_candidates", [])
    oldk = {tuple(sorted([norm_name(c["a"]), c["b_id"]])) for c in old}
    fresh = [c for c in uniq if tuple(sorted([norm_name(c["a"]), c["b_id"]])) not in oldk]
    for c in fresh:
        c.setdefault("status", "pending")
        c.setdefault("review", "Eric to decide: merge / keep separate")
    aliases["merge_candidates"] = old + fresh
    return aliases, mentions


# ---------------------------------------------------------------- prototype graph
def build_proto(extractions, aliases, mentions, path=ENTITY_STORE_DIR):
    from llamabot.components.graphstore import Entity, Relation, ExtractedGraph
    from .graph_ladybug import _store
    import shutil
    path = Path(path)
    # long-running processes (the backfill) cache the corpus; reload if a note was added since
    notes = _notes()
    if any(m["note"] not in notes for m in mentions):
        notes = _notes(refresh=True)
    node_list, rel_list = [], []
    note_ids = sorted({m["note"] for m in mentions if m["note"] in notes})
    for n in note_ids:
        kind = notes[n][0]
        node_list.append(Entity(name=n, label=kind, properties={"title": notes[n][1].get("title", n)}))
    by_id = {}
    for m in mentions:
        by_id.setdefault(m["id"], []).append(m)
    for eid, ms in by_id.items():
        a = aliases["entities"][eid]
        node_list.append(Entity(name=PREFIX + eid, label=a["type"], properties={
            "display": a["name"], "aliases": a.get("aliases", []), "mentions": len({m["note"] for m in ms})}))
    seen_m = set()
    for m in mentions:
        k = (m["id"], m["note"])
        if k in seen_m:
            continue
        seen_m.add(k)
        rel_list.append(Relation(source=PREFIX + m["id"], relation="mentioned_in", target=m["note"],
                                 properties={"quote": m["quote"], "surface": m["surface"]}))
    surf = {}
    for m in mentions:
        surf[(m["note"], singular(norm_name(m["surface"])))] = m["id"]
    ev = {}
    quarantined = 0
    unverified = 0
    for ex in extractions:
        for r in ex.get("relations", []):
            if is_quarantined(r):
                quarantined += 1
                continue
            if r.get("verifier") != "supported":
                unverified += 1
                continue
            s = surf.get((ex["note"], singular(norm_name(r["source"]))))
            t = surf.get((ex["note"], singular(norm_name(r["target"]))))
            if not s or not t or s == t:
                continue
            ev.setdefault((s, r["relation"], t), []).append({"note": ex["note"], "quote": r["quote"], "kind": ex["kind"]})
    # asserted_in: one edge per (entity, note); its properties list every relation that note asserts about it.
    for (s, rel, t), evidence in ev.items():
        rel_list.append(Relation(source=PREFIX + s, relation=rel, target=PREFIX + t, properties={"evidence": evidence}))
    # asserted_in: one edge per (entity, note); its properties list every relation that note asserts about it.
    asserted = {}
    for (s, rel, t), evidence in ev.items():
        for e in evidence:
            for end, other in ((s, t), (t, s)):
                asserted.setdefault((end, e["note"]), []).append(
                    {"relation": rel, "role": "source" if end == s else "target", "other": PREFIX + other,
                     "quote": e["quote"]})
    for (end, note), items in asserted.items():
        rel_list.append(Relation(source=PREFIX + end, relation="asserted_in", target=note,
                                 properties={"assertions": items}))
    # build into a temporary folder, then swap it in, so a failed rebuild keeps the previous store
    t0 = time.time()
    tmp = path.with_name(path.name + ".building")
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    st = _store(tmp)
    try:
        st.reset()
        st.extend([ExtractedGraph(entities=node_list, relations=rel_list)])
        counts = st.query("MATCH (e:Entity) RETURN e.label AS l, count(e) AS n ORDER BY n DESC")
        rcounts = st.query("MATCH ()-[r:Relation]->() RETURN r.relation AS r, count(r) AS n ORDER BY n DESC")
    except Exception:
        st.close()
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    st.close()
    old = path.with_name(path.name + ".old")
    shutil.rmtree(old, ignore_errors=True)
    if path.exists():
        path.rename(old)
    tmp.rename(path)
    shutil.rmtree(old, ignore_errors=True)
    return {"path": str(path), "nodes_by_label": counts, "edges_by_relation": rcounts,
            "entity_relations": len(ev), "quarantined_relations": quarantined, "unverified_relations_skipped": unverified,
            "seconds": round(time.time() - t0, 1)}


def is_quarantined(r):
    return bool(r.get("quarantined")) or r.get("relation") in QUARANTINED_RELATIONS


def mark_quarantined(stems=None):
    """Mark kept relations of a quarantined type in the extraction JSON (idempotent). Nothing is deleted."""
    n = 0
    for p in sorted(EXTRACT_DIR.glob("*.json")):
        if stems is not None and p.stem not in stems:
            continue
        ex = json.loads(p.read_text())
        changed = False
        for r in ex.get("relations", []):
            if r.get("relation") in QUARANTINED_RELATIONS and not r.get("quarantined"):
                r["quarantined"] = True
                r["quarantine_reason"] = ("phase 2b decision: 'uses' held out of the entity graph and site "
                                          "until re-verified")
                changed = True
            if r.get("relation") in QUARANTINED_RELATIONS:
                n += 1
        if changed:
            tmp = p.with_suffix(".tmp")
            tmp.write_text(json.dumps(ex, indent=1, ensure_ascii=False))
            tmp.replace(p)
    return {"quarantined": n, "types": sorted(QUARANTINED_RELATIONS)}


# ---------------------------------------------------------------- verifier pass
VERIFIER_VERSION = "v2"
VERIFY_DIR = ENT_DIR / "verifications"

VERIFIER_SCHEMA = {
    "type": "object",
    "properties": {"judgments": {"type": "array", "items": {
        "type": "object",
        "properties": {"id": {"type": "integer"},
                       "verdict": {"type": "string", "enum": ["supported", "co_mention", "wrong_direction", "wrong_type", "measured_by"]},
                       "reason": {"type": "string"}},
        "required": ["id", "verdict", "reason"]}}},
    "required": ["judgments"],
}

VERIFIER_PROMPT = """You check candidate relations extracted from a wiki note. For each candidate you get the relation
"source RELATION target" and the verbatim quote it came from. Judge ONLY from the quote.

Relation meanings (read "source RELATION target"):
- uses: source uses, calls or is built on target.
- improves_on: source does better than, or extends, target.
- part_of: source is a component or stage of target.
- proposed_by: source was introduced by target (a Person or Organization).
- evaluated_on: source was tested or measured on target (a Dataset or benchmark).
- contrasts_with: source and target are set against each other or are alternatives.
- depends_on: source needs target to work.

Special rules for "uses":
- Accept "source uses target" ONLY when the quote says the source actively employs, runs, calls, or is built with
  the target (e.g. "hybrid search fuses ... with reciprocal rank fusion", "OAP intercepts tool calls in a before_tool_call hook").
- Reject (co_mention) when the target is a metric or statistic that the source reports, defines or is scored by
  (e.g. "the GAUGE audit ... ranking validity from rho=0.71 to 0.80"). If the quote clearly says the source is
  evaluated or scored WITH that metric, answer measured_by instead.
- Reject when the target is a location or medium: "generated ... in hidden reasoning", "in an AEAD blob".
- Reject when the target is a means or attack vector: "stolen via Cross-Model Replay", "communicated via processor
  cache timing", "shared findings through the Frontier Model Forum".
- Reject when the target is content the source carries or returns: "an encrypted block carrying a data-exfiltration
  instruction", "OpenAI returns the encrypted reasoning item".

Verdicts:
- supported: the quote itself asserts this relation, in this direction, with this relation type.
- co_mention: both names appear, but the quote does not assert this relation (it only mentions them together,
  or says something else about them).
- wrong_direction: the quote asserts the relation the other way round.
- wrong_type: the quote asserts a relation between them, but a different relation type fits better.

Examples:
- "NSFOCUS reports on the August 10, 2026 paper by MATS Research" / NSFOCUS uses MATS Research -> co_mention.
- "the best-performing Gemini 3.1 Pro shows exact match 0.849 versus kappa 0.511" / Gemini 3.1 Pro uses kappa -> co_mention.
- "over 96 percent of SWE-Bench no-interaction cases show the reasoning never mentioning the solution" /
  LLM-as-a-judge evaluated_on SWE-Bench -> co_mention.
- "HarnessOpt-Bench: Evaluating LLMs at Harness Optimization" / harness optimization evaluated_on HarnessOpt-Bench -> co_mention.
- "Moonshot AI, the developer of Kimi" / Moonshot AI proposed_by Kimi -> wrong_direction.
- "Agentic-Verifier-Qwen3-4B reaches 79.0% on MATH500" / Agentic-Verifier-Qwen3-4B evaluated_on MATH500 -> supported.

Return one judgment per candidate id. Keep each reason under 20 words.

CANDIDATES:
{candidates}
"""


def verify_note(stem, force=False):
    ex_path = EXTRACT_DIR / f"{stem}.json"
    ex = json.loads(ex_path.read_text())
    out_path = VERIFY_DIR / f"{stem}.json"
    if out_path.exists() and not force:
        old = json.loads(out_path.read_text())
        if old.get("verifier_version") == VERIFIER_VERSION and "error" not in old:
            return old, True
    rels = list(ex.get("relations", [])) + list(ex.get("rejected_by_verifier", []))
    rec = {"note": stem, "verifier_version": VERIFIER_VERSION, "candidates": len(rels)}
    if not rels or "error" in ex:
        rec.update({"judgments": [], "seconds": 0})
    else:
        lines = []
        for i, r in enumerate(rels):
            lines.append(f'[{i}] {r["source"]} {r["relation"]} {r["target"]}\n    quote: "{r["quote"]}"')
        wait_out_window()
        raw, meta = chat(VERIFIER_PROMPT.format(candidates="\n".join(lines)), schema=VERIFIER_SCHEMA,
                         max_tokens=8000, retries=1)
        rec.update(meta)
        if "error" in raw:
            rec["error"] = raw["error"]
        else:
            js = {int(j["id"]): j for j in raw.get("judgments", []) if isinstance(j, dict) and str(j.get("id", "")).isdigit()}
            rec["judgments"] = [{"id": i, "source": r["source"], "relation": r["relation"], "target": r["target"],
                                 "verdict": (js.get(i) or {}).get("verdict", "missing"),
                                 "reason": (js.get(i) or {}).get("reason", "")} for i, r in enumerate(rels)]
    VERIFY_DIR.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, indent=1, ensure_ascii=False))
    tmp.replace(out_path)
    return rec, False



MEASURED_RE = re.compile(r"\b(measured|evaluated|scored|assessed|graded)\s+(by|with|using|in)\b", re.I)


def evaluated_with_metric(quote):
    return bool(MEASURED_RE.search(quote or ""))

def apply_verification(stems=None):
    """Split each extraction's relations into verified and rejected_by_verifier."""
    summary = {"verified": 0, "rejected": 0, "missing_verdict": 0, "notes_without_verification": 0}
    for p in sorted(EXTRACT_DIR.glob("*.json")):
        if stems is not None and p.stem not in stems:
            continue
        ex = json.loads(p.read_text())
        if "error" in ex:
            continue
        vp = VERIFY_DIR / p.name
        if not vp.exists():
            summary["notes_without_verification"] += 1
            continue
        v = json.loads(vp.read_text())
        if "error" in v:
            summary["notes_without_verification"] += 1
            continue
        pool = ex.get("relations", []) + ex.get("rejected_by_verifier", [])
        by_key = {}
        for r in pool:
            by_key[(r["source"], r["relation"], r["target"])] = r
        verdicts = {(j["source"], j["relation"], j["target"]): j for j in v.get("judgments", [])}
        etypes = {singular(norm_name(e["name"])): e["type"] for e in ex.get("entities", [])}
        kept, rejected = [], []
        for k, r in by_key.items():
            j = verdicts.get(k)
            verdict = j["verdict"] if j else "missing"
            r = {k2: v2 for k2, v2 in r.items() if k2 not in ("original_relation", "rule")}
            r.update({"verifier": verdict, "verifier_reason": j["reason"] if j else ""})
            if r["relation"] == "uses" and etypes.get(singular(norm_name(r["target"]))) == "Metric":
                if verdict == "measured_by" and evaluated_with_metric(r["quote"]):
                    r["original_relation"] = "uses"
                    r["relation"] = "measured_by"
                    r["rule"] = "uses with Metric object -> measured_by (quote says evaluated with the metric)"
                    kept.append(r)
                    summary["measured_by"] = summary.get("measured_by", 0) + 1
                else:
                    r["rule"] = "uses with Metric object dropped"
                    rejected.append(r)
                    summary["uses_metric_dropped"] = summary.get("uses_metric_dropped", 0) + 1
                continue
            if verdict == "supported":
                kept.append(r)
            else:
                rejected.append(r)
                if verdict == "missing":
                    summary["missing_verdict"] += 1
        ex["relations"], ex["rejected_by_verifier"] = kept, rejected
        summary["verified"] += len(kept)
        summary["rejected"] += len(rejected)
        p.write_text(json.dumps(ex, indent=1, ensure_ascii=False))
    return summary


def post_canon(aliases, mentions):
    """Fold hyphen/space duplicate ids and drop orphan auto entries. Returns (aliases, mentions, orphans)."""
    # fold ids whose names differ only by hyphen/space (e.g. an older "chain-of-thought" entry)
    ids = list(aliases["entities"])
    for i, ka in enumerate(ids):
        if ka not in aliases["entities"] or aliases["entities"][ka].get("status") == "reviewed":
            continue
        for kb in ids[i + 1:]:
            if kb not in aliases["entities"] or aliases["entities"][kb].get("status") == "reviewed":
                continue
            ea, eb = aliases["entities"][ka], aliases["entities"][kb]
            if singular(norm_name(ea["name"])) == singular(norm_name(eb["name"])) and \
                    ea["type"] in COMPAT.get(eb["type"], {eb["type"]}):
                keep, drop = (ka, kb) if len(ka) <= len(kb) else (kb, ka)
                ek, ed = aliases["entities"][keep], aliases["entities"].pop(drop)
                for nm in [ed["name"]] + ed.get("aliases", []):
                    if norm_name(nm) != norm_name(ek["name"]) and nm not in ek["aliases"]:
                        ek["aliases"].append(nm)
                for m in mentions:
                    if m["id"] == drop:
                        m["id"] = keep
                        m["how"] = "auto-merge hyphen/space"
    used = {m["id"] for m in mentions}
    orphans = [k for k, e in aliases["entities"].items() if k not in used and e.get("status") != "reviewed"]
    for k in orphans:
        del aliases["entities"][k]
    return aliases, mentions, orphans


# ---------------------------------------------------------------- incremental: new / changed notes, hourly hook, backfill
def current_sha(stem, notes=None):
    _, text = note_text(stem, notes)
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def note_status(stem, notes=None):
    """'new' (no extraction), 'changed' (note text differs from the extracted version),
    'extract_error', 'unverified' (no good verifier verdicts yet), or 'done'."""
    ep = EXTRACT_DIR / f"{stem}.json"
    if not ep.exists():
        return "new"
    ex = json.loads(ep.read_text())
    if "error" in ex or ex.get("prompt_version") != PROMPT_VERSION:
        return "extract_error"
    if ex.get("note_sha") != current_sha(stem, notes):
        return "changed"
    vp = VERIFY_DIR / f"{stem}.json"
    if not vp.exists():
        return "unverified"
    v = json.loads(vp.read_text())
    if "error" in v or v.get("verifier_version") != VERIFIER_VERSION:
        return "unverified"
    return "done"


def pending_notes(notes=None):
    notes = notes if notes is not None else _notes()
    out = {}
    for stem in sorted(notes):
        st = note_status(stem, notes)
        if st != "done":
            out[stem] = st
    return out


def process_note(stem, force_extract=False):
    """Extract (if needed), verify, apply verdicts for one note. Returns a summary dict."""
    t0 = time.time()
    notes = _notes()
    st = note_status(stem, notes)
    res = {"note": stem, "status_before": st}
    if st in ("new", "changed", "extract_error") or force_extract:
        if st == "changed":
            # keep the previous extraction for reference
            old = EXTRACT_DIR / f"{stem}.json"
            hist = ENT_DIR / "history"
            hist.mkdir(parents=True, exist_ok=True)
            (hist / f"{stem}.{json.loads(old.read_text()).get('note_sha', 'old')}.json").write_text(old.read_text())
        ex, _ = extract_note(stem, force=True)
        res["extract_error"] = ex.get("error")
        if "error" in ex:
            res.update({"ok": False, "seconds": round(time.time() - t0, 1)})
            return res
    v, _ = verify_note(stem, force=True if st in ("new", "changed", "extract_error") else False)
    res["verify_error"] = v.get("error")
    apply_verification(stems=[stem])
    mark_quarantined(stems=[stem])
    res["status_after"] = note_status(stem, notes)
    res["ok"] = res["status_after"] == "done"
    res["seconds"] = round(time.time() - t0, 1)
    return res


def rebuild_entity_store(embed=True):
    ex = load_extractions()
    aliases, mentions = canonicalize(ex, load_aliases(), Embedder() if embed else None)
    aliases, mentions, orphans = post_canon(aliases, mentions)
    ALIASES.write_text(json.dumps(aliases, indent=1, ensure_ascii=False) + "\n")
    (ENT_DIR / "mentions.json").write_text(json.dumps(mentions, indent=1, ensure_ascii=False) + "\n")
    b = build_proto(ex, aliases, mentions)
    return {"canonical_entities": len(aliases["entities"]), "mentions": len(mentions),
            "entity_relations": b["entity_relations"], "quarantined_relations": b["quarantined_relations"],
            "store": b["path"]}


LOCK_PATH = Path(os.environ.get("KG_CACHE", os.path.expanduser("~/.cache/kg-wiki"))) / "kg.lock"
STATE_PATH = ENT_DIR / "state.json"
BACKFILL_LOG = Path(os.path.expanduser("~/.cache/kg-wiki/entity-backfill.log"))
# Worst observed time for one note (extract 562 s + verify 58 s); do not start a note with less budget than this.
NOTE_BUDGET_S = 720
STATE_LOCK = ENT_DIR / ".state.lock"


def log_line(msg, log_path=None):
    line = f"{datetime.now().astimezone().isoformat(timespec='seconds')} {msg}"
    if not log_path or sys.stdout.isatty():
        print(line, flush=True)
    if log_path:
        with open(log_path, "a") as f:
            f.write(line + "\n")


def seconds_until_next_top(now=None, margin_s=180):
    """Seconds from now until `margin_s` before the next :00."""
    from datetime import timedelta
    now = now or datetime.now()
    nxt = (now.replace(minute=0, second=0, microsecond=0) + timedelta(hours=1))
    return (nxt - now).total_seconds() - margin_s


def in_backfill_pause(now=None):
    """Backfill yields Inkling and the lock to the hourly job from :55 to :10."""
    now = now or datetime.now()
    return now.minute >= 50 or now.minute < 10


def wait_backfill_pause(log_path=None):
    announced = False
    while in_backfill_pause():
        if not announced:
            log_line("[pause] :50-:10 window (no new notes), waiting", log_path)
            announced = True
        time.sleep(20)
    if announced:
        log_line("[pause] window over, resuming", log_path)


def notes_touched_since(base):
    """Stems of note files added or modified between `base` and HEAD."""
    import subprocess
    if not base:
        return set()
    try:
        out = subprocess.run(["git", "-C", str(REPO), "diff", "--name-only", "--diff-filter=AM", base, "HEAD",
                              "--", "evergreen", "source-notes"], capture_output=True, text=True, timeout=60).stdout
    except Exception:
        return set()
    return {Path(l).stem for l in out.splitlines() if l.endswith(".md")}


def load_state():
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text())
    return {}


def save_state(update):
    import fcntl
    with open(STATE_LOCK, "w") as lf:
        fcntl.flock(lf, fcntl.LOCK_EX)
        st = load_state()
        st.update(update)
        tmp = STATE_PATH.with_suffix(".tmp")
        tmp.write_text(json.dumps(st, indent=1) + "\n")
        tmp.replace(STATE_PATH)


def hourly_candidates(base=None):
    """Pending notes that are new or changed since the last entity hook (or `base`), or extracted but unverified."""
    notes = _notes()
    pend = pending_notes(notes)
    base = base or load_state().get("last_hook_head")
    touched = notes_touched_since(base)
    out = {}
    for stem, st in pend.items():
        if st in ("changed", "unverified") or stem in touched:
            out[stem] = st
    return out, base


def git_head():
    import subprocess
    return subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()


def hourly_hook(base=None, workers=2, log_path=None):
    cands, used_base = hourly_candidates(base)
    budget = seconds_until_next_top()
    summary = {"candidates": len(cands), "base": used_base, "budget_s": round(budget), "processed": [],
               "deferred": []}
    log_line(f"[entities] hook start candidates={len(cands)} budget={round(budget)}s base={used_base}", log_path)
    todo = sorted(cands, key=lambda s: (cands[s] == "new", s))
    if todo and budget < NOTE_BUDGET_S:
        summary["deferred"] = todo
        summary["reason"] = "not enough time before the next :00"
    else:
        deadline = time.time() + budget
        from concurrent.futures import ThreadPoolExecutor, as_completed
        with ThreadPoolExecutor(max_workers=workers) as pool:
            running = {}
            while todo or running:
                while todo and len(running) < workers and deadline - time.time() >= NOTE_BUDGET_S:
                    stem = todo.pop(0)
                    running[pool.submit(process_note, stem)] = stem
                if not running:
                    summary["deferred"] = todo
                    if todo:
                        summary["reason"] = "not enough time before the next :00"
                    break
                done = next(as_completed(list(running)))
                stem = running.pop(done)
                try:
                    r = done.result()
                except Exception as e:
                    r = {"note": stem, "ok": False, "error": str(e)[:300]}
                summary["processed"].append(r)
                log_line(f"[entities] {json.dumps(r)}", log_path)
    if summary["processed"]:
        try:
            summary["rebuild"] = rebuild_entity_store()
        except Exception as e:
            summary["rebuild_error"] = str(e)[:300]
    if not summary["deferred"]:
        save_state({"last_hook_head": git_head(), "last_hook_at": datetime.now().astimezone().isoformat(timespec="seconds")})
    log_line(f"[entities] hook done processed={len(summary['processed'])} deferred={len(summary['deferred'])}", log_path)
    return summary


def backfill(workers=2, log_path=BACKFILL_LOG, rebuild_every=10, max_notes=None):
    """Resumable backfill over every pending note. 2 workers; starts no new note :50-:10; rebuilds the entity store every
    `rebuild_every` finished notes (and at the end) under the shared kg lock."""
    import fcntl
    from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
    notes = _notes()
    pend = pending_notes(notes)
    todo = sorted(pend, key=lambda s: (pend[s] == "new", s))
    total = len(notes)
    done_at_start = total - len(todo)
    log_line(f"[backfill] start pid={os.getpid()} notes={total} done={done_at_start} pending={len(todo)} "
             f"workers={workers}", log_path)
    t_start = time.time()
    finished, failed, since_rebuild = 0, 0, 0
    active_seconds = 0.0
    running = {}
    attempts = {}

    def locked_rebuild():
        with open(LOCK_PATH, "w") as lf:
            fcntl.flock(lf, fcntl.LOCK_EX)
            r = rebuild_entity_store()
        log_line(f"[backfill] rebuilt entity store {json.dumps(r)}", log_path)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        while todo or running:
            if todo and len(running) < workers:
                wait_backfill_pause(log_path)
            t_active = time.time()
            while todo and len(running) < workers and not in_backfill_pause():
                if max_notes is not None and finished + failed + len(running) >= max_notes:
                    todo = []
                    break
                stem = todo.pop(0)
                running[pool.submit(process_note, stem)] = stem
            if not running:
                continue
            done, _ = wait(list(running), return_when=FIRST_COMPLETED, timeout=60)
            active_seconds += time.time() - t_active
            for fut in done:
                stem = running.pop(fut)
                try:
                    r = fut.result()
                except Exception as e:
                    r = {"note": stem, "ok": False, "error": str(e)[:300]}
                if r.get("ok"):
                    finished += 1
                    since_rebuild += 1
                else:
                    failed += 1
                    attempts[stem] = attempts.get(stem, 0) + 1
                    if attempts[stem] < 2:
                        todo.append(stem)   # one retry at the end of the queue
                        failed -= 1
                rate = finished / (active_seconds / 3600) if active_seconds > 0 else 0
                log_line(f"[backfill] {json.dumps(r)} | finished={finished} failed={failed} queued={len(todo)} "
                         f"running={len(running)}", log_path)
            if since_rebuild >= rebuild_every:
                try:
                    locked_rebuild()
                except Exception as e:
                    log_line(f"[backfill] rebuild error (ignored): {str(e)[:300]}", log_path)
                since_rebuild = 0
    if since_rebuild:
        try:
            locked_rebuild()
        except Exception as e:
            log_line(f"[backfill] rebuild error (ignored): {str(e)[:300]}", log_path)
    log_line(f"[backfill] end finished={finished} failed={failed} elapsed={round(time.time() - t_start)}s", log_path)


# ---------------------------------------------------------------- CLI
def main(argv=None):
    ap = argparse.ArgumentParser(prog="kgindex.entities")
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("sample"); p.add_argument("--n", type=int, default=20); p.add_argument("--seed", type=int, default=7)
    p.add_argument("--out", required=True)
    p = sp.add_parser("extract"); p.add_argument("--notes", required=True); p.add_argument("--workers", type=int, default=2)
    p.add_argument("--force", action="store_true")
    p = sp.add_parser("canon"); p.add_argument("--no-embed", action="store_true")
    sp.add_parser("build")
    sp.add_parser("stats")
    sp.add_parser("revalidate")
    p = sp.add_parser("verify"); p.add_argument("--notes", required=True); p.add_argument("--workers", type=int, default=2)
    p.add_argument("--force", action="store_true")
    sp.add_parser("apply-verification")
    sp.add_parser("quarantine")
    p = sp.add_parser("hourly"); p.add_argument("--base"); p.add_argument("--workers", type=int, default=2)
    p = sp.add_parser("backfill"); p.add_argument("--workers", type=int, default=2)
    p.add_argument("--rebuild-every", type=int, default=10); p.add_argument("--max-notes", type=int)
    sp.add_parser("pending")
    p = sp.add_parser("cypher"); p.add_argument("query")
    a = ap.parse_args(argv)

    if a.cmd == "sample":
        s = pick_sample(a.n, a.seed)
        Path(a.out).write_text(json.dumps(s, indent=1))
        print(json.dumps(s, indent=1))
    elif a.cmd == "extract":
        stems = json.loads(Path(a.notes).read_text())
        _notes()
        with ThreadPoolExecutor(max_workers=a.workers) as ex:
            for stem, (rec, cached) in zip(stems, ex.map(lambda s: extract_note(s, a.force), stems)):
                print(json.dumps({"note": stem, "cached": cached, "seconds": rec.get("seconds"),
                                  "entities": len(rec.get("entities", [])), "relations": len(rec.get("relations", [])),
                                  "dropped": len(rec.get("dropped", [])), "error": rec.get("error"),
                                  "completion_tokens": rec.get("completion_tokens")}), flush=True)
    elif a.cmd == "canon":
        ex = load_extractions()
        emb = None if a.no_embed else Embedder()
        aliases, mentions = canonicalize(ex, load_aliases(), emb)
        aliases, mentions, orphans = post_canon(aliases, mentions)
        ENT_DIR.mkdir(parents=True, exist_ok=True)
        ALIASES.write_text(json.dumps(aliases, indent=1, ensure_ascii=False, sort_keys=False) + "\n")
        (ENT_DIR / "mentions.json").write_text(json.dumps(mentions, indent=1, ensure_ascii=False) + "\n")
        print(json.dumps({"extractions": len(ex), "mentions": len(mentions), "canonical_entities": len(aliases["entities"]),
                          "orphans_removed": len(orphans),
                          "merge_candidates": len(aliases["merge_candidates"])}))
    elif a.cmd == "build":
        ex = load_extractions()
        aliases = load_aliases()
        mentions = json.loads((ENT_DIR / "mentions.json").read_text())
        print(json.dumps(build_proto(ex, aliases, mentions), indent=1))
    elif a.cmd == "revalidate":
        print(json.dumps(revalidate_saved(), indent=1))
    elif a.cmd == "verify":
        stems = json.loads(Path(a.notes).read_text())
        _notes()
        with ThreadPoolExecutor(max_workers=a.workers) as ex:
            for stem, (rec, cached) in zip(stems, ex.map(lambda s: verify_note(s, a.force), stems)):
                vs = [j["verdict"] for j in rec.get("judgments", [])]
                print(json.dumps({"note": stem, "cached": cached, "seconds": rec.get("seconds"),
                                  "candidates": rec.get("candidates"),
                                  "supported": vs.count("supported"), "other": len(vs) - vs.count("supported"),
                                  "error": rec.get("error")}), flush=True)
    elif a.cmd == "apply-verification":
        print(json.dumps(apply_verification(), indent=1))
    elif a.cmd == "quarantine":
        print(json.dumps(mark_quarantined(), indent=1))
    elif a.cmd == "hourly":
        try:
            print(json.dumps(hourly_hook(a.base, a.workers), indent=1))
        except Exception as e:   # never fail the caller (the hourly job)
            print(json.dumps({"error": str(e)[:500]}))
    elif a.cmd == "backfill":
        backfill(a.workers, rebuild_every=a.rebuild_every, max_notes=a.max_notes)
    elif a.cmd == "pending":
        from collections import Counter
        pend = pending_notes()
        print(json.dumps({"pending": len(pend), "by_status": dict(Counter(pend.values())),
                          "notes_total": len(_notes())}, indent=1))
    elif a.cmd == "cypher":
        from .graph_ladybug import _store
        st = _store(ENTITY_STORE_DIR)
        try:
            for r in st.query(a.query):
                print(json.dumps(r, ensure_ascii=False, default=str))
        finally:
            st.close()
    elif a.cmd == "stats":
        ex = load_extractions()
        secs = [e["seconds"] for e in ex if e.get("seconds")]
        pt = [e.get("prompt_tokens") or 0 for e in ex]
        ct = [e.get("completion_tokens") or 0 for e in ex]
        print(json.dumps({"notes": len(ex), "seconds_total": round(sum(secs), 1),
                          "seconds_mean": round(sum(secs) / max(1, len(secs)), 1),
                          "prompt_tokens_mean": round(sum(pt) / max(1, len(pt))),
                          "completion_tokens_mean": round(sum(ct) / max(1, len(ct))),
                          "entities_kept": sum(len(e.get("entities", [])) for e in ex),
                          "relations_kept": sum(len(e.get("relations", [])) for e in ex),
                          "dropped": sum(len(e.get("dropped", [])) for e in ex)}, indent=1))


if __name__ == "__main__":
    main()
