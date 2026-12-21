---
type: "source-note"
title: "Notes on: Evaluation framework: Implementation | Vuihoc.AI"
raw: "evaluation-framework-implementation-vuihoc-ai"
url: "https://vuihoc.ai/case-studies/eval-framework/implementation/"
created_at: "2026-12-21T01:03:26Z"
updated_at: "2026-12-21T01:03:26Z"
---

# Notes on: Evaluation framework: Implementation | Vuihoc.AI

- Source: [[evaluation-framework-implementation-vuihoc-ai]]
- Link: <https://vuihoc.ai/case-studies/eval-framework/implementation/>

## What it says

A production personal eval framework built in one 10-hour sprint: a stratified 192-case eval set (93 dev, 99 frozen holdout), a 6-model bake-off that picks the production judge, an LLM-as-judge scorer that replaces strict substring matching, and a weekly drift monitor that alerts on a 5pp regression.

## Claims drawn from this source

- **Productionize-by-measurement: pick the judge with a holdout, not reputation.** A 6-model bake-off (Claude Haiku 4.5, Sonnet 4.6, Opus 4.7, Grok 4-fast-reasoning, Grok 4.3, GPT-5.4-mini, Gemini 2.5 Flash) scored 93 dev cases stratified across 5 buckets x 3 languages; the holdout-99 is FROZEN and reserved for the one-pass final decision.
- **LLM-as-judge beats strict substring on multi-valid-output tasks.** The scorer (Grok 4.3 default) replaces strict substring on multi-valid-output tasks and verified a +19.2pp accuracy gap on holdout-99 (99.0% LLM-judge vs 79.8% strict).
- **Cost: $0.61/mo at audit volume.** The production judge (Grok 4.3) won Knowledge-Audit at 99.0% on holdout-99 and runs at $0.61/mo at audit volume.
- **Bootstrap CI 1000 resamples + pairwise Cohen's kappa for correlated-bias detection.** Every bake-off run records a 95% bootstrap CI (1000 resamples) and a pairwise Cohen's kappa matrix across judges; the kappa matrix revealed that ensembles should avoid same-family pairs, an insight aggregate accuracy would not surface.
- **Verdict caching by (finding hash, case id) makes re-runs free.** The LLM-judge verdict is cached by (sha256(finding_json), case_id), so re-runs across prompt iteration loops cost nothing.
- **Weekly drift cron with a frozen-subset holdout and a P0 alert on regression.** A weekly launchd drift cron re-verifies the production judge on a holdout-30-sample subset and fires a Telegram P0 alert on a >=5pp regression; the drift cron queries the last 4 weeks of eval_runs in milliseconds via a (task_name, judge_model, run_type, finished_at) index.
- **Tamper-evident holdout log.** The final-decision run appends (sha, judge, run_id) to holdout-runs.log, which is tamper-evident, appended only after the guard passes.
