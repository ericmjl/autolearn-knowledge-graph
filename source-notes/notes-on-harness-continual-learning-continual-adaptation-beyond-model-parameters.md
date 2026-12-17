---
type: "source-note"
title: "Notes on: Harness Continual Learning: Continual Adaptation Beyond Model Parameters"
raw: "harness-continual-learning-continual-adaptation-beyond-model-parameters"
url: "https://arxiv.org/html/2608.19013"
created_at: "2026-12-17T21:04:46Z"
updated_at: "2026-12-17T21:04:46Z"
---

# Notes on: Harness Continual Learning: Continual Adaptation Beyond Model Parameters

- Source: [[harness-continual-learning-continual-adaptation-beyond-model-parameters]]
- Link: <https://arxiv.org/html/2608.19013>

## What it says

Harness Continual Learning (HCL) treats the external agent harness, not the foundation model, as the object that adapts across sequential experience. The harness state bundles the Task Interface, Experience Memory (raw and abstract), Capability Map, and Adaptive Router; an update that helps recent tasks can still turn earlier reliable behavior into a failure, which the authors call harness-level forgetting. A Continual Optimizer proposes candidate harnesses from post-execution feedback, and a Continual Evaluator commits one only when it improves the current task, keeps historical regression on evaluation-only anchors within a budget, and stays valid. Experiments show that frozen models gain from the evolving harness across ALFWorld, Minecraft, textual reasoning streams, and multimodal perception streams, with the historical-retention budget controlling a measurable stability-plasticity trade-off.

## Claims drawn from this source

- **HCL moves continual learning from model parameters to the harness around a frozen foundation model.** The task interface, experience memory, capability map, and adaptive router are jointly versioned as the HCL state, so prompts, memories, tool and skill specifications, and routing policies can persist and evolve across interactions while the foundation model remains frozen.
- **Harness-level forgetting turns earlier reliable behavior into failures without changing the model.** A memory update can change evidence retrieved for an earlier query, a skill revision can alter tool use, and a routing edit can break a previously successful workflow, so an update that helps recent cases can convert a correct answer, valid tool call, or successful trajectory into a failure.
- **Guarded harness evolution commits candidates only when current improvement, historical retention, and validity all pass.** The Continual Optimizer proposes candidates from post-execution feedback; the Continual Evaluator checks that the candidate improves current-task performance by at least delta, keeps historical loss on sampled anchors within the budget B, and stays valid, and the currently deployed harness is never modified during the search.
- **ALFWorld results show plasticity at the cost of forgetting, stability at a lower final average.** On six sequential categories with frozen Qwen3.5-9B, Plasticity-HCL reaches a 62.98% final average with 10.94% average forgetting, Stability-HCL reaches 61.74% with 2.64% average forgetting, and the best non-HCL baseline reaches 55.56%.
- **Minecraft long-horizon results show the static harness plateaus while HCL completes the curriculum.** On a 50-task curriculum, the Static Harness reaches HCL's level for 15 tasks and then plateaus, while HCL completes all 50, using 83 environment actions versus 88 for MemRL and 91 for MemP.
- **The stability-plasticity sweep shows a budget near 1 wins the final average.** Varying the historical-loss budget b in {0,1,3,inf} with frozen DeepSeek-V4-Flash, b=1 achieves the highest final average accuracy of 63.46% with 1.22% average forgetting, b=0 yields 0.39% forgetting, and b=inf drops to 60.13% with 3.45% forgetting; b=0 does not guarantee zero test-set forgetting.
- **External stronger-model assistance helps through candidate generation, not online execution.** Opt-HCL uses Qwen3.6-27B only to generate candidate harness updates while Qwen3-4B handles online execution, reaching 45.75% versus 35.10% for Base-HCL with comparable latency (9.72 vs 9.95 seconds per sample), while Online-HCL reaches 44.80% at 39.31 seconds per sample.
- **All four harness components contribute to continual adaptation, and forgetting must be read with acquisition.** On the multimodal stream with frozen Qwen3.5-4B, Plasticity-HCL reaches a 63.41% final average; fixing Memory causes the largest performance drop and raises average forgetting to 0.83%, and restricted variants with lower forgetting also acquire less new capability.
