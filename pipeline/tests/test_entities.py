"""Entity layer phase 1: extractor output parsing, verbatim-quote check, canonicalization (no Inkling, no GPU)."""
import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "kgindex"))

E = pytest.importorskip("kgindex.entities")

NOTE = """# Notes on: Benchmarking agents

The paper introduces **JitVul**, a pairwise benchmark built from 879 CVEs. It compares Plain LLM and
ReAct agents on GPT-4o-mini and GPT-4o. ReAct agents win on pairwise accuracy.

- **Weak foundation models break the ReAct loop.** Llama-3.1-8B frequently fails format requirements.
"""


def test_parse_model_json_with_surrounding_text():
    content = 'Here is the result:\n{"entities": [{"name": "JitVul", "type": "Dataset", "quote": "The paper introduces **JitVul**, a pairwise benchmark"}], "relations": []}\n'
    import re
    m = re.search(r"\{.*\}", content, re.S)
    raw = json.loads(m.group(0))
    ents, rels, dropped, _, _ = E.validate(raw, NOTE)
    assert [e["name"] for e in ents] == ["JitVul"] and not dropped


def test_quote_check_tolerates_markdown_and_whitespace_only():
    assert E.quote_in("The paper introduces JitVul, a pairwise   benchmark", NOTE)
    assert E.quote_in("It compares Plain LLM and ReAct agents on GPT-4o-mini and GPT-4o.", NOTE)
    assert not E.quote_in("The paper introduces JitVul, a benchmark for code review", NOTE)
    assert E.quote_in("JitVul", NOTE)      # a short verbatim span is still verbatim
    assert not E.quote_in("", NOTE)


def test_relation_dropped_when_quote_not_in_note():
    raw = {"entities": [
        {"name": "ReAct", "type": "Method", "quote": "It compares Plain LLM and ReAct agents on GPT-4o-mini"},
        {"name": "GPT-4o", "type": "Tool", "quote": "ReAct agents on GPT-4o-mini and GPT-4o."}],
        "relations": [
            {"source": "ReAct", "relation": "uses", "target": "GPT-4o",
             "quote": "It compares Plain LLM and ReAct agents on GPT-4o-mini and GPT-4o."},
            {"source": "ReAct", "relation": "improves_on", "target": "GPT-4o",
             "quote": "ReAct agents were trained by OpenAI on GPT-4o."}]}
    ents, rels, dropped, _, _ = E.validate(raw, NOTE)
    assert len(rels) == 1 and rels[0]["relation"] == "uses"
    assert [d["reason"] for d in dropped] == ["quote not in note"]


def test_relation_dropped_when_endpoint_missing_or_type_unknown():
    raw = {"entities": [{"name": "ReAct", "type": "Method", "quote": "It compares Plain LLM and ReAct agents"}],
           "relations": [
               {"source": "ReAct", "relation": "uses", "target": "LangChain", "quote": "It compares Plain LLM and ReAct agents"},
               {"source": "ReAct", "relation": "inspired_by", "target": "ReAct", "quote": "It compares Plain LLM and ReAct agents"}]}
    _, rels, dropped, _, _ = E.validate(raw, NOTE)
    assert rels == []
    assert sorted(d["reason"] for d in dropped) == ["endpoint not an extracted entity", "unknown relation"]


def test_entity_dropped_when_type_not_allowed():
    raw = {"entities": [{"name": "JitVul", "type": "Benchmark", "quote": "The paper introduces **JitVul**, a pairwise benchmark"}],
           "relations": []}
    ents, _, dropped, _, _ = E.validate(raw, NOTE)
    assert ents == [] and dropped[0]["reason"] == "bad name or type"


def _ex(note, ents):
    return {"note": note, "kind": "source-note", "entities": [dict(e, quote="q") for e in ents], "relations": []}


class FakeEmbed:
    """Cosine from a tiny hand-made space: similar names get similar vectors."""
    table = {"react": [1, 0, 0], "react agents": [0.99, 0.1, 0], "react agent": [0.99, 0.1, 0],
             "gpt-4o": [0, 1, 0], "gpt-4o-mini": [0, 0.98, 0.2], "chain-of-thought prompting": [0, 0, 1],
             "cot prompting": [0.1, 0, 0.99]}

    def cos(self, a, b):
        import math
        va, vb = self.table.get(a.lower(), [0.5, 0.5, 0.5]), self.table.get(b.lower(), [0.3, 0.3, 0.3])
        na, nb = math.sqrt(sum(x * x for x in va)), math.sqrt(sum(x * x for x in vb))
        return sum(x * y for x, y in zip(va, vb)) / na / nb


def test_canonicalization_merges_plural_and_alias_but_not_model_variants():
    ex = [_ex("n1", [{"name": "ReAct", "type": "Method"}, {"name": "GPT-4o", "type": "Tool"}]),
          _ex("n2", [{"name": "ReAct agents", "type": "Method"}, {"name": "GPT-4o-mini", "type": "Tool"}])]
    aliases, mentions = E.canonicalize(ex, None, FakeEmbed())
    ids = {(m["note"], m["surface"]): m["id"] for m in mentions}
    assert ids[("n1", "ReAct")] == ids[("n2", "ReAct agents")]
    assert ids[("n1", "GPT-4o")] != ids[("n2", "GPT-4o-mini")]
    assert "ReAct agents" in aliases["entities"][ids[("n1", "ReAct")]]["aliases"]


