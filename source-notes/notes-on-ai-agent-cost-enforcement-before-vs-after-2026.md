---
type: "source-note"
title: "Notes on: AI Agent Cost Enforcement: Before vs. After [2026]"
raw: "ai-agent-cost-enforcement-before-vs-after-2026"
url: "https://waxell.ai/blog/ai-agent-cost-enforcement-before-after"
created_at: "2026-12-28T18:01:43Z"
updated_at: "2026-12-28T18:01:43Z"
---

# Notes on: AI Agent Cost Enforcement: Before vs. After [2026]

- Source: [[ai-agent-cost-enforcement-before-vs-after-2026]]
- Link: <https://waxell.ai/blog/ai-agent-cost-enforcement-before-after>

## What it says

The article contrasts cost visibility with cost enforcement for AI agents. Visibility tools like LangSmith, Helicone, Arize, and Datadog show what happened but cannot stop the current spend; enforcement puts the ceiling upstream of the LLM call. It describes the before state (weekly manual budget reviews, Slack alerts, API-key rotation as the only real hard stop) and the after state (per-task ceilings enforced pre-execution, structured exception emitted, retries stopped at the wall). Waxell's own setup pairs an Observe baseline with Runtime ceilings derived from the 90th/99th percentile of observed task-type consumption.

## Claims drawn from this source

- **Cost visibility does not stop spending in real time.** Alerts and dashboards tell you what already happened; an agent that enters a recursive loop or re-sends its full conversation keeps placing calls without consulting the dashboard.
- **Enforcement is pre-execution, not post-execution.** The governance layer checks the remaining token budget before an LLM call is placed; if the limit is exceeded, the call does not happen and the agent stops at the boundary.
- **Weekly manual budget reviews and alert-and-intervene loops leave overspend uncapped.** The before state converges on weekly checks, Slack alerts investigated in minutes or hours, and API-key rotation (collateral damage) as the only hard stop.
- **Task-level granularity defeats agent-level ceilings.** An agent-level monthly budget can be exhausted by one expensive run, leaving the agent unusable; ceilings applied per request or workflow make cost predictable.
- **The 90th/99th percentile baseline is the practical starting protocol.** Instrument first, capture baseline token consumption per task type over two to four weeks of production traffic, then set a soft limit at the 90th percentile and a hard stop at the 99th, adjusting after the first enforcement events.
- **Enforcement surfaces architectural inefficiencies.** Consistent limit hits on a task type flag too many round-trips, too much irrelevant context, or retrieval returning uncontributing documents.
