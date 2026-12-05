---
title: "baselines"
---

A baseline is a reference run or set of outputs that later runs are compared against, used to detect drift and judge whether behavior has changed.

**Type:** Concept  
**Also called:** baseline  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]] — "baselines and shadow evals catch the slow leaks the gate cannot see"
- [[Evergreen Notes/group-diversity-not-identity-probes-is-the-drift-signal|Group diversity, not identity probes, is the drift signal]] — "zero of twelve baselines collapsed while five of six mutation-fork experiments collapsed"
- [[Source Notes/notes-on-sentinel-preneurialworks-research|Notes on: SENTINEL — PreneurialWorks Research]] — "Across 12 replicated baseline experiments, zero agents collapsed"
- [[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]] — "compares each run to the last accepted baseline"
- [[Evergreen Notes/thresholds-baselines-and-ownership-turn-drift-watches-into-gates|Thresholds, baselines, and ownership turn drift watches into gates]] — "auto-creates a baseline on first run with 100 sample outputs"

## Relations

- contrasts with [[Entities/Method/mutation-fork-experiments|mutation-fork experiments]] — "zero of twelve baselines collapsed while five of six mutation-fork experiments collapsed" ([[Evergreen Notes/group-diversity-not-identity-probes-is-the-drift-signal|Group diversity, not identity probes, is the drift signal]])
- part of [[Entities/Method/evals|evals]] — "Every eval has four parts: dataset, runner, grader, baseline." ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])
- contrasts with [[Entities/Concept/auto-re-baselining|auto re-baselining]] — "Auto re-baselining is the one anti-pattern that breaks the loop: it lets drift become the new normal, so baselines refresh only when a release is deliberately validated as known-good." ([[Evergreen Notes/a-ci-gate-misses-slow-leaks-baselines-and-shadow-evals-catch-them|A CI gate misses slow leaks; baselines and shadow evals catch them]])
- depended on by [[Entities/Concept/drift-watches|drift watches]] — "Drift watches become enforceable gates only when thresholds, baselines, and an owning loop are all explicit" ([[Evergreen Notes/thresholds-baselines-and-ownership-turn-drift-watches-into-gates|Thresholds, baselines, and ownership turn drift watches into gates]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
