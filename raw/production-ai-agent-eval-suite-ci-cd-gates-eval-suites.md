---
type: "raw-source"
title: "Production AI Agent Eval Suite: CI/CD Gates | Eval Suites"
url: "https://www.evalsuites.com/guides/production-ai-agent-eval-suite-ci-cd"
url_aliases: []
url_sha256: "ffd60a8231ad17b4"
fetched_at: "2026-12-15T16:02:21Z"
fetch_status: "ok"
added: "2026-12-15T16:02:21Z"
---

# Production AI Agent Eval Suite: CI/CD Gates | Eval Suites

- What this is: Web page from Eval Suites, dated 2026-11-15.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How do teams operationalize repeated paired trials and inconclusive gates when a single agent eval run costs minutes or dollars?
- Link: <https://www.evalsuites.com/guides/production-ai-agent-eval-suite-ci-cd>

---

Build a production AI agent eval suite with CI/CD release gates
In brief
Build a production AI agent eval suite from versioned tasks, resettable environments and checks with clear pass conditions. Gate changes on stable, high-impact checks. Run slower cases before release and keep a named owner for each threshold and exception.
What a production agent eval suite actually contains
An agent eval suite has three parts: tasks, environments, and scorers. The task is the instruction plus any starting state. The environment is what the agent can touch, like a repo, a database, a fake airline API. The scorer decides pass or fail, and it should read the final state of the environment whenever it can, not the agent's own description of what it did.
That last point matters more than people expect. Agents narrate success they didn't achieve. τ-bench grades by comparing the database state at the end of a conversation against an annotated goal state, which is why its results are hard to game with confident prose.[1]
- Tasks: 30 to 200 real cases pulled from production logs, support tickets, and bugs you've already shipped once.
- Environments: containers or mocks the agent can break without hurting anything. Inspect AI supports Docker and other sandboxes per sample.[4]
- Scorers: state checks and schema checks first, model-graded rubrics only where nothing deterministic exists.
What belongs in an LLM quality assurance checklist?
Give each QA check a stage and an owner. Use known failures during development, repeatable checks in a pull request and measurable outcomes before you release.
How many times should each agent task run?
Run each task more than once. A single pass tells you the agent can succeed, not that it will. The τ-bench authors introduced pass^k, the chance an agent succeeds on all k independent tries of the same task, and reported that strong function-calling agents dropped below 25% on pass^8 in the retail domain.[1] That gap between "sometimes works" and "works every time" is exactly what customers feel.
For a small example, run two tasks three times each from the same starting state. If one task passes all three runs and the other passes two, the trial pass rate is 5/6 (83.3%) and the task-level pass^3 estimate is 1/2 (50%). Both tasks pass at least once, so pass@3 is 2/2 (100%). HumanEval uses pass@k for at least one success in k attempts.[2] Use it when a verifier can select a working candidate. For a user who needs every independent attempt to succeed, report pass^k. Report the trial count and reset the environment between attempts so one run cannot affect the next.[1]
Choose k to match the number of attempts your application allows. Record the cost per attempt and how you verify a candidate. Counting a retry as a fresh success would overstate first-attempt reliability.
Which checks should block a merge?
Block merges only on checks that are fast, cheap, and stable. Everything else should report, not block. A gate that flakes once a week teaches the team to click "re-run" without reading it.
A critical duplicate write has a different tolerance from runtime variation. In the simulated refund fixture, allow zero new duplicate credits. If the ledger records two posted credits for the same confirmed operation, block release and attach the trace even when the overall pass rate rises.
Run a paired prompt regression before merging
For the workflow below, add Promptfoo as a project dev dependency and commit the npm lockfile. The example assumes a trusted pull request with access to the configured OpenAI secret. For forked pull requests, use a fixture-only configuration that needs no provider credentials.[3] CI installs the locked version before running the saved configuration. Promptfoo ships a GitHub Action that runs an eval on pull requests and comments the before-and-after results, which covers the smoke and regression tiers for most teams.[5] DeepEval documents a pytest-style flow for the same job if your stack is Python-first.[6]
How do you keep score changes from being noise?
Report a confidence interval next to every score. One changed result moves the score on a 50-task suite by two percentage points. Inspect which cases changed before interpreting the difference. Evan Miller’s "Adding Error Bars to Evals" paper recommends standard errors, clustered when questions share a source, and paired comparisons when you test two models on the same questions.[7]
- Compare the new version and the old version on the same tasks in the same run, so per-task difficulty cancels out.
- Set the regression tolerance from the observed spread across reruns, not from a number that sounded strict.
- Pin model versions, temperature, and tool mocks. Log all three with each result.
If every case has one binary outcome per version, use the switches between pass and fail to evaluate the change. Build a paired table for McNemar’s test.
How do you test LLM runtime before release?
Run the baseline and candidate on the same task mix, concurrency and cache settings. Measure request start to completed result, define how you report timeouts, and record the model version and number of requests. Report cold and warm runs separately when startup affects the result.
For an illustrative release check, run 100 cases per version at concurrency 4. Save p50, p95, timeouts and total cost. Your own baseline and user latency budget should determine the threshold. Treat a small or uneven sample as a reason to repeat the run before changing the gate.
Should you test the user side of the conversation too?
Yes, if your agent works with people who also take actions. τ²-bench models this as a dual-control environment, where both the agent and a simulated user can change shared state, as in telecom troubleshooting where the user has to toggle settings on their own phone.[8] The authors report a significant performance drop when agents move from solo work to guiding a user.[8]
You don't need their whole framework to apply the idea. Add a handful of tasks where success requires the agent to give correct instructions and then verify the user followed them.
Where to start this week
- Pull 30 real failures from logs or tickets and write each as a task with an end-state check.
- Wire those 30 into a PR gate with a single trial and a tolerance band.
- Schedule a nightly job that runs them three times and records pass^3 and cost.
- Add public suites for coverage you can't build yourself, such as tool calling or prompt injection, from the agents category in this registry.
If you already use Inspect AI, the inspect_evals repository has many public benchmarks packaged as tasks you can run with one command.[9]
Frequently asked questions
Related suites
Browse all Agents & Tool Use eval suites
Related reading
Sources
- 1. τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains · arXiv:2406.12045 (Sierra) · Paper ·
- 2. Evaluating Large Language Models Trained on Code · Chen et al. · Paper ·
- 3. GitHub Actions workflow events and pull requests from forks · GitHub · Official docs ·
- 4. Inspect AI: Sandboxing · UK AI Security Institute · Official docs ·
- 5. Promptfoo: GitHub Action integration · Promptfoo · Official docs ·
- 6. DeepEval: Unit testing in CI/CD · Confident AI · Official docs ·
- 7. Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations · Evan Miller, arXiv:2411.00640 · Paper ·
- 8. τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment · arXiv:2506.07982 (Sierra) · Paper ·
- 9. inspect_evals repository · UK AI Security Institute (GitHub) · Repository ·
