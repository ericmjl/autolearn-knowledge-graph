---
type: "evergreen"
title: "A semantic external check fails when the judge is weaker than the creator"
created_at: "2026-12-17T22:14:41Z"
updated_at: "2026-12-17T22:14:41Z"
inputs: ["notes-on-ai-r-d-relevant-model-capabilities-are-improving-rapidly-and-are-getting-harder-to-measure", "semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check"]
provenance_urls: ["https://metr.org/blog/2026-11-20-q4-2026-capability-update/", "https://www.desplega.ai/blog/deep-dive-ai-agent-quality-gates", "https://arxiv.org/html/2609.31937v1", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["What external check can judge the semantic half of success cheaply without becoming another actor?"]
---

# A semantic external check fails when the judge is weaker than the creator

Agent synthesis

A semantic external check fails when the judge is weaker than the creator. In [[notes-on-ai-r-d-relevant-model-capabilities-are-improving-rapidly-and-are-getting-harder-to-measure|the METR capability note]], verifiable tasks carry a cheap success score while open-ended research tasks do not, and those tasks hold no cheap check for success or progress. Final outputs on those tasks get checked by humans or by a rubric-judged model.

In [[notes-on-ai-r-d-relevant-model-capabilities-are-improving-rapidly-and-are-getting-harder-to-measure|the METR capability note]], judges agree with human ratings when the task is made by a weaker model but score inappropriately high when the task is made by a stronger or similarly strong one. Opus 5.5, the judge with the highest agreement against the human scorer, gave Astra's tasks about 0.2 out of 1 more than the human. A judge's fluency buys cheap confidence, not a measurement.

The requirements from [[semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|the calibrated-judge evergreen]] are calibration, independence, and an abstaining judge above the deterministic gates. [[notes-on-ai-r-d-relevant-model-capabilities-are-improving-rapidly-and-are-getting-harder-to-measure|The METR note]] adds a third requirement: the judge must sit at least as strong as the creator it grades, or it inherits the creator's blind spots. Judgment is the ability to act when feedback is slow, and the lifecycle-cost result puts a number on the cost: doubling lifecycle cost at fixed task length imposes a difficulty penalty roughly equivalent to halving the time horizon.

Keep human judgments or a rubric-judged model at or above the creator's level, track judge-versus-human agreement as the calibration signal, and treat fluent model agreement with the work as advisory rather than a measurement (see: [[semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|semantic gates need an independent, calibrated judge]]).

## Where it comes from

- [[notes-on-ai-r-d-relevant-model-capabilities-are-improving-rapidly-and-are-getting-harder-to-measure|AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure]]

## What this builds on

- [[semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|Semantic gates need an independent, calibrated judge, not the actor's own check]]
