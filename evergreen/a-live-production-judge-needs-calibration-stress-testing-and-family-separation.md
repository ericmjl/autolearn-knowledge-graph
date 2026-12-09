---
type: "evergreen"
title: "A live production judge needs calibration, stress-testing, and family separation"
created_at: "2026-12-09T23:16:03Z"
updated_at: "2026-12-09T23:16:03Z"
inputs: ["notes-on-llm-as-a-judge-why-frontier-models-fail-50-bias-tests", "judge-selection-needs-discriminability-and-low-self-preference-not-reputation"]
provenance_urls: ["https://www.adaline.ai/blog/llm-as-a-judge-reliability-bias", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do you keep a live production judge honest about self-preference after deployment, without re-running the full equal-quality-pair construction every week?"]
---

# A live production judge needs calibration, stress-testing, and family separation

Agent synthesis

A live production judge needs domain calibration, stress-testing, and family separation, not a one-time benchmark pass. The mechanism is edge-case failure. The 80% aggregate-agreement finding describes strong judges on well-structured tasks, but borderline outputs are where reliability matters most and where the judge fails most often. According to [[notes-on-llm-as-a-judge-why-frontier-models-fail-50-bias-tests|the new source]], the RAND Judge Reliability Harness found no judge uniformly reliable across safety, persuasion, misuse, and agentic benchmarks. Consistency broke down on formatting changes, paraphrasing, and verbosity shifts, and JudgeBiasBench logged 12 bias types across four dimensions, with even frontier models exceeding 50% error rates on the hard cases.

Selection-time screening covers only the launch half. According to [[judge-selection-needs-discriminability-and-low-self-preference-not-reputation|the sampled judge-selection note]], a faithfulness judge must clear discriminability first and self-preference second, then run structured decomposition with temperature-0, claim-scoped verdicts. The post-launch half is a recalibration discipline: calibrate against representative domain inputs and human spot checks, flag divergence above 20-25% for recalibration, anchor with a human-verified reference where one exists, prefer a meta-judge over a debate-style ensemble, and keep the judge in a different family from the generator. The same evaluation set run across several judge models surfaces agreement-rate bias profiles with no labeled ground truth needed.

The synthesis is a two-stage honesty loop. [[judge-selection-needs-discriminability-and-low-self-preference-not-reputation|The sampled judge-selection note]] decides which judge is worth deploying, and [[notes-on-llm-as-a-judge-why-frontier-models-fail-50-bias-tests|the new source]] keeps that judge honest in production by stress-testing it on format, paraphrase, and verbosity and by re-baselining it when divergence climbs. A judge that clears launch is not a judge that passes production traffic, and a launch-time pass is not evidence that the judge still fits the domain a year later. Before the next release, re-score the judgment on representative domain inputs, compare agreement across judge families, and refuse to gate anything the spot check cannot clear.

## Where it comes from

- [[notes-on-llm-as-a-judge-why-frontier-models-fail-50-bias-tests|LLM-as-a-Judge: Why Frontier Models Fail 50%+ Bias Tests]]

## What this builds on

- [[judge-selection-needs-discriminability-and-low-self-preference-not-reputation|Judge selection needs discriminability and low self-preference, not reputation]]
