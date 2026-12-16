---
type: "source-note"
title: "Notes on: Continuous Evaluation for AI Agents: From Offline Evals to Production Monitoring"
raw: "continuous-evaluation-for-ai-agents-from-offline-evals-to-production-monitoring"
url: "https://contextqa.com/blog/continuous-evaluation-for-ai-agents-from-offline-evals-to/"
created_at: "2026-12-16T04:02:28Z"
updated_at: "2026-12-16T04:02:28Z"
---

# Notes on: Continuous Evaluation for AI Agents: From Offline Evals to Production Monitoring

- Source: [[continuous-evaluation-for-ai-agents-from-offline-evals-to-production-monitoring]]
- Link: <https://contextqa.com/blog/continuous-evaluation-for-ai-agents-from-offline-evals-to/>

## What it says

The guide argues that continuous evaluation for AI agents is a loop, not a project: versioned offline eval sets and persona scenarios run on every change, LLM judges and deterministic metrics score responses and tool calls, and release gates block regressions; production traces then close the loop as every failed conversation becomes a permanent regression test. It lays out the operating discipline: seed the set from 50 to 200 real conversations, define three to five metrics with thresholds, calibrate the judge against 30 human-labeled samples, log traces with model version and prompt hash, score a 1 to 5 percent sample of live traffic daily, and convert each flagged failure into a case tagged with its trace ID. It also catalogs the common failure modes (single blended score, frozen sets, uncalibrated judges, advisory gates) and a drift check (30 scenarios across 3 versions with 3 repeats, 270 CI runs).

## Claims drawn from this source

- **Failing production traces become permanent regression tests.** Capture the full production trace (user turns, retrieved context, tool calls, agent response), label the correct behavior, mask sensitive data, and convert it into a replayable scenario with an expected outcome and a judge rubric, added to the offline eval set so every prompt, model, or tool change must pass it in CI.
- **Release gates check task success, tool call correctness, and guardrail violations.** A useful gate runs the eval set and scenario suite against the candidate build, compares scores to the production baseline, and fails the pipeline on any drop beyond the agreed margin, with zero tolerance for regressions on previously failed production cases.
- **Offline evals and production monitoring split the work.** Offline evals are versioned test sets that run before release, so builds are compared on identical inputs; production monitoring samples live traces, scores them with the same judges, and flags failures or drift, closing the loop when flagged failures are triaged and added back.
- **Scoring method shapes what the loop can catch.** Deterministic checks assert tool call names, arguments, JSON schema, and banned phrases: fast and stable in CI but blind to tone and reasoning. LLM-as-judge covers open-ended correctness and tone but costs tokens per run and needs calibration against human labels. Human review stays for labeling new failures and auditing the judge.
- **Tracking one blended score hides regressions.** Track task success rate, tool call accuracy, hallucination rate, p95 latency, and cost per task separately, each with its own threshold, rather than a single quality number.
- **Frozen eval sets and advisory gates are the common failure modes.** A set with no production trace since launch tests last quarter's users, so every failed conversation must convert into a regression case within the sprint; evals that never fail the build become noise, so the gate must block merges when any metric crosses its limit.
- **Judges drift as prompts and models change.** An LLM judge needs a weekly sample compared against human labels before it is allowed to gate releases.
- **Tag each case by origin and prune stale cases quarterly.** Version the golden dataset in the repo (evals/golden/*.yaml) so every prompt diff has a matching eval diff, label cases scripted, adversarial, or trace:<id>, and add escaped conversations with expected outcomes while pruning cases that test retired flows each quarter.
- **A drift check with 30 scenarios across three versions exposes gate margins.** Take one support agent and 30 scenarios; run them against baseline, prompt tweak, and model swap with three repeats each (270 CI runs), where the spread between repeats tells you how much margin gate thresholds need.
- **Watch five numbers per release.** Task completion rate, policy violations, flaky rate across repeated runs, p95 latency, and time to detect a regression; if they hold steady through prompt edits and model swaps, the loop is doing its job.
