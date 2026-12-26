---
type: "source-note"
title: "Notes on: GitHub - sean-mas/llm-judge-reliability: Three LLM judges measured against human expert labels on FaithBench. Chance correction removes about 34 points of the agreement the field reports, all three land below a rule that flags every summary unread, and across a 40.6-point band of release thresholds every judge ships what the human labels would block."
raw: "github-sean-mas-llm-judge-reliability-three-llm-judges-measured-against-human-expert"
url: "https://github.com/sean-mas/llm-judge-reliability"
created_at: "2026-12-26T03:02:39Z"
updated_at: "2026-12-26T03:02:39Z"
---

# Notes on: GitHub - sean-mas/llm-judge-reliability: Three LLM judges measured against human expert labels on FaithBench. Chance correction removes about 34 points of the agreement the field reports, all three land below a rule that flags every summary unread, and across a 40.6-point band of release thresholds every judge ships what the human labels would block.

- Source: [[github-sean-mas-llm-judge-reliability-three-llm-judges-measured-against-human-expert]]
- Link: <https://github.com/sean-mas/llm-judge-reliability>

## What it says

The study pre-registered the measurement of three LLM judges (a paid frontier API, a hosted open-weight model, and the same model class on local hardware, roughly 6x apart in scale) against human expert annotations in FaithBench (Bao et al., NAACL 2025). Seven thousand and twelve judgments were cached, cached, and the test split was read exactly once in a verifiable git history. The central finding: for any release-gate threshold between 28.0% and 68.6%, all three judges ship releases that the human labels would have blocked. The gap is not threshold placement but detection: the judges flag 19.6%, 28.0% and 21.1% of items against a reference unfaithful rate of 68.6%, and within the 40.6-point band no threshold brings the two decisions together.

## Claims drawn from this source

- **No plausible release threshold separates the judges from human labels.** For any release-gate threshold between 28.0% and 68.6%, all three judges ship a release the human labels would have blocked. The band is 40.6 percentage points wide and contains essentially every threshold a team would plausibly pick.
- **Judges miss most unfaithful items.** All three judges flag only 19.6%, 28.0% and 21.1% of items against a reference unfaithful rate of 68.6%. Detection stays low even on the benchmark's least-doubtful category: 29% to 39% of the items human annotators marked Unwanted, the most severe of the four levels and the largest group in the split at 290 items.
- **Chance correction removes about a third of reported agreement.** Chance correction removes 33.7 to 35.2 points. Raw agreement near 47% becomes a kappa near 0.13, and a rule that answered unfaithful to every item without reading it would score 68.6% raw agreement while kappa stays exactly zero. The human annotators agree with each other 82.0% of the time.
- **Errors are asymmetric.** Specificity runs from 0.868 to 0.930 and sensitivity from 0.253 to 0.349. The judges rarely raise a false alarm and miss roughly seven tenths of what a gate exists to catch, so a single accuracy figure averages two opposite behaviors and reports neither.
- **Deployment tier does not predict agreement.** Every paired bootstrap difference across the three tiers contains zero; none of the intervals is tight enough to claim the tiers are equivalent, so the study does not detect a difference and does not report one that is not there.
- **Analyst binarization choices move kappa as much as judge choice.** Regrouping the identical judgments under FaithBench's other two binarization schemes moves kappa by up to 0.069, against a largest spread across tiers within one scheme of 0.065, so every statistic is reported under all three schemes.
- **The freeze is verifiable and reproducible.** Fourteen falsifiable predictions were frozen in commit 6892799 before the test split was read in 23c0610; the diff shows only the verdict column was added. Every judgment row carries prompt version and rubric hash, all rows agree on ('v0.2', '3b14635aa1c3eecd'), requested and served model strings match, and analysis/ci_gate.py re-derives every headline number on every push with no API keys.
- **Operational costs differ across tiers.** The local tier is about four times slower per judgment, and the paid tier emits roughly a third of the output tokens for a statistically indistinguishable verdict while giving 0.5% unparseable responses against 2.9% and 2.5% for the other tiers. Tier 1 cost 22.21 USD measured from the provider console against 22.21 USD listed cost of 23.51 USD arithmetic, a 5.5% residual.
