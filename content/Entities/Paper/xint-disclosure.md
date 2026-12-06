---
title: "Xint disclosure"
---

The Xint disclosure is a paper about reasoning state showing that any server-side step that reads decrypted reasoning and takes client instructions is a potential decryption oracle, and that compaction needs the same protections as the reasoning itself.

**Type:** Paper  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]] — "The doc's containment model treats reasoning as portable state with a catalog of invalid-state triggers; the Xint disclosure shows that any new server-side step that reads the decrypted state is a fresh perimeter."
- [[Evergreen Notes/vendor-reasoning-trace-fixes-leave-the-weakness-class-open|Vendor reasoning-trace fixes leave the weakness class open]] — "The takeaway from the Xint disclosure: any server-side step that reads decrypted reasoning"

## Relations

- contrasts with [[Entities/Concept/containment-model|containment model]] — "The doc's containment model treats reasoning as portable state with a catalog of invalid-state triggers; the Xint disclosure shows that any new server-side step that reads the decrypted state is a fresh perimeter." ([[Evergreen Notes/reasoning-safeguards-are-per-call-boundary-checks-not-class-level-invariants|Reasoning safeguards are per-call boundary checks, not class-level invariants]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
