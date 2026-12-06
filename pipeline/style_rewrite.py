#!/usr/bin/env python3
"""Rewrite the sentences that pipeline/style_lint.py flags, one sentence at a time (GM-10 follow-up).

A note, source or evergreen must not be the subject of a reporting verb ("The source note supplies...", "The article
argues..."). This tool asks Inkling to reword only the flagged sentence, checks that numbers, names, wikilinks,
quoted text and markdown are intact, asks Inkling to confirm the claims did not change, and only then lets `apply`
write the change into the note body. Frontmatter is never touched.

Run from pipeline/kgindex with `uv run python ../style_rewrite.py <command>`:
  targets                list the flagged sentences
  test --n 5             rewrite 5 sample sentences and print before/after (writes nothing)
  generate [--workers 2] rewrite every flagged sentence into the proposal log (resumable; idle :58-:08 ET)
  apply [--max-notes 25] write validated proposals into notes under the shared kg.lock (backs up originals first)
  reconcile [--write]    after notes changed: keep entity extractions whose quotes still match, list the rest
Proposals and backups live in ~/.cache/kg-wiki/style-rewrite/.
"""
import argparse
import fcntl
import hashlib
import json
import os
import re
import shutil
import sys
import time
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import style_lint as L  # noqa: E402

REPO = L.REPO
STATE = Path(os.path.expanduser("~/.cache/kg-wiki/style-rewrite"))
PROPOSALS = STATE / "proposals.jsonl"
APPLIED = STATE / "applied.jsonl"
LOCK_PATH = Path(os.path.expanduser("~/.cache/kg-wiki/kg.lock"))
API = os.environ.get("INKLING_URL", "http://localhost:8101/v1/chat/completions")

BOUND = re.compile(r"[.!?](?:\*\*|[\"\)\]])?\s+(?=[A-Z0-9\"'(\[*`])")
PREFIX = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+")
EXCLUDED = re.compile(r"^## (?:Where it comes from|What this builds on|How it relates)\s*$", re.M)
FRONT = re.compile(r"^---\n.*?\n---\n", re.S)

REPORT_V = (r"(?:answers?|answered|supplies|supplied|supply|argues?|argued|insists?|warns?|admits?|describes?|described|"
            r"shows?|showed|says?|said|reports?|reported|covers?|covered|adds?|added|agrees?|agreed|explains?|"
            r"explained|states?|stated|notes|noted|suggests?|suggested|lays out|names|named|offers?|offered|gives?|"
            r"gave|provides?|provided|claims?|claimed|treats?|treated|finds?|found|tells?|told|presents?|presented|"
            r"proposes?|proposed|frames?|framed|reads|sees|wants?)")
DOC_SUBJECT = re.compile(rf"\b{L.DOC}s?\s+{REPORT_V}\b", re.I)


def log(msg):
    print(f"{datetime.now().astimezone().isoformat(timespec='seconds')} {msg}", flush=True)


def in_pause(now=None):
    m = (now or time.localtime()).tm_min
    return m >= 58 or m < 8


def wait_pause():
    while in_pause():
        time.sleep(30)


# ---------------------------------------------------------------- targets
def body_span(text):
    m = FRONT.match(text)
    start = m.end() if m else 0
    e = EXCLUDED.search(text, start)
    return start, (e.start() if e else len(text))


def find_targets(text):
    """Flagged sentences as raw (line-local) substrings of `text`: [(sentence, context_line)]."""
    start, end = body_span(text)
    out, seen = [], set()
    pos = start
    for line in text[start:end].split("\n"):
        line_start = pos
        pos += len(line) + 1
        if line.lstrip().startswith("#") or not line.strip():
            continue
        for m in L.PATTERN.finditer(line):
            s0 = PREFIX.match(line).end() if PREFIX.match(line) else 0
            for b in BOUND.finditer(line):
                if b.end() <= m.start():
                    s0 = b.end()
            e0 = len(line)
            for b in BOUND.finditer(line):
                if b.start() + 1 >= m.end():
                    e0 = b.start() + 1
                    if line[e0:e0 + 2] == "**" and line[b.start()+1:b.start()+3] == "**":
                        e0 = b.start() + 3
                    break
            sent = line[s0:e0].strip()
            if sent and sent not in seen:
                seen.add(sent)
                out.append((sent, line))
    return out


