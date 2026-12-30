---
type: "source-note"
title: "Notes on: LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues"
raw: "longmemeval-v2-evaluating-long-term-agent-memory-toward-experienced-colleagues"
url: "https://arxiv.org/html/2605.12493"
created_at: "2026-12-30T16:01:31Z"
updated_at: "2026-12-30T16:01:31Z"
---

# Notes on: LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues

- Source: [[longmemeval-v2-evaluating-long-term-agent-memory-toward-experienced-colleagues]]
- Link: <https://arxiv.org/html/2605.12493>

## What it says

LongMemEval-V2 (LME-V2) benchmarks memory systems by turning accumulated web-agent trajectories into reusable environment experience. It pairs 451 human-curated questions across five abilities (static state recall, dynamic state tracking, workflow knowledge, environment gotchas, premise awareness) with history haystacks of up to 500 trajectories (25M-115M tokens), and scores each system with a context-gathering protocol: streams Insert-then-Query, truncates the returned context, and asks a fixed reader LLM to answer. Frontier LLMs cannot answer from parametric knowledge alone (best 14.1%). The two proposed baselines: AgentRunbook-R, a three-pool RAG pipeline that reaches 58.6% on the small tier and 57.0% on the medium tier, and AgentRunbook-C, a coding-agent memory that stores trajectories as files and reaches 74.9% and 70.1%, beating the off-the-shelf Codex baseline while running 32% faster than Codex at query time.

## Claims drawn from this source

- **LME-V2 covers five abilities.** The 451 questions span static state recall, dynamic state tracking, workflow knowledge, environment gotchas, and premise awareness, with gotchas framed as scenarios and abstention questions on wrong premises.
- **Questions need sparse answer-bearing trajectories.** Questions on average require 1.4 trajectories to answer (min 1, max 5), and the haystacks hold only a small fraction of trajectories bearing the answers; questions remain unanswerable from frontier-model parametric knowledge (best model 14.1%).
- **AgentRunbook-R reaches 58.6% small / 57.0% medium.** The three-pool RAG (raw state slices, state transition events, procedure/hint notes) beats a simple slice RAG (42.8%/38.1%) and adding trajectory notes (51.0%/45.9%). Removing the event pool harms static, dynamic, and gotchas questions.
- **AgentRunbook-C beats off-the-shelf coding agents.** It reaches 74.9% (small) and 70.1% (medium), versus 69.9% and 68.7% for vanilla Codex, using workflow documents, manifest artifacts, and helper scripts. It is 32% faster than Codex at query time (Codex ~182 seconds per query, about 6.9x slower than AgentRunbook-R).
- **Oracle-access shows the evidence path matters.** Providing radius-1 state slices around evidence lifts direct QA to 82.5%; summarizing strategy notes lifts it to 86.3%; coding agents answering directly beat the prompting approach.
- **Controller reasoning effort drives latency.** Across reasoning-effort settings, AgentRunbook-C consistently moves the accuracy-latency Pareto frontier up relative to the off-the-shelf coding agent; AgentRunbook-R keeps latency around 26 seconds.
