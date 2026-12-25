---
type: "evergreen"
title: "Clustered production traces and expected-behavior labels feed the golden set"
created_at: "2026-12-25T19:09:38Z"
updated_at: "2026-12-25T19:09:38Z"
inputs: ["notes-on-from-production-traces-to-eval-datasets-a-weekly-failure-mining-loop-for-llm-apps", "failure-mining-converts-observed-agent-failures-into-owned-regression-cases"]
provenance_urls: ["https://joinloop.co.in/blog/production-traces-to-eval-dataset-failure-mining", "https://dev.to/raju_dandigam/your-agent-eval-set-is-rotting-build-a-failure-mining-loop-for-google-adk-1moc", "https://latitude.so/blog/evaluating-multi-turn-agent-conversations", "https://www.langchain.com/articles/llm-evaluation-framework", "https://strandsagents.com/docs/user-guide/evals-sdk/evaluators/faithfulness_evaluator/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What does a failure-mining loop need to dedup repeated failures without hiding distinct causes?"]
---

# Clustered production traces and expected-behavior labels feed the golden set

Agent synthesis

Failure mining works on themes, not on raw traces, and a random slice keeps the scorer from blindfolding the suite. A triage score ranks traces on cheap signals (thumbs-down, user retry, tool errors, judge score, suspiciously short output), the worst-scoring batch plus a random slice goes to human review, and HDBSCAN clusters the inputs (min_cluster_size 3) so a reviewer reads themes instead of individual traces. Each cluster gets named after three examples read end to end, and each promoted case carries an expected behavior (must_cite, must_not_contain, judge rubric), with deterministic checks preferred wherever they fit. According to [[notes-on-from-production-traces-to-eval-datasets-a-weekly-failure-mining-loop-for-llm-apps|the production-traces source]], one hour a week reviewing 20-40 traces grows the golden set by 10-20 cases, putting it in the hundreds within a quarter.

The clustering step adds a theme-level view to the failure-mining path in [[failure-mining-converts-observed-agent-failures-into-owned-regression-cases|the failure-mining evergreen]], which gates promotion with a checklist and an owner/review clock: the -1 noise bucket gets reviewed separately, because one-off weirdness there is often the next cluster, and a random slice around 20% catches failures the scorer cannot see. A flat 92% pass rate can still hide a collapse in one cluster, so gate releases on per-tag pass rate in CI, review cases for staleness quarterly, and hold out a slice never used for tuning. Start with last week's traces, score them, promote ten, and wire them into CI before any fancier step.

## Where it comes from

- [[notes-on-from-production-traces-to-eval-datasets-a-weekly-failure-mining-loop-for-llm-apps|From Production Traces to Eval Datasets: A Weekly Failure-Mining Loop for LLM Apps]]

## What this builds on

- [[failure-mining-converts-observed-agent-failures-into-owned-regression-cases|Failure mining converts observed agent failures into owned regression cases]]
