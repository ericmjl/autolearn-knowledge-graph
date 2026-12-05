---
type: "source-note"
title: "Notes on: What does it cost to run an AI agent in production?"
raw: "what-does-it-cost-to-run-an-ai-agent-in-production"
url: "https://www.minglabs.com/insights/answers/what-does-it-cost-to-run-an-ai-agent-in-production"
created_at: "2026-12-01T21:02:53Z"
updated_at: "2026-12-01T21:02:53Z"
created: "2026-12-01T21:02:53Z"
date: "2026-12-01"
---
- Archived full text: [[what-does-it-cost-to-run-an-ai-agent-in-production|Full archived text, with credits]]
- Link: <https://www.minglabs.com/insights/answers/what-does-it-cost-to-run-an-ai-agent-in-production>

## What it says

MING Labs' editorial answer to how to cost an AI agent in production: budget three lines, runtime, review and ownership, follow one recurring task from request to accepted result, and divide the total by what the team can actually use. The worked example shows 100 accepted drafts costing €1,890 a month (€320 software, €1,250 review, €320 ownership), €18.90 per accepted task, rising to €23.63 when 20 of 100 tasks are rejected, and undefined at zero accepted results. The operating evidence is Sebastian Mueller's September 2026 report of €1.27 compute plus 15-25 minutes of review per proposal draft (logs not public), and the Quarter Rule: flag an agent for review when checking its work takes more than 25% of the hours it returns. The guide ends by insisting on a named reviewer, a written acceptance standard and a look at whether the assignment is too broad before adding more agents.

## Claims drawn from this source

- **Agent running cost spans runtime, review and ownership.** Sebastian separates running the system, reviewing its work and owning its operation. Runtime is the software bill (model calls, tools, hosting, including retries); review is the time spent on its work; ownership is the time spent keeping it useful. Keep these hours separate so the same hour is counted once.
- **Cost per accepted result rises as acceptance falls.** The illustrative month spends €1,890 on 100 attempts, so 100 accepted tasks cost €18.90 each, but 80 accepted tasks cost €23.63 each, and zero accepted results leave the cost undefined. Rejected drafts still consume resources to produce and time to check.
- **The Quarter Rule flags agents where review eats the gains.** Sebastian Mueller describes a rule MING chose: flag an agent for review when checking its work takes more than 25 percent of the hours it returns. It is a design threshold, not an industry standard.
- **Measure one real recurring workflow before scaling.** Pick one recurring task and follow it from request to accepted result, starting with a week that includes ordinary work and awkward cases. Record every attempt (including retries), time review per task and shared maintenance separately, mark what was accepted with a named reviewer and a quality standard, and compare the cost with doing the job manually.
- **A freed hour is not a payroll saving.** An hour freed can help clear a backlog or spend more time with a client, but it does not automatically reduce payroll. Show extra capacity separately from expenses actually reduced or avoided, and keep setup and integration costs visible even when spread across months.
- **The €1.27 compute figure is not a benchmark.** Sebastian Mueller's September 2026 operating report describes €1.27 in computing costs per proposal draft plus 15-25 minutes of human review, but never publishes the sample size, measurement dates or underlying logs. His four operator hours per agent per week is an estimate.
- **Define acceptance before the trial.** Define what accepted means before the trial (for a proposal draft: the account lead checked it and approved it for the intended next step). Counting drafts alone misses the distinction between output and usable results.
- **A named human owner decides whether the result is good enough.** When checking an agent's work takes almost as long as doing the job, examine the assignment: too broad a scope, no clear acceptance standard, or work requiring a person's judgment. The ABC Framework separates human judgment, shared expert work and routine operations to narrow the role.

## Entities mentioned

- [[Entities/Concept/acceptance|acceptance]] (Concept)
- [[Entities/Concept/agent-running-cost|Agent running cost]] (Concept)
- [[Entities/Concept/quarter-rule|Quarter Rule]] (Concept)
- [[Entities/Method/abc-framework|ABC Framework]] (Method)
- [[Entities/Metric/cost-per-accepted-result|cost per accepted result]] (Metric)
- [[Entities/Organization/ming-labs|MING Labs]] (Organization)
- [[Entities/Person/sebastian-mueller|Sebastian Mueller]] (Person)
