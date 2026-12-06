"""Typed links and lint-owned status keys: validation, rendering, and --update preservation.

Runs against a throwaway KG_BASE fixture; never touches the real wiki.
"""
import importlib
import json
import os
import sys
import types

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BODY = "This is a fixture body that is long enough to pass the length check. " * 6


@pytest.fixture()
def kg(tmp_path, monkeypatch):
    base = tmp_path / "wiki"
    for d in ("evergreen", "source-notes", "raw", "MOCs", "knowledge-graph/data"):
        (base / d).mkdir(parents=True)
    monkeypatch.setenv("KG_BASE", str(base))
    monkeypatch.setenv("KG_CACHE", str(tmp_path / "cache"))
    sys.path.insert(0, HERE)
    for m in ("kg_lib", "kg"):
        sys.modules.pop(m, None)
    import kg_lib
    import kg
    for st in ("notes-on-a", "notes-on-b"):
        kg_lib.write_text(str(base / "source-notes" / f"{st}.md"), kg_lib.fm_block(
            {"type": "source-note", "title": st.upper(), "url": f"https://example.com/{st}"}) + "\n# x\n")
    for st in ("old-claim", "other-claim"):
        kg_lib.write_text(str(base / "evergreen" / f"{st}.md"), kg_lib.render_evergreen(
            st.replace("-", " ").title(), BODY, ["notes-on-a", "notes-on-b"], {}, []))
    monkeypatch.setattr(kg, "load_run", lambda: {"questions": ["Does the fixture work?"]})
    monkeypatch.setattr(kg, "theme_for", lambda text, themes=None: [])
    monkeypatch.setattr(kg, "similar_evergreens", lambda *a, **k: [])
    return kg


def _write(kg, tmp_path, spec, update=None):
    p = tmp_path / "spec.json"
    p.write_text(json.dumps(spec))
    kg.cmd_write_evergreen(types.SimpleNamespace(spec=str(p), update=update))


def test_validate_links(kg):
    good = {"to": "old-claim", "rel": "extends", "why": "Adds the condition under which the old claim holds."}
    clean, probs = kg.validate_links([good], self_stem="new")
    assert clean == [good] and probs == []
    bad = [{"to": "old-claim", "rel": "refutes", "why": good["why"]},
           {"to": "missing-note", "rel": "extends", "why": good["why"]},
           {"to": "new", "rel": "extends", "why": good["why"]},
           {"to": "old-claim", "rel": "supports", "why": "too short"}]
    clean, probs = kg.validate_links(bad, self_stem="new")
    assert clean == [] and len(probs) == 4


def test_links_render_and_survive_update_with_status(kg, tmp_path):
    import kg_lib
    link = {"to": "old-claim", "rel": "contradicts", "why": "Reports the opposite effect on the same benchmark."}
    _write(kg, tmp_path, {"title": "New claim about fixtures", "body": BODY, "inputs": ["notes-on-a", "old-claim"],
                          "answers": 0, "links": [link]})
    p = os.path.join(kg_lib.EVG_DIR, "new-claim-about-fixtures.md")
    fm, body = kg_lib.read_md(p)
    assert fm["links"] == [link] and "## How it relates" in body
    # The nightly lint (not the agent) sets status keys; an --update by the agent must keep them and the links.
    fm.update({"status": "disputed", "disputed_with": ["old-claim"], "status_reason": "fixture"})
    kg_lib.write_text(p, kg_lib.fm_block(fm) + "\n" + body)
    _write(kg, tmp_path, {"title": "New claim about fixtures", "body": BODY + " More.", "inputs": ["notes-on-b"],
                          "answers": 0}, update="new-claim-about-fixtures")
    fm2, _ = kg_lib.read_md(p)
    assert fm2["links"] == [link]
    assert fm2["status"] == "disputed" and fm2["disputed_with"] == ["old-claim"]


def test_write_evergreen_links_named_references_and_refuses_unresolved_ones(kg, tmp_path):
    import kg_lib
    body = BODY + " According to the new source, a thing holds. The sampled note says more (see: Old Claim)."
    _write(kg, tmp_path, {"title": "Linked claim about fixtures", "body": body, "inputs": ["notes-on-a", "old-claim"],
                          "answers": 0})
    _, text = kg_lib.read_md(os.path.join(kg_lib.EVG_DIR, "linked-claim-about-fixtures.md"))
    assert "According to [[notes-on-a|the new source]]" in text
    assert "[[old-claim|The sampled note]] says more (see: [[old-claim|Old Claim]])" in text
    with pytest.raises(SystemExit):
        _write(kg, tmp_path, {"title": "Unlinked claim about fixtures", "body": BODY + " The vendor paper disagrees.",
                              "inputs": ["notes-on-a", "old-claim"], "answers": 0})
    assert not os.path.exists(os.path.join(kg_lib.EVG_DIR, "unlinked-claim-about-fixtures.md"))
