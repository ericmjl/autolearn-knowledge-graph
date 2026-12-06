---
title: "Prompt-based defenses"
---

Prompt-based defenses are techniques that tell a model not to obey instructions; they are unreliable because non-determinism and infinitely many phrasings of malicious instructions mean they cannot guarantee protection.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-the-lethal-trifecta-for-ai-agents-simon-willison|Notes on: The lethal trifecta for AI agents (Simon Willison)]] — "Prompt-based defenses are unreliable. Because systems are non-deterministic and malicious instructions can be phrased infinitely many ways, telling the model not to obey cannot guarantee protection."
- [[Evergreen Notes/prompt-injection-defeats-prompt-defenses-separate-data-content-and-communication|Prompt injection defeats prompt defenses; separate data, content, and communication]] — "Prompt injection defeats prompt-based defenses"

## Relations

- contrasts with [[Entities/Method/prompt-injection|prompt-injection]] — "Prompt injection defeats prompt-based defenses" ([[Evergreen Notes/prompt-injection-defeats-prompt-defenses-separate-data-content-and-communication|Prompt injection defeats prompt defenses; separate data, content, and communication]])
- improved on by [[Entities/Concept/architectural-separation|Architectural separation]] — "Prompt injection defeats prompt-based defenses, so durable protection comes from architectural separation of private data, untrusted content, and external communication, plus security verification of agent actions." ([[Evergreen Notes/prompt-injection-defeats-prompt-defenses-separate-data-content-and-communication|Prompt injection defeats prompt defenses; separate data, content, and communication]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
