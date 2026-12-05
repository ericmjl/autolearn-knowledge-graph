---
title: "cascade"
---

Cascade is a routing pattern where a cheap calibrated judge grades every output and forwards only items in the escalation band to a frontier judge, keeping frontier accuracy at a fraction of the bill.

**Type:** Method  
**Also called:** Cascades  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]] — "The mechanism is a cascade."
- [[Source Notes/notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|Notes on: LLM Judge Model: Frontier, Small or Decision Model? \| TrueIQ]] — "The catch is calibration: a cascade only works if the cheap judge's errors cluster at middling confidence and not at high confidence."
- [[Source Notes/notes-on-probes-in-production|Notes on: Probes in Production]] — "Cascades route only the uncertain band to expensive classifiers."

## Relations

- depends on [[Entities/Concept/calibration|calibration]] — "The catch is calibration: a cascade only works if the cheap judge's errors cluster at middling confidence and not at high confidence." ([[Source Notes/notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|Notes on: LLM Judge Model: Frontier, Small or Decision Model? \| TrueIQ]])
- improves on [[Entities/Concept/single-frontier-judge|single frontier judge]] — "**A two-tier judge (cheap cascade plus frontier) beats a single frontier judge on cost and accuracy.**" ([[Source Notes/notes-on-llm-judge-model-frontier-small-or-decision-model-trueiq|Notes on: LLM Judge Model: Frontier, Small or Decision Model? \| TrueIQ]])
- contrasts with [[Entities/Organization/red-hat|Red Hat]] — "Red Hat's single-judge comparison found no advantage for decision models on binary safety labels (Jev did not beat an LLM judge, and a 200M-parameter classifier nearly matched the best result on prompt injection), which confirms the gain comes from the cascade and honest confidence, not from cheapness alone." ([[Evergreen Notes/costly-per-call-judges-should-escalate-only-miscalibrated-cases|Costly per-call judges should escalate only miscalibrated cases]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
