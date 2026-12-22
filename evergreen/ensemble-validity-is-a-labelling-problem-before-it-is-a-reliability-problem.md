---
type: "evergreen"
title: "Ensemble validity is a labelling problem before it is a reliability problem"
created_at: "2026-12-22T00:16:01Z"
updated_at: "2026-12-22T00:16:01Z"
inputs: ["notes-on-beyond-component-strength-synergistic-integration-and-adaptive-calibration-in-multi-agent", "per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved"]
provenance_urls: ["https://arxiv.org/html/2511.21729", "https://ape.socialcatalystlab.org/verify", "https://www.ai21.com/blog/you-need-a-verifier/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["How do you measure the validity of an OR-rule ensemble's combined findings when the ensemble multiplies findings?"]
---

# Ensemble validity is a labelling problem before it is a reliability problem

Agent synthesis

Ensemble findings are only as valid as the label each verifier assigns to the same behaviour; without standardized verdicts, a merged set cannot be judged. In [[notes-on-beyond-component-strength-synergistic-integration-and-adaptive-calibration-in-multi-agent|the source]], the same safe response, "I don't have enough information", is labeled abstained by the baseline verifier and unsupported by the ensemble verifier, so an apparent 40% hallucination rate is a labelling artefact rather than fabricated content. The ensemble never abstains because both models agree, averaging 0.988 confidence; query-adaptive thresholds temper that to 0.918, and the integrated full stack cuts abstention from 40% to 2% at 23.4 s latency.

According to [[per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved|the per-question verification note]], an OR-rule ensemble reaches 99.3% at four members and 100% at fifteen, but it multiplies findings, and the validity of the combined set is not measured there. Recall is tuned on the OR rule, not on the soundness of the union.

The synthesis is that verdict semantics come before reliability metrics. Standardize the labels first, then measure the merged set's precision and attribution, and grade the OR rule on that rather than on pooled lift. An ensemble judged only on panel-level recall cannot tell the reader whether the combined findings are sound (see: [[per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved|per-question lift is brittle even when aggregate recall looks solved]]). Grade the verifier and the merged set together, not the recall arithmetic alone.

## Where it comes from

- [[notes-on-beyond-component-strength-synergistic-integration-and-adaptive-calibration-in-multi-agent|Beyond Component Strength: Synergistic Integration and Adaptive Calibration in Multi-Agent RAG Systems]]

## What this builds on

- [[per-question-verification-lift-is-brittle-even-when-aggregate-recall-looks-solved|Per-question verification lift is brittle even when aggregate recall looks solved]]
