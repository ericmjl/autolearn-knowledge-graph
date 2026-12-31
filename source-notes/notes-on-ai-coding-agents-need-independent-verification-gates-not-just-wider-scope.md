---
type: "source-note"
title: "Notes on: AI coding agents need independent verification gates, not just wider scope"
raw: "ai-coding-agents-need-independent-verification-gates-not-just-wider-scope"
url: "https://thekernelwire.com/devops/ai-coding-agents-need-independent-verification-gates-not-just-wider-scope"
created_at: "2026-12-31T09:02:29Z"
updated_at: "2026-12-31T09:02:29Z"
---

# Notes on: AI coding agents need independent verification gates, not just wider scope

- Source: [[ai-coding-agents-need-independent-verification-gates-not-just-wider-scope]]
- Link: <https://thekernelwire.com/devops/ai-coding-agents-need-independent-verification-gates-not-just-wider-scope>

## What it says

The article argues that an agent's autonomy is bounded by the strength of its independent verification gate, not by how much code it writes or how few checkpoints it has. Autonomy has three dimensions (scope, checkpoint frequency, verification gate) and the gate carries the most weight. It defines five levels from suggestion mode to unattended autopilot, where the decisive variable is whether something outside the agent's control can validate the output. Skipping levels produces gate failures (vacuous tests, tests fitted to code instead of requirements, integration bugs in production) that more sophisticated agents do not resolve and independent checks do.

## Claims drawn from this source

- **Autonomy has three dimensions and the gate carries the most weight.** Scope covers breadth of work, checkpoint frequency covers human review cadence, and the verification gate covers whether output meets standards. A broad scope with infrequent checkpoints remains acceptable if the gate is robust.
- **A gate the agent can modify provides no actual protection.** When the same system writes the code and the tests, it evaluates its own work. Agents are good at producing tests that pass, and passing is not the same as checking.
- **Five autonomy levels, each defined by gate type.** Level 1 human review of each proposal; Level 2 committed tests the agent cannot modify; Level 3 independent gate plus human spot-checks on critical paths; Level 4 independent gate plus automated detection and rollback; Level 5 independent gate plus automated containment.
- **Level 2 passing tests are a claim, not proof.** Most teams operate at Level 2, and running tests before opening a PR provides value but does not constitute advancement to Level 3 if the agent generated those tests in the same session. The actual gate remains the human reviewer.
- **Level 3 gates are defined by three principles.** Checks derive from requirements, not code; the agent cannot modify them (committed, reviewed, protected via CODEOWNERS and branch protection); a separate process determines pass or fail on criteria a human approved.
- **Kane CLI runs committed requirement-derived tests as the gate.** kane-cli context ingest/extract/review/design generates Markdown test files tied to acceptance criteria; the agent then runs them with kane-cli testrun run --tags smoke --agent --headless, where exit code 0 permits continuation, exit code 1 halts and requires reporting, and exit codes 2 or 3 mean the run failed or timed out.
- **Level 4 runs the gate in parallel with evidence packages.** Parallel runs (kane-cli testrun run --parallel 4) each produce an evidence package of screenshots, console and network logs, and the verdict; a reviewer spot-checking ten pull requests examines ten verdicts and investigates risky ones, instead of line-by-line review of ten diffs.
- **Level 5 adds requirement-synchronization and containment.** kane-cli maintain reconcile re-verifies affected tests after requirements change and kane-cli cover reports which acceptance criteria a run validated; containment (monitoring, feature flags, rollback) belongs to deployment infrastructure and no testing tool handles it.
