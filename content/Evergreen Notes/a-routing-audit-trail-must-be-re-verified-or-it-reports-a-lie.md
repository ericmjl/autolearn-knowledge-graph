---
type: "evergreen"
title: "A routing audit trail must be re-verified or it reports a lie"
created_at: "2026-12-01T02:03:21Z"
updated_at: "2026-12-01T02:03:21Z"
inputs: ["notes-on-which-model-is-actually-serving-you-iris-budgeted-black-box-auditing-of-model", "tight-price-gaps-make-the-evaluation-trust-tax-erase-routing-savings"]
provenance_urls: ["https://arxiv.org/abs/2607.20860", "https://www.fiddler.ai/blog/llm-routers-cost-vs-quality", "https://www.langchain.com/blog/switchyard-agent-routing-benchmark", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents", "https://www.orcarouter.ai/blog/auto-router"]
refutation_status: "untested"
answers_questions: ["How do teams keep an audit trail of which model served each request in a routed deployment, and what does that trail look like?"]
links: [{"to": "tight-price-gaps-make-the-evaluation-trust-tax-erase-routing-savings", "rel": "extends", "why": "A builds on B’s price-gap/verification-cost ledger and adds the audit-trail re-verification requirement."}]
created: "2026-12-01T02:03:21Z"
date: "2026-12-01"
---
Agent synthesis

A routing audit trail is only as trustworthy as the independent check behind it: if the gateway can quietly substitute a cheaper model on every request or route only a fraction of requests to the advertised backend, the trail of which model served what proves nothing on its own. The mechanism is asymmetry. Routing savings and the audit trail make the deployment look correct while the backend underneath does not match the record.

The authors of the new source address the audit question directly. IRIS shows the served backend may not match the advertised one, that prior auditors need privileged signals like log-probabilities, token ranks, or reference samples, and that IRIS needs only the returned text: it asks endpoints to generate random numbers or strings, fingerprints the backend, and in one pass detects whole-stream substitution and fractional dilution, attributes the served backend, estimates the routing fraction, and sizes its own query budget. A cheap pilot fits the exponential query-error decay and freezes the budget before any suspect query is issued. On an intra-family Qwen3 ladder IRIS verifies the backend at 0.99 AUROC and sharpens attribution as queries accumulate; across a commercial OpenRouter library it catches epsilon=0.3 dilution at 0.85 mean power with a 0.017 false-positive rate and recovers epsilon to within 0.04 for enrolled diluents; and a live cross-provider audit flags 14 of 15 same-model provider pairs by genuine quantization and kernel deviations, corroborated on third-party MET traces. Adaptive allocation lifts the matched-budget target-hit rate from 73% to 87%.

According to the sampled routing note, the other half of the picture is that price gap and verification cost are one ledger, and routing savings leak back out as evaluation spend unless verification runs inside the environment. Read together, the two inputs say something neither says alone. The ledger says a team must cost routing and verification together before shipping; the source says that even that discipline assumes the trail is truthful, and that the trail itself must be re-verified, because the gateway writes it. The synthesis adds the rule: treat a router's log as a claim, not an evidence base. Keep a measured quality bar per task, verify in-environment, and run a black-box audit of the served backend on a self-sized budget, since a substitution-attack can silently zero the savings the routing bill reports. (see: tight price gaps make the evaluation trust tax erase routing savings)

## Where it comes from

- [[notes-on-which-model-is-actually-serving-you-iris-budgeted-black-box-auditing-of-model|Which Model Is Actually Serving You? IRIS: Budgeted Black-Box Auditing of Model Substitution and Routing Dilution in LLM Gateways]]

## What this builds on

- [[tight-price-gaps-make-the-evaluation-trust-tax-erase-routing-savings|Tight price gaps make the evaluation trust tax erase routing savings]]

## How it relates

- Extends [[tight-price-gaps-make-the-evaluation-trust-tax-erase-routing-savings|Tight price gaps make the evaluation trust tax erase routing savings]]: A builds on B’s price-gap/verification-cost ledger and adds the audit-trail re-verification requirement.

## Referenced by

- Extended by [[extreme-fidelity-loss-not-average-accuracy-exposes-degraded-hosted-routing|Extreme fidelity loss, not average accuracy, exposes degraded hosted routing]]: Note A builds on Note B’s re-verification discipline and adds a new tail-focused fidelity mechanism.

## Entities mentioned

- [[Entities/Concept/routing-audit-trail|routing audit trail]] (Concept)
- [[Entities/Concept/routing-savings|routing savings]] (Concept)
- [[Entities/Method/adaptive-allocation|adaptive allocation]] (Method)
- [[Entities/Method/black-box-audit|black-box audit]] (Method)
- [[Entities/Method/iris|IRIS]] (Method)
- [[Entities/Tool/openrouter|OpenRouter]] (Tool)
- [[Entities/Tool/qwen3|Qwen3]] (Tool)
- [[Entities/Dataset/met-traces|MET traces]] (Dataset)
- [[Entities/Metric/auroc|AUROC]] (Metric)
- [[Entities/Metric/target-hit-rate|target-hit rate]] (Metric)
