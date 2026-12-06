---
title: "deterministic gates"
---

Deterministic gates are zero-cost checks that read state the agent did not author and catch malformed, empty, mistyped, repeated, or placeholder outputs, making the agent stop for a stated reason. They are run before any judge or review.

**Type:** Method  
**Also called:** deterministic gate  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/gates-automate-ending-the-run-but-semantics-need-an-external-check|Gates automate ending the run, but semantics need an external check]] — "its deterministic gates catch malformed, empty, mistyped, repeated, and placeholder outputs at zero marginal cost"
- [[Source Notes/notes-on-verification-as-an-architectural-layer-for-llm-agents|Notes on: Verification as an Architectural Layer for LLM Agents]] — "Each verifier splits a zero-cost deterministic gate from an optional LLM judge"
- [[Evergreen Notes/semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|Semantic gates need an independent, calibrated judge, not the actor's own check]] — "Run the deterministic gates first, then the judge, then review"

## Relations

- contrasts with [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "Each verifier splits a zero-cost deterministic gate from an optional LLM judge" ([[Source Notes/notes-on-verification-as-an-architectural-layer-for-llm-agents|Notes on: Verification as an Architectural Layer for LLM Agents]])
- contrasts with [[Entities/Concept/semantic-half|Semantic half]] — "Deterministic gates can automate the terminating side of success, but the semantic half - whether the evidence supports the answer - needs a check that is not the actor producing the answer." ([[Evergreen Notes/semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|Semantic gates need an independent, calibrated judge, not the actor's own check]])
- depended on by [[Entities/Concept/judge|judge]] — "Run the deterministic gates first, then the judge, then review" ([[Evergreen Notes/semantic-gates-need-an-independent-calibrated-judge-not-the-actor-s-own-check|Semantic gates need an independent, calibrated judge, not the actor's own check]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
