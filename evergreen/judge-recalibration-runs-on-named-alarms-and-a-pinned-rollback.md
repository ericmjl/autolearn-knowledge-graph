---
type: "evergreen"
title: "Judge recalibration runs on named alarms and a pinned rollback"
created_at: "2026-12-10T04:20:02Z"
updated_at: "2026-12-10T04:20:02Z"
inputs: ["notes-on-judge-calibration-meta-evaluation", "meta-evaluation-on-the-evaluator-keeps-automated-judges-honest"]
provenance_urls: ["https://menuagentic.com/deep-dives/evaluating-agents/judge-calibration-and-meta-evaluation/", "https://tianpan.co/blog/2026/05/02/eval-automation-trap-pipeline-drift-human-judgment", "https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression"]
refutation_status: "untested"
answers_questions: ["What cadence and drift thresholds should teams use for re-calibrating automated judges in production?"]
---

# Judge recalibration runs on named alarms and a pinned rollback

Agent synthesis

Judge recalibration runs on named alarms and a pinned rollback, not on meetings. A rolling seven-day window of judge-vs-gold agreement measured with Cohen's kappa below 0.85 pages on-call and blocks eval-gated deployments, and a 14-day split of more than 15 points between the eval score trend and the user-complaint trend opens a recalibration. Every recalibration ends in a signed record naming the judge model, prompt hash, gold-set version, kappa, and pass/fail, and both alarms carry a pinned rollback target.

The cadence and threshold mechanics come from [[notes-on-judge-calibration-meta-evaluation|the calibration source]]: a versioned gold set of 100-300 items per rubric dimension, sampled from production traces and including the disagreement cases, re-scored monthly rather than relabeled wholesale, with a 85-90% agreement band that treats 95%+ as overfit to one labeler. Human inter-annotator agreement sits in the 88-93% range, so a judge tuned past 90% chases one labeler's idiosyncrasies, while below 85% the judge's own noise floor makes rankings meaningless. The two alarms catch different failures: the kappa floor catches classical judge-model regressions, while the divergence alarm catches meta-evaluation collapse, where judge and gold set drift together and internal consistency stops detecting it.

That cadence is weekly automated shape monitoring, monthly high-confidence-sample review, and a quarterly full baseline re-run when drift exceeds 5% in [[meta-evaluation-on-the-evaluator-keeps-automated-judges-honest|the sampled meta-evaluation note]]. The quantitative layer on top comes from [[notes-on-judge-calibration-meta-evaluation|the calibration source]]: named thresholds replace shape watches, a cheap judge (Prometheus 2 class, stable distribution, one to two orders of magnitude cheaper than frontier models) scores every trace for the rolling dashboard, an expensive frontier judge diagnoses a stratified 5-10% sample, and the calibration owner is not the product owner.

Give judge calibration its own owner, a signed monthly record, and two named alarms with pinned rollbacks, and let a threshold block eval-gated decisions until triage completes.

## Where it comes from

- [[notes-on-judge-calibration-meta-evaluation|Judge Calibration & Meta-Evaluation]]

## What this builds on

- [[meta-evaluation-on-the-evaluator-keeps-automated-judges-honest|Meta-evaluation on the evaluator keeps automated judges honest]]
