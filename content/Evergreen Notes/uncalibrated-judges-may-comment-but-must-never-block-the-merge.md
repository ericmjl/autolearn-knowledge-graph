---
type: "evergreen"
title: "Uncalibrated judges may comment but must never block the merge"
created_at: "2026-12-06T10:05:01Z"
updated_at: "2026-12-06T10:05:01Z"
inputs: ["notes-on-your-llm-judge-is-untested-software-gate-it-like-the-rest-of-the-suite", "calibrated-judges-not-trusted-ones-keep-evaluation-honest"]
provenance_urls: ["https://pnakhat.com/writing/llm-judge-calibration-ci.html", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How should a production faithfulness judge be re-calibrated after a model upgrade, concretely?"]
created: "2026-12-06T10:05:01Z"
date: "2026-12-06"
---
Agent synthesis

An LLM judge is software under test, and it is merge-blocking only after it passes a calibration gate for the rubric and corpus it grades. The mechanism is the same as promoting a test framework: prove it, pin it, watch it, and retire it when it drifts. Most eval stacks hand the merge decision to a stochastic judge while the agent under test gets a scorecard and the scorer gets a free pass.

The author gives the gate its shape. Label a frozen calibration set of agent transcripts with the same rubric CI will use, score the candidate judge under a fixed protocol (model id, prompt hash, temperature, pairwise order policy), require agreement above an explicit floor, and report the disagreement cases rather than burying them. Probe the failure paths the judge actually faces: position swaps, correct short replies versus padded incorrect ones, paraphrase and format shifts, and self-preference when the judge comes from the agent's own family. Pin the model identifier, refuse silent latest aliases, hash the rubric file, and treat any provider snapshot shipped under the same marketing name as a judge change.

The promotion rule is the operating contract. A candidate judge is advisory: PR comments and dashboards, no merge veto. A calibrated judge clears agreement plus probes green and sits in the pass-rate gate with flake-aware rates. A drifted judge auto-demotes to advisory and alerts its owner, and a chronically disagreeing one is quarantined. Deterministic invariants stay binary and merge-blocking; a calibrated judge that likes a transcript cannot excuse a double refund.

Read together with the sampled calibration evergreen, the production gate waits for three layers: the discrimination and self-preference screen that picks a judge worth defending, the human-labeled agreement that verifies it against people, and the promotion state that decides whether it may veto. Re-calibration becomes a state move, not a calendar ritual, fired by rubric edits, provider upgrades, and probe regression, with demotion on drift and no merge power before the gate. (see: judges need calibration against human labels and re-calibration after upgrades) Treat the judge as a versioned service with a promotion path, re-run the calibration suite on every change, and keep invariants sacred.

## Where it comes from

- [[notes-on-your-llm-judge-is-untested-software-gate-it-like-the-rest-of-the-suite|Your LLM Judge Is Untested Software. Gate It Like the Rest of the Suite.]]

## What this builds on

- [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]

## Entities mentioned

- [[Entities/Concept/calibrated-judge|calibrated judge]] (Concept)
- [[Entities/Concept/calibration-gate|calibration gate]] (Concept)
- [[Entities/Concept/candidate-judge|candidate judge]] (Concept)
- [[Entities/Concept/deterministic-invariants|Deterministic invariants]] (Concept)
- [[Entities/Concept/promotion-path|promotion path]] (Concept)
- [[Entities/Concept/re-calibration|re-calibration]] (Concept)
- [[Entities/Concept/self-preference|Self-preference]] (Concept)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Tool/calibration-suite|calibration suite]] (Tool)
- [[Entities/Dataset/frozen-calibration-set|frozen calibration set]] (Dataset)
- [[Entities/Metric/agreement|agreement]] (Metric)
- [[Entities/Metric/flake-aware-rates|flake-aware rates]] (Metric)
