---
type: "evergreen"
title: "A routing audit trail records model, rationale, and measured quality against a task threshold"
created_at: "2026-12-31T23:04:34Z"
updated_at: "2026-12-31T23:04:34Z"
inputs: ["notes-on-llm-routers-cut-inference-costs-30-governance-challenges-bureau-of-ai-ai-governance-model", "tight-price-gaps-make-the-evaluation-trust-tax-erase-routing-savings", "a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie"]
provenance_urls: ["https://bureauofai.org/blog/llm-routers-just-cut-your-inference-bill-30-now-what", "https://www.fiddler.ai/blog/llm-routers-cost-vs-quality", "https://www.langchain.com/blog/switchyard-agent-routing-benchmark", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents", "https://www.orcarouter.ai/blog/auto-router", "https://arxiv.org/abs/2607.20860"]
refutation_status: "untested"
answers_questions: ["What should the audit trail of which model served what and why record to make routing governance auditable beyond the router's decision log?"]
---

# A routing audit trail records model, rationale, and measured quality against a task threshold

Agent synthesis

A routing audit trail that records only the router's own decision is a claim, not evidence. Routing governance needs the trail to record which model served each request, why the router chose it, and the quality score against the task-specific threshold. That trail is the difference between "the router handles it" and an auditable answer to "how do you ensure quality across AI systems?".

Routing breaks the one-application-one-model assumption [[notes-on-llm-routers-cut-inference-costs-30-governance-challenges-bureau-of-ai-ai-governance-model|the Bureau of AI source]]. The same prompt can hit one model on Monday and another on Tuesday, so baselines, regression tests, and drift detection must track which model served each request. Provider dashboards and FinOps tools measure spend per API key and tokens by team and product, but they cannot show whether outputs degraded after the router switched to a cheaper model. Benchmarks do not transfer either: a model strong on MMLU may miss a contract-review bar or a support-ticket classifier, and providers update models behind the same API name while new models join the pool with little production history.

The Bureau of AI source turns those gaps into five priorities. Priority 1 tags every request with the model identifier, routing decision rationale, and quality score, extending the observability stack past application-level metadata. Priority 2 maps each AI use case to explicit, measurable, task-specific thresholds (95% precision for contract clause extraction, tolerating 80% for a chatbot greeting), documented as policy controls with governance approval and version control. Priority 3 runs continuous evaluation on production traffic with purpose-built, low-latency evaluators that do not call an external judge, comparing per-model performance against thresholds weekly rather than quarterly. Priority 4 adds a monthly model portfolio review, treating which models are in rotation, how they perform, and what changed like a vendor management review. Priority 5 updates vendor due diligence to cover the router's selection algorithm, fallback behavior, and version-change handling.

[[tight-price-gaps-make-the-evaluation-trust-tax-erase-routing-savings|The routing economics note]] makes the cost side concrete: tight price gaps let the evaluation trust tax eat routing savings unless verification runs inside the environment. [[a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie|The re-verification note]] adds the truthfulness side: the trail the gateway writes can quietly misreport the served backend. Read together, the trail is both the compliance ledger and the re-verification target. The synthesis adds the rule: a trail with only the router's own log tells an auditor nothing, so governance needs identity (model id and rationale), measure (quality score against a per-task threshold), and cadence (weekly per-model comparison, monthly portfolio review), with the trail itself re-verified as a black-box claim (see: [[tight-price-gaps-make-the-evaluation-trust-tax-erase-routing-savings|tight price gaps make the evaluation trust tax erase routing savings]]).

Log the model, the rationale, and the quality score on every routed request; compare per-model performance weekly against a threshold written as policy; and review the portfolio monthly.

## Where it comes from

- [[notes-on-llm-routers-cut-inference-costs-30-governance-challenges-bureau-of-ai-ai-governance-model|LLM Routers Cut Inference Costs 30%: Governance Challenges - Bureau of AI – AI Governance & Model Risk Management]]

## What this builds on

- [[tight-price-gaps-make-the-evaluation-trust-tax-erase-routing-savings|Tight price gaps make the evaluation trust tax erase routing savings]]
- [[a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie|A routing audit trail must be re-verified or it reports a lie]]
