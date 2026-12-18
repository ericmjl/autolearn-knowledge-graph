---
type: "evergreen"
title: "In-turn diversity scoring catches multi-persona collapse before aggregates move"
created_at: "2026-12-18T21:11:38Z"
updated_at: "2026-12-18T21:11:38Z"
inputs: ["notes-on-beyond-pink-elephants-multi-layer-defense-strategies-for-behavioral-control-in-multi", "structural-coupling-not-model-quality-drives-multi-agent-diversity-collapse", "group-diversity-not-identity-probes-is-the-drift-signal"]
provenance_urls: ["https://gist.github.com/robertdcurrier/c81485c0576ec0183c81746f3555f61d", "https://arxiv.org/abs/2604.18005v2?ref=mail.cyberneticforests.com", "https://preneurial.works/research/sentinel.html", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What monitoring catches structural diversity collapse earlier than per-agent probes: component-level traces, group-level metrics, or sampling?"]
---

# In-turn diversity scoring catches multi-persona collapse before aggregates move

Agent synthesis

A real-time diversity score, computed against the last 10 messages on every turn, catches lexical collapse inside the session rather than after it lands in a dashboard. In [[notes-on-beyond-pink-elephants-multi-layer-defense-strategies-for-behavioral-control-in-multi|the new source]], a three-dimension scorer (N-gram overlap 0.50, formulaic opener detection 0.25, structural similarity 0.25) flags any response below 0.6 and triggers up to 3 rephrase attempts, so a template re-entering the window gets corrected before it compounds. The mechanism: conversation history is implicit few-shot training data, so template reinforcement is a per-turn phenomenon that per-agent probes and aggregate metrics cannot see.

Interaction structure is the collapse's driver, and group diversity is the tripwire in [[structural-coupling-not-model-quality-drives-multi-agent-diversity-collapse|the structural coupling evergreen]]. In [[notes-on-beyond-pink-elephants-multi-layer-defense-strategies-for-behavioral-control-in-multi|the new source]], the scorer does not just alarm, it regenerates the response in-turn. The required monitoring depth also varies with the underlying model: Llama 3 70B needed all five defense layers with a diversity system that triggered regularly, while Claude Opus 4.6 passed every response on first attempt, with vocabulary diversity 4-6x higher and zero echoes. Monitoring is load-bearing for small models and mostly a safety net for frontier ones.

Group-level lexical scoring in the loop, not per-agent probes, is the earlier signal: turn after turn the unique-word ratio is scored against the recent window and the response is re-prompted on breach, catching the 0.67-to-0.10 decay long before an aggregate metric moves. Static keyword suppression is brittle in contrast, because negative instructions backfire (the pink elephant effect) and larger models paraphrase around constraints, so world-building and logit bias cover the two capability ends. Keep the scorer in the loop, tune it to the model's capability, and never trust a single aggregate score to stand in for it (see: [[group-diversity-not-identity-probes-is-the-drift-signal|group diversity, not identity probes, is the drift signal]]).

## Where it comes from

- [[notes-on-beyond-pink-elephants-multi-layer-defense-strategies-for-behavioral-control-in-multi|Beyond Pink Elephants: Multi-Layer Defense Strategies for Behavioral Control in Multi-Persona LLM Conversation Systems]]

## What this builds on

- [[structural-coupling-not-model-quality-drives-multi-agent-diversity-collapse|Structural coupling, not model quality, drives multi-agent diversity collapse]]
- [[group-diversity-not-identity-probes-is-the-drift-signal|Group diversity, not identity probes, is the drift signal]]
