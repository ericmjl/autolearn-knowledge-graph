"""Shared helpers for the restructured knowledge wiki (Learn Anything layout).

Layout (all folders flat):
  Index.md            front page: links to the MOCs, nothing else
  MOCs/*.md           one map of content per theme (## Sources / ## Notes / ## Open questions)
  raw/*.md            one file per original source: frontmatter, four lines, then the captured text
  source-notes/*.md   one note per raw source: what that ONE source says (claims drawn from it)
  evergreen/*.md      Evergreen Notes: each is a SYNTHESIS of 2+ inputs (source notes and/or evergreens)

Graph ids: evergreen stem, source-note stem (files start with "notes-on-"), "raw-" + raw stem.
"""
import datetime
import hashlib
import json
import os
import re
import urllib.request

BASE = os.environ.get("KG_BASE", os.path.expanduser("~/autolearn-knowledge-graph"))
RAW_DIR = os.path.join(BASE, "raw")
SRC_DIR = os.path.join(BASE, "source-notes")
EVG_DIR = os.path.join(BASE, "evergreen")
MOC_DIR = os.path.join(BASE, "MOCs")
INDEX = os.path.join(BASE, "Index.md")
DATA_DIR = os.path.join(BASE, "knowledge-graph", "data")
THEMES_FILE = os.path.join(BASE, "pipeline", "themes.json")
CACHE_DIR = os.environ.get("KG_CACHE", os.path.expanduser("~/.cache/kg-wiki"))
SEARXNG = "http://localhost:8080"
RUN_STATE = os.path.join(BASE, ".kg-tmp", "run.json")

# Typed links on evergreens: "X <rel> Y" where X is the evergreen and Y the target note.
LINK_RELS = ("supports", "extends", "contradicts", "supersedes")
LINK_LABEL = {"supports": "Supports", "extends": "Extends", "contradicts": "Contradicts", "supersedes": "Supersedes"}
# Keys only the nightly lint may write (kg.py mark/unmark). The hourly agent may not change them.
STATUS_KEYS = ("status", "status_reason", "status_at", "superseded_by", "disputed_with", "refutation_status",
               "last_checked_at")
STATUSES = ("current", "disputed", "superseded", "stale-review")
# Frontmatter that survives `write-evergreen --update` (everything kg.py does not recompute).
PRESERVED_ON_UPDATE = ("merged_from", "answers_questions", "links") + STATUS_KEYS

DUP_THRESHOLD = 0.92      # >= this: same claim; update the existing evergreen instead
RELATED_THRESHOLD = 0.88  # >= this: closely related; consider updating instead

ALIASES = {
    "anthropic.com/research/building-effective-agents": "anthropic.com/engineering/building-effective-agents",
    "anthropic.com/news/building-effective-agents": "anthropic.com/engineering/building-effective-agents",
    "blog.anthropic.com/building-effective-agents": "anthropic.com/engineering/building-effective-agents",
    "blog.langchain.dev/agentic-workflows": "blog.langchain.com/agentic-workflows",
}


def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def slugify(text, maxlen=90):
    s = re.sub(r"[^a-z0-9]+", "-", (text or "").lower().strip()).strip("-")
    if len(s) > maxlen:
        s = s[:maxlen].rsplit("-", 1)[0]
    return s or "untitled"


def norm_url(u):
    u = (u or "").strip().split("#")[0]
    u = re.sub(r"^https?://", "", u, flags=re.I)
    u = re.sub(r"^www\.", "", u, flags=re.I)
    u = re.sub(r"[?&]utm_[^&]*", "", u)
    u = u.rstrip("?&").rstrip("/").rstrip(".,;)")
    host, _, path = u.partition("/")
    u = host.lower() + ("/" + path if path else "")
    u = re.sub(r"^(arxiv\.org/(?:abs|pdf|html)/\d{4}\.\d{4,5})(v\d+)?(\.pdf)?$", r"\1", u)
    u = u.replace("arxiv.org/pdf/", "arxiv.org/abs/").replace("arxiv.org/html/", "arxiv.org/abs/")
    return ALIASES.get(u, u)


def url_hash(u):
    return hashlib.sha256(norm_url(u).encode()).hexdigest()[:16]


# ---------- frontmatter ----------

