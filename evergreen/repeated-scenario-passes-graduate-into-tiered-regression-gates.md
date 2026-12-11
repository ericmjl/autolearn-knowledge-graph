---
type: "evergreen"
title: "Repeated scenario passes graduate into tiered regression gates"
created_at: "2026-12-11T14:10:53Z"
updated_at: "2026-12-11T14:13:59Z"
inputs: ["notes-on-agent-evals-in-ci-regression-gates-for-trajectories-and-tool-calls", "repeated-scenario-passes-expose-intermittent-trajectory-failures-that-single-checks-hide"]
provenance_urls: ["https://it-blue.com/blog/agent-evals-in-ci", "https://latitude.so/blog/evaluating-multi-turn-agent-conversations", "https://www.langchain.com/articles/llm-evaluation-framework", "https://strandsagents.com/docs/user-guide/evals-sdk/evaluators/faithfulness_evaluator/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do repeated scenario passes work in production for agent evaluation: what scales, what does simulation cost, and where do failures get captured and replayed?"]
---

# Repeated scenario passes graduate into tiered regression gates

Agent synthesis

Repeated scenario passes expose intermittent failures that single checks hide, but a score that never blocks a merge does not move behavior. The same repeats graduate into tiered regression gates: deterministic checks on every commit, judge-based scoring at merge, and the full regression set overnight, gated on the delta from a main-branch baseline rather than the absolute score.

In [[notes-on-agent-evals-in-ci-regression-gates-for-trajectories-and-tool-calls|the CI source]], the trajectory is the unit under test: the sequence of tool calls, the arguments they carry, and the state they leave behind. Single-step evals stop the agent after one decision and inspect that step; full-turn evals score the final response, trajectory, and state changes as one outcome. The caution is strict sequence matching: agents reach correct results through valid paths the test author did not anticipate, so exact-order assertions stay only where order is a correctness or safety requirement. In [[repeated-scenario-passes-expose-intermittent-trajectory-failures-that-single-checks-hide|the sampled intermittent-failure note]], the fix is running the same scenario 20 or more times before shipping; that repetition becomes an enforceable gate. A suite that falls from 96 to 91 percent has regressed even if it still clears a 90 percent threshold, and a slow LLM-judge gate loses its required status within weeks, so non-deterministic cases run three trials with majority pass so sampling noise is not mistaken for regression.

The missing discipline sits in what the failures become. In [[notes-on-agent-evals-in-ci-regression-gates-for-trajectories-and-tool-calls|the CI source]], 20 to 50 tasks drawn from real failures are a sufficient start, online judges score sampled production traces against a rubric, and a trace flagged online becomes a new offline case. Cost per task and trial, roughly $0.61 with 96 percent of the agent's cost in input tokens, makes a 100-case three-repeat suite a measurable line item on every pull request, so cost ceilings belong in the deterministic tier. Judges need calibration: score at temperature zero, write rubrics that name explicit conditions, and check output against human labels, because an uncalibrated judge produces a number, not a measurement. The scenario is the measurement. The gate is the decision.

The durable asset is the private, product-specific suite that grows with every production failure, versioned beside the code. The measurement comes from [[repeated-scenario-passes-expose-intermittent-trajectory-failures-that-single-checks-hide|the sampled intermittent-failure note]] and the gate comes from [[notes-on-agent-evals-in-ci-regression-gates-for-trajectories-and-tool-calls|the CI source]]. Run the same scenario 20 times, score the delta from a recorded baseline, block once the drop exceeds a margin, and add every production trace that trips the online judge as the next offline case.

## Where it comes from

- [[notes-on-agent-evals-in-ci-regression-gates-for-trajectories-and-tool-calls|Agent Evals in CI: Regression Gates for Trajectories and Tool Calls]]

## What this builds on

- [[repeated-scenario-passes-expose-intermittent-trajectory-failures-that-single-checks-hide|Repeated scenario passes expose intermittent trajectory failures that single checks hide]]
