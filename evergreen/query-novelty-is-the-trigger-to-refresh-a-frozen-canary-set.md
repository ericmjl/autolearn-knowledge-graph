---
type: "evergreen"
title: "Query novelty is the trigger to refresh a frozen canary set"
created_at: "2026-12-06T13:06:48Z"
updated_at: "2026-12-06T13:06:48Z"
inputs: ["notes-on-monitoring-rag-quality-in-production-rag-eval", "a-frozen-canary-settles-model-drift-apart-from-input-drift-in-minutes"]
provenance_urls: ["https://what-is-rag.net/blogs/monitoring-rag-quality-production/", "https://www.shipwithjev.com/blog/judge-drift-monitoring", "https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression"]
refutation_status: "untested"
answers_questions: ["How does a frozen canary handle permanent input drift, when the production traffic keeps shifting and the gold set no longer matches?"]
---

# Query novelty is the trigger to refresh a frozen canary set

Agent synthesis

Query novelty is the trigger to refresh a frozen canary set when the shift in traffic outlives the set. A daily canary comparison settles model drift from input drift in minutes, but a permanent input shift outlives the frozen inputs: the canary stops describing the work, and a clean canary then certifies a stale world rather than a healthy one.

According to [[notes-on-monitoring-rag-quality-in-production-rag-eval|the RAG-eval source]], offline evaluation runs against a frozen set that cannot see the corpus drifting, the query mix shifting, a model updating under you, or a config change that exists only in the serving path, while production has no labels. The signals that move first are shape signals: the top-1 retrieval score distribution, weak-retrieval rate, refusal rate, answer length distribution, retrieval concentration, reformulation rate, and escalation rate. Query novelty is the one signal that names the mismatch, the share of live queries unlike anything in the eval set, measured as the distance to the nearest eval question in embedding space. When it climbs, the offline numbers describe an increasingly different population, and the set gets refreshed from logs.

According to [[a-frozen-canary-settles-model-drift-apart-from-input-drift-in-minutes|the sampled drift note]], the canary is the instrument that separates model drift from input drift, pinned to a schedule and seeded from the gold set. [[notes-on-monitoring-rag-quality-in-production-rag-eval|The RAG source]] reframes that instrument for a permanent-shift world: twenty to fifty narrow, exact questions with known good answers, fired every few minutes against the real serving path through auth and filters, with alerts on shape rather than quality, week-over-week shift against the same weekday, step changes with no deploy, canary failures immediately and loudly, and a sampled-judge floor on a daily aggregate. The refresh cadence is evidence-driven rather than calendar-driven: query novelty names the moment the set is stale, and the daily canary still settles which side of the drift problem moved. The canary stays the falsifier of the model side and becomes the gate for population honesty (see: [[a-frozen-canary-settles-model-drift-apart-from-input-drift-in-minutes|a frozen canary settles model drift apart from input drift in minutes]]).

Run the canary daily, watch query novelty weekly against the same weekday, and refresh the set from logs when novelty climbs past the point where the offline numbers describe a different population. Keep the canary narrow and on the real serving path so a failure is loud and unambiguous; treat a novelty climb as the signal to re-pin, not as an argument to widen an absolute threshold.

## Where it comes from

- [[notes-on-monitoring-rag-quality-in-production-rag-eval|Monitoring RAG Quality in Production — RAG Eval]]

## What this builds on

- [[a-frozen-canary-settles-model-drift-apart-from-input-drift-in-minutes|A frozen canary settles model drift apart from input drift in minutes]]
