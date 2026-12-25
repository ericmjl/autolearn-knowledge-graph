---
type: "source-note"
title: "Notes on: Dissent: Breaking False Consensus in Multi-Agent Debate via Evidence-Grounded Adaptive Control"
raw: "dissent-breaking-false-consensus-in-multi-agent-debate-via-evidence-grounded-adaptive"
url: "https://arxiv.org/html/2612.03780v1"
created_at: "2026-12-25T16:03:06Z"
updated_at: "2026-12-25T16:03:06Z"
---

# Notes on: Dissent: Breaking False Consensus in Multi-Agent Debate via Evidence-Grounded Adaptive Control

- Source: [[dissent-breaking-false-consensus-in-multi-agent-debate-via-evidence-grounded-adaptive]]
- Link: <https://arxiv.org/html/2612.03780v1>

## What it says

Dissent is an evidence-grounded adaptive multi-agent debate paradigm that controls the debate process instead of only the final answer. It grounds every agent argument in explicit evidence and citations, steers isolated agents to keep independent judgment instead of conforming to a majority, and stops the debate when evidence stops being novel rather than at a fixed round limit or a verbal consensus. The authors run three agents in a circular architecture from the same Llama-3.1-Chat model with asymmetric context and at most five rounds, and show that conventional termination methods over-use fixed rounds, judge-based processors, and consensus rules, each of which fails on hallucination-prone tasks.

## Claims drawn from this source

- **Fixed, judge, and consensus termination each fail on a distinct axis.** Fixed-round methods Du et al. (2023); Chan et al. (2024); Cui et al. (2026) adopt a pre-defined round budget regardless of problem difficulty; judge-based methods (Liang et al., 2024; Chen et al., 2024c) add another agent that costs compute and can be biased; consensus-based termination (Yin et al., 2023; Chen et al., 2024a; Chen et al., 2024b; Zeng et al., 2025) is computationally cheap but mistake agreement for meaningful convergence.
- **Sycophancy and conformity suppress dissent and drive isolated agents to the wrong majority.** Interactive hallucination, manifesting as sycophancy (Sharma et al., 2023) and conformity (Zhu et al., 2025), lets minority agents assimilate and propagate error into false consensus, and once that occurs, MAD can underperform single-agent chain-of-thought reasoning.
- **Evidence Citation Augmentation grounds arguments and traces hallucination propagation.** Each agent must provide its reasoning, answer, supporting evidence, and citations to the agents whose arguments it draws on; evidence comes from internal knowledge or contextual arguments, with external evidence incorporated when available. The structure improves reasoning traceability and anchors claims against unsupported hallucinations.
- **Adaptive termination stops at evidence saturation, not a round budget.** ECA evidence is encoded with a frozen OPT-2.7B model; novelty is detected by maximum cosine similarity against the evidence pool at a threshold tau (0.85 reference). A patience parameter p counts consecutive turns without novel evidence; once the counter reaches p, the turn is the Evidence Collapse Point (ECP) and the final prediction is a majority vote over answers before ECP. A lower threshold (0.80) keeps more evidence novel and extends debate; a patience of one stops over 10% of debates before the first round is complete.
- **Isolation-triggered self-steering injects an activation vector only when an agent diverges from the contextual majority.** An agent is isolated when it changes its previous answer to diverge from the visible consensus among other agents; assimilation is the opposite. Dissent extracts up to 25 self-contrastive pairs from debate trajectories of the same frozen model (positive and nearest-turn negative examples) and applies steering only when isolation is detected, inside the pre-ECP region.
- **Dissent beats conventional termination methods with at most 25 self-steering examples.** On CSQA, Dissent reaches 72.98 versus Last's 65.78 (seven-point gain); on LIAR-Raw, 24.40 versus 20.60. It extends debate past the premature-consensus stopping point and achieves higher termination rates: consensus termination falls back to full-trajectory voting about 12 percentage points more often yet achieves lower accuracy.
- **Lengthy external evidence exhausts the context window and is the dominant failure mode.** At most five rounds are possible per debate; most failures observed with external evidence are lengthy passages that fill the context window before a valid answer can be generated. Retrieval as the source of failure dominates: 36 of 52 error cases contain problematic evidence.
