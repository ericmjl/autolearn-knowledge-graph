---
type: "evergreen"
title: "User drift, not system drift, ages the eval set"
created_at: "2026-12-04T18:05:42Z"
updated_at: "2026-12-06T08:05:21Z"
inputs: ["notes-on-your-users-drift-while-your-model-stands-still-tianpan-co", "a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic", "notes-on-monitor-for-prompt-drift-ai-evaluation-monitoring"]
provenance_urls: ["https://tianpan.co/blog/2026-07-02-your-users-drift-while-your-model-stands-still", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://www.shiftquality.com/post/tutorial-6-monitor-for-prompt-drift"]
refutation_status: "untested"
answers_questions: ["How does golden-set promotion from live traffic resist label drift — does the promoted-set effect hold when traffic shifts?", "What cheap signal triggers a second calibration pass for user drift in a pinned-model app, and how often should it run?"]
created: "2026-12-04T18:05:42Z"
date: "2026-12-04"
---
Agent synthesis

User drift, not system drift, ages a frozen eval set, and cheap production telemetry is what wakes the refresh. The model is pinned, the prompts are unchanged, and the retrieval index is fresh, yet the dashboard sags: people adapt to the product within weeks, and the queries they send are not the queries the eval set was built from. Power users compress rich requests into fragments. Skeptics probe guardrails. Everyone else relaxes after the novelty cliff. The input distribution moves while every component you own stays identical, and the symptom is metric decay with no deploy.

The mechanism is adaptation, not defect. The standard drift taxonomy was built for systems where the model is the thing that changes. In a pinned app the model answers as well as it ever did, only on a question distribution it was never evaluated against. A nastier feedback loop amplifies the effect: one bad answer makes a user write longer, more defensive prompts, which are themselves out of distribution and trigger new failures that produce more defensive prompting. Drift here is a property of the people, not the stack.

The instrumentation now has two halves. The user-drift note points at the distributions: embed a stable baseline window of production prompts against the current window and compare with Jensen-Shannon divergence or Wasserstein distance on clustered embeddings, plus cheap proxies such as prompt length per returning-user cohort, session-relative references, guardrail trigger composition, and cohort-split quality metrics. The monitoring note supplies the alert machinery: pin the model to a snapshot ID so an upgrade is deliberate and eval-gated, track daily output statistics (average length, p50 and p99 tails, format consistency, top n-grams) and input statistics (topics, language mix, average input length), replay the eval set daily or weekly against production prompts, and alert when the pass rate drops five points below the mean of the last seven days. Add z-score anomaly detection at three sigma on pass rate, cost, latency, and output length, review a daily random sample of about twenty production outputs, and track thumbs-up rate weekly for a five-percent drop.

Together these give the refresh cadence: quiet weeks need only the routine weekly replay, while a five-percent pass-rate drop, a three-sigma anomaly, a language-mix shift, or a five-percent feedback loss triggers a second calibration pass, a re-anchor set of production cases, and a prompt patch for the new input distribution. The golden-set evergreen supplies the refresh machinery: sample production traces continuously, curate and annotate the interesting ones, retire cases that no longer match live traffic clusters, and publish versioned releases so a score change is attributable. Design for the second month, not the first week. Launch is the start of distribution shift, not the end of development. (see: a calibrated judge needs a golden set that refreshes with production traffic)

## Where it comes from

- [[notes-on-your-users-drift-while-your-model-stands-still-tianpan-co|Your Users Drift While Your Model Stands Still - TianPan.co]]
- [[notes-on-monitor-for-prompt-drift-ai-evaluation-monitoring|Monitor for Prompt Drift — AI Evaluation & Monitoring]]

## What this builds on

- [[a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic|A calibrated judge needs a golden set that refreshes with production traffic]]

## Entities mentioned

- [[Entities/Concept/distribution-shift|distribution shift]] (Concept)
- [[Entities/Concept/drift-taxonomy|drift taxonomy]] (Concept)
- [[Entities/Concept/metric-decay|metric decay]] (Concept)
- [[Entities/Concept/novelty-cliff|novelty cliff]] (Concept)
- [[Entities/Concept/system-drift|system drift]] (Concept)
- [[Entities/Concept/user-drift|user drift]] (Concept)
- [[Entities/Method/golden-set-evergreen|golden-set evergreen]] (Method)
- [[Entities/Metric/jensen-shannon-divergence|Jensen-Shannon divergence]] (Metric)
- [[Entities/Metric/prompt-length|prompt length]] (Metric)
- [[Entities/Metric/wasserstein-distance|Wasserstein distance]] (Metric)
- [[Entities/Paper/your-users-drift-while-your-model-stands-still|Your Users Drift While Your Model Stands Still]] (Paper)
- [[Entities/Organization/tianpan.co|TianPan.co]] (Organization)
