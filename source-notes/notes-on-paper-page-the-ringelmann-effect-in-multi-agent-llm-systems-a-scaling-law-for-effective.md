---
type: "source-note"
title: "Notes on: Paper page - The Ringelmann Effect in Multi-Agent LLM Systems: A Scaling Law for Effective Team Size"
raw: "paper-page-the-ringelmann-effect-in-multi-agent-llm-systems-a-scaling-law-for-effective"
url: "https://huggingface.co/papers/2606.02646"
created_at: "2026-12-08T15:08:18Z"
updated_at: "2026-12-08T15:08:18Z"
---

# Notes on: Paper page - The Ringelmann Effect in Multi-Agent LLM Systems: A Scaling Law for Effective Team Size

- Source: [[paper-page-the-ringelmann-effect-in-multi-agent-llm-systems-a-scaling-law-for-effective]]
- Link: <https://huggingface.co/papers/2606.02646>

## What it says

The Hugging Face paper page for the Ringelmann scaling law argues that nominal agent count is the wrong unit for inference-time multi-agent systems: a team's independent evidence is governed by a two-parameter law R(N) = N_eff/N = 1/(1+c(N-1)N^{-β}), which classifies every configuration into a hard-ceiling, sublinear, or linear regime. The authors fit the functional form to 44 model × task × condition cells at R^2 > 0.99 and find that dense debate of homogeneous agents hits the hard ceiling, and that only architectural diversity escapes it.

## Claims drawn from this source

- **A two-parameter scaling law classifies any multi-agent configuration into three regimes.** R(N) = N_eff/N = 1/(1+c(N-1)N^{-β}), where the regime exponent β classifies any configuration into a hard-ceiling at 1/c (β = 0), a sublinear regime at N^β/c (0 < β < 1), or a linear regime (β ≥ 1).
- **Peer count and rounds enter debate dynamics only through their product kτ.** A mean-field theorem predicts that peer count k and rounds τ during agent debate enter the dynamics only through their product kτ.
- **The law fits every tested condition.** Across 44 (model × task × condition) cells spanning peer debate, self-correction, random-noise placebo, self-consistency, three open-weight families (Qwen, Llama, Ministral) at scales from 7B to 32B, thinking models, heterogeneous teams, and sparse communication, the functional form fits every condition at R^2 > 0.99; only (c, β) shifts.
- **Dense debate hits the hard ceiling on MMLU-Hard.** Thirty dense debating agents produce no more answer diversity than one on MMLU-Hard.
- **On free-form math, dense peer influence collapses the sublinear regime into a hard ceiling.** On free-form math, dense peer influence collapses the answer-level regime from sublinear into hard-ceiling; correctness-level fits remain hard-ceiling throughout.
- **Gains attributed to debate come from re-evaluation, not peer content.** A noise placebo tracks self-correction on free-form math and at 4× scale, so within homogeneous teams the gain commonly attributed to debate comes from re-evaluation, not peer content.
- **A small pilot predicts the large-N ceiling.** A single N ≤ 5 pilot predicts the N = 30 structural ceiling.
- **Only architectural diversity escapes the hard ceiling.** Within the configurations tested, only architectural diversity (heterogeneous teams) lowers c and escapes the hard-ceiling regime; communication-mode interventions do not.
