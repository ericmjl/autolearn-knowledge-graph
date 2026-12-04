---
title: "grounding"
---

Grounding anchors a model in external documents and lowers hallucination, but cannot guarantee it; the model can still misread, blend, or ignore retrieved context.

**Type:** Concept  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]] — "Grounding, as the linked note argues, anchors a model in external documents and lowers hallucination, yet cannot guarantee it"
- [[Evergreen Notes/freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]] — "Freshness is a governance layer that grounding and claim-level faithfulness cannot see."
- [[Evergreen Notes/grounding-alone-cannot-show-which-source-controlled-the-answer|Grounding alone cannot show which source controlled the answer]] — "grounding reduces hallucination but cannot eliminate it"
- [[Evergreen Notes/grounding-cannot-defend-against-poisoned-evidence-built-like-chains|Grounding cannot defend against poisoned evidence built like chains]] — "Grounding anchors a model in external documents, but the retrieved channel is untrusted"
- [[Evergreen Notes/grounding-improves-when-hallucination-is-scored-per-failure-mode|Grounding improves when hallucination is scored per failure mode]] — "Grounding reduces hallucination but only holds up when hallucination is scored against an explicit failure taxonomy rather than trusted as a default."
- [[Evergreen Notes/grounding-reduces-hallucination-but-cannot-eliminate-it|Grounding reduces hallucination but cannot eliminate it]] — "Grounding reduces hallucination but cannot eliminate it or detect uncertainty."

## Relations

- contrasts with [[Entities/Concept/poisoned-document|poisoned document]] — "Grounding anchors a model in external documents, but the retrieved channel is untrusted: a single poisoned document, built as a self-contained evidence chain with authority signals" ([[Evergreen Notes/grounding-cannot-defend-against-poisoned-evidence-built-like-chains|Grounding cannot defend against poisoned evidence built like chains]])
- depends on [[Entities/Concept/failure-taxonomy|failure taxonomy]] — "Grounding reduces hallucination but only holds up when hallucination is scored against an explicit failure taxonomy rather than trusted as a default." ([[Evergreen Notes/grounding-improves-when-hallucination-is-scored-per-failure-mode|Grounding improves when hallucination is scored per failure mode]])
- contrasts with [[Entities/Concept/freshness|Freshness]] — "Freshness is a governance layer that grounding and claim-level faithfulness cannot see." ([[Evergreen Notes/freshness-is-a-governance-layer-that-grounding-and-faithfulness-cannot-see|Freshness is a governance layer that grounding and faithfulness cannot see]])
- improved on by [[Entities/Concept/faithfulness|faithfulness]] — "Grounding, as the linked note argues, anchors a model in external documents and lowers hallucination, yet cannot guarantee it: the model can still misread, blend, or ignore the retrieved context. Faithfulness closes that gap" ([[Evergreen Notes/claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
