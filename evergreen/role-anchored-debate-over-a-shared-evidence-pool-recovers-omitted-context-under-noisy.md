---
type: "evergreen"
title: "Role-anchored debate over a shared evidence pool recovers omitted context under noisy retrieval"
created_at: "2026-12-13T04:15:16Z"
updated_at: "2026-12-13T04:15:16Z"
inputs: ["notes-on-debating-the-unspoken-role-anchored-multi-agent-reasoning-for-half-truth-detection", "multi-agent-debate-amplifies-latent-hazards-unless-arbitration-anchors-on-evidence-first"]
provenance_urls: ["https://arxiv.org/html/2604.19005", "https://arxiv.org/html/2611.04289v1", "https://www.alphaxiv.org/abs/2504.13079", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["In multi-agent debate, does the evidence-first arbitration discipline hold when retrieval is noisy and the arbiter shares the executors' blind spots?"]
---

# Role-anchored debate over a shared evidence pool recovers omitted context under noisy retrieval

Agent synthesis

Role-anchored debate over a shared evidence pool is what recovers omitted context when retrieval is noisy. A pro-con split forces agents to argue for or against a position, and it cannot ask what is missing. The mechanism that surfaces omissions assigns complementary expertise roles, shares one incomplete evidence pool across every debater, and lets a neutral Judge stop the debate on calibrated margins.

In [[notes-on-debating-the-unspoken-role-anchored-multi-agent-reasoning-for-half-truth-detection|the RADAR paper]], both debaters reason over the same pool, so their conclusions diverge because of how they reason, not because of what they saw. Under retrieved evidence the multi-agent version reaches 77.7 accuracy and 63.3 macro-F1, up 19.3 accuracy points and 12.3 macro-F1 points over the single-agent variant, with half-true F1 up 15 and false F1 up 17.4. Under gold evidence it reaches 83.6 accuracy and 70.8 macro-F1, up 14.9 accuracy points and 8.4 macro-F1 points. Expertise pairing beats position pairing under noisy retrieval (62.3 vs 56.4 macro-F1), two debaters beat three (64.0 accuracy, 62.8 macro-F1, with true F1 dropping to 30.0 when a third joins), and debate peaks at three rounds before declining at four. The dual-threshold stop gates the round count on stop margin and verdict confidence rather than on elapsed rounds, cutting average token usage by about 15% on LLaMA3-8B-Instruct without losing accuracy.

According to [[multi-agent-debate-amplifies-latent-hazards-unless-arbitration-anchors-on-evidence-first|the sampled hazards note]], shared visibility of transcripts carrying authority cues and majority pressure can lift unsafe adoption to 100.0%, suppress minority views, and collapse the arbiter (76.0% parse failure) instead of recovering. In [[notes-on-debating-the-unspoken-role-anchored-multi-agent-reasoning-for-half-truth-detection|the RADAR paper]], that discipline lands as mechanics: shared grounding removes the information shortcut, complementary roles give the arbiter a second pair of eyes rather than a third opinion, and the stop gate keeps a fourth round from wasting tokens on a claim already settled. According to [[notes-on-debating-the-unspoken-role-anchored-multi-agent-reasoning-for-half-truth-detection|the RADAR paper]], the dominant error classes are claim constraint violations (56%), semantic framing instability (30%), and causal attribution errors (10%), so constraint tracking and stable semantics remain the next bottlenecks.

The binding constraint sits underneath the debate and is not actually in the dialogue. In [[notes-on-debating-the-unspoken-role-anchored-multi-agent-reasoning-for-half-truth-detection|the RADAR paper]], Top-3 retrieval at 11.5% gold-evidence recall yields 54.0 macro-F1 and 47.2 half-true F1, while Top-20 at 32.3% recall yields 67.1 macro-F1. Between Top-5 and Top-10 the recall rises from 16.8% to 25.8% yet accuracy holds flat and macro-F1 dips, so more passages is not the same as better evidence. Start with complementary expertise roles, a neutral arbiter with a calibrated stop, and a retriever whose recall you measure, rather than polarity and round counts.

## Where it comes from

- [[notes-on-debating-the-unspoken-role-anchored-multi-agent-reasoning-for-half-truth-detection|Debating the Unspoken: Role-Anchored Multi-Agent Reasoning for Half-Truth Detection]]

## What this builds on

- [[multi-agent-debate-amplifies-latent-hazards-unless-arbitration-anchors-on-evidence-first|Multi-agent debate amplifies latent hazards unless arbitration anchors on evidence first]]
