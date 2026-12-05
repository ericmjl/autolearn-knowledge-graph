"""Nightly lint (dry-run): find typed relations and status problems, write proposals only.

Stages, in order, inside one time budget:
  1. hygiene    graph queries only (graph.py interface): dangling typed links, supersede cycles, broken status marks
  2. agent links  verify typed links the hourly agent wrote (one Inkling judgment each)
  3. fresh notes  evergreens created/updated in the last `recent_hours`, against their hybrid-search neighbors
  4. sweep        the evergreens checked longest ago (rolling), against their neighbors
  5. staleness    heuristics, no LLM

Every judgment must quote both notes verbatim (checked here), and contradicts/supersedes must agree when
asked in both orders. Proposals go to knowledge-graph/data/lint-proposals.jsonl and a run summary to
lint-log.jsonl. Dry-run never edits a note; `would_apply` says what apply mode would do.
"""
import json
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone

from . import config
from . import graph as G
from .corpus import evergreen_text, load_notes
from .inkling import chat_json
import kg_lib as K

RELS = ("same", "supports", "extends", "contradicts", "supersedes", "unrelated")
CONCURRENCY = 4
MAX_CHARS = 2400

SCHEMA = {
    "type": "object",
    "properties": {
        "relation": {"type": "string", "enum": list(RELS)},
        "direction": {"type": "string", "enum": ["a_to_b", "b_to_a", "none"]},
        "quote_a": {"type": "string"},
        "quote_b": {"type": "string"},
        "reason": {"type": "string"},
    },
    "required": ["relation", "direction", "quote_a", "quote_b", "reason"],
}

PROMPT = """You compare two notes from a research wiki and name the strongest relation between them.

Relations (direction says which note does it; "a_to_b" means A does it to B):
- same: they make the same claim; one should be merged into the other (direction none)
- supports: one gives independent evidence for the other's claim
- extends: one builds on the other and adds a new condition, mechanism or scope
- contradicts: they make claims that cannot both be true as stated (direction none)
- supersedes: one replaces the other with newer or stronger evidence for the same question; the older one is now misleading
- unrelated: none of the above, or only a shared topic

Be strict: a shared topic is "unrelated"; different emphasis is not "contradicts".
Quote one short passage (one sentence, copied exactly, character for character) from each note that shows the relation.

NOTE A ({a_id}, written {a_date}):
{a_text}

NOTE B ({b_id}, written {b_date}):
{b_text}
"""


def _norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).strip().strip('"').lower()


def quote_ok(quote, text):
    q = _norm(quote or "")
    return len(q) >= 25 and q in _norm(text)


def _now():
    return datetime.now(timezone.utc)


def _parse(ts):
    try:
        return datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    except Exception:
        return None


class Judge:
    def __init__(self, notes, deadline, max_judgments):
        self.notes, self.deadline, self.max = notes, deadline, max_judgments
        self.calls = 0
        self.seconds = []

    def text(self, nid):
        kind, fm, body = self.notes[nid]
        return evergreen_text(fm, body)[:MAX_CHARS]

    def left(self):
        return self.calls < self.max and time.time() < self.deadline

    def _ask(self, a, b):
        fa, fb = self.notes[a][1], self.notes[b][1]
        t = time.time()
        out = chat_json(PROMPT.format(a_id=a, b_id=b, a_text=self.text(a), b_text=self.text(b),
                                      a_date=str(fa.get("created_at", "?"))[:10], b_date=str(fb.get("created_at", "?"))[:10]),
                        SCHEMA, max_tokens=3000, reasoning_effort="low")  # measured: 29 s vs >3000 tokens unbounded
        self.seconds.append(time.time() - t)
        return out

    def judge(self, a, b):
        """One pair. Returns a verdict dict with checks; second order only for contradicts/supersedes/same."""
        if not self.left():
            return {"a": a, "b": b, "relation": "skipped", "checks": {"quotes": None, "two_order": None}}
        self.calls += 1
        r1 = self._ask(a, b)
        v = {"a": a, "b": b, "first": r1}
        if "error" in r1:
            v.update(relation="error", error=r1["error"], checks={"quotes": None, "two_order": None})
            return v
        rel = r1.get("relation")
        src, dst = (a, b) if r1.get("direction") != "b_to_a" else (b, a)
        quotes = quote_ok(r1.get("quote_a"), self.text(a)) and quote_ok(r1.get("quote_b"), self.text(b))
        v.update(relation=rel, src=src, dst=dst, reason=r1.get("reason", "")[:400],
                 quote_src=r1.get("quote_a") if src == a else r1.get("quote_b"),
                 quote_dst=r1.get("quote_b") if src == a else r1.get("quote_a"))
        two = None
        if rel in ("contradicts", "supersedes", "same") and quotes and self.left():
            self.calls += 1
            r2 = self._ask(b, a)
            v["second"] = r2
            src2, dst2 = (b, a) if r2.get("direction") != "b_to_a" else (a, b)
            two = r2.get("relation") == rel and (rel in ("contradicts", "same") or (src2, dst2) == (src, dst))
        v["checks"] = {"quotes": quotes, "two_order": two}
        return v


