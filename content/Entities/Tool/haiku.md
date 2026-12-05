---
title: "Haiku"
---

Haiku is a smaller flake-verifier subagent model that polls reruns and filters noise from other flaky tests in the suite.

**Type:** Tool  
**Mentioned in:** 1 note

## Notes that mention it

- [[Source Notes/notes-on-how-we-used-agentic-ai-to-automate-fixes-for-flaky-tests|Notes on: How We Used Agentic AI to Automate Fixes for Flaky Tests]] — "a smaller Haiku flake-verifier subagent polls reruns and filters noise"

## Relations

- part of [[Entities/Method/identify-fix-verify-loop|identify-fix-verify loop]] — "The team built an identify-fix-verify loop: an Opus orchestrator (fix-flakes) downloads CI logs for a seed test, an Opus flake-fixer subagent investigates and pushes a fix, and a smaller Haiku flake-verifier subagent polls reruns" ([[Source Notes/notes-on-how-we-used-agentic-ai-to-automate-fixes-for-flaky-tests|Notes on: How We Used Agentic AI to Automate Fixes for Flaky Tests]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
