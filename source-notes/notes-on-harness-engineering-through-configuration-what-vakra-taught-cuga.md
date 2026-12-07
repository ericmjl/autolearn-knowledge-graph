---
type: "source-note"
title: "Notes on: Harness Engineering Through Configuration: What VAKRA Taught CUGA"
raw: "harness-engineering-through-configuration-what-vakra-taught-cuga"
url: "https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra"
created_at: "2026-12-07T01:02:53Z"
updated_at: "2026-12-07T01:02:53Z"
---

# Notes on: Harness Engineering Through Configuration: What VAKRA Taught CUGA

- Source: [[harness-engineering-through-configuration-what-vakra-taught-cuga]]
- Link: <https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra>

## What it says

IBM Research reports how it improved the CUGA open-weight agent on the VAKRA enterprise-agent benchmark without changing the model. With GPT-OSS-120B held constant, the team changed the harness: how tools are exposed, how multi-step tasks execute, and how the answer is produced. A native function-calling mode, a configurable shortlister that trims a large tool catalog before selection, and a final-answer pipeline that formats and cleans the answer, lifted multihop success from 19% to 52.8% and Tool Selection from 12% to 67.9% on VAKRA test tasks. The gains come from configuration, not benchmark-specific code, and the improvements are reusable across deployments.

## Claims drawn from this source

- **An agent is a model plus a harness, and the harness controls what the model sees, how the agent calls tools, and how it gives its final answer.** The article frames the harness as the layer that decides tool exposure, execution mode, and the final answer, and argues that open-weight models in the 100B range often cannot survive a weak harness the way frontier models can.
- **Holding the model constant, harness changes lifted VAKRA scores: multihop from 19% to 52.8% and Tool Selection from 12% to 67.9%.** CUGA first-run scores were 12% on Tool Selection and 19% on multihop, against a LangGraph ReAct reference using the same GPT-OSS-120B model. On the final test set, CUGA scored 47.2% on BI APIs, 67.9% on Tool Selection, 52.8% on multihop, and 33.4% on multihop under policy.
- **The failures examined pointed to the harness, not the model.** Each failure that CUGA examined pointed to the harness rather than to the model. Three harness-side failure modes: hundreds of similar-named tools overwhelm selection, code-first execution commits to a chain before seeing one result, and answers are given in the wrong format or unsupported by the data the agent saw.
- **Three configuration points address the failures.** Native function calling (one real call, examine the result, then pick the next call), a configurable shortlister (llm, embedding, or hybrid strategy over the catalog), and a final-answer pipeline (strict output format, deterministic cleanup, retry gates).
- **Estimated gain split: about 45% function calling, 30% shortlister, 20% final-answer pipeline, 5% smaller changes.** The team estimates the contribution of each configuration point by analogy; they did not test each one alone, so the split is approximate.
- **VAKRA scores re-run the tool calls and check both correctness and groundedness.** Correctness: the tool calls must return the data the reference solution uses, or a judge model (GPT-OSS-120B at temperature 0) decides the answer matches. Groundedness: the judge checks the data from the tools supports the answer. On capability 4, a rule-based check also fails dialogues where the agent broke a tool-use policy.
- **Frontier models still beat the harness-tuned open-weight agent on most capabilities.** GPT-5.5 with a ReAct agent scored 50.3%, 72.2% and 54.7% on capabilities 1 to 3, and only capability 4 (33.4% vs 28.8%) is won by CUGA on GPT-OSS-120B.
- **Gains are kept with regression splits, not viability checks on a single benchmark.** Pull requests to CUGA run against regression splits of the benchmarks; a change that makes the agent worse on VAKRA fails before it merges. The core of CUGA contains no VAKRA-specific code, only an open adapter in cuga-eval.