def _neighbors(store, notes, nid, k, gcon):
    from .retrieve import recall
    kind, fm, body = notes[nid]
    res = recall(evergreen_text(fm, body), k=k, store=store, kinds=("evergreen",), exclude=(nid,), gcon=gcon,
                 notes=notes)
    return [r["id"] for r in res]


def hygiene(con, notes):
    out = []
    evg = {n for n, v in notes.items() if v[0] == "evergreen"}
    for nid, (kind, fm, body) in notes.items():
        if kind != "evergreen":
            continue
        for ln in fm.get("links") or []:
            to = ln.get("to") if isinstance(ln, dict) else None
            if to and to not in notes:
                out.append({"type": "hygiene", "issue": "dangling_typed_link", "note": nid, "to": to})
        st = fm.get("status")
        if st == "superseded":
            sb = fm.get("superseded_by")
            if not sb or sb not in evg:
                out.append({"type": "hygiene", "issue": "superseded_without_live_successor", "note": nid, "by": sb})
            elif notes[sb][1].get("status") == "superseded":
                out.append({"type": "hygiene", "issue": "successor_itself_superseded", "note": nid, "by": sb,
                            "chain": [s for s, _ in G.supersede_chain(con, nid)]})
    # cycles in supersedes: a note that (transitively) supersedes itself
    for a, b, rel in G.typed_links(con, "supersedes"):
        if any(s == a for s, _ in G.supersede_chain(con, a)):
            out.append({"type": "hygiene", "issue": "supersede_cycle", "note": a})
    return out


def _last_checked(log_path):
    seen = {}
    if os.path.exists(log_path):
        for line in open(log_path, encoding="utf-8"):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            for n in r.get("checked", []):
                seen[n] = r.get("at", "")
    return seen


def _proposal(v, stage):
    rel, checks = v.get("relation"), v.get("checks", {})
    p = {"type": "relation", "stage": stage, "relation": rel, "src": v.get("src"), "dst": v.get("dst"),
         "reason": v.get("reason"), "quote_src": v.get("quote_src"), "quote_dst": v.get("quote_dst"), "checks": checks}
    ok = checks.get("quotes") and (checks.get("two_order") is not False)
    if rel == "supersedes":
        # Eric's rule: auto-mark superseded when the quote checks pass (and both orders agree).
        p["action"] = "mark_superseded"
        p["would_apply"] = bool(checks.get("quotes") and checks.get("two_order"))
    elif rel == "contradicts":
        p["action"] = "mark_disputed"
        p["would_apply"] = bool(checks.get("quotes") and checks.get("two_order"))
    elif rel == "same":
        p["action"] = "propose_merge"
        p["would_apply"] = False  # merges stay human/agent work
    elif rel in ("supports", "extends"):
        p["action"] = "add_link"
        p["would_apply"] = bool(ok)
    else:
        return None
    return p


# inserted before run_lint
def _evergreen_path(stem):
    return os.path.join(K.EVG_DIR, stem + ".md")


def _sync_how_it_relates(body, links, titles):
    """Replace or append the ## How it relates section. Leave the prose alone."""
    lines = []
    if links:
        lines = ["", "## How it relates", ""]
        for ln in links:
            label = K.LINK_LABEL.get(ln["rel"], ln["rel"])
            title = titles.get(ln["to"], ln["to"])
            lines.append(f"- {label} [[{ln['to']}|{title}]]: {ln['why'].strip()}")
    block = "\n".join(lines).strip("\n")
    marker = "\n## How it relates"
    if marker in body:
        pre, rest = body.split(marker, 1)
        # drop old section until next heading or end
        nxt = rest.find("\n## ")
        tail = rest[nxt:] if nxt != -1 else ""
        body = pre.rstrip() + ("\n\n" + block if block else "") + ("\n" + tail.lstrip("\n") if tail else "\n")
        return body
    if block:
        return body.rstrip() + "\n\n" + block + "\n"
    return body


def _add_link(stem, to, rel, why):
    path = _evergreen_path(stem)
    if not os.path.exists(path) or rel not in K.LINK_RELS:
        return False
    fm, body = K.read_md(path)
    links = [ln for ln in (fm.get("links") or []) if isinstance(ln, dict)]
    if any(ln.get("to") == to and ln.get("rel") == rel for ln in links):
        return False
    why = (why or "").strip()
    if len(why) < 20:
        why = (why + " Typed by the nightly lint from quoted passages in both notes.").strip()
    links.append({"to": to, "rel": rel, "why": why[:300]})
    fm["links"] = links
    titles = {}
    for ln in links:
        p = _evergreen_path(ln["to"])
        if os.path.exists(p):
            titles[ln["to"]] = K.read_md(p)[0].get("title", ln["to"])
    body = _sync_how_it_relates(body, links, titles)
    K.write_text(path, K.fm_block(fm) + "\n" + body.lstrip("\n"))
    return True


