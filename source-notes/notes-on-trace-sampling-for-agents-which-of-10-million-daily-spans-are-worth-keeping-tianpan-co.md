---
type: "source-note"
title: "Notes on: Trace Sampling for Agents: Which of 10 Million Daily Spans Are Worth Keeping - TianPan.co"
raw: "trace-sampling-for-agents-which-of-10-million-daily-spans-are-worth-keeping-tianpan-co"
url: "https://tianpan.co/blog/2026/04/24/trace-sampling-agents-which-spans-keep"
created_at: "2027-01-02T07:01:42Z"
updated_at: "2027-01-02T07:01:42Z"
---

# Notes on: Trace Sampling for Agents: Which of 10 Million Daily Spans Are Worth Keeping - TianPan.co

- Source: [[trace-sampling-for-agents-which-of-10-million-daily-spans-are-worth-keeping-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/04/24/trace-sampling-agents-which-spans-keep>

## What it says

The source argues that agent tracing fails quietly when the sampling policy is copied from stateless web-service defaults: agent traces run about 25 kilobytes each, ~50 times larger than a traditional API trace, and a moderately busy product generates 500,000 traces a day. Head-based sampling is wrong because the interesting properties of a trace (errors, cost, eval score, planner loops) are not knowable at trace start; tail-based sampling at the collector is the only mode that knows what just happened. The source lays out a four-bucket retention policy (keep errors and timeouts, keep cost outliers, keep low eval-score traces, keep a 1-5% stratified healthy sample), per-stratum minima with explicit tenant/task-type strata, root-span tag propagation for user/tenant/session/task/model/prompt/tool_set, rare-failure detection via attribute-combination coverage, three-tier storage (24-72h hot, 30-day warm, permanent cold for promoted traces only) plus a metadata-only index, and a versioned sampling contract reviewed alongside the inference budget.

## Claims drawn from this source

- **Agent traces are ~25KB each and run 10-50x the telemetry of equivalent legacy services.** Industry telemetry puts a typical agent trace at roughly 25 kilobytes, about 50 times larger than a traditional API trace. A moderately busy product runs 500,000 traces per day with a typical agent session producing 50 spans, sometimes a thousand.
- **Head-based sampling is wrong for agents because interesting properties are not knowable at trace start.** A TraceIdRatioBasedSampler flips a coin at trace start; a trace where the planner recursively retried a malformed tool call thirty times and burned $4 looks identical at span zero to one that answered correctly on the first turn, so it is dropped with the same probability.
- **Tail-based sampling keeps a four-bucket slice: errors, cost outliers, low-eval-score traces, and a 1-5% stratified healthy sample.** Keep everything that errored or timed out; keep everything above a cost threshold (top 1-5% of traces by token spend, or an absolute dollar cutoff per session); keep everything scoring below an eval threshold (refusal rate, JSON parse failure, downstream user-rejection click); and keep 1-5% of the healthy population stratified by tenant, feature, tool-call type, or user cohort.
- **Per-stratum minima protect the long tail under power-law tenant traffic.** Define strata explicitly (tenant tier, region, task type, tool used) and set a per-stratum floor: every tenant retains at least N traces per day and every task type at least M traces per day, regardless of the global rate, so the elephants cannot crowd out the small tenants whose failures you most need to debug.
- **Root-span tag propagation is non-negotiable for tail-based sampling.** user_id, tenant_id, session_id, task_type, model_version, prompt_version and tool_set attached at the entry point and inherited through every LLM call, retrieval span and tool invocation make per-tenant decisions and cost-attribution rollups possible.
- **Rare-failure detection targets attribute-combination coverage, not trace count.** Traces containing genuinely novel failures (new prompt-injection vectors, first malformed-JSON tool responses, policy-violating retrieval) live in the long tail of attribute combinations, so a sampler that targets coverage of attribute combinations rather than just trace count is the one that catches them.
- **Storage tiering separates hot, warm and cold by explicit promotion criteria, plus a metadata-only index that outlives the payload.** Hot tier keeps full payloads 24-72 hours; warm tier keeps full payloads 30 days at lower cost (ClickHouse achieving 10-50x compression on agent traces); cold tier keeps only explicitly promoted traces (incidents under investigation, compliance holds, gold-set members) indefinitely. A metadata-only index (duration, cost, error status, top-level tags, eval score) kept 90 days lets a customer hear 'we don't have the trace, but we have the receipt'.
- **The sampling policy becomes a versioned, documented contract reviewed alongside the inference budget.** The honest walk-back is 'we will keep 100% of the traces that matter, with explicit definitions of matter, and we will be transparent about what we drop'. Retention numbers belong on the same review document as the inference budget, with the sampling policy versioned, reviewed and owned rather than a default set in 2024.
