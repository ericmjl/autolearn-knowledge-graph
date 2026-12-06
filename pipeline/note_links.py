#!/usr/bin/env python3
"""Link check and bare-reference resolver for wiki notes.

Eric's rule: every mention in a note's prose of a source or another note is a wikilink to that note's real file.
"According to the RAG-eval source, ..." must be "According to [[notes-on-...|the RAG-eval source]], ..." and
"(see: some claim)" must be "(see: [[some-claim-stem|some claim]])".

What this module does:
  * find_refs(body)          finds bare references in a note body (tier 1 = specific, tier 2 = plain "the source").
  * resolve(...)             maps a reference to one of the note's inputs (or, for "(see: ...)", to an evergreen title),
                             and returns None when the target is not certain. It never guesses.
  * link_body(body, inputs)  rewrites the resolvable tier-1 references as [[stem|same words]]; used by kg.py when an
                             evergreen is written, so new notes come out linked.
  * check                    command line: broken wikilink targets plus unresolved tier-1 references. Exit 1 on a problem.

Usage:
  python3 pipeline/note_links.py check [--base DIR] [--details]
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

BASE = Path(os.environ.get("KG_BASE") or Path(__file__).resolve().parent.parent)
ALLOW_FILE = "pipeline/note_links_allow.json"

NOUN = (r"(?:source notes?|sources?|notes?|evergreens?|articles?|papers?|stud(?:y|ies)|posts?|reports?|essays?|"
        r"guides?|write-ups?)")
NOUN1 = r"(?:source note|source|note|evergreen|article|paper|study|post|report|essay|guide|write-up)"
WORD = r"[\w'’\-/]+"
MODS = ("sampled", "existing", "other", "paired", "earlier", "first", "second", "older", "prior", "original",
        "companion", "related", "new")
# Words that can never be the topical name of a note ("the answer in the source" is not "the <name> source").
STOP = set("""a an the of and or in on for to with that which this these those it its is are was were be been by as at
from into than then but not no new same other first second one two three each every both all any some such own more
most also only just very still even about over under between against agent agents model models""".split())

R_NEW = re.compile(rf"\bthe new source(?: note)?\b", re.I)
R_MOD = re.compile(rf"\b(?:the|this|that)\s+(?:(?:{'|'.join(MODS)})\s+)+(?:{WORD}\s+){{0,3}}?{NOUN1}\b", re.I)
R_NAMED = re.compile(rf"\bthe\s+((?:{WORD}\s+){{1,3}}?){NOUN1}\b", re.I)
R_BARE = re.compile(rf"\b(?:the|this)\s+{NOUN1}\b", re.I)
R_PLURAL = re.compile(rf"\b(?:the\s+(?:two|three|four|{'|'.join(MODS)})\s+(?:{WORD}\s+)?|both\s+|the\s+)"
                      rf"(?:sources|notes|evergreens|papers|articles|studies|reports|posts)\b", re.I)
R_SEE = re.compile(r"\(see:\s*([^)\n]+?)\s*\)", re.I)
WIKI = re.compile(r"!?\[\[([^\]\n]+)\]\]")
MDLINK = re.compile(r"\[[^\]\n]*\]\([^)\n]*\)|`[^`\n]*`")
HEAD_STOP = re.compile(r"^## (?:Where it comes from|What this builds on|How it relates|Referenced by|Entities mentioned)\s*$",
                       re.M)
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)
SOURCE_KIND = ("source note", "source", "article", "paper", "study", "post", "report", "essay", "guide", "write-up")


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def stem_word(w):
    w = w.lower()
    for suf in ("ings", "ing", "ed", "es", "s"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def toks(s):
    return {stem_word(w) for w in re.findall(r"[a-z0-9]+", (s or "").lower()) if w not in STOP}


class Corpus:
    """Titles, kinds, and inputs of every note, read from disk."""

    def __init__(self, base=None):
        self.base = Path(base or BASE)
        self.notes = {}   # stem -> dict(kind, title, path, inputs, url, text)
        for kind, folder in (("evergreen", "evergreen"), ("source-note", "source-notes"), ("raw", "raw"),
                             ("moc", "MOCs")):
            for p in sorted((self.base / folder).glob("*.md")):
                text = p.read_text(encoding="utf-8")
                fm = parse_fm(text)
                title = fm.get("title") or p.stem
                if kind == "source-note":
                    title = re.sub(r"^Notes on:\s*", "", title)
                self.notes[p.stem] = {"kind": kind, "title": title, "path": p, "fm": fm, "text": text,
                                      "inputs": fm.get("inputs") or [], "url": fm.get("url") or ""}
        self.by_title = {}
        for s, n in self.notes.items():
            if n["kind"] in ("evergreen", "source-note"):
                self.by_title.setdefault(norm(n["title"]), []).append(s)
                if n["kind"] == "source-note":
                    self.by_title.setdefault(norm("Notes on: " + n["title"]), []).append(s)

    def exists(self, stem):
        return stem in self.notes or stem in ("Index",)


def parse_fm(text):
    m = FRONT.match(text)
    fm = {}
    if not m:
        return fm
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        v = v.strip()
        if not k or not v:
            continue
        try:
            fm[k.strip()] = json.loads(v)
        except Exception:
            fm[k.strip()] = v.strip('"')
    return fm


def body_span(text):
    """(start, end) of the prose region: after the frontmatter and the H1, before the link sections."""
    m = FRONT.match(text)
    start = m.end() if m else 0
    h = HEAD_STOP.search(text, start)
    end = h.start() if h else len(text)
    return start, end


def masked(text, start, end):
    """Copy of text where wikilinks, markdown links and code are blanked, so no reference matches inside them."""
    out = list(text)
    for pat in (WIKI, MDLINK):
        for m in pat.finditer(text):
            for i in range(m.start(), m.end()):
                out[i] = " "
    for i in range(0, start):
        out[i] = " "
    for i in range(end, len(text)):
        out[i] = " "
    # Headings are not prose.
    for m in re.finditer(r"^#{1,6} .*$", text, re.M):
        for i in range(m.start(), m.end()):
            out[i] = " "
    return "".join(out)


def find_refs(text):
    """Bare references in a note's prose. Each: dict(tier, kind, start, end, text, name, mods, noun)."""
    start, end = body_span(text)
    m_text = masked_for_see(text, start, end)
    refs = []
    for m in R_SEE.finditer(m_text):
        if "[[" in m.group(1):
            continue  # already linked
        e = m.end(1)
        while e > m.start(1) and m_text[e - 1] in ".;,:":
            e -= 1  # the sentence's own punctuation stays outside the link
        refs.append({"tier": 1, "kind": "see", "start": m.start(1), "end": e, "text": m_text[m.start(1):e],
                     "name": m_text[m.start(1):e]})
    t = masked(text, start, end)
    spans = []
    for m in R_NEW.finditer(t):
        spans.append(("new", m, None))
    for m in R_MOD.finditer(t):
        spans.append(("mod", m, None))
    for m in R_NAMED.finditer(t):
        words = [w for w in re.split(r"\s+", m.group(1).strip())]
        if any(w.lower() in STOP for w in words) or any(w.lower() in MODS for w in words):
            continue
        spans.append(("named", m, m.group(1).strip()))
    for m in R_PLURAL.finditer(t):
        spans.append(("plural", m, None))
    for m in R_BARE.finditer(t):
        spans.append(("bare", m, None))
    # Longest match wins when spans overlap.
    pri = {"new": 0, "mod": 1, "named": 2, "plural": 3, "bare": 4}
    spans.sort(key=lambda s: (s[1].start(), -(s[1].end() - s[1].start()), pri[s[0]]))
    taken = []
    for kind, m, name in spans:
        a, b = m.start(), m.end()
        if any(not (b <= x or a >= y) for x, y in taken):
            continue
        taken.append((a, b))
        phrase = m.group(0)
        noun = re.search(NOUN1 + r"$", phrase, re.I)
        noun = noun.group(0).lower() if noun else ""
        mods = [w.lower() for w in re.findall(r"[\w'’\-]+", phrase) if w.lower() in MODS]
        refs.append({"tier": 2 if kind == "bare" else 1, "kind": kind, "start": a, "end": b, "text": phrase,
                     "name": name, "mods": mods, "noun": noun})
    refs.sort(key=lambda r: r["start"])
    return refs


