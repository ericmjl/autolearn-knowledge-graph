---
type: "evergreen"
title: "Source-aware uncertainty routing decides when an agent should answer, abstain, or escalate"
created_at: "2026-12-23T04:08:00Z"
updated_at: "2026-12-23T04:08:00Z"
inputs: ["notes-on-uncertainty-aware-decision-making-in-multimodal-large-language-models-a-survey-of-sources", "uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal"]
provenance_urls: ["https://arxiv.org/html/2608.17084v1", "https://arxiv.org/html/2607.10491", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["Does uncertainty-evidence fusion generalize beyond multi-source retrieval to agent self-monitoring?"]
---

# Source-aware uncertainty routing decides when an agent should answer, abstain, or escalate

Agent synthesis

Uncertainty should change what an agent does, not just what it reports. According to [[notes-on-uncertainty-aware-decision-making-in-multimodal-large-language-models-a-survey-of-sources|the uncertainty-aware decision-making survey]], uncertainty enters an agent through distinct sources: sensory ambiguity, grounding failure, language-prior dominance, reasoning instability, answerability, and shift. A single confidence number erases that decomposition and forces one action for all of them.

Each source maps to a distinct action: degraded input calls for a better input or perception tool, missing evidence calls for IDK or clarification, unstable reasoning calls for self-checking, conflicting modalities call for retrieval, and high-risk shift calls for escalation. Calibration and risk control attach these actions to an explicit operating point, and the survey evaluates behavior under uncertainty rather than confidence quality alone.

The fusion logic of [[uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal|the evidence-fusion evergreen]] turns unresolved disagreement into an abstain signal inside a retrieval step. The survey widens that idea into a whole-agent policy: the abstain decision becomes one node in a source-aware pipeline, not a prompt detail. Grounding narrows the knowledge gap; uncertainty-aware routing decides when an answer is safe to commit (see: [[uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal|uncertainty-evidence fusion turns source disagreement into an abstain signal]]).

Build the pipeline so uncertainty is decomposed by source, routed to the action that source calls for, and evaluated on action quality.

## Where it comes from

- [[notes-on-uncertainty-aware-decision-making-in-multimodal-large-language-models-a-survey-of-sources|Uncertainty-Aware Decision Making in Multimodal Large Language Models: A Survey of Sources, Signals, Calibration, and Actions]]

## What this builds on

- [[uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal|Uncertainty-evidence fusion turns source disagreement into an abstain signal]]
