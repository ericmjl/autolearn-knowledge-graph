---
type: "evergreen"
title: "A token canary catches silent model change before accuracy does"
created_at: "2026-12-25T11:14:02Z"
updated_at: "2026-12-25T11:14:02Z"
inputs: ["notes-on-catching-a-silent-model-change-with-a-canary-probe-in-your-harness-blog-sygentai", "latent-reasoning-removes-the-readable-trace-controls-move-to-the-action-boundary", "a-frozen-canary-settles-model-drift-apart-from-input-drift-in-minutes"]
provenance_urls: ["https://sygentai.com/blog/2026-09-30-catching-a-silent-model-change-with-a-canary-probe-in-your-harness", "https://menuagentic.com/deep-dives/reasoning-and-test-time-compute/latent-reasoning/", "https://www.goodfire.com/blog/probe-monitors-101", "https://commandline.microsoft.com/misalignment-signals-in-kimi-k3-what-probes-flag-and-where-they-peak/", "https://openai.com/index/how-we-detect-frontier-model-misalignment/", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors", "https://arxiv.org/abs/2201.11903", "https://arxiv.org/abs/2305.10601", "https://www.shipwithjev.com/blog/judge-drift-monitoring", "https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression"]
refutation_status: "untested"
answers_questions: ["Probes on latent reasoning degrade under distribution shift: how do you detect a probe silently decaying after a model swap?"]
---

# A token canary catches silent model change before accuracy does

Agent synthesis

A token canary catches silent model change before accuracy does. According to [[notes-on-catching-a-silent-model-change-with-a-canary-probe-in-your-harness-blog-sygentai|the canary source]], livenerf holds a frozen 90-item panel, a pinned CLI version, and a frozen prompt, reruns it once a day for 30 days against Claude Opus 5.5, pairs the per-item score difference against baseline as the primary metric, and treats the output token count per sample as the leading indicator: a model that starts thinking less shows tokens move first.

Building the panel is the part worth copying. A screen of 2,336 questions from GPQA Diamond, MMLU-Pro, competition math, and AIME 2025 to 2026, four samples each, left only the 78 questions the model answered sometimes. Ceiling and floor items carry no drift information, and 97 percent of the screened pool was useless for that reason. The selection carries its own bias: sometimes-right questions pass at 54.7 percent in-pool but 62.0 percent on fresh samples, so the power calculation uses the fresh rates.

Effort cuts make the case. Dropping to low effort lost 8.3 +/- 4.5 accuracy points while output tokens fell 62 percent; medium effort lost 4.2 +/- 3.9 points while tokens fell 26 percent. Accuracy error bars stay wide, so a token delta is the unmissable signal. One daily run of the full panel detects a roughly 7.5-point accuracy change per 10-day window at about 3.6 percent of the weekly plan, which makes a fixed probe a subscription-scale instrument rather than a research budget.

Per [[latent-reasoning-removes-the-readable-trace-controls-move-to-the-action-boundary|the latent-reasoning note]], probes are per-model and per-layer, degrade under distribution shift, and every model update invalidates them; refitting is a recurring cost on the migration checklist, not a project. A token canary does not fix refitting, but it turns "did the model behind the name move" into a cheap daily check that still runs when the probe is stale. According to [[notes-on-catching-a-silent-model-change-with-a-canary-probe-in-your-harness-blog-sygentai|the canary source]], a same-family swap (Opus 5 in for Opus 5.5) came out -3.8 +/- 6.3 points of accuracy and -23 percent tokens, not distinguishable at 99 percent confidence inside the probe, so the probe must be a companion instrument, not the whole control plane. Logged raw transcripts matter more than any threshold, because a score tells you something moved and the transcript tells you what.

A frozen canary separates model drift from input drift in minutes; the token probe adds the leading indicator ahead of that verdict and the daily cadence behind it. Per [[a-frozen-canary-settles-model-drift-apart-from-input-drift-in-minutes|the frozen-canary note]], distribution signals show something moved but cannot say which side moved, so the daily probe and the pinned history are the complement, not a replacement. Run the canary against a fixed panel, log tokens and raw transcripts with the harness hash, pre-write the decision rule before data collection, and treat every model swap as a re-run trigger rather than a re-tune.

## Where it comes from

- [[notes-on-catching-a-silent-model-change-with-a-canary-probe-in-your-harness-blog-sygentai|Catching a silent model change with a canary probe in your harness, Blog, SygentAI]]

## What this builds on

- [[latent-reasoning-removes-the-readable-trace-controls-move-to-the-action-boundary|Latent reasoning removes the readable trace; controls move to the action boundary]]
- [[a-frozen-canary-settles-model-drift-apart-from-input-drift-in-minutes|A frozen canary settles model drift apart from input drift in minutes]]
