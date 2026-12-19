---
type: "evergreen"
title: "Golden-set CI gates and production sampling keep judges honest"
created_at: "2026-12-19T20:12:38Z"
updated_at: "2026-12-19T20:12:38Z"
inputs: ["notes-on-llm-evals-analytics-metrics-tools-best-practices-for-ai-quality-dbt-paradime", "calibrated-judges-not-trusted-ones-keep-evaluation-honest"]
provenance_urls: ["https://www.paradime.io/guides/llm-evals-analytics-guide", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What triggers a golden-set refresh once a production judge is calibrated — what signal says the judge has drifted from human agreement, and how often?"]
---

# Golden-set CI gates and production sampling keep judges honest

Agent synthesis

Judges need a build-time gate as well as a production loop: golden-dataset evals run on every pull request, scores compare against the stored baseline, merges block below the pass threshold, and 10-20% of production outputs stay sampled for ongoing checks. The build-time half lives in [[notes-on-llm-evals-analytics-metrics-tools-best-practices-for-ai-quality-dbt-paradime|the Paradime evals guide]]: development samples 100% of outputs, pre-production CI/CD runs the golden dataset plus a representative sample, and production samples 10-20%, with warning, alert, and drift alerts that fire on threshold crossings and standard-deviation surprises. A golden set of 200-500 examples with version control is the unit of the baseline; intentional changes increment the version and move the comparison with them. In [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|the calibration-gate evergreen]], the judge needs a human-labels calibration before it sits on a gate and a re-check after every upgrade, with the golden set refreshed from real production failures. Between the two, a regression dies at the merge instead of reaching users, and the shipped judge keeps watching drift in production (see: [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|calibration must be re-checked after every upgrade]]). Run golden-dataset evals on every prompt, model, or pipeline change and wire the drift alert to the same baseline.

## Where it comes from

- [[notes-on-llm-evals-analytics-metrics-tools-best-practices-for-ai-quality-dbt-paradime|LLM Evals Analytics: Metrics, Tools & Best Practices for AI Quality | dbt™ | Paradime]]

## What this builds on

- [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]
