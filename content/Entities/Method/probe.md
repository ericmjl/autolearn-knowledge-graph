---
title: "probe"
---

A probe is a method that reads residual-stream activations to detect proxy reward hacking before gold outcomes degrade, at near-zero cost, and is used as a high-recall filter rather than a pause trigger.

**Type:** Method  
**Also called:** probes  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]] — "so a probe reads it token by token"
- [[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]] — "Probes read residual-stream activations, cost orders of magnitude less than prompted LLM monitors"
- [[Source Notes/notes-on-detecting-high-stakes-interactions-with-activation-probes|Notes on: Detecting High-Stakes Interactions with Activation Probes]] — "The paper evaluates activation probes for detecting high-stakes LLM interactions"

## Relations

- contrasts with [[Entities/Tool/llm-monitor|LLM monitor]] — "Probes read residual-stream activations, cost orders of magnitude less than prompted LLM monitors" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])
- evaluated on [[Entities/Dataset/deepswe|DeepSWE]] — "The existing evidence shows probes catch hacks the LLM monitor misses (on Kimi K3, 3.0 and 33.1 percentage points more on DeepSWE and ImpossibleBench at matched false-positive rates)" ([[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]])
- improves on [[Entities/Tool/llama-70b|Llama-70B]] — "probes trained on synthetic plus even ~256 deployment samples outperform the prompted Llama-70B baseline" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])
- improves on [[Entities/Tool/llama-70b|Llama-70B]] — "probes can exceed the prompted Llama-70B baseline" ([[Source Notes/notes-on-detecting-high-stakes-interactions-with-activation-probes|Notes on: Detecting High-Stakes Interactions with Activation Probes]])
- improves on [[Entities/Tool/llm-monitor|LLM monitor]] — "The existing evidence shows probes catch hacks the LLM monitor misses" ([[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]])
- measured by [[Entities/Metric/auroc|AUROC]] — "Probes trained on synthetic data generalize out of distribution (mean AUROC above 0.95 on development datasets and above 0.91 on held-out test sets)" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])
- measured by [[Entities/Metric/auroc|AUROC]] — "Best probes (Attention, Softmax, Mean) reach mean AUROC over 0.95" ([[Source Notes/notes-on-detecting-high-stakes-interactions-with-activation-probes|Notes on: Detecting High-Stakes Interactions with Activation Probes]])
- measured by [[Entities/Metric/tpr|TPR]] — "at 20-40% FPR probes reach substantially better TPR" ([[Source Notes/notes-on-detecting-high-stakes-interactions-with-activation-probes|Notes on: Detecting High-Stakes Interactions with Activation Probes]])
- part of [[Entities/Concept/monitoring-cascade|monitoring cascade]] — "High-recall activation probes belong in the filter stage of a monitoring cascade" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])
- part of [[Entities/Concept/two-stage-cascade|two-stage cascade]] — "Probes trained on synthetic data generalize out of distribution (mean AUROC above 0.95 on development datasets and above 0.91 on held-out test sets), match medium-sized LLM monitors (prompted or fine-tuned) at roughly six orders of magnitude lower compute, and form the efficient front of a two-stage cascade" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
