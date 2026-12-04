---
type: "source-note"
title: "Notes on: Your Users Drift While Your Model Stands Still - TianPan.co"
raw: "your-users-drift-while-your-model-stands-still-tianpan-co"
url: "https://tianpan.co/blog/2026-07-02-your-users-drift-while-your-model-stands-still"
created_at: "2026-12-04T18:02:56Z"
updated_at: "2026-12-04T18:02:56Z"
created: "2026-12-04T18:02:56Z"
date: "2026-12-04"
---
- Archived full text: [[your-users-drift-while-your-model-stands-still-tianpan-co|Full archived text, with credits]]
- Link: <https://tianpan.co/blog/2026-07-02-your-users-drift-while-your-model-stands-still>

## What it says

Tian Pan argues that an LLM product's quality dashboard sags after launch even though the prompts, the model version, and the retrieval index are all unchanged, because the users adapt to the product within weeks. Three predictable patterns drive the drift: power users compress their prompts, skeptics probe guardrails, and everyone else relaxes after the novelty cliff. The launch-week eval set, tuned on careful complete sentences, stops describing traffic, and the fix is to instrument inputs, refresh the eval set from production traces, version it like code, and plan for the second month instead of the first week.

## Claims drawn from this source

- **Users drift even when nothing in the system changes.** People adapt to an AI product within weeks, and the adaptations break the assumptions baked into prompts, evals and launch benchmarks; this produces metric decay with no deploy.
- **Three predictable patterns drive user drift.** Power users compress (rich requests become fragments like "tokyo 5d kids redo march"), skeptics probe (ordinary users learn which phrasings trip refusal logic, joining jailbreak-style bypasses), and everyone else relaxes (Microsoft observed Copilot feature interactions drop roughly 64% over nine weeks).
- **The standard drift taxonomy misleads for pinned LLM apps.** Data, concept and model drift taxonomies were built for systems where the model is what changes; with a pinned model, the model answers exactly as well as it ever did, only on a question distribution it was never evaluated against.
- **User drift can amplify into feedback loops.** A bad answer makes a user write longer, more defensive prompts ("do NOT summarize, list every item"), which are themselves out-of-distribution and trigger new failure modes, producing more defensive prompting.
- **Instrument inputs, not only outputs.** Embed a stable baseline window of production prompts and the current window, compare distributions with Jensen-Shannon divergence or Wasserstein distance on clustered embeddings, and track cheap proxies: prompt length per returning-user cohort, session-relative references, guardrail trigger composition, and cohort-split quality metrics.
- **Eval sets go stale from user habituation, not the calendar.** A carefully curated suite can sit at 95% green while production degrades, because it tests a dialect nobody speaks anymore; the fix is a refresh loop that samples production traces, auto-curates interesting ones (high disagreement, negative feedback, novel clusters), annotates them, folds them in and retires cases that no longer match live traffic clusters.
- **Refresh cadence should track user-base turnover.** High-growth products with weekly new cohorts need monthly refresh as a floor; stable enterprise deployments with the same 500 seats may refresh quarterly, but a stable base habituates faster, so compression metrics must be watched. Semantic drift, the gap between the frozen launch-era eval and the refreshed one, is itself a clean measurement of drift.
- **Treat the surviving traffic as the product's real job description.** After the novelty cliff, re-tune prompts and re-weight evals toward the workload that survives; launch is the start of distribution shift, not the end of development.

## Entities mentioned

- [[Entities/Concept/clustered-embeddings|clustered embeddings]] (Concept)
- [[Entities/Concept/metric-decay|metric decay]] (Concept)
- [[Entities/Concept/production-traces|production traces]] (Concept)
- [[Entities/Concept/semantic-drift|semantic drift]] (Concept)
- [[Entities/Concept/user-drift|user drift]] (Concept)
- [[Entities/Method/refresh-loop|refresh loop]] (Method)
- [[Entities/Tool/copilot|Copilot]] (Tool)
- [[Entities/Metric/jensen-shannon-divergence|Jensen-Shannon divergence]] (Metric)
- [[Entities/Metric/prompt-length|prompt length]] (Metric)
- [[Entities/Metric/wasserstein-distance|Wasserstein distance]] (Metric)
- [[Entities/Organization/microsoft|Microsoft]] (Organization)
- [[Entities/Person/tian-pan|Tian Pan]] (Person)
