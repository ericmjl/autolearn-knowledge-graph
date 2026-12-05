---
type: "source-note"
title: "Notes on: IBM and UC Berkeley Diagnose Why Enterprise Agents Fail Using IT-Bench and MAST"
raw: "ibm-and-uc-berkeley-diagnose-why-enterprise-agents-fail-using-it-bench-and-mast"
url: "https://huggingface.co/blog/ibm-research/itbenchandmast"
created_at: "2026-12-02T05:02:14Z"
updated_at: "2026-12-02T05:02:14Z"
created: "2026-12-02T05:02:14Z"
date: "2026-12-02"
---
- Archived full text: [[ibm-and-uc-berkeley-diagnose-why-enterprise-agents-fail-using-it-bench-and-mast|Full archived text, with credits]]
- Link: <https://huggingface.co/blog/ibm-research/itbenchandmast>

## What it says

IBM Research and UC Berkeley apply the MAST failure taxonomy (14 failure modes across three categories, derived from 1,600+ traces across 7 frameworks) to 310 ITBench SRE traces across three model classes, turning single-number success rates into structured failure signatures that point to targeted fixes.

## Claims drawn from this source

- **MAST is built from 1,600+ traces across 7 frameworks and sorts agent failures into 14 patterns in three categories: system design (FC1), inter-agent misalignment (FC2), and task verification (FC3).** MAST converts unstructured execution logs into structured failure vectors: FC1 examples FM-1.3 step repetition, FM-1.4 loss of conversation history, FM-1.5 unaware of termination; FC2 examples FM-2.2 fail to ask for clarification, FM-2.3 task derailment; FC3 examples FM-3.1 premature termination, FM-3.3 incorrect verification.
- **A single success rate hides why a system failed.** Knowing that an agentic system achieves 14% success on ITBench tells us it failed, but not whether it forgot context, hallucinated a command, or failed to terminate; without MAST, developers resort to blind prompting tweaks.
- **Frontier models fail surgically: Gemini-3-Flash shows 2.6 failure modes per failed trace, while GPT-OSS-120B shows 5.3.** Gemini-3-Flash maintains internal coherence and typically fails on one isolated bottleneck like incorrect verification; GPT-OSS-120B shows compounding failure modes where an early reasoning mismatch poisons context and triggers derailment; Kimi-K2 sits in the middle at 4.7.
- **Incorrect verification (FM-3.3) is the strongest predictor of failure across all models.** Agents consistently declare victory without checking ground truth; FM-3.3 shows a 52% increase in failed Gemini-3-Flash traces versus its successful ones.
- **Failure modes split into non-fatal (recoverable) and fatal (decisive) buckets.** Recoverable modes such as FM-1.3 step repetition (present in over 90% of successful Kimi-K2 runs) and FM-2.6 reasoning-action mismatch show up in successful traces; fatal modes are FM-1.5 aware-of-termination/unaware-termination conditions, FM-3.1 premature termination, FM-1.4 loss of conversation history, FM-2.3 task derailment, and FM-2.2 fail to ask for clarification.
- **Prompt engineering yields modest gains; structural fixes yield larger ones.** Prompt engineering for memory-related failures gives up to 15.6% improvement, while introducing a Summarizer Agent for FM-1.4 or a stricter State Machine for FM-1.5 gives up to 53%.
- **Failure signatures drive the fix, and two models with equal success rates fail for different reasons.** Gemini-3-Flash needs external verification gates (hard tool-mediated evidence before exit), Kimi-K2 needs a deterministic state machine for termination (FM-3.1 and FM-1.5 plus 92% FM-2.6), and GPT-OSS-120B needs aggressive context hygiene and early error detection (FM-1.4 loss of history in 24% of traces, FM-2.6 in 94%).

## Entities mentioned

- [[Entities/Concept/context-hygiene|context hygiene]] (Concept)
- [[Entities/Method/deterministic-state-machine|deterministic state machine]] (Method)
- [[Entities/Method/external-verification-gates|external verification gates]] (Method)
- [[Entities/Method/mast|MAST]] (Method)
- [[Entities/Method/prompt-engineering|prompt-engineering]] (Method)
- [[Entities/Method/state-machine|State Machine]] (Method)
- [[Entities/Method/summarizer-agent|Summarizer Agent]] (Method)
- [[Entities/Tool/gemini-3-flash|Gemini-3-Flash]] (Tool)
- [[Entities/Tool/gpt-oss-120b|gpt-oss-120B]] (Tool)
- [[Entities/Tool/kimi-k2|Kimi-K2]] (Tool)
- [[Entities/Dataset/itbench|ITBench]] (Dataset)
- [[Entities/Organization/ibm-research|IBM Research]] (Organization)
