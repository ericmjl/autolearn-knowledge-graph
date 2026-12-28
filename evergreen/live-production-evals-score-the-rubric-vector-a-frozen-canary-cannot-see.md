---
type: "evergreen"
title: "Live production evals score the rubric vector a frozen canary cannot see"
created_at: "2026-12-28T00:09:33Z"
updated_at: "2026-12-28T00:09:33Z"
inputs: ["notes-on-llm-benchmarks-vs-production-evals-in-2026-why-public-scores-mislead", "a-fixed-canary-with-a-pinned-cross-provider-judge-isolates-silent-provider-swaps"]
provenance_urls: ["https://futureagi.com/blog/llm-benchmarks-vs-production-evals-2026/", "https://dev.to/gabrielanhaia/your-llm-got-quietly-dumber-last-week-your-dashboards-have-no-idea-573b", "https://www.shipwithjev.com/blog/judge-drift-monitoring", "https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression", "https://tianpan.co/blog/2026/04/10/model-fingerprinting-detecting-silent-llm-swaps", "https://aitechconnect.in/tips/production-drift-detection-llm-evals", "https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/", "https://www.evidentlyai.com/blog/how-to-align-llm-judge-with-human-labels", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4"]
refutation_status: "untested"
answers_questions: ["How does an online eval on live traffic judge against a multi-axis rubric complement a fixed canary that misses template and corpus drift?"]
---

# Live production evals score the rubric vector a frozen canary cannot see

Agent synthesis

Live production evals score the multi-axis rubric that a frozen canary is blind to: groundedness, refusal calibration, tool-call accuracy, trajectory efficiency, format compliance, safety, and tone, applied to real traffic at the user's actual distribution instead of one fixed prompt. According to [[notes-on-llm-benchmarks-vs-production-evals-in-2026-why-public-scores-mislead|the production-evals source]], a production eval has six parts: a private prompt set of 500-1,500 stratified prompts, expected outputs or rubrics, 50-100 adversarial probes, synthetic long-tail edge cases, per-rubric scoring, and a per-model rerun on every swap.

The canary in [[a-fixed-canary-with-a-pinned-cross-provider-judge-isolates-silent-provider-swaps|the canary evergreen]] watches one fixed prompt through the production model path every few minutes, with a pinned cross-provider judge and a rolling window that treats two consecutive failing runs as signal. A drop on one model ID stays attributable to one artifact, but fixed prompts cannot see drift in the team's own prompt templates, the retrieval corpus, or the user query distribution. The online eval closes that blind spot with span-attached scoring of real traces.

The synthesis the two inputs together make is a split of two questions: the canary answers whether something moved, and the online eval answers whether the system is actually good for the workload. According to [[notes-on-llm-benchmarks-vs-production-evals-in-2026-why-public-scores-mislead|the production-evals source]], the domain reproduction is hand-curated production traces expanded by synthetic generation with evolutions to 1,000-2,000 variants, filtered at 30-50% rejection, plus 50-100 adversarial probes covering safety, jailbreak, prompt injection, PII extraction, and policy violations, for a combined 1,500-2,500 prompt set that is version-controlled and contamination-tracked. A model swap ships on the live signal: 5-10% of traffic routed to the candidate for 1-2 weeks, watching span-attached eval scores, latency, cost, and user feedback, with per-rubric pass rates compared against the incumbent rather than an aggregate.

Pin the canary per model ID and let the alert fire first, then run the online eval on live traffic and route a small slice to the candidate before shipping. The canary is the tripwire; the online eval is where the observability stack becomes load-bearing.

## Where it comes from

- [[notes-on-llm-benchmarks-vs-production-evals-in-2026-why-public-scores-mislead|LLM Benchmarks vs Production Evals in 2026: Why Public Scores Mislead]]

## What this builds on

- [[a-fixed-canary-with-a-pinned-cross-provider-judge-isolates-silent-provider-swaps|A fixed canary with a pinned cross-provider judge isolates silent provider swaps]]