def masked_for_see(text, start, end):
    """Like masked() but keeps '(see: ...)' groups whole, unless they already hold a wikilink."""
    out = list(text)
    for i in range(0, start):
        out[i] = " "
    for i in range(end, len(text)):
        out[i] = " "
    s = "".join(out)
    return s


PROSE_LINK = re.compile(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]")


def flatten_prose_links(body):
    """Replace [[stem|words]] with words in an evergreen's prose, above its 'Where it comes from' section.

    The pipeline links every mention of a source or note in the prose. Those links are for readers. Entity extraction,
    embeddings and the note_sha hash read the notes through kgindex/corpus.py, which calls this, so they see the plain
    words and linking a mention never counts as changing the note (no new extraction)."""
    parts = re.split(r"(?m)^(?=## Where it comes from\s*$)", body, maxsplit=1)
    parts[0] = PROSE_LINK.sub(r"\1", parts[0])
    return "".join(parts)


def input_cands(corpus, inputs):
    c = []
    for st in inputs:
        n = corpus.notes.get(st)
        if not n or n["kind"] not in ("evergreen", "source-note"):
            continue
        hay = " ".join([n["title"], st.replace("-", " "), n.get("url", "")])
        if n["kind"] == "source-note":
            raw = corpus.notes.get(n["fm"].get("raw", ""))
            if raw:
                hay += " " + raw["title"]
            hay += " " + re.sub(r"https?://(www\.)?", "", n.get("url", "")).split("/")[0].replace(".", " ")
        c.append({"stem": st, "kind": "S" if n["kind"] == "source-note" else "E", "title": n["title"], "tokens": toks(hay)})
    return c


