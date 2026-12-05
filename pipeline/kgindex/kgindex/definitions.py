"""Short definitions for entity pages (GM-9).

For every canonical entity in knowledge-graph/entities/aliases.json, Inkling writes a 1-2 sentence definition
grounded ONLY in the passages of the notes where the entity is mentioned. A second Inkling pass checks that the
passages support it. Only definitions with verdict "supported" are shown on the site.

Source of truth: knowledge-graph/entities/definitions.json
  {"prompt_version": ..., "definitions": {entity_id: {name, type, text, source_notes, verdict, verifier_reason,
                                                     evidence_quote, input_hash, model, generated_at, ...}}}
An entity is regenerated only when its inputs change (name, type, aliases, mention quotes and their context) or
when the prompt version changes.

CLI (from pipeline/kgindex):
  uv run python -m kgindex.definitions run [--workers 1] [--batch 4] [--deadline-min N] [--limit N]
  uv run python -m kgindex.definitions stats
"""
import argparse
import fcntl
import hashlib
import json
import os
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

from . import entities as E

DEF_PROMPT_VERSION = "d4"
DEF_PATH = E.ENT_DIR / "definitions.json"
DEF_LOCK = E.ENT_DIR / ".definitions.lock"
DEF_LOG = Path(os.path.expanduser("~/.cache/kg-wiki/entity-definitions.log"))
URL = E.URL
MODEL = E.MODEL
MAX_PASSAGES = 6
MAX_PASSAGE_CHARS = 1100

TYPE_HINT = {
    "Concept": "an idea, problem, failure mode or property",
    "Method": "a technique, algorithm or pattern",
    "Tool": "a piece of software, a library, a product or a model",
    "Paper": "a paper, article or blog post",
    "Person": "a person",
    "Organization": "an organization, company or lab",
    "Dataset": "a dataset or benchmark",
    "Metric": "a measure used to score something",
}

GEN_PROMPT = """You write short definitions for entities in a wiki about agentic engineering and agentic data science. Each definition will appear at the top of that entity's page.

For each entity, use ONLY the passages listed under it, which are the places in the wiki's notes where the entity is mentioned. Do not add facts from your own knowledge, even if you know them (for example, do not say who makes a model unless a passage says so).

A definition says what the entity IS: what kind of thing it is (for example "a coding agent", "an AI lab", "a benchmark of software-engineering tasks", "a failure mode"), and what it does, measures or is used for, but only when the passages say so.
Do not list what the entity did, found, reported or said in particular cases. Never refer to the notes themselves ("whose notes describe...", "the passages say..."); write about the entity.
If the passages say what the entity is, write a definition of 1-2 sentences. If the passages only mention the entity in passing (for example in a list of tools, or as the author of a study) and do not say what kind of thing it is, return an empty definition and set "enough_evidence" to false. An empty definition is better than a guess.
The TYPE line is the entity's type in the wiki's entity graph. You may use that type as the category (for example "X is a dataset", "X is a metric", or for a Tool "X is a model" or "X is a software tool" when the name or passages make that clear), but everything else in the definition must come from the passages. Don't guess a more specific category than the type supports (for a Tool, don't say "coding agent" unless a passage says so).

Style for each definition:
- Start with the entity's name, then say what it is: "<Name> is a ...", or "A <name> is ..." for a common noun.
- Plain, ordinary words. Write it the way you would explain it to a colleague out loud.
- A person or a team does the verbs where possible. Don't make an inanimate thing "answer", "argue", "want" or "see".
- Don't stack three or more nouns in a row as modifiers. Use "of", "for" or a short clause instead.
- Keep the word "that" in clauses like "the set that the team labeled".
- Don't invent labels or coined terms.
- No em dashes. At most 45 words.

Return JSON only, one item per entity id:
{"items": [{"id": "<entity id>", "enough_evidence": true or false, "definition": "...", "evidence_quote": "a short verbatim span copied from that entity's passages that supports the definition"}]}

ENTITIES:
{blocks}
"""

