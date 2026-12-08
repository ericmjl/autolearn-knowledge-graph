---
type: "evergreen"
title: "A written signal hierarchy keeps evals honest when signals disagree"
created_at: "2026-12-07T11:05:18Z"
updated_at: "2026-12-07T11:05:18Z"
inputs: ["notes-on-when-your-evals-disagree-a-signal-hierarchy-for-the-week-the-numbers-contradict-each", "anchor-set-calibration-and-trace-visibility-together-catch-judge-drift", "small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number"]
provenance_urls: ["https://tianpan.co/blog/2026/04/27/evals-disagree-signal-hierarchy-triage", "https://qaskills.sh/blog/llm-eval-judge-model-drift-detection", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.splunk.com/en_us/blog/artificial-intelligence/introducing-evaluation-engine.html", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://galileo.ai/blog/multi-agent-ai-system-failure-recovery", "https://en.wikipedia.org/wiki/Test", "https://blog.anthropic.com/building-effective-agents", "https://www.composo.ai/post/eval-drift/"]
refutation_status: "untested"
answers_questions: ["How often and how should a production team re-measure a tuned evaluator's tolerance on a golden set, and what signals detect that the tolerance has drifted?"]
links: [{"to": "anchor-set-calibration-and-trace-visibility-together-catch-judge-drift", "rel": "extends", "why": "Note A builds on Note B’s anchor-set/trace-visibility control system and adds a written signal hierarchy, frozen-slice guardrail, and reconciliation/review rules."}, {"to": "re-calibrating-a-judge-starts-with-labeled-data-not-criteria", "rel": "extends", "why": "Note A builds on Note B's re-calibration trigger/workflow by adding a frozen calibration slice and a written hierarchy guardrail."}, {"to": "monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest", "rel": "supports", "why": "Both notes independently evidence the same core point: judges need a frozen calibration baseline and ongoing re-measurement rather than a one-time launch check."}, {"to": "judge-drift-is-caught-by-strategic-sampling-over-component-level-traces", "rel": "extends", "why": "Note A builds on Note B's trace/sampling detection idea by adding a written signal hierarchy and a frozen calibration slice as a first-class attribution metric."}, {"to": "a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic", "rel": "extends", "why": "Note A builds on the judge/golden-set calibration concern in Note B and adds a new mechanism: a frozen calibration slice plus a written signal hierarchy."}]
---

# A written signal hierarchy keeps evals honest when signals disagree

Agent synthesis

A production eval system runs as a written signal hierarchy, not a single dashboard number: the LLM-judge golden set, the human panel, the A/B test, and the thumbs-up telemetry each answer a different question on a different cadence, and a written rule for which one wins under which conditions turns disagreement into a diagnostic instead of a release debate. According to [[notes-on-when-your-evals-disagree-a-signal-hierarchy-for-the-week-the-numbers-contradict-each|the new source]], the judge is the inner loop and must never override a human or A/B signal in the opposite direction, where a +8 point judge lift against a flat human panel reads as judge drift rather than improvement.

The guardrail is a frozen calibration slice held for at least two quarters, never added to and never tuned against, re-scored with the judge on every model upgrade or rubric change. According to [[notes-on-when-your-evals-disagree-a-signal-hierarchy-for-the-week-the-numbers-contradict-each|the new source]], the delta on that frozen slice is a first-class metric next to headline scores, and a downward trend in monthly human-judge agreement (5-10% of live verdicts re-graded by humans) means the judge is broken, the task has shifted, or the rubric has aged out. None of those is a green light to ship.

Paired with [[anchor-set-calibration-and-trace-visibility-together-catch-judge-drift|anchor-set calibration and trace visibility]], detection splits into two layers: traces surface movement at the query level, and the frozen slice attributes it to the judge rather than to the traffic. Per [[small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|the small-tuned-evaluator note]], the tolerance is a recall number re-measured on every model swap and after drift, not a number shipped once and forgotten.

Write the hierarchy down before the next disagreement, hold the frozen slice, re-score it and re-grade a sample monthly, name the reconciliation owner, and review the hierarchy quarterly.

## Where it comes from

- [[notes-on-when-your-evals-disagree-a-signal-hierarchy-for-the-week-the-numbers-contradict-each|When Your Evals Disagree: A Signal Hierarchy for the Week the Numbers Contradict Each Other - TianPan.co]]

## What this builds on

- [[anchor-set-calibration-and-trace-visibility-together-catch-judge-drift|Anchor-set calibration and trace visibility together catch judge drift]]
- [[small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]]

## How it relates

- Extends [[anchor-set-calibration-and-trace-visibility-together-catch-judge-drift|Anchor-set calibration and trace visibility together catch judge drift]]: Note A builds on Note B’s anchor-set/trace-visibility control system and adds a written signal hierarchy, frozen-slice guardrail, and reconciliation/review rules.
- Extends [[re-calibrating-a-judge-starts-with-labeled-data-not-criteria|Re-calibrating a judge starts with labeled data, not criteria]]: Note A builds on Note B's re-calibration trigger/workflow by adding a frozen calibration slice and a written hierarchy guardrail.
- Supports [[monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Production judges drift silently, so detection and recalibration run on evidence]]: Both notes independently evidence the same core point: judges need a frozen calibration baseline and ongoing re-measurement rather than a one-time launch check.
- Extends [[judge-drift-is-caught-by-strategic-sampling-over-component-level-traces|Judge drift is caught by strategic sampling over component-level traces]]: Note A builds on Note B's trace/sampling detection idea by adding a written signal hierarchy and a frozen calibration slice as a first-class attribution metric.
- Extends [[a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]]: Note A builds on the judge/golden-set calibration concern in Note B and adds a new mechanism: a frozen calibration slice plus a written signal hierarchy.
