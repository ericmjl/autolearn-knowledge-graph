---
type: "evergreen"
title: "Reliability-aware evals must score pass^k and end-state outcomes"
created_at: "2026-11-30T01:02:31Z"
updated_at: "2026-11-30T01:02:31Z"
inputs: ["notes-on-bench-benchmarking-ai-agents-for-the-real-world", "public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits"]
provenance_urls: ["https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do teams design pass^k and reliability-aware evals instead of single-shot average pass rate?"]
links: [{"to": "public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits", "rel": "extends", "why": "Note A builds on Note B’s critique of public headline scores by adding the pass^k mechanism and end-state scoring."}]
created: "2026-11-30T01:02:31Z"
date: "2026-11-30"
---
Agent synthesis

Reliability-aware evals must score pass^k and end-state outcomes, not average first-attempt success: pass^k measures whether the agent can complete the same task k times, which exposes the gap between a capable agent and a reliable one.

The new source (Sierra's 𝜏-bench) supplies the mechanism. 𝜏-bench evaluates agents over long, multi-exchange interactions with LLM-simulated users and programmatic APIs, then scores the database state after the task instead of grading the conversation. A stateful comparison like this makes success objective and fast, and pass^k quantifies reliability across k identical episodes: the GPT-4o agent fell from under 50% average on 𝜏-retail to about 25% on pass^8, a 60% drop. The sampled evergreen on public eval headlines supplies the critique that single-shot average pass rate hides reliability tails, grader noise, and single-shot limits, and that real work involves drafts, review, and course-correction. Together: pass^k extends the headline-score critique into a number the team can act on.

The combination matters because a model can look fine on pass^1 while failing most repeat attempts, exactly the failure a user-facing agent must avoid. Sierra's 𝜏-retail data shows the gap is not incremental but order-of-magnitude, which is why the eval suite should report per-task pass^k alongside the average, pin the success criterion to end-state artifacts, and re-run the suite on every prompt or model change.

Run reliability suites with many identical episodes per task, score final database or artifact state, report pass^k next to the average, and gate releases on the pass^k number, not the headline pass rate.

## Where it comes from

- [[notes-on-bench-benchmarking-ai-agents-for-the-real-world|𝜏-Bench: Benchmarking AI agents for the real-world]]

## What this builds on

- [[public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|Public eval headlines hide reliability, grader noise, and single-shot limits]]

## How it relates

- Extends [[public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|Public eval headlines hide reliability, grader noise, and single-shot limits]]: Note A builds on Note B’s critique of public headline scores by adding the pass^k mechanism and end-state scoring.

## Referenced by

- Extended by [[first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]]: A builds on B by adding first-mistake localization and verifier-based gating beyond pass^k/end-state scoring.
- Extended by [[reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]]: Note A builds on Note B’s pass^k/end-state critique by adding duration-bucket decay, domain/model variation, and gating on the very-long number.

## Entities mentioned

- [[Entities/Concept/average-first-attempt-success|average first-attempt success]] (Concept)
- [[Entities/Concept/end-state-outcomes|end-state outcomes]] (Concept)
- [[Entities/Concept/reliability-aware-evals|reliability-aware evals]] (Concept)
- [[Entities/Tool/gpt-4o|GPT-4o]] (Tool)
- [[Entities/Dataset/𝜏-bench|𝜏-bench]] (Dataset)
- [[Entities/Dataset/𝜏-retail|𝜏-retail]] (Dataset)
- [[Entities/Metric/pass-k|pass@k]] (Metric)
- [[Entities/Metric/pass-8|pass^8]] (Metric)
- [[Entities/Organization/sierra|Sierra]] (Organization)
