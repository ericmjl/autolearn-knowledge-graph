---
title: "encrypted_content"
---

encrypted_content is the property on reasoning items in stateless mode that holds encrypted reasoning tokens that can be passed to future calls.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-reasoning-models-openai-api|Notes on: Reasoning models \| OpenAI API]] — "When you create a response in stateless mode (store is false or the organization uses Zero Data Retention), reasoning items in the output array include an encrypted_content property containing encrypted reasoning tokens that you can pass to future calls; replay requires keeping every output item and the original order."
- [[Evergreen Notes/reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]] — "The opaque encrypted_content, the all_turns/current_turn distinction, and the 25,000-token buffer all assume the item stays put and replays consistently, which compaction and session portability re-enter with new surfaces."

## Relations

- contrasts with [[Entities/Method/compaction|Compaction]] — "The opaque encrypted_content, the all_turns/current_turn distinction, and the 25,000-token buffer all assume the item stays put and replays consistently, which compaction and session portability re-enter with new surfaces." ([[Evergreen Notes/reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
