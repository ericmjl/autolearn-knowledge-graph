---
title: "LLM monitor"
---

An LLM monitor is a monitoring tool that reads reasoning traces, actions, or outputs to flag or detect reward hacking.

**Type:** Tool  
**Also called:** LLM monitors  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]] — "probes catch hacks the LLM monitor misses"
- [[Evergreen Notes/chain-of-thought-monitoring-catches-hack-presence-but-training-against-it-hides-the-intent|Chain-of-thought monitoring catches hack presence, but training against it hides the intent]] — "a plain LLM monitor given the reasoning trace flags exploits"
- [[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]] — "prompted LLM monitors"
- [[Source Notes/notes-on-hackbench-detecting-and-localizing-reward-hacking-in-autoresearch-agents|Notes on: HackBench: Detecting and Localizing Reward Hacking in Autoresearch Agents]] — "HackBench, from Meta AI's RAM team, measures how well LLM monitors detect and localize reward hacking in full autoresearch trajectories."
- [[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]] — "cheap white-box probes can both monitor and discover hacking behavior at a fraction of the cost of LLM monitors"

## Relations

- evaluated on [[Entities/Dataset/hackbench|HackBench]] — "HackBench, from Meta AI's RAM team, measures how well LLM monitors detect and localize reward hacking in full autoresearch trajectories." ([[Source Notes/notes-on-hackbench-detecting-and-localizing-reward-hacking-in-autoresearch-agents|Notes on: HackBench: Detecting and Localizing Reward Hacking in Autoresearch Agents]])
- contrasts with [[Entities/Method/probe|probe]] — "Probes read residual-stream activations, cost orders of magnitude less than prompted LLM monitors" ([[Evergreen Notes/high-recall-probes-justify-20-40-false-alarm-rates-as-filters-not-pause-triggers|High-recall probes justify 20-40% false-alarm rates as filters, not pause triggers]])
- improved on by [[Entities/Method/probe|probe]] — "The existing evidence shows probes catch hacks the LLM monitor misses" ([[Evergreen Notes/activation-probes-detect-proxy-reward-hacking-before-gold-outcomes-degrade|Activation probes detect proxy reward hacking before gold outcomes degrade]])
- improved on by [[Entities/Method/probe|probe]] — "difference-of-means (DoM) probes derived from synthetic hacking examples match or beat LLM monitors at matched false-positive rates" ([[Source Notes/notes-on-monitoring-and-discovering-reward-hacking-with-internal-representations-during-llm|Notes on: Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
