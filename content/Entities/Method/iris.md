---
title: "IRIS"
---

IRIS is a text-only audit that checks whether the served backend matches the advertised one: it fingerprints the backend from generated random numbers or strings, detects whole-stream substitution and fractional dilution, attributes the backend, estimates routing fraction, and sizes its query budget.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie|A routing audit trail must be re-verified or it reports a lie]] — "IRIS shows the served backend may not match the advertised one"
- [[Source Notes/notes-on-which-model-is-actually-serving-you-iris-budgeted-black-box-auditing-of-model|Notes on: Which Model Is Actually Serving You? IRIS: Budgeted Black-Box Auditing of Model Substitution and Routing Dilution in LLM Gateways]] — "IRIS is an audit that needs only the returned text"

## Relations

- improves on [[Entities/Method/black-box-audit|black-box audit]] — "Against comparable black-box auditors, IRIS matches or beats detection on shared tasks" ([[Source Notes/notes-on-which-model-is-actually-serving-you-iris-budgeted-black-box-auditing-of-model|Notes on: Which Model Is Actually Serving You? IRIS: Budgeted Black-Box Auditing of Model Substitution and Routing Dilution in LLM Gateways]])
- measured by [[Entities/Metric/auroc|AUROC]] — "IRIS verifies the Qwen3 backend at 0.99 AUROC" ([[Source Notes/notes-on-which-model-is-actually-serving-you-iris-budgeted-black-box-auditing-of-model|Notes on: Which Model Is Actually Serving You? IRIS: Budgeted Black-Box Auditing of Model Substitution and Routing Dilution in LLM Gateways]])
- measured by [[Entities/Metric/mean-power|mean power]] — "IRIS catches epsilon=0.3 dilution at 0.85 mean power" ([[Source Notes/notes-on-which-model-is-actually-serving-you-iris-budgeted-black-box-auditing-of-model|Notes on: Which Model Is Actually Serving You? IRIS: Budgeted Black-Box Auditing of Model Substitution and Routing Dilution in LLM Gateways]])
- measured by [[Entities/Metric/target-hit-rate|target-hit rate]] — "Against comparable black-box auditors, IRIS matches or beats detection on shared tasks, and adaptive allocation lifts the matched-budget target-hit rate from 73% to 87%." ([[Source Notes/notes-on-which-model-is-actually-serving-you-iris-budgeted-black-box-auditing-of-model|Notes on: Which Model Is Actually Serving You? IRIS: Budgeted Black-Box Auditing of Model Substitution and Routing Dilution in LLM Gateways]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
