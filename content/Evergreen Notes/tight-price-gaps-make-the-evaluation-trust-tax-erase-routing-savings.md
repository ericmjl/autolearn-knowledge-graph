---
type: "evergreen"
title: "Tight price gaps make the evaluation trust tax erase routing savings"
created_at: "2026-11-29T10:01:55Z"
updated_at: "2026-11-29T10:01:55Z"
inputs: ["notes-on-routing-cuts-ai-costs-but-the-model-still-needs-watching-fiddler-ai-blog", "model-routing-pays-only-when-the-price-gap-covers-the-judge-tax"]
provenance_urls: ["https://www.fiddler.ai/blog/llm-routers-cost-vs-quality", "https://www.langchain.com/blog/switchyard-agent-routing-benchmark", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents", "https://www.orcarouter.ai/blog/auto-router"]
refutation_status: "untested"
answers_questions: ["How does the judge tax in model routing change as models converge in price?"]
links: [{"to": "model-routing-pays-only-when-the-price-gap-covers-the-judge-tax", "rel": "extends", "why": "Note A builds on Note B’s price-gap/judge-tax arithmetic by adding in-environment evaluation, per-model monitoring, and audit-trail requirements."}]
created: "2026-11-29T10:01:55Z"
date: "2026-11-29"
---
Agent synthesis

When the cheap and frontier models sit close together in price, the savings routing buys leak back out as evaluation cost, unless verification runs in-environment. The mechanism is two-sided. Routing rests on a claim: this cheaper model is good enough for this task, and somebody has to define, measure, and catch the quality bar continuously, or a cost win silently becomes a quality regression. Verifying that claim has its own price: if every response must go to an external LLM-as-a-judge, the savings from routing are repaid as an Evaluation Trust Tax, the per-call evaluation spend that drains the discount.

The existing routing note computes the arithmetic for the price-gap question: the judge tax is the minimal offload requirement, and tight gaps push the required offload past 100%, leaving no judge configuration that saves money. The new source adds the second tax and the fix for it: purpose-built evaluators like Fiddler Centor that are benchmarked for the evaluation task itself, run with low latency, and cost no external API calls, so verification economics do not undercut routing economics. It also names what routing breaks: the one-application-one-model assumption, so baselines, regression tests, and drift detection must track which model actually served each request, and governance needs the audit trail of which model served what and why. Ramp's router cut its inference bill roughly 30% while completing the same work and handling trillions of tokens a month, but that savings survive only when evaluation runs inside the environment.

The price question gets answered from opposite sides when the two notes are read together. The arithmetic says a tight gap makes routing marginal. The source says a tight gap also makes external verification unaffordable, and that fixes routing economics at the source rather than the harness: in-environment evaluation, per-model and per-task monitoring, and an audit trail that a router's decision log alone cannot provide. The synthesis adds the rule: price gap and verification cost are one ledger, so a team evaluating routing must cost both before shipping. Route a slice of traffic, keep a measured quality bar per task, verify with in-environment evaluators, and watch the ledger, not just the bill.

## Where it comes from

- [[notes-on-routing-cuts-ai-costs-but-the-model-still-needs-watching-fiddler-ai-blog|Routing Cuts AI Costs But the Model Still Needs Watching | Fiddler AI Blog]]

## What this builds on

- [[model-routing-pays-only-when-the-price-gap-covers-the-judge-tax|Model routing pays only when the price gap covers the judge tax]]

## How it relates

- Extends [[model-routing-pays-only-when-the-price-gap-covers-the-judge-tax|Model routing pays only when the price gap covers the judge tax]]: Note A builds on Note B’s price-gap/judge-tax arithmetic by adding in-environment evaluation, per-model monitoring, and audit-trail requirements.

## Referenced by

- Extended by [[a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie|A routing audit trail must be re-verified or it reports a lie]]: A builds on B’s price-gap/verification-cost ledger and adds the audit-trail re-verification requirement.

## Entities mentioned

- [[Entities/Organization/fiddler-ai|Fiddler AI]] (Organization)
