---
title: "property-based tests"
---

Property-based tests are agent-testing checks for what must never happen, using tools such as fast-check, Hypothesis and proptest.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-agentic-verification|Notes on: Agentic Verification]] — "property-based tests for what must never happen"
- [[Evergreen Notes/self-verifying-agents-need-fast-oracle-backed-loops-not-just-stronger-models|Self-verifying agents need fast, oracle-backed loops, not just stronger models]] — "property-based tests for what must never happen (fast-check for JS/TS, Hypothesis for Python, proptest for Rust)"

## Relations

- contrasts with [[Entities/Method/example-based-tests|example-based tests]] — "Property-based tests reverse the premise of example-based tests." ([[Source Notes/notes-on-agentic-verification|Notes on: Agentic Verification]])
- part of [[Entities/Concept/spectrum-of-tests|spectrum of tests]] — "spectrum of tests suited to agents: E2E tests as the strongest oracle, property-based tests for what must never happen, differential tests against the old system during rewrites, and fast, deterministic loops so the agent learns the right incentives" ([[Source Notes/notes-on-agentic-verification|Notes on: Agentic Verification]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
