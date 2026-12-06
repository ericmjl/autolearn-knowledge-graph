#!/usr/bin/env python3
"""kg.py: the only write path for the hourly knowledge-wiki job.

Run from the project root with `uv run python3 pipeline/kg.py <command>`.

  status                         counts of raw sources, source notes, evergreens, MOCs
  sample [--n 4]                 pick random evergreens (system RNG) to read; starts the run log
  questions "Q1?" "Q2?" ...      log the questions those notes raise but do not answer
  search "query" [--n 8]         web search via the local SearXNG; returns URLs + snippets
  add-source URL --why TEXT      fetch ONE source, dedupe by URL hash, write raw/<stem>.md
  similar --title T [--body-file F]   duplicate check against every evergreen (title + body)
  write-source-note SPEC.json    write source-notes/notes-on-<raw stem>.md for a raw source
  write-evergreen SPEC.json      create (or --update STEM) an evergreen that synthesizes 2+ inputs
  guard --base SHA               after a run: undo off-scope edits, check the run's invariants
  show STEM                      print a source note or evergreen (for reading before synthesizing)
  mark STEM --status S --reason R [--by STEM]   nightly lint only: mark an evergreen disputed/superseded/stale-review
  unmark STEM                    clear a mark (it is not re-applied unless the evidence changes)
  search-health [--query Q]      probe SearXNG (used by hourly_job.sh before the agent runs); exit 9 = no results
"""
import argparse
import urllib.error
import urllib.request
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kg_lib import *  # noqa

BANNED_TITLE = [r"^how\b.*\brelates? to\b", r"\s[x×]\s", r"\?$", r"evergreen note", r"zettelkasten"]


def die(msg, code=2):
    print("ERROR: " + msg)
    sys.exit(code)


def all_raw():
    out = {}
    for p in list_md(RAW_DIR):
        fm, _ = read_md(p)
        out[stem(p)] = fm
    return out


def known_hashes():
    hs = {}
    for st, fm in all_raw().items():
        for u in [fm.get("url", "")] + list(fm.get("url_aliases") or []):
            if u:
                hs[url_hash(u)] = st
        if fm.get("url_sha256"):
            hs[fm["url_sha256"]] = st
    return hs


def cmd_status(a):
    print(json.dumps({"raw_sources": len(list_md(RAW_DIR)), "source_notes": len(list_md(SRC_DIR)),
                      "evergreens": len(list_md(EVG_DIR)), "mocs": len(list_md(MOC_DIR))}, indent=1))


# ---------- run state (sample -> questions -> searches), audited by the guard ----------

def load_run():
    try:
        return json.load(open(RUN_STATE))
    except Exception:
        return {}


def save_run(r):
    os.makedirs(os.path.dirname(RUN_STATE), exist_ok=True)
    write_text(RUN_STATE, json.dumps(r, indent=1, ensure_ascii=False))


def cmd_sample(a):
    import random
    r = load_run()
    if r.get("sampled"):
        print(json.dumps({"note": "already sampled this run; read these", "sampled": r["sampled"]}, indent=1))
        return
    rng = random.SystemRandom()
    stems = [stem(p) for p in list_md(EVG_DIR)]
    pick = rng.sample(stems, min(a.n, len(stems)))
    out = []
    for st in pick:
        fm, body = read_md(os.path.join(EVG_DIR, st + ".md"))
        out.append({"stem": st, "title": fm.get("title", st), "body": evergreen_body(body)})
    save_run({"started": now_iso(), "sampled": pick, "questions": [], "searches": []})
    print(json.dumps(out, indent=1, ensure_ascii=False))


def cmd_questions(a):
    r = load_run()
    if not r.get("sampled"):
        die("run `kg.py sample` first")
    qs = [q.strip() for q in a.question if len(q.strip()) > 15]
    if not qs:
        die("give 2-4 real questions (each a full sentence ending in '?')")
    for q in qs:
        if not q.endswith("?"):
            die(f"not a question: {q}")
    r["questions"] = (r.get("questions") or []) + qs
    if len(r["questions"]) > 6:
        die("at most 6 questions per run")
    save_run(r)
    print(json.dumps({"questions": [{"id": i, "q": q} for i, q in enumerate(r["questions"])]}, indent=1, ensure_ascii=False))


