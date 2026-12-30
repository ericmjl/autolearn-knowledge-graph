---
type: "evergreen"
title: "Trajectory memory fails without event and strategy layers"
created_at: "2026-12-30T16:05:11Z"
updated_at: "2026-12-30T16:05:11Z"
inputs: ["notes-on-longmemeval-v2-evaluating-long-term-agent-memory-toward-experienced-colleagues", "cross-session-memory-decay-is-an-evidence-use-failure"]
provenance_urls: ["https://arxiv.org/html/2605.12493", "https://arxiv.org/html/2606.17328", "https://www.anthropic.com/engineering/harness-design-long-running-apps", "https://langwatch.ai/research/finding-the-optimal-context-window", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents", "https://mk0r.com/t/multi-agent-coordination-drift", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["Why do long-term memory systems pass current-fact queries but fail on trajectory questions, and how much can open-book evidence recover?"]
---

# Trajectory memory fails without event and strategy layers

Agent synthesis

Long-term memory fails on trajectory questions when it stores slices but not events, because the questions depend on states, transitions, and reused procedures that a raw-slice retriever never builds.

In [[notes-on-longmemeval-v2-evaluating-long-term-agent-memory-toward-experienced-colleagues|the LME-V2 source]], 451 questions are split across five abilities (static state recall, dynamic state tracking, workflow knowledge, environment gotchas, premise awareness), and each question draws on only about 1.4 trajectories out of haystacks with up to 500 trajectories and 115M tokens. The context-gathering protocol streams trajectories in with Insert, asks Query, truncates the returned context to 200k tokens, and hands the result to a fixed reader. Frontier models answer only 14.1% without the history, which confirms that the questions reward accumulated environment experience rather than parametric recall.

The accuracy split is exactly the current-fact-vs-trajectory gap. In [[notes-on-longmemeval-v2-evaluating-long-term-agent-memory-toward-experienced-colleagues|the LME-V2 source]], the three-pool AgentRunbook-R reaches 58.6% on the small tier and 57.0% on medium; ablations show the raw slice pool matters for static questions, while the event pool is load-bearing for static, dynamic, and gotchas questions, and workflow questions benefit from consolidating trajectory experience into reusable events and notes. The coding-agent memory AgentRunbook-C reaches 74.9% and 70.1%, beating the 69.9% and 68.7% of the off-the-shelf Codex agent while running 32% faster at query time (Codex ~182 seconds versus AgentRunbook-R's ~26). Simple slice retrieval scores only 42.8% and 38.1%, so the failure is layer-shaped, not a storage-capacity problem.

According to [[cross-session-memory-decay-is-an-evidence-use-failure|the cross-session decay note]], most memory errors are use errors rather than storage errors: a simple retriever reaches the gold session in 93.0% of cases, so the gold evidence is reachable and the failure is in exposing it for use. LME-V2 sharpens that claim for environments: a memory system must store not just the slices but the state-transition events and reusable strategy notes that let a fixed reader assemble the answer, and it must truncate a bounded context rather than hand the reader the whole haystack.

Run memory with per-ability layer separation: raw state slices for static recall, event logs for dynamic tracking and gotchas, strategy notes for workflows, and a bounded context window plus a cheap controller with reasoning effort tuned to the latency budget. Probe the memory by asking whether aged or specialized-environment questions survive, not whether fresh current facts look clean.

## Where it comes from

- [[notes-on-longmemeval-v2-evaluating-long-term-agent-memory-toward-experienced-colleagues|LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues]]

## What this builds on

- [[cross-session-memory-decay-is-an-evidence-use-failure|Cross-session memory decay is an evidence-use failure]]
