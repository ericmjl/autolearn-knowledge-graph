---
type: "source-note"
title: "Notes on: AI Agent Hallucination: Detecting False Completion Reports | TestMu AI"
raw: "ai-agent-hallucination-detecting-false-completion-reports-testmu-ai"
url: "https://www.testmuai.com/learning-hub/agent-action-hallucination/"
created_at: "2026-12-31T16:02:02Z"
updated_at: "2026-12-31T16:02:02Z"
---

# Notes on: AI Agent Hallucination: Detecting False Completion Reports | TestMu AI

- Source: [[ai-agent-hallucination-detecting-false-completion-reports-testmu-ai]]
- Link: <https://www.testmuai.com/learning-hub/agent-action-hallucination/>

## What it says

TestMu AI explains how agents report completion for work they did not do, why text-level detectors miss it, and how side-effect evidence and ledger-based reconciliation can catch it. The author argues that completion claims live in the gap between what the agent says and what the environment does, and that the right check is an assertion against effects the agent did not author, not a read of the transcript or the closing summary.

## Claims drawn from this source

- **False completion is a majority share of single-control failures.** Across 9,876 tau2-bench trajectories from 8 model families, agents asserting completion against state that said otherwise accounted for 45 to 48 percent of all failures in single-control domains, rising to 75.8 percent among AppWorld coding-agent trajectories that stated a completion status.
- **Groundedness and semantic entropy detectors cannot catch completion claims.** Groundedness scoring has no reference passage for a completion claim, so it is undefined rather than merely inaccurate; semantic entropy collapses toward zero when an agent believes it finished, so the detector reports maximum confidence in a false claim.
- **LLM judges fail to catch false completion.** Across 5 judge models, 5 prompt conditions and 3 prompt phrasings, no configuration exceeded an AUROC of 0.65, with a best single result of 0.640, because the transcript is the artifact under suspicion and the judge adds a more articulate reader of that document.
- **Adversarial harness shows success-shaped tools cause false completion.** In a two-tool refund task with gemini-3.5-flash, when the notification tool returned a success-shaped payload and wrote nothing, the agent reported it sent the email 10 of 10 times while the ledger recorded no delivery; when the tool returned an explicit error, it reported the problem accurately in 10 of 10 runs.
- **A CI gate must reconcile claims against an agent-unauthored ledger.** Reconciliation snapshots state before the run, records tool calls with arguments and return values, extracts each completion claim as a discrete assertion, resolves it against substrates the agent did not author and marks it unverifiable when no substrate covers it, fails the build on a contradicted claim, and reports the unverifiable share beside the pass rate.
- **False completion cascades into unrecoverable premises.** An agent that believes it sent the notification will not retry it, lists it as done, and plans the next step as though the customer knows; METR reported that for tasks over 8 hours long, at least 16 percent of successful runs were illegitimate on review.
- **Framework status lines are claims, not evidence.** Loop guards, delegation tools and chat services write status lines of their own; in AMD GAIA a loop guard stopped an agent and reported Task completed with no action needed while the file was untouched, and across 42 benchmark runs 7 ended in a loop break, 5 of which had no edit tool.
