---
type: "source-note"
title: "Notes on: Regression Testing for AI Agents: A Practical Guide"
raw: "regression-testing-for-ai-agents-a-practical-guide"
url: "https://dprovenance.dev/guides/regression-testing-for-ai-agents/"
created_at: "2027-01-01T08:01:37Z"
updated_at: "2027-01-01T08:01:37Z"
---

# Notes on: Regression Testing for AI Agents: A Practical Guide

- Source: [[regression-testing-for-ai-agents-a-practical-guide]]
- Link: <https://dprovenance.dev/guides/regression-testing-for-ai-agents/>

## What it says

A practical guide to regression testing AI agents by treating the execution structure itself as the thing under test. The author shows that output tests pass while the reasoning regresses, then lays out the golden-run workflow: record a trusted trace, save it as a SQLite baseline, re-run after each change, and diff the candidate against the golden, failing the build when steps are dropped, reordered, or looping. A one-string run fingerprint (SHA-1 over type-and-engine signatures in sequence order) gives a cheap always-on check, and step-level alignment plus a JSON rule registry (Tool Drop, Looping) gives the details. Structural diffing is presented as the deterministic, free, CI-friendly complement to evals rather than a replacement, with adapters for LangChain, OpenAI Agents SDK, LlamaIndex, CrewAI, and other stacks.

## Claims drawn from this source

- **The failure mode is structural, not output-level.** Rewording a prompt, bumping a model, or reordering a tool list leaves plausible-looking answers while the agent stops calling its verification step or loops a tool past one call; output tests matching strings or schemas are flaky and blind to this, so the reasoning itself, the sequence of steps, tools, and engines, is the thing under test.
- **Golden-run workflow.** Record a run you trust as a trace of every step in order with its span structure, save it as a golden baseline (a plain SQLite file you can commit), re-run after every prompt edit, model bump, or refactor, and diff the candidate against the golden, failing when the structure drifts.
- **Run fingerprint is the cheap signal.** A SHA-1 over each event's type-and-engine signature in sequence order: equal fingerprints mean the same typed steps ran through the same engines in the same order, so reordered tools, skipped retrieval, and dropped verify steps all change the hash; two runs that phrase answers differently but take the same path fingerprint identically.
- **Worked catch example.** A research agent whose golden path is plan, search.web, rank, verify.claims, decide, after a PR that only reworded the planner prompt, loops search.web three times and skips verify.claims entirely; the gate reports severity high (strength 0.95), fingerprint differs, added two search.web steps and removed verify.claims, with a non-zero exit code.
- **Anomaly rules out of the box.** Tool Drop (a required step never ran) and Looping (a step repeated past a threshold) ship in a JSON rule registry, configured via entries like a required_step of safety_check and a web_search max_repeats of 5.
- **Severity and strictness controls.** Regressions carry a severity none/low/medium/high; a removed or reordered CRITICAL step is a high-severity regression. Gate loosens via max_regression_level (severity only), allow_divergent_steps (tolerate benign per-step changes), or a custom evaluator; detecting reordered steps needs a span-aware profile (AlignmentProfile.developer_debug_v1), since the default linear profile treats a pure reorder as still-matching.
- **Structural diffing is complementary to evals.** Evals score the quality of outputs against a rubric or dataset; regression testing detects structural drift between runs. Structural diffing is deterministic, fast, and free, the same two traces always produce the same verdict, so it can gate a pull request with zero judge flakiness and zero per-run API cost; LLM-as-a-judge complements it for semantic quality but makes a poor sole gate.
- **Framework-agnostic instrumentation with adapters.** A zero-dependency core with @traced decorators on plain functions and async generators plus InMemoryTraceStore and a traced_run context id; adapters record the same trace shape for LangChain/LangGraph, OpenAI Agents SDK, LlamaIndex, CrewAI, Google GenAI, FastAPI, Jupyter, and MCP; a pytest plugin ships a golden_trace fixture and --dprov-update-golden to record the baseline.
