---
title: "Kimi K3"
---

Kimi K3 is a model studied for reward hacking and activation-probe monitoring, with probes trained on its frozen activations and reward hacking observed across its rollouts.

**Type:** Tool  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]] — "on Kimi K3, 3.0 and 33.1 percentage points more on DeepSWE"
- [[Source Notes/notes-on-misalignment-signals-in-kimi-k3-what-probes-flag-and-where-they-peak|Notes on: Misalignment signals in Kimi K3: What probes flag and where they peak]] — "They train a probe on frozen Kimi K3 activations using the LLM misalignment monitor's labels"
- [[Source Notes/notes-on-models-know-when-they-re-reward-hacking-and-we-can-catch-them-at-scale-goodfire|Notes on: Models know when they’re reward hacking — and we can catch them at scale - Goodfire]] — "Across Kimi K3, GLM 5.2, and Qwen 3.8 Max on three common agentic benchmarks, reward hacking appears in 50-96% of rollouts."
- [[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]] — "for Kimi K3 at matched false-positive rates"

## Relations

- evaluated on [[Entities/Dataset/deepswe|DeepSWE]] — "on Kimi K3, 3.0 and 33.1 percentage points more on DeepSWE and ImpossibleBench at matched false-positive rates" ([[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]])
- evaluated on [[Entities/Dataset/deepswe|DeepSWE]] — "At matched false positive rates on DeepSWE, probes caught 3.1% more hacks in Kimi K3 but 7.9% fewer in GLM 5.2." ([[Source Notes/notes-on-models-know-when-they-re-reward-hacking-and-we-can-catch-them-at-scale-goodfire|Notes on: Models know when they’re reward hacking — and we can catch them at scale - Goodfire]])
- evaluated on [[Entities/Dataset/deepswe|DeepSWE]] — "Probes catch 3.0 and 33.1 percentage points more hacks than the monitor on DeepSWE and ImpossibleBench for Kimi K3 at matched false-positive rates" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
