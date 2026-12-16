---
type: "evergreen"
title: "Diversity sampling buys breadth where uniform sampling buys fidelity"
created_at: "2026-12-16T08:12:02Z"
updated_at: "2026-12-16T08:12:02Z"
inputs: ["notes-on-before-you-ship-your-agent-a-five-step-path-to-evaluations-you-can-trust-microsoft", "trace-level-evaluation-is-the-only-check-that-catches-lucky-correct-agent-runs", "eval-suites-stay-honest-when-production-failures-feed-back-into-them"]
provenance_urls: ["https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/before-you-ship-your-agent-a-five-step-path-to-evaluations-you-can-trust/4532311", "https://www.langchain.com/articles/llm-evaluation-framework", "https://strandsagents.com/docs/user-guide/evals-sdk/evaluators/faithfulness_evaluator/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/"]
refutation_status: "untested"
answers_questions: ["How should trace-level evaluation sample production traces, and when should step-level metrics be preferred over thread-level outcome checks?"]
---

# Diversity sampling buys breadth where uniform sampling buys fidelity

Agent synthesis

Diversity sampling turns the production trace pool into a usable evaluation corpus when the downstream job is breadth, and uniform sampling stays right when the job is fidelity. The mechanism is a MinHash sketch: the default uniform sample is statistically unbiased but dominated by the common request patterns that make up most of the traffic, so it buries the rare prompts, unusual tool-call sequences, and edge cases that matter most. Farthest-first traversal over the signatures selects a subset that covers as much of the input space as possible, server-side, with zero extra per-token cost and no LLM or embedding calls, completing in under a minute on typical trace pools.

According to [[notes-on-before-you-ship-your-agent-a-five-step-path-to-evaluations-you-can-trust-microsoft|the Foundry source]], on 5,000 WildChat traces with 100 selected, diversity sampling produced higher lexical diversity and larger vocabulary than uniform random, an LLM judge preferred the diversity-sampled subset most of the time, and fine-tuning on it converged faster with comparable held-out generation quality. The task decides which sampler wins: diversity for evaluation suites, rubric generation, and fine-tuning corpora; uniform for latency profiling, error-rate estimation, and distribution-level SLA checks where faithful production-frequency representation is the point.

That complements [[trace-level-evaluation-is-the-only-check-that-catches-lucky-correct-agent-runs|the trace-level evaluation note]]: session-level checks see properties that turn-level scoring cannot, but the traces to feed that check stay unnamed. A trajectory check run against a uniform-random subset inherits the sample's bias, because the rare tool-call sequences and edge cases that make lucky-correct runs possible are exactly what the uniform sample buries. According to [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|the eval-suites feedback note]], the offline/online loop promotes confirmed failures into the regression suite, but its sampling recipe mirrors production frequency, 100% under 1K events a day and 5 to 25% above 10K, and it does not surface the long tail for evaluation. Diversity sampling adds the missing piece: what gets selected for the suite, not just how many events get scored.

Pick the sampler to match the downstream job, run the diversity pass server-side so the cost never leaves the token budget, and check the eval corpus's vocabulary and lexical diversity against a uniform sample before trusting it.

## Where it comes from

- [[notes-on-before-you-ship-your-agent-a-five-step-path-to-evaluations-you-can-trust-microsoft|Before You Ship Your Agent: A Five-Step Path to Evaluations You Can Trust | Microsoft Community Hub]]

## What this builds on

- [[trace-level-evaluation-is-the-only-check-that-catches-lucky-correct-agent-runs|Trace-level evaluation is the only check that catches lucky-correct agent runs]]
- [[eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]]
