---
title: "Retry"
---

Retry is a recovery action that spends from the same deadline and is for transient errors on safe-to-repeat operations; with the same idempotency key it is a no-op that returns the original result.

**Type:** Concept  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/budget-contracts-turn-sufficiency-gates-into-a-termination-condition|Budget contracts turn sufficiency gates into a termination condition]] — "a retry spends from the same deadline"
- [[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]] — "Retry for transient errors on safe-to-repeat operations"
- [[Source Notes/notes-on-stop-flaky-ai-agent-evals-from-gating-releases|Notes on: Stop Flaky AI Agent Evals From Gating Releases]] — "A statistical trial is a deliberate independent observation; a retry is an operational attempt to complete one."

## Relations

- contrasts with [[Entities/Method/escalate|escalate]] — "Retry for transient errors on safe-to-repeat operations; reprompt for bad model output on healthy infrastructure, with its own bounded budget separate from retries; escalate for irreversible actions or repeated failures past a threshold; fail loud when none of the above will help, and emit the error rather than swallow it." ([[Source Notes/notes-on-naive-retries-are-quietly-wrecking-your-production-agent|Notes on: Naive Retries Are Quietly Wrecking Your Production Agent]])
- depends on [[Entities/Concept/deadline|Deadline]] — "a retry spends from the same deadline" ([[Evergreen Notes/budget-contracts-turn-sufficiency-gates-into-a-termination-condition|Budget contracts turn sufficiency gates into a termination condition]])
- contrasts with [[Entities/Concept/statistical-trial|statistical trial]] — "A statistical trial is a deliberate independent observation; a retry is an operational attempt to complete one." ([[Source Notes/notes-on-stop-flaky-ai-agent-evals-from-gating-releases|Notes on: Stop Flaky AI Agent Evals From Gating Releases]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
