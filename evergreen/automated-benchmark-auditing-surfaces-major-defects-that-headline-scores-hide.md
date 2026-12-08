---
type: "evergreen"
title: "Automated benchmark auditing surfaces major defects that headline scores hide"
created_at: "2026-12-08T07:04:24Z"
updated_at: "2026-12-08T07:04:24Z"
inputs: ["notes-on-automated-benchmark-auditing-for-ai-agents-and-large-language-models", "audit-benchmark-instructions-and-graders-before-trusting-scores"]
provenance_urls: ["https://arxiv.org/html/2605.26079", "https://www.withbeaker.ai/blog/benchmark-defects-before-the-first-rollout", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do audit/grading errors in benchmarks propagate into production agent evaluations, and does auditing infrastructure catch new tasks automatically?"]
links: [{"to": "audit-benchmark-instructions-and-graders-before-trusting-scores", "rel": "extends", "why": "Note A explicitly builds on Note B by automating the file-by-file instructions/grader audit and adding runtime evidence."}, {"to": "public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits", "rel": "supports", "why": "A provides independent audit evidence for B’s claim that headline scores hide major defects."}, {"to": "a-public-headline-earns-trust-only-inside-your-own-gated-harness", "rel": "supports", "why": "Note A gives independent evidence that headline scores hide major defects, supporting Note B's claim that a public headline is not a verdict."}]
---

# Automated benchmark auditing surfaces major defects that headline scores hide

Agent synthesis

Automated benchmark auditing surfaces far more major defects than headline scores reveal. An agentic auditor reads a benchmark's repository and dataset and emits structured findings (category, severity, evidence, suggested fix) across a uniform schema, and it runs against 168 benchmarks spanning nine domains and over 30,000 tasks. Over 25.7% of tasks carry major issues, with another 15.1% carrying only minor defects, so under 60% remain clean; the highest major-issue shares sit in Safety/Alignment (42.2%), Medical (41.5%), and Professional (38.4%). Filtering flagged tasks shifts leaderboard rankings: SWE-bench Verified and Terminal-Bench 2 rise 9.9% and 9.6% on average, and Dabstep lifts 12.8 points. Trajectory mode, which reads recorded agent runs, flags 8.5% more major tasks than static mode and exposes environment drift that static inspection misses. This extends [[audit-benchmark-instructions-and-graders-before-trusting-scores|the sampled audit note]], which makes the same case file by file for instructions and graders; the agentic approach automates that check and adds runtime evidence, so auditing belongs in the benchmark's release cycle, not in a one-off review.

## Where it comes from

- [[notes-on-automated-benchmark-auditing-for-ai-agents-and-large-language-models|Automated Benchmark Auditing for AI Agents and Large Language Models]]

## What this builds on

- [[audit-benchmark-instructions-and-graders-before-trusting-scores|Audit benchmark instructions and graders before trusting scores]]

## How it relates

- Extends [[audit-benchmark-instructions-and-graders-before-trusting-scores|Audit benchmark instructions and graders before trusting scores]]: Note A explicitly builds on Note B by automating the file-by-file instructions/grader audit and adding runtime evidence.
- Supports [[public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|Public eval headlines hide reliability, grader noise, and single-shot limits]]: A provides independent audit evidence for B’s claim that headline scores hide major defects.
- Supports [[a-public-headline-earns-trust-only-inside-your-own-gated-harness|A public headline earns trust only inside your own gated harness]]: Note A gives independent evidence that headline scores hide major defects, supporting Note B's claim that a public headline is not a verdict.
