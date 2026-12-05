---
type: "source-note"
title: "Notes on: Your held-out cases get spent the moment the agent sees them, Blog, SygentAI"
raw: "your-held-out-cases-get-spent-the-moment-the-agent-sees-them-blog-sygentai"
url: "https://sygentai.com/blog/2026-09-09-your-held-out-cases-get-spent-the-moment-the-agent-sees-them"
created_at: "2026-12-02T01:01:33Z"
updated_at: "2026-12-02T01:01:33Z"
created: "2026-12-02T01:01:33Z"
date: "2026-12-02"
---
- Archived full text: [[your-held-out-cases-get-spent-the-moment-the-agent-sees-them-blog-sygentai|Full archived text, with credits]]
- Link: <https://sygentai.com/blog/2026-09-09-your-held-out-cases-get-spent-the-moment-the-agent-sees-them>

## What it says

SygentAI's Samir Sengupta argues that evaluation cases are a finite, non-renewable supply: every time a case reaches a model request, it stops measuring generalization and becomes at best a regression check. The article names four leakage channels (vendor training, direct exposure during development, fitting through the human loop, and persistence inside agent workspaces such as session logs), states the near-duplicate rule (treat variants of a burned case as burned), and prescribes an accounting-based rationing approach: count cases and when they were last shown, split development and holdout hard, budget holdout looks, refill from sampled production work, control the route for holdout runs, and keep holdout runs read-only against the agent workspace.

## Claims drawn from this source

- **Every exposure spends the case.** The moment a case enters a model request, it stops being a measurement of generalization and becomes, at best, a regression check. Evaluation cases are a finite supply that does not refill on its own.
- **Four channels burn cases.** Vendor training (providers may train on interactions unless you opt out), direct exposure during development (an engineer pastes a hardest ticket into a chat), fitting through the human loop (ten failures edited into a prompt until they pass, fitted by hand), and persistence inside the agent (a case shown in March replayed into context in June via files, skills, notes, or session logs).
- **Near-duplicates inherit contamination.** If you generate variants of a burned case, treat all three as burned until you can show otherwise; the quarantine rule is a conservative guess about cost, not a measured threshold.
- **Count and split hard.** Write down how many genuinely hard cases exist, where each came from, and when it was last shown to a model; if you cannot answer the when, it is burned. The development set gets unlimited looks; the holdout gets metered looks and only aggregate numbers and case IDs, never individual failures.
- **Budget holdout looks and record every run.** Pick a number and write it in the repo, e.g. the holdout runs once per release candidate and never twice against the same plugin configuration, with date, model, and exact configuration recorded. A holdout run forty times is a development set with extra ceremony.
- **Refill from production and quarantine for the period before eligibility.** New real work is the only renewable source: sample live cases on a fixed cadence, freeze them with their ground truth, and quarantine them for a defined period before they become eligible for the holdout. Real production cases arrive already distributed the way the business actually is.
- **Route holdout runs on purpose.** If a provider may train on interactions, decide deliberately whether holdout traffic goes there: opt out, use a gateway you control, or run a local model for that pass. Guessing is not acceptable.
- **Keep the agent from writing the answers down.** Holdout runs should be read-only against the workspace; if the agent can save notes, it can save a solution, and the next run is scored against its own memory.

## Entities mentioned

- [[Entities/Concept/agent-workspaces|agent workspaces]] (Concept)
- [[Entities/Concept/contamination|Contamination]] (Concept)
- [[Entities/Concept/development-set|development set]] (Concept)
- [[Entities/Concept/direct-exposure-during-development|direct exposure during development]] (Concept)
- [[Entities/Concept/evaluation-cases|evaluation cases]] (Concept)
- [[Entities/Concept/fitting-through-the-human-loop|fitting through the human loop]] (Concept)
- [[Entities/Concept/four-channels|four channels]] (Concept)
- [[Entities/Concept/four-leakage-channels|four leakage channels]] (Concept)
- [[Entities/Concept/holdout|holdout]] (Concept)
- [[Entities/Concept/holdout-runs|holdout runs]] (Concept)
- [[Entities/Concept/live-cases|live cases]] (Concept)
- [[Entities/Concept/near-duplicate-rule|near-duplicate rule]] (Concept)
- [[Entities/Concept/near-duplicates|near-duplicates]] (Concept)
- [[Entities/Concept/persistence-inside-the-agent|persistence inside the agent]] (Concept)
- [[Entities/Concept/regression-check|regression check]] (Concept)
- [[Entities/Concept/vendor-training|vendor training]] (Concept)
- [[Entities/Method/accounting-based-rationing-approach|accounting-based rationing approach]] (Method)
- [[Entities/Method/quarantine|quarantine]] (Method)
- [[Entities/Tool/session-logs|session logs]] (Tool)
- [[Entities/Paper/your-held-out-cases-get-spent-the-moment-the-agent-sees-them|Your held-out cases get spent the moment the agent sees them]] (Paper)
- [[Entities/Organization/sygentai|SygentAI]] (Organization)
- [[Entities/Person/samir-sengupta|Samir Sengupta]] (Person)