def all_targets():
    res = []
    for folder in ("evergreen", "source-notes"):
        for p in sorted((REPO / folder).glob("*.md")):
            if p.name == "index.md":
                continue
            text = p.read_text(encoding="utf-8")
            for sent, line in find_targets(text):
                res.append({"note": f"{folder}/{p.stem}", "sentence": sent, "context": line})
    return res


def key_of(note, sentence):
    return hashlib.sha256((note + "\n" + sentence).encode()).hexdigest()[:16]


# ---------------------------------------------------------------- checks
def nums(s):
    return Counter(re.findall(r"\d+(?:[.,]\d+)*", s))


def required_terms(s):
    toks = re.findall(r"[A-Za-z0-9_][A-Za-z0-9_\-/.@]*", s)
    req = []
    for i, t in enumerate(toks):
        t = t.rstrip(".-/")
        if len(t) < 2:
            continue
        if re.search(r"\d|_|/|@", t) or re.search(r"[a-z][A-Z]", t) or (len(t) > 1 and t.isupper() and len(t) > 1):
            req.append(t)
        elif i > 0 and t[0].isupper() and t.lower() not in {"the", "a", "an", "it", "its", "this", "that", "and", "but",
                                                              "in", "of", "for", "with", "when", "if", "so", "as"}:
            req.append(t)
        elif "-" in t and len(t) > 4:
            req.append(t)
    return sorted(set(req))


def quoted(s):
    out = re.findall(r'"([^"]{3,})"', s) + re.findall(r"\u201c([^\u201d]{3,})\u201d", s) + re.findall(r"`([^`]+)`", s)
    return out


def check(orig, new):
    """Return None when `new` is an acceptable rewrite of `orig`, else a short reason."""
    if not new or "\n" in new:
        return "empty or multi-line"
    if "\u2014" in new and "\u2014" not in orig:
        return "contains an em dash"
    if nums(orig) != nums(new):
        return f"numbers changed: {dict(nums(orig))} vs {dict(nums(new))}"
    if sorted(re.findall(r"\[\[[^\]]+\]\]", orig)) != sorted(re.findall(r"\[\[[^\]]+\]\]", new)):
        return "wikilinks changed"
    if orig.count("**") != new.count("**"):
        return "bold markers changed"
    for q in quoted(orig):
        if q not in new:
            return f"quoted text missing: {q[:40]}"
    missing = [t for t in required_terms(orig) if t not in new]
    if missing:
        return "terms missing: " + ", ".join(missing[:6])
    if re.findall(r"https?://", new) != re.findall(r"https?://", orig):
        return "urls changed"
    wo, wn = len(orig.split()), len(new.split())
    if wn > max(1.6 * wo, wo + 8) or wn < 0.5 * wo:
        return f"length {wo}->{wn} words"
    if L.PATTERN.search(new) or DOC_SUBJECT.search(new):
        return "a note/source/article is still the subject of a reporting verb"
    return None


