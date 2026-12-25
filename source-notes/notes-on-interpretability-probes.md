---
type: "source-note"
title: "Notes on: Interpretability & Probes"
raw: "interpretability-probes"
url: "https://menuagentic.com/concepts/interpretability-and-probes/"
created_at: "2026-12-25T20:02:59Z"
updated_at: "2026-12-25T20:02:59Z"
---

# Notes on: Interpretability & Probes

- Source: [[interpretability-probes]]
- Link: <https://menuagentic.com/concepts/interpretability-and-probes/>

## What it says

A 2026 web page from the Agentic AI Wiki describes how activation probes went from research aesthetic to production control after Google DeepMind put probes in front of live traffic on Gemini 2.5 Flash in January 2026. The shipped artifact is a linear classifier reading one layer's residual stream, about 50x cheaper than an LLM classifier while beating it on accuracy. The page covers the mechanism (logistic regression on activations, per-token scores), why probes see things text filters cannot, the fragility gap between benchmark and production (context-length shift, traffic shift, model-update refit), why SAEs do not beat plain probes, and why a probe cannot run on a hosted closed-weight model. Its deployment shape is a cascade: run the probe on 100% of traffic and route only the ~8% uncertain band to a full LLM classifier, which lands better accuracy than the LLM alone at about 1/50th of its inference cost.

## Claims drawn from this source

- **DeepMind put activation probes in front of live Gemini 2.5 Flash traffic in January 2026.** Interpretability stopped being a research aesthetic in January 2026, when Google DeepMind put activation probes in front of live traffic on Gemini 2.5 Flash.
- **A deployed probe is a linear classifier reading one layer's activations at roughly 1/50th the cost of an LLM classifier.** Interpretability stopped being a research aesthetic ... the thing that shipped was the least glamorous artifact ... a linear classifier reading one layer's activations, running at roughly a fiftieth the cost of an LLM classifier and beating it on accuracy.
- **The probe is a logistic regression with a good view, with the training set quality setting the ceiling.** The training set is the whole project. You need examples labelled with the property you want ... Fitting takes minutes; collecting and labelling the examples takes weeks, and its quality sets your ceiling.
- **Probe signal varies sharply by layer and should be ensembled across layers.** Signal strength varies sharply by depth, and the best layer differs by property and by model. Ensembling several layers recovers performance where any single layer fails.
- **Probe output is a per-token score, letting a probe trip mid-generation instead of waiting for a finished answer.** You get a real-valued activation for each token the model emits, which means you can watch a signal rise mid-generation instead of waiting for a finished answer to classify.
- **Deception probes generalise to multi-turn settings with AU-ROC 0.96-0.999 on held-out evaluation sets.** Probes trained to detect strategic deception on simple role-play scenarios generalise to harder multi-turn settings with AU-ROCs reported between 0.96 and 0.999 on held-out evaluation sets.
- **Benchmark-to-production fragility is the deciding number: context-length shift, traffic distribution shift, and model-update refit.** Probes trained on short-context examples degrade when applied to long-context traffic ... Your traffic is a different distribution from the training set, always ... A model update invalidates the probe outright. The weights the probe reads are gone.
- **Deployed cascade: probe on 100% of traffic, route the ~8% uncertain band to a full LLM classifier, better accuracy than the LLM alone at about 1/50th of its inference cost.** The deployed DeepMind design routes roughly 8% of traffic - the probe's uncertain band - to a full LLM classifier, and lands better accuracy than the LLM alone at about 1/50th of its inference cost.
- **SAEs are not the deployable artifact: plain probes match or exceed SAE-derived features and can only be validated by downstream task score.** SAEs repeatedly fail to beat simple baselines. The careful case studies ... find that plain probes on raw activations match or exceed SAE-derived features.
- **Probes require activations, so hosted closed-weight models get only provider-chosen probe-derived protections, and behavioural detection is the fallback for those teams.** If you call a hosted frontier model, you get whatever probe-derived protections the provider chose to run ... If you do not run the weights, spend the same effort on behavioural detection, which reads the trajectory instead of the activations and is available to everyone.
- **A probe is a strong third control and a terrible first one; deterministic controls come first.** If untrusted text can still reach a dangerous tool, an 0.99 AU-ROC detector is the wrong purchase ... Build the deterministic controls first - scoped credentials, egress limits, approval gates on consequential actions.
