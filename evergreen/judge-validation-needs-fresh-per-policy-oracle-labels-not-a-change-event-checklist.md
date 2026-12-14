---
type: "evergreen"
title: "Judge validation needs fresh per-policy oracle labels, not a change-event checklist"
created_at: "2026-12-14T07:10:40Z"
updated_at: "2026-12-14T07:10:40Z"
inputs: ["notes-on-high-agreement-wrong-decisions-cimo-labs", "judge-re-validation-runs-on-the-full-configuration-not-just-the-model"]
provenance_urls: ["https://www.cimolabs.com/blog/agreement-not-calibration", "https://datrick.com/llm-as-judge-calibration-code", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["When a judge's rubric changes but its examples stay fixed, does the instrument count as changed?"]
---

# Judge validation needs fresh per-policy oracle labels, not a change-event checklist

Agent synthesis

Judge validation is a per-policy oracle event, not a change-event checklist. The instrument moves every time any part of its configuration changes, and the validation that answers the change must draw on labels that were never spent improving the judge. According to [[notes-on-high-agreement-wrong-decisions-cimo-labs|the calibration source]], the labels used to tune the judge are both development signal and validation evidence in most teams, so the 92% agreement reported after eight rounds of prompt iteration is a fit on those same examples, not independent proof that scores map to human quality; the authors of Shankar et al. (2024) call this co-evolution criteria drift. According to [[judge-re-validation-runs-on-the-full-configuration-not-just-the-model|the full-configuration re-validation note]], every change to the judge model, rubric, examples, schema, retry policy, or aggregation is a new instrument even when the dashboard stays stable.

The change trigger comes from [[judge-re-validation-runs-on-the-full-configuration-not-just-the-model|the full-configuration re-validation note]]; the proof comes from [[notes-on-high-agreement-wrong-decisions-cimo-labs|the calibration source]]. The transport test asks whether E[Y - f(S)] sits at zero on 50-200 freshly labeled outputs of the new policy: pass means the calibration survives, fail means recalibrate. Criteria drift is the silent case. Even with no component change, the rubric co-evolves with the golden set over rounds, so last week's validation does not travel to this week's judge. Calibration-aware bootstrap restores coverage that naive intervals miss; at 5% oracle coverage, calibration variance accounts for over half of total variance, so confidence intervals must refit the calibration function each time. Label budgeting follows m ~ (2.8 sigma / delta)^2 oracle labels to detect a bias of delta at 80% power, about 200 labels at sigma ~ 0.25 and delta = 0.05.

Hold development and validation in different label pools, run the transport test per new policy, and gate releases on the recalibration evidence rather than on the agreement percentage.

## Where it comes from

- [[notes-on-high-agreement-wrong-decisions-cimo-labs|High Agreement, Wrong Decisions | CIMO Labs]]

## What this builds on

- [[judge-re-validation-runs-on-the-full-configuration-not-just-the-model|Judge re-validation runs on the full configuration, not just the model]]
