#!/usr/bin/env python3
"""Render this repo's notes into a Quartz content folder.

The notes in raw/, source-notes/, evergreen/ and MOCs/ (plus Index.md) are the single source of truth. This script
turns them into the pages the site shows. GitHub Actions runs it on every push (`--no-llm --out .quartz-src/content`);
nothing it writes is committed. Raw sources are republished as plain text with a credit block (author, title,
publication, date, original link) at the top. Entity pages are generated from knowledge-graph/entities/.

The only model call is the author lookup for raw sources. The hourly job runs `--credits-only` on the machine that
serves the model, which updates site/credits.json; that file is committed, so CI renders the same credits offline.

Usage:
  python3 scripts/render_site.py --out DIR [--no-llm] [--wiki PATH]
  python3 scripts/render_site.py --credits-only [--wiki PATH]
Exit code 3 means a possible secret was found and nothing was staged.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

REPO = Path(__file__).resolve().parent.parent
CREDITS = REPO / "site" / "credits.json"
THEME = REPO / "site" / "theme.json"
INKLING = "http://localhost:8101/v1/chat/completions"

FOLDERS = {  # wiki folder -> published folder name
    "MOCs": "Maps of Content",
    "evergreen": "Evergreen Notes",
    "source-notes": "Source Notes",
    "raw": "Raw Sources",
}
FOLDER_BLURBS = {
    "Maps of Content": "Theme pages. Each one lists the sources and evergreen notes on one part of the wiki.",
    "Evergreen Notes": "Synthesis notes. Each one connects at least two sources or notes and is titled as a claim.",
    "Source Notes": "One note per archived source: what it says and the claims drawn from it.",
    "Raw Sources": "The archived plain text of every source, credited to its original authors.",
}

SECRET_PATTERNS = [
    re.compile(r"(?<![A-Za-z0-9_-])" + p)
    for p in (
        r"gh[pousr]_[A-Za-z0-9]{30,}",
        r"github_pat_[A-Za-z0-9_]{40,}",
        r"sk-[A-Za-z0-9_-]{32,}",
        r"AKIA[0-9A-Z]{16}",
        r"xox[baprs]-[A-Za-z0-9-]{10,}",
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
        r"hf_[A-Za-z0-9]{30,}",
        r"AIza[0-9A-Za-z_-]{35}",
    )
]

WIKILINK = re.compile(r"\[\[([^\]|#]+)(#[^\]|]*)?(\|[^\]]*)?\]\]")
FENCE = re.compile(r"^(```|~~~)")


def split_frontmatter(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[4:end], text[end + 5 :]
    return "", text


def fm_get(fm: str, key: str) -> str:
    m = re.search(rf'^{key}:\s*"?(.*?)"?\s*$', fm, re.M)
    return m.group(1) if m else ""


def yq(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def addition_date(fm: str) -> str:
    """When the wiki added this page, not the original publication date.

    Prefer the pipeline's `added` (set at ingest, or recovered for pre-restructure
    seed sources). Fall back to `fetched_at` / `created_at`.
    """
    return fm_get(fm, "added") or fm_get(fm, "fetched_at") or fm_get(fm, "created_at") or fm_get(fm, "created")


def date_only(iso: str) -> str:
    return iso[:10] if re.match(r"\d{4}-\d{2}-\d{2}", iso or "") else iso


def ensure_created_frontmatter(text: str) -> str:
    """Quartz CreatedModifiedDate only reads `created`/`modified`/`published`.

    Wiki notes use `created_at`, so copy that into `created` (and `date`) on the
    published copy without changing the original note.
    """
    fm, body = split_frontmatter(text)
    if not fm or fm_get(fm, "created"):
        return text
    src = addition_date(fm)
    if not src:
        return text
    fm = fm.rstrip() + f"\ncreated: {yq(src)}\ndate: {yq(date_only(src))}"
    return f"---\n{fm}\n---\n{body}"


def fix_links(text: str, published: set[str]) -> str:
    """Turn wikilinks to unpublished targets into plain text."""

    def repl(m: re.Match) -> str:
        target = m.group(1).strip()
        if target in published:
            return m.group(0)
        alias = (m.group(3) or "")[1:]
        return alias or target

    return WIKILINK.sub(repl, text)


MEDIA_BLOCK = re.compile(
    r"<(script|style|iframe|object|embed|video|audio|svg|picture|noscript|canvas|form)\b.*?</\1\s*>",
    re.I | re.S,
)
MD_IMAGE = re.compile(r"!\[[^\]]*\]\([^)]*\)|!\[\[[^\]]*\]\]")
HTML_TAG = re.compile(r"</?[A-Za-z][A-Za-z0-9-]*(\s[^<>]*)?/?>")


def plain_text(body: str) -> str:
    """Strip images, scripts, embeds and any HTML so the page is plain text."""
    body = MEDIA_BLOCK.sub("", body)
    out, in_fence = [], False
    for line in body.split("\n"):
        if FENCE.match(line.strip()):
            in_fence = not in_fence
            out.append(line)
            continue
        if not in_fence:
            line = MD_IMAGE.sub("", line)
            line = HTML_TAG.sub("", line)
            # escape any leftover angle brackets except <https://...> autolinks
            line = re.sub(r"<(?!https?://)", "&lt;", line)
            line = re.sub(r"(?<!\\)\$", r"\\$", line)  # prices, not LaTeX
            # archived text is one paragraph per line; keep those breaks in markdown
            is_item = bool(re.match(r"\s*([-*+]|\d+\.)\s", line))
            prev = out[-1] if out else ""
            prev_item = bool(re.match(r"\s*([-*+]|\d+\.)\s", prev))
            if line.strip() and prev.strip() and not (is_item and prev_item):
                out.append("")
        out.append(line)
    return "\n".join(out)


def heuristic_credit(fm: str, body: str) -> dict:
    title = fm_get(fm, "title")
    url = fm_get(fm, "url")
    host = urlparse(url).netloc.removeprefix("www.")
    credit = {"title": title, "url": url, "authors": "", "publication": "", "date": ""}
    m = re.search(r"^- What this is: (.*)$", body, re.M)
    line = m.group(1) if m else ""
    if line.startswith("arXiv"):
        credit["publication"] = "arXiv"
        d = re.search(r"\((\d{4}-\d{2}-\d{2})\)", line)
        credit["date"] = d.group(1) if d else ""
    else:
        p = re.search(r"Web page from (.*?)(?:, by (.*?))?, dated (\d{4}-\d{2}-\d{2})", line)
        if p:
            credit["publication"] = p.group(1)
            credit["authors"] = (p.group(2) or "").replace("; ", ", ")
            credit["date"] = p.group(3)
    if not credit["publication"]:
        credit["publication"] = host
    pub_fix = {"AnthropicAI": "Anthropic", "arxiv.org": "arXiv", "langchain.com": "LangChain Blog"}
    credit["publication"] = pub_fix.get(credit["publication"], credit["publication"])
    if "wikipedia.org" in host:
        credit["publication"] = "Wikipedia"
        credit["authors"] = "Wikipedia contributors"
    if not credit["authors"]:
        a = re.search(r"\(([^()]*)\)\s*$", title)
        if a:
            names = re.sub(r",?\s*(Google|ICLR|\d{4}).*$", "", a.group(1)).strip(" ,")
            if names and not re.fullmatch(r"(Anthropic|LangChain|Wikipedia|X post|Google)", names):
                credit["authors"] = names
    return credit


def ask_inkling(credit: dict, body: str) -> dict:
    prompt = (
        "From this archived web page, extract who wrote it. Return ONLY JSON with keys "
        '"authors" (comma-separated full names, or "" if not stated), "publication" '
        '(site or venue name), "date" (YYYY-MM-DD or ""). Do not guess names that are not in the text.\n\n'
        f"Title: {credit['title']}\nURL: {credit['url']}\nCurrent guess: {json.dumps(credit)}\n\n"
        f"Text:\n{body[:5000]}"
    )
    req = {
        "model": "inkling-2-mini",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 2000,
        "temperature": 0,
    }
    r = urllib.request.urlopen(
        urllib.request.Request(INKLING, json.dumps(req).encode(), {"Content-Type": "application/json"}),
        timeout=120,
    )
    content = json.load(r)["choices"][0]["message"]["content"] or ""
    m = re.search(r"\{.*\}", content, re.S)
    return json.loads(m.group(0)) if m else {}


def credit_for(stem: str, fm: str, body: str, cache: dict, use_llm: bool) -> dict:
    if stem in cache:
        return cache[stem]
    credit = heuristic_credit(fm, body)
    if use_llm and (not credit["authors"] or "et al" in credit["authors"]):
        try:
            got = ask_inkling(credit, body)
            names = str(got.get("authors", "")).strip()
            # only accept names that actually occur in the archived text
            if names and all(n.strip() and n.strip() in body for n in names.split(",")):
                credit["authors"] = names
            if not credit["date"] and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(got.get("date", ""))):
                credit["date"] = got["date"]
        except Exception as exc:  # noqa: BLE001
            print(f"[sync] inkling credit lookup failed for {stem}: {exc}", file=sys.stderr)
            return credit  # not cached, retried next run
    if use_llm:
        cache[stem] = credit
    return credit


def drop_leading_h1(text: str) -> str:
    """Quartz already shows the page title, so drop a duplicate leading ``# Title``."""
    fm, body = split_frontmatter(text)
    new_body = re.sub(r"\A\s*# [^\n]*\n+", "", body, count=1)
    return (f"---\n{fm}\n---\n" if fm else "") + new_body


