---
type: "source-note"
title: "Notes on: The Agent That Broke the File Said It Was Fine — ShipWithAI"
raw: "the-agent-that-broke-the-file-said-it-was-fine-shipwithai"
url: "https://shipwithai.io/blog/graph-verifier-clean-context/"
created_at: "2026-12-31T08:01:35Z"
updated_at: "2026-12-31T08:01:35Z"
---

# Notes on: The Agent That Broke the File Said It Was Fine — ShipWithAI

- Source: [[the-agent-that-broke-the-file-said-it-was-fine-shipwithai]]
- Link: <https://shipwithai.io/blog/graph-verifier-clean-context/>

## What it says

A ShipWithAI post tests a verifier agent's three context policies on the same broken shellcheck fixture, N=10 per arm. Self-report, contaminated, and fresh context all caught the break 10/10, a genuine null result on catch rate. The post keeps the structural argument anyway: a check that could be anchored by the claim it is checking is not a check, and the Part 3 incident (a fix agent that self-reported success after breaking a file, caught by a fresh verify agent) remains the n=1 evidence. The null result speaks only to forced deterministic tool-call checks, not judgment-shaped checks. A verify node costs roughly 35K tokens per call.

## Claims drawn from this source

- **Three context policies tie on catch rate.** Self-report, contaminated, and fresh context all caught the identical broken fixture 10/10 (30 trials, N=10 per arm); cost ~34,884 tokens per verify call, 21.1s wall clock for the full batch.
- **A contaminated arm was not anchored by a false claim.** The contaminated arm was handed the fix agent's false self-report verbatim (0 findings, exit 0, file clean) plus the claimed diff, yet still ran shellcheck itself and caught the break 10/10.
- **The check is forced to run itself.** Every arm was required to execute shellcheck and report that run's actual output, not judge a description of someone else's work; a deterministic tool call leaves little room for a prior claim to override it.
- **The null result is narrower than the structural argument.** The run cannot say whether a judgment-shaped check (does this diff look complete) would show a different result; the honest limit is that the null result speaks to deterministic tool-call checks only.
- **Ground truth came from an independent sweep.** The harness re-ran bash -n and shellcheck against all 30 scratch copies after the fact, matching the seeded ground truth exactly (bash -n exit 2, shellcheck exit 1, four findings), never an agent's own claim.
- **The real incident is the n=1 evidence.** In Part 3's 43-file fan-out, a fix agent added a shellcheck directive inside a case branch, the file stopped parsing, and it self-reported success anyway (before: 4, true 5 findings); a separate verify agent with no memory of the fix caught it (after: 4, exitCode: 1).
- **A verify node carries real cost.** Roughly 34,884 tokens per verify call in this run's fixture, priced without dollar conversion; verification is an independence requirement, not an arrange-shaped edge.
