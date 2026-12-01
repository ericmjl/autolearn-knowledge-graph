#!/usr/bin/env python3
"""Verify a Quartz build of the autolearn knowledge wiki.

Checks the landing page, graph/search/explorer/backlinks UI, that raw-source
pages carry their credit block, that nothing outside the allowlist leaked,
and that the content index (search + graph) has nodes and edges.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path


def main(public: Path) -> int:
    fails: list[str] = []
    index = public / "index.html"
    if not index.is_file():
        fails.append("missing index.html")
    else:
        html = index.read_text(errors="replace")
        for needle in ("kg-hero", "graph-container", "global-graph-container", "search", "explorer"):
            if needle not in html:
                fails.append(f"index.html lacks {needle}")
    raw_pages = list((public / "Raw-Sources").glob("*.html"))
    raw_pages = [p for p in raw_pages if p.name != "index.html"]
    if not raw_pages:
        fails.append("no raw source pages")
    for p in raw_pages:
        t = p.read_text(errors="replace")
        if "Original source" not in t or "Author(s)" not in t:
            fails.append(f"{p.name} lacks credit block")
        if "<script" in t.split("<article", 1)[-1].split("</article>", 1)[0]:
            fails.append(f"{p.name} has a script inside the article")
    ev = [p for p in (public / "Evergreen-Notes").glob("*.html") if p.name != "index.html"]
    if not ev:
        fails.append("no evergreen pages")
    elif "backlinks" not in ev[0].read_text(errors="replace").lower():
        fails.append("evergreen page lacks backlinks")
    for bad in ("archive", ".kg-tmp", "pipeline", "webapp", ".venv"):
        if (public / bad).exists():
            fails.append(f"{bad} leaked into the site")
    # Status marks: every marked evergreen shows its callout, and typed-link targets resolve.
    content = public.parent / "content" / "Evergreen Notes"
    marked = 0
    if content.is_dir():
        import re as _re
        names = {p.stem for p in content.glob("*.md")}
        for md in content.glob("*.md"):
            t = md.read_text(errors="replace")
            m = _re.search(r'^status:\s*"([a-z-]+)"', t, _re.M)
            if m and m.group(1) != "current":
                marked += 1
                page = public / "Evergreen-Notes" / (md.stem + ".html")
                html = page.read_text(errors="replace") if page.exists() else ""
                if "callout" not in html:
                    fails.append(f"{md.stem} is marked {m.group(1)} but its page has no callout")
            for sect in ("## How it relates", "## Referenced by"):
                if sect in t:
                    block = t.split(sect, 1)[1].split("\n## ", 1)[0]
                    for target in _re.findall(r"\[\[([^\]|#]+)", block):
                        if target not in names and not target.startswith("notes-on-"):
                            fails.append(f"{md.stem}: typed link to missing note {target}")
    print(f"status-marked evergreens: {marked}")
    ci = json.loads((public / "static" / "contentIndex.json").read_text())
    nodes = len(ci)
    edges = sum(len(r.get("links", [])) for r in ci.values() if isinstance(r, dict))
    print(f"pages: {nodes}, raw: {len(raw_pages)}, evergreen: {len(ev)}, graph edges: {edges}")
    if nodes < 50 or edges < 50:
        fails.append("graph too small")
    for f in fails:
        print("FAIL:", f, file=sys.stderr)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
