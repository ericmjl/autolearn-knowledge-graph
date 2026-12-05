---
type: "evergreen"
title: "Per-call judges need risk-calibrated guardrails, not just cheap evals"
created_at: "2026-11-23T05:03:43Z"
updated_at: "2026-11-23T05:03:43Z"
inputs: ["notes-on-task-specific-llm-evals-that-do-don-t-work", "purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction"]
provenance_urls: ["https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["Does per-transaction product-specific evaluation hold up in high-stakes deployments where a false negative matters more than cost?"]
links: [{"to": "purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction", "rel": "extends", "why": "A builds on B's purpose-built small-evaluator/100%-traffic mechanism and adds the missing risk-calibrated guardrail layer for residual failures."}]
created: "2026-11-23T05:03:43Z"
date: "2026-11-23"
---
Agent synthesis

Per-call product-specific evaluation does not hold up in high-stakes deployments on cheap judges alone: even 100%-of-traffic evaluation misses the 5-10% factual inconsistency that inheres in RAG and prompt-engineered systems, so it must be paired with a risk-calibrated guardrail layer. The mechanism that makes per-transaction evals affordable is the purpose-built small evaluator: a judge that is cheap enough to run on every call turns evaluation from a periodic audit into a per-call control, which is the economic precondition for the holdout-and-cost-accuracy discipline. The Eugene Yan source adds the calibrated-bar half: off-the-shelf evals barely correlate with application-specific performance, accuracy is too coarse (recall and precision across thresholds, ROC-AUC, PR-AUC, and distribution separation are the right metrics), and typical factual inconsistency is 5-10% even after grounding, with below 2% prohibitively hard. In high-stakes, external-facing deployments (medical, financial) the false negative on a miss matters more than the judge cost, so the bar must be set high and a guardrail must catch the residual low-margin failures. Internal-facing deployments accept a lower bar and can start small, per the a16z internal-vs-external split.

This is not said together by the two sampled inputs: according to the Splunk-small-evaluator evergreen, cost no longer forces sampling, but the argument stops at the economic precondition and never states what the per-call judge misses; according to the Yan source, the bar must be risk-calibrated, but the source predates per-call judges and is silent on 100%-traffic evaluation. The synthesis is that cheap per-call evaluation and risk-calibrated guardrails are complements: the judge catches the cheap, high-volume slice, while the guardrail catches the residual 5-10% that a single-threshold judge will miss, especially when a false negative is costly. The evidence is concrete: Voiceflow's harness caught a 10% intent-classification drop on a model upgrade; NLI consistency evals finish a few hundred samples past the point of obvious inconsistency; the survival rule is to measure judge cost per interaction before choosing an eval stack, and to refuse to treat a per-call pass as proof of correctness.

When false negatives matter more than cost, run the cheap judge on every call and still keep a risk-calibrated guardrail, an active-learning label loop, and a hard case review; do not treat a per-call pass rate as proof the system is safe (see: product-specific evals beat generic benchmarks).

## Where it comes from

- [[notes-on-task-specific-llm-evals-that-do-don-t-work|Task-Specific LLM Evals that Do & Don't Work]]

## What this builds on

- [[purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|Purpose-built small evaluators make product-specific evals run on every transaction]]

## How it relates

- Extends [[purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|Purpose-built small evaluators make product-specific evals run on every transaction]]: A builds on B's purpose-built small-evaluator/100%-traffic mechanism and adds the missing risk-calibrated guardrail layer for residual failures.

## Referenced by

- Extended by [[costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]]: A builds on B's complement claim and adds the escalation-band/cascade mechanism and evidence.
- Extended by [[per-agent-calibration-not-static-thresholds-tunes-guardrails-in-production|Per-agent calibration, not static thresholds, tunes guardrails in production]]: Note A builds on Note B’s complementarity claim and adds concrete production mechanisms and scope from the Uber source.

## Entities mentioned

- [[Entities/Concept/100--of-traffic-evaluation|100%-of-traffic evaluation]] (Concept)
- [[Entities/Concept/calibrated-bar|calibrated-bar]] (Concept)
- [[Entities/Concept/external-facing-deployments|external-facing deployments]] (Concept)
- [[Entities/Concept/internal-facing-deployments|internal-facing deployments]] (Concept)
- [[Entities/Concept/per-call-product-specific-evaluation|per-call product-specific evaluation]] (Concept)
- [[Entities/Concept/risk-calibrated-guardrail-layer|risk-calibrated guardrail layer]] (Concept)
- [[Entities/Method/purpose-built-small-evaluator|purpose-built small evaluator]] (Method)
- [[Entities/Tool/voiceflow-s-harness|Voiceflow's harness]] (Tool)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/roc-auc|ROC-AUC]] (Metric)
- [[Entities/Organization/voiceflow|Voiceflow]] (Organization)
- [[Entities/Person/eugene-yan|Eugene Yan]] (Person)