def render_raw(stem: str, text: str, published: set[str], cache: dict, use_llm: bool) -> str:
    fm, body = split_frontmatter(text)
    added = addition_date(fm)
    c = credit_for(stem, fm, body, cache, use_llm)
    # drop the wiki's own header block (title + bullets) before the first ---
    parts = re.split(r"^---\s*$", body, maxsplit=1, flags=re.M)
    header, article = (parts[0], parts[1]) if len(parts) == 2 else ("", body)
    topics = re.search(r"^- Topics it supports: (.*)$", header, re.M)
    why = re.search(r"^- Why you kept it: (.*)$", header, re.M)
    notes_stem = "notes-on-" + stem
    if not c["authors"]:
        who = f"{c['publication']} (no individual author named)" if c["publication"] else "Not stated in the archived text"
        c = {**c, "authors": who}
    lines = [
        "---",
        f"title: {yq(c['title'])}",
        'type: "raw-source"',
        f"url: {yq(c['url'])}",
        f"author: {yq(c['authors'])}",
        f"publication: {yq(c['publication'])}",
        f"published: {yq(c['date'])}",
        f"archived: {yq(fm_get(fm, 'fetched_at'))}",
        f"created: {yq(added)}",
        f"date: {yq(date_only(added))}",
        "---",
        "",
        '> [!quote] Original source',
        f"> **Author(s):** {c['authors']}  ",
        f"> **Title:** {c['title']}  ",
        f"> **Published in:** {c['publication'] or 'Unknown'}  ",
        f"> **Date:** {c['date'] or 'Unknown'}  ",
        f"> **Original:** <{c['url']}>",
        ">",
        "> This is a plain-text archive kept so the wiki's notes can be checked against the source. "
        "Images, scripts and embedded media were removed. All rights stay with the original author(s); "
        "read and cite the original at the link above.",
        "",
    ]
    if notes_stem in published:
        lines.append(f"Notes on this source: [[{notes_stem}|Source note]]")
    if topics:
        lines.append(f"Themes: {topics.group(1)}")
    if why:
        lines.append(f"Why it was archived: {why.group(1)}")
    lines += ["", "## Archived text", "", plain_text(article).strip(), ""]
    return fix_links("\n".join(lines), published)


