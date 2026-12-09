---
type: "raw-source"
title: "When Agent Evaluation Becomes Unreliable: An Empirical Study of Oracle Failures and Configuration-Dependent Measurement in an LLM Agent Benchmark"
url: "https://www.alphaxiv.org/abs/2610.16067"
url_aliases: []
url_sha256: "e56187ebc06b976d"
fetched_at: "2026-12-09T10:02:50Z"
fetch_status: "ok"
added: "2026-12-09T10:02:50Z"
---

# When Agent Evaluation Becomes Unreliable: An Empirical Study of Oracle Failures and Configuration-Dependent Measurement in an LLM Agent Benchmark

- What this is: Web page from Alphaxiv, by Junjie Chen, dated 2026-11-26.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: Question 2: how grader-error auditing changes when benchmarks are regenerated and versioned
- Link: <https://www.alphaxiv.org/abs/2610.16067>

---

Submitted 26 Nov 2026
When Agent Evaluation Becomes Unreliable: An Empirical Study of Oracle Failures and Configuration-Dependent Measurement in an LLM Agent Benchmark
Abstract
Agent evaluation harnesses are software that run tests, generate inputs and decide outcomes with a test oracle. We audit defects a score table cannot show. First, a systematic oracle-integrity auditing approach - five state-integrity invariants and three controls - injects seven defect classes across three targets. It detects 54/57 separable target-variant combinations and 56/63 overall; the sole cross-target miss is G5b_exception_swallow, and the un-injected implementation raises no alarm. Against a basic-check suite built from its own components, the full suite adds 20 detections (exception restoration, order dependence, format tolerance) at 1.7-1.8x the check cost; no check detects over-lenient numeric matching. Upstream reports (tau-bench PR #89, issue #92) identify reward-induced state contamination; we quantify its consequence when a harness scores after the session. A reward-time reset leaves the reference state in place: database passes fall from 4,194 to 2,883 over 4,320 episodes, and success from 94.3% to 65.5%. The non-uniform correction removes 24 to 34 points per agent and changes the highest point estimate. Second, a 3,240-episode ablation links localisation of three documents to lower collapse in the tested configuration, without ordering them; a second domain reverses the language effect. Third, the method did not transfer to an independent benchmark; we name the required contract. A replication package recomputes every reported statistic offline except the AppWorld probes, with no model calls.
AI Overview
No overview yet. Generate one to research the paper and explain its contribution.
Audio
Audio summary
Generate an ~8 minute deep dive into this paper's concept and methodology.
