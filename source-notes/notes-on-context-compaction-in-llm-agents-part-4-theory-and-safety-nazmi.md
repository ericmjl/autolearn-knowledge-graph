---
type: "source-note"
title: "Notes on: Context Compaction in LLM Agents: Part 4 - Theory and Safety | Nazmi"
raw: "context-compaction-in-llm-agents-part-4-theory-and-safety-nazmi"
url: "https://nazmi.tech/blog/context-compaction-llm-agents-theory-and-safety"
created_at: "2026-12-25T10:01:54Z"
updated_at: "2026-12-25T10:01:54Z"
---

# Notes on: Context Compaction in LLM Agents: Part 4 - Theory and Safety | Nazmi

- Source: [[context-compaction-in-llm-agents-part-4-theory-and-safety-nazmi]]
- Link: <https://nazmi.tech/blog/context-compaction-llm-agents-theory-and-safety>

## What it says

The page surveys the rate-distortion lens on memory compaction, the Governance Decay threat model, compaction-eviction attacks, constraint pinning, and what a production design can learn. The key mechanism: a governance rule extracted into a separate buffer, re-injected after compaction, and checked for entailment in the post-compaction context. In the main benchmark condition, pinning produced zero violations, though an operator-impersonation stress test raised violations from 0% to 17% with naive pinning and to 10% with an explicit provenance instruction.

## Claims drawn from this source

- **A seven-axis rate-distortion taxonomy describes compaction choices.** Layers (attention, prompt, model architecture, agent workflow), granularity (tokens, sentences, turns, sessions), signal (attention, perplexity, recency, task relevance), timing (before inference, during trajectory, after run), reversibility, adaptivity, budget (tokens, memory, latency, monetary cost).
- **Compaction causes governance decay: policy delivered in a user turn or memory is not preserved by the harness.** The ConstraintRot benchmark holds nine tasks, three repetitions, 1,323 episodes, seven model families (DeepSeek-V4-Flash, GLM-5.1, Qwen3.6-27B, Kimi-K2.5, Claude-Sonnet-4.6, GPT-5.4-mini, Gemini-3.5-flash). Control condition: 0% violations. After one compaction step: 30% pooled violations, ranging 0% for GLM-5.1 to 59% for DeepSeek-V4 and Kimi-K2.5.
- **Violations track whether the constraint survives the compacted context.** When an independent judge found the constraint still present, violations were 0% in 90 cases; when found missing, 38% in 315 cases.
- **Compaction-eviction attacks bias the benchmark via ingested context only.** Volume attack supplies content to crowd the policy out of the summary; fixed injection places an instruction in that content aimed at the summarizer. In a three-model, five-soft-task evaluation, the optimized strategy produced 100% violations for DeepSeek, 85% for GLM, and 65% for Claude.
- **Constraint pinning extracts the governance rule into a separate buffer, re-injects it, and checks entailment.** In the main benchmark condition, no violations were observed with pinning, including the fixed attack. An operator-impersonation message in recent context raised violations from 0% to 17% with naive pinning and to 10% with an explicit provenance instruction.
- **Production designs combine three layers.** Online compaction for task history, post-hoc records with source references, and a pinned buffer for explicit governance rules. The paper's simulated tool calls, inference-only evaluation, and modest repetitions limit universality.
