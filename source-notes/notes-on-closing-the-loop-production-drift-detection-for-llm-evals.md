---
type: "source-note"
title: "Notes on: Closing the Loop: Production Drift Detection for LLM Evals"
raw: "closing-the-loop-production-drift-detection-for-llm-evals"
url: "https://aitechconnect.in/tips/production-drift-detection-llm-evals"
created_at: "2026-12-07T07:01:33Z"
updated_at: "2026-12-07T07:01:33Z"
---

# Notes on: Closing the Loop: Production Drift Detection for LLM Evals

- Source: [[closing-the-loop-production-drift-detection-for-llm-evals]]
- Link: <https://aitechconnect.in/tips/production-drift-detection-llm-evals>

## What it says

Production quality drifts silently even when no code changes: the model behind a stable alias can move, traffic diverges from the golden set, context rots as the product grows around the model, and tool dependencies shift. The authors argue that continuous monitoring is a different discipline from CI evals, and that the practical backbone is a stratified sample of live traffic scored by a calibrated LLM judge against a frozen baseline, with a statistical test (a two-proportion comparison or CUSUM) to separate a real regression from sampling noise, PSI on key input features to catch distribution shift before scores fall, a re-run of the judge against the frozen human-labelled calibration set with Cohen's kappa tracked to catch judge drift and compression, and a standing 2-4 week golden-set refresh cadence plus a quarterly audit that prunes examples no longer representative of real traffic.

## Claims drawn from this source

- **Drift happens with zero code changes.** A provider updates the model behind a stable alias, real traffic diverges from the golden set, the surrounding product changes what the model sees, or a tool dependency shifts; a model ID like claude-opus-4-5-20251101 names an exact dated snapshot while an undated alias resolves to the newest snapshot in the family.
- **Production monitoring is a different discipline from CI evals.** CI catches regressions the team introduced; production monitoring catches regressions that happened to the team, such as a silently swapped model, shifted user behaviour, or a moved dependency.
- **Score live traffic with a stratified sample.** Flat random sampling lets rare, high-severity failure patterns hide inside a stable aggregate; over-sample new intents, low-confidence outputs, retries, escalations, and recently changed code paths, and judge every turn for low-volume or high-stakes flows.
- **Test regressions statistically, not by eyeballing dashboards.** A two-proportion significance test against a frozen baseline window with a pre-agreed threshold and minimum sample size beats reacting to every dip; a CUSUM chart flags a sustained shift earlier.
- **Watch PSI on input features before scores drop.** The Population Stability Index on features like query length, intent label distribution, or retrieved-document identity, with a 0.10-to-0.25 band, gives an early warning that golden-set coverage is ageing even while judge scores hold steady.
- **Track the judge itself, not just the system under test.** Judge drift, score compression, and re-emerging verbosity bias all degrade a judge that was calibrated once; the defence is to re-run the judge against the frozen human-labelled calibration set on a schedule and watch Cohen's kappa move. Log the judge model's exact snapshot ID with every production score.
- **Refresh the golden set on a standing cadence.** A lightweight review every two to four weeks pulls in cases where a human overturned the judge or a user complained, and a deeper quarterly audit prunes examples no longer representative of real traffic or current policy so the suite does not accumulate dead weight.
- **Wire incident capture into the monitoring loop.** When a statistically significant regression alert fires, the on-call engineer's next action is adding the flagged transcripts to a review queue for the next golden-set refresh rather than just fixing the immediate symptom.