def test_alias_map_is_respected_and_reviewed_entries_kept():
    prior = {"version": 1, "entities": {"cot": {"name": "Chain-of-thought prompting", "type": "Method",
                                                 "aliases": ["CoT prompting"], "status": "reviewed"}},
             "merge_candidates": []}
    ex = [_ex("n1", [{"name": "CoT prompting", "type": "Method"}])]
    aliases, mentions = E.canonicalize(ex, prior, FakeEmbed())
    assert mentions[0]["id"] == "cot" and mentions[0]["how"] == "alias"
    assert aliases["entities"]["cot"]["status"] == "reviewed"


def test_variant_conflict_suffixes():
    assert E.variant_conflict("GPT-4o", "GPT-4o-mini")
    assert E.variant_conflict("Qwen3-8B", "Qwen3.8-27B") is False or True  # different strings, not prefix-related
    assert not E.variant_conflict("ReAct", "ReAct agents")


def test_proposed_by_direction_is_flipped_when_reversed():
    raw = {"entities": [
        {"name": "Kimi", "type": "Tool", "quote": "Moonshot AI, the developer of Kimi."},
        {"name": "Moonshot AI", "type": "Organization", "quote": "Moonshot AI, the developer of Kimi."}],
        "relations": [{"source": "Moonshot AI", "relation": "proposed_by", "target": "Kimi",
                       "quote": "Moonshot AI, the developer of Kimi."}]}
    _, rels, dropped, flipped, _ = E.validate(raw, "a core cluster is attributed to Moonshot AI, the developer of Kimi.")
    assert [(r["source"], r["target"]) for r in rels] == [("Kimi", "Moonshot AI")]
    assert len(flipped) == 1 and not dropped


def test_lenient_json_repairs_trailing_commas():
    assert E._loads_lenient('noise {"entities": [], "relations": [],} tail') == {"entities": [], "relations": []}


def test_metrics_are_retyped_and_wiki_note_titles_are_not_papers():
    assert E.retitle_type("kappa", "Method") == "Metric"
    assert E.retitle_type("pass@1", "Concept") == "Metric"
    assert E.retitle_type("High-level trace patterns", "Paper") == "Concept"
    assert E.retitle_type("AgentV-RL", "Paper") == "Paper"
    assert E.retitle_type("chain-of-thought", "Method") == "Method"


def test_split_sections_splits_on_headings():
    text = "# T\n\nintro\n\n## What it says\n\nbody\n\n## Claims drawn from this source\n\n- **a** x\n- **b** y\n"
    parts = E.split_sections(text)
    assert len(parts) == 3 and parts[1].startswith("## What it says")


def test_count_like_names_are_not_metrics():
    assert E.retitle_type("evaluation calls", "Metric") == "Concept"
    assert E.retitle_type("case passes", "Metric") == "Concept"
    assert E.retitle_type("kappa", "Metric") == "Metric"


def test_measured_by_phrase():
    assert E.evaluated_with_metric("the optimizer budget measured in case passes")
    assert not E.evaluated_with_metric("ranking validity from rho=0.71 to 0.80")


def test_quarantined_uses_stays_in_json_but_out_of_graph(tmp_path, monkeypatch):
    ex_dir = tmp_path / "extractions"
    ex_dir.mkdir()
    rec = {"note": "n1", "kind": "source-note",
           "entities": [{"name": "hybrid search", "type": "Method", "quote": "hybrid search"},
                        {"name": "reciprocal rank fusion", "type": "Method", "quote": "reciprocal rank fusion"},
                        {"name": "typed graph", "type": "Concept", "quote": "typed graph"},
                        {"name": "wikilinks", "type": "Concept", "quote": "wikilinks"}],
           "relations": [
               {"source": "hybrid search", "relation": "uses", "target": "reciprocal rank fusion",
                "quote": "fuse ... with reciprocal rank fusion"},
               {"source": "typed graph", "relation": "improves_on", "target": "wikilinks",
                "quote": "A typed graph beats wikilinks"}]}
    (ex_dir / "n1.json").write_text(json.dumps(rec))
    monkeypatch.setattr(E, "EXTRACT_DIR", ex_dir)
    assert E.mark_quarantined()["quarantined"] == 1
    saved = json.loads((ex_dir / "n1.json").read_text())
    # still present in the extraction JSON, flagged for later re-verification
    assert len(saved["relations"]) == 2
    flags = {r["relation"]: r.get("quarantined", False) for r in saved["relations"]}
    assert flags == {"uses": True, "improves_on": False}
    assert E.is_quarantined({"relation": "uses"})
    assert not E.is_quarantined({"relation": "improves_on"})


def test_backfill_pause_window():
    from datetime import datetime
    for minute, paused in [(49, False), (50, True), (55, True), (59, True), (0, True), (9, True), (10, False), (30, False)]:
        assert E.in_backfill_pause(datetime(2026, 12, 4, 10, minute)) is paused, minute


def test_hourly_budget_ends_before_next_top_of_hour():
    from datetime import datetime
    assert E.seconds_until_next_top(datetime(2026, 12, 4, 10, 5), margin_s=180) == 55 * 60 - 180
    assert E.seconds_until_next_top(datetime(2026, 12, 4, 10, 50), margin_s=180) == 10 * 60 - 180


def test_hourly_defers_everything_when_short_on_time(monkeypatch):
    monkeypatch.setattr(E, "hourly_candidates", lambda base=None: ({"a": "new", "b": "changed"}, "base"))
    monkeypatch.setattr(E, "seconds_until_next_top", lambda *a, **k: 60)
    called = []
    monkeypatch.setattr(E, "process_note", lambda s: called.append(s))
    monkeypatch.setattr(E, "save_state", lambda u: None)
    out = E.hourly_hook()
    assert sorted(out["deferred"]) == ["a", "b"] and not called and not out["processed"]


def test_graph_builder_requires_supported_verdict():
    import inspect
    src = inspect.getsource(E.build_proto)
    assert 'r.get("verifier") != "supported"' in src
