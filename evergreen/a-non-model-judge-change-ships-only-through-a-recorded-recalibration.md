---
type: "evergreen"
title: "A non-model judge change ships only through a recorded recalibration"
created_at: "2026-12-20T19:14:44Z"
updated_at: "2026-12-20T19:14:44Z"
inputs: ["notes-on-llm-as-a-judge-calibration-against-human-ratings-23minds", "judge-re-validation-runs-on-the-full-configuration-not-just-the-model"]
provenance_urls: ["https://dfzoo.ai/guides/llm-judge-calibration-against-human-ratings", "https://datrick.com/llm-as-judge-calibration-code", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do production judges detect and trigger re-validation when only a non-model component of the judge configuration changes?"]
---

# A non-model judge change ships only through a recorded recalibration

Agent synthesis

A judge is a versioned instrument, so a prompt, rubric, or schema change must move the gate only through a recorded recalibration, never by silently shifting the number. The mechanism is enforcement in CI: the judge is pinned to a version identifier, the prompt is hashed, and a test fails when either changes without a recalibration run recorded against it. The recalibration triggers are four: judge model or version change, judge prompt change, rubric change, and a shift in what the product sends, such as a new language or task type.

According to [[notes-on-llm-as-a-judge-calibration-against-human-ratings-23minds|the new source]], the calibration set is stored beside the test suite, versioned with the rubric, and reused on every recalibration so that before-and-after agreement are directly comparable. The decision is written per criterion with the costed confusion matrix: the judge gates alone where agreement matches the human ceiling and errors fall on the cheap side, screens where false passes are rare, and stays with people where humans disagree with each other, with the aggregate pass rate dropped from the pipeline. Each decision names the criterion, the statistic, the value, the human ceiling, and the person who owns the gate.

Change-event re-validation needs an enforcement layer, not only a rule. The surface that can change and the executable-grader split come from [[judge-re-validation-runs-on-the-full-configuration-not-just-the-model|the full-configuration judge note]], while the CI check in [[notes-on-llm-as-a-judge-calibration-against-human-ratings-23minds|the new source]] refuses a non-model configuration change until a recalibration is recorded. Post-launch, the judge scores a sample of production traces, a person relabels a random slice at a fixed cadence, and agreement becomes a time series per criterion that exposes a drop before customers do.

Pin the judge to a version, hash the prompt, keep the calibration set beside the tests, and refuse any change that cannot show a recorded recalibration or a named rubric edit.

## Where it comes from

- [[notes-on-llm-as-a-judge-calibration-against-human-ratings-23minds|LLM-as-a-judge calibration against human ratings - 23Minds]]

## What this builds on

- [[judge-re-validation-runs-on-the-full-configuration-not-just-the-model|Judge re-validation runs on the full configuration, not just the model]]
