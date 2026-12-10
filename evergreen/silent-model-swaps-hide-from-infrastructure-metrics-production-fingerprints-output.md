---
type: "evergreen"
title: "Silent model swaps hide from infrastructure metrics; production fingerprints output distributions"
created_at: "2026-12-10T02:11:40Z"
updated_at: "2026-12-10T02:11:40Z"
inputs: ["notes-on-model-fingerprinting-detecting-silent-provider-side-llm-swaps-before-they-wreck-your", "monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest"]
provenance_urls: ["https://tianpan.co/blog/2026/04/10/model-fingerprinting-detecting-silent-llm-swaps", "https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression", "https://aitechconnect.in/tips/production-drift-detection-llm-evals", "https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/", "https://www.evidentlyai.com/blog/how-to-align-llm-judge-with-human-labels", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4"]
refutation_status: "untested"
answers_questions: ["How should you detect drift from a provider silently swapping the model behind a stable alias, beyond kappa and PSI on the judge?"]
---

# Silent model swaps hide from infrastructure metrics; production fingerprints output distributions

Agent synthesis

Silent provider-side model swaps hide from code-level and infrastructure monitoring, so production detection must fingerprint output distributions, not status codes. An update can change a model's behavior with no API changelog or notification, while latency, error rates, and schema validation all stay green; the April 2025 GPT-4o regression shipped this way, and a Stanford/Berkeley comparison of March vs. June 2023 GPT-4 logged prime number identification accuracy falling from 84% to 51% and directly executable code output from 52% to 10% under the same model ID. The mechanism behind detection is distributional, not per-output: single responses are too noisy at temperature > 0, so reliable fingerprinting aggregates over 50 or more samples per probe set. In [[notes-on-model-fingerprinting-detecting-silent-provider-side-llm-swaps-before-they-wreck-your|the fingerprinting source]], three continuous production signals carry the detection gain: KL divergence on output length (25-token histogram buckets against a 7-day rolling baseline, alert at KL >= 0.15, roughly 87% correlation with user-perceived quality drops, 8-12 day lead time, ~$0.02/day), embedding centroid drift (daily embeddings reduced via PCA to 64 dimensions, cosine < 0.82 against baseline, roughly 11 day lead, 7% false positive rate, ~$0.30/day), and refusal rate fingerprinting (refusal frequency by category, alert on changes exceeding 5 percentage points over the 7-day baseline, the fastest signal at 3-5 day lead, ~2% false positive rate). In [[monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|the sampled drift evergreen]], kappa and PSI cover the judge-specific half of the same problem: re-run the judge against a frozen human-labelled set, pin and log the judge model's snapshot ID, and fire re-calibration on evidence rather than on a date. The fingerprint signals cover the model-side half, and a judge that drifts in kappa cannot see a swap under a byte-identical prompt. Run at least one distributional fingerprint signal alongside the kappa/PSI loop, alert on KL >= 0.15 or cosine < 0.82 or a refusal-rate delta above 5 points, and pin the snapshot ID for whatever model produced the outputs.

## Where it comes from

- [[notes-on-model-fingerprinting-detecting-silent-provider-side-llm-swaps-before-they-wreck-your|Model Fingerprinting: Detecting Silent Provider-Side LLM Swaps Before They Wreck Your Evals - TianPan.co]]

## What this builds on

- [[monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Production judges drift silently, so detection and recalibration run on evidence]]
