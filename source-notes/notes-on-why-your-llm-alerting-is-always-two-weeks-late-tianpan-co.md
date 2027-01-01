---
type: "source-note"
title: "Notes on: Why Your LLM Alerting Is Always Two Weeks Late - TianPan.co"
raw: "why-your-llm-alerting-is-always-two-weeks-late-tianpan-co"
url: "https://tianpan.co/blog/2026/04/20/llm-alerting-two-weeks-late"
created_at: "2027-01-01T04:01:36Z"
updated_at: "2027-01-01T04:01:36Z"
---

# Notes on: Why Your LLM Alerting Is Always Two Weeks Late - TianPan.co

- Source: [[why-your-llm-alerting-is-always-two-weeks-late-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/04/20/llm-alerting-two-weeks-late>

## What it says

The article argues that the 14-to-18-day detection lag for LLM degradation is an architectural choice, not a constant. Most production LLMs show measurable drift within 90 days, and infrastructure monitoring (latency, errors, cost) is blind to it. The fix is a semantic monitoring stack: token-length KL divergence, embedding-based semantic drift, schema conformance, user-repair rate, refusal-rate clustering, entity extraction accuracy per document type, and LLM-as-judge on sampled traffic, combined in a weighted multi-metric score that fires when 2+ signals converge, with root-cause routing by metric signature.

## Claims drawn from this source

- **Most LLMs drift within 90 days; detection lag averages 14-18 days.** Research tracking production deployments finds the majority of LLMs experience measurable behavioral drift within 90 days of deployment, with the detection lag between degradation onset and first user complaint averaging 14 to 18 days.
- **Four distinct degradation forms.** Behavioral erosion (shorter responses, hedging), semantic drift (queries shift away from the model's training distribution), safety layer recalibration (provider-side refusal creep), and context rot (performance drops as input length grows, e.g. 95% to 60% accuracy).
- **Token length distribution drift is the cheapest high-signal metric.** A rolling 7-day baseline histogram of output token counts, bucketed into 25-token bins; KL divergence exceeding 0.15 maps to user-perceived quality drops roughly 87% of the time, at about $0.02/day, catching degradation ~11 days before user complaints.
- **Embedding-based semantic drift catches same-words-different-meaning failures.** Generate embeddings for a daily sample of outputs, apply PCA to 64 dimensions, then compute cosine similarity against a known-stable baseline; below 0.82 triggers investigation.
- **User-repair rate is the most honest signal.** Track resubmits, rephrasing within seconds, and heavy edits before use; these implicit behavioral signals beat explicit thumbs-up/down feedback, which suffers selection bias toward dissatisfied users.
- **Refusal rate by query cluster leads other signals.** Segment refusal events by query type or intent cluster and track each cluster's refusal rate on a rolling basis; sudden spikes within a cluster often arrive 3 to 5 days ahead of user complaints.
- **LLM-as-judge on sampled traffic catches degradation 5-8 days early.** Run a judge model on 5-10% of requests against a relevance, completeness, accuracy, and formatting rubric at roughly $15-40/day; alert when any dimension's rolling average drops 0.3 or more.
- **Weighted multi-metric fusion beats single-metric alerting.** Weight token KL divergence 0.3, embedding cosine drift 0.4, LLM-as-judge 0.2, and refusal rate changes 0.1; teams report roughly 0.93 AUC for drift detection with fewer spurious alerts than single-metric monitoring.
- **Root causes carry distinct metric signatures.** Provider-side update: refusal changes and schema drops first, step-function. Input distribution shift: embedding drift first, gradual. Retrieval degradation: faithfulness and entity extraction accuracy drop, latency stable. Prompt regression: schema, refusal, and structure change sharply after deploy.
- **Route 5-10% of production requests to a parallel eval pipeline and alert on convergence.** Cheap metrics (token length, schema conformance) compute synchronously; expensive metrics (embedding similarity, LLM-as-judge) defer to a background process. Store time-series metrics aggregated by segment, alert on 2+ independent signals agreeing rather than individual thresholds, and treat prompt changes as code deploys with rollback.
