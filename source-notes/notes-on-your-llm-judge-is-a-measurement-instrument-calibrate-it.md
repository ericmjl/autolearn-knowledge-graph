---
type: "source-note"
title: "Notes on: Your LLM Judge Is a Measurement Instrument. Calibrate It."
raw: "your-llm-judge-is-a-measurement-instrument-calibrate-it"
url: "https://formation.dev/blog/llm-judge-calibration-evaluation-drift"
created_at: "2027-01-02T02:03:26Z"
updated_at: "2027-01-02T02:03:26Z"
---

# Notes on: Your LLM Judge Is a Measurement Instrument. Calibrate It.

- Source: [[your-llm-judge-is-a-measurement-instrument-calibrate-it]]
- Link: <https://formation.dev/blog/llm-judge-calibration-evaluation-drift>

## What it says

Formation argues that an LLM judge is a measurement instrument that must stay versioned and calibrated, and lays out the mechanics of sampling, bias measurement, and recalibration cadence for production judge use. The article splits evaluation into three layers (deterministic checks on all traffic, a judge for the subjective residue, and periodic human labels) and gives the math and operational discipline needed to keep judge scores trustworthy as traffic, generator, and judge all drift.

## Claims drawn from this source

- **A judge is one of three layers.** Deterministic checks cover objectively verifiable criteria on every trace; the judge handles the subjective residue (faithfulness, helpfulness); periodic human labels check the judge itself. Proposing a judge without saying how it is validated adds an unmeasured dependency.
- **Sample size depends on prevalence and judge recall.** For a failure occurring in fraction p of a segment with judge recall r, P(detect) = 1 - (1 - p*r)^n. When p*r is small, detection depends roughly on n*p*r, so halving prevalence or recall requires roughly doubling the sample for the same detection probability.
- **Keep four numbers separate for judged volume.** The configured sample rate, the eligible traffic it applies to (traces that passed deterministic checks), the judge provider's rate limit, and the worker pool throughput. Achieved judged volume is the configured rate applied to eligible traffic, capped by whichever of the last two binds first; if the rate limit binds at peak, the sample skews toward off-peak traffic, so judged-item counts per segment should be monitored.
- **Calibration must continue even when the judge is pinned.** Traffic keeps moving; new product areas, document sets, and question types erode agreement without any change to the judge. Tie the cadence to how quickly those inputs change and relabel after events such as a generator model change or a large documentation update, never only at fixed calendar dates.
- **Judge changes are a schema migration.** Changing any of the judge model version, prompt, rubric, decoding settings, or output parsing code, or a provider repointing an alias, can change the instrument and shift comparability with historical scores. Treat it like a migration: pin exact dated model versions instead of aliases, store the version identifier with every score, run old and new judges in parallel for an overlap period on a frozen human-labeled set and recent traffic, compare precision and recall per criterion and segment, and use the overlap results to decide whether thresholds and alerts still hold.
- **Judge biases are measurable against human labels.** Zheng et al. (2023) and Wang et al. (2023) showed position, verbosity, and self-preference bias in 2023-era judges; Wang et al. found Vicuna-13B could beat ChatGPT on 66 of 80 queries after response order was swapped. For your own judge, measure both-orderings for pairwise verdicts, check whether judge scores correlate with answer length more strongly than human scores do, use a different model family than the generator or measure same-family scoring, and rerun the judge to measure self-agreement.
