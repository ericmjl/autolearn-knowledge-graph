---
title: "sentence-level grounding judge"
---

A sentence-level grounding judge is an independent measurement layer that scores each sentence in an answer for support in context, from 0 (directly grounded) to 1 (no basis), and can gate a release when locally calibrated.

**Type:** Concept  
**Also called:** sentence-level grounding judgments  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|Local calibration, not headline accuracy, gates sentence-level grounding judges]] — "Approved local calibration, not headline accuracy, is what lets a sentence-level grounding judge gate a release."
- [[Evergreen Notes/sentence-level-judgments-detect-when-grounded-agents-misread-context|Sentence-level judgments detect when grounded agents misread context]] — "Grounding alone cannot tell you whether an agent actually read the retrieved context, but sentence-level grounding judgments can."

## Relations

- depends on [[Entities/Concept/local-calibration|local calibration]] — "Approved local calibration, not headline accuracy, is what lets a sentence-level grounding judge gate a release." ([[Evergreen Notes/local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|Local calibration, not headline accuracy, gates sentence-level grounding judges]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
