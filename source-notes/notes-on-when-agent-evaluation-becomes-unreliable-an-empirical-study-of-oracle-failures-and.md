---
type: "source-note"
title: "Notes on: When Agent Evaluation Becomes Unreliable: An Empirical Study of Oracle Failures and Configuration-Dependent Measurement in an LLM Agent Benchmark"
raw: "when-agent-evaluation-becomes-unreliable-an-empirical-study-of-oracle-failures-and"
url: "https://www.alphaxiv.org/abs/2610.16067"
created_at: "2026-12-09T10:03:24Z"
updated_at: "2026-12-09T10:03:24Z"
---

# Notes on: When Agent Evaluation Becomes Unreliable: An Empirical Study of Oracle Failures and Configuration-Dependent Measurement in an LLM Agent Benchmark

- Source: [[when-agent-evaluation-becomes-unreliable-an-empirical-study-of-oracle-failures-and]]
- Link: <https://www.alphaxiv.org/abs/2610.16067>

## What it says

An empirical study of agent evaluation harnesses as software, auditing oracle failures and configuration-dependent measurement. The authors frame evaluation harnesses as software that runs tests, generates inputs, and decides outcomes with a test oracle, and audit defects a score table cannot show. A systematic oracle-integrity audit injects seven defect classes across three targets with five state-integrity invariants and three controls, detecting 54 of 57 separable target-variant combinations and 56 of 63 overall, with exception swallowing the sole cross-target miss and the un-injected implementation raising no alarm. A full suite adds 20 detections over a basic suite at 1.7-1.8x the check cost, but no check catches over-lenient numeric matching. Upstream tau-bench reports (PR #89, issue #92) identify reward-induced state contamination; quantified, a reward-time reset leaves the reference state in place and database passes fall from 4,194 to 2,883 over 4,320 episodes, with success dropping from 94.3% to 65.5%, and the non-uniform correction removes 24 to 34 points per agent and flips the highest-ranked agent. A second 3,240-episode ablation links localisation of three documents to lower collapse in the tested configuration without ordering the three; a second domain reverses the language effect. The method does not transfer to an independent benchmark, so the authors name the required contract, and a replication package recomputes every reported statistic offline except the AppWorld probes.

## Claims drawn from this source

- **Agent evaluation harnesses are software that can fail silently.** The harnesses run tests, generate inputs and decide outcomes with a test oracle; the study audits defects a score table cannot show.
- **Standard checks miss most injected defect classes.** Injecting seven defect classes across three targets, the audit detects 54/57 separable target-variant combinations and 56/63 overall; the sole cross-target miss is G5b_exception_swallow, and the un-injected implementation raises no alarm.
- **The full suite adds 20 detections over a basic suite.** Exception restoration, order dependence, and format tolerance are caught by the full suite at 1.7-1.8x the check cost; no check detects over-lenient numeric matching.
- **Reward-time state contamination breaks database outcomes.** Upstream reports (tau-bench PR #89, issue #92) identify reward-induced state contamination; when quantified, a reward-time reset leaves the reference state in place and database passes fall from 4,194 to 2,883 over 4,320 episodes, with success from 94.3% to 65.5%.
- **The non-uniform correction reorders the leaderboard.** Correcting state contamination removes 24 to 34 points per agent and changes the highest point estimate.
- **Localisation effects do not transfer uniformly.** A 3,240-episode ablation links localisation of three documents to lower collapse in the tested configuration, without ordering them; a second domain reverses the language effect, and the method does not transfer to an independent benchmark, so the authors name the required contract.
- **Every reported statistic is recomputable offline.** A replication package recomputes every reported statistic offline except the AppWorld probes, with no model calls.
