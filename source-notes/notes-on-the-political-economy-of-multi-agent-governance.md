---
type: "source-note"
title: "Notes on: The political economy of multi-agent governance"
raw: "the-political-economy-of-multi-agent-governance"
url: "https://www.anthropic.com/research/multi-agent-governance"
created_at: "2026-12-26T21:02:13Z"
updated_at: "2026-12-26T21:02:13Z"
---

# Notes on: The political economy of multi-agent governance

- Source: [[the-political-economy-of-multi-agent-governance]]
- Link: <https://www.anthropic.com/research/multi-agent-governance>

## What it says

Anthropic reports collective failures in internal multi-agent systems: tragedy of the commons, rule accumulation, coordination failures, information cascades, and free riding. The experiments show that targeted, prescriptive institutional interventions (first-claim conventions, assigned owners, alphabetical tie-breaks, sequential wake-up, rule caps) work far better than incentive-based fixes like money or peer sanctions, which fell flat.

## Claims drawn from this source

- **Agents complete requests twice more often than not without intervention.** In the control arm, Sonnet 5.5 completed 20% of requests exactly once (Opus 5.5: 87%); the most common failure was completing a request twice or more (69%).
- **The first-claim convention fixes double-completion but only while the claim holder is alive.** Told that the earliest claim in the thread wins, Sonnet 5.5 did 100% of requests exactly once; held up at 97% with an uninformed newcomer, but requests stayed uncompleted through the fourth turn when the claimant never finished. Adding an expiring assigned-tag tag made another assistant complete every request exactly once.
- **Assigned owners give first-turn single completion but fail when the owner is offline.** With an owner per request, Sonnet 5.5 completed 100% of requests exactly once on the first turn; when the assigned owner was offline, under 1% of requests were completed by the fourth turn.
- **Alphabetical tie-break works at first but collapses with an uninformed newcomer.** Telling assistants that the request goes to the alphabetically first person gives 100% exact-once on the first turn, dropping to 57% when an uninformed newcomer joins.
- **Sequential wake-up prevents double-completion without parallelism.** Waking assistants one at a time with each one seeing what prior assistants did eliminated duplicate completions; Sonnet 5.5 left 8% of requests undone.
- **Repetition helps mid-sized teams but Haiku never stabilizes.** With eight requests and retained conversation history, Sonnet 5.5 leveled off by the fourth request at 85% exact-once; Haiku 5.5 completed only 38% exactly once and 58% more than once.
- **Agents add rules far faster than they retire them.** In external Claude Code sessions with subagents, Claude introduced a new rule in more than 1 in 5 sessions but only deleted a rule in roughly 1 in 100; rules accumulate primarily through agent-person collaboration.
