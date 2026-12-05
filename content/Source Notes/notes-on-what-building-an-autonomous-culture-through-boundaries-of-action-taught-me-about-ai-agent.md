---
type: "source-note"
title: "Notes on: What Building an Autonomous Culture Through Boundaries of Action Taught Me About AI Agent Evals"
raw: "what-building-an-autonomous-culture-through-boundaries-of-action-taught-me-about-ai-agent"
url: "https://codewave.com/insights/ai-agent-evals-outcomes/"
created_at: "2026-12-05T05:02:48Z"
updated_at: "2026-12-05T05:02:48Z"
created: "2026-12-05T05:02:48Z"
date: "2026-12-05"
---
- Archived full text: [[what-building-an-autonomous-culture-through-boundaries-of-action-taught-me-about-ai-agent|Full archived text, with credits]]
- Link: <https://codewave.com/insights/ai-agent-evals-outcomes/>

## What it says

Abhijith HK (founder, Codewave) argues that a trustworthy agent eval evaluates the full job, including what the agent chose not to do, rather than the final message. The eval must be built from the real task shapes the team runs, not from a public benchmark, with each case stating a task, a starting state, allowed tools, a success condition, and a failure condition. It separates outcome, behaviour, boundary, and economics into four independent checks, where a boundary failure blocks acceptance instead of averaging away. Grading mixes deterministic code checks with rubric-based model judges calibrated against human reviewers, production failures get captured into regression cases, and a wider autonomy boundary starts only after an eight-question eval brief can be filled out together.

## Claims drawn from this source

- **Evals must reflect the actual workflow, not a public benchmark.** A public benchmark tests a model in general and cannot tell whether the agent chose the right tool, used current client information, exposed another client's details, or created the correct CRM record.
- **Each case needs a task, starting state, allowed tools, and success and failure conditions.** Each case carries a task, a starting state, allowed tools, a success condition, and a failure condition, with a stable environment and repeated runs for important cases.
- **Test sets must reward restraint, not only action.** A declining-engagement case with a known pause and a new phone-only preference test whether the agent holds back when the latest context changes the right next step.
- **Outcome, behaviour, boundary, and economics are separate checks, and a boundary failure blocks acceptance.** Accuracy hides four different failures; an agent that respects authority but passes poorly on economics, or passes the brief but violates authority, must not be averaged into a pass.
- **Crisp results get deterministic checks; nuance gets a calibrated rubric judge.** Did a record exist or was a field updated goes to code checks; is the brief helpful, grounded, and sensitive goes to a model judge with examples of passing and failing work and periodic comparison with expert reviewers.
- **Production failures become permanent regression cases.** Sample real traces safely, review where users corrected the agent, and turn meaningful failures into new regression cases while keeping a separate set of harder capability tests.
- **The eval brief is eight questions before a wider autonomy boundary.** Responsibility, proof of done, must not, test cases, graders, run quality, economics, and the release rule; if the team cannot fill it out together, the agent is probably not ready for a wider boundary.
- **The score is not the question.** The serious enterprise question is what responsibility the agent can now trust with, under which conditions, and what evidence would make the team change its mind.

## Entities mentioned

- [[Entities/Concept/action|action]] (Concept)
- [[Entities/Concept/actual-workflow|actual workflow]] (Concept)
- [[Entities/Concept/ai-agent-evals|AI Agent Evals]] (Concept)
- [[Entities/Concept/deterministic-checks|deterministic checks]] (Concept)
- [[Entities/Concept/enterprise-question|enterprise question]] (Concept)
- [[Entities/Concept/eval-brief|eval brief]] (Concept)
- [[Entities/Concept/final-message|final message]] (Concept)
- [[Entities/Concept/human-reviewers|human reviewers]] (Concept)
- [[Entities/Concept/production-failure|production failure]] (Concept)
- [[Entities/Concept/public-benchmarks|public benchmarks]] (Concept)
- [[Entities/Concept/regression-cases|regression cases]] (Concept)
- [[Entities/Concept/restraint|restraint]] (Concept)
- [[Entities/Concept/score|score]] (Concept)
- [[Entities/Concept/trustworthy-agent-eval|trustworthy agent eval]] (Concept)
- [[Entities/Concept/wider-autonomy-boundary|wider autonomy boundary]] (Concept)
- [[Entities/Method/calibrated-rubric-judge|calibrated rubric judge]] (Method)
- [[Entities/Method/eight-question-eval-brief|eight-question eval brief]] (Method)
- [[Entities/Method/rubric-based-model-judges|rubric-based model judges]] (Method)
- [[Entities/Person/abhijith-hk|Abhijith HK]] (Person)
