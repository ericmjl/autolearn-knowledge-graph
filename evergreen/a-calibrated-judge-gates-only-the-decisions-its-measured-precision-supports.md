---
type: "evergreen"
title: "A calibrated judge gates only the decisions its measured precision supports"
created_at: "2026-12-08T18:06:26Z"
updated_at: "2026-12-08T18:06:26Z"
inputs: ["notes-on-calibrating-your-llm-judge-before-it-gates-anything", "an-llm-judge-advises-while-deterministic-checks-decide"]
provenance_urls: ["https://agentreliability.dev/k/calibrating-your-llm-judge", "https://arxiv.org/abs/2609.02246", "https://www.desplega.ai/blog/deep-dive-ai-agent-quality-gates", "https://arxiv.org/html/2609.31937v1", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://sygentai.com/blog/2026-09-09-your-held-out-cases-get-spent-the-moment-the-agent-sees-them", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["When an LLM judge's false-accept rate creeps up over time, what does recalibration look like in practice?"]
links: [{"to": "uncalibrated-judges-may-comment-but-must-never-block-the-merge", "rel": "extends", "why": "A builds on B’s calibration/promotion gate by adding the precision ceiling: the judge may gate only decisions within the precision its measured agreement supports."}, {"to": "judge-validation-is-a-recurring-per-change-gate-not-a-launch-check", "rel": "extends", "why": "Note A builds on Note B’s recurring validation/drift-gate framing and adds a new precision-ceiling condition for which decisions the judge may gate."}, {"to": "calibrated-judges-not-trusted-ones-keep-evaluation-honest", "rel": "extends", "why": "Note A builds on Note B's calibration/re-calibration claim and adds a new gating condition: the judge may gate only decisions whose required precision its measured agreement supports."}]
---

# A calibrated judge gates only the decisions its measured precision supports

Agent synthesis

A calibrated judge may gate only the decisions whose required precision its measured agreement supports, because a judge's calibration is a dated instrument: its measured agreement is a fact about one judge model, one prompt, one task distribution, and one candidate family, and every change to any of those revokes it. The protocol in [[notes-on-calibrating-your-llm-judge-before-it-gates-anything|the new source]] runs sample and audit (100 to 200 real graded items, stratified across the score range, humans grading blind with the same rubric), measure agreement against that human reference, probe the documented biases directly (position flip rate, verbosity drift, self-preference delta, reasoning-limit agreement on the hardest stratum), bound the noise (run-to-run variance plus sampling error define the minimum meaningful score difference, published next to every judge-fed comparison), and write the promotion decision.

The evidence is blunt. Strong judges reach over 80% agreement with human preferences, the same level humans reach with each other, so a judge at 80% agreement with a panel that agrees 81% with itself is calibrated, not broken. The failure modes to probe are position, verbosity, self-enhancement, and limited reasoning on hard tasks, and the instrument breaks first in the hardest stratum. Recalibration is triggered, not spot-checked: the judge model changes (including provider-forced upgrades), the prompt or rubric changes, the task distribution being graded changes, or the candidate model family changes. The sample is the honest price of trusting a model's opinion, not the API call. Calibration bounds a judge; it never makes it deterministic, so reproducible gates stay on execution-based grading.

The synthesis with [[an-llm-judge-advises-while-deterministic-checks-decide|the sampled judge evergreen]] is a two-layer answer. That note rules the deterministic layer as the decider and the judge as an advisor; [[notes-on-calibrating-your-llm-judge-before-it-gates-anything|the new source]] adds the precision ceiling that decides which decisions the judge gates at all: only those whose required precision its measured agreement supports, everything else reporting as telemetry. Together, deterministic checks keep the hard layer, the calibrated judge takes over the open-ended slice it was measured for, and the dated calibration is the gate that makes the split honest rather than a matter of taste. (see: [[an-llm-judge-advises-while-deterministic-checks-decide|an LLM judge advises while deterministic checks decide]])

Run the audit sample this week, and before letting a judge gate anything, write the promotion decision: which decisions it may gate, which it may only report, and the recalibration triggers that revoke it the day the instrument changes.

## Where it comes from

- [[notes-on-calibrating-your-llm-judge-before-it-gates-anything|Calibrating your LLM judge before it gates anything]]

## What this builds on

- [[an-llm-judge-advises-while-deterministic-checks-decide|An LLM judge advises while deterministic checks decide]]

## How it relates

- Extends [[uncalibrated-judges-may-comment-but-must-never-block-the-merge|Uncalibrated judges may comment but must never block the merge]]: A builds on B’s calibration/promotion gate by adding the precision ceiling: the judge may gate only decisions within the precision its measured agreement supports.
- Extends [[judge-validation-is-a-recurring-per-change-gate-not-a-launch-check|Judge validation is a recurring per-change gate plus a drift loop, not a launch check]]: Note A builds on Note B’s recurring validation/drift-gate framing and adds a new precision-ceiling condition for which decisions the judge may gate.
- Extends [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]: Note A builds on Note B's calibration/re-calibration claim and adds a new gating condition: the judge may gate only decisions whose required precision its measured agreement supports.