def render_source_note(text: str, published: set[str]) -> str:
    text = re.sub(
        r"^- Source: \[\[([^\]|]+)\]\]",
        lambda m: f"- Archived full text: [[{m.group(1)}|Full archived text, with credits]]",
        text,
        flags=re.M,
    )
    return fix_links(text, published)


# ---------- typed links and status marks (evergreens) ----------

REVERSE = {"supports": "Supported by", "extends": "Extended by", "contradicts": "Contradicted by",
           "supersedes": "Superseded by"}
CALLOUT = {
    "superseded": ("warning", "Superseded"),
    "disputed": ("caution", "Disputed"),
    "stale-review": ("info", "Due for review"),
}


def fm_json(fm: str, key: str):
    """Frontmatter values are one JSON value per line (see kg_lib.fm_block)."""
    m = re.search(rf"^{key}:\s*(.*)$", fm, re.M)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except ValueError:
        return m.group(1).strip().strip('"')


def load_relations(wiki: Path) -> dict:
    """{stem: {title, links, status, ...}} for every evergreen, plus reverse typed links under 'incoming'."""
    rel = {}
    for p in sorted((wiki / "evergreen").glob("*.md")):
        fm, _ = split_frontmatter(p.read_text(encoding="utf-8"))
        rel[p.stem] = {"title": fm_json(fm, "title") or p.stem, "links": fm_json(fm, "links") or [],
                       "status": fm_json(fm, "status") or "current", "status_reason": fm_json(fm, "status_reason") or "",
                       "superseded_by": fm_json(fm, "superseded_by"), "disputed_with": fm_json(fm, "disputed_with") or [],
                       "incoming": []}
    for st, r in rel.items():
        for ln in r["links"]:
            if isinstance(ln, dict) and ln.get("to") in rel and ln.get("rel") in REVERSE:
                rel[ln["to"]]["incoming"].append({"from": st, "rel": ln["rel"], "why": ln.get("why", "")})
    return rel