def _mark_status(stem, status, reason, by):
    path = _evergreen_path(stem)
    if not os.path.exists(path):
        return False
    fm, body = K.read_md(path)
    if fm.get("status") == status and (status != "superseded" or fm.get("superseded_by") == by):
        return False
    fm["status"] = status
    fm["status_reason"] = (reason or "").strip()[:300]
    fm["status_at"] = K.now_iso() if hasattr(K, "now_iso") else _now().strftime("%Y-%m-%dT%H:%M:%SZ")
    if status == "superseded" and by:
        fm["superseded_by"] = by
    if status == "disputed" and by:
        fm["disputed_with"] = sorted(set((fm.get("disputed_with") or []) + [by]))
        fm["refutation_status"] = "mixed"
    K.write_text(path, K.fm_block(fm) + "\n" + body.lstrip("\n"))
    return True


def apply_proposals(proposals):
    """Apply quote-checked marks and links. Never deletes a note.

    superseded: only when quote checks pass and both orders agree (would_apply).
    disputed: same quote + two-order requirement.
    supports/extends: add a typed link when quote checks pass.
    """
    applied = []
    for p in proposals:
        if not p.get("would_apply"):
            continue
        action = p.get("action")
        src, dst = p.get("src"), p.get("dst")
        reason = p.get("reason") or ""
        if action == "mark_superseded" and src and dst:
            # src supersedes dst: mark the older note, and record the typed link on the newer note.
            if _mark_status(dst, "superseded", reason, src):
                applied.append({"action": action, "note": dst, "by": src})
            if _add_link(src, dst, "supersedes", reason):
                applied.append({"action": "add_link", "src": src, "to": dst, "rel": "supersedes"})
        elif action == "mark_disputed" and src and dst:
            if _mark_status(src, "disputed", reason, dst):
                applied.append({"action": action, "note": src, "by": dst})
            if _mark_status(dst, "disputed", reason, src):
                applied.append({"action": action, "note": dst, "by": src})
            if _add_link(src, dst, "contradicts", reason):
                applied.append({"action": "add_link", "src": src, "to": dst, "rel": "contradicts"})
        elif action == "add_link" and src and dst and p.get("relation") in ("supports", "extends"):
            if _add_link(src, dst, p["relation"], reason):
                applied.append({"action": "add_link", "src": src, "to": dst, "rel": p["relation"]})
    return applied


