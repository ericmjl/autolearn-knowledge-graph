---
type: "evergreen"
title: "Run the reference-solution replay before any agent executes"
created_at: "2026-12-21T06:12:59Z"
updated_at: "2026-12-21T06:12:59Z"
inputs: ["notes-on-policy-graded-evaluation-of-coding-agents-agentpatterns-ai", "two-config-files-make-sandboxed-cyber-evals-reproducible", "solvability-verification-gates-a-configured-eval-from-a-trusted-result"]
provenance_urls: ["https://agentpatterns.ai/verification/policy-graded-agent-evaluation/", "https://www.aisi.gov.uk/blog/inspect-cyber", "https://simonwillison.net/2026/Aug/5/incident-report/", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://inspect.cyber.aisi.org.uk/configuration-validation.html"]
refutation_status: "untested"
answers_questions: ["What does a solvability check consist of for sandboxed cyber evals, and how is it automated before a result is trusted?"]
---

# Run the reference-solution replay before any agent executes

Agent synthesis

Solvability is audited by replaying a task's reference solution under the enforced security tier before any agent executes. A study of 12 model-harness bundles on Terminal-Bench 2.1 graded three nested tiers, a permissive control, a privilege-dropping non-root tier, and a NIST-derived high tier restricting network (SC-7), filesystem (AC-3, SC-39), and privilege (AC-6) together, and reported success rate and token cost as separate columns. That replay split 89 tasks into 50 unaffected, 32 needing a hand-authored policy-compliant solution, and 7 with no admissible solution, and five verifiers rejected valid solutions (see: [[two-config-files-make-sandboxed-cyber-evals-reproducible|two config files make sandboxed cyber evals reproducible]], where solvability is the gate before a result is trusted).

The replay is the cheapest step in the method: it runs before any agent and costs no agent inference (see: [[notes-on-policy-graded-evaluation-of-coding-agents-agentpatterns-ai|the policy-graded eval source]]). In the strict tier, success fell between 7.1 and 18.3 points across the roster and cost rose 16.0% to 167.3%, with Claude Sonnet 5 taking the 18.3-point loss and Grok 4.5 absorbing the 167.3% cost inflation while giving up only 7.1 points. A blocked action starts a new run rather than ending one: across solvable tasks success fell from 72.5% to 65.1%, early stops barely moved from 2.4% to 2.7%, timeouts rose from 12.0% to 16.4%, wrong solutions rose from 12.8% to 15.5%, and 97% of denials were answered by abandoning the blocked path and rebuilding a tool-chain from source. Even passing runs took 13% more wall-clock time, 14% more tool calls, and 26% more tokens.

Where [[solvability-verification-gates-a-configured-eval-from-a-trusted-result|the solvability gate]] moves the check into CI for a whole configuration, the tiered replay adds the per-task answer: which policies foreclose which tasks (see: [[solvability-verification-gates-a-configured-eval-from-a-trusted-result|solvability verification gates a configured eval from a trusted result]]). Boundary-Bench packages the method as an MIT-licensed hardening plugin that layers configurable OS-enforced policy onto Terminal-Bench tasks and emits Inspect AI evaluation logs.

Repair over-specified verifiers additively before comparing runs, because a foreclosed task and an over-specified verifier both score as agent failures. Report both success and token cost columns at every tier, replay the reference solution first, and treat an unaudited number as a measurement of the policy and harness, not the agent.

## Where it comes from

- [[notes-on-policy-graded-evaluation-of-coding-agents-agentpatterns-ai|Policy-Graded Evaluation of Coding Agents — AgentPatterns.ai]]

## What this builds on

- [[two-config-files-make-sandboxed-cyber-evals-reproducible|Two config files make sandboxed cyber evals reproducible]]
- [[solvability-verification-gates-a-configured-eval-from-a-trusted-result|Solvability verification gates a configured eval from a trusted result]]
