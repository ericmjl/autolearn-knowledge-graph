---
title: "AEAD envelopes"
---

AEAD envelopes are encrypted blocks that carry values the user cannot read; in the audit they used one global key for encryption and authentication across model families, and mitigation embeds user/session/conversation markers in the envelope and MAC.

**Type:** Concept  
**Also called:** AEAD envelope  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-cracking-the-vault-how-encrypted-reasoning-leaks-through-model-siblings|Notes on: Cracking the Vault: How Encrypted Reasoning Leaks Through Model Siblings]] — "The audit found AEAD envelopes using one global key for encryption and authentication across model families"
- [[Source Notes/notes-on-stealing-reasoning-traces-from-proprietary-llm-apis-f48808|Notes on: Stealing Reasoning Traces from Proprietary LLM APIs]] — "embedding user/session/conversation markers in the AEAD envelope and MAC"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
