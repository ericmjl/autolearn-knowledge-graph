---
type: "source-note"
title: "Notes on: Drift Detection in Production"
raw: "drift-detection-in-production"
url: "https://llmbook.icsgen-ai.org/part-9-llm-evaluation-observability/module-44-online-eval-observability/section-44.5.html"
created_at: "2026-12-28T10:01:43Z"
updated_at: "2026-12-28T10:01:43Z"
---

# Notes on: Drift Detection in Production

- Source: [[drift-detection-in-production]]
- Link: <https://llmbook.icsgen-ai.org/part-9-llm-evaluation-observability/module-44-online-eval-observability/section-44.5.html>

## What it says

A production-drift taxonomy: five flavors (input, model, context, performance, cost), each with a distinct cause, signal, and first response. It argues that treating drift as one phenomenon is the most common operational mistake, and that layers of cheap monitoring (rolling LLM-as-judge samples, output-distribution stats, pinned-vs-current shadow comparison) catch most drift in 24-72 hours.

## Claims drawn from this source

- **LLM drift comes in five flavors, each with its own detection signal and response.** Input, model, context, performance, and cost drift are all separate phenomena; treating all as 'tune the prompt' is the most common operational mistake in the first post-launch quarter.
- **Silent provider updates are the most underestimated flavor.** An anonymized 2024 incident: a legal-research assistant's thumbs-down rate crept from 4% to 11% over eight months while a static eval suite still scored 91% on the original 200-case set; a paralegal contractor reviewed 50 recent flagged interactions and the model behind the alias had shifted.
- **Three cheap monitoring practices catch most drift in 24-72 hours.** Rolling eval samples (50-200 production interactions daily scored by an LLM-as-judge), output-distribution monitoring (average length, refusal rate, format-conformance, top-N phrases; shifts beyond 2 standard deviations flag model drift), and pinned-vs-current shadow comparison (5-10% of traffic through both versions, diff scored daily).
- **The golden set itself drifts away from production performance.** When monitors flag a distribution shift, sample 50-100 of the newly-common interactions, label them, and fold them into the golden set; human labeling time is the single most expensive line item in mature LLM operations.
- **Cost drift hides in agentic workflows; monitor per-task, not per-call.** Agentic loops multiply token cost, so a single new tool can push average loops from 5 to 8 (a 60% cost increase) while per-call audits still pass; track input/output tokens per request with a 20% alert over the 90-day baseline and a quarterly prompt audit, since teams often find 30-40% token spend removable at the one-year mark.
- **Each flavor has a distinct first response, not prompt-tuning.** Input drift: expand the eval set with recent samples. Model drift: pin to a known-good version. Context drift: refresh the retrieval index. Performance drift: reduce context size. Cost drift: quarterly prompt audit.
