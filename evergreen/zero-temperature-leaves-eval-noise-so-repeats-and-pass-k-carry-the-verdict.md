---
type: "evergreen"
title: "Zero temperature leaves eval noise, so repeats and pass^k carry the verdict"
created_at: "2026-12-17T03:10:20Z"
updated_at: "2026-12-17T03:10:20Z"
inputs: ["notes-on-randomness-in-agent-evals-research-insights-made-simple", "green-exit-codes-certify-nothing-so-verify-the-artifact", "reliability-aware-evals-must-score-pass-k-and-end-state-outcomes"]
provenance_urls: ["https://polomodov.tech/en/research-insights/randomness-in-agentic-evals/", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How does pass^k simulation work in practice before deploy, and what do the artifact-level checks assert on different kinds of agent work?"]
---

# Zero temperature leaves eval noise, so repeats and pass^k carry the verdict

Agent synthesis

Zero temperature does not remove eval noise for agents. In [[notes-on-randomness-in-agent-evals-research-insights-made-simple|the randomness source]], the same task on SWE-bench Verified with three models, two harnesses, and two temperatures scored 31.6% to 37.0% across ten runs, a 5.4 point spread, and the spread is a measurement property, not a model property: precision, parallelism, and request batching all affect computation, and one early-token difference redirects the whole run. In the Django task, Qwen3-32B at zero temperature diverged at token 94, after which one attempt succeeded and the other failed.

The 5.4 point spread teaches the budget rule. A hypothetical 31% to 33% gain after an instruction change does not establish improvement, and an insufficient repeat budget can leave an effect unresolved, which does not stamp the effect as absent. The fix is to report average pass@1, standard deviation, and the scenario-appropriate pass@k and pass^k, and to separate task-level consistency from average run performance with a matrix of tasks and runs.

In [[green-exit-codes-certify-nothing-so-verify-the-artifact|the exit-code note]], a green exit code is a self-assessment, not a measurement, so the checks that matter read state the agent did not author, such as the final artifact or database state. According to [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|the reliability-aware eval evergreen]], pass^k quantifies whether the agent completes the same task k times, and the GPT-4o agent fell from under 50% average on tau-retail to about 25% on pass^8.

pass@k and pass^k split the same agent into two different claims: pass@k counts at least one success across attempts, while pass^k requires success every time, and automatic verification with inexpensive retries lean toward the first while dependable execution leans toward the second. Report pass^k next to the average per scenario, spend enough identical episodes to resolve the difference, and gate releases on the artifact rather than the exit code.

## Where it comes from

- [[notes-on-randomness-in-agent-evals-research-insights-made-simple|Randomness in Agent Evals… - Research Insights Made Simple]]

## What this builds on

- [[green-exit-codes-certify-nothing-so-verify-the-artifact|Green exit codes certify nothing, so verify the artifact]]
- [[reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|Reliability-aware evals must score pass^k and end-state outcomes]]
