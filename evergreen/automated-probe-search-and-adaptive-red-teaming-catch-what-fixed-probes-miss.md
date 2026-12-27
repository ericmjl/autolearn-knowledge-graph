---
type: "evergreen"
title: "Automated probe search and adaptive red-teaming catch what fixed probes miss"
created_at: "2026-12-27T14:14:45Z"
updated_at: "2026-12-27T14:14:45Z"
inputs: ["notes-on-prod-ready-probes-for-gemini", "probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix"]
provenance_urls: ["https://www.emergentmind.com/papers/2601.11516", "https://learnmechinterp.com/topics/probes-in-production/", "https://arxiv.org/html/2506.10805v1", "https://openai.com/index/how-we-detect-frontier-model-misalignment/", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors"]
refutation_status: "untested"
answers_questions: ["When activation probes miss hacks or get attacked, what backstops does a production monitoring cascade actually keep?"]
---

# Automated probe search and adaptive red-teaming catch what fixed probes miss

Agent synthesis

Probes plus a fixed fallback cannot hold against adaptive attackers; the production answer is automated architecture search plus routine adaptive red-teaming.

The cheap path is the cascade. A probe runs on all traffic, routes the uncertain band to a prompted LLM at roughly 1/50th the cost with under 10 percent deferral, and beats either component alone. In [[notes-on-prod-ready-probes-for-gemini|the new source note]], that cascade ships in user-facing Gemini instances, with MultiMax and Max-of-Rolling-Means attention holding long-context recall honest. Training probes on million-token inputs costs about 22x more, so the fix lives in the aggregation layer, not the training data. In [[probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|the aggregation note]], the same move cuts long-context false negatives from 87.9 percent to 1.7-3.0 percent with short-context training kept intact.

What the fixed cascade cannot price is adaptation. Attackers that learn the defenses defeat any single probe design, and no one design wins everywhere. In [[notes-on-prod-ready-probes-for-gemini|the new source note]], AlphaEvolve automates both halves of that loop, searching for probe architectures that beat baselines at bootstrap probability above 0.95 and generating adaptive attacks for testing. Threshold tuning with a weighted error that heavily penalizes overtriggering on benign inputs keeps false alarms cheap, and the audit trail of probe decisions plus cascading outcomes gives a paper trail for the compliance record.

The measured, re-tuned cascade is a filter, not a gate: pair the cascade with automated architecture search and adaptive red-teaming, and keep the probe inside a broader defense-in-depth strategy rather than a single tuned layer.

## Where it comes from

- [[notes-on-prod-ready-probes-for-gemini|Prod-Ready Probes for Gemini]]

## What this builds on

- [[probe-recall-collapses-under-sequence-length-drift-aggregation-architecture-is-the-fix|Probe recall collapses under sequence-length drift; aggregation architecture is the fix]]
