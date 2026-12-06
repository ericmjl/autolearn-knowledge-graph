---
title: "deterministic checks"
---

Deterministic checks are exact, code-based checks such as schema validation, regex, length, banned phrases, and structured-data matches that run on all traffic and decide outcomes, while LLM judges advise.

**Type:** Concept  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/an-llm-judge-advises-while-deterministic-checks-decide|An LLM judge advises while deterministic checks decide]] — "An LLM judge advises while deterministic checks decide."
- [[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]] — "Deterministic checks run on all traffic; judges run on a biased sample."
- [[Source Notes/notes-on-the-anatomy-of-an-ai-agent-architecting-reliable-quality-gates-for-non-deterministic|Notes on: The Anatomy of an AI Agent: Architecting Reliable Quality Gates for Non-Deterministic Workflows]] — "Use a judge only after deterministic checks"
- [[Source Notes/notes-on-what-building-an-autonomous-culture-through-boundaries-of-action-taught-me-about-ai-agent|Notes on: What Building an Autonomous Culture Through Boundaries of Action Taught Me About AI Agent Evals]] — "Crisp results get deterministic checks; nuance gets a calibrated rubric judge."
- [[Evergreen Notes/production-trajectory-evaluation-stacks-deterministic-and-llm-judges|Production trajectory evaluation stacks deterministic and LLM judges]] — "deterministic checks where the signal lives in structured data (Tool Match, Article Match, Variable Match, Action Match)"

## Relations

- contrasts with [[Entities/Method/calibrated-rubric-judge|calibrated rubric judge]] — "Crisp results get deterministic checks; nuance gets a calibrated rubric judge." ([[Source Notes/notes-on-what-building-an-autonomous-culture-through-boundaries-of-action-taught-me-about-ai-agent|Notes on: What Building an Autonomous Culture Through Boundaries of Action Taught Me About AI Agent Evals]])
- contrasts with [[Entities/Concept/judge|judge]] — "Deterministic checks run on all traffic; judges run on a biased sample." ([[Source Notes/notes-on-analyzing-ai-model-behavior-in-production|Notes on: Analyzing AI Model Behavior in Production]])
- contrasts with [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "deterministic checks where the signal lives in structured data (Tool Match, Article Match, Variable Match, Action Match) and LLM judges where evidence lives in the transcript" ([[Evergreen Notes/production-trajectory-evaluation-stacks-deterministic-and-llm-judges|Production trajectory evaluation stacks deterministic and LLM judges]])
- contrasts with [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "An LLM judge advises while deterministic checks decide." ([[Evergreen Notes/an-llm-judge-advises-while-deterministic-checks-decide|An LLM judge advises while deterministic checks decide]])
- depended on by [[Entities/Method/semantic-judges|Semantic judges]] — "Semantic judges run only after deterministic checks, with structured output and independent judgment." ([[Source Notes/notes-on-the-anatomy-of-an-ai-agent-architecting-reliable-quality-gates-for-non-deterministic|Notes on: The Anatomy of an AI Agent: Architecting Reliable Quality Gates for Non-Deterministic Workflows]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
