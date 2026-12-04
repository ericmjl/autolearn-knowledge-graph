---
type: "evergreen"
title: "Contribution attribution turns multi-agent traces into a work ledger"
created_at: "2026-12-01T03:02:37Z"
updated_at: "2026-12-01T03:02:37Z"
inputs: ["notes-on-agent-that-matters-an-attribution-framework-for-multi-agent-llms", "high-level-trace-patterns-not-raw-transcripts-make-multi-agent-coordination-auditable"]
provenance_urls: ["https://iclr.cc/virtual/2026/10016292", "https://www.anthropic.com/research/multi-agent-research-system", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://www.orzed.com/insights/multi-agent-handoff-patterns-that-actually-work"]
refutation_status: "untested"
answers_questions: ["How does contribution attribution work when agents merge rather than hand off linearly, and what does it mean for the audit story?"]
links: [{"to": "high-level-trace-patterns-not-raw-transcripts-make-multi-agent-coordination-auditable", "rel": "extends", "why": "Note A builds on Note B’s auditability claim by adding per-agent contribution accounting and removal-test measurement."}]
created: "2026-12-01T03:02:37Z"
date: "2026-12-01"
---
Agent synthesis

Contribution attribution turns multi-agent traces into a ledger of who did the work, and leave-one-out testing is the cheap way to keep that ledger honest. The auditability note already argues that the auditable unit is the structure around each exchange, not the words inside it: the handoff contract, the per-agent latency and token cost, one trace ID per request. What the new attribution framework adds is the accounting of the audit itself. It formalizes a MAS as a cooperative game, decomposing system utility into principled per-agent contribution scores, so the question "who did the work" stops being a squint at chat history and becomes a measurable quantity.

The empirical half makes the stakes concrete. On MetaGPT, evaluated against HumanEval and MBPP, the Product Manager behaves as a dominant veto player while the QA Engineer shows negligible or negative marginal impact, which is the same finding the auditability note reports by sampling traces: one or two agents do most of the work, and the first migration is often a delete. The new source adds the mechanism that makes that delete safe: leave-one-out attribution serves as a reliable proxy for Shapley and Banzhaf values in hierarchical MAS, so the audit can run per agent by removal testing instead of full-transcript reading. It also warns against the shortcut: in-context ablation via introspective removal fails as a faithful substitute for exact removal and costs significantly more tokens, which means the honest audit is a re-run with the agent removed, not a prompt that pretends it was removed.

The synthesis is the merge case. An agent team whose agents hand off linearly hands the audit a clean chain to read; an agent team whose agents merge their outputs needs the game-theoretic accounting, because the handoff record alone cannot say which of two contributing agents carried the result through. Audit hooks stay the same as the trace note specifies, but the audit step gains a removal test and a per-agent contribution score, and the "first migration is often a delete" prescription gains a measurement method rather than a vibe. (see: high-level trace patterns, not raw transcripts, make multi-agent coordination auditable) Instrument the handoff, then re-run with each agent removed, score the residual utility, and drop the agents that contribute nothing.

## Where it comes from

- [[notes-on-agent-that-matters-an-attribution-framework-for-multi-agent-llms|Agent That Matters: An Attribution Framework for Multi-Agent LLMs]]

## What this builds on

- [[high-level-trace-patterns-not-raw-transcripts-make-multi-agent-coordination-auditable|High-level trace patterns, not raw transcripts, make multi-agent coordination auditable]]

## How it relates

- Extends [[high-level-trace-patterns-not-raw-transcripts-make-multi-agent-coordination-auditable|High-level trace patterns, not raw transcripts, make multi-agent coordination auditable]]: Note A builds on Note B’s auditability claim by adding per-agent contribution accounting and removal-test measurement.

## Entities mentioned

- [[Entities/Concept/contribution-attribution|Contribution attribution]] (Concept)
- [[Entities/Concept/exact-removal|exact removal]] (Concept)
- [[Entities/Concept/multi-agent-traces|multi-agent traces]] (Concept)
- [[Entities/Concept/shapley-and-banzhaf-values|Shapley and Banzhaf values]] (Concept)
- [[Entities/Concept/work-ledger|work ledger]] (Concept)
- [[Entities/Method/in-context-ablation|in-context ablation]] (Method)
- [[Entities/Method/leave-one-out-testing|leave-one-out testing]] (Method)
- [[Entities/Tool/metagpt|MetaGPT]] (Tool)
- [[Entities/Dataset/humaneval|HumanEval]] (Dataset)
- [[Entities/Dataset/mbpp|MBPP]] (Dataset)