def _title(rel: dict, stem: str, published: set[str]) -> str:
    return rel.get(stem, {}).get("title", stem)


def render_evergreen_relations(stem: str, text: str, rel: dict, published: set[str]) -> str:
    """Add a status callout, status tag and a 'Referenced by' section to the published copy.

    Notes with no status mark and no incoming typed links come back unchanged.
    """
    r = rel.get(stem)
    if not r or (r["status"] == "current" and not r["incoming"]):
        return text
    fm, body = split_frontmatter(text)
    if r["status"] in CALLOUT:
        kind, label = CALLOUT[r["status"]]
        lines = [f"> [!{kind}] {label}"]
        if r["status"] == "superseded" and r["superseded_by"]:
            sb = r["superseded_by"]
            lines.append(f"> A newer note replaces this one: [[{sb}|{_title(rel, sb, published)}]].")
        elif r["status"] == "disputed" and r["disputed_with"]:
            others = ", ".join(f"[[{o}|{_title(rel, o, published)}]]" for o in r["disputed_with"])
            lines.append(f"> Another note in this wiki contradicts this one: {others}. Both are kept; read them together.")
        if r["status_reason"]:
            lines.append(f"> {r['status_reason']}")
        lines.append("> This page is kept for the record. Marks come from the wiki's nightly check, not from a person.")
        h1 = re.match(r"\A\s*# [^\n]*\n+", body)
        head, rest = (body[: h1.end()], body[h1.end():]) if h1 else ("\n", body)
        body = head + "\n".join(lines) + "\n\n" + rest
        tag = f"status/{r['status']}"
        if re.search(r"^tags:", fm, re.M):
            tags = fm_json(fm, "tags") or []
            tags = tags if isinstance(tags, list) else [tags]
            fm = re.sub(r"^tags:.*$", "tags: " + json.dumps(sorted(set(tags) | {tag})), fm, flags=re.M)
        else:
            fm = fm.rstrip() + "\ntags: " + json.dumps([tag])
    if r["incoming"]:
        out = ["", "## Referenced by", ""]
        for inc in sorted(r["incoming"], key=lambda x: (x["rel"], x["from"])):
            why = f": {inc['why'].strip()}" if inc["why"].strip() else ""
            out.append(f"- {REVERSE[inc['rel']]} [[{inc['from']}|{_title(rel, inc['from'], published)}]]{why}")
        body = body.rstrip("\n") + "\n" + "\n".join(out) + "\n"
    return f"---\n{fm}\n---\n{body}"


def render_index(text: str, wiki: Path) -> str:
    theme = json.loads(THEME.read_text()) if THEME.exists() else {}
    tagline = theme.get("tagline", "")
    counts = {k: len(list((wiki / k).glob("*.md"))) for k in FOLDERS}
    hero = [
        "---",
        'title: "Home"',
        "---",
        "",
        '<div class="kg-hero">',
        f'<p class="kg-tagline">{tagline}</p>',
        f'<p class="kg-stats">{counts["evergreen"]} evergreen notes · {counts["raw"]} archived sources · '
        f'{counts["MOCs"]} theme pages · grows every hour</p>',
        "</div>",
        "",
        "This wiki writes itself. Every hour an agent running Inkling 2 Mini on a local GB10 box reads a few "
        "random evergreen notes, asks what they leave open, searches the web, archives one article, and writes "
        "one new evergreen note that ties the article to what is already here.",
        "",
        "Start with a theme page, or open the graph to see how the notes connect.",
        "",
        "",
    ]
    _, body = split_frontmatter(text)
    body = re.sub(r"^# Index\s*\n", "", body).replace("## MOCs", "## Themes")
    return "\n".join(hero) + body


