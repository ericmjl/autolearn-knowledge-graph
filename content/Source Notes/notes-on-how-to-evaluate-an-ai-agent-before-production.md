---
type: "source-note"
title: "Notes on: How to evaluate an AI agent before production"
raw: "how-to-evaluate-an-ai-agent-before-production"
url: "https://pimento.cloud/en/blog/ai-agent-evaluation-before-production"
created_at: "2026-12-05T22:03:03Z"
updated_at: "2026-12-05T22:03:03Z"
created: "2026-12-05T22:03:03Z"
date: "2026-12-05"
---
- Archived full text: [[how-to-evaluate-an-ai-agent-before-production|Full archived text, with credits]]
- Link: <https://pimento.cloud/en/blog/ai-agent-evaluation-before-production>

## What it says

Pimento's practical guide to building an evaluation process for an agent, from a single tool call to the end state and security, with quality gates before every change, pass^k estimation of non-determinism, and a calibrated LLM judge plus humans in the loop. The authors argue that grading only the final answer misses errors inside the trajectory and that production failures must become regression tests.

## Claims drawn from this source

- **Final-answer grading misses errors inside the trajectory.** The authors list wrong tool, wrong arguments, unnecessary calls, loops, actions without permission, and correct results reached the wrong way, and the tau-bench authors add that comparing database state after the conversation against the goal state is a necessary, not sufficient, condition: an agent can process a return without the required user confirmation.
- **Agents are evaluated at four levels.** Tool call, trajectory, task outcome, and security. Trajectory runs against rules (what is forbidden, what is required before an action) rather than a single golden path; the task outcome compares post-task system state against the goal; security tests indirect prompt injection with AgentDojo's 97 tasks and 629 injection cases.
- **Every change passes quality gates on a fixed regression set.** Precision, hallucination, tool-call correctness, and security gates run before every prompt, model, engine, tool, or retrieval change; thresholds are set per business process and written down before the test, and the regression set only grows.
- **Pass^k replaces single-run scoring for non-deterministic agents.** The authors define pass^k as the probability that all k independent attempts at a task succeed, estimated as C(c,k)/C(n,k), and contrast it with pass@k, which rises with k. In the tau-bench 2024 paper, best function-calling agents solved fewer than half the tasks and pass^8 in retail dropped below 25%; at 75% per-attempt success, three consecutive attempts succeed only about 42% of the time (0.75^3).
- **Temperature 0 does not stabilize outputs.** Thinking Machines showed 1,000 completions of the same prompt at temperature 0 produced 80 different versions, because the numerical result depends on batch size, and batch size depends on server load; the authors also report that text at temperature 0 changed when a drafter was enabled or when four requests ran concurrently.
- **An LLM judge needs binary criteria, reasoning, an unknown option, and a different model family.** Zheng et al. (2023) found judges preferred whichever answer came first (even GPT-4 gave the same verdict after swapping order in only ~65% of cases), weaker models were fooled 91.3% of the time by padded length while GPT-4 was fooled 8.7%, and GPT-4 rated its own answers about 10% higher than humans did. Binary criteria beat 1-10 scales, and self-preference toward one's own family is real, so a judge from a different family is required.
- **Calibrate the judge with Cohen's kappa, not raw agreement.** If 5% of cases contain an error, a judge that always says pass records 95% raw agreement and catches nothing; the authors compute the chance-corrected kappa and separately track which real errors the judge catches and which correct cases it wrongly rejects, repeating calibration after every rubric or judge-model change.
- **Production failures become regression tests in a loop.** Production trajectories go into one store with prompt, model, and tool versions; judges and people classify them with error types; trajectories are grouped by task type and error type; each group yields new test cases with a recorded expected outcome that join the regression set. Anthropic advises starting with 20-50 simple tasks drawn from real failures. Humans approve write and outbound actions, sample trajectories, settle disputed cases, and provide labels, and grading is done by someone who knows the process.

## Entities mentioned

- [[Entities/Concept/quality-gate|Quality Gate]] (Concept)
- [[Entities/Concept/regression-set|regression set]] (Concept)
- [[Entities/Concept/single-run-scoring|single-run scoring]] (Concept)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Tool/agentdojo|AgentDojo]] (Tool)
- [[Entities/Tool/gpt-4|GPT-4]] (Tool)
- [[Entities/Dataset/tau-bench|tau-bench]] (Dataset)
- [[Entities/Metric/cohen-s-kappa|Cohen's kappa]] (Metric)
- [[Entities/Metric/pass-k|pass@k]] (Metric)
- [[Entities/Organization/anthropic|Anthropic]] (Organization)
- [[Entities/Organization/thinking-machines|Thinking Machines]] (Organization)
