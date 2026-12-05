---
type: "evergreen"
title: "User drift, not system drift, ages the eval set"
created_at: "2026-12-04T18:05:42Z"
updated_at: "2026-12-04T18:05:42Z"
inputs: ["notes-on-your-users-drift-while-your-model-stands-still-tianpan-co", "a-calibrated-judge-needs-a-golden-set-that-refreshes-with-production-traffic"]
provenance_urls: ["https://tianpan.co/blog/2026-07-02-your-users-drift-while-your-model-stands-still", "https://oneuptime.com/blog/post/2026-08-31-maintain-stale-llm-golden-dataset/view", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How does golden-set promotion from live traffic resist label drift — does the promoted-set effect hold when traffic shifts?"]
created: "2026-12-04T18:05:42Z"
date: "2026-12-04"
---
Agent synthesis

User drift, not system drift, ages a frozen eval set. The model is pinned, the prompts are unchanged, and the retrieval index is fresh, yet the dashboard sags: people adapt to the product within weeks, and the queries they send are not the queries the eval set was built from. Power users compress their rich requests into fragments. Skeptics probe guardrails. Everyone else relaxes after the novelty cliff. The input distribution moves while every component you own stays identical, and the symptom is metric decay with no deploy.

The mechanism is adaptation, not defect. The standard drift taxonomy (data, concept, model) was built for systems where the model is the thing that changes. In a pinned LLM app the model answers as well as it ever did, only on a question distribution it was never evaluated against. A nastier feedback loop amplifies it: one bad answer makes a user write longer, more defensive prompts, which are themselves out of distribution and trigger new failures that produce more defensive prompting. Drift here is a property of the people, not the stack.

The diagnosis and the instrumentation come from the new source note: embed a stable baseline window of production prompts against the current window, compare distributions with Jensen-Shannon divergence or Wasserstein distance on clustered embeddings, and track cheap proxies such as prompt length per returning-user cohort, session-relative references, guardrail trigger composition, and cohort-split quality metrics. The refresh machinery comes from the existing golden-set evergreen: continuously sample production traces, auto-curate the interesting ones, annotate them, retire cases that no longer match live traffic clusters, and publish versioned releases so a score change is attributable. Together they turn a stale set into a measurement that can be explained.

Design for the second month, not the first week. Treat compression as a compliment, not malformed input: persist the user's stable preferences so a fragment resolves against known context, ask one targeted clarifying question when a fragment is genuinely ambiguous, and re-weight prompts and evals toward the workload that survives the novelty cliff, because that is the product's real job description. Plan the second calibration pass at week six the way you plan a post-launch retro. Launch is the start of distribution shift, not the end of development. (see: a calibrated judge needs a golden set that refreshes with production traffic)

## Where it comes from

- [[notes-on-your-users-drift-while-your-model-stands-still-tianpan-co|Your Users Drift While Your Model Stands Still - TianPan.co]]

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