def read_md(path):
    s = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n?", s, re.S)
    if not m:
        return {}, s
    fm = {}
    for line in m.group(1).split("\n"):
        if ":" not in line or line.startswith(" "):
            continue
        k, v = line.split(":", 1)
        v = v.strip()
        try:
            fm[k.strip()] = json.loads(v)
        except Exception:
            fm[k.strip()] = v.strip('"\'')
    return fm, s[m.end():]


def fm_block(d):
    lines = ["---"]
    for k, v in d.items():
        lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    lines.append("---")
    return "\n".join(lines) + "\n"


def write_text(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text.rstrip("\n") + "\n")
    os.replace(tmp, path)


def list_md(d):
    if not os.path.isdir(d):
        return []
    return sorted(os.path.join(d, f) for f in os.listdir(d) if f.endswith(".md"))


def stem(path):
    return os.path.basename(path)[:-3]


# ---------- renderers ----------

def render_raw(title, url, aliases, fetched_at, fetch_status, what, topics, why, text, extra=None):
    fm = {"type": "raw-source", "title": title, "url": url, "url_aliases": sorted(set(aliases) - {url}),
          "url_sha256": url_hash(url), "fetched_at": fetched_at, "fetch_status": fetch_status}
    if extra:
        fm.update(extra)
    # Record when the wiki first added this source. Do not overwrite a recovered
    # pre-restructure date (see `added` on the Nov 20 seed files).
    if not fm.get("added"):
        fm["added"] = fetched_at
    topics_s = ", ".join(f"[[{t}]]" for t in topics) if topics else "None yet."
    body = (f"# {title}\n\n- What this is: {what}\n- Topics it supports: {topics_s}\n"
            f"- Why you kept it: {why}\n- Link: <{url}>\n\n---\n\n{text.strip()}\n")
    return fm_block(fm) + "\n" + body


def render_source_note(title, raw_stem, url, claims, summary="", created_at=None, updated_at=None, extra=None):
    fm = {"type": "source-note", "title": f"Notes on: {title}", "raw": raw_stem, "url": url,
          "created_at": created_at or now_iso(), "updated_at": updated_at or now_iso()}
    if extra:
        fm.update(extra)
    out = [f"# Notes on: {title}", "", f"- Source: [[{raw_stem}]]", f"- Link: <{url}>", ""]
    if summary.strip():
        out += ["## What it says", "", summary.strip(), ""]
    out += ["## Claims drawn from this source", ""]
    if claims:
        for c in claims:
            t = c["claim"].strip().rstrip(".")
            d = (c.get("detail") or "").strip()
            out.append(f"- **{t}.** {d}".rstrip())
    else:
        out.append("- None recorded yet.")
    return fm_block(fm) + "\n" + "\n".join(out) + "\n"


def render_evergreen(title, body, inputs, input_titles, provenance, builds_on=(), created_at=None,
                     updated_at=None, extra=None, link_titles=None):
    fm = {"type": "evergreen", "title": title, "created_at": created_at or now_iso(),
          "updated_at": updated_at or now_iso(), "inputs": list(inputs),
          "provenance_urls": list(dict.fromkeys(provenance)), "refutation_status": "untested"}
    if extra:
        fm.update(extra)
    links = [ln for ln in (fm.get("links") or []) if isinstance(ln, dict)]
    if not links:
        fm.pop("links", None)
    src = [i for i in inputs if i.startswith("notes-on-")]
    evg = [i for i in inputs if not i.startswith("notes-on-")]
    out = [f"# {title}", "", "Agent synthesis", "", body.strip(), "", "## Where it comes from", ""]
    out += [f"- [[{i}|{input_titles.get(i, i)}]]" for i in src] or ["- None yet."]
    out += ["", "## What this builds on", ""]
    out += [f"- [[{i}|{input_titles.get(i, i)}]]" for i in evg] or ["- None yet."]
    if links:
        lt = link_titles or {}
        out += ["", "## How it relates", ""]
        out += [f"- {LINK_LABEL[ln['rel']]} [[{ln['to']}|{lt.get(ln['to'], input_titles.get(ln['to'], ln['to']))}]]: {ln['why'].strip()}"
                for ln in links]
    return fm_block(fm) + "\n" + "\n".join(out) + "\n"


def evergreen_body(md_body):
    """Return the prose of an evergreen (between 'Agent synthesis' and '## Where it comes from')."""
    b = md_body
    b = re.sub(r"^# .*\n", "", b.lstrip(), count=1)
    b = b.replace("Agent synthesis", "", 1)
    return b.split("\n## Where it comes from")[0].split("\n## How it relates")[0].strip()


