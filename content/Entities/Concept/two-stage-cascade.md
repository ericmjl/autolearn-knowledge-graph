---
title: "two-stage cascade"
---

A two-stage cascade is a monitoring pattern in which probes continuously check all interactions and route the k% most uncertain samples to a more expensive classifier, beating either method alone at fixed compute.

**Type:** Concept  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]] — "form the efficient front of a two-stage cascade"
- [[Source Notes/notes-on-detecting-high-stakes-interactions-with-activation-probes|Notes on: Detecting High-Stakes Interactions with Activation Probes]] — "A two-stage cascade beats either method alone at fixed compute."

## Relations

- has part [[Entities/Method/probe|probe]] — "Probes trained on synthetic data generalize out of distribution (mean AUROC above 0.95 on development datasets and above 0.91 on held-out test sets), match medium-sized LLM monitors (prompted or fine-tuned) at roughly six orders of magnitude lower compute, and form the efficient front of a two-stage cascade" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
