---
type: "evergreen"
title: "A tiered evaluation stack keeps calibration honest and cost-bounded across weekly retrains"
created_at: "2026-12-22T10:11:37Z"
updated_at: "2026-12-22T10:11:37Z"
inputs: ["notes-on-llm-evaluation-architecture-in-2026-the-three-tier-stack-that-scales", "a-production-mirroring-flywheel-not-a-bigger-benchmark-closes-the-demo-to-production-gap"]
provenance_urls: ["https://futureagi.com/blog/llm-evaluation-architecture-2026/", "https://dev.to/techlogstack/the-80-problem-why-getting-an-llm-system-to-works-in-demo-is-20-of-the-work-3cni", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How does calibration measurement (kappa, self-preference screening) persist across weekly retrains in a production mirroring flywheel?"]
---

# A tiered evaluation stack keeps calibration honest and cost-bounded across weekly retrains

Agent synthesis

A tiered evaluation stack, not a single judge, keeps calibration honest and cost-bounded across weekly retrains. The pyramid runs heuristics and schema validators inline on every span in microseconds, small classifiers sub-millisecond on fixed-label rubrics, distilled judges on a 5-20% sample plus 100% of upstream-flagged traces, and frontier judges only for calibration runs, canary cohorts, and incident replays. The anchor sits at the top: a 200-500 hand-labeled gold-set, labeled by 2-3 humans per trace with inter-annotator agreement tracked, refreshed quarterly with 100-200 fresh production traces.

According to [[notes-on-llm-evaluation-architecture-in-2026-the-three-tier-stack-that-scales|the evaluation-architecture source]], the monthly calibration loop recomputes Cohen's kappa against human labels and triggers recalibration below 0.6: inspect the disagreement cases, tighten the rubric prompt, swap the judge model, or retrain the classifier with fresh labels. The cost math forces the layering: at $0.003 a judge call across 30M spans, a single-tier judge would cost $90K per month, and at $0.005 the same span count reaches $150K.

According to [[a-production-mirroring-flywheel-not-a-bigger-benchmark-closes-the-demo-to-production-gap|the flywheel evergreen]], the weekly retrain runs on real shadow traffic and the judge calibration runs on the same population: Cohen's kappa climbed from 0.02 to 0.61, past a 0.60 trust threshold against a human evaluator baseline of 0.69, before the retrain loop began and the golden set could refresh from confirmed production failures. Discriminability screening, self-preference screening, and human-label calibration above roughly 0.80 get re-checked after every upgrade.

The weekly retrain is the model clock; the monthly kappa check and quarterly gold-set refresh are the instrument clock. The offline CI gate re-runs the same stack against a versioned, hashed test set of 500-1,500 prompts on every PR, and the online stack watches rolling-mean rubric scores per route, per prompt version, per cohort, with 2-5% drops warranting investigation and 5%+ warranting a page. A weekly retrain with a frozen instrument retrains the model against yesterday's calibration.

Keep the weekly retrain and the calibration cadence as two clocks: retrain on the calendar, recalibrate on the evidence, and let the quarterly gold-set refresh follow whichever failure clusters the shadow traffic actually produces.

## Where it comes from

- [[notes-on-llm-evaluation-architecture-in-2026-the-three-tier-stack-that-scales|LLM Evaluation Architecture in 2026: The Three-Tier Stack That Scales]]

## What this builds on

- [[a-production-mirroring-flywheel-not-a-bigger-benchmark-closes-the-demo-to-production-gap|A production mirroring flywheel, not a bigger benchmark, closes the demo-to-production gap]]