# ---------- MOCs ----------

def load_themes():
    return json.load(open(THEMES_FILE))


def add_to_moc(theme_name, section, link_line):
    path = os.path.join(MOC_DIR, theme_name + ".md")
    s = open(path, encoding="utf-8").read()
    if link_line in s:
        return False
    lines = s.split("\n")
    try:
        i = lines.index(f"## {section}")
    except ValueError:
        raise SystemExit(f"MOC {path} has no '## {section}' section")
    j = i + 1
    while j < len(lines) and not lines[j].startswith("## "):
        j += 1
    k = j
    while k > i + 1 and lines[k - 1].strip() == "":
        k -= 1
    lines[k:k] = ([""] if k == i + 1 else []) + [link_line]
    write_text(path, "\n".join(lines))
    return True


# ---------- embeddings ----------

_EMBEDDER = None


def embed(texts, prefix="clustering: "):
    """nomic-embed-text-v1.5 (quantized ONNX, CPU) via fastembed. No Ollama model is loaded."""
    global _EMBEDDER
    if _EMBEDDER is None:
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        from fastembed import TextEmbedding
        _EMBEDDER = TextEmbedding("nomic-ai/nomic-embed-text-v1.5-Q", cache_dir=os.path.join(CACHE_DIR, "fastembed"))
    return [list(map(float, v)) for v in _EMBEDDER.embed([prefix + t[:1500] for t in texts])]


def _norm(v):
    import math
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]


def evergreen_index():
    """Embeddings for every evergreen (title vector, title+body vector), cached by mtime."""
    os.makedirs(CACHE_DIR, exist_ok=True)
    cache_path = os.path.join(CACHE_DIR, "evergreen_embeddings_fastembed.json")
    try:
        cache = json.load(open(cache_path))
    except Exception:
        cache = {}
    entries, todo = {}, []
    for p in list_md(EVG_DIR):
        st = stem(p)
        mt = os.path.getmtime(p)
        c = cache.get(st)
        if c and abs(c["mtime"] - mt) < 1e-6:
            entries[st] = c
        else:
            fm, body = read_md(p)
            todo.append((st, mt, fm.get("title", st), evergreen_body(body)))
    if todo:
        tv = embed([t for _, _, t, _ in todo])
        bv = embed([t + "\n" + b[:800] for _, _, t, b in todo])
        for (st, mt, t, _), a, b in zip(todo, tv, bv):
            entries[st] = {"mtime": mt, "title": t, "t": _norm(a), "b": _norm(b)}
    if todo or len(entries) != len(cache):
        tmp = cache_path + ".tmp"
        json.dump(entries, open(tmp, "w"))
        os.replace(tmp, cache_path)
    return entries


def similar_evergreens(title, body="", k=8):
    idx = evergreen_index()
    qt = _norm(embed([title])[0])
    qb = _norm(embed([title + "\n" + body[:800]])[0])
    scored = []
    for st, e in idx.items():
        s = 0.5 * sum(a * b for a, b in zip(qt, e["t"])) + 0.5 * sum(a * b for a, b in zip(qb, e["b"]))
        scored.append((s, st, e["title"]))
    scored.sort(reverse=True)
    return scored[:k]


def theme_for(text, themes=None):
    """Pick 1-2 MOC themes by embedding similarity to the theme descriptions."""
    themes = themes or load_themes()
    os.makedirs(CACHE_DIR, exist_ok=True)
    cache_path = os.path.join(CACHE_DIR, "theme_embeddings_fastembed.json")
    try:
        tv = json.load(open(cache_path))
        assert set(tv) == {t["name"] for t in themes}
    except Exception:
        vecs = embed([t["name"] + ": " + t["description"] for t in themes])
        tv = {t["name"]: _norm(v) for t, v in zip(themes, vecs)}
        json.dump(tv, open(cache_path, "w"))
    q = _norm(embed([text])[0])
    scored = sorted(((sum(a * b for a, b in zip(q, v)), n) for n, v in tv.items()), reverse=True)
    out = [scored[0][1]]
    if len(scored) > 1 and scored[0][0] - scored[1][0] < 0.015:
        out.append(scored[1][1])
    return out