# ---------------------------------------------------------------- model
def chat(prompt, temperature=0.0, max_tokens=3000):
    body = {"model": "inkling-2-mini", "messages": [{"role": "user", "content": prompt}], "temperature": temperature,
            "max_tokens": max_tokens, "reasoning_effort": "low"}
    req = urllib.request.Request(API, json.dumps(body).encode(), {"Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=900))
    return r["choices"][0]["message"].get("content") or ""


def parse_json(c):
    m = re.search(r"\{.*\}", c, re.S)
    if not m:
        return {}
    try:
        return json.loads(m.group(0))
    except Exception:
        return {}


def style_section():
    t = (REPO / "pipeline/AGENTS.md").read_text()
    s = t.split("### Sentence style", 1)[1].split("\nDomain:", 1)[0]
    return "### Sentence style" + s


REWRITE = """You are the hourly knowledge-wiki agent. You are fixing ONE sentence of a wiki note so that it follows the sentence style rules below.

{style}

Rules for this edit:
- In the TARGET SENTENCE a note, source, article, paper or evergreen is the subject of a verb that a person does. Fix that. Either state the finding directly (optionally starting with "According to the ..." or "In the ..."), or make people the subject ("the authors", "the researchers", "the team", "the author"). Do not make any document the subject of any reporting verb, including softer ones like "describes", "shows", "covers" or "says".
- Rewrite only the TARGET SENTENCE. The CONTEXT line is there so you can see its surroundings; do not repeat it or change it.
- Keep every claim, number, name, [[wikilink]], quoted phrase, backticked term and markdown marker (**) exactly as in the target. Change only the wording. Do not add information and do not drop information.
- Keep these terms exactly as written: {terms}
- Do not use em dashes.
- Write natural, complete sentences. Prefer "The X comes from the Y" or "According to the Y, X is ..." over passives like "is supplied" and over lists introduced by "are:". Leave out the word "sampled" when naming a note (it describes how the note was picked, not the note itself).
- If the target is a short pointer sentence, keep the rewrite short.
{feedback}
CONTEXT:
{context}

TARGET SENTENCE:
{sentence}

Return JSON only: {{"revised": "the rewritten target sentence"}}
"""

VERIFY = """Compare an ORIGINAL sentence from a wiki note with a REVISED version. The revision was only supposed to change the wording, not the meaning.

ORIGINAL: {orig}
REVISED: {new}

Does REVISED make exactly the same claims as ORIGINAL (nothing added, nothing dropped, same attribution to the same source or people, same strength of claim)? Different wording is fine. Naming the document's own authors where ORIGINAL named the document ("the source", "the article", "the note"), or writing "According to the ...", counts as the same attribution. Inventing a new name or a new source does not.

Return JSON only: {{"same_claims": true or false, "problem": "empty if true, else what changed"}}
"""


def rewrite_one(t, max_attempts=3):
    feedback = ""
    last = None
    for attempt in range(max_attempts):
        prompt = REWRITE.format(style=style_section(), terms=", ".join(required_terms(t["sentence"])) or "(none)",
                                feedback=feedback, context=t["context"][:1500], sentence=t["sentence"])
        try:
            out = parse_json(chat(prompt, temperature=0.0 if attempt == 0 else 0.4))
        except Exception as e:
            last = {"status": "error", "reason": str(e)[:200]}
            time.sleep(5)
            continue
        new = (out.get("revised") or "").strip()
        why = check(t["sentence"], new)
        if why is None:
            try:
                v = parse_json(chat(VERIFY.format(orig=t["sentence"], new=new), max_tokens=800))
            except Exception as e:
                last = {"status": "error", "reason": "verify: " + str(e)[:200]}
                continue
            if v.get("same_claims") is True:
                return {"status": "ok", "revised": new, "attempts": attempt + 1}
            why = "verifier: " + str(v.get("problem", ""))[:200]
        last = {"status": "rejected", "revised": new, "reason": why, "attempts": attempt + 1}
        feedback = (f"\nYour previous attempt was rejected ({why}). Previous attempt: {new}\n"
                    "Try again and fix that problem.\n")
    return last


# ---------------------------------------------------------------- commands
def load_proposals():
    d = {}
    min_at = (STATE / "min_at.txt").read_text().strip() if (STATE / "min_at.txt").exists() else ""
    if PROPOSALS.exists():
        for line in PROPOSALS.read_text().splitlines():
            try:
                r = json.loads(line)
                if r.get("at", "") < min_at:  # written with an older prompt
                    continue
                d[r["key"]] = r
            except Exception:
                pass
    return d


def cmd_targets(a):
    ts = all_targets()
    for t in ts:
        print(f"{t['note']}: {t['sentence'][:200]}")
    print(f"{len(ts)} sentences in {len({t['note'] for t in ts})} notes", file=sys.stderr)


def cmd_test(a):
    samples = [
        ("evergreen/a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie", "The new source answers the audit question directly."),
        ("evergreen/a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic", "The new source note supplies the maintenance discipline"),
        ("evergreen/agent-observability-is-a-lifecycle-not-a-dashboard", "The judge-drift note supplies the complementary gate side"),
        ("source-notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow", "The article argues"),
        ("evergreen/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them", "The sampled evergreen argues"),
    ]
    ts = {t["note"]: [] for t in all_targets() if False}
    rows = []
    for note, needle in samples:
        folder, stem = note.split("/")
        text = (REPO / folder / f"{stem}.md").read_text()
        cand = [x for x in find_targets(text) if needle in x[0]] or [x for x in find_targets(text)]
        if not cand:
            log(f"no target in {note}")
            continue
        sent, line = cand[0]
        t = {"note": note, "sentence": sent, "context": line}
        feedback_free = chat(REWRITE.format(style=style_section(), terms=", ".join(required_terms(sent)) or "(none)",
                                            feedback="", context=line[:1500], sentence=sent))
        raw = (parse_json(feedback_free).get("revised") or "").strip()
        res = rewrite_one(t)
        rows.append({"note": note, "before": sent, "first_try": raw, "first_try_check": check(sent, raw), "final": res})
        print("#####", note)
        print("BEFORE:", sent)
        print("FIRST TRY:", raw, "->", check(sent, raw) or "passes checks")
        print("FINAL:", json.dumps(res, ensure_ascii=False), flush=True)
    Path("/tmp/rewrite_test2.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))


def cmd_generate(a):
    STATE.mkdir(parents=True, exist_ok=True)
    done = load_proposals()
    todo = []
    for t in all_targets():
        k = key_of(t["note"], t["sentence"])
        t["key"] = k
        if k in done and done[k]["status"] in ("ok", "rejected") and not a.retry_rejected:
            continue
        if k in done and done[k]["status"] == "ok":
            continue
        todo.append(t)
    if a.reverse:
        todo.reverse()
    if a.limit:
        todo = todo[:a.limit]
    log(f"generate: {len(todo)} sentences to rewrite ({len(done)} already in log)")

    def work(t):
        wait_pause()
        res = rewrite_one(t)
        rec = {"key": t["key"], "note": t["note"], "sentence": t["sentence"], "at": datetime.now().astimezone().isoformat(timespec="seconds")}
        rec.update(res or {"status": "error", "reason": "no result"})
        with open(PROPOSALS, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        log(f"{rec['status']:9} {t['note'][:60]} :: {t['sentence'][:70]}" + (f" [{rec.get('reason')}]" if rec["status"] != "ok" else ""))
        return rec["status"]

    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        stats = Counter(pool.map(work, todo))
    log(f"generate done {dict(stats)}")


def git(*args):
    import subprocess
    return subprocess.run(["git", "-c", "user.name=kg-hourly", "-c", "user.email=kg-hourly@users.noreply.github.com", "-C", str(REPO), *args],
                          capture_output=True, text=True)


def too_close_to_hourly():
    t = time.localtime()
    return t.tm_min == 59 and t.tm_sec >= 45


def cmd_apply(a):
    """Write validated proposals into notes under the shared kg.lock, one commit per batch of notes, then
    refresh entity-extraction hashes for notes whose quotes still match. Holds the lock only for seconds."""
    props = load_proposals()
    skip = set()
    if (STATE / "excluded.json").exists():
        skip = set(json.loads((STATE / "excluded.json").read_text()))
    ok = [p for p in props.values() if p["status"] == "ok" and p["key"] not in skip]
    by_note = {}
    for p in ok:
        by_note.setdefault(p["note"], []).append(p)
    applied_keys = set()
    if APPLIED.exists():
        for line in APPLIED.read_text().splitlines():
            applied_keys.add(json.loads(line)["key"])
    backup = STATE / f"backup-{datetime.now().strftime('%Y%m%d')}"
    all_changed = []
    with open(LOCK_PATH, "w") as lf:
        log("apply: waiting for kg.lock")
        t0 = time.time()
        while True:
            try:
                fcntl.flock(lf, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.time() - t0 > a.lock_wait:
                    log("apply: lock busy, giving up")
                    return 2
                time.sleep(1)
        if too_close_to_hourly():
            log("apply: too close to :00, not writing")
            return 3
        log(f"apply: got lock after {time.time() - t0:.0f}s")
        pending = [n for n in sorted(by_note) if any(p["key"] not in applied_keys for p in by_note[n])]
        for i in range(0, len(pending), a.batch):
            batch = pending[i:i + a.batch]
            changed = []
            for note in batch:
                plist = [p for p in by_note[note] if p["key"] not in applied_keys]
                path = REPO / f"{note}.md"
                text = path.read_text(encoding="utf-8")
                fm = FRONT.match(text)
                front = fm.group(0) if fm else ""
                new, n = text, 0
                for p in plist:
                    if p["sentence"] in new:
                        new = new.replace(p["sentence"], p["revised"])
                        n += 1
                        with open(APPLIED, "a") as f:
                            f.write(json.dumps({"key": p["key"], "note": note, "at": time.time()}) + "\n")
                    else:
                        log(f"apply: sentence not found in {note}: {p['sentence'][:60]}")
                if new != text:
                    fm2 = FRONT.match(new)
                    assert (fm2.group(0) if fm2 else "") == front, "frontmatter changed"
                    bpath = backup / f"{note}.md"
                    bpath.parent.mkdir(parents=True, exist_ok=True)
                    if not bpath.exists():
                        shutil.copy2(path, bpath)
                    path.write_text(new, encoding="utf-8")
                    changed.append(note)
                    log(f"apply: {note} ({n} sentences)")
            if changed and a.commit:
                git("add", *[f"{n}.md" for n in changed])
                r = git("commit", "-q", "-m", f"Rewrite flagged sentences so a note is not the subject of a reporting verb "
                        f"(batch {i // a.batch + 1}: {len(changed)} notes)", "--", *[f"{n}.md" for n in changed])
                log(f"apply: commit rc={r.returncode} {r.stderr.strip()[:120]}")
            all_changed += changed
        if a.reconcile:
            log("apply: reconcile " + json.dumps(reconcile(write=True)))
    (STATE / "last_apply.json").write_text(json.dumps({"notes": all_changed}))
    print(json.dumps({"changed": len(all_changed), "backup": str(backup)}))
    return 0


def reconcile(write=False):
    """Entity extractions store note_sha and verbatim quotes. When every quote still appears in the rewritten note,
    only refresh note_sha (the extraction is still true to the text). Otherwise leave the note 'changed' so the
    backfill or hourly hook re-extracts and re-verifies it."""
    sys.path.insert(0, str(HERE / "kgindex"))
    from kgindex import entities as E
    notes = E._notes(refresh=True)
    keep, redo, refreshed = [], {}, 0
    for stem in sorted(notes):
        if E.note_status(stem, notes) != "changed":
            continue
        ep = E.EXTRACT_DIR / f"{stem}.json"
        ex = json.loads(ep.read_text())
        text = E.note_text(stem, notes)[1]
        qs = [x.get("quote") for x in ex.get("entities", [])] + [x.get("quote") for x in ex.get("relations", [])]
        bad = [q for q in qs if q and not E.quote_in(q, text)]
        if bad:
            redo[stem] = bad
            continue
        keep.append(stem)
        if write:
            ex["note_sha_before_style_rewrite"] = ex.get("note_sha")
            ex["note_sha"] = E.current_sha(stem, notes)
            tmp = ep.with_suffix(".tmp")
            tmp.write_text(json.dumps(ex, indent=1, ensure_ascii=False))
            tmp.replace(ep)
            refreshed += 1
    (STATE / "reconcile.json").write_text(json.dumps({"kept": keep, "reextract": redo}, indent=1, ensure_ascii=False))
    return {"quotes_still_match_sha_refreshed" if write else "quotes_still_match": len(keep) if not write else refreshed,
            "need_reextract": len(redo), "stems": sorted(redo)}


def cmd_reconcile(a):
    print(json.dumps(reconcile(write=a.write)))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("targets")
    sub.add_parser("test").add_argument("--n", type=int, default=5)
    g = sub.add_parser("generate")
    g.add_argument("--workers", type=int, default=2)
    g.add_argument("--limit", type=int, default=0)
    g.add_argument("--retry-rejected", action="store_true")
    g.add_argument("--reverse", action="store_true")
    p = sub.add_parser("apply")
    p.add_argument("--batch", type=int, default=30)
    p.add_argument("--commit", action="store_true")
    p.add_argument("--reconcile", action="store_true")
    p.add_argument("--lock-wait", type=int, default=3000)
    r = sub.add_parser("reconcile")
    r.add_argument("--write", action="store_true")
    a = ap.parse_args()
    return {"targets": cmd_targets, "test": cmd_test, "generate": cmd_generate, "apply": cmd_apply,
            "reconcile": cmd_reconcile}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main() or 0)
