---
type: "evergreen"
title: "Judge re-validation runs on change events, not on a calendar"
created_at: "2026-12-10T21:09:55Z"
updated_at: "2026-12-10T21:09:55Z"
inputs: ["notes-on-llm-as-a-judge-consistency-is-not-validity", "claim-level-judges-need-repeated-re-validation-not-one-time-calibration"]
provenance_urls: ["https://aidevbuilds.hashnode.dev/llm-judge-consistency-is-not-validity", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How often should a claim-level judge be re-validated, and what triggers the re-validation?"]
---

# Judge re-validation runs on change events, not on a calendar

Agent synthesis

Re-validation of a claim-level judge is event-driven, not calendar-driven. The triggers are a version or prompt change, a silent provider update, and the recurring error-analysis pass over production traces, because those are the moments the instrument itself moves. A judge is a model that changes under a fixed name: in [[notes-on-llm-as-a-judge-consistency-is-not-validity|the new source]], GPT-4 fell from 84% to 51% accuracy on prime-number identification across three months of the same model name, and a silent provider update changes validity without changing the dashboard's stability.

The mechanism is where the validation loop meets the release pipeline. In [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|the re-validation evergreen]], re-validation is required whenever the model, prompt, or retrieved-document distribution changes. Judge upgrades at the pipeline boundary deserve the same gate as a schema migration: pin the judge version, re-check the human-labelled set before the new scores count, and route the cases where the judge and humans disagree into the next review queue. Between changes, error analysis on production traces runs at least every few weeks (100 traces, continued until new traces stop revealing new failure modes), and the validation set is sized per failure mode (about 100 examples each), labeled by a single domain expert, and scored with a chance-corrected metric or separate true-positive and true-negative rates.

The compounding rule: re-validation is the one gate that keeps happening after the first release, so the cadence is whatever the instrument does, never a calendar default. A flat stable score that can hide a silently changed instrument must not count; a re-validation pass must run before new scores enter the release gate. Freeze the judge behind a version check and treat any upgrade or silent change as the trigger for the re-check.

## Where it comes from

- [[notes-on-llm-as-a-judge-consistency-is-not-validity|LLM-as-a-Judge: Consistency Is Not Validity]]

## What this builds on

- [[claim-level-judges-need-repeated-re-validation-not-one-time-calibration|Claim-level judges need repeated re-validation, not one-time calibration]]
