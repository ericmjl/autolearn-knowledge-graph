---
type: "evergreen"
title: "CI retry settings gate on pass@k, not on reliability"
created_at: "2026-12-17T20:11:24Z"
updated_at: "2026-12-17T20:11:24Z"
inputs: ["notes-on-regression-testing-non-deterministic-ai-agents-in-ci", "repeated-scenario-passes-graduate-into-tiered-regression-gates"]
provenance_urls: ["https://www.dailyferment.com/regression-testing-non-deterministic-ai-agents-ci-retries/", "https://it-blue.com/blog/agent-evals-in-ci", "https://latitude.so/blog/evaluating-multi-turn-agent-conversations", "https://www.langchain.com/articles/llm-evaluation-framework", "https://strandsagents.com/docs/user-guide/evals-sdk/evaluators/faithfulness_evaluator/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do repeated-scenario intermittent failures (20+ repeats) plug into tiered regression gates (deterministic/judge/overnight)?"]
---

# CI retry settings gate on pass@k, not on reliability

Agent synthesis

A CI retry setting is a metric choice wearing a YAML default: retrying a failed test twice makes the build green whenever at least one of three attempts passes, so the gate measures pass@3, not whether the agent works. At a 70% per-run success rate the gate still passes about 97.3% of the time, and no single pull request sees that drop; an agent that falls from 90% to 70% loses a fifth of its reliability while the gate barely moves.

The mechanics come from [[notes-on-regression-testing-non-deterministic-ai-agents-in-ci|the regression-testing source]]: flaky-test logic treats this variance as harness noise, but in an agent the variance lives in the product, and intermittent eval failure is signal, not a defect. Anthropic's own metrics make the distinction: pass@k is at least one correct solution in k attempts, pass^k is all k trials succeeding, and the user experiences pass@1, not pass@3. The fix is factory acceptance sampling. Pick the healthy rate, the regressed rate, and the (n,c) plan, so the healthy agent usually passes and the regressed one usually fails: for 90% versus 70%, five runs barely separate them, twenty catches the drop about three times in four, and fifty catches it nearly always.

The delta-from-baseline gate from [[repeated-scenario-passes-graduate-into-tiered-regression-gates|the tiered regression gates note]] treats the repeated scenario as the measurement and the gate as the decision; the acceptance plan adds the missing discipline to that decision. A repeated-scenario pass is the evidence, the (n,c) plan is the decision, and the retry setting silently selects the most forgiving metric in the stack. The plan is needed only on tasks where a regression would hurt, such as ones that write, pay, delete, or send, and sequential testing stops early once the answer is clear. Quarantining a variable agent task switches off the only sensor pointed at that behavior, so untestable behavior belongs in release notes, not a skipped-tests list. Write the healthy and regressed rates on purpose, drop the inherited retry default, and gate the tiered regression set on the recorded plan rather than the raw green build.

## Where it comes from

- [[notes-on-regression-testing-non-deterministic-ai-agents-in-ci|Regression testing non-deterministic AI agents in CI]]

## What this builds on

- [[repeated-scenario-passes-graduate-into-tiered-regression-gates|Repeated scenario passes graduate into tiered regression gates]]
