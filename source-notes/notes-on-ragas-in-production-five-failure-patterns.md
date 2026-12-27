---
type: "source-note"
title: "Notes on: RAGAS in production: five failure patterns"
raw: "ragas-in-production-five-failure-patterns"
url: "https://perun.au/insights/ragas-production/"
created_at: "2026-12-27T01:02:55Z"
updated_at: "2026-12-27T01:02:55Z"
---

# Notes on: RAGAS in production: five failure patterns

- Source: [[ragas-in-production-five-failure-patterns]]
- Link: <https://perun.au/insights/ragas-production/>

## What it says

This Perun Engineering article walks through five production failure patterns that make RAGAS evaluation misleading. The first: faithfulness scores are not comparable across judge models, so a judge swap or a provider silently upgrading a model alias shifts scores without any change to the RAG system, and a step change can cross a CI gate threshold. The second: context precision and recall silently shift when the chunking strategy changes, because the chunk is the retrieval unit. The third: five metrics each calling the judge independently drive nightly suites into 20,000-30,000 judge calls over 2,000 examples, turning a fast CI gate into an overnight batch job. The fourth: LLM-judge sampling variance produces self-disagreeing runs on unchanged inputs, so a PR can pass or fail on one run. The fifth: answer relevancy penalizes correct, narrowly-scoped answers that decline unanswerable sub-questions.

## Claims drawn from this source

- **Judge model swaps invalidate faithfulness comparisons.** A faithfulness score of 0.85 computed with one judge is not comparable to 0.85 from a different judge, because the two judges decompose claims differently and apply different strictness to what counts as supported by context.
- **Remediation: pin the judge and recalibrate on every swap.** Pin the exact judge model version in the Faithfulness(llm=...) configuration, not an alias; re-run the suite with the new judge against a fixed regression set; store the judge identifier alongside every recorded score; flag cross-judge comparison as invalid.
- **Chunking changes invalidate context precision and recall.** Moving from 512-token to 256-token chunks redefines what a retrieved context unit is, so metrics respond mechanically to chunk size rather than retrieval quality; record chunking config as metadata on every run and treat chunk changes like judge changes.
- **Chunking-invariant supplementary metric.** Total unique tokens retrieved that overlap with the ground-truth answer span is named as a chunking-invariant supplement alongside the standard RAGAS scores.
- **Independent judge calls per metric explode cost.** A 2,000-example suite with 5 metrics and 2-3 judge calls per example per metric results in 20,000-30,000 judge API calls per run; cure is a 100-300 example CI subset, concurrency via run_config, and a cheaper judge for gating runs.
- **Non-deterministic judge scoring.** Same inputs can produce different faithfulness or relevancy scores across runs; set temperature 0 and run 3-5 repetitions, with the gate threshold on the lower bound of the observed distribution and the comparison on the mean across repetitions.
- **Answer relevancy penalizes well-calibrated scoped answers.** Narrowly-scoped answers that decline unanswerable sub-questions produce narrower reverse-generated questions, lowering embedding similarity, so relevancy misfires; cross-reference low relevancy against faithfulness before treating it as a defect.
