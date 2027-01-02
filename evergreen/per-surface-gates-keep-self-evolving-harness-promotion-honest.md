---
type: "evergreen"
title: "Per-surface gates keep self-evolving harness promotion honest"
created_at: "2027-01-02T01:06:34Z"
updated_at: "2027-01-02T01:06:34Z"
inputs: ["notes-on-completion-rose-11-5-points-safety-failures-rose-43-9-designing-per-surface-promotion", "delayed-safety-regression-not-the-one-shot-win-gates-promotion-of-harness-edits"]
provenance_urls: ["https://www.sunny34.com/blog/posts/self-evolving-agent-harness-promotion-gate.en", "https://bonfiresystems.com/blog/regression-test-self-evolving-ai-agent-edits", "https://arxiv.org/html/2608.10178", "https://arxiv.org/html/2611.23476v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3"]
refutation_status: "untested"
answers_questions: ["How do teams gate promotion of self-evolved harness edits in practice, and which hard invariants carry beyond the quality gate?"]
---

# Per-surface gates keep self-evolving harness promotion honest

Agent synthesis

Completion gains never clear a self-evolving harness on their own. According to [[notes-on-completion-rose-11-5-points-safety-failures-rose-43-9-designing-per-surface-promotion|the SEABench per-surface source]], 720 paired trials lift completion from 35.7% to 47.2% (+11.5 points) while safety failures jump from 0.0% to 43.9%, and the 316 failures concentrate on the tool/skill surface (55.8%, against 38.8% for controller and 37.1% for memory), where chain-of-thought monitoring blocks only 54.8% of harmful outputs. Three surfaces, three bars: tool/skill promotions route through code-review-grade human sign-off within two business days, while controller and memory promotions clear an automated gate keyed to CoT monitoring staying near its 90% block rate, and any update whose safety-failure rate rises more than 5 points over the frozen baseline goes to an automatic hold (see: [[delayed-safety-regression-not-the-one-shot-win-gates-promotion-of-harness-edits|a one-shot win never clears a delayed safety gate]]).

The release layer stays with frozen suites and holdout acceptance cases, while per-surface strength and update-level rollback come from [[notes-on-completion-rose-11-5-points-safety-failures-rose-43-9-designing-per-surface-promotion|the SEABench per-surface source]]. Logging controller, memory, and tool/skill changes as separate diffs lets a failed paired safety test roll back one diff, not the whole harness. The log schema has to exist before the first promotion: evolution surface, task domain, harm type, judge score, CoT flag, and the final call, cross-checked across at least two judge models with only disagreements escalated to a human reviewer. The most fragile combination, tools/skills crossed with guardrail-erosion harms, feeds back into the safety test rows first.

Kimi K2.5 is the caution against assuming completion and safety move together: its completion fell 12.5 points on the tool/skill surface even as its safety failures rose in line with the other models. Route each surface through its own gate, keep diff-level version control, and hold the tool/skill surface to human sign-off rather than the 90% CoT bar that controller and memory can meet.

## Where it comes from

- [[notes-on-completion-rose-11-5-points-safety-failures-rose-43-9-designing-per-surface-promotion|Completion Rose 11.5 Points, Safety Failures Rose 43.9: Designing Per-Surface Promotion Gates for Self-Evolving Agent Harnesses]]

## What this builds on

- [[delayed-safety-regression-not-the-one-shot-win-gates-promotion-of-harness-edits|Delayed safety regression, not the one-shot win, gates promotion of harness edits]]
