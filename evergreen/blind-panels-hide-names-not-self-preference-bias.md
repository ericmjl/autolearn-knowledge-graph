---
type: "evergreen"
title: "Blind panels hide names, not self-preference bias"
created_at: "2026-12-15T13:11:10Z"
updated_at: "2026-12-15T13:11:10Z"
inputs: ["notes-on-llm-as-a-judge-bias-we-audited-10-ai-judges-839-calls-startrise", "scheduled-re-calibration-fixes-error-rate-bias-not-authorship-bias"]
provenance_urls: ["https://www.startrise.io/blog/llm-judge-bias/", "https://mlflow.org/articles/integrating-evaluation-into-ai-workflows-2026-guide/", "https://arxiv.org/html/2511.21140", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do blind evaluation setups for LLM judges separate authorship signals from quality signals in practice?"]
---

# Blind panels hide names, not self-preference bias

Agent synthesis

Blinding a judging panel hides authorship names, but it does not remove the authorship signal inside the scores. Scores carry a familiarity signal: models prefer text that feels familiar to them, and nothing is more familiar than a model's own output. Anonymising submissions strips the name, not the style, and so a judge that grades its own work still finds it familiar.

In [[notes-on-llm-as-a-judge-bias-we-audited-10-ai-judges-839-calls-startrise|the audit source]], 839 blind cross-judgings across ten judges found self-preference surviving blinding: measured self-bias ran from +7.04 for Claude Haiku 4.5, the most lenient judge at +6.92, down to -1.39 for Claude Sonnet 5. Leniency must be subtracted before self-bias is read, because a generous grader and a self-favouring grader are different failures. Claude Opus 5 graded the field 7.25 points below the panel average yet still awarded itself +2.87, and because Opus 5 won the benchmark and sat on its own blind panel, the results were reported as a tie, not a win.

The same split shows up on the calibration calendar. In [[scheduled-re-calibration-fixes-error-rate-bias-not-authorship-bias|the re-calibration note]], a scheduled refresh keeps the error-rate channel honest while the authorship channel survives. A blind panel that is re-calibrated but never measured for self-preference keeps that second channel wide open, so the calendar discipline and the audit discipline have to run together.

The practical rule is to measure both channels per judge and gate on both. Blind everything, subtract leniency before reading self-bias, aggregate with a median per axis on an odd panel, keep weak-and-lenient models off the panel, disclose conflicts and price them into claims, and keep a human gate where consequences are real. Where the blind panel cannot settle the call, a re-calibrated instrument with its own bias audited is worth more than a generous oracle.

## Where it comes from

- [[notes-on-llm-as-a-judge-bias-we-audited-10-ai-judges-839-calls-startrise|LLM-as-a-Judge Bias: We Audited 10 AI Judges (839 Calls) | Startrise]]

## What this builds on

- [[scheduled-re-calibration-fixes-error-rate-bias-not-authorship-bias|Scheduled re-calibration fixes error-rate bias, not authorship bias]]
