---
type: "source-note"
title: "Notes on: Agent runtime budget: one ceiling, retries included | Len P. van der Hof"
raw: "agent-runtime-budget-one-ceiling-retries-included-len-p-van-der-hof"
url: "https://lenvanderhof.com/en/blog/agent-runtime-budget/"
created_at: "2026-12-03T11:02:04Z"
updated_at: "2026-12-03T11:02:04Z"
created: "2026-12-03T11:02:04Z"
date: "2026-12-03"
---
- Archived full text: [[agent-runtime-budget-one-ceiling-retries-included-len-p-van-der-hof|Full archived text, with credits]]
- Link: <https://lenvanderhof.com/en/blog/agent-runtime-budget/>

## What it says

Len P. van der Hof argues that an agent runtime budget must be one per-task ceiling covering tokens, money, wall-clock time and tool calls, with retries, fallbacks and sub-agents all drawing from the same budget instead of each attempt getting a fresh one. Retries multiply cost in three documented ways: every call re-sends the full conversation (so a late retry pays for everything before it), retry layers multiply (the SDK, an output validator, the agent loop and the job queue, e.g. three layers retrying three times turning one action into 64 attempts), and caps reset on each call (OpenAI's Agents SDK caps per turn; Anthropic's Claude Agent SDK dollar cap counts only the call's own spend and a /clear starts it over). He then describes the mechanics of keeping retries inside one ceiling: one budget per task passed down as remainder, capped output per call so the worst case of the next call is knowable, a pre-call budget check, retries in a single layer with randomized exponential backoff, stop on unfamiliar errors, hand back partial results with a trace, and a retry counter per task; a reasonable first ceiling is about twice a measured clean run. He embeds the rule inside the ROUTE framework (register, objective typing, utilize policy, track, evolve), where the retry rules live in utilization policy and a per-route meter catches waste within hours.

## Claims drawn from this source

- **An agent runtime budget is one ceiling per task covering tokens, money, wall-clock time and tool calls, not one per attempt.** Every retry, fallback, sub-agent and rerun must draw from the same task budget; if each attempt starts with a fresh allowance, the budget is per attempt, not per task.
- **Every call re-sends the full conversation, so a retry at step 12 pays for steps 1 to 11.** Anthropic's Messages API is stateless and always sends the full conversational history, so a retry after step 11 re-sends everything read so far, and adding the error message makes each retry bigger than the one before.
- **Retry layers multiply the number of attempts.** Google's Site Reliability Engineering book warns that three layers each retrying three times (four attempts) can turn one action into 64 attempts; an agent stack has the model SDK, a validator that re-asks, the agent loop and the job queue, and Anthropic's SDKs retry twice by default.
- **Built-in caps often reset per call, so a retried task starts over at zero.** OpenAI's Agents SDK raises MaxTurnsExceeded when a run passes its max_turns limit; Anthropic's Claude Agent SDK dollar cap counts only the call's own spend, and a /clear starts the budget over, so starting a new call resets the cap at zero.
- **The worst case of the next call is knowable if output is capped before the call.** Cap output length on every call; the worst case of the next call is then the input you are about to send plus the output cap, and if what is left is less than that, stop.
- **Retries belong in one layer, with randomized exponential backoff, and stop on unfamiliar errors.** Pick the agent loop or the client, not both, and set the other to zero; retry only safe error types a fixed number of times, with randomized exponential backoff, and end the run on an error you have not seen before.
- **A reasonable first ceiling is about twice the cost of a measured clean run.** Review every task that hits it for the first few weeks, then adjust from what you see; log a retry counter per task and alert when calls per task rise while the number of incoming tasks stays flat.

## Entities mentioned

- [[Entities/Concept/agent-runtime-budget|agent runtime budget]] (Concept)
- [[Entities/Concept/maxturnsexceeded|MaxTurnsExceeded]] (Concept)
- [[Entities/Concept/retry-rules|retry rules]] (Concept)
- [[Entities/Method/randomized-exponential-backoff|randomized exponential backoff]] (Method)
- [[Entities/Tool/anthropic-s-claude-agent-sdk|Anthropic's Claude Agent SDK]] (Tool)
- [[Entities/Tool/anthropic-s-messages-api|Anthropic's Messages API]] (Tool)
- [[Entities/Tool/openai-agents-sdk|OpenAI Agents SDK]] (Tool)
- [[Entities/Tool/route-framework|ROUTE framework]] (Tool)
- [[Entities/Metric/retry-counter|retry counter]] (Metric)
- [[Entities/Paper/google-s-site-reliability-engineering-book|Google's Site Reliability Engineering book]] (Paper)
- [[Entities/Person/len-p.-van-der-hof|Len P. van der Hof]] (Person)
