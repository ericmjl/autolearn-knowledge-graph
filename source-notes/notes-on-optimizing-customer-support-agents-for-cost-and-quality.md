---
type: "source-note"
title: "Notes on: Optimizing Customer Support Agents for Cost and Quality"
raw: "optimizing-customer-support-agents-for-cost-and-quality"
url: "https://developers.openai.com/cookbook/examples/agent_optimization/optimizing_agents_for_cost_and_quality"
created_at: "2026-12-13T19:06:09Z"
updated_at: "2026-12-13T19:06:09Z"
---

# Notes on: Optimizing Customer Support Agents for Cost and Quality

- Source: [[optimizing-customer-support-agents-for-cost-and-quality]]
- Link: <https://developers.openai.com/cookbook/examples/agent_optimization/optimizing_agents_for_cost_and_quality>

## What it says

OpenAI's cookbook on optimizing customer-support agents demonstrates a repeatable optimization sprint: measure a baseline on the same eval set, change one part of the workflow at a time, and check quality before accepting savings. It traces one fictional e-commerce assistant from an intentionally inefficient baseline (full model, all tools, oversized payloads, internal QA and analytics inline) through prompt and tool controls, prompt caching, model routing, and a split workflow, with the blended cost of verified resolutions as the metric that decides whether savings are real.

## Claims drawn from this source

- **Joint cost-accuracy optimization is a measured sequence of small changes.** The cookbook frames the work as a repeatable sprint: establish a baseline, then apply prompt and output controls, tool control, context hygiene, model routing, caching, cache-aware context, a workflow split, and a processing tier in that order. Cost optimization works as a sequence of small changes, not a single model swap or prompt rewrite.
- **Savings are accepted only after a quality check.** A config is only better if it lowers cost while preserving the support quality bar; keep a holdout set and gate each optimization on quality before comparing savings. A successful response uses the right facts, follows policy, takes the required action, and escalates correctly.
- **The baseline exposes where spend goes.** The baseline is intentionally inefficient: one general agent on the strongest model, every tool exposed, oversized payloads, and internal QA, analytics tagging, and routing audits before the reply. The five mock tools stand in for an order system, customer records, a policy source, refund cases, and human support.
- **Each step gets its own model, context, and tools.** The recommended tuning order is per step, not global: a routine classifier, a high-risk refund dispute, a customer-facing response, and an offline QA tagger should not share the same model, context, tools, or latency tier.
- **Simple work routes to smaller models.** The cookbook recommends gpt-5.4-nano (and GPT-5.6 Luna) for classification, extraction, and low-risk routing, gpt-5.4-mini (and GPT-5.6 Terra) for routine support and order workflows, and the full model (and GPT-5.6 Sol) for complex or high-risk cases. Each comparison uses the same labeled tickets, prompts, tools, structured-output schema, and quality criteria.
- **Prompt caching needs a stable shared prefix.** Every request shares core instructions, policy rules, tool definitions, and a response schema. With GPT-5.6, cache writes are billed at 1.25 times the normal input-token price, the default cache breakpoint sits after the latest message, and the shared playbook should be marked explicitly with a prompt_cache_breakpoint before order-specific details. Top-level instructions cannot contain a breakpoint; the same prompt_cache_key, such as support_order_status_v1, keeps requests eligible.
- **Non-customer-facing work leaves the synchronous path.** Keep classification, lookups, the resolution or escalation decision, and the customer response synchronous; move QA, tags, internal summaries, audits, and reporting to follow-up work served by Batch (24h window) or Flex tiers.
- **Blended cost per verified resolution replaces per-ticket cost.** The numerator must include model, tool, infrastructure, retry, human-review, escalation, and rework costs. Illustratively, 0.02 USD per ticket resolving 50% of tickets costs 0.04 USD per successful resolution, while 0.03 USD per ticket resolving 90% costs about 0.033 USD per successful resolution.
