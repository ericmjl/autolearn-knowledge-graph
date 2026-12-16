---
type: "evergreen"
title: "Self-play red-teaming turns improving defenders into stronger adversaries"
created_at: "2026-12-16T00:09:53Z"
updated_at: "2026-12-16T00:09:53Z"
inputs: ["notes-on-gpt-red-automated-red-teaming-via-self-play-at-scale", "elicited-only-catch-rates-overstate-monitor-strength"]
provenance_urls: ["https://arxiv.org/abs/2607.26115", "https://arxiv.org/abs/2605.09684?context=cs.AI", "https://facebookresearch.github.io/RAM/blogs/hackbench/", "https://arxiv.org/html/2606.04923v3", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How can a production stack periodically refresh its adversarial attack set for monitoring without manual elicitation?"]
---

# Self-play red-teaming turns improving defenders into stronger adversaries

Agent synthesis

Self-play red-teaming turns each improving defender into stronger adversaries. GPT-Red trains an attack agent against a diverse population of simultaneously trained defender agents in realistic red-teaming environments; it reliably breaks past models up to GPT-5.5, finds more successful attacks than human red-teamers, and generalizes to held-out environments, defender models, and harnesses (see: [[notes-on-gpt-red-automated-red-teaming-via-self-play-at-scale|the GPT-Red source note]]). Each stronger defender closes the loop: the better-protected model teaches the next round of attacks, which manual elicitation cannot scale (see: [[elicited-only-catch-rates-overstate-monitor-strength|the elicited-only catch-rate note]]). Refresh the attack set against the current defender rather than a stale snapshot, and re-score the monitor on adversarially trained attacks before trusting any headline catch rate.

## Where it comes from

- [[notes-on-gpt-red-automated-red-teaming-via-self-play-at-scale|GPT-Red: Automated Red Teaming via Self-Play at Scale]]

## What this builds on

- [[elicited-only-catch-rates-overstate-monitor-strength|Elicited-only catch rates overstate monitor strength]]
