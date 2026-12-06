---
title: "token counts"
---

Token counts are metrics used to detect silent failures: output tokens above zero show the model generated something, and content length shows whether there is signal or only noise.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts|Notes on: Your Agent Returned 200 and Did Nothing: Detecting Silent Failures with Token Counts]] — "Plain logging misses silent failures; instrument token counts as metrics."
- [[Evergreen Notes/retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling|Retrieval quality, not token count alone, sets the wiki ceiling]] — "treat the token count as a floor, not a ceiling"

## Relations

- contrasts with [[Entities/Concept/plain-logging|Plain logging]] — "Plain logging misses silent failures; instrument token counts as metrics." ([[Source Notes/notes-on-your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts|Notes on: Your Agent Returned 200 and Did Nothing: Detecting Silent Failures with Token Counts]])
- contrasts with [[Entities/Concept/retrieval-quality|Retrieval quality]] — "Retrieval quality, not token count alone, sets the wiki ceiling" ([[Evergreen Notes/retrieval-quality-not-token-count-alone-sets-the-wiki-ceiling|Retrieval quality, not token count alone, sets the wiki ceiling]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