def pool_for(ref, cands):
    noun, mods = ref.get("noun", ""), ref.get("mods", [])
    if noun in SOURCE_KIND:
        return [c for c in cands if c["kind"] == "S"]
    if noun == "evergreen":
        return [c for c in cands if c["kind"] == "E"]
    if noun == "note":
        if "new" in mods and not any(m in mods for m in ("sampled", "existing", "other", "earlier", "paired", "prior", "older")):
            return [c for c in cands if c["kind"] == "S"]
        if any(m in mods for m in ("sampled", "existing", "other", "earlier", "paired", "prior", "older")):
            return [c for c in cands if c["kind"] == "E"]
        return list(cands)
    return list(cands)


def name_tokens(ref):
    """Topical words in the reference, e.g. 'the sampled harness-evolution note' -> {'harness', 'evolution'}."""
    phrase = ref["text"]
    phrase = re.sub(r"^(?:the|this|that)\s+", "", phrase, flags=re.I)
    phrase = re.sub(rf"\s*{NOUN1}$", "", phrase, flags=re.I)
    words = [w for w in re.findall(r"[\w'’]+", phrase.replace("-", " ")) if w.lower() not in MODS and w.lower() not in STOP]
    return {stem_word(w) for w in words}


def match_title(text, corpus, self_stem=None, inputs=()):
    """Find the evergreen or source note that a '(see: <claim>)' phrase names. Returns (stem, how) or (None, reason).
    Accepts an exact title, the same words in another order, a unique title that starts with the phrase, or a title that
    is at least 88% the same text and clearly closer than the runner-up. A near match must be one of the note's inputs
    unless it is almost identical (95%)."""
    import difflib
    key = norm(text)
    hits = [s for s in corpus.by_title.get(key, []) if s != self_stem]
    if len(hits) == 1:
        return hits[0], "title"
    if len(hits) > 1:
        return None, "several titles"
    pool = [(s, norm(n["title"])) for s, n in corpus.notes.items() if n["kind"] == "evergreen" and s != self_stem]
    if not pool:
        return None, "no titles"
    scored = sorted(((difflib.SequenceMatcher(None, key, t).ratio(), s, t) for s, t in pool), reverse=True)
    r1, s1, t1 = scored[0]
    r2 = scored[1][0] if len(scored) > 1 else 0.0
    prefix = [s for s, t in pool if t.startswith(key)] if len(key) > 20 else []
    same_words = sorted(key.split()) == sorted(t1.split())
    ok = (r1 >= 0.88 and r1 - r2 >= 0.2) or prefix == [s1] or same_words
    if ok and (s1 in inputs or r1 >= 0.95 or same_words):
        return s1, f"near title {r1:.2f}"
    return None, f"no title matches ({r1:.2f} to '{corpus.notes[s1]['title'][:50]}')"


