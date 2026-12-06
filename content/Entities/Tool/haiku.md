---
title: "Haiku"
---

Haiku is a smaller verifier model used as a subagent to poll reruns and filter noise from other flaky tests in the suite.

**Type:** Tool  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-how-we-used-agentic-ai-to-automate-fixes-for-flaky-tests|Notes on: How We Used Agentic AI to Automate Fixes for Flaky Tests]] — "a smaller Haiku flake-verifier subagent polls reruns and filters noise"
- [[Evergreen Notes/self-verifying-agents-need-fast-oracle-backed-loops-not-just-stronger-models|Self-verifying agents need fast, oracle-backed loops, not just stronger models]] — "then launches a cheap Haiku verifier that polls each rerun"
- [[Evergreen Notes/token-efficiency-comes-from-removing-avoidable-work-not-from-smaller-context-windows|Token efficiency comes from removing avoidable work, not from smaller context windows]] — "Haiku 0.25x"

## Relations

- part of [[Entities/Method/identify-fix-verify-loop|identify-fix-verify loop]] — "The team built an identify-fix-verify loop: an Opus orchestrator (fix-flakes) downloads CI logs for a seed test, an Opus flake-fixer subagent investigates and pushes a fix, and a smaller Haiku flake-verifier subagent polls reruns" ([[Source Notes/notes-on-how-we-used-agentic-ai-to-automate-fixes-for-flaky-tests|Notes on: How We Used Agentic AI to Automate Fixes for Flaky Tests]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
