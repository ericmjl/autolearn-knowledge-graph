"""Bare-reference detection, linking and the link check, against a throwaway wiki fixture."""
import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import note_links as L  # noqa: E402


def note(path, kind, title, extra="", body=""):
    fm = {"type": kind, "title": title}
    lines = ["---"] + [f"{k}: {json.dumps(v)}" for k, v in fm.items()] + [extra, "---", "", f"# {title}", "", body, ""]
    path.write_text("\n".join(lines), encoding="utf-8")


@pytest.fixture()
def wiki(tmp_path):
    for d in ("evergreen", "source-notes", "raw", "MOCs"):
        (tmp_path / d).mkdir()
    note(tmp_path / "raw" / "rag-eval.md", "raw", "Monitoring RAG Quality in Production")
    note(tmp_path / "source-notes" / "notes-on-rag-eval.md", "source-note", "Notes on: Monitoring RAG Quality in Production",
         'raw: "rag-eval"\nurl: "https://what-is-rag.net/x"', "## What it says\n\nOffline evaluation misses drift.\n")
    note(tmp_path / "evergreen" / "a-frozen-canary-settles-drift-in-minutes.md", "evergreen",
         "A frozen canary settles drift in minutes", 'inputs: ["notes-on-rag-eval", "notes-on-rag-eval"]',
         "A canary separates two kinds of drift.")
    return tmp_path


INPUTS = ["notes-on-rag-eval", "a-frozen-canary-settles-drift-in-minutes"]


def link(wiki, body):
    return L.link_body(body, INPUTS, L.Corpus(wiki), self_stem="new-note")


def test_named_source_becomes_a_link_with_the_same_words(wiki):
    out, left = link(wiki, "According to the RAG-eval source, offline evaluation misses drift.")
    assert out == "According to [[notes-on-rag-eval|the RAG-eval source]], offline evaluation misses drift."
    assert left == []


def test_sampled_note_and_new_source_resolve_to_the_right_kind(wiki):
    out, left = link(wiki, "The sampled note holds the canary. The new source adds the shape signals.")
    assert "[[a-frozen-canary-settles-drift-in-minutes|The sampled note]]" in out
    assert "[[notes-on-rag-eval|The new source]]" in out
    assert left == []


def test_see_reference_links_to_the_exact_title(wiki):
    out, left = link(wiki, "It stays honest (see: a frozen canary settles drift in minutes).")
    assert out == "It stays honest (see: [[a-frozen-canary-settles-drift-in-minutes|a frozen canary settles drift in minutes]])."
    assert left == []


def test_unknown_references_are_returned_not_guessed(wiki):
    out, left = link(wiki, "The vendor report disagrees (see: something nobody wrote).")
    assert out == "The vendor report disagrees (see: something nobody wrote)."
    assert sorted(left) == ["The vendor report", "something nobody wrote"]


def test_existing_links_are_left_alone_and_broken_ones_are_reported(wiki):
    body = "According to [[notes-on-rag-eval|the RAG-eval source]], x. See also [[no-such-note|the new source]]."
    out, left = link(wiki, body)
    assert out == body
    assert left == ["[[no-such-note]] (no note has that name)"]


def test_generic_words_are_not_references(wiki):
    refs = L.find_refs("---\n---\nThe agent did not author the answer. A note-taking tool is not in scope.\n")
    assert [r for r in refs if r["tier"] == 1] == []


def test_check_flags_bare_references_and_broken_links_and_honours_the_allow_file(wiki):
    ev = wiki / "evergreen" / "n.md"
    note(ev, "evergreen", "N", 'inputs: ["notes-on-rag-eval", "a-frozen-canary-settles-drift-in-minutes"]',
         "According to the RAG-eval source, x. Also [[missing-note]].\n\n## Where it comes from\n\n- [[notes-on-rag-eval]]\n")
    broken, bare, _ = L.check(wiki)
    assert ("n", "missing-note") in broken
    assert ("n", "the RAG-eval source") in bare
    (wiki / "pipeline").mkdir()
    (wiki / "pipeline" / "note_links_allow.json").write_text(json.dumps({"n": ["the RAG-eval source"]}))
    _, bare, _ = L.check(wiki)
    assert bare == []


def test_flattening_the_prose_links_gives_back_the_original_text(wiki):
    plain = "According to the RAG-eval source, x (see: a frozen canary settles drift in minutes).\n\n"
    tail = "## Where it comes from\n\n- [[notes-on-rag-eval|Monitoring RAG]]\n"
    linked, _ = link(wiki, plain)
    assert linked != plain
    assert L.flatten_prose_links(linked + tail) == plain + tail


def test_linked_see_references_are_not_flagged_again(wiki):
    body = "x (see: [[a-frozen-canary-settles-drift-in-minutes|a frozen canary settles drift in minutes]])."
    assert [r for r in L.find_refs(f"---\n---\n{body}\n") if r["tier"] == 1] == []
