---
type: "evergreen"
title: "Escalation bands follow a user-fixed disagreement tolerance, not hand tuning"
created_at: "2026-12-22T05:13:07Z"
updated_at: "2026-12-22T05:13:07Z"
inputs: ["notes-on-staged-judging", "costly-per-call-judges-should-escalate-only-miscalibrated-cases"]
provenance_urls: ["https://frutik.github.io/awesome-search/Concepts/Staged-Judging", "https://trueiq.si/guides/llm-judge-model", "https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How should an escalation band be set and revalidated when a cheap judge's confidence drifts over time?"]
---

# Escalation bands follow a user-fixed disagreement tolerance, not hand tuning

Agent synthesis

An escalation band should be derived from the disagreement tolerance the team fixes, not tuned by hand.
The mechanism is a cascade with a stated guarantee. A judge gives a verdict only when its confidence clears a threshold and abstains otherwise. The team fixes the allowed disagreement rate alpha. Each threshold is set on a small human-labeled calibration set by testing candidate cutoffs from high to low against an exact binomial bound. Covered cases then agree with the human majority at at least 1 minus alpha, with a chosen probability. Once alpha is fixed, the escalation rate follows from it instead of being a knob traded against quality.
In [[notes-on-staged-judging|the staged-judging source]], the cascade runs Mistral-7B first, then GPT-3.5, then GPT-4, each with its own threshold, with a case moving up only when the current judge is not confident and with abstention when the last one is not confident either. On ChatArena, human agreement exceeded 80% at 79.1% coverage, with 88.1% of covered cases settled by Mistral-7B or GPT-3.5. Simulated Annotators prompt the judge several times, each time with few-shot examples from a different real annotator, and use their agreement as the confidence, halving expected calibration error for GPT-4. In [[costly-per-call-judges-should-escalate-only-miscalibrated-cases|the escalation note]], the band is set by widening it until accuracy matches the frontier judge alone, with judge versions pinned and revalidation on a schedule, and a risk-calibrated guardrail layer still catching the residual failures (see: [[costly-per-call-judges-should-escalate-only-miscalibrated-cases|per-call judges need risk-calibrated guardrails, not just cheap evals]]). Quality comes from the fixed tolerance; the discipline keeps it valid as traffic and models move.
The synthesis is that the band should be derived from a fixed tolerance and re-derived on change, never inherited from a static cutoff. Fix alpha first, derive the threshold on a calibration set, revalidate on a schedule, and audit a sample of the auto-accepted pairs, because two weak judges can be confidently wrong together when they share a base model or corpus.

## Where it comes from

- [[notes-on-staged-judging|Staged Judging]]

## What this builds on

- [[costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]]
