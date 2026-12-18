---
type: "evergreen"
title: "Size the routing split from traffic samples and four signals"
created_at: "2026-12-18T08:08:49Z"
updated_at: "2026-12-18T08:08:49Z"
inputs: ["notes-on-model-routing-as-a-cost-reduction-primitive", "model-routing-pays-only-when-the-price-gap-covers-the-judge-tax"]
provenance_urls: ["https://aiengineeringfromscratch.com/learn/infrastructure-and-production/model-routing", "https://www.langchain.com/blog/switchyard-agent-routing-benchmark", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents", "https://www.orcarouter.ai/blog/auto-router", "https://beforeyouship.dev/blog/model-routing-cost-optimization"]
refutation_status: "untested"
answers_questions: ["How do you estimate the easy/hard model-routing split from a traffic sample before enabling a router?"]
---

# Size the routing split from traffic samples and four signals

Agent synthesis

Size the routing split from traffic samples and four signals. A route ships on measured difficulty, not on an example copied from a blog post. In [[notes-on-model-routing-as-a-cost-reduction-primitive|the new source note]], four signals decide which tier a request hits: task classification (rules, a small LLM, or embedding similarity to labeled buckets), prompt length (prompts above 4K tokens often need frontier, below 500 usually do not), embedding similarity to a known-hard set (cosine above 0.88 escalates directly), and self-confidence from the first cheap pass (low log-probs, refusal, or hedging language trigger re-run on frontier). A sample of real traffic reads the simple/hard shape directly: in the worked example an $80k/month GPT-5 service finds 70% of queries simple, and routing that 70% to a Haiku-class model at 3% of the cost drops the bill about 65% at the same product quality.

According to [[model-routing-pays-only-when-the-price-gap-covers-the-judge-tax|the price-gap-vs-judge-tax evergreen]], the price gap must cover the judge tax and the escalation rate must stay low and monitored. In [[notes-on-model-routing-as-a-cost-reduction-primitive|the new source]], the split is computed as an expected blended cost at a target routing split and a quality-loss tolerance, using a traffic sample rather than a copied rate, and the classifier runs on the cheapest capable model (Haiku-class at $0.25/M) so the routing step does not skim the savings straight off the bill. Drift gates keep the split honest: user thumbs-up/down per route, an LLM-judge on a held-out 5% sample per route, escalation rate (cascade kicking up-route above 30% means the cheap model is being over-routed), and refusal rate per route. The split is a measured starting point, not a contract that holds as traffic shifts (see: [[escalation-on-a-confidence-threshold-survives-traffic-shift-and-model-swaps|escalation on a confidence threshold survives traffic shift]]).

Sample real traffic, classify with the four signals, compute the blended cost at the target split, ship only if the price gap covers the judge tax, and gate the route with online quality metrics and a 5% judged sample. Watch escalation rate monthly; a 30% up-route is the signal the split is stale.

## Where it comes from

- [[notes-on-model-routing-as-a-cost-reduction-primitive|Model Routing as a Cost-Reduction Primitive]]

## What this builds on

- [[model-routing-pays-only-when-the-price-gap-covers-the-judge-tax|Model routing pays only when the price gap covers the judge tax]]
