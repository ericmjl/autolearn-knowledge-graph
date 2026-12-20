---
type: "source-note"
title: "Notes on: How to read and interpret classical LLM metrics vs. LLM-judge metrics?"
raw: "how-to-read-and-interpret-classical-llm-metrics-vs-llm-judge-metrics"
url: "https://scorable.ai/post/llm-metrics-how-to-interpret-results"
created_at: "2026-12-20T10:02:45Z"
updated_at: "2026-12-20T10:02:45Z"
---

# Notes on: How to read and interpret classical LLM metrics vs. LLM-judge metrics?

- Source: [[how-to-read-and-interpret-classical-llm-metrics-vs-llm-judge-metrics]]
- Link: <https://scorable.ai/post/llm-metrics-how-to-interpret-results>

## What it says

Scorable's Ari Heljakka lays out the case for treating a calibrated LLM-as-judge as the production gate: classical metrics (ROUGE, BERTScore, F1) only measure surface form, while only a judge reads the output the way a reviewer would. Calibration makes this measurable rather than a matter of faith: humans label a 50-200 example gold set against the rubric, the judge is tuned until Cohen's kappa clears a bar (e.g. >0.8), and the loop re-measures on a cadence - a 50-example subset rescored monthly, a 100-200 example human re-check quarterly, a weekly sample of 20 production outputs for variance. Judge drift is tracked apart from application drift with a held-out golden set scored by the same judge version, and thresholds are anchored to user-visible outcomes rather than absolute numbers.

## Claims drawn from this source

- **Classical metrics measure surface form; they cannot measure correctness or faithfulness.** Lexical metrics (BLEU, ROUGE) penalise valid paraphrases, semantic metrics (BERTScore) score fluent hallucinations highly, and F1 hides class imbalance; none measure factuality or task success.
- **Calibration gold sets run 50 to 200 human-judged examples.** Have humans judge a representative sample of 50-200 examples using the same rubric the judge uses, then measure Cohen's kappa or percent agreement before deploying.
- **An automated loop tunes the judge until agreement clears a bar.** Let an automated calibration loop tune the judge prompt, few-shot examples, and threshold until agreement clears a floor you set (e.g. kappa > 0.8 or 0.85).
- **Drift is measured by monthly and quarterly re-scoring of the calibration dataset.** Rescore a 50-example subset of the calibration dataset monthly with the current judge version to measure deviation; once per quarter, rescore a 100-200 example (or 25-50 example) representative sample by hand against the same judge version and recalibrate if agreement falls below baseline.
- **Judge drift is isolated from application drift with a held-out golden set scored by the same judge version.** Distinguish application drift (outputs genuinely changed) from judge drift (rubric or model changed without the application changing); use a held-out golden set scored monthly by the same judge version to isolate judge drift.
- **A weekly sample of 20 production outputs catches failure modes the scorecard misses.** Use human review of a weekly sample of 20 production outputs, compared back to the calibration set, to validate the judge still encodes the definition of quality.
- **Thresholds are tied to user-visible outcomes, not absolute scores.** Tie thresholds such as 'no more than 5% of traffic below faithfulness 0.75 over a 24-hour window' to the level observed when the judge agreed with humans at 87% on the calibration set at deployment.
- **All metrics are normalized to 0-1 and the judge is the gate, with classical metrics as the backstop.** Normalize all scores to 0-1 for composability; keep classical metrics as fast pre-filters (malformed JSON, missing citations, banned phrases) and let the calibrated judge carry the open-ended verdict.
