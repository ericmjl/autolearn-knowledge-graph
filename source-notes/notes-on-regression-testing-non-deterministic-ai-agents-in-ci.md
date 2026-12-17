---
type: "source-note"
title: "Notes on: Regression testing non-deterministic AI agents in CI"
raw: "regression-testing-non-deterministic-ai-agents-in-ci"
url: "https://www.dailyferment.com/regression-testing-non-deterministic-ai-agents-ci-retries/"
created_at: "2026-12-17T20:02:51Z"
updated_at: "2026-12-17T20:02:51Z"
---

# Notes on: Regression testing non-deterministic AI agents in CI

- Source: [[regression-testing-non-deterministic-ai-agents-in-ci]]
- Link: <https://www.dailyferment.com/regression-testing-non-deterministic-ai-agents-ci-retries/>

## What it says

The piece argues that a CI retry policy for non-deterministic agents is a metric choice, not a reliability feature. Retrying a failed test twice means the gate passes whenever at least one of up to three attempts succeeds, which is pass@3 by definition; an agent at 70% per-run success still passes that gate about 97.3% of the time, so retry settings inherited from login-form test config hide the regression. The author borrows factory acceptance sampling (n,c plans) to show that twenty-run plans catch a 90%→70% drop about three times in four, that quarantining an agent test switches off the only sensor on that behavior, and that non-deterministic agents need distributional readouts rather than a single green build.

## Claims drawn from this source

- **Retry-twice gates measure pass@3.** Retrying a failed test twice runs up to three attempts and stops at the first success, so the green build means at least one of three passed: pass@3 by definition. An agent that falls from 90% to 70% per-run success still moves the gate only from 99.9% to 97.3% pass probability, which pulls no red flags on any single pull request.
- **Agent failure is signal, not flakiness.** Tian Pan's distinction is that a traditional test that fails intermittently is a bug to fix while an LLM eval that fails intermittently might be signal. The variance lives in the product: the same task, same agent, and same prompt produce different tool calls, orderings, and sometimes different outcomes.
- **Pass@k and pass^k measure different things.** Anthropic defines pass@k as the likelihood of at least one correct solution in k attempts and pass^k as the probability that all k trials succeed. A 75% per-trial success rate over three trials gives (0.75)^3, about 42%, for pass^3, and pass@1 is what a user experiences, since a user gets a single attempt.
- **Acceptance-sampling arithmetic separates healthy from regressed agents.** Writing the gate as an (n,c) plan, retries of 2 means n=3 and c=2 of 3, rejected only if all three are defective. For a healthy 90% versus a regressed 70% agent, five runs barely separate them, twenty runs catch the regression about three times in four, and fifty runs catch it nearly always.
- **Judges add their own noise on top of agent variance.** Bhattacharya showed 200 frozen responses through the same judge produced 14 verdict flips, and his line is "A 95% pass rate at 0.6 judge agreement is noise". The arithmetic in this piece does not touch judge variance, so the two uncertainties stack.
- **Sequential testing cuts trials without hiding regressions.** AgentAssay's preprint proposes three-valued verdicts (PASS, FAIL, INCONCLUSIVE), sequential testing, and adaptive trial budgets, reporting a 78% reduction in trials via a sequential probability ratio test. The sampling plan is needed only on tasks where a regression would hurt, such as ones that write, pay, delete, or send, and sequential testing stops early once the answer is clear.
- **Quarantine switches off the only sensor on agent behavior.** Quarantining a flaky login test is sensible housekeeping, but quarantining an agent test switches off the only sensor pointed at that behavior. If an agent task is too variable to gate, that is a finding about the agent and belongs in the release notes, not in a skipped-tests list.
