---
type: "evergreen"
title: "Guarded harness evolution trades adaptation for retention"
created_at: "2026-12-17T21:13:05Z"
updated_at: "2026-12-17T21:13:05Z"
inputs: ["notes-on-harness-continual-learning-continual-adaptation-beyond-model-parameters", "frozen-harness-gains-live-in-recurrent-verbalizable-control-failures"]
provenance_urls: ["https://arxiv.org/html/2608.19013", "https://arxiv.org/html/2609.02889", "https://arxiv.org/html/2608.08466", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3", "https://arxiv.org/html/2610.41216v1"]
refutation_status: "untested"
answers_questions: ["Under what conditions does frozen-harness evolution pay off across task families, and what diagnostic marks the capability edge?"]
---

# Guarded harness evolution trades adaptation for retention

Agent synthesis

Guarded harness evolution trades adaptation for retention through a single historical-loss budget. In [[notes-on-harness-continual-learning-continual-adaptation-beyond-model-parameters|the continual-learning source]], the harness state bundles the Task Interface, Experience Memory, Capability Map and Adaptive Router, kept jointly versioned so prompts, memories, skills and routing rules can persist across interactions while the foundation model stays frozen. An update that helps recent tasks can still turn earlier reliable behavior into a failure, which the authors call harness-level forgetting; the stability-plasticity problem moves from the model's parameters into the harness outside it.

The numbers carry the trade. On the six-category ALFWorld stream with frozen Qwen3.5-9B, Plasticity-HCL reaches a 62.98% final average with 10.94% average forgetting while Stability-HCL reaches 61.74% with 2.64%, and the best non-HCL baseline reaches 55.56%. On the 50-task Minecraft curriculum the static harness plateaus after 15 tasks while HCL completes all 50 using 83 environment actions against MemRL's 88 and MemP's 91. The stability-plasticity sweep with frozen DeepSeek-V4-Flash isolates the budget: b=1 wins at 63.46% final average with 1.22% average forgetting, b=0 reaches 0.39% forgetting but does not guarantee zero test-set forgetting, and b=inf drops final average to 60.13% with 3.45% forgetting.

This is the retention half of the frozen-harness story. [[frozen-harness-gains-live-in-recurrent-verbalizable-control-failures|The recurrent-control-failures note]] holds that evolution pays off where the backbone's failures are recurrent and verbalizable as a control rule, and stalls at the capability edge where the failure mode is not. The breadth result in [[notes-on-harness-continual-learning-continual-adaptation-beyond-model-parameters|the continual-learning source]] extends the same lesson across families: ALFWorld, Minecraft, the MuSiQue-ProofWriter-GSM8K-HotpotQA textual stream, and the COCO detection-captioning-RefCOCO-VQAv2 multimodal stream all improve under the evolving harness, with failure recovery and capability accumulation measurable along the whole sequence. The gains and the forgetting travel together in one update, and the evaluator's budget is the only dial that sets where the trade lands.

The synthesis none of the inputs states alone: frozen-harness gains and retention are two faces of one constraint, and the budget is the dial. A single-slot probes asks where the backbone's failures live; the anchor-budgeted evaluator asks whether the gained behavior survives. The diagnostic for both questions is the same instrument: an evaluation-only anchor set, held fixed while candidates are generated, that measures regression on previously reliable behavior. Run the probe first, then gate every commit on current improvement plus historical retention, and expect a null on both sides when the failures are neither recurrent nor verbalizable (see: [[frozen-harness-gains-live-in-recurrent-verbalizable-control-failures|frozen harness gains live in recurrent, verbalizable control failures]]).

## Where it comes from

- [[notes-on-harness-continual-learning-continual-adaptation-beyond-model-parameters|Harness Continual Learning: Continual Adaptation Beyond Model Parameters]]

## What this builds on

- [[frozen-harness-gains-live-in-recurrent-verbalizable-control-failures|Frozen harness gains live in recurrent, verbalizable control failures]]
