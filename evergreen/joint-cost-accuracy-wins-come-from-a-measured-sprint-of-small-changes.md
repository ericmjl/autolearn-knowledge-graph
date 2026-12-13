---
type: "evergreen"
title: "Joint cost-accuracy wins come from a measured sprint of small changes"
created_at: "2026-12-13T19:17:17Z"
updated_at: "2026-12-13T19:17:17Z"
inputs: ["notes-on-optimizing-customer-support-agents-for-cost-and-quality", "optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone", "cost-per-accepted-unit-not-per-token-is-the-number-to-manage"]
provenance_urls: ["https://developers.openai.com/cookbook/examples/agent_optimization/optimizing_agents_for_cost_and_quality", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://calltothink.com/blog/agent-benchmarks-ignore-cost/", "https://www.paterhn.ai/impact-and-insights/a-token-is-not-a-unit-of-work", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap"]
refutation_status: "untested"
answers_questions: ["How does joint cost-accuracy optimization actually work — what changes for teams deploying agents?"]
---

# Joint cost-accuracy wins come from a measured sprint of small changes

Agent synthesis

Joint cost-accuracy wins come from a measured sprint of small changes, not a single model swap. The mechanism is that one agent cannot be tuned like one unit: each step of the workflow has its own model, context, tools, latency target, and service tier, and the sweep has to expose where the tokens, the tool calls, the latency, and the quality failures actually go before any lever can be pulled.

In [[notes-on-optimizing-customer-support-agents-for-cost-and-quality|the cookbook source]], each round is applied in a fixed order: establish a baseline that deliberately does too much, then prompt and output controls, tool control, context hygiene, model routing, prompt caching, cache-aware context, a workflow split, and a processing tier. The baseline is not cosmetic. It exposes where the spending sits, and no round counts as a saving until the agent still uses the right facts, follows policy, takes the required action, and escalates correctly. Routing simple work to nano-tier models, routine work to mini-tier, and high-risk cases to the full model, and keeping QA, tags, and audits in a Batch or flex follow-up after the synchronous path, are all checked against one representative eval set plus a holdout.

The denominator of the cost line moves from per-ticket cost to blended cost per verified resolution: model, tool, infrastructure, retry, human-review, escalation, and rework costs divided by the number of verified issues resolved. The illustrative arithmetic in [[notes-on-optimizing-customer-support-agents-for-cost-and-quality|the cookbook source]] shows why this outranks the per-attempt saving - 0.02 dollars per ticket resolving 50% resolves at 0.04 dollars per successful resolution, while 0.03 per ticket resolving 90% resolves at about 0.033 - so a cheaper attempt can still cost more per accepted outcome.

Read against the joint-optimization framing in [[optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|the joint-optimization note]] and the accepted-unit metric in [[cost-per-accepted-unit-not-per-token-is-the-number-to-manage|the cost-per-accepted-unit note]], the sprint turns both into an operating procedure: joint optimization is not a rule about which model to pick, it is the discipline of gating each small change on quality and tracking what one verified resolution costs, and per-step tuning is its operational form. A configuration that lowers cost while resolving the same verified issues is the only saving worth a routing change, a caching rewrite, or a workflow split.

Gate every round on a quality bar, keep a representative holdout, and track blended cost per verified resolution. A cheaper ticket only counts as a win when the same verified resolution survives.

## Where it comes from

- [[notes-on-optimizing-customer-support-agents-for-cost-and-quality|Optimizing Customer Support Agents for Cost and Quality]]

## What this builds on

- [[optimize-agent-cost-and-accuracy-jointly-not-accuracy-alone|Optimize agent cost and accuracy jointly, not accuracy alone]]
- [[cost-per-accepted-unit-not-per-token-is-the-number-to-manage|Cost per accepted unit, not per token, is the number to manage]]
