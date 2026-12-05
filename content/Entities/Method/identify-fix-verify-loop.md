---
title: "identify-fix-verify loop"
---

The identify-fix-verify loop is a technique for automating flaky-test fixes: an orchestrator downloads CI logs, a fixer subagent investigates and pushes a fix, and a verifier subagent polls reruns, repeating until the streak passes or attempts run out, then a human reviews the PR.

**Type:** Method  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-how-we-used-agentic-ai-to-automate-fixes-for-flaky-tests|Notes on: How We Used Agentic AI to Automate Fixes for Flaky Tests]] — "The team built an identify-fix-verify loop: an Opus orchestrator (fix-flakes) downloads CI logs for a seed test"

## Relations

- has part [[Entities/Tool/haiku|Haiku]] — "The team built an identify-fix-verify loop: an Opus orchestrator (fix-flakes) downloads CI logs for a seed test, an Opus flake-fixer subagent investigates and pushes a fix, and a smaller Haiku flake-verifier subagent polls reruns" ([[Source Notes/notes-on-how-we-used-agentic-ai-to-automate-fixes-for-flaky-tests|Notes on: How We Used Agentic AI to Automate Fixes for Flaky Tests]])
- has part [[Entities/Tool/opus|Opus]] — "The team built an identify-fix-verify loop: an Opus orchestrator (fix-flakes) downloads CI logs for a seed test" ([[Source Notes/notes-on-how-we-used-agentic-ai-to-automate-fixes-for-flaky-tests|Notes on: How We Used Agentic AI to Automate Fixes for Flaky Tests]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
