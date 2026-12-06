---
title: "logit margin"
---

The continuous logit margin is a snapshot guard that keeps class-conditional separation (2.75 nats) and withholds the stop when the model echoes a low-confidence answer.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/answer-stability-plus-a-calibrated-margin-stops-wasteful-retrieval-loops|Answer stability plus a calibrated margin stops wasteful retrieval loops]] — "while the continuous logit margin keeps 2.75 nats of class-conditional separation"
- [[Source Notes/notes-on-tasr-training-free-adaptive-stopping-for-iterative-retrieval|Notes on: TASR: Training-Free Adaptive Stopping for Iterative Retrieval]] — "the continuous logit margin at the answer-commitment token achieves 2.75 nats"

## Relations

- contrasts with [[Entities/Concept/verbalized-1-5-confidence|Verbalized 1-5 confidence]] — "Verbalized 1-5 confidence cannot serve as the snapshot guard, because on RLHF-tuned models 96.5% of reported values equal 5 (entropy 0.182 nats), while the continuous logit margin keeps 2.75 nats of class-conditional separation, about 40x better." ([[Evergreen Notes/answer-stability-plus-a-calibrated-margin-stops-wasteful-retrieval-loops|Answer stability plus a calibrated margin stops wasteful retrieval loops]])
- contrasts with [[Entities/Concept/verbalized-confidence|Verbalized confidence]] — "Under the canonical prompt, 96.5% of verbalized 1-5 confidence values equal 5 (entropy 0.182 nats), while the continuous logit margin at the answer-commitment token achieves 2.75 nats" ([[Source Notes/notes-on-tasr-training-free-adaptive-stopping-for-iterative-retrieval|Notes on: TASR: Training-Free Adaptive Stopping for Iterative Retrieval]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
