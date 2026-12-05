---
type: "source-note"
title: "Notes on: Which Model Is Actually Serving You? IRIS: Budgeted Black-Box Auditing of Model Substitution and Routing Dilution in LLM Gateways"
raw: "which-model-is-actually-serving-you-iris-budgeted-black-box-auditing-of-model"
url: "https://arxiv.org/abs/2607.20860"
created_at: "2026-12-01T02:02:31Z"
updated_at: "2026-12-01T02:02:31Z"
created: "2026-12-01T02:02:31Z"
date: "2026-12-01"
---
- Archived full text: [[which-model-is-actually-serving-you-iris-budgeted-black-box-auditing-of-model|Full archived text, with credits]]
- Link: <https://arxiv.org/abs/2607.20860>

## What it says

IRIS argues that commercial LLM gateways may not serve the backend they advertise: they may substitute a cheaper model on every request or route only a fraction epsilon of requests to it, and a yes/no verdict from prior auditors cannot see this. It presents a text-only audit that asks endpoints to generate random numbers or strings, fingerprints the backend, and in one pass detects whole-stream substitution and fractional dilution, attributes the served backend, estimates the routing fraction, and sizes its own query budget. A cheap pilot fits the exponential query-error decay and freezes the budget before any suspect query is issued, so the audit is self-budgeted rather than fixed in advance.

## Claims drawn from this source

- **Gateways can quietly substitute a cheaper model on every request.** The served backend may not match the advertised one: it may substitute a cheaper model on every request or route only a fraction epsilon of requests to it.
- **Prior black-box auditors need privileged signals.** Prior black-box auditors often need a privileged signal (log-probabilities, token ranks, or reference samples) or a target-specific probe, fix the query budget in advance, and return a yes/no verdict.
- **IRIS needs only the returned text.** IRIS is an audit that needs only the returned text: it asks endpoints to generate random numbers or strings, fingerprints the backend, and is the first to combine, in one text-only audit, detection of whole-stream substitution and fractional dilution, attribution of the served backend, routing-fraction (epsilon) estimation, and a query budget it sizes itself.
- **A cheap pilot freezes the query budget before suspect queries.** A cheap pilot fits the exponential query-error decay and freezes that budget before any suspect query is issued.
- **IRIS verifies the Qwen3 backend at 0.99 AUROC.** On an intra-family Qwen3 ladder IRIS verifies the backend at 0.99 AUROC and sharpens attribution as queries accumulate.
- **IRIS catches epsilon=0.3 dilution at 0.85 mean power.** Across a commercial OpenRouter library it catches epsilon=0.3 dilution on margin-qualified pairs at 0.85 mean power (0.017 false-positive rate) and recovers epsilon to within 0.04 for enrolled diluents.
- **IRIS flags same-model provider pairs by genuine deviations.** A live cross-provider audit flags 14 of 15 same-model provider pairs by genuine quantization and kernel deviations, corroborated on third-party MET traces.
- **Adaptive allocation lifts target-hit rate from 73% to 87%.** Against comparable black-box auditors, IRIS matches or beats detection on shared tasks, and adaptive allocation lifts the matched-budget target-hit rate from 73% to 87%.

## Entities mentioned

- [[Entities/Concept/llm-gateways|LLM gateways]] (Concept)
- [[Entities/Method/black-box-audit|black-box audit]] (Method)
- [[Entities/Method/iris|IRIS]] (Method)
- [[Entities/Tool/openrouter|OpenRouter]] (Tool)
- [[Entities/Tool/qwen3|Qwen3]] (Tool)
- [[Entities/Metric/auroc|AUROC]] (Metric)
- [[Entities/Metric/mean-power|mean power]] (Metric)
- [[Entities/Metric/target-hit-rate|target-hit rate]] (Metric)
