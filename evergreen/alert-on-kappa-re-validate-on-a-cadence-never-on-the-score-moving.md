---
type: "evergreen"
title: "Alert on kappa, re-validate on a cadence, never on the score moving"
created_at: "2026-12-18T09:15:59Z"
updated_at: "2026-12-18T09:15:59Z"
inputs: ["notes-on-evaluating-your-evals-how-to-know-the-llm-judge-is-right", "an-agentic-judge-earns-trust-through-held-out-reviewed-records-not-its-own-verdict"]
provenance_urls: ["https://loopandretry.github.io/posts/evaluating-your-evals/", "https://arize.com/guides/agent-as-a-judge/", "https://inquiringlines.com/inquiring-lines/can-debugging-skills-be-validated-if-ai-training-degraded-them-first/", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["How does a held-out reviewed record set stay honest as agent behavior drifts: does the judge need a scheduled re-validation, and what does that look like in practice?"]
---

# Alert on kappa, re-validate on a cadence, never on the score moving

Agent synthesis

A judge stays honest when a small, hard-case gold set is re-run on a calendar cadence and the release process alerts on kappa rather than on agent scores. In [[notes-on-evaluating-your-evals-how-to-know-the-llm-judge-is-right|the meta-evaluation source]], a judge never compared against a known standard hands off incorrect confidence in a broken system, because bias does not cancel the way noise does. The gold set is small and trusted, 80 to 150 human-adjudicated examples weighted toward near-misses, fluent-but-wrong outputs, and adversarial shapes, with labeler disagreements adjudicated and ambiguous cases flagged. Raw agreement lies: a pass-heavy traffic mix gives a passive judge 90% agreement and catches nothing, and a 0.92 raw hit can sit over a kappa of 0.31.

Kappa thresholds separate barely better than chance from usable from strong: below ~0.4 is a coin weighted to the majority class, 0.6-0.8 is usable, above 0.8 is strong. Probe position flip rate, verbosity delta from padded filler, and the self-preference gap against a cross-family batch, because a judge with kappa 0.7 and a 15% position flip is an accurate-on-average judge that hands out fake wins once the agent learns to exploit ordering. The alert runs on kappa moving under the threshold rather than on the headline score, because when scores jump the first question is whether the judge changed, not whether the agent improved (see: [[notes-on-evaluating-your-evals-how-to-know-the-llm-judge-is-right|the judge is infrastructure, so it gets re-validated on a cadence]]). In [[an-agentic-judge-earns-trust-through-held-out-reviewed-records-not-its-own-verdict|the held-out reviewed-records evergreen]], held-out examples run after the scorecard is written, including cases the judge cannot resolve; a judge that flags 15 of 20 false success claims shows 75% end-to-end failure recall, with adversarial copies keeping a hostile instruction from passing the case.

Together the reviewed-records discipline and the alert machinery turn validation into a maintained loop rather than a launch-week photograph: the discipline comes from [[an-agentic-judge-earns-trust-through-held-out-reviewed-records-not-its-own-verdict|the held-out reviewed-records evergreen]], while the cadence, the size, the probes, and the alert come from [[notes-on-evaluating-your-evals-how-to-know-the-llm-judge-is-right|the meta-evaluation source]]. Start with an 80 to 150 case gold set weighted toward hard cases, report kappa beside raw agreement on every run, probe position, verbosity, and self-preference at release time, and wire the alert to kappa moving instead of to the score jumping.

## Where it comes from

- [[notes-on-evaluating-your-evals-how-to-know-the-llm-judge-is-right|Evaluating your evals: how to know the LLM judge is right]]

## What this builds on

- [[an-agentic-judge-earns-trust-through-held-out-reviewed-records-not-its-own-verdict|An agentic judge earns trust through held-out reviewed records, not its own verdict]]
