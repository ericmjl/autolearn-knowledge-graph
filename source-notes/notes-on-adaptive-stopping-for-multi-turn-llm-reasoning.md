---
type: "source-note"
title: "Notes on: Adaptive Stopping for Multi-Turn LLM Reasoning"
raw: "adaptive-stopping-for-multi-turn-llm-reasoning"
url: "https://arxiv.org/html/2604.01413"
created_at: "2026-12-14T18:02:20Z"
updated_at: "2026-12-14T18:02:20Z"
---

# Notes on: Adaptive Stopping for Multi-Turn LLM Reasoning

- Source: [[adaptive-stopping-for-multi-turn-llm-reasoning]]
- Link: <https://arxiv.org/html/2604.01413>

## What it says

MiCP, a conformal prediction framework for multi-turn LLM reasoning, allocates the overall error budget across turns instead of applying a single global threshold. Every adaptive RAG and ReAct pipeline needs to decide when to stop, and heuristic stopping rules give no formal guarantee that the prediction set still contains the correct answer. MiCP calibrates turn-level stopping thresholds so the model can stop early while preserving an overall 1-alpha coverage guarantee, including a "Can't Answer" abstention label when no sampled answer is reliable enough. It also calibrates a retrieval filter that keeps at least a 1-alpha_ret fraction of retrievable gold passages while removing low-relevance ones, and it introduces a composite metric that jointly rewards coverage validity and answering efficiency.

## Claims drawn from this source

- **MiCP is the first conformal prediction framework for multi-turn LLM reasoning with adaptive stopping.** It assigns distinct error budgets to different turns, enabling early stopping while maintaining an overall coverage guarantee, which single-shot CP methods cannot provide.
- **Naive application of standard CP per turn fails.** Applying CP independently at each turn gives no guarantee on overall coverage across possible stopping times and grows combinatorial sampling cost, e.g. 3^5 trajectories for three candidate answers over five turns.
- **Retrieval filtering is calibrated per turn while preserving end-to-end coverage.** At each turn it retains only passages with relevance scores above a conformal threshold, keeping at least a 1-alpha_ret fraction of retrievable gold passages and filtering low-relevance noise that accumulates across turns.
- **Error budget is decomposed across turns, not applied globally.** Easy questions early in the pipeline get less budget, later turns reserve budget for harder questions, and unanswerable questions retain the "Can't Answer" label to preserve coverage.
- **A composite metric rewards coverage together with efficiency.** The metric combines answer correctness, turns used, and answerability discrimination, penalizing early stopping that is not justified by evidence.
- **MiCP achieves target coverage on adaptive RAG and ReAct benchmarks while reducing turns, cost, and prediction set size.** On five single-hop and multi-hop QA benchmarks (NQ, TriviaQA, HotpotQA, MuSiQue, 2WikiMHQA) with Gemma-2-9B-IT, Qwen3.5-9B, and GPT-4o-mini, MiCP keeps coverage at or above 1-alpha and improves inference efficiency, with grid search over turn-budget allocations selecting the best policy.
- **Average-turns optimization yields the fewest turns but can sacrifice answer quality.** Optimizing for average turns allocates more error budget to early turns, so the model stops earlier and avoids late-turn noisy answers; the authors note this makes the policy more efficient but less conservative than the composite objective on harder benchmarks.
