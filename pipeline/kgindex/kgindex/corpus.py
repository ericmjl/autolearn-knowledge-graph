"""Turn the note folders into retrieval documents."""
import re
from dataclasses import dataclass

from . import config  # noqa: F401  (sets sys.path for kg_lib)
import kg_lib as K
from note_links import flatten_prose_links  # linked mentions read as plain words here (see note_links.py)


@dataclass(frozen=True)
class Doc:
    id: str          # note stem, or "<source-note stem>#c<N>" for one claim
    note: str        # the note this doc belongs to (stem)
    kind: str        # "evergreen" | "source-note" | "claim"  (also the LanceDB partition)
    title: str
    text: str


CLAIM = re.compile(r"^- \*\*(.+?)\*\*\s*(.*)$")


def _section(body, name):
    m = re.search(rf"^## {re.escape(name)}\s*\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    return m.group(1).strip() if m else ""


def evergreen_text(fm, body):
    prose = K.evergreen_body(body).split("\n## How it relates")[0].strip()
    return f"{fm.get('title', '')}\n\n{prose}"


def load_notes():
    """Return {stem: (kind, frontmatter, body)} for evergreens and source notes."""
    out = {}
    for p in K.list_md(K.EVG_DIR):
        fm, body = K.read_md(p)
        out[K.stem(p)] = ("evergreen", fm, flatten_prose_links(body))
    for p in K.list_md(K.SRC_DIR):
        fm, body = K.read_md(p)
        out[K.stem(p)] = ("source-note", fm, body)
    return out


def build_docs(notes=None, exclude=()):
    notes = notes if notes is not None else load_notes()
    docs = []
    for st, (kind, fm, body) in sorted(notes.items()):
        if st in exclude:
            continue
        if kind == "evergreen":
            docs.append(Doc(st, st, "evergreen", fm.get("title", st), evergreen_text(fm, body)))
            continue
        title = str(fm.get("title", st)).replace("Notes on: ", "")
        summary = _section(body, "What it says")
        docs.append(Doc(st, st, "source-note", title, f"{title}\n\n{summary}".strip()))
        n = 0
        for line in _section(body, "Claims drawn from this source").splitlines():
            m = CLAIM.match(line.strip())
            if m:
                n += 1
                docs.append(Doc(f"{st}#c{n}", st, "claim", title, f"{m.group(1)} {m.group(2)}".strip()))
    return docs