# Engines that returned relevant results from this IP on 2026-12-01 (see ~/searxng/core-config/settings.yml).
SEARCH_FALLBACK_ENGINES = "yandex,seznam,mwmbl,brave,arxiv,wikipedia"
SEARCH_BACKOFF = (0, 3, 8)  # seconds to wait before each attempt


def _searx_once(q, n, engines=None):
    """One SearXNG query. JSON first; the HTML page is the fallback if JSON is turned off."""
    import html as H
    import urllib.parse
    params = {"q": q, "language": "en"}
    if engines:
        params["engines"] = engines
    hdr = {"User-Agent": "kg-hourly"}
    try:
        req = urllib.request.Request(SEARXNG + "/search?" + urllib.parse.urlencode({**params, "format": "json"}), headers=hdr)
        d = json.loads(urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace"))
        out = [{"url": r["url"], "title": re.sub(r"\s+", " ", r.get("title") or "").strip(),
                "snippet": re.sub(r"\s+", " ", r.get("content") or "").strip()[:300]}
               for r in d.get("results") or [] if r.get("url")]
        return out[:n], [e[0] for e in d.get("unresponsive_engines") or []]
    except urllib.error.HTTPError as e:
        if e.code != 403:  # 403 = JSON format disabled; use the HTML page instead
            raise
    req = urllib.request.Request(SEARXNG + "/search?" + urllib.parse.urlencode(params), headers=hdr)
    s = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
    out = []
    for art in re.findall(r'<article class="result.*?</article>', s, re.S):
        m = re.search(r'<h3><a href="([^"]+)"[^>]*>(.*?)</a></h3>', art, re.S)
        if not m:
            continue
        c = re.search(r'<p class="content">(.*?)</p>', art, re.S)
        strip = lambda x: re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", "", x or ""))).strip()
        out.append({"url": H.unescape(m.group(1)), "title": strip(m.group(2)), "snippet": strip(c.group(1) if c else "")[:300]})
        if len(out) >= n:
            break
    return out, []


def _searx(q, n, attempts=None):
    """Search with retry and backoff. The last attempt names the engines known to work from this box,
    in case the default engine mix is rate-limited. Returns (results, notes about what was tried)."""
    import time
    tried = []
    plan = [None, None, SEARCH_FALLBACK_ENGINES][: attempts or 3]
    last_err = None
    for wait, engines in zip(SEARCH_BACKOFF, plan):
        if wait:
            time.sleep(wait)
        try:
            res, down = _searx_once(q, n, engines)
        except Exception as e:
            last_err = e
            tried.append({"engines": engines or "default", "error": str(e)[:120]})
            continue
        tried.append({"engines": engines or "default", "results": len(res), "unresponsive": down})
        if res:
            seen, uniq = set(), []
            for x in res:
                if x["url"] not in seen:
                    seen.add(x["url"])
                    uniq.append(x)
            return uniq, tried
    if last_err and not any("results" in t for t in tried):
        raise RuntimeError(f"SearXNG unreachable: {last_err}")
    return [], tried


def cmd_search_health(a):
    """Probe search before the agent runs. Exit 0 if a real query returns results, 9 if not."""
    try:
        res, tried = _searx(a.query, 8)
    except Exception as e:
        res, tried = [], [{"error": str(e)[:200]}]
    print(json.dumps({"query": a.query, "results": len(res), "tried": tried,
                      "sample": [x["url"] for x in res[:3]]}, indent=1))
    sys.exit(0 if len(res) >= 3 else 9)


def cmd_search(a):
    r = load_run()
    if not r.get("questions"):
        die("log your questions first with `kg.py questions \"...?\" \"...?\"`")
    if len(r.get("searches") or []) >= 12:
        die("search budget for this run is used up (12); pick from what you found")
    try:
        res, tried = _searx(a.query, a.n)
    except Exception as e:
        die(f"search failed: {e}")
    if not res:
        print(json.dumps({"results": [], "note": "no results after retries and fallback engines; "
                          "try a shorter or differently worded query", "tried": tried}, indent=1))
    hs = known_hashes()
    for x in res:
        if url_hash(x["url"]) in hs:
            x["already_in_raw"] = "raw/" + hs[url_hash(x["url"])] + ".md"
    r.setdefault("searches", []).append({"query": a.query, "results": [x["url"] for x in res]})
    save_run(r)
    if res:
        print(json.dumps(res, indent=1, ensure_ascii=False))


def fetch(url):
    import trafilatura
    html = trafilatura.fetch_url(url)
    if not html:
        return None
    text = trafilatura.extract(html, include_comments=False, include_tables=False) or ""
    meta = trafilatura.extract_metadata(html)
    return {"text": text, "title": (meta.title if meta and meta.title else ""),
            "author": meta.author if meta else None, "date": meta.date if meta else None,
            "sitename": (meta.sitename if meta and meta.sitename else norm_url(url).split("/")[0])}


# Key-like strings in archived articles (usually quoted examples) are blanked when the source is written, because
# raw/ is published as-is. Same patterns as scripts/check_public.py, which blocks any that slip through.
KEY_LIKE = [re.compile(r"(?<![A-Za-z0-9_-])" + p) for p in (
    r"gh[pousr]_[A-Za-z0-9]{30,}", r"github_pat_[A-Za-z0-9_]{40,}", r"sk-[A-Za-z0-9_-]{32,}", r"AKIA[0-9A-Z]{16}",
    r"xox[baprs]-[A-Za-z0-9-]{10,}", r"hf_[A-Za-z0-9]{30,}", r"AIza[0-9A-Za-z_-]{35}")] + [
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")]
AWS_SECRET = re.compile(r"(?i)(aws[^\n]{0,30}?secret[^\n]{0,20}?)([A-Za-z0-9/+]{40})(?![A-Za-z0-9/+])")  # 40-character AWS secret key after "aws ... secret"


def blank_keys(text):
    for pat in KEY_LIKE:
        text = pat.sub("[key-like string removed]", text)
    return AWS_SECRET.sub(lambda m: m.group(1) + "[key-like string removed]", text)


def cmd_add_source(a):
    url = a.url.strip()
    h = url_hash(url)
    run = load_run()
    found = {url_hash(u) for s in (run.get("searches") or []) for u in s["results"]}
    if h not in found:
        die("this URL did not come from a `kg.py search` result in this run. Search, then pick from the results.", 6)
    if run.get("added_source"):
        die(f"this run already added a source ({run['added_source']}). Exactly one per run.", 7)
    hs = known_hashes()
    if h in hs:
        die(f"DUPLICATE: this URL is already raw/{hs[h]}.md (url_sha256 {h}). Pick a different source.", 3)
    r = fetch(url)
    if not r or len(r["text"]) < 800:
        die("FETCH FAILED or page too thin (<800 chars of text). Pick a different source.", 4)
    title = re.sub(r"\s+", " ", a.title or r["title"] or norm_url(url)).strip()
    st = slugify(title)
    if os.path.exists(os.path.join(RAW_DIR, st + ".md")) or os.path.exists(os.path.join(EVG_DIR, st + ".md")):
        st = st + "-" + h[:6]
    what = f"Web page from {r['sitename']}" + (f", by {r['author']}" if r.get("author") else "") + \
           (f", dated {r['date']}" if r.get("date") else "") + "."
    topics = theme_for(title + "\n" + r["text"][:1500])
    md = blank_keys(render_raw(title, url, [url], now_iso(), "ok", what, topics, a.why, r["text"][:80000]))
    write_text(os.path.join(RAW_DIR, st + ".md"), md)
    run["added_source"] = st
    save_run(run)
    print(json.dumps({"raw_stem": st, "path": f"raw/{st}.md", "title": title, "chars": len(r["text"]),
                      "url_sha256": h, "topics": topics,
                      "next": f"read raw/{st}.md, then write-source-note with \"raw\": \"{st}\""}, indent=1))


def cmd_similar(a):
    body = open(a.body_file).read() if a.body_file else ""
    res = similar_evergreens(a.title, body, k=a.k)
    verdict = "NEW"
    if res and res[0][0] >= DUP_THRESHOLD:
        verdict = f"DUPLICATE of {res[0][1]}: update that evergreen (write-evergreen --update {res[0][1]})"
    elif res and res[0][0] >= RELATED_THRESHOLD:
        verdict = f"RELATED to {res[0][1]}: read it; update it if your claim is the same idea"
    print(json.dumps({"verdict": verdict, "top": [{"score": round(s, 3), "stem": st, "title": t} for s, st, t in res]},
                     indent=1))


def load_spec(path):
    try:
        return json.load(open(path))
    except Exception as e:
        die(f"cannot read spec {path}: {e}")


def cmd_write_source_note(a):
    spec = load_spec(a.spec)
    raw = spec.get("raw", "")
    rp = os.path.join(RAW_DIR, raw + ".md")
    if not os.path.exists(rp):
        die(f"raw/{raw}.md does not exist")
    rfm, _ = read_md(rp)
    claims = spec.get("claims") or []
    if not (1 <= len(claims) <= 12) or not all(isinstance(c, dict) and c.get("claim") for c in claims):
        die("claims must be a list of 1-12 objects with 'claim' and 'detail'")
    summary = (spec.get("summary") or "").strip()
    if len(summary) < 80:
        die("summary must be a real paragraph about what this one source says (80+ chars)")
    path = os.path.join(SRC_DIR, "notes-on-" + raw + ".md")
    created = None
    if os.path.exists(path):
        if not a.update:
            die(f"{path} exists; pass --update to rewrite it")
        created = read_md(path)[0].get("created_at")
    md = render_source_note(rfm.get("title", raw), raw, rfm.get("url", ""), claims, summary, created_at=created)
    write_text(path, md)
    sn = stem(path)
    topics = theme_for(rfm.get("title", "") + "\n" + summary)
    for t in topics:
        add_to_moc(t, "Sources", f"- [[{sn}|{rfm.get('title', raw)}]]")
    print(json.dumps({"source_note": sn, "path": f"source-notes/{sn}.md", "mocs": topics}, indent=1))


def input_meta(i):
    if i.startswith("notes-on-"):
        p = os.path.join(SRC_DIR, i + ".md")
        if not os.path.exists(p):
            return None
        fm, _ = read_md(p)
        return fm.get("title", i).replace("Notes on: ", ""), [fm.get("url")] if fm.get("url") else []
    p = os.path.join(EVG_DIR, i + ".md")
    if not os.path.exists(p):
        return None
    fm, _ = read_md(p)
    return fm.get("title", i), list(fm.get("provenance_urls") or [])


def validate_links(links, self_stem=None):
    """Return (clean_links, problems). A typed link needs an existing target, a known rel, and a reason."""
    clean, problems = [], []
    if links is None:
        return [], []
    if not isinstance(links, list):
        return [], ["links must be a list of {\"to\", \"rel\", \"why\"} objects"]
    seen = set()
    for ln in links:
        if not isinstance(ln, dict):
            problems.append(f"not an object: {ln!r}"); continue
        to, rel, why = (ln.get("to") or "").strip(), (ln.get("rel") or "").strip(), (ln.get("why") or "").strip()
        if rel not in LINK_RELS:
            problems.append(f"link to {to}: rel must be one of {', '.join(LINK_RELS)}"); continue
        if not to or input_meta(to) is None:
            problems.append(f"link target '{to}' is not an existing evergreen or notes-on-... stem"); continue
        if to == self_stem:
            problems.append("an evergreen cannot link to itself"); continue
        if len(why) < 20:
            problems.append(f"link to {to}: 'why' must be one real sentence (20+ chars)"); continue
        if (to, rel) in seen:
            continue
        seen.add((to, rel))
        clean.append({"to": to, "rel": rel, "why": re.sub(r"https?://\S+", "", why)[:300]})
    return clean, problems


def cmd_write_evergreen(a):
    spec = load_spec(a.spec)
    title = re.sub(r"\s+", " ", spec.get("title", "")).strip().rstrip(".")
    body = re.sub(r"https?://\S+", "", spec.get("body", "")).strip()
    inputs = list(dict.fromkeys(spec.get("inputs") or []))
    if not (5 <= len(title) <= 120):
        die("title must be a short claim (5-120 chars)")
    for pat in BANNED_TITLE:
        if re.search(pat, title, re.I):
            die(f"banned title pattern: {pat}")
    if len(body) < 300 or re.search(r"^#", body, re.M):
        die("body must be 300+ chars of prose with no headings")
    if a.update:
        p = os.path.join(EVG_DIR, a.update + ".md")
        if not os.path.exists(p):
            die(f"evergreen/{a.update}.md does not exist")
        ofm, _ = read_md(p)
        inputs = list(dict.fromkeys(list(ofm.get("inputs") or []) + inputs))
    if len(inputs) < 2:
        die("an evergreen must synthesize at least 2 inputs (source notes and/or evergreens)")
    run = load_run()
    qs = run.get("questions") or []
    ans = spec.get("answers")
    if isinstance(ans, int) and 0 <= ans < len(qs):
        ans = qs[ans]
    if ans not in qs:
        die(f"spec needs \"answers\": the id (0-{max(len(qs) - 1, 0)}) of the logged question this note answers")
    meta = {}
    for i in inputs:
        m = input_meta(i)
        if m is None:
            die(f"input '{i}' is not an existing source note (notes-on-...) or evergreen stem")
        meta[i] = m
    if not a.update:
        res = similar_evergreens(title, body, k=3)
        if res and res[0][0] >= DUP_THRESHOLD:
            die(f"DUPLICATE: '{res[0][2]}' (evergreen/{res[0][1]}.md, score {res[0][0]:.3f}). "
                f"Re-run with --update {res[0][1]} and fold your new source into it.", 5)
        st = slugify(title)
        if os.path.exists(os.path.join(EVG_DIR, st + ".md")):
            die(f"evergreen/{st}.md already exists; use --update {st}")
        created, extra = None, {"answers_questions": []}
    else:
        st = a.update
        ofm, _ = read_md(os.path.join(EVG_DIR, st + ".md"))
        created = ofm.get("created_at")
        extra = {k: v for k, v in ofm.items() if k in PRESERVED_ON_UPDATE}
    # Every document the prose names becomes a wikilink to its real file; a reference we cannot resolve is refused.
    import note_links
    body, unresolved = note_links.link_body(body, inputs, note_links.Corpus(BASE), self_stem=st)
    if unresolved:
        die("these references name a note or source without linking it: " + "; ".join(f'"{u}"' for u in unresolved)
            + ". Write each as [[stem|the same words]] with the stem of the note it means (your inputs: "
            + ", ".join(inputs) + "), or reword so the sentence no longer names the document. "
            "See 'Link every document you name' in pipeline/AGENTS.md.")
    new_links, problems = validate_links(spec.get("links"), self_stem=st)
    if problems:
        die("bad typed links: " + "; ".join(problems))
    merged = {(ln["to"], ln["rel"]): ln for ln in (extra.get("links") or []) + new_links}
    if merged:
        extra["links"] = list(merged.values())
    extra["answers_questions"] = list(dict.fromkeys(list(extra.get("answers_questions") or []) + [ans]))
    prov = []
    for i in inputs:
        prov += meta[i][1]
    link_titles = {ln["to"]: (input_meta(ln["to"]) or (ln["to"],))[0] for ln in extra.get("links") or []}
    md = render_evergreen(title, body, inputs, {i: meta[i][0] for i in inputs}, prov,
                          created_at=created, extra=extra, link_titles=link_titles)
    write_text(os.path.join(EVG_DIR, st + ".md"), md)
    topics = theme_for(title + "\n" + body)
    for t in topics:
        add_to_moc(t, "Notes", f"- [[{st}|{title}]]")
    print(json.dumps({"evergreen": st, "path": f"evergreen/{st}.md", "inputs": inputs,
                      "links": extra.get("links") or [],
                      "mode": "updated" if a.update else "created", "mocs": topics}, indent=1))


def cmd_mark(a):
    """Set a status mark on an evergreen (nightly lint only). Frontmatter only; the body is untouched."""
    p = os.path.join(EVG_DIR, a.stem + ".md")
    if not os.path.exists(p):
        die(f"evergreen/{a.stem}.md does not exist")
    if a.status not in STATUSES:
        die(f"status must be one of {', '.join(STATUSES)}")
    fm, body = read_md(p)
    fm["status"] = a.status
    fm["status_reason"] = a.reason.strip()[:300]
    fm["status_at"] = now_iso()
    if a.status == "superseded":
        if not a.by or input_meta(a.by) is None:
            die("--by must name the existing evergreen that supersedes this one")
        fm["superseded_by"] = a.by
    if a.status == "disputed":
        if not a.by or input_meta(a.by) is None:
            die("--by must name the existing note this one is disputed with")
        fm["disputed_with"] = sorted(set((fm.get("disputed_with") or []) + [a.by]))
        fm["refutation_status"] = "mixed"
    write_text(p, fm_block(fm) + "\n" + body.lstrip("\n"))
    print(json.dumps({"marked": a.stem, "status": a.status, "by": a.by}))


def cmd_unmark(a):
    p = os.path.join(EVG_DIR, a.stem + ".md")
    if not os.path.exists(p):
        die(f"evergreen/{a.stem}.md does not exist")
    fm, body = read_md(p)
    cleared = [k for k in ("status", "status_reason", "status_at", "superseded_by", "disputed_with") if k in fm]
    for k in cleared:
        fm.pop(k)
    if fm.get("refutation_status") == "mixed":
        fm["refutation_status"] = "untested"
    fm["status_cleared_at"] = now_iso()
    write_text(p, fm_block(fm) + "\n" + body.lstrip("\n"))
    print(json.dumps({"unmarked": a.stem, "cleared": cleared}))


def cmd_show(a):
    for d in (EVG_DIR, SRC_DIR, RAW_DIR):
        p = os.path.join(d, a.stem + ".md")
        if os.path.exists(p):
            s = open(p).read()
            print(s if d != RAW_DIR else s[:12000])
            return
    die(f"no note named {a.stem}")


# ---------- guard ----------

ALLOWED_NEW = [r"^raw/[^/]+\.md$", r"^source-notes/notes-on-[^/]+\.md$", r"^evergreen/[^/]+\.md$"]
ALLOWED_MOD = [r"^source-notes/notes-on-[^/]+\.md$", r"^evergreen/[^/]+\.md$", r"^MOCs/[^/]+\.md$",
               r"^knowledge-graph/data/graph\.json$",
               r"^knowledge-graph/data/run-log\.jsonl$", r"^questions\.jsonl$",
               r"^knowledge-graph/data/lint-(log|proposals)\.jsonl$"]


def shadow_check(evg_stem):
    kgi = os.path.join(BASE, "pipeline", "kgindex")
    if not os.path.isdir(kgi):
        return {"error": "pipeline/kgindex missing"}
    try:
        r = subprocess.run([os.path.expanduser("~/.local/bin/uv"), "run", "--project", kgi, "python", "-m", "kgindex",
                            "shadow", evg_stem], cwd=kgi, capture_output=True, text=True, timeout=300,
                           env={**{k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}, "KG_BASE": BASE})
        out = r.stdout.strip()
        if r.returncode == 0 and out.startswith("{"):
            return json.loads(out)
        return {"error": f"rc={r.returncode}", "stderr": r.stderr[-400:]}
    except Exception as e:
        return {"error": str(e)[:300]}


def git(*args):
    return subprocess.run(["git", *args], cwd=BASE, capture_output=True, text=True).stdout


def cmd_guard(a):
    import shutil
    qdir = os.path.expanduser(f"~/kg-quarantine/{now_iso().replace(':', '')}")
    changes = []
    for line in git("status", "--porcelain", "--untracked-files=all").splitlines():
        code, path = line[:2], line[3:].strip().strip('"')
        if " -> " in path:
            path = path.split(" -> ")[1]
        changes.append((code, path))
    actions, new_raw, new_src, touched_evg = [], [], [], []
    for code, path in changes:
        ok_new = any(re.match(p, path) for p in ALLOWED_NEW)
        ok_mod = any(re.match(p, path) for p in ALLOWED_MOD)
        if code == "??":
            if ok_new:
                (new_raw if path.startswith("raw/") else new_src if path.startswith("source-notes/") else touched_evg).append(path)
                continue
            os.makedirs(qdir, exist_ok=True)
            shutil.move(os.path.join(BASE, path), os.path.join(qdir, path.replace("/", "__")))
            actions.append(f"quarantined new off-scope file {path}")
        elif "D" in code:
            git("checkout", a.base, "--", path)
            actions.append(f"restored deleted file {path}")
        else:
            if ok_mod:
                if path.startswith("evergreen/"):
                    touched_evg.append(path)
                continue
            git("checkout", a.base, "--", path)
            actions.append(f"reverted off-scope edit to {path}")
    # at most one new raw source: keep the one a new source note points at
    if len(new_raw) > 1:
        wanted = set()
        for p in new_src:
            wanted.add("raw/" + read_md(os.path.join(BASE, p))[0].get("raw", "") + ".md")
        keep = [p for p in new_raw if p in wanted][:1] or new_raw[:1]
        for p in new_raw:
            if p not in keep:
                os.makedirs(qdir, exist_ok=True)
                shutil.move(os.path.join(BASE, p), os.path.join(qdir, p.replace("/", "__")))
                actions.append(f"quarantined extra raw source {p} (only one per run)")
        new_raw = keep
    # existing evergreens: at most 3 updated per run
    modified_existing = [p for c, p in changes if p.startswith("evergreen/") and c != "??" and "D" not in c]
    if len(modified_existing) > 3:
        for p in modified_existing:
            git("checkout", a.base, "--", p)
            actions.append(f"reverted mass edit of existing evergreen {p}")
        touched_evg = [p for p in touched_evg if p not in modified_existing]
    # typed links: drop invalid ones (never fail the run over them); status keys belong to the nightly lint
    for p in touched_evg:
        full = os.path.join(BASE, p)
        if not os.path.exists(full):
            continue
        fm, body = read_md(full)
        old_fm = {}
        if p not in [q for c, q in changes if c == "??"]:
            old = git("show", f"{a.base}:{p}")
            if old:
                tmp = os.path.join(BASE, ".kg-tmp", "guard-old.md")
                write_text(tmp, old)
                old_fm = read_md(tmp)[0]
                os.remove(tmp)
        changed = False
        for k in STATUS_KEYS:
            if k == "refutation_status" and not old_fm and fm.get(k) == "untested":
                continue
            if fm.get(k) != old_fm.get(k):
                if k in old_fm:
                    fm[k] = old_fm[k]
                else:
                    fm.pop(k, None)
                changed = True
                actions.append(f"reverted agent change to '{k}' on {p} (status keys belong to the nightly lint)")
        if fm.get("links"):
            clean, probs = validate_links(fm.get("links"), self_stem=stem(p))
            if probs:
                fm["links"] = clean
                if not clean:
                    fm.pop("links")
                changed = True
                actions.append(f"dropped invalid typed links on {p}: " + "; ".join(probs))
        if changed:
            write_text(full, fm_block(fm) + "\n" + body.lstrip("\n"))
    # validate touched evergreens; quarantine/restore invalid ones
    valid_evg = []
    for p in touched_evg:
        full = os.path.join(BASE, p)
        if not os.path.exists(full):
            continue
        fm, _ = read_md(full)
        ins = fm.get("inputs") or []
        bad = fm.get("type") != "evergreen" or len(ins) < 2 or any(input_meta(i) is None for i in ins)
        if bad:
            if p in [q for c, q in changes if c == "??"]:
                os.makedirs(qdir, exist_ok=True)
                shutil.move(full, os.path.join(qdir, p.replace("/", "__")))
            else:
                git("checkout", a.base, "--", p)
            actions.append(f"rejected invalid evergreen {p} (needs type: evergreen and 2+ existing inputs)")
        else:
            valid_evg.append((p, ins))
    # a raw source without its source note breaks "one source note per raw source": quarantine it
    if len(new_raw) == 1 and not os.path.exists(os.path.join(SRC_DIR, "notes-on-" + stem(new_raw[0]) + ".md")):
        os.makedirs(qdir, exist_ok=True)
        shutil.move(os.path.join(BASE, new_raw[0]), os.path.join(qdir, new_raw[0].replace("/", "__")))
        actions.append(f"quarantined {new_raw[0]}: no source note was written for it")
        new_raw = []
    raw_stem = stem(new_raw[0]) if new_raw else None
    sn = f"notes-on-{raw_stem}" if raw_stem else None
    sn_ok = bool(sn) and os.path.exists(os.path.join(SRC_DIR, sn + ".md"))
    syn = [(p, ins) for p, ins in valid_evg if sn and sn in ins and len(ins) >= 2]
    run = load_run()
    answered = []
    for p, ins in syn:
        answered += read_md(os.path.join(BASE, p))[0].get("answers_questions") or []
    run_ok = bool(len(run.get("sampled") or []) >= 3 and run.get("questions") and run.get("searches")
                  and set(answered) & set(run.get("questions") or []))
    if not run_ok:
        actions.append("run did not follow the cycle (sample 3+, questions, searches, evergreen answering a logged question)")
    searches = run.get("searches") or []
    wrote_nothing = not new_raw and not new_src and not touched_evg
    search_outage = bool(searches) and all(not s.get("results") for s in searches) and wrote_nothing
    if search_outage:
        actions.append("search outage: every search came back empty and nothing was written; run skipped, not failed")
    report = {"at": now_iso(), "base": a.base, "sampled": run.get("sampled"), "questions": run.get("questions"),
              "searches": run.get("searches"), "new_raw": new_raw, "source_note": sn if sn_ok else None,
              "synthesis": [{"path": p, "inputs": ins} for p, ins in syn], "answers": sorted(set(answered)),
              "guard_actions": actions, "ok": bool(len(new_raw) == 1 and sn_ok and syn and run_ok)}
    if search_outage:
        report["skipped"] = "search_outage"
    # Shadow mode: what hybrid search (pipeline/kgindex) would have said. Log only; never affects `ok`.
    if os.environ.get("KG_SHADOW", "1") == "1":
        report["shadow"] = [shadow_check(stem(p)) for p, _ in list(syn)[:1]]
    with open(os.path.join(DATA_DIR, "run-log.jsonl"), "a") as f:
        f.write(json.dumps(report) + "\n")
    print(json.dumps(report, indent=1))
    sys.exit(0 if report["ok"] or search_outage else 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("status")
    p = sp.add_parser("sample"); p.add_argument("--n", type=int, default=4)
    p = sp.add_parser("questions"); p.add_argument("question", nargs="+")
    p = sp.add_parser("search"); p.add_argument("query"); p.add_argument("--n", type=int, default=8)
    p = sp.add_parser("add-source"); p.add_argument("url"); p.add_argument("--why", required=True); p.add_argument("--title")
    p = sp.add_parser("similar"); p.add_argument("--title", required=True); p.add_argument("--body-file"); p.add_argument("--k", type=int, default=8)
    p = sp.add_parser("write-source-note"); p.add_argument("spec"); p.add_argument("--update", action="store_true")
    p = sp.add_parser("write-evergreen"); p.add_argument("spec"); p.add_argument("--update")
    p = sp.add_parser("show"); p.add_argument("stem")
    p = sp.add_parser("guard"); p.add_argument("--base", required=True)
    p = sp.add_parser("mark"); p.add_argument("stem"); p.add_argument("--status", required=True); p.add_argument("--reason", required=True); p.add_argument("--by")
    p = sp.add_parser("unmark"); p.add_argument("stem")
    p = sp.add_parser("search-health"); p.add_argument("--query", default="LLM agent evaluation benchmarks")
    a = ap.parse_args()
    {"status": cmd_status, "sample": cmd_sample, "questions": cmd_questions, "search": cmd_search, "add-source": cmd_add_source, "similar": cmd_similar,
     "write-source-note": cmd_write_source_note, "write-evergreen": cmd_write_evergreen, "show": cmd_show,
     "guard": cmd_guard, "search-health": cmd_search_health,
     "mark": cmd_mark, "unmark": cmd_unmark}[a.cmd](a)


if __name__ == "__main__":
    main()
