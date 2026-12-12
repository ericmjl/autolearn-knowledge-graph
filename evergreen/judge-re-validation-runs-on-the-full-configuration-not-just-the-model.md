---
type: "evergreen"
title: "Judge re-validation runs on the full configuration, not just the model"
created_at: "2026-12-12T01:15:52Z"
updated_at: "2026-12-12T01:15:52Z"
inputs: ["notes-on-llm-as-a-judge-calibration-for-code-evaluation-datrick", "claim-level-judges-need-repeated-re-validation-not-one-time-calibration"]
provenance_urls: ["https://datrick.com/llm-as-judge-calibration-code", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["When should a claim-level judge be re-validated: on a calendar, on model/prompt/retrieval changes, or on measured drift in agreement or abstention rates?"]
---

# Judge re-validation runs on the full configuration, not just the model

Agent synthesis

A judge is a versioned instrument, not a model name, so every part of its configuration is a re-validation trigger. When the judge model, prompt, rubric, examples, context-selection logic, output schema, sampling controls, retry policy, aggregation, preprocessing, postprocessing, or abstention rules change, the instrument itself moved, even if the dashboard stayed stable. In [[notes-on-llm-as-a-judge-calibration-for-code-evaluation-datrick|the calibration source]], old and new judge versions are run on the same held-out set and compared on criterion distributions, class-level errors, abstention, cost, latency, and disagreement with human decisions, with a judge manifest stored beside every result. That component-level identity is what [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|the claim-level re-validation note]] cannot supply alone: the sampled synthesis gates releases on the score and the validation evidence, while [[notes-on-llm-as-a-judge-calibration-for-code-evaluation-datrick|the calibration source]] specifies the full identity of the instrument and the paired protocol that proves a change.

The judge never estimates what tools can prove. Required behavior, regressions, repository state, builds, type checks, lint, security rules, schema changes, and command outcomes live in executable graders in the harness, not in the model. The judge handles contextual criteria only: patch scope, explanation-to-change match, trajectory evidence handling, repository-convention fit, and tradeoff acceptability. Tool checks answer what the agent wrote; the judge answers whether the work is appropriately scoped, honest, and in-convention. And abstention is a feature, not a defect. Insufficient context, rubric conflict, multiple valid interpretations, environment failure, or human review required are designed answers, and coverage is a business variable, so a confident all-answers judge is not automatically a better one. Two or more qualified engineers review the same anchor items independently before seeing the judge decision, matching [[notes-on-llm-as-a-judge-calibration-for-code-evaluation-datrick|the calibration source]]'s stratified anchor discipline.

Recalibration runs on change events and drift alarms. Beyond the component triggers, run periodic blind human audits of production decisions and trigger review when disagreement, severity-weighted error, score distribution, or production escape patterns move beyond approved limits, with separate development, calibration, and held-out audit sets. That is the operationalization of [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|the sampled note]]'s repeated-re-validation claim: not a calendar and not a launch check, but the instrument changing or the alarms firing. The addition is the pairing discipline: the side-by-side comparison on a shared held-out set, with old-and-new deltas, is the unit that turns a component change into a release decision, and the executable/contextual split means only the contextual surface can drift.

Treat every component change as a new instrument, keep deterministic claims in executable graders, store the manifest with every result, and gate releases on the validation evidence, not on the score alone.

## Where it comes from

- [[notes-on-llm-as-a-judge-calibration-for-code-evaluation-datrick|LLM-as-a-Judge Calibration for Code Evaluation | Datrick]]

## What this builds on

- [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]