def scan_secrets(root: Path) -> list[str]:
    hits = []
    for p in root.rglob("*.md"):
        t = p.read_text(encoding="utf-8", errors="replace")
        for pat in SECRET_PATTERNS:
            if pat.search(t):
                hits.append(f"{p.relative_to(root)}: {pat.pattern}")
    return hits


def update_credits(wiki: Path) -> int:
    """Look up credits for raw sources that are not in site/credits.json yet, and save the cache."""
    cache = json.loads(CREDITS.read_text()) if CREDITS.exists() else {}
    before = len(cache)
    for p in sorted((wiki / "raw").glob("*.md")):
        if p.stem in cache:
            continue
        fm, body = split_frontmatter(p.read_text(encoding="utf-8"))
        credit_for(p.stem, fm, body, cache, True)  # same arguments as render_raw, so the cache entry matches
    CREDITS.write_text(json.dumps(dict(sorted(cache.items())), indent=1, ensure_ascii=False) + "\n")
    print(f"[render] credits: {len(cache) - before} new, {len(cache)} cached")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wiki", type=Path, default=REPO, help="notes root (default: this repo)")
    ap.add_argument("--no-llm", action="store_true", help="never call the model; use site/credits.json and heuristics")
    ap.add_argument("--out", type=Path, help="content folder to write (for Quartz)")
    ap.add_argument("--credits-only", action="store_true", help="only update site/credits.json, render nothing")
    args = ap.parse_args()
    wiki = args.wiki
    if args.credits_only:
        return update_credits(wiki)
    if not args.out:
        ap.error("--out is required (rendered pages are never committed)")
    published = {"Index"} | {p.stem for k in FOLDERS for p in (wiki / k).glob("*.md")}
    cache = json.loads(CREDITS.read_text()) if CREDITS.exists() else {}
    relations = load_relations(wiki)

    stage = args.out.parent / (args.out.name + ".staging")
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir(parents=True)
    (stage / "index.md").write_text(render_index((wiki / "Index.md").read_text(), wiki))
    for src, dst in FOLDERS.items():
        out = stage / dst
        out.mkdir()
        (out / "index.md").write_text(f"---\ntitle: {yq(dst)}\n---\n\n{FOLDER_BLURBS[dst]}\n")
        for p in sorted((wiki / src).glob("*.md")):
            text = p.read_text(encoding="utf-8")
            if src == "raw":
                text = render_raw(p.stem, text, published, cache, not args.no_llm)
                # Ingest already blanks key-like strings; keep this as a backstop.
                for pat in SECRET_PATTERNS:
                    text = pat.sub("[key-like string removed]", text)
                text = re.compile(r"(?i)(aws[^\n]{0,30}?secret[^\n]{0,20}?)([A-Za-z0-9/+]{40})(?![A-Za-z0-9/+])").sub(lambda m: m.group(1) + "[key-like string removed]", text)
            elif src == "source-notes":
                text = render_source_note(text, published)
            else:
                if src == "evergreen":
                    text = render_evergreen_relations(p.stem, text, relations, published)
                text = fix_links(text, published)
            if src != "raw":
                text = drop_leading_h1(text)
                text = ensure_created_frontmatter(text)
            (out / p.name).write_text(text, encoding="utf-8")

    # Entity pages: generated from knowledge-graph/entities/ on every render.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from entity_pages import write_entity_pages
    write_entity_pages(stage, wiki)

    hits = scan_secrets(stage)
    if hits:
        print("[render] possible secrets found, not rendering:\n  " + "\n  ".join(hits), file=sys.stderr)
        shutil.rmtree(stage)
        return 3
    shutil.rmtree(args.out, ignore_errors=True)
    stage.rename(args.out)
    if not args.no_llm:
        CREDITS.write_text(json.dumps(dict(sorted(cache.items())), indent=1, ensure_ascii=False) + "\n")
    print(f"[render] staged {sum(1 for _ in args.out.rglob('*.md'))} pages into {args.out}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
