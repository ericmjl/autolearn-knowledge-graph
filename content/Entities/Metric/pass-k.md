---
title: "pass@k"
---

**Type:** Metric  
**Mentioned in:** 20 notes

## Notes that mention it

- [[Evergreen Notes/a-public-headline-earns-trust-only-inside-your-own-gated-harness|A public headline earns trust only inside your own gated harness]] — "with pass^k and per-task cost published alongside the average"
- [[Evergreen Notes/agents-discover-solutions-but-rarely-act-on-them|Agents discover solutions but rarely act on them]] — "pass@k scores a task that succeeded by rigid plan execution the same as one that adapted to what was found."
- [[Evergreen Notes/cybersecurity-evals-reward-outcomes-over-methods-and-harness-structure|Cybersecurity evals reward outcomes over methods and harness structure]] — "pass^k is moot when the task is open-ended"
- [[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]] — "pass^k and end-state scoring measure whether an agent finishes k episodes"
- [[Evergreen Notes/graduate-saturated-capability-tasks-on-discrimination-not-mean-pass-rate|Graduate saturated capability tasks on discrimination, not mean pass rate]] — "pass@k when retry is free and invisible to the user, pass^k when a single failure is user-visible or writes state"
- [[Source Notes/notes-on-a-green-exit-code-is-not-evidence-that-the-work-happened|Notes on: A green exit code is not evidence that the work happened]] — "measure pass^k in simulations before deploy"
- [[Source Notes/notes-on-ai-agent-evaluations-task-suites-and-pass-criteria|Notes on: AI Agent Evaluations: Task Suites and Pass Criteria]] — "Repeat trials and report pass^k, not one-run success."
- [[Source Notes/notes-on-how-to-evaluate-an-ai-agent-before-production|Notes on: How to evaluate an AI agent before production]] — "Pass^k replaces single-run scoring for non-deterministic agents."
- [[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]] — "Reliability is measured with pass^k"
- [[Source Notes/notes-on-performance-drift-in-agent-systems|Notes on: Performance Drift in Agent Systems]] — "τ-bench pass^k shows even strong models score below 25% on pass^8 in retail and airline domains"
- [[Source Notes/notes-on-you-don-t-need-a-frontier-model-you-need-a-verifier-ai21|Notes on: You don't need a frontier model. You need a verifier. \| AI21]] — "Pass@k sits far above"
- [[Source Notes/notes-on-your-agent-aced-the-task-will-it-do-it-again|Notes on: Your Agent Aced the Task. Will It Do It Again?]] — "The post advises reporting Pass^k next to Mean@k"
- [[Source Notes/notes-on-your-eval-suite-has-a-variance-problem-before-it-has-a-score-problem|Notes on: Your eval suite has a variance problem before it has a score problem]] — "It distinguishes pass@k (at least one success in k attempts) from pass^k (all k trials succeed)"
- [[Source Notes/notes-on-bench-benchmarking-ai-agents-for-the-real-world|Notes on: 𝜏-Bench: Benchmarking AI agents for the real-world]] — "pass^k measures reliability as the probability of completing the same task k times."
- [[Evergreen Notes/public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|Public eval headlines hide reliability, grader noise, and single-shot limits]] — "17% pass^k over five trials"
- [[Evergreen Notes/release-gates-consume-statistical-consistency-and-calibrated-judgment-not-one-green-run|Release gates consume statistical consistency and calibrated judgment, not one green run]] — "pass^k is estimated as C(c,k)/C(n,k)"
- [[Evergreen Notes/release-gates-need-pass-k-and-cost-per-successful-task-not-one-run-success|Release gates need Pass^k and cost per successful task, not one-run success]] — "A release gate should read Pass^k as a statistical estimate, not as a fixed number"
- [[Evergreen Notes/reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]] — "pass^k must be reported as a decay profile per duration bucket"
- [[Evergreen Notes/reliability-aware-evals-must-score-pass-k-and-end-state-outcomes|Reliability-aware evals must score pass^k and end-state outcomes]] — "pass^k measures whether the agent can complete the same task k times"
- [[Evergreen Notes/subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize|Subtle and spread first mistakes remain the hardest error to localize]] — "gate releases on hard-split first-error detection rather than aggregate pass^k"

## Relations

- contrasts with [[Entities/Concept/failure-localization|failure localization]] — "pass^k without failure localization is a score with blind spots" ([[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]])
- contrasts with [[Entities/Concept/pass-1|pass@1]] — "Pass@k sits far above single-shot accuracy (pass@1)" ([[Source Notes/notes-on-you-don-t-need-a-frontier-model-you-need-a-verifier-ai21|Notes on: You don't need a frontier model. You need a verifier. \| AI21]])
- contrasts with [[Entities/Concept/single-run-scoring|single-run scoring]] — "Pass^k replaces single-run scoring for non-deterministic agents." ([[Source Notes/notes-on-how-to-evaluate-an-ai-agent-before-production|Notes on: How to evaluate an AI agent before production]])
- depends on [[Entities/Concept/trial-budget|trial budget]] — "A release gate should read Pass^k as a statistical estimate, not as a fixed number: k sets the consistency target, and the trial budget decides whether the estimate is trustworthy" ([[Evergreen Notes/release-gates-need-pass-k-and-cost-per-successful-task-not-one-run-success|Release gates need Pass^k and cost per successful task, not one-run success]])
- proposed by [[Entities/Organization/sierra|Sierra]] — "Sierra introduces a new metric, pass^k" ([[Source Notes/notes-on-bench-benchmarking-ai-agents-for-the-real-world|Notes on: 𝜏-Bench: Benchmarking AI agents for the real-world]])
- contrasts with [[Entities/Metric/average-pass-rate|average pass rate]] — "The average-pass-rate lens hides all of this: two agents at 70% average can differ from always-70% to 17% pass^k over five trials" ([[Evergreen Notes/public-eval-headlines-hide-reliability-grader-noise-and-single-shot-limits|Public eval headlines hide reliability, grader noise, and single-shot limits]])
- contrasts with [[Entities/Concept/hard-split-first-error-detection|hard-split first-error detection]] — "gate releases on hard-split first-error detection rather than aggregate pass^k" ([[Evergreen Notes/subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize|Subtle and spread first mistakes remain the hardest error to localize]])
- measures [[Entities/Metric/reliability|Reliability]] — "Reliability is measured with pass^k, economics with cost_per_success" ([[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]])
- measures [[Entities/Metric/reliability|Reliability]] — "Reliability must be measured along the duration axis, with pass^k reported per bucket and per domain" ([[Evergreen Notes/reliability-decays-super-linearly-with-duration-so-pass-k-must-be-reported-per-bucket|Reliability decays super-linearly with duration, so pass^k must be reported per bucket]])
- measures [[Entities/Dataset/tau-bench|tau-bench]] — "tau-bench pass^k measures how often an agent succeeds every time." ([[Source Notes/notes-on-a-green-exit-code-is-not-evidence-that-the-work-happened|Notes on: A green exit code is not evidence that the work happened]])
- measures [[Entities/Dataset/τ-bench|τ-bench]] — "τ-bench pass^k shows even strong models score below 25% on pass^8 in retail and airline domains" ([[Source Notes/notes-on-performance-drift-in-agent-systems|Notes on: Performance Drift in Agent Systems]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
