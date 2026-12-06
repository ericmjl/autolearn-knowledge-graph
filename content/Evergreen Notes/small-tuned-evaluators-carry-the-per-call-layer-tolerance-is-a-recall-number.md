---
type: "evergreen"
title: "Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number"
created_at: "2026-11-23T03:03:00Z"
updated_at: "2026-12-02T02:02:49Z"
inputs: ["notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to", "purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction", "notes-on-eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog"]
provenance_urls: ["https://www.splunk.com/en_us/blog/artificial-intelligence/introducing-evaluation-engine.html", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://galileo.ai/blog/multi-agent-ai-system-failure-recovery", "https://en.wikipedia.org/wiki/Test", "https://blog.anthropic.com/building-effective-agents", "https://www.composo.ai/post/eval-drift/"]
refutation_status: "untested"
answers_questions: ["How accurate are purpose-built small evaluators versus frontier judges on every transaction, and what accuracy can teams tolerate at the per-call layer?", "How do tuned per-call evaluators stay calibrated as traffic and model behavior drift over time?"]
created: "2026-11-23T03:03:00Z"
date: "2026-11-23"
---
Agent synthesis

A small tuned evaluator can carry the per-call layer of production evaluation, and the tolerance to set on it is a recall number, not an accuracy number, and it stays true only while the team re-measures it on a golden set. Splunk's Evaluation Engine tunes Eval-G1 models from a team's own traces and expert labels, predicts one token per verdict in about 0.34 seconds, and matches or beats frontier judges where the miss costs the most: it caught 99.4% of leaked personal data at 0.958 F1, ahead of every model tested, while the best frontier judge reached 0.902. The mechanism is that a one-token adapter on a shared base model costs about 98% less per evaluation than a frontier judge, so coverage stops being a sample and becomes every transaction.

The evidence cuts both ways. On PII, recall is 0.994 and the tuned evaluator wins outright. On toxicity, precision rivals frontier judges but recall does not: three frontier judges were precise yet caught fewer than 60% of toxic messages, and the tuned evaluator's F1 (0.847) trails GPT 6 Sol's 0.903. On conciseness, the tuned evaluator scores 0.871, beating three of five frontier judges and coming within 1.3 points of Claude Opus 5.5. The gap is therefore not "small models are weaker," it is "small models are weaker on categories where every miss is a leak, and roughly matched on judgment calls that need an explicit rubric."

The new drift source adds the missing time axis. Three drift causes move the floor: the generator model changes so failures manifest differently, the product surface changes so new failure modes appear, and traffic distribution changes so new question types arrive. LLM-as-judge criteria drift harder than traditional ML evals because they are interpretation-heavy: the same criterion is answered differently by different foundation models, different criterion wording, and different training distributions, so a swap moves the scores without moving the quality, and quality can degrade while the scores hold. Re-calibrate on every model swap against a golden set of domain-expert-labelled examples predating the current models, track evaluator accuracy on it over time, monitor per-criterion variance as a leading indicator, absorb human corrections back into the calibration data, and re-run the failure taxonomy quarterly from fresh traces. The sampled evergreen on purpose-built small evaluators set the economics (cheap enough to run per interaction); the Splunk source adds the accuracy numbers (recall-led, per-call); the new source says the tolerance is a recall number that must be re-measured on the golden set after every drift event, not a number shipped once and forgotten. Detection signals ride alongside repair: pass rate moving without a product change, pass rate static despite a real change, a production incident the eval missed, rising variance on one criterion, and a criterion that stops firing.

Run the tuned evaluator on 100% of traffic for the categories where a miss is irreversible, re-score the golden set on every model swap and after every significant product change, feed human corrections into the next calibration round, keep a frontier judge for judgment calls and the residual categories, and report the recall of whichever judge is live as a release metric rather than just F1.

## Where it comes from

- [[notes-on-introducing-the-evaluation-engine-build-high-accuracy-evaluators-and-guardrails-fitted-to|Introducing the Evaluation Engine: Build High-Accuracy Evaluators and Guardrails Fitted to Your Agents | Splunk]]
- [[notes-on-eval-drift-why-your-llm-evaluations-stop-working-and-how-to-detect-it-composo-blog|Eval Drift: Why Your LLM Evaluations Stop Working (And How to Detect It) | Composo Blog]]

## What this builds on

- [[purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|Purpose-built small evaluators make product-specific evals run on every transaction]]

## Referenced by

- Extended by [[purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|Purpose-built small evaluators make product-specific evals run on every transaction]]: Note B builds on Note A's per-call small-evaluator mechanism and adds CI/test-scope wiring and release-gating scope.

## Entities mentioned

- [[Entities/Concept/golden-set|golden set]] (Concept)
- [[Entities/Concept/tolerance|tolerance]] (Concept)
- [[Entities/Concept/traditional-ml-evals|traditional ML evals]] (Concept)
- [[Entities/Concept/tuned-evaluator|tuned evaluator]] (Concept)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Tool/claude-opus-5.5|Claude Opus 5.5]] (Tool)
- [[Entities/Tool/eval-g1|Eval-G1]] (Tool)
- [[Entities/Tool/frontier-judge|Frontier judge]] (Tool)
- [[Entities/Tool/gpt-6.1-sol|GPT-6.1 Sol]] (Tool)
- [[Entities/Tool/splunk-s-evaluation-engine|Splunk's Evaluation Engine]] (Tool)
- [[Entities/Metric/f1|F1]] (Metric)
- [[Entities/Metric/recall|recall]] (Metric)
