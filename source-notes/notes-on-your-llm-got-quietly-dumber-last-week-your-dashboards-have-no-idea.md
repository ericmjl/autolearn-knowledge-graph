---
type: "source-note"
title: "Notes on: Your LLM Got Quietly Dumber Last Week. Your Dashboards Have No Idea."
raw: "your-llm-got-quietly-dumber-last-week-your-dashboards-have-no-idea"
url: "https://dev.to/gabrielanhaia/your-llm-got-quietly-dumber-last-week-your-dashboards-have-no-idea-573b"
created_at: "2026-12-22T20:03:18Z"
updated_at: "2026-12-22T20:03:18Z"
---

# Notes on: Your LLM Got Quietly Dumber Last Week. Your Dashboards Have No Idea.

- Source: [[your-llm-got-quietly-dumber-last-week-your-dashboards-have-no-idea]]
- Link: <https://dev.to/gabrielanhaia/your-llm-got-quietly-dumber-last-week-your-dashboards-have-no-idea-573b>

## What it says

The author documents how silent provider-side model drift happens and how a fixed canary set of prompts, judged by a pinned cross-provider judge and rolled over a rolling window, catches it before users and schedulers notice. Dashboards see nothing because transport-layer health never changes; the model ID stays the same while the artifact behind it degrades. The article covers the Anthropic August 2025 three-bug cascade (a context-window routing error that rose from 0.8% to 16% of Sonnet 4 traffic, a TPU misconfiguration inserting Thai and Chinese characters, an XLA:TPU top-k miscompile affecting Haiku 3.5), Google's May 2025 silent redirect of gemini-2.5-pro-preview-03-25 to preview-05-06, and the four properties a canary needs: fixed prompts, a pinned judge from a different provider (self-preference bias is real), a rolling window (two consecutive failures are signal), and per-model-ID segmentation. It ends by noting what the canary cannot see: drift in the author's own prompt templates, retrieval corpus, or user query distribution, which needs an online eval on live traffic with a multi-axis rubric.

## Claims drawn from this source

- **Silent provider drift is the default, not the exception.** The mapping from model ID to the artifact a request is actually run against is maintained by the vendor, and it can change without a version bump, for a subset of traffic (load-balancer shift), request shapes (long context routes differently), or geography and tenant.
- **Anthropic's August 2025 cascade had no server-side error.** A context-window routing error affected 0.8% of Sonnet 4 requests on August 5, rising to 16% at peak on August 31 after a load-balancer change, alongside a TPU misconfiguration that occasionally inserted Thai or Chinese characters into English responses, and an XLA:TPU top-k miscompile affecting Haiku 3.5. None of the three triggered a server-side error; none changed the shape of the API response; all three changed the content.
- **Evaluations missed what users caught by eye.** Simon Willison's take on the postmortem: 'The evaluations Anthropic ran simply didn't capture the degradation users were reporting.'
- **A canary is a fixed set of prompts through the production model path, judged by a pinned judge.** Fixed prompts keep the input constant, a pinned judge from a different provider avoids self-preference bias (arXiv:2410.21819), a rolling window treats two consecutive failing runs as signal, and canaries run per model ID so a drop on Opus says nothing about Sonnet.
- **A 30-line hourly canary with a four-line alert.** Ten to twenty narrow, verifiable, deterministic prompts run through the production path hourly; a pinned OpenAI judge scores each against a known-good baseline and emits canary_score, which Prometheus scrapes and Grafana alerts on. The alert fires when the average over the short window is below the 7-day baseline by more than 0.15 and the most recent run confirms it.
- **A canary cannot see drift in the author's own configuration.** Drift in own prompt templates, in the retrieval corpus, and in the user query distribution is invisible to a canary with 15 fixed prompts; those need an online eval on a sample of live production traffic judged against a multi-axis rubric (faithfulness, relevance, safety, format), which is where the observability stack becomes load-bearing.
