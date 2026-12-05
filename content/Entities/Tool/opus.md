---
title: "Opus"
---

Opus is a frontier model used in agentic evaluations, including as a judge/model in escalation and routing comparisons and in inspecting other agents' workspaces.

**Type:** Tool  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/audit-records-must-live-outside-the-agent-s-boundary|Audit records must live outside the agent's boundary]] — "including Opus inspecting other agents' workspaces"
- [[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]] — "for Opus alone"
- [[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]] — "a 9B proposer can write a skill procedurally isomorphic to Opus"
- [[Source Notes/notes-on-how-many-of-your-agent-s-calls-actually-need-a-frontier-model|Notes on: How many of your agent's calls actually need a frontier model?]] — "Only 7% of turns went to the frontier model (Claude Opus 4.8), which carried 68.4% of spend"
- [[Source Notes/notes-on-how-we-used-agentic-ai-to-automate-fixes-for-flaky-tests|Notes on: How We Used Agentic AI to Automate Fixes for Flaky Tests]] — "The fix-flakes orchestrator (Opus) reads a Datadog CSV seed to download recent CI logs"

## Relations

- measured by [[Entities/Metric/accuracy|accuracy]] — "reaching 98.8% accuracy on an easy set at $0.88 per 1,000 profiles with Jev, versus 89.1% for Jev alone and 95.1% for Opus alone" ([[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]])
- measured by [[Entities/Metric/spend|spend]] — "Only 7% of turns went to the frontier model (Claude Opus 4.8), which carried 68.4% of spend" ([[Source Notes/notes-on-how-many-of-your-agent-s-calls-actually-need-a-frontier-model|Notes on: How many of your agent's calls actually need a frontier model?]])
- part of [[Entities/Method/identify-fix-verify-loop|identify-fix-verify loop]] — "The team built an identify-fix-verify loop: an Opus orchestrator (fix-flakes) downloads CI logs for a seed test" ([[Source Notes/notes-on-how-we-used-agentic-ai-to-automate-fixes-for-flaky-tests|Notes on: How We Used Agentic AI to Automate Fixes for Flaky Tests]])
- contrasts with [[Entities/Tool/jev|Jev]] — "versus 89.1% for Jev alone and 95.1% for Opus alone" ([[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
