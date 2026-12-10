---
type: "source-note"
title: "Notes on: LLM-as-a-Judge: Consistency Is Not Validity"
raw: "llm-as-a-judge-consistency-is-not-validity"
url: "https://aidevbuilds.hashnode.dev/llm-judge-consistency-is-not-validity"
created_at: "2026-12-10T21:02:47Z"
updated_at: "2026-12-10T21:02:47Z"
---

# Notes on: LLM-as-a-Judge: Consistency Is Not Validity

- Source: [[llm-as-a-judge-consistency-is-not-validity]]
- Link: <https://aidevbuilds.hashnode.dev/llm-judge-consistency-is-not-validity>

## What it says

The author argues that consistency is not validity for an LLM judge: a judge can reproduce its own verdicts run after run and still be wrong. He groups the published guidance on where human ground truth enters the evaluation loop into four entry points: criteria (who defines what good means), judge validation (a held-out human-labelled set with a chance-corrected metric), estimation (correcting the reported pass rate with a small labelled sample), and re-validation (what makes you check again). The piece's practical view: re-validation is the entry point skipped most often, because it is the only one that has to keep happening after the first release.

## Claims drawn from this source

- **Repeated scores can coexist with severe bias.** A 2026 preprint on judge reliability ran 21 judge models through roughly 541,000 judgments; Qwen 3 8B reproduced its scores almost perfectly (test-retest reliability 0.992, Krippendorff's alpha) while leaning toward one answer slot by about 19 percentage points.
- **Chance-corrected agreement is the more informative metric.** The ACL 2025 Judging the Judges paper compared thirteen judges against humans: two humans agreed at a chance-corrected level of 0.96 (Scott's pi), 70B Llama-3 reached 0.88 and GPT-4 Turbo 0.87, while the small Llama-3 8B scored 0.59 despite raw percent agreement well above 80%. Chance-corrected agreement trails exact-match agreement by 33 to 41 points on MT-Bench, and judge rankings shift by as many as 14 places across benchmarks.
- **Judge validation sizes the held-out set per failure mode.** Microsoft Learn suggests 50 to 100 expert-labelled interactions with a kappa above 0.7 treated as good agreement; the Hamel Husain guide points to about 100 examples per failure mode and cautions that under 60 examples the uncertainty is too large to conclude much; the FAQ says 100 to 200 per failure mode.
- **A single domain expert, not a committee, labels the set.** The FAQ recommends a single domain expert for most small to medium companies rather than a committee; the guide is blunt that a developer standing in for the expert is a common way to go wrong.
- **Re-validation triggers come from change, not the calendar.** The guide's advice is to repeat validation after a model update, and the FAQ suggests rerunning error analysis on production traces every few weeks, a natural moment to recheck the judge as well. Models change under fixed names: a 2023 study found GPT-4 falling from 84% to 51% on prime-number identification across three months under the same name.
- **A judge upgrade is a schema migration.** The author's view: a judge swap or silent upgrade changes the instrument, so it should be gated like a schema migration with a human re-check before the new scores are accepted. Cheap form: cases where the judge and humans disagree on the sampled set become the next review queue, and the Microsoft Learn module runs several judges and sends disagreement cases to a human.
- **Estimation has a hard bound at the frontier.** Prediction-powered inference and the AutoEval Done Right follow-up report effective human sample sizes up to 50% larger than the labels alone provide, while remaining unbiased. But an ICLR 2025 paper proves that when the judge is no more accurate than the model being judged, no debiasing method can cut the number of human labels by more than half.
- **Error analysis dominates development time.** The FAQ's authors report spending 60 to 80% of development time on error analysis and evaluation, and the FAQ sets a minimum of 100 traces for error analysis, to be continued until new traces stop revealing new failure modes.
