---
type: "evergreen"
title: "Release gates need Pass^k and cost per successful task, not one-run success"
created_at: "2026-12-01T10:01:48Z"
updated_at: "2026-12-04T19:06:03Z"
inputs: ["notes-on-your-agent-aced-the-task-will-it-do-it-again", "sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest", "notes-on-llm-agent-evals-graders-metrics-and-release-gates"]
provenance_urls: ["https://huggingface.co/blog/ibm-research/altk-evolve-consistency", "https://levystreet.com/engineering/ai-agent-evaluations/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://igor-ya.com/posts/llm-agent-evals-production-framework/"]
refutation_status: "untested"
answers_questions: ["What does pass^k consistency and cost per successful task mean in practice for choosing a release gate?", "How do teams pick k and the cost budget for Pass^k release gates on hard tasks?"]
links: [{"to": "sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest", "rel": "extends", "why": "A builds on B’s real-case/sealed-holdout gate by adding the Pass^k consistency mechanism, the consistency-gap headline, and the diagnostic loop."}]
created: "2026-12-01T10:01:48Z"
date: "2026-12-01"
---
Agent synthesis

A release gate should read Pass^k as a statistical estimate, not as a fixed number: k sets the consistency target, and the trial budget decides whether the estimate is trustworthy. The sampled gate note draws the two-axis structure it needs: Mean@k and cost per successful task for affordability, Pass^k (k=3 minimum, k=5 for hard-tier tasks) for reliability, and the consistency gap itself as the headline. The new source adds how to set k and spend the budget: Igor Yakushev allocates trials by criticality, 1-3 trials per task in the per-commit smoke suite and 5-10 trials on critical scenarios in the nightly run and before release, with extra trials added wherever a metric sits within its error of a gate threshold. The math is binomial: five trials on one task with a true 0.8 pass rate give roughly 18 points of error, while 40 tasks with 5 trials each give 200 observations and about three points of suite-average error. A gate that passes a metric sitting inside that error bar is a coin flip, and the fix is extra trials on the contested tasks, not a bigger model.

The synthesis goes past either input alone. The sampled note treats k as a tier choice and the diagnostic loop as the mechanical fix; the new source shows that k is a budget allocation problem. Halving an interval requires four times more runs, so precision is always expensive, and a team that wants a hard answer on hard tasks must spend more where the uncertainty concentrates. Weighing two agent versions deserves the same care: the new source recommends paired comparison on identical tasks and fixtures, because the per-pair delta has lower variance than the difference of two independent means and needs noticeably fewer runs for the same conclusion. That is the operational form of the sampled note's claim that two-point moves are noise at 50 tasks.

The economics side is one formula from both inputs. Cost per successful task collects LLM, tools, infrastructure, and human review in the numerator and divides by successful tasks in the denominator, so the same ledger holds the price gap and the verification cost. A red reliability gate or a red cost gate blocks the promote, and the reliability side is where an under-budgeted trial set hides: a cheap run with 2 trials can pass a gate and still report a pass^3 that is mostly noise.

Set k per task tier, spend trials by criticality, and re-run on exactly the tasks that sit at the threshold before trusting the number. Pair versions on identical fixtures rather than comparing independent means. The gate should fail loudly when the evidence cannot settle it, not quietly when the budget is thin.

## Where it comes from

- [[notes-on-your-agent-aced-the-task-will-it-do-it-again|Your Agent Aced the Task. Will It Do It Again?]]
- [[notes-on-llm-agent-evals-graders-metrics-and-release-gates|LLM Agent Evals: Graders, Metrics, and Release Gates]]

## What this builds on

- [[sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest|Sealed holdouts and real-case task suites keep agent evals honest]]

## How it relates

- Extends [[sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest|Sealed holdouts and real-case task suites keep agent evals honest]]: A builds on B’s real-case/sealed-holdout gate by adding the Pass^k consistency mechanism, the consistency-gap headline, and the diagnostic loop.

## Entities mentioned

- [[Entities/Concept/criticality|criticality]] (Concept)
- [[Entities/Concept/independent-means|independent means]] (Concept)
- [[Entities/Concept/one-run-success|one-run success]] (Concept)
- [[Entities/Concept/release-gate|Release gate]] (Concept)
- [[Entities/Concept/trial-budget|trial budget]] (Concept)
- [[Entities/Concept/two-axis-structure|two-axis structure]] (Concept)
- [[Entities/Method/paired-comparison|paired comparison]] (Method)
- [[Entities/Metric/cost-per-successful-task|cost per successful task]] (Metric)
- [[Entities/Metric/mean-k|Mean@k]] (Metric)
- [[Entities/Metric/pass-k|pass@k]] (Metric)
- [[Entities/Person/igor-yakushev|Igor Yakushev]] (Person)