def run_lint(dry_run=True, budget_min=18, recent_hours=24, sweep=40, k=6, max_judgments=90, out_dir=None,
             model=None):
    t0 = time.time()
    deadline = t0 + budget_min * 60
    data = out_dir or K.DATA_DIR
    log_path = os.path.join(data, "lint-log.jsonl")
    prop_path = os.path.join(data, "lint-proposals.jsonl")
    from .store import Store
    store = Store(model)
    sync = store.sync()
    gstats = G.build()
    con = G.connect()
    notes = load_notes()
    evg = sorted(n for n, v in notes.items() if v[0] == "evergreen")
    judge = Judge(notes, deadline - 60, max_judgments)
    proposals, verdicts, checked, stages = [], [], [], {}

    hy = hygiene(con, notes)
    proposals += hy
    stages["hygiene"] = len(hy)

    # 2. typed links the agent wrote and the lint has not verified yet
    verified = set()
    if os.path.exists(prop_path):
        for line in open(prop_path, encoding="utf-8"):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("stage") == "agent_link":
                verified.add((r.get("link_src"), r.get("link_dst"), r.get("link_rel")))
    agent_pairs = [(a, b, rel) for a, b, rel in G.typed_links(con) if (a, b, rel) not in verified
                   and a in notes and b in notes and notes[b][0] == "evergreen"]
    pairs = [("agent_link", a, b, rel) for a, b, rel in agent_pairs]

    # 3. fresh notes, 4. rolling sweep (oldest-checked first), neighbors by hybrid search + shared sources
    cutoff = _now() - timedelta(hours=recent_hours)
    fresh = [n for n in evg if (_parse(notes[n][1].get("updated_at") or notes[n][1].get("created_at")) or _now()) >= cutoff]
    last = _last_checked(log_path)
    rolling = sorted((n for n in evg if n not in fresh), key=lambda n: (last.get(n, ""), n))[:sweep]
    shared = {}
    for a, b, via in G.shared_source_pairs(con):
        shared.setdefault(a, set()).add(b)
        shared.setdefault(b, set()).add(a)
    seen = {frozenset((a, b)) for _, a, b, _ in pairs}
    queued = {"agent_link": len(pairs), "fresh": 0, "sweep": 0}

    def work(p):
        stage, a, b, rel = p
        return p, judge.judge(a, b)

    # Neighbor search (CPU: LanceDB + ColBERT + graph walk) overlaps with judging (GPU: Inkling).
    with ThreadPoolExecutor(CONCURRENCY) as ex:
        futs = []

        def submit(p):
            if judge.left() and sum(1 for f in futs if not f.done()) < 4 * CONCURRENCY:
                futs.append(ex.submit(work, p))
                return True
            return False

        backlog = list(pairs)
        for stage, targets in (("fresh", fresh), ("sweep", rolling)):
            for n in targets:
                if time.time() > deadline - 180 or not judge.left():
                    break
                cands = _neighbors(store, notes, n, k, con)
                cands += [s for s in sorted(shared.get(n, ())) if s not in cands][:2]
                for c in cands:
                    key = frozenset((n, c))
                    if key in seen or c == n:
                        continue
                    seen.add(key)
                    backlog.append((stage, n, c, None))
                    queued[stage] += 1
                checked.append(n)
                while backlog and submit(backlog[0]):
                    backlog.pop(0)
        while backlog and judge.left():
            if submit(backlog[0]):
                backlog.pop(0)
            else:
                time.sleep(1)
        for f in futs:
            verdicts.append(f.result())
    stages["pairs_queued"] = queued
    stages["pairs_unjudged"] = len(backlog)

    for (stage, a, b, rel), v in verdicts:
        if v.get("relation") in ("skipped", "error"):
            continue
        if stage == "agent_link":
            agree = v.get("relation") == rel and (rel == "contradicts" or (v.get("src"), v.get("dst")) == (a, b))
            proposals.append({"type": "agent_link_check", "stage": "agent_link", "link_src": a, "link_dst": b,
                              "link_rel": rel, "judge_relation": v.get("relation"), "agrees": bool(agree),
                              "checks": v.get("checks"), "reason": v.get("reason"),
                              "action": "keep_link" if agree else "flag_link_for_review", "would_apply": False})
            p = _proposal(v, stage)
            if p and p["action"] in ("mark_superseded", "mark_disputed"):
                proposals.append(p)
            continue
        p = _proposal(v, stage)
        if p:
            proposals.append(p)

    # 5. staleness heuristic (no LLM): old evergreen, nothing links to it, and a superseding candidate exists
    stale = []
    inbound = {b for a, b, _ in G.typed_links(con)}
    sup_targets = {p["dst"] for p in proposals if p.get("action") == "mark_superseded"}
    for n in evg:
        made = _parse(notes[n][1].get("created_at"))
        if made and made < _now() - timedelta(days=90) and n not in inbound and n in sup_targets:
            stale.append({"type": "staleness", "note": n, "action": "mark_stale_review", "would_apply": False,
                          "reason": "older than 90 days, no inbound typed links, and a newer note may supersede it"})
    proposals += stale
    stages["staleness"] = len(stale)

    at = _now().strftime("%Y-%m-%dT%H:%M:%SZ")
    applied = [] if dry_run else apply_proposals(proposals)
    with open(prop_path, "a", encoding="utf-8") as f:
        for p in proposals:
            f.write(json.dumps({"at": at, "dry_run": dry_run, **p}, ensure_ascii=False) + "\n")
    from collections import Counter
    summary = {
        "at": at, "dry_run": dry_run, "model": store.key, "seconds": round(time.time() - t0, 1),
        "index": {"lancedb": sync, "graph": gstats},
        "fresh": len(fresh), "sweep": len(rolling), "checked": checked,
        "judgments": judge.calls, "judge_seconds_median": round(sorted(judge.seconds)[len(judge.seconds) // 2], 1) if judge.seconds else None,
        "stages": stages, "relations": dict(Counter(v.get("relation") for _, v in verdicts)),
        "proposals": dict(Counter(p.get("action") or p.get("issue") for p in proposals)),
        "would_apply": dict(Counter(p.get("action") for p in proposals if p.get("would_apply"))),
        "applied": applied,
        "quote_failures": sum(1 for _, v in verdicts if v.get("checks", {}).get("quotes") is False and v.get("relation") not in ("unrelated", "error")),
        "two_order_disagreements": sum(1 for _, v in verdicts if v.get("checks", {}).get("two_order") is False),
        "errors": sum(1 for _, v in verdicts if v.get("relation") == "error"),
        "error_samples": [v.get("error") for _, v in verdicts if v.get("relation") == "error"][:3],
    }
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(summary, ensure_ascii=False) + "\n")
    summary.pop("checked")
    G.close(con)
    return summary
