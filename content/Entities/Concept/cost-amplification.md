---
title: "Cost amplification"
---

Cost amplification is the extra cost from retrying failed tool calls: a failed call re-sends the whole conversation context, prompt, prior messages, and tool call history, so uncontrolled loops can cost 200x a single successful execution.

**Type:** Concept  
**Mentioned in:** 1 note

## Notes that mention it

- [[Evergreen Notes/retry-budgets-not-just-max-attempt-counts-bound-an-oracle-backed-loop|Retry budgets, not just max attempt counts, bound an oracle-backed loop]] — "the reason for the layering is cost amplification"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
