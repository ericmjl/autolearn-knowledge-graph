---
title: "Jensen-Shannon divergence"
---

Jensen-Shannon divergence is a metric used to compare distributions, such as gold-set intents against 14 days of production intents or embedded baseline and current prompt windows, with under 0.4 treated as healthy for gold-set drift.

**Type:** Metric  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/gold-set-drift-signals-re-baseline-the-eval-itself-not-just-the-model|Gold-set drift signals re-baseline the eval itself, not just the model]] — "Jensen-Shannon divergence under 0.4 between gold-set intents and 14 days of production intents"
- [[Source Notes/notes-on-agent-eval-gold-set-drift-three-numbers-that-catch-your-labeled-reference-set-rotting|Notes on: Agent eval gold set drift: three numbers that catch your labeled reference set rotting before a model swap ships on it]] — "Jensen-Shannon divergence between gold intents and 14 days of production intents (under 0.4 healthy)"
- [[Source Notes/notes-on-your-users-drift-while-your-model-stands-still-tianpan-co|Notes on: Your Users Drift While Your Model Stands Still - TianPan.co]] — "compare distributions with Jensen-Shannon divergence or Wasserstein distance on clustered embeddings"
- [[Evergreen Notes/user-drift-not-system-drift-ages-the-eval-set|User drift, not system drift, ages the eval set]] — "compare distributions with Jensen-Shannon divergence or Wasserstein distance on clustered embeddings"

## Relations

- contrasts with [[Entities/Metric/wasserstein-distance|Wasserstein distance]] — "compare distributions with Jensen-Shannon divergence or Wasserstein distance on clustered embeddings" ([[Evergreen Notes/user-drift-not-system-drift-ages-the-eval-set|User drift, not system drift, ages the eval set]])
- measures [[Entities/Concept/gold-set-drift|Gold-set drift]] — "Gold set drift has three measurable signals. Label flip rate on a blind relabel 30 days later (under 8 percent healthy), Jensen-Shannon divergence between gold intents and 14 days of production intents (under 0.4 healthy)" ([[Source Notes/notes-on-agent-eval-gold-set-drift-three-numbers-that-catch-your-labeled-reference-set-rotting|Notes on: Agent eval gold set drift: three numbers that catch your labeled reference set rotting before a model swap ships on it]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
