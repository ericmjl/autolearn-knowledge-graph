---
type: "evergreen"
title: "Golden sets age through three drifts; the re-measured tolerance must refresh"
created_at: "2026-12-20T20:11:14Z"
updated_at: "2026-12-20T20:11:14Z"
inputs: ["notes-on-llm-eval-data-drift-detection-three-drifts-that-age-your-golden-set", "small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number"]
provenance_urls: ["https://futureagi.com/blog/llm-eval-data-drift-detection-2026/", "https://www.splunk.com/en_us/blog/artificial-intelligence/introducing-evaluation-engine.html", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://galileo.ai/blog/multi-agent-ai-system-failure-recovery", "https://en.wikipedia.org/wiki/Test", "https://blog.anthropic.com/building-effective-agents", "https://www.composo.ai/post/eval-drift/"]
refutation_status: "untested"
answers_questions: ["What happens to small tuned evaluators after they drift past their tolerance - how does the team detect it before a leak?"]
---

# Golden sets age through three drifts; the re-measured tolerance must refresh

Agent synthesis

A golden set ages silently through three drifts, so the per-call tolerance a small tuned evaluator ships is a claim about yesterday's traffic, not today's. Input drift moves the production distribution away from the golden set's slice. Prompt-template drift wraps the same inputs in a contract the dataset was never graded against. Retrieval-corpus drift rotates the chunks the retriever returns while groundedness holds steady.

According to [[notes-on-llm-eval-data-drift-detection-three-drifts-that-age-your-golden-set|the drift source]], each drift carries one signal: the cosine distance between the golden-set embedding centroid and a rolling 7-day production centroid, alerting when it crosses two standard deviations of a 30-day baseline; a nightly hash of the active prompt template compared against the hash stored with the dataset; and top-k overlap between the chunks snapshotted at authoring time and today's retrieval, alerting when overlap drops below 0.6. The refresh protocol runs monthly by default, weekly under fast change, and immediately after a vendor bump or corpus re-index: a stratified sample of 200 to 500 traces from the last 14 to 28 days, labeled against the active rubric, versioned as a named collection pinned to the template hash, embedder version, and corpus snapshot, then the CI gate re-baselined. Most of the score movement between refreshes is dataset rot, 30 to 50 percent, not model drift.

The re-measured recall number in [[small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|the per-call tolerance note]] only holds while the set underneath it stays current (see: [[small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|the tolerance stays true only while the team re-measures it on a golden set]]). A tuned evaluator re-scored against a stale snapshot inherits the snapshot's wrongness: the pass rate can hold while the leak class moves out of the sample. Wire the three signals nightly, version every golden set, re-baseline the gate on the refreshed set, and treat any tolerance number stamped without refresh evidence as an unmeasured claim.

## Where it comes from

- [[notes-on-llm-eval-data-drift-detection-three-drifts-that-age-your-golden-set|LLM Eval Data Drift Detection: Three Drifts That Age Your Golden Set]]

## What this builds on

- [[small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]]
