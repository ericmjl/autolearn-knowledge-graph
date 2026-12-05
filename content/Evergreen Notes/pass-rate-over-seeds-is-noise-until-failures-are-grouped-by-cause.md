---
type: "evergreen"
title: "Pass-rate over seeds is noise until failures are grouped by cause"
created_at: "2026-12-02T05:03:05Z"
updated_at: "2026-12-02T05:03:05Z"
inputs: ["notes-on-ibm-and-uc-berkeley-diagnose-why-enterprise-agents-fail-using-it-bench-and-mast", "simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates"]
provenance_urls: ["https://huggingface.co/blog/ibm-research/itbenchandmast", "https://agentswarms.fyi/blog/multi-agent-simulation-testing-agentic-workflows-sandbox", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How should a simulated multi-agent swarm's failures be categorized so a pass-rate over seeds is a meaningful success metric?"]
created: "2026-12-02T05:03:05Z"
date: "2026-12-02"
---
Agent synthesis

A pass-rate over seeds is a headline number, not a diagnosis: simulated multi-agent runs only become actionable when each failed seed is labeled by why it failed. Simulation gives you repeatable traces, but a pass-rate alone hides whether a run died because it forgot context, hallucinated a command, or never terminated. The mechanism that fixes this is a failure taxonomy mapped onto the trace, not a bigger seed count. IBM Research and UC Berkeley applied MAST (14 modes across system design, inter-agent misalignment, and task verification, from 1,600+ traces across 7 frameworks) to 310 ITBench SRE traces, and found that the three models failed so differently that their pass-rates would be meaningless: Gemini-3-Flash failed surgically (2.6 failure modes per failed trace), Kimi-K2 compoundingly (4.7), and GPT-OSS-120B catastrophically (5.3, with 24% loss of conversation history).

The fatal vs non-fatal split does the real work. Step repetition appears in over 90% of successful Kimi-K2 runs and must not count as failure, while incorrect verification, unaware-of-termination, premature termination, history loss, and task derailment mark runs that will not recover. Two models with the same success rate fail for entirely different reasons and need different fixes: external verification gates for verification failures, state machines for termination, context hygiene for history loss, not prompt tweaks. The right metric is pass-rate per failure category and per fatal bucket, not pass-rate alone; a harness should emit the failure-mode distribution alongside the percentage (see: sandboxed testing and guardrails for redundant multi-agent systems).

Start with the simplest harness that fixes the seed, caps turns and spend, and records the MAST failure vector per failed seed; only then trust the pass-rate.

## Where it comes from

- [[notes-on-ibm-and-uc-berkeley-diagnose-why-enterprise-agents-fail-using-it-bench-and-mast|IBM and UC Berkeley Diagnose Why Enterprise Agents Fail Using IT-Bench and MAST]]

## What this builds on

- [[simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|Simulation turns multi-agent testing from unit tests to measured pass-rates]]

## Entities mentioned

- [[Entities/Concept/failure-taxonomy|failure taxonomy]] (Concept)
- [[Entities/Concept/incorrect-verification|incorrect verification]] (Concept)
- [[Entities/Concept/step-repetition|step repetition]] (Concept)
- [[Entities/Method/mast|MAST]] (Method)
- [[Entities/Tool/gemini-3-flash|Gemini-3-Flash]] (Tool)
- [[Entities/Tool/gpt-oss-120b|gpt-oss-120B]] (Tool)
- [[Entities/Tool/kimi-k2|Kimi-K2]] (Tool)
- [[Entities/Dataset/it-bench|IT-Bench]] (Dataset)
- [[Entities/Dataset/itbench-sre-traces|ITBench SRE traces]] (Dataset)
- [[Entities/Metric/failure-modes-per-failed-trace|failure modes per failed trace]] (Metric)
- [[Entities/Metric/pass-rate-alone|pass-rate alone]] (Metric)
- [[Entities/Metric/pass-rate-per-failure-category|pass-rate per failure category]] (Metric)
- [[Entities/Organization/ibm|IBM]] (Organization)
- [[Entities/Organization/ibm-research|IBM Research]] (Organization)
- [[Entities/Organization/uc-berkeley|UC Berkeley]] (Organization)