VERIFY_PROMPT = """You check proposed definitions of entities against the passages from the wiki's notes where each entity is mentioned. Judge ONLY from the passages.

A good definition says what the entity IS: what kind of thing it is, and what it does, measures or is used for. It is not a list of findings or claims about the entity.

Verdicts:
- supported: the passages state or directly imply what the definition says the entity is, and the definition adds nothing that the passages do not support.
- not_a_definition: the text mostly reports findings, numbers, or things the entity did, reported or said in particular cases, instead of saying what kind of thing the entity is. Also use this when the text talks about the notes ("whose notes describe...") instead of the entity.
- unsupported: the definition says something about the entity that the passages do not say (for example, who made it, or what it is used for, when the passages don't say that). The TYPE line is the entity's type in the wiki's entity graph, so a definition may use that type as its category (for example "X is a dataset" or "X is a metric") even if the passages do not repeat it; for a Tool, "model" or "software tool" is fine when the name or passages make it clear. A more specific category (for example "coding agent" or "AI lab") needs support in the passages. If the definition only gives the category and says nothing else about the entity, that is fine only when the passages give nothing more.
- wrong: the definition misreads the passages, mixes it up with another thing in the passage, or describes a different thing.

Examples (these show how to judge; the passages are shortened):
- Definition: "Karpathy is a person who reports moving from 80% manual coding to 80% agent coding." Passage: "Karpathy reports moving from roughly 80% manual coding to 80% agent coding in a month". Verdict: not_a_definition, because it lists what he reported and says nothing about who he is.
- Definition: "Anthropic is an AI lab whose studies cover agentic systems." Passage: "citing an Anthropic study reporting a 47% drop-off in debugging skills". Verdict: unsupported, because the passage never says that Anthropic is a lab.
- Definition: "GPT-4o is a model used in benchmarks to compare vulnerability discrimination." Passage: "GPT-4o reaches 0.71 on the pairwise vulnerability benchmark". Verdict: not_a_definition if the passage never calls it a model; unsupported if "model" is your own knowledge.
- Definition: "Claude Code is a coding tool whose notes describe it recreating deleted files." Verdict: not_a_definition, because it talks about the notes.
- Definition: "A golden set is a reference dataset used to calibrate a judge, refreshed with production traffic." Passage: "A calibrated judge needs a golden set that refreshes with production traffic". Verdict: supported.

Return JSON only, one judgment per entity id:
{"judgments": [{"id": "<entity id>", "verdict": "supported|not_a_definition|unsupported|wrong", "reason": "under 25 words"}]}

ENTITIES:
{blocks}
"""


# ---------------------------------------------------------------- inputs: passages per canonical entity
def _note_body(stem):
    for d in ("evergreen", "source-notes"):
        p = E.REPO / d / f"{stem}.md"
        if p.exists():
            t = p.read_text(encoding="utf-8")
            t = re.sub(r"^---\n.*?\n---\n", "", t, flags=re.S)
            t = re.split(r"^## (?:Where it comes from|What this builds on|How it relates)\s*$", t, flags=re.M)[0]
            return t
    return ""


def _sentences(par):
    return re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(\[])", par)


