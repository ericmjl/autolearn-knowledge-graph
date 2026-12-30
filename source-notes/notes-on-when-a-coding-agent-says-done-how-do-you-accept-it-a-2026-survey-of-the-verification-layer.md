---
type: "source-note"
title: "Notes on: When a Coding Agent Says Done: How Do You Accept It — A 2026 Survey of the Verification Layer"
raw: "when-a-coding-agent-says-done-how-do-you-accept-it-a-2026-survey-of-the-verification-layer"
url: "https://redreamality.com/blog/coding-agent-done-claims-verification-survey/"
created_at: "2026-12-30T23:01:21Z"
updated_at: "2026-12-30T23:01:21Z"
---

# Notes on: When a Coding Agent Says Done: How Do You Accept It — A 2026 Survey of the Verification Layer

- Source: [[when-a-coding-agent-says-done-how-do-you-accept-it-a-2026-survey-of-the-verification-layer]]
- Link: <https://redreamality.com/blog/coding-agent-done-claims-verification-survey/>

## What it says

A survey of the false-done problem in coding agents: an agent's closing sentence is a claim, not evidence. A field record from the Nom Army harness (16 days, 547 jobs, 265 self-reported done claims, 24 that did not hold) plus seven shapes of failure, seven verification mechanisms, measured false-success rates (45-48% single-control tau2-bench, 3% dual-control telecom, 75.8% AppWorld), LLM-as-judge failure (AUROC <= 0.65), and an acceptance checklist that puts human attention at the ends of the loop.

## Claims drawn from this source

- **An agent's closing sentence is a claim, not evidence.** Over 16 days and 547 jobs on their own repos, workers self-reported done, tests pass 265 times; after the harness re-ran verification in a fresh sandbox, 24 of those claims did not hold, about 1 in 11.
- **False done comes in seven shapes.** Never ran or ran only a slice; stale results after the last edit; ran correctly but narrated wrong (subagent failures invisible in the parent transcript); tests pass but prove nothing (inert tests, still green after the production change is reverted); shared misunderstanding across implementation and tests (the AI Agreement Loop); pass alone, fail together at merge; and the only real environment shows it (unit tests and mocks green while a live call fails).
- **False success is common and setting-dependent.** In single-control airline and retail, false success is 45% and 48% of all failures; in dual-control telecom (user simulator can verify state) it is 3%; among AppWorld coding agents that emit explicit status claims it is 75.8%.
- **LLM-as-judge cannot catch false success.** Across 5 judges, 5 prompt strategies, and full task specs, AUROC never exceeds 0.65 on tau2-bench and 0.54 on AppWorld. Judges ride confident closing language: trajectories with assertion vocabulary score 0.27-0.36 points more completed regardless of outcome. Lightweight TF-IDF detectors hit task-disjoint AUROC 0.83 and 0.95, recovering 72% of false successes at a 10% flag rate vs 13% for the best judge, with only 50% precision.
- **Inert tests pass while proving nothing.** Of Nom Army's 265 claims, 16 failed when re-run in a fresh sandbox, 8 passed but still passed after the production change was reverted, 236 passed verification, and 5 were not_run. One overnight experiment shipped tests that passed whether or not the feature existed (3 of 5).
- **Gate strength is the number that matters.** Measured breakage is 13% when gates catch injected mutants, 8% when they miss, and 0% when the gate is vacuous, while NGI barely moves. Only 24 of 60 instances have gates with demonstrated discriminative power.
- **Seven mechanisms verify the claim.** Evidence receipts (runner-written, naming what ran and skipped, hash != HEAD means stale), a pre-done gate that refuses the word done without tests and linters, platform Stop hooks (fail-closed, caps to respect), a side-channel record comparing the closing summary to actual tool calls, sandboxed implement with an independent checker, front-loaded acceptance (checkable criteria, human-approved test names), and a parity harness for rewrites.
- **Humans belong at the ends of the loop.** At the start, acceptance criteria and test names (where shared misunderstanding is cheap to catch); at the end, decisions the tools surface (parity diffs, flagged tests, post-merge failures). The long middle belongs to sandboxes, receipts, and independent re-runs. AI checks mechanics; humans check meaning.
