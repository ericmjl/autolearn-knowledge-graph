"""Label the near-duplicate evergreen pairs with Inkling (pre-labels; spot-checked by hand)."""
import json
import concurrent.futures as cf
import urllib.request

from .corpus import load_notes, evergreen_text
from .inkling import chat_json

SCHEMA = {"type": "object", "properties": {
    "label": {"type": "string", "enum": ["duplicate", "related", "different"]},
    "reason": {"type": "string"}}, "required": ["label", "reason"]}

PROMPT = """Two notes from a wiki about building LLM agents. Decide how their CORE CLAIMS relate.
- "duplicate": they make the same core claim; one could be folded into the other without losing an idea.
- "related": same topic, but each makes a claim the other does not.
- "different": different topics or claims.
Answer with JSON only.

NOTE A: {a}

NOTE B: {b}"""


def pairs_from_legacy_cache(threshold=0.88):
    import os, itertools
    from .config import CACHE
    c = json.load(open(os.path.join(CACHE, "evergreen_embeddings_fastembed.json")))
    notes = load_notes()
    ks = [k for k in c if k in notes]
    out = []
    for a, b in itertools.combinations(ks, 2):
        s = sum(x * y for x, y in zip(c[a]["b"], c[b]["b"]))
        if s >= threshold:
            out.append((a, b, round(s, 4)))
    return sorted(out, key=lambda t: -t[2])


def label_pairs(out_path, threshold=0.88, workers=4):
    notes = load_notes()
    pairs = pairs_from_legacy_cache(threshold)
    def one(p):
        a, b, s = p
        ta = evergreen_text(notes[a][1], notes[a][2])[:1800]
        tb = evergreen_text(notes[b][1], notes[b][2])[:1800]
        r = chat_json(PROMPT.format(a=ta, b=tb), SCHEMA)
        return {"a": a, "b": b, "legacy_cosine": s, "label": r.get("label"), "reason": r.get("reason"), "by": "inkling-2-mini"}
    with cf.ThreadPoolExecutor(workers) as ex:
        rows = list(ex.map(one, pairs))
    with open(out_path, "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return rows
