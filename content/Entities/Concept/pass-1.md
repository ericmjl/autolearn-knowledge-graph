---
title: "pass@1"
---

pass@1 is a reliability metric for agents, measuring whether a task succeeds on a single attempt; it drops as task duration grows and is affected by prompts, tools and fine-tuning.

**Type:** Concept  
**Mentioned in:** 11 notes

## Notes that mention it

- [[Evergreen Notes/agents-discover-solutions-but-rarely-act-on-them|Agents discover solutions but rarely act on them]] — "prompts that tell the agent to investigate what it finds improve pass@1 on the original benchmarks by 2.6 percent on average."
- [[Evergreen Notes/contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model|Contamination can come from the prompt itself, not only from the harness around the model]] — "cleanup dropped Pass@1 by up to 8.0 points for Opus 4.7"
- [[Evergreen Notes/future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks|Future-commit leakage hides reference fixes inside coding-agent benchmarks]] — "cleanup lowers Pass@1 for every model tested"
- [[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]] — "automatic harness evolution loses to simple test-time scaling under a matched budget (67.4 pass@1"
- [[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]] — "exploration-oriented prompts (+2.57% average pass@1 on the original benchmarks)"
- [[Source Notes/notes-on-beyond-pass-1-a-reliability-science-framework-for-long-horizon-llm-agents|Notes on: Beyond pass@1: A Reliability Science Framework for Long-Horizon LLM Agents]] — "Aggregate pass@1 drops from 76.3% (short) to 52.1% (very-long)"
- [[Source Notes/notes-on-claw-swe-bench-a-benchmark-for-evaluating-openclaw-style-agent-harnesses-on-coding-tasks|Notes on: Claw-SWE-Bench: A Benchmark for Evaluating OpenClaw-style Agent Harnesses on Coding Tasks]] — "Harness choice swings Pass@1 by as much as 24.3 pp at fixed model."
- [[Source Notes/notes-on-rethinking-the-evaluation-of-harness-evolution-for-agents|Notes on: Rethinking the Evaluation of Harness Evolution for Agents]] — "On Terminal-Bench 2.1, Harness Evolution averaged 67.4 pass@1 vs Parallel Sampling 72.3 without unit test cases"
- [[Source Notes/notes-on-scaling-test-time-compute-for-llm-agents|Notes on: Scaling Test-time Compute for LLM Agents]] — "Pass@1 is highest for GPT-4.1 alone (55.76)."
- [[Source Notes/notes-on-you-don-t-need-a-frontier-model-you-need-a-verifier-ai21|Notes on: You don't need a frontier model. You need a verifier. \| AI21]] — "single-shot accuracy (pass@1)"
- [[Evergreen Notes/reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]] — "aggregate pass@1 falls from 76.3% at short horizon to 52.1% at very-long"

## Relations

- contrasts with [[Entities/Concept/pass-10|pass@10]] — "it lifts pass@1 while compressing the explored solution space, so pass@10 and interaction rate fall." ([[Evergreen Notes/agents-discover-solutions-but-rarely-act-on-them|Agents discover solutions but rarely act on them]])
- contrasts with [[Entities/Metric/reliability|Reliability]] — "capability (pass@1) and reliability diverge systematically as task duration increases" ([[Source Notes/notes-on-beyond-pass-1-a-reliability-science-framework-for-long-horizon-llm-agents|Notes on: Beyond pass@1: A Reliability Science Framework for Long-Horizon LLM Agents]])
- contrasts with [[Entities/Metric/pass-k|pass@k]] — "Pass@k sits far above single-shot accuracy (pass@1)" ([[Source Notes/notes-on-you-don-t-need-a-frontier-model-you-need-a-verifier-ai21|Notes on: You don't need a frontier model. You need a verifier. \| AI21]])
- measures [[Entities/Method/exploration-oriented-prompts|exploration-oriented prompts]] — "exploration-oriented prompts (+2.57% average pass@1 on the original benchmarks)" ([[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]])
- measures [[Entities/Tool/gpt-4.1|GPT-4.1]] — "Pass@1 is highest for GPT-4.1 alone (55.76)." ([[Source Notes/notes-on-scaling-test-time-compute-for-llm-agents|Notes on: Scaling Test-time Compute for LLM Agents]])
- measures [[Entities/Concept/harness-evolution|harness evolution]] — "automatic harness evolution loses to simple test-time scaling under a matched budget (67.4 pass@1" ([[Evergreen Notes/harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]])
- measures [[Entities/Concept/harness-evolution|harness evolution]] — "On Terminal-Bench 2.1, Harness Evolution averaged 67.4 pass@1 vs Parallel Sampling 72.3 without unit test cases" ([[Source Notes/notes-on-rethinking-the-evaluation-of-harness-evolution-for-agents|Notes on: Rethinking the Evaluation of Harness Evolution for Agents]])
- measures [[Entities/Tool/kimi-2.6|Kimi 2.6]] — "Pass@1 for every model tested (Opus 4.7 by 8.0 points, Kimi 2.6 by 5.0" ([[Evergreen Notes/future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks|Future-commit leakage hides reference fixes inside coding-agent benchmarks]])
- measures [[Entities/Tool/opus-4.7|Opus 4.7]] — "cleanup dropped Pass@1 by up to 8.0 points for Opus 4.7" ([[Evergreen Notes/contamination-can-come-from-the-prompt-itself-not-only-from-the-harness-around-the-model|Contamination can come from the prompt itself, not only from the harness around the model]])
- measures [[Entities/Tool/opus-4.7|Opus 4.7]] — "cleanup lowers Pass@1 for every model tested (Opus 4.7 by 8.0 points" ([[Evergreen Notes/future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks|Future-commit leakage hides reference fixes inside coding-agent benchmarks]])
- measures [[Entities/Tool/qwen-3.6-flash|Qwen 3.6-flash]] — "Pass@1 for every model tested (Opus 4.7 by 8.0 points, Kimi 2.6 by 5.0, Qwen 3.6-flash by 2.0)" ([[Evergreen Notes/future-commit-leakage-hides-reference-fixes-inside-coding-agent-benchmarks|Future-commit leakage hides reference fixes inside coding-agent benchmarks]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
