---
type: "evergreen"
title: "A held-out gate is a hard non-regression constraint, not a tolerance band"
created_at: "2026-12-31T11:06:02Z"
updated_at: "2026-12-31T11:06:02Z"
inputs: ["notes-on-six-systems-making-the-agent-harness-a-trainable-artifact", "frozen-regression-suites-and-held-out-transfer-not-benchmark-gains-gate-harness-promotion"]
provenance_urls: ["https://originshq.com/blog/six-systems-trainable-agent-harness/", "https://diggingbeagle.com/cases/every-tested-self-evolving-agent-gained-tasks-while-regressing-on-solved-tasks/", "https://bonfiresystems.com/blog/regression-test-self-evolving-ai-agent-edits", "https://arxiv.org/html/2608.10178", "https://arxiv.org/html/2611.23476v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3"]
refutation_status: "untested"
answers_questions: ["What tolerance should frozen regression suites use for held-out transfer before a harness edit is rejected?"]
---

# A held-out gate is a hard non-regression constraint, not a tolerance band

Agent synthesis

A held-out gate promotes a harness edit only when it improves aggregate success on a separate gate set without reducing any prior capability.

In [[notes-on-six-systems-making-the-agent-harness-a-trainable-artifact|the six-systems source]], Growing Harness requires improvement on a separate gate set with no prior-capability reduction, and Self-Harness promotes only on no degradation across held-out tasks, with an absolute held-out gain of 21.4 points for MiniMax M2.5 as headline. In [[frozen-regression-suites-and-held-out-transfer-not-benchmark-gains-gate-harness-promotion|the frozen-suite note]], frozen regression suites and held-out transfer, not benchmark gains, gate promotion of self-evolved edits.

That mechanism has an explicit ceiling: no system demonstrates a harness learned on one task family transferring to a substantially different one. The gate answers whether the edit regressed what the harness already does, not whether the harness is general infrastructure.

Treat the held-out gate as a hard non-regression constraint with no weighted tolerance band. Do not substitute benchmark gains for it, and before calling a learned harness general infrastructure, test it on a task family it was never evolved on.

## Where it comes from

- [[notes-on-six-systems-making-the-agent-harness-a-trainable-artifact|Six Systems Making the Agent Harness a Trainable Artifact]]

## What this builds on

- [[frozen-regression-suites-and-held-out-transfer-not-benchmark-gains-gate-harness-promotion|Frozen regression suites and held-out transfer, not benchmark gains, gate harness promotion]]
