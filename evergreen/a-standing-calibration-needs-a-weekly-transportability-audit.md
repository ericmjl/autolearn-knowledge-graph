---
type: "evergreen"
title: "A standing calibration needs a weekly transportability audit"
created_at: "2026-12-10T08:15:51Z"
updated_at: "2026-12-10T08:15:51Z"
inputs: ["notes-on-calibrating-llm-judges-to-business-value-cimo-labs", "semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check"]
provenance_urls: ["https://cimolabs.com/blog/calibrating-judges-to-business-value", "https://www.desplega.ai/blog/deep-dive-ai-agent-quality-gates", "https://arxiv.org/html/2609.31937v1", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["How do you keep a calibrated semantic judge calibrated as the task distribution drifts?"]
---

# A standing calibration needs a weekly transportability audit

Agent synthesis

Calibration is a launch condition, not a standing one. A gate's semantic judge must hold its mapping to the business outcome as the task mix, users, model version, and acceptance policy move. The mechanism comes from [[notes-on-calibrating-llm-judges-to-business-value-cimo-labs|the calibration source]]: score broadly with the judge, label a 5-25% slice with the oracle, learn an isotonic mapping from score to outcome, and propagate both evaluation variance and calibration variance into the interval, so each estimate lands on the business-outcome scale instead of on the judge's raw scale. In [[notes-on-calibrating-llm-judges-to-business-value-cimo-labs|the calibration source]], two judges overconfident by 13 and 24.5 points on the HealthBench meta-evaluation converged to physician ground truth with 5% oracle labels (aggregates 0.692 and 0.685), and on 5,000 Chatbot Arena prompts the same 5% slice yielded 94% pairwise ranking accuracy with confidence intervals that reached roughly 95% actual coverage.

The upkeep half comes from [[notes-on-calibrating-llm-judges-to-business-value-cimo-labs|the calibration source]]: calibration learned on one distribution breaks silently, so a team periodically labels 40-60 fresh samples and runs a transportability audit that grades the confidence interval for the mean gap between calibrated predictions and oracle labels against a margin declared in advance (delta_max, in business-outcome units, with 0.05 on a 0-1 scale as the worked example). The verdict is explicit: PASS inside the margin, FAIL outside it, INCONCLUSIVE straddling the boundary, and NOT_GRADED when the margin is skipped, which is the dangerous version because a monitor with no margin can never fail. A pass needs roughly 20 independent probe prompts; a FAIL sends the team back to 100-200 fresh oracle labels and a refit before the gate ships again.

The boundary of the semantic gate comes from [[semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|the sampled gates note]]: a judge that sits outside the actor, that runs only after the deterministic layer, that emits structured output with an abstain state, and that tracks false accepts and false rejects against a versioned human-labeled set. Neither input certifies that the gate holds next week. The upkeep half and the gate boundary together close that gap: a standing calibration is a claim that drift has not yet broken it, while the audit is the instrument that tests the claim on a weekly cadence instead of after a stakeholder notices a score move.

Declare the margin before the result arrives, audit on a weekly cadence, and treat a FAIL as a blocked gate, not a prompt rewrite.

## Where it comes from

- [[notes-on-calibrating-llm-judges-to-business-value-cimo-labs|Calibrating LLM Judges to Business Value | CIMO Labs]]

## What this builds on

- [[semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|Semantic gates need an independent, calibrated judge, not the actor's own check]]