def resolve(ref, cands, corpus=None, self_stem=None, inputs=()):
    """Return (stem, how) or (None, reason). Deterministic only."""
    if ref["kind"] == "see":
        if corpus is None:
            return None, "no corpus"
        return match_title(ref["name"], corpus, self_stem, inputs)
    if ref["kind"] == "plural":
        return None, "plural"
    pool = pool_for(ref, cands)
    if not pool:
        return None, "no candidate of that kind among the inputs"
    nt = name_tokens(ref)
    if nt:
        pool = [c for c in pool if nt <= c["tokens"]]
        if len(pool) == 1:
            return pool[0]["stem"], "name"
        return None, "name matches none" if not pool else "name matches several"
    if len(pool) == 1:
        return pool[0]["stem"], "only candidate"
    return None, "several candidates"


def link_text(stem, display):
    display = display.replace("|", "/").replace("]", ")")
    return f"[[{stem}|{display}]]"


def apply_links(text, edits):
    """edits: list of (start, end, stem). Replace right to left, display text = the original words."""
    for a, b, stem in sorted(edits, reverse=True):
        text = text[:a] + link_text(stem, text[a:b]) + text[b:]
    return text


def link_body(body, inputs, corpus, self_stem=None):
    """Link every resolvable tier-1 reference in a new evergreen body.
    Returns (new_body, unresolved) where unresolved lists tier-1 phrases that stay bare."""
    cands = input_cands(corpus, inputs)
    refs = [r for r in find_refs(f"---\n---\n{body}\n") if r["tier"] == 1]
    off = len("---\n---\n")
    edits, left = [], []
    for r in refs:
        stem, how = resolve(r, cands, corpus, self_stem, inputs)
        if r["kind"] == "plural":
            continue
        if stem:
            edits.append((r["start"] - off, r["end"] - off, stem))
        else:
            left.append(r["text"])
    for m in WIKI.finditer(body):
        tgt = m.group(1).split("|")[0].split("#")[0].strip()
        if tgt and not tgt.startswith(("Entities/", "http")) and not corpus.exists(tgt):
            left.append(f"[[{tgt}]] (no note has that name)")
    return apply_links(body, edits), left


# ---------------------------------------------------------------- check
def load_allow(base):
    p = Path(base) / ALLOW_FILE
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {}


def check(base=None, details=False):
    corpus = Corpus(base)
    allow = load_allow(corpus.base)
    broken, bare, soft = [], [], 0
    for stem, n in corpus.notes.items():
        if n["kind"] == "raw":
            continue
        for m in WIKI.finditer(n["text"]):
            tgt = m.group(1).split("|")[0].split("#")[0].strip()
            if m.group(0).startswith("!") or tgt.startswith("Entities/") or tgt.startswith("http"):
                continue
            if tgt and not corpus.exists(tgt) and not (corpus.base / (tgt + ".md")).exists():
                broken.append((stem, tgt))
        if n["kind"] == "evergreen":
            ok = {norm(x) for x in allow.get(stem, [])}
            for r in find_refs(n["text"]):
                if r["tier"] == 2 or r["kind"] == "plural":
                    soft += 1
                    continue
                if norm(r["text"]) in ok:
                    continue
                bare.append((stem, r["text"]))
    return broken, bare, soft


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["check"])
    ap.add_argument("--base")
    ap.add_argument("--details", action="store_true")
    a = ap.parse_args()
    broken, bare, soft = check(a.base, a.details)
    print(json.dumps({"broken_wikilinks": len(broken), "bare_references": len(bare), "advisory_bare_mentions": soft}))
    for s, t in broken[:200]:
        print(f"BROKEN  {s}: [[{t}]] has no file")
    for s, t in bare[:400]:
        print(f"BARE    {s}: \"{t}\" is not a wikilink. Write [[stem|{t}]] with the stem of the note it means.")
    sys.exit(1 if broken or bare else 0)


if __name__ == "__main__":
    main()
