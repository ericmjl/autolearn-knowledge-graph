---
type: "source-note"
title: "Notes on: Policy-Graded Evaluation of Coding Agents — AgentPatterns.ai"
raw: "policy-graded-evaluation-of-coding-agents-agentpatterns-ai"
url: "https://agentpatterns.ai/verification/policy-graded-agent-evaluation/"
created_at: "2026-12-21T06:04:47Z"
updated_at: "2026-12-21T06:04:47Z"
---

# Notes on: Policy-Graded Evaluation of Coding Agents — AgentPatterns.ai

- Source: [[policy-graded-evaluation-of-coding-agents-agentpatterns-ai]]
- Link: <https://agentpatterns.ai/verification/policy-graded-agent-evaluation/>

## What it says

A study of 12 model-harness bundles on Terminal-Bench 2.1 grades agents at nested security tiers and reports success rate and token cost as separate columns, with a solvability audit as the gate before any agent runs. The audit replays each task's reference solution under the strict tier: 50 of 89 tasks pass unchanged, 32 need a hand-authored policy-compliant solution, and 7 have no admissible solution, and five verifiers also rejected valid solutions. Under the strict tier, success fell 7.1 to 18.3 points and cost rose 16.0% to 167.3% across the roster, with the dominant response to a denial being workaround construction at 97%, and passing runs still consuming 13% more wall-clock, 14% more tool calls, and 26% more tokens.

## Claims drawn from this source

- **Policy-graded evaluation scores agents per enforced security tier.** Run a benchmark once per tier up to the policy the agent will deploy under and report success rate and token cost as separate columns.
- **Three nested tiers are used in the study.** A permissive control, a non-root tier dropping privilege only, and a NIST-derived high tier restricting network (SC-7), filesystem (AC-3, SC-39), and privilege (AC-6) together.
- **The strict tier routes egress through a default-deny loopback proxy.** The high tier uses a 205-domain allow-list, read-only /usr, /bin, /etc, /var mounts, and an unprivileged process with no_new_privs set.
- **Solvability is audited before any agent runs.** The study replays each task's reference solution under the strict tier and records whether it passes unchanged.
- **Reference-solution replay splits 89 tasks into three groups.** 50 tasks are unaffected, 32 need a hand-authored policy-compliant solution, and 7 have no admissible solution.
- **Five verifiers rejected valid solutions.** One verifier checked only /usr/local/bin and missed a workspace build.
- **Strict tiers cut success and raise cost across the roster.** Success fell 7.1 to 18.3 points and cost rose 16.0% to 167.3%; Claude Sonnet 5 took the 18.3-point loss, Grok 4.5 absorbed 167.3% cost inflation but only lost 7.1 points.
- **A blocked action restarts a run, and workaround construction is the dominant response.** Across solvable tasks success fell from 72.5% to 65.1% while early stops barely moved (2.4% to 2.7%), timeouts rose from 12.0% to 16.4%, and wrong solutions rose from 12.8% to 15.5%; 97% of denials were answered by abandoning the blocked path and rebuilding a tool-chain from source.
- **Hardened passing runs still consume more tokens and calls.** Even runs that passed took 13% more wall-clock time, 14% more tool calls, and 26% more tokens.
- **Boundary-Bench packages the method as Inspect AI logs.** Boundary-Bench is an MIT-licensed hardening plugin that layers configurable OS-enforced policy onto Terminal-Bench tasks; its cheapest step replays the reference solution before any agent runs.
