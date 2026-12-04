---
title: "probe"
---

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]] — "so a probe reads it token by token"
- [[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]] — "Probes read residual-stream activations, cost orders of magnitude less than prompted LLM monitors"

## Relations

- contrasts with [[Entities/Tool/llm-monitor|LLM monitor]] — "Probes read residual-stream activations, cost orders of magnitude less than prompted LLM monitors" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])
- evaluated on [[Entities/Dataset/deepswe|DeepSWE]] — "The existing evidence shows probes catch hacks the LLM monitor misses (on Kimi K3, 3.0 and 33.1 percentage points more on DeepSWE and ImpossibleBench at matched false-positive rates)" ([[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]])
- improves on [[Entities/Tool/llm-monitor|LLM monitor]] — "The existing evidence shows probes catch hacks the LLM monitor misses" ([[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]])
- measured by [[Entities/Metric/auroc|AUROC]] — "Probes trained on synthetic data generalize out of distribution (mean AUROC above 0.95 on development datasets and above 0.91 on held-out test sets)" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
