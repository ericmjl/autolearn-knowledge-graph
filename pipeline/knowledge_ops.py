import json
import os
import datetime
import hashlib

BASE = os.environ.get("KG_BASE", os.path.expanduser("~/autolearn-knowledge-graph"))
GRAPH_FILE = f"{BASE}/knowledge-graph/data/graph.json"
WIKI_DIR = f"{BASE}/wiki"
RAW_DIR = f"{BASE}/raw"
QUESTIONS_FILE = f"{BASE}/questions.jsonl"


def read_graph():
    try:
        with open(GRAPH_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"nodes": [], "edges": []}


def save_graph(data):
    os.makedirs(os.path.dirname(GRAPH_FILE), exist_ok=True)
    tmp = GRAPH_FILE + ".tmp"
    with open(tmp, "w") as f:
        json.dump(data, f, indent=2, default=str)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, GRAPH_FILE)


def find_node(gdata, node_type, match_id=None, match_label=None):
    if match_id:
        return next((n for n in gdata["nodes"] if n.get("id") == match_id and n.get("type") == node_type), None)
    if match_label:
        slug = _slugify(match_label)
        return next((n for n in gdata["nodes"] if n.get("id") == slug and n.get("type") == node_type), None)
    return None


def add_node(gdata, ntype, label, props=None, id_override=None):
    slug = id_override if id_override else _slugify(label)
    existing = find_node(gdata, ntype, match_id=slug)
    if existing:
        return existing
    now = datetime.datetime.utcnow().isoformat() + "Z"
    node = {
        "id": slug,
        "type": ntype,
        "label": label,
        "created_at": now,
        **(props or {})
    }
    gdata["nodes"].append(node)
    return node


def add_edge(gdata, etype, source_id, target_id, props=None):
    for e in gdata["edges"]:
        if (
            e.get("type") == etype
            and set({e.get("source"), e.get("target")}) == set({source_id, target_id})
        ):
            if "confidence" in e and props:
                e["confidence"] = min(1.0, e.get("confidence", 0.5) + 0.1)
            return e
    edge = {
        "type": etype,
        "source": source_id,
        "target": target_id,
        **(props or {})
    }
    gdata["edges"].append(edge)
    return edge


def get_neighbor_edges(gdata, node_id):
    relevant = []
    for e in gdata["edges"]:
        if e.get("source") == node_id or e.get("target") == node_id:
            relevant.append(e)
    return relevant


def get_concept_ids(gdata):
    return [n["id"] for n in gdata["nodes"] if n.get("type") == "Concept"]


def save_raw_article(url, title, content_hash, fetched_at=None):
    os.makedirs(RAW_DIR, exist_ok=True)
    slug = _slugify(title) + "_" + url.split(".")[-2].split("/")[-1]
    fname = f"{slug}.json"
    existing = {}
    if os.path.exists(os.path.join(RAW_DIR, fname)):
        with open(os.path.join(RAW_DIR, fname)) as f:
            existing = json.load(f)
    entry = {
        "id": slug,
        "url": url,
        "title": title,
        "hash_sha256": content_hash,
        "fetched_at": fetched_at or datetime.datetime.utcnow().isoformat() + "Z",
        "domain": urlparse(url).hostname if False else _extract_domain(url)
    }
    with open(os.path.join(RAW_DIR, fname), "w") as f:
        json.dump(entry, f, indent=2)
    return entry


def save_wiki_note(slug, title, body, provenance_urls):
    os.makedirs(WIKI_DIR, exist_ok=True)
    now = datetime.datetime.utcnow().isoformat() + "Z"
    header_lines = [
        "---",
        "title: " + title,
        f"created_at: {now}",
        f"updated_at: {now}",
        f"provenance_urls: {json.dumps(provenance_urls)}",
        "refutation_status: untested",
        "---"
    ]
    content = "\n".join(header_lines) + "\n\n" + body
    path = os.path.join(WIKI_DIR, slug + ".md")
    existing_body = ""
    existing_meta = {}
    if os.path.exists(path):
        with open(path) as f:
            full = f.read()
        parts = full.split("---", 2)
        if len(parts) == 3:
            existing_body = parts[2].strip() if len(parts) > 2 else ""

    with open(path, "w") as f:
        f.write(content)
    return {"slug": slug, "path": path}


def save_question_entry(entry):
    with open(QUESTIONS_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")


def get_queued_questions():
    if not os.path.exists(QUESTIONS_FILE):
        return []
    out = []
    with open(QUESTIONS_FILE) as f:
        for line in f:
            try:
                e = json.loads(line.strip())
                if e.get("status") == "queued":
                    out.append(e)
            except:
                continue
    return out


def mark_question_answered(qid, note_id):
    entries = []
    with open(QUESTIONS_FILE) as f:
        for line in f:
            if line.strip():
                entries.append(json.loads(line))
    updated = False
    for e in entries:
        if e["id"] == qid and e.get("status") == "queued":
            e["status"] = "answered"
            e["answer_note_id"] = note_id
            updated = True
            break
    if updated:
        with open(QUESTIONS_FILE, "w") as f:
            for e in entries:
                f.write(json.dumps(e) + "\n")


def _slugify(text):
    import re
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def _extract_domain(url):
    return url.split("//")[1].split("/")[0].split(":")[0] if "//" in url else ""


def _parse_frontmatter(s):
    d = {}
    for line in s.split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            d[k.strip()] = v.strip()
    return d
