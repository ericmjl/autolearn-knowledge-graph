---
title: "What does it cost to run an AI agent in production?"
type: "raw-source"
url: "https://www.minglabs.com/insights/answers/what-does-it-cost-to-run-an-ai-agent-in-production"
author: "MING Labs · Editorial team"
publication: "MING Labs"
published: "2026-10-01"
archived: "2026-12-01T21:02:14Z"
created: "2026-12-01T21:02:14Z"
date: "2026-12-01"
---

> [!quote] Original source
> **Author(s):** MING Labs · Editorial team  
> **Title:** What does it cost to run an AI agent in production?  
> **Published in:** MING Labs  
> **Date:** 2026-10-01  
> **Original:** <https://www.minglabs.com/insights/answers/what-does-it-cost-to-run-an-ai-agent-in-production>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-what-does-it-cost-to-run-an-ai-agent-in-production|Source note]]
Themes: [[Agent economics]]
Why it was archived: How do teams measure cost per accepted result in production, and which signals act as early warnings?

## Archived text

The answer at a glance

The €1.27 draft still needed a human

Sebastian Mueller is a founding partner of MING Labs, where we build and run AI agents alongside our human team.[S4] In his September 2026 operating report, he described a revealing pair of numbers: €1.27 in computing costs per proposal draft, plus 15–25 minutes of human review.[S2]

A proposal draft is one step towards an offer you can send to a client. Someone still has to check whether it answers the brief and whether the company can stand behind it. The computing cost tells you what it took to generate the draft; the review time tells you part of what it took to make that draft useful. Running costs are also one of the four checks when you choose an AI agent development partner.

That is where an agent budget should begin: follow the work until your team can use the result. The example above shows how the costs can add up. Below, we walk through the calculation so you can replace our assumptions with your own.

The software bill is one of three costs

Sebastian separates running the system, reviewing its work and owning its operation.[S2] Each needs a line in the budget, because each pays for a different part of getting the work done.

- Runtime: the software bill. Model calls, tools, hosting and other services the agent uses. Include retries as well as successful runs.
- Review: the time spent on its work. Reading drafts, checking facts, making corrections and deciding what is ready to use.
- Ownership: the time spent keeping it useful. Maintaining access, testing changes and adjusting the workflow when the job changes. Keep these hours separate from reviewing individual tasks.

For a worked example, imagine 100 proposal drafts in a month, all checked and accepted for use. Each gets 15 minutes of review. We have chosen the other rates below to make the calculation easy to follow; they are illustrative assumptions, not MING’s actual operating costs or a service quote.[S1]

In this example, the software costs €320 and the people around it cost €1,570. Together, that is €1,890 a month, or €18.90 for each accepted draft.[S1] Changing the model price would affect only one part of that budget.

A rejected draft still costs money

A draft that gets rejected still takes resources to produce and time to check. Suppose the same 100 attempts yield only 80 results your team accepts, with no change in spending or review time. The cost per accepted result rises from €18.90 to €23.63.[S1]

Define what “accepted” means before the trial. For a proposal draft, it could mean that the account lead has checked it and approved it for the intended next step. Counting drafts alone would miss that distinction. Our guide to when to shut down an AI agent looks at what happens when a team gets plenty of output but uses none of it.

Measure a real workflow before you scale

Pick one recurring task and follow it from request to accepted result. Start with a week that includes ordinary work and awkward cases, then repeat if the workload varies. A few easy drafts will tell you less about the budget than a period with corrections, retries and handovers.

- Record every attempt. Keep the software costs for rejected work and retries in the total.
- Time the human work. Track review for each task and shared maintenance separately, so the same hour is counted once.
- Mark what was accepted. Use a named reviewer and the quality standard you would expect from a human doing the same task.
- Compare equivalent work. Work out the cost of completing the same job manually, then record what the team does with any time released.

An hour freed up can help someone clear a backlog or spend more time with a client. It does not automatically reduce the payroll. Show that extra capacity separately from expenses you actually reduce or avoid. Keep setup and integration costs visible too, even when you spread them across several months.

If review eats the gains, revisit the role

When checking an agent’s work takes almost as long as doing the job, examine the assignment. Is it too broad? Does the reviewer have a clear standard for accepting the result? Has the agent been given work that requires a person’s judgment?

The ABC Framework helps separate human judgment, shared expert work and routine operations. Use that distinction to narrow the role and make the handover clear. A named human owner still decides whether the result is good enough.

Budget for the people around the agent, then check whether the work is worth that time.

A simpler technical approach can help too. Anthropic’s guidance on building agents recommends adding complexity when the performance gain justifies the cost and latency, with limits and human checkpoints where needed.[S3] The right change depends on what is taking the time: running the software, checking the output or maintaining the workflow.

Start with one role and its full cost

The €1.27 proposal figure is useful once the human work sits beside it. For your own agent, start with one task, a clear definition of a usable result and a person who owns the outcome. That gives you a budget you can test before adding more agents.

About the numbers

- The worked example: one illustrative month, dated 1 October 2026, version 1.0. We assume 100 attempts, 15 minutes of review each, €2 runtime per attempt, €120 fixed runtime, €50 per review hour and four ownership hours at €80 per hour. The base case accepts all 100 tasks.[S1]
- What the example leaves out: initial implementation, integration, tax, exceptional incidents and business losses from errors. Failed attempts stay in the cost total. With zero accepted results, cost per accepted result is undefined.
- Sebastian’s report: he describes €1.27 compute and 15–25 minutes of review as measured, but does not publish the sample size, measurement dates or underlying logs. His four operator hours per agent per week are an estimate; the model above separately assumes four hours per month.[S2]
- Reproduce the example: open the inputs, formulas and results, then replace the assumptions with your own observations.
