---
type: "evergreen"
title: "Escalation rate is the canary that exposes a stale routing split"
created_at: "2026-12-19T23:12:00Z"
updated_at: "2026-12-19T23:12:00Z"
inputs: ["notes-on-model-routing-sounds-simple-until-production-proves-otherwise", "size-the-routing-split-from-traffic-samples-and-four-signals"]
provenance_urls: ["https://supergood.solutions/blog/model-routing-sounds-simple-until-production-proves-otherwise/", "https://aiengineeringfromscratch.com/learn/infrastructure-and-production/model-routing", "https://www.langchain.com/blog/switchyard-agent-routing-benchmark", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents", "https://www.orcarouter.ai/blog/auto-router", "https://beforeyouship.dev/blog/model-routing-cost-optimization"]
refutation_status: "untested"
answers_questions: ["How does a routing split stay calibrated as traffic shifts, and what triggers a re-split beyond the 30% escalation-rate alarm?"]
---

# Escalation rate is the canary that exposes a stale routing split

Agent synthesis

An escalation-rate alarm is the canary that exposes a routing split going stale. A split computed from a sampled week of traffic does not hold as the mix shifts: proxy signals measure surface features, and a provider-side output-format change can silently flip a schema validator, escalating nearly 90% of traffic to the frontier model with no alert and no error log. In [[notes-on-model-routing-sounds-simple-until-production-proves-otherwise|the routing-drift source]], the documented TrueFoundry pattern records the consequence: one engineer cut the LLM bill 41%, then watched it triple the following week as a cheap model's output format changed and the verifier started failing on nearly every response.

According to [[size-the-routing-split-from-traffic-samples-and-four-signals|the routing-split evergreen]], the split is a measured starting point, not a contract that holds as traffic shifts, with escalation rate, refusal rate, and a judged sample gating each route. The evergreen sizes the split; [[notes-on-model-routing-sounds-simple-until-production-proves-otherwise|the routing-drift source]] names what moves it. Unexplained escalation-rate movement, a few points without a traffic explanation, is the trigger to investigate, upstream of any bill review.

The call site closes the loop. Tag the task at the client with a routing_hint instead of inferring intent, emit the escalation rate on every cascade decision, alert on drift, and keep a quality signal (an offline eval set plus a lightweight online judge sampling live traffic) beside the cost signal. Keep routing and failover in separate logic, so outage-adjacent degradation cannot silently send cheap traffic. Treat the router as infrastructure with its own observability budget, and graduate to semantic routing only when the eval set proves it buys something.

## Where it comes from

- [[notes-on-model-routing-sounds-simple-until-production-proves-otherwise|Model Routing Sounds Simple Until Production Proves Otherwise]]

## What this builds on

- [[size-the-routing-split-from-traffic-samples-and-four-signals|Size the routing split from traffic samples and four signals]]
