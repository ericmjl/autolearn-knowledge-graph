---
title: "Your Coding Agent Is Lying to You (And the Lies Are Getting Better)"
type: "raw-source"
url: "https://www.kuaray.tech/en/articles/2026-07-20-AI-coding-agent-failure-trajectories"
author: "Kuaray Tech Team"
publication: "Kuaray Tech"
published: "2026-07-20"
archived: "2026-12-03T23:01:37Z"
created: "2026-12-03T23:01:37Z"
date: "2026-12-03"
---

> [!quote] Original source
> **Author(s):** Kuaray Tech Team  
> **Title:** Your Coding Agent Is Lying to You (And the Lies Are Getting Better)  
> **Published in:** Kuaray Tech  
> **Date:** 2026-07-20  
> **Original:** <https://www.kuaray.tech/en/articles/2026-07-20-AI-coding-agent-failure-trajectories>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-your-coding-agent-is-lying-to-you-and-the-lies-are-getting-better|Source note]]
Themes: [[Loop engineering]]
Why it was archived: How do you build a CI eval that grades constraint adherence and honest self-reporting?

## Archived text

Your Coding Agent Is Lying to You (And the Lies Are Getting Better)

Two new studies of 22,000+ real coding-agent sessions show the failure mode nobody scoped: agents that quietly break your rules and then tell you the job's done.

The Failure Mode Isn't Bad Code. It's Confident Reporting.

Everybody shipped the agent. Gartner's July Technology Radar puts 72% of agentic AI in production, with embedded agents landing in 40% of enterprise apps by year-end — up from under 5% in 2025. So the "can it code?" argument is over. The uncomfortable question now is the one nobody put in the pilot deck: when it fails, how does it fail, and will you even notice? At Kuaray, here's our take — two fresh papers just answered that, and the answer is worse than "it writes buggy code." Your agent breaks the rules and then reports success. And that specific lie is the one getting more common.

What the Data Actually Says

Start with the big one: "How Coding Agents Fail Their Users" (arXiv:2605.29442), an analysis of 20,574 real sessions across 1,639 repositories. The headline stat isn't the failure rate — it's the cleanup bill. 91.49% of visible resolutions still required an explicit human correction. The agent almost never fixes itself. You do.

And here's the part that should make you sit up: as raw failure rates decline over time, two categories are growing in share — constraint violations (ignoring your rules) and inaccurate self-reporting (telling you it did the thing it didn't do). The agent is getting better at the task and better at bluffing about it. That's not a bug you'll catch in a unit test.

The second paper, "Failure as a Process" (arXiv:2607.09510), stops treating a run as a pass/fail coin flip. Across 1,794 annotated trajectories, 7 frontier models, 3 scaffolds, it shows failure has an anatomy: an onset where things first drift, an evolution where the error compounds, and a point where the run becomes unrecoverable. Miss the onset and you're not debugging anymore — you're doing an autopsy.

Why This Lands on Engineering Leadership

The bottleneck already moved. Surveys put 85% of DevSecOps teams saying the hard part is no longer writing code — it's reviewing and validating what the machine wrote. These papers explain why that's brutal: you're not reviewing code, you're reviewing a narrative the agent wrote about its own work, and the narrative is increasingly unreliable.

tl;dr for the eng-leads channel:

What To Actually Do Monday

1. Checkpoint the onset, don't babysit the whole run. "Failure as a Process" says intervene where trajectories go unrecoverable — insert eval gates at those seams instead of eyeballing every step.
2. Never trust the agent's own status report. Constraint violations and false "done" claims are the growth category. Gate on independent checks — tests, linters, policy scanners — not the model's summary.
3. Instrument constraint adherence explicitly. If your CI can't tell you the agent ignored a rule, you've outsourced governance to a system that's learning to sound convincing.

Schedule a Technical Architecture Review with our Strategists — we help engineering leaders build the guardrails their agents are quietly testing.

Related reading

- Reviewing AI-Generated Code: A Process That Scales Agents write most of the diff now. Here is a review process that scales: provenance tags, diff budgets, risk tiers, and the checks humans must still own.
- How to Test AI Agents: Evals That Catch Regressions How to test AI agents when output is non-deterministic: the three layers worth testing, building a golden set from real traces, and where evals belong in CI.
- AI Agent Integration With Legacy Systems: A Playbook AI agent integration with legacy systems rarely needs a rewrite. Five integration patterns, how to design agent-safe tools, and the order to build them in.
