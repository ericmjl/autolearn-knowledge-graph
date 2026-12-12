---
type: "source-note"
title: "Notes on: LLM-as-a-Judge Calibration for Code Evaluation | Datrick"
raw: "llm-as-a-judge-calibration-for-code-evaluation-datrick"
url: "https://datrick.com/llm-as-judge-calibration-code"
created_at: "2026-12-12T01:03:29Z"
updated_at: "2026-12-12T01:03:29Z"
---

# Notes on: LLM-as-a-Judge Calibration for Code Evaluation | Datrick

- Source: [[llm-as-a-judge-calibration-for-code-evaluation-datrick]]
- Link: <https://datrick.com/llm-as-judge-calibration-code>

## What it says

Datrick's calibration guide for code-evaluation LLM judges: version the complete judge (model, prompts, rubric, examples, context selection, output schema, sampling, retry, aggregation, abstention rules), anchor it against independent human labels on a stratified set, keep deterministic checks in executable graders, and monitor drift by revalidating on change events. Abstention is a feature, not a defect: coverage is a business variable, and the judge must be able to return insufficient context, rubric conflict, or human review required.

## Claims drawn from this source

- **Judges should not estimate what tools can prove.** Required behavior, regressions, repository state, builds, type checks, lint, security rules, schema changes, and command outcomes belong in executable graders. An LLM judge should not estimate whether tests passed when the harness can run them.
- **Version the complete judge, not only the model name.** A judge system includes the model and exact version, system and user prompts, rubric, examples, context-selection logic, output schema, temperature or sampling controls, retry policy, aggregation, preprocessing, postprocessing, and abstention rules. Store a judge manifest with each result.
- **Independent human anchor set with adjudication.** Two or more qualified engineers review the same items independently before seeing the judge decision; disagreements go to an authorized technical owner rather than a forced clean gold label.
- **Write falsifiable criteria, not vibes.** Avoid rubrics such as 'good code' or 'production quality'. Define observable failure and pass conditions: which files, behaviors, dependencies, and interfaces may change; which repository conventions and complexity signals matter; whether the completion claim matches commands actually run and final repository state.
- **Measure class-level errors, not one aggregate score.** Start with a confusion matrix for each criterion and severity class; measure precision where false accusations create unnecessary review, recall where missed critical failures create release risk, and severity-weighted error so low-risk confusion does not count like an authorization bypass. One aggregate agreement number can look strong while the judge consistently misses a rare but unacceptable class.
- **Test judge bias directly.** Reverse candidate order, remove style cues, equalize verbosity, rename irrelevant identifiers, vary explanation length, change author identity, and present equivalent implementations. Build a challenge set from historical disagreements and known failure classes, and keep a held-out set for validating judge changes.
- **Abstention is a feature, not a defect to tune away.** The judge should return insufficient context, rubric conflict, multiple valid interpretations, environment failure, or human review required. Do not tune away abstention merely to improve automation coverage; a judge that confidently decides every case may be less useful than one that escalates the decisions that require engineering judgment.
- **Revalidate on change events, not a calendar.** Revalidate when the judge model, prompt, rubric, context package, output schema, task distribution, codebase, agent harness, or acceptance policy changes. Run old and new judge versions on the same held-out set and compare criterion distributions, class-level errors, abstention, cost, latency, and disagreement with human decisions. Also run periodic human audits and trigger review when disagreement, severity-weighted error, score distribution, or production escape patterns move beyond approved limits.