def context_for(stem, quote, surface, bodies):
    """The sentence holding the mention quote, plus one sentence on each side (capped)."""
    if stem not in bodies:
        bodies[stem] = _note_body(stem)
    body = bodies[stem]
    paras = [p for p in re.split(r"\n\s*\n", body) if p.strip() and not p.strip().startswith("#")]
    q = E.norm_quote(quote).lower()
    for p in paras:
        pn = E.norm_quote(p)
        i = pn.lower().find(q) if q else -1
        if i < 0:
            continue
        sents = _sentences(pn)
        pos, idx = 0, 0
        for k, s in enumerate(sents):
            if pos + len(s) >= i:
                idx = k
                break
            pos += len(s) + 1
        ctx = " ".join(sents[max(0, idx - 1): idx + 2])
        if len(ctx) > MAX_PASSAGE_CHARS:
            j = ctx.lower().find(q)
            lo = max(0, j - MAX_PASSAGE_CHARS // 2)
            ctx = ctx[lo: lo + MAX_PASSAGE_CHARS]
        return ctx
    s = E.norm_quote(surface).lower()
    for p in paras:
        pn = E.norm_quote(p)
        i = pn.lower().find(s) if s else -1
        if i >= 0:
            return pn[max(0, i - 300): i + 500]
    return E.norm_quote(quote)


def _read_json_retry(p, tries=5):
    for i in range(tries):
        try:
            return json.loads(Path(p).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            if i == tries - 1:
                raise
            time.sleep(2)


def load_inputs():
    """{eid: {"name", "type", "aliases", "passages": [{"note", "quote", "context"}]}} for canonical entities that
    have at least one mention. Uses mentions.json (canonical ids) written by the entity store rebuild."""
    aliases = _read_json_retry(E.ALIASES)["entities"]
    mentions = _read_json_retry(E.ENT_DIR / "mentions.json")
    bodies = {}
    out = {}
    for m in mentions:
        eid = m["id"]
        if eid not in aliases:
            continue
        e = aliases[eid]
        rec = out.setdefault(eid, {"name": e["name"], "type": e["type"],
                                   "aliases": sorted(a for a in e.get("aliases", [])
                                                     if E.norm_name(a) != E.norm_name(e["name"])),
                                   "passages": []})
        ctx = context_for(m["note"], m.get("quote", ""), m.get("surface", ""), bodies)
        if any(p["context"] == ctx for p in rec["passages"]):
            continue
        rec["passages"].append({"note": m["note"], "quote": m.get("quote", ""), "context": ctx})
    for rec in out.values():
        rec["passages"] = rec["passages"][:MAX_PASSAGES]
    return out


def input_hash(rec):
    blob = json.dumps({"v": DEF_PROMPT_VERSION, "name": rec["name"], "type": rec["type"], "aliases": rec["aliases"],
                       "passages": rec["passages"]}, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


def load_definitions():
    if DEF_PATH.exists():
        try:
            return _read_json_retry(DEF_PATH)
        except ValueError:
            pass
    return {"prompt_version": DEF_PROMPT_VERSION, "definitions": {}}


def save_definitions(update):
    """Merge `update` ({eid: record}) into definitions.json under a lock, atomically, dropping ids that no longer
    exist as canonical entities."""
    with open(DEF_LOCK, "w") as lf:
        fcntl.flock(lf, fcntl.LOCK_EX)
        d = load_definitions()
        d["prompt_version"] = DEF_PROMPT_VERSION
        d.setdefault("definitions", {}).update(update)
        try:
            aliases = _read_json_retry(E.ALIASES)["entities"]
            d["definitions"] = {k: v for k, v in d["definitions"].items() if k in aliases}
        except Exception:
            pass
        d["updated_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
        tmp = DEF_PATH.with_suffix(".tmp")
        tmp.write_text(json.dumps(d, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
        tmp.replace(DEF_PATH)
    return d


# ---------------------------------------------------------------- Inkling
def chat_json(prompt, max_tokens=6000, timeout=600, retries=1):
    body = {"model": MODEL, "messages": [{"role": "user", "content": prompt}], "temperature": 0,
            "max_tokens": max_tokens, "reasoning_effort": "low"}
    last, content = None, ""
    t0 = time.time()
    for _ in range(retries + 1):
        try:
            req = urllib.request.Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req, timeout=timeout))
            content = r["choices"][0]["message"].get("content") or ""
            return E._loads_lenient(content), {"seconds": round(time.time() - t0, 1),
                                               "completion_tokens": (r.get("usage") or {}).get("completion_tokens")}
        except Exception as e:
            last = e
            time.sleep(3)
    return {"error": str(last)[:300], "raw_content": content[:2000]}, {"seconds": round(time.time() - t0, 1)}


def _block(eid, rec, definition=None):
    lines = [f"[{eid}] ENTITY: {rec['name']}", f"TYPE: {rec['type']} ({TYPE_HINT.get(rec['type'], '')})"]
    if rec["aliases"]:
        lines.append(f"ALSO CALLED: {', '.join(rec['aliases'])}")
    if definition is not None:
        lines.append(f"PROPOSED DEFINITION: {definition}")
    lines.append("PASSAGES:")
    for p in rec["passages"]:
        lines.append(f'- [note: {p["note"]}]\n  mention quote: "{p["quote"]}"\n  passage: {p["context"]}')
    return "\n".join(lines)


def _clean(text):
    text = re.sub(r"\s+", " ", text or "").strip()
    text = text.replace("\u2014", ", ").replace("\u2013", "-")
    text = text.replace("\u201c", '"').replace("\u201d", '"').replace("\u2019", "'")
    return text


def _sentence_count(text):
    return len([s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", text) if s.strip()])


def process_batch(ids, inputs):
    """Generate + verify definitions for a batch of entity ids. Returns {eid: record}."""
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    blocks = "\n\n".join(_block(eid, inputs[eid]) for eid in ids)
    raw, meta = chat_json(GEN_PROMPT.replace("{blocks}", blocks))
    out = {}
    if "error" in raw:
        return {}, {"error": raw["error"], "stage": "generate"}
    items = {it.get("id"): it for it in raw.get("items", []) if isinstance(it, dict)}
    to_verify = {}
    for eid in ids:
        rec = inputs[eid]
        it = items.get(eid)
        base = {"name": rec["name"], "type": rec["type"], "input_hash": input_hash(rec), "model": MODEL,
                "prompt_version": DEF_PROMPT_VERSION, "generated_at": now,
                "source_notes": sorted({p["note"] for p in rec["passages"]})}
        if it is None:
            continue   # model skipped it: leave pending, retry next run
        text = _clean(it.get("definition", ""))
        if not it.get("enough_evidence") or not text:
            out[eid] = dict(base, text="", verdict="no_evidence", verifier_reason="generator: passages do not say what the entity is")
            continue
        words = len(text.split())
        if words > 60 or _sentence_count(text) > 3:
            out[eid] = dict(base, text="", candidate=text, verdict="too_long",
                            verifier_reason=f"{words} words, {_sentence_count(text)} sentences")
            continue
        to_verify[eid] = (base, text, _clean(it.get("evidence_quote", "")))
    if to_verify:
        vblocks = "\n\n".join(_block(eid, inputs[eid], definition=t[1]) for eid, t in to_verify.items())
        vraw, vmeta = chat_json(VERIFY_PROMPT.replace("{blocks}", vblocks), max_tokens=4000)
        if "error" in vraw:
            return out, {"error": vraw["error"], "stage": "verify"}
        js = {j.get("id"): j for j in vraw.get("judgments", []) if isinstance(j, dict)}
        for eid, (base, text, ev) in to_verify.items():
            j = js.get(eid)
            if j is None:
                continue
            verdict = str(j.get("verdict", "missing")).strip().lower()
            r = dict(base, verdict=verdict, verifier_reason=_clean(j.get("reason", "")), evidence_quote=ev)
            ptext = " ".join(p["quote"] + " " + p["context"] for p in inputs[eid]["passages"])
            rule = rule_check(text, inputs[eid]["type"], ptext) if verdict == "supported" else None
            if rule:
                verdict = "rule_rejected"
                r.update({"verdict": verdict, "verifier_reason": rule + "; verifier: " + r["verifier_reason"]})
            if verdict == "supported":
                r["text"] = text
            else:
                r["text"] = ""
                r["candidate"] = text
            out[eid] = r
    return out, {"generated": len(ids), "recorded": len(out)}


# ---------------------------------------------------------------- cheap rule checks (applied after the verifier)
META_RE = re.compile(r"\b(the|these|those) (notes?|passages?|wiki)\b|\bnotes (argue|say|describe)", re.I)
PERSON_WEAK_RE = re.compile(r"\b(person|author|researcher) who (reports?|says?|describes?|argues?|cites?|wrote|writes)\b", re.I)
WHOSE_REPORT_RE = re.compile(r"\bwhose (studies|reports|workflow|work|paper|article)s?\b", re.I)


CATEGORY_WORDS = ["lab", "company", "startup", "coding agent", "coding assistant", "chatbot", "framework",
                  "library", "protocol"]


def rule_check(text, typ, passages_text=""):
    """Return a reason to blank the definition, or None."""
    low = text.lower()
    src = (passages_text or "").lower()
    for w in CATEGORY_WORDS:
        if re.search(rf"\b{re.escape(w)}s?\b", low) and not re.search(rf"\b{re.escape(w)}s?\b", src):
            # category word used in the definition but absent from the passages
            if w in ("benchmark",) and typ == "Dataset":
                continue
            return f"rule: calls it '{w}', which the passages do not say"
    if META_RE.search(text):
        return "rule: talks about the notes instead of the entity"
    if PERSON_WEAK_RE.search(text) or WHOSE_REPORT_RE.search(text):
        return "rule: lists what the person or organization reported instead of saying what it is"
    if len(text.split()) < 6 or re.fullmatch(r"(the |a |an )?[\w.+#-]+( [\w.+#-]+)? (is|are) (a |an )?(person|organization|tool|model|concept|method|dataset|metric|paper)\.?",
                                             text.strip(), re.I):
        return "rule: too short to be a definition (only gives a category)"
    return None


# ---------------------------------------------------------------- driver
def pending_entities(inputs, defs):
    d = defs.get("definitions", {})
    todo = []
    for eid, rec in inputs.items():
        old = d.get(eid)
        if old and old.get("input_hash") == input_hash(rec) and old.get("prompt_version") == DEF_PROMPT_VERSION \
                and old.get("verdict") not in (None, "error"):
            continue
        todo.append(eid)
    # entities with more mentions first: more likely to have enough evidence, and more visited pages
    todo.sort(key=lambda e: (-len(inputs[e]["passages"]), e))
    return todo


def in_pause(now=None):
    """Yield Inkling to the hourly job from :50 to :10, like the backfill."""
    return E.in_backfill_pause(now)


RUN_LOCK = Path(os.path.expanduser("~/.cache/kg-wiki/entity-definitions.run.lock"))


def run(workers=1, batch=4, deadline=None, limit=None, log_path=DEF_LOG, pause=True):
    """Only one definitions run at a time (manual backfill vs the hourly entity step)."""
    RUN_LOCK.parent.mkdir(parents=True, exist_ok=True)
    rl = open(RUN_LOCK, "w")
    try:
        fcntl.flock(rl, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        E.log_line("[definitions] skip: another definitions run holds the run lock", log_path)
        return {"skipped": "another definitions run is active"}
    try:
        return _run(workers, batch, deadline, limit, log_path, pause)
    finally:
        fcntl.flock(rl, fcntl.LOCK_UN)
        rl.close()


def _run(workers=1, batch=4, deadline=None, limit=None, log_path=DEF_LOG, pause=True):
    inputs = load_inputs()
    todo = pending_entities(inputs, load_definitions())
    if limit:
        todo = todo[:limit]
    E.log_line(f"[definitions] start pid={os.getpid()} entities={len(inputs)} pending={len(todo)} workers={workers} "
               f"batch={batch}", log_path)
    batches = [todo[i:i + batch] for i in range(0, len(todo), batch)]
    stats = {"done": 0, "supported": 0, "blank": 0, "errors": 0}
    stop = False

    def one(b):
        return b, process_batch(b, inputs)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        running = {}
        while (batches or running) and not stop:
            while batches and len(running) < workers:
                if deadline and time.time() > deadline - 180:
                    stop = True
                    break
                if pause and in_pause():
                    break
                b = batches.pop(0)
                running[pool.submit(one, b)] = b
            if not running:
                if stop:
                    break
                if pause and in_pause() and batches:
                    time.sleep(20)
                    continue
                break
            from concurrent.futures import wait, FIRST_COMPLETED
            done, _ = wait(list(running), return_when=FIRST_COMPLETED, timeout=30)
            for fut in done:
                b = running.pop(fut)
                try:
                    _, (res, info) = fut.result()
                except Exception as e:
                    res, info = {}, {"error": str(e)[:300]}
                if res:
                    save_definitions(res)
                for r in res.values():
                    stats["done"] += 1
                    if r.get("verdict") == "supported":
                        stats["supported"] += 1
                    else:
                        stats["blank"] += 1
                if "error" in info:
                    stats["errors"] += 1
                E.log_line(f"[definitions] batch={len(b)} recorded={len(res)} "
                           f"{'error=' + info['error'] if 'error' in info else ''} | done={stats['done']} "
                           f"supported={stats['supported']} blank={stats['blank']} queued_batches={len(batches)}",
                           log_path)
    E.log_line(f"[definitions] end {json.dumps(stats)}", log_path)
    return stats


def stats():
    inputs = load_inputs()
    d = load_definitions().get("definitions", {})
    from collections import Counter
    c = Counter(v.get("verdict") for v in d.values())
    pend = pending_entities(inputs, {"definitions": d})
    return {"canonical_entities": len(inputs), "with_record": len(d), "by_verdict": dict(c),
            "shown_on_site": sum(1 for v in d.values() if v.get("verdict") == "supported" and v.get("text")),
            "pending": len(pend)}


def main(argv=None):
    ap = argparse.ArgumentParser(prog="kgindex.definitions")
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("run")
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--batch", type=int, default=4)
    p.add_argument("--deadline-min", type=float, help="stop starting batches 3 min before now + this many minutes")
    p.add_argument("--limit", type=int)
    p.add_argument("--no-pause", action="store_true")
    sp.add_parser("stats")
    a = ap.parse_args(argv)
    if a.cmd == "run":
        dl = time.time() + a.deadline_min * 60 if a.deadline_min else None
        print(json.dumps(run(a.workers, a.batch, dl, a.limit, pause=not a.no_pause), indent=1))
    else:
        print(json.dumps(stats(), indent=1))


if __name__ == "__main__":
    main()
