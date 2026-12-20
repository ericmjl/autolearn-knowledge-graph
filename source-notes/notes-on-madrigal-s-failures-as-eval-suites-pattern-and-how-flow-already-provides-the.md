---
type: "source-note"
title: "Notes on: Madrigal's \"Failures as Eval Suites\" Pattern and How Flow Already Provides the Infrastructure"
raw: "madrigal-s-failures-as-eval-suites-pattern-and-how-flow-already-provides-the"
url: "https://dev.to/srijith/madrigals-failures-as-eval-suites-pattern-and-how-flow-already-provides-the-infrastructure-2oid"
created_at: "2026-12-20T11:02:20Z"
updated_at: "2026-12-20T11:02:20Z"
---

# Notes on: Madrigal's "Failures as Eval Suites" Pattern and How Flow Already Provides the Infrastructure

- Source: [[madrigal-s-failures-as-eval-suites-pattern-and-how-flow-already-provides-the]]
- Link: <https://dev.to/srijith/madrigals-failures-as-eval-suites-pattern-and-how-flow-already-provides-the-infrastructure-2oid>

## What it says

The article, by Srijith Kartha, describes how Madrigal Pharmaceuticals built production AI with failures feeding back into eval datasets, and contrasts that pattern with Flow, a validation gateway that turns production rejections into structured eval cases. Madrigal's quote: production failures feed back into LangSmith datasets automatically, every meaningful error becomes a new test case, and the eval suite grows from real failures, not synthetic scenarios. The article argues that synthetic evals miss failure modes that only surface in production (an invoice agent dropping currency fields for unseen ISO 4217 codes, a contract agent silently returning empty arrays for bilingual documents, a code review agent giving a false positive on every string containing 'eval'). Flow complements the trace-based approach with deterministic schema and business-rule validation before the LLM judge runs, per-criterion failure granularity instead of a single bad-output verdict, and human override as a calibration signal when a human approver disagrees with the AI verdict. Rejections are structured JSON with rule IDs, field names, computed values, and optional AI Judge verdicts with confidence scores, enabling failure-pattern aggregation and dashboards. The roadmap includes a failure pattern dashboard, eval dataset export to LangSmith/Braintrust/JSONL, a webhook on rejection, and gate-level eval metrics that track failure rate across sprint cycles. Traces show what the agent did; validation shows whether the output met requirements; the ideal setup pipes Flow rejections into LangSmith datasets.

## Claims drawn from this source

- **Production failures should feed the eval suite automatically.** "Production failures feed back into our LangSmith datasets automatically. Every meaningful error becomes a new test case. The eval suite grows from real failures, not synthetic scenarios." Madrigal Pharmaceuticals, quoted in the article.
- **Synthetic evals miss the failure modes that only appear in production.** The article gives three examples: an invoice agent dropping the currency field on unseen ISO 4217 codes, a contract extraction agent returning empty arrays on bilingual documents, and a code review agent giving a false positive on every string containing 'eval' in a variable name.
- **Deterministic validation should gate the LLM judge.** Flow runs schema and business-rule checks (e.g. amount > 0, total must equal the sum of line item amounts) before AI Judge fires, so the eval dataset is not polluted with cases where the answer is obvious.
- **Per-criterion verdicts give actionable signal instead of a single bad-output verdict.** A rejected run records which criteria failed, with confidence scores and reasoning (e.g. 'Payment terms clause: fail, confidence 0.92'), so a repeated failure on one criterion points at a specific prompt or retrieval fix.
- **Human override is a calibration signal for eval criteria.** When a run hits REVIEW_REQUIRED and a human approver overrides the AI verdict in either direction, that override shows whether the AI Judge criterion is wrong or too strict.
- **Structured rejection data enables failure-pattern aggregation.** Rejections carry rule IDs, field names, and computed values, so patterns like 'this agent fails the amount > 0 rule 3% of the time' can be tracked on a dashboard across sprint cycles.
- **Traces and validation solve different problems and complement each other.** LangSmith traces show the reasoning chain; Flow validates the final output against schema and business rules; Flow rejections added to a LangSmith dataset test both the reasoning and the output quality.
