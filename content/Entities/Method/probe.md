---
title: "probe"
---

A probe is a cheap white-box technique that reads residual-stream activations to detect behaviors such as proxy reward hacking or high-stakes LLM interactions before or alongside model outputs.

**Type:** Method  
**Also called:** probes  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]] — "so a probe reads it token by token"
- [[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]] — "Probes read residual-stream activations, cost orders of magnitude less than prompted LLM monitors"
- [[Source Notes/notes-on-detecting-high-stakes-interactions-with-activation-probes|Notes on: Detecting High-Stakes Interactions with Activation Probes]] — "The paper evaluates activation probes for detecting high-stakes LLM interactions"
- [[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]] — "difference-of-means (DoM) probes derived from synthetic hacking examples"

## Relations

- contrasts with [[Entities/Tool/llm-monitor|LLM monitor]] — "Probes read residual-stream activations, cost orders of magnitude less than prompted LLM monitors" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])
- evaluated on [[Entities/Dataset/deepswe|DeepSWE]] — "The existing evidence shows probes catch hacks the LLM monitor misses (on Kimi K3, 3.0 and 33.1 percentage points more on DeepSWE and ImpossibleBench at matched false-positive rates)" ([[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]])
- evaluated on [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] — "Replacing 50% of LLM monitor calls with probes on SWE-bench for GLM 5.2 drops precision from 0.656 to 0.588 while AUROC tends to increase" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])
- evaluated on [[Entities/Dataset/tau-bench|tau-bench]] — "On tau-bench and ShoppingBench, probes surface validated environment-specific hacks" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])
- improves on [[Entities/Tool/llama-70b|Llama-70B]] — "probes trained on synthetic plus even ~256 deployment samples outperform the prompted Llama-70B baseline" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])
- improves on [[Entities/Tool/llama-70b|Llama-70B]] — "probes can exceed the prompted Llama-70B baseline" ([[Source Notes/notes-on-detecting-high-stakes-interactions-with-activation-probes|Notes on: Detecting High-Stakes Interactions with Activation Probes]])
- improves on [[Entities/Tool/llm-monitor|LLM monitor]] — "The existing evidence shows probes catch hacks the LLM monitor misses" ([[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]])
- improves on [[Entities/Tool/llm-monitor|LLM monitor]] — "difference-of-means (DoM) probes derived from synthetic hacking examples match or beat LLM monitors at matched false-positive rates" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])
- measured by [[Entities/Metric/auroc|AUROC]] — "Probes trained on synthetic data generalize out of distribution (mean AUROC above 0.95 on development datasets and above 0.91 on held-out test sets)" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])
- measured by [[Entities/Metric/auroc|AUROC]] — "Best probes (Attention, Softmax, Mean) reach mean AUROC over 0.95" ([[Source Notes/notes-on-detecting-high-stakes-interactions-with-activation-probes|Notes on: Detecting High-Stakes Interactions with Activation Probes]])
- measured by [[Entities/Metric/auroc|AUROC]] — "Replacing 50% of LLM monitor calls with probes on SWE-bench for GLM 5.2 drops precision from 0.656 to 0.588 while AUROC tends to increase" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])
- measured by [[Entities/Metric/tpr|TPR]] — "at 20-40% FPR probes reach substantially better TPR" ([[Source Notes/notes-on-detecting-high-stakes-interactions-with-activation-probes|Notes on: Detecting High-Stakes Interactions with Activation Probes]])
- part of [[Entities/Concept/monitoring-cascade|monitoring cascade]] — "High-recall activation probes belong in the filter stage of a monitoring cascade" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])
- part of [[Entities/Concept/two-stage-cascade|two-stage cascade]] — "Probes trained on synthetic data generalize out of distribution (mean AUROC above 0.95 on development datasets and above 0.91 on held-out test sets), match medium-sized LLM monitors (prompted or fine-tuned) at roughly six orders of magnitude lower compute, and form the efficient front of a two-stage cascade" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
