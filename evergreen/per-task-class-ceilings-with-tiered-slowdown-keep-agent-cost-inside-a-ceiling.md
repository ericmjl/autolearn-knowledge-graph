---
type: "evergreen"
title: "Per-task-class ceilings with tiered slowdown keep agent cost inside a ceiling"
created_at: "2026-12-22T13:09:24Z"
updated_at: "2026-12-22T13:09:24Z"
inputs: ["notes-on-designing-spend-guardrails-for-agents-that-amplify-token-usage-openagent-mom", "runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling"]
provenance_urls: ["https://openagents.mom/blog/designing-spend-guardrails-for-agents-that-amplify-token-usage", "https://lenvanderhof.com/en/blog/agent-runtime-budget/", "https://arxiv.org/html/2604.22750v3", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What is a defensible way to set a first per-task budget ceiling when the same task varies up to 30x in tokens across runs?"]
---

# Per-task-class ceilings with tiered slowdown keep agent cost inside a ceiling

Agent synthesis

Per-task-class ceilings, not one global number, keep agent cost inside a per-task ceiling. A ceiling near twice a measured clean run is the sane starting point for one task shape, but runs on the same task differ up to 30x in tokens and agentic routing multiplies cost further: a 2,000-token direct query can cost 2-4 million tokens through a plan-and-execute loop with memory retrieval, tool calls, and self-critique (see: [[runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|runtime budget caps, not self-prediction]]). Ceilings therefore set per task class, not globally: a code-review agent and a document-summarization agent have different token profiles, and a per-call limit of 4K tokens will not catch a 500-step loop burning 2K tokens per step.

Enforcement moves to the most specific scope that catches the problem: a per-task ceiling catches runaway loops inside the agent loop, a per-session ceiling catches context accumulation in the client wrapper, and a system-wide ceiling catches fan-out at the orchestrator (see: [[notes-on-designing-spend-guardrails-for-agents-that-amplify-token-usage-openagent-mom|the spend-guardrails source]]). AutoGen reads token usage from the response metadata into a shared counter in the is_termination_msg hook, and LangGraph routes each step through a conditional budget_check edge before deciding whether to continue. A tiered slowdown sits above the abort line: Yellow downgrades the remaining steps to a smaller local model, Orange disables enrichment tools, caps memory retrieval to the top-3 chunks, and skips self-critique passes, and Red saves state and returns a partial result instead of aborting clean. Once a task crosses 60% of its ceiling, the system prompt carries a budget-status warning urging the agent toward concise output and closing.

The ceiling value, the counter, and the event log stay in operator-controlled memory, never in in-context tool output that a prompt-injected response could forge, and each ceiling event logs the triggering task ID. A synthetic stress test in CI forces each tier against a deliberately oversized task and asserts the exit reason, an overshoot under ~10,500 tokens, and preserved partial output. Start one per-task-class ceiling, count at task scope, degrade through Yellow, Orange, Red rather than aborting, and re-run the stress test before the first overnight run.

## Where it comes from

- [[notes-on-designing-spend-guardrails-for-agents-that-amplify-token-usage-openagent-mom|Designing Spend Guardrails for Agents That Amplify Token Usage — OpenAgent.Mom]]

## What this builds on

- [[runtime-budget-caps-not-self-prediction-keep-agent-cost-inside-a-per-task-ceiling|Runtime budget caps, not self-prediction, keep agent cost inside a per-task ceiling]]
