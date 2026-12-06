---
title: "Opus"
---

Opus is a frontier model used as an orchestrator, verifier, and judge in agentic workflows, and compared with cheaper models for routing and accuracy.

**Type:** Tool  
**Mentioned in:** 8 notes

## Notes that mention it

- [[Evergreen Notes/audit-records-must-live-outside-the-agent-s-boundary|Audit records must live outside the agent's boundary]] — "including Opus inspecting other agents' workspaces"
- [[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]] — "for Opus alone"
- [[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]] — "a 9B proposer can write a skill procedurally isomorphic to Opus"
- [[Source Notes/notes-on-how-many-of-your-agent-s-calls-actually-need-a-frontier-model|Notes on: How many of your agent's calls actually need a frontier model?]] — "Only 7% of turns went to the frontier model (Claude Opus 4.8), which carried 68.4% of spend"
- [[Source Notes/notes-on-how-we-used-agentic-ai-to-automate-fixes-for-flaky-tests|Notes on: How We Used Agentic AI to Automate Fixes for Flaky Tests]] — "The fix-flakes orchestrator (Opus) reads a Datadog CSV seed to download recent CI logs"
- [[Source Notes/notes-on-you-don-t-need-a-frontier-model-you-need-a-verifier-ai21|Notes on: You don't need a frontier model. You need a verifier. \| AI21]] — "with a Claude Opus verifier on top"
- [[Evergreen Notes/self-verifying-agents-need-fast-oracle-backed-loops-not-just-stronger-models|Self-verifying agents need fast, oracle-backed loops, not just stronger models]] — "Its Opus orchestrator pulls CI failure logs for a seeded flaky test"
- [[Evergreen Notes/token-efficiency-comes-from-removing-avoidable-work-not-from-smaller-context-windows|Token efficiency comes from removing avoidable work, not from smaller context windows]] — "Opus 5.0x"

## Relations

- improves on [[Entities/Method/majority-voting|majority voting]] — "scores 83.3 under plain majority voting and 93.4 with a Claude Opus verifier on top" ([[Source Notes/notes-on-you-don-t-need-a-frontier-model-you-need-a-verifier-ai21|Notes on: You don't need a frontier model. You need a verifier. \| AI21]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "reaching 98.8% accuracy on an easy set at $0.88 per 1,000 profiles with Jev, versus 89.1% for Jev alone and 95.1% for Opus alone" ([[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]])
- measured by [[Entities/Metric/spend|spend]] — "Only 7% of turns went to the frontier model (Claude Opus 4.8), which carried 68.4% of spend" ([[Source Notes/notes-on-how-many-of-your-agent-s-calls-actually-need-a-frontier-model|Notes on: How many of your agent's calls actually need a frontier model?]])
- part of [[Entities/Method/identify-fix-verify-loop|identify-fix-verify loop]] — "The team built an identify-fix-verify loop: an Opus orchestrator (fix-flakes) downloads CI logs for a seed test" ([[Source Notes/notes-on-how-we-used-agentic-ai-to-automate-fixes-for-flaky-tests|Notes on: How We Used Agentic AI to Automate Fixes for Flaky Tests]])
- contrasts with [[Entities/Tool/jev|Jev]] — "versus 89.1% for Jev alone and 95.1% for Opus alone" ([[Evergreen Notes/escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]])
- contrasts with [[Entities/Tool/qwen-3-8b|Qwen 3 8B]] — "A stock Qwen3-8B verifier moves the efficient pool from 60.1 to 62.5 (plus 2.4 points), against Opus's plus 20.3 on the same candidates." ([[Source Notes/notes-on-you-don-t-need-a-frontier-model-you-need-a-verifier-ai21|Notes on: You don't need a frontier model. You need a verifier. \| AI21]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
