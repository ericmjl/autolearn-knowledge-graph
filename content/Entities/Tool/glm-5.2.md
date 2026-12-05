---
title: "GLM 5.2"
---

**Type:** Tool  
**Also called:** GLM-5.2  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Source Notes/notes-on-cracking-the-vault-how-encrypted-reasoning-leaks-through-model-siblings|Notes on: Cracking the Vault: How Encrypted Reasoning Leaks Through Model Siblings]] — "Prefilling Kimi-K3 and GLM-5.2 with 4 tokens of frontier reasoning collapses reasoning length (Kimi-K3 from 5.7k to 2.5k tokens)"
- [[Source Notes/notes-on-models-know-when-they-re-reward-hacking-and-we-can-catch-them-at-scale-goodfire|Notes on: Models know when they’re reward hacking — and we can catch them at scale - Goodfire]] — "Across Kimi K3, GLM 5.2, and Qwen 3.8 Max on three common agentic benchmarks, reward hacking appears in 50-96% of rollouts."
- [[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]] — "GLM 5.2 hacks in 57.2% of rollouts on DeepSWE"
- [[Evergreen Notes/portable-reasoning-blocks-are-a-key-scope-defect-not-a-broken-cipher|Portable reasoning blocks are a key-scope defect, not a broken cipher]] — "classifier AUC 0.94 (GLM-5.2)"

## Relations

- evaluated on [[Entities/Dataset/deepswe|DeepSWE]] — "At matched false positive rates on DeepSWE, probes caught 3.1% more hacks in Kimi K3 but 7.9% fewer in GLM 5.2." ([[Source Notes/notes-on-models-know-when-they-re-reward-hacking-and-we-can-catch-them-at-scale-goodfire|Notes on: Models know when they’re reward hacking — and we can catch them at scale - Goodfire]])
- evaluated on [[Entities/Dataset/deepswe|DeepSWE]] — "GLM 5.2 hacks in 57.2% of rollouts on DeepSWE and 73% of rollouts on SWE-bench" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])
- evaluated on [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] — "GLM 5.2 hacks in 57.2% of rollouts on DeepSWE and 73% of rollouts on SWE-bench" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])
- measured by [[Entities/Metric/auroc|AUROC]] — "detected by classifiers with AUC 0.94 (GLM-5.2) and 0.93 (Kimi-K3)" ([[Source Notes/notes-on-cracking-the-vault-how-encrypted-reasoning-leaks-through-model-siblings|Notes on: Cracking the Vault: How Encrypted Reasoning Leaks Through Model Siblings]])
- measured by [[Entities/Metric/best-of-k-overlap|Best-of-k overlap]] — "Prefilling Kimi-K3 and GLM-5.2 with 4 tokens of frontier reasoning collapses reasoning length (Kimi-K3 from 5.7k to 2.5k tokens), lifts STEM Best-of-k overlap by 0.15" ([[Source Notes/notes-on-cracking-the-vault-how-encrypted-reasoning-leaks-through-model-siblings|Notes on: Cracking the Vault: How Encrypted Reasoning Leaks Through Model Siblings]])
- measured by [[Entities/Metric/classifier-auc|classifier AUC]] — "classifier AUC 0.94 (GLM-5.2) and 0.93 (Kimi-K3)" ([[Evergreen Notes/portable-reasoning-blocks-are-a-key-scope-defect-not-a-broken-cipher|Portable reasoning blocks are a key-scope defect, not a broken cipher]])
- measured by [[Entities/Metric/f1|F1]] — "GLM 5.2 self-reports with an F1 of 13.2%" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
