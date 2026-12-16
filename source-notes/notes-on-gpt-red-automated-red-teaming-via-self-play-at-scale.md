---
type: "source-note"
title: "Notes on: GPT-Red: Automated Red Teaming via Self-Play at Scale"
raw: "gpt-red-automated-red-teaming-via-self-play-at-scale"
url: "https://arxiv.org/abs/2607.26115"
created_at: "2026-12-16T00:02:51Z"
updated_at: "2026-12-16T00:02:51Z"
---

# Notes on: GPT-Red: Automated Red Teaming via Self-Play at Scale

- Source: [[gpt-red-automated-red-teaming-via-self-play-at-scale]]
- Link: <https://arxiv.org/abs/2607.26115>

## What it says

GPT-Red is an automated red-teaming agent trained to discover novel prompt injection attacks against frontier LLMs. The authors use it to adversarially train GPT-5.6, the most robust model they have to date. The agent is trained with a scalable self-play algorithm: it attacks a diverse population of simultaneously-trained defender agents, in realistic red-teaming environments, on compute the authors call the single-largest LLM safety training run ever documented.

## Claims drawn from this source

- **GPT-Red is trained to discover novel prompt injection attacks.** The model is tasked with attacking a diverse population of simultaneously-trained defender agents, and is trained on realistic red-teaming environments.
- **GPT-Red reliably breaks earlier frontier models.** It excels at red-teaming: it reliably breaks past models up to GPT-5.5.
- **GPT-Red finds more successful attacks than human red-teamers.** The paper reports that GPT-Red finds more successful attacks than human red-teamers.
- **GPT-Red generalizes to held-out settings.** It generalizes to held-out environments, defender models, and harnesses.
- **Improved defenders yield stronger red-teamers.** As each new robust GPT model improves, it will provide better learning signal for even stronger red-teamer agents, unlocking a self-improvement flywheel.
