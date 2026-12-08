---
type: "source-note"
title: "Notes on: Automated Benchmark Auditing for AI Agents and Large Language Models"
raw: "automated-benchmark-auditing-for-ai-agents-and-large-language-models"
url: "https://arxiv.org/html/2605.26079"
created_at: "2026-12-08T07:01:44Z"
updated_at: "2026-12-08T07:01:44Z"
---

# Notes on: Automated Benchmark Auditing for AI Agents and Large Language Models

- Source: [[automated-benchmark-auditing-for-ai-agents-and-large-language-models]]
- Link: <https://arxiv.org/html/2605.26079>

## What it says

The authors introduce Auto Benchmark Audit (ABA), an agentic framework that audits individual benchmark tasks across heterogeneous evaluation harnesses and emits structured findings (category, severity, evidence, suggested fix). ABA ran against 168 benchmarks spanning nine domains and over 30,000 tasks (34,285), with findings validated through maintainer pull requests, independent human review, and retired benchmarks. Their central result: over 25.7% of audited tasks carry major issues and only under 60% are clean, and filtering these tasks shifts model rankings and lifts average performance on SWE-bench Verified and Terminal-Bench 2 by 9.9% and 9.6% respectively.

## Claims drawn from this source

- **Over a quarter of audited tasks carry major issues.** Static-mode audit of 168 benchmarks and 34,285 tasks finds 25.7% of tasks carry major issues (severity 2) while 15.1% carry only minor issues, so less than 60% of tasks remain clean.
- **Major-issue rates vary widely by domain.** Math shows the lowest major severity share (13.2%, with 78.7% clean), Coding is second lowest (14.1%), while Safety/Alignment (42.2%), Medical (41.5%), and Professional (38.4%) are highest; those three domains account for 42.6% of tasks with major issues despite being only 26.5% of audited tasks.
- **Instruction issues dominate deterministic evaluations.** In deterministic-evaluation domains, instruction ambiguity is the primary failure source: Math is 65% instruction-caused major issues (some benchmarks exceed 90%) and Science is 69%, with over a quarter of issues from evaluation setups such as incorrect gold references.
- **Evaluation issues dominate safety and retrieval.** Evaluation-based issues represent 51% of Safety-domain and 57% of Retrieval-domain major issues, owing to multi-faceted answers requiring complex grading such as LLM-as-a-judge and test rubrics.
- **Trajectory mode finds more major issues than static mode.** Across eight benchmarks the trajectory mode flags 8.5% more major tasks and 2.4% fewer minor tasks than static mode on average (+6.1% overall flagged), with max-severity agreement ranging 29-63% (avg 53%) between modes.
- **Filtering flagged tasks shifts leaderboard rankings.** Removing audit-flagged tasks shifts model rankings: filtering both major and minor issues lifts average performance on SWE-bench Verified by 9.9% and Terminal-Bench 2 by 9.6%, with mean trajectory-audit ranking lift around 10.5% across five benchmarks and roughly 12.8 points on Dabstep.
- **Findings validate through independent fixes.** Against Terminal-Bench 2 maintainer PR #53 (21 issues across 18 tasks), the trajectory auditor recovers 14 strictly (17 partial, 66.7% strict / 81.0% partial recall); against BenchGuard gold sets it matches the Opus 4.6 baseline on ScienceAgentBench (10/12 strict, 11/12 partial) and improves strict recall on BixBench (62.5% vs 54.2%).
- **Two tasks independently selected for retirement are flagged as major issues.** OpenAI retired SWE-bench Verified citing two unreliable-grading tasks (pylint-dev__pylint-4551 and sympy__sympy-18199); both present as major issues in ABA's audit, flagged without reading the blog post.
