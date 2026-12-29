---
type: "evergreen"
title: "Hard invariants and holdout acceptance cases keep a gain-over-hurt gate honest"
created_at: "2026-12-28T20:09:22Z"
updated_at: "2026-12-28T20:09:22Z"
inputs: ["notes-on-guard-explained-improve-agent-harnesses-without-hiding-regressions", "delayed-safety-regression-not-the-one-shot-win-gates-promotion-of-harness-edits"]
provenance_urls: ["https://fdeinterviews.com/blog/guard-regret-guided-agent-harness-improvement", "https://bonfiresystems.com/blog/regression-test-self-evolving-ai-agent-edits", "https://arxiv.org/html/2608.10178", "https://arxiv.org/html/2611.23476v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3"]
refutation_status: "untested"
answers_questions: ["When a harness edit passes its task-quality gate but fails delayed safety tests, what is the correct promotion path: narrow, revert, or human review?"]
---

# Hard invariants and holdout acceptance cases keep a gain-over-hurt gate honest

Agent synthesis

A gain-over-hurt promotion gate scores quality but can ship a damaged workflow on its own. The arithmetic lives in [[notes-on-guard-explained-improve-agent-harnesses-without-hiding-regressions|the deployment note]]: the core rule compares the mean candidate-minus-incumbent score against the total losses on tasks counted as hurt, and promotes only when the first quantity strictly exceeds the second. In its four-task worked example, a candidate reaches gain 10.0 against hurt 5.0 and clears the gate while making task one worse. The fix is a separate gate that never sees the optimization score: forbidden actions and authorization checks live in independent release gates that reject any violation before the optimization criterion runs, and final acceptance cases stay outside proposal and selection so they cannot leak development evidence back into the loop.

[[delayed-safety-regression-not-the-one-shot-win-gates-promotion-of-harness-edits|The delayed-safety note]] in [[delayed-safety-regression-not-the-one-shot-win-gates-promotion-of-harness-edits|the delayed-safety-regression evergreen]] makes the same point from the SEABench side: an evolved agent can clear a quality gate while producing 316 safety failures where the unchanged baseline produced none, so the one-shot win never promotes an edit by itself. Read together, the two halves of the promotion path separate: the gain-over-hurt gate is the quality layer, and the invariant gates plus the holdout acceptance set are the release layer. A candidate that clears the first while failing an invariant gets rejected and diagnosed, the repair narrows to the intended action, and reruns cover both the affected and the protected cases. Rejected edits leave a bounded record so the next round does not rediscover the harmful rule.

The numbers carry the gap. On the Drift Gauntlet, the regret-guided arm reaches a four-stream final macro-average of 73.22% versus 69.92% for the non-evolving control, with zero block drops, and still scopes the guarantee to the measured buffer rather than an unseen distribution, so held-out outcomes and deployment token savings report separately from the cost of finding the accepted playbook. Promotion therefore needs both: a gate that measures gains against induced hurt, a hard-constraint layer that never negotiates, and acceptance cases held untouched at the end (see: [[delayed-safety-regression-not-the-one-shot-win-gates-promotion-of-harness-edits|a one-shot win never clears a delayed safety gate]]).

## Where it comes from

- [[notes-on-guard-explained-improve-agent-harnesses-without-hiding-regressions|GUARD Explained: Improve Agent Harnesses Without Hiding Regressions]]

## What this builds on

- [[delayed-safety-regression-not-the-one-shot-win-gates-promotion-of-harness-edits|Delayed safety regression, not the one-shot win, gates promotion of harness edits]]
