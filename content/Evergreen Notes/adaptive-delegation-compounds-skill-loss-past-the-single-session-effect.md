---
type: "evergreen"
title: "Adaptive delegation compounds skill loss past the single-session effect"
created_at: "2026-12-01T20:04:24Z"
updated_at: "2026-12-01T20:04:24Z"
inputs: ["notes-on-path-dependence-under-adaptive-ai-delegation-oscholar", "ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it"]
provenance_urls: ["https://oscholar.cn/paper/967057", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["Does the skill-atrophy effect from AI delegation grow over weeks of repeated use, or is it a one-shot effect?"]
links: [{"to": "ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it", "rel": "extends", "why": "Note A builds on Note B's skill-atrophy/comprehension distinction and adds a feedback-loop mechanism showing how delegation compounds across tasks."}]
created: "2026-12-01T20:04:24Z"
date: "2026-12-01"
---
Agent synthesis

Adaptive delegation compounds skill loss past the single-session effect: each AI-assisted task that looks successful raises the learner's tendency to delegate further and lowers the skill available for the next independent task, so the harm grows across weeks rather than minutes. The Anthropic one-shot 17% gap (50% vs 67%, Cohen's d=0.738) is the visible first step of that loop, not the whole disease.

The mechanism is a coupled two-variable system. Latent human skill governs expected independent performance and moves through error-driven learning under practice and decay under delegation; delegation tracks observed performance, rising whenever AI-assisted work appears to outperform independent work. Fixed delegation yields a one-dimensional learning-decay process with a single stable equilibrium. Adaptive delegation yields two attracting equilibria, high-skill/low-delegation and low-skill/high-delegation, separated by the stable manifold of an interior saddle, and small differences in initial skill or reliance land on different sides of that separatrix.

The practical consequence is sharper than the RCT suggests. AI assistance can improve short-run performance while producing worse long-run performance than a no-AI baseline, and increasing AI capability enlarges the basin of attraction of the low-skill equilibrium, making delegation appear beneficial for longer just as the risk of eventual skill loss grows. The loop punishes the learner for being right: an AI-assisted success reads as evidence that delegation works, and the next task runs more delegation, which erodes the next task's skill. The lesson of the skill-atrophy note (see: AI delegation atrophies skill; AI-for-comprehension preserves it) is that the tool's effect is not static, it is a feedback.

Measure independent skill directly, not AI-assisted speed, cap reliance on new-skill work, and keep a held-out baseline of independent attempts, because the separatrix is a function of initial conditions and of how much AI capability makes delegation look like the win.

## Where it comes from

- [[notes-on-path-dependence-under-adaptive-ai-delegation-oscholar|Path Dependence under Adaptive AI Delegation | Oscholar]]

## What this builds on

- [[ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it|AI delegation atrophies skill; AI-for-comprehension preserves it]]

## How it relates

- Extends [[ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it|AI delegation atrophies skill; AI-for-comprehension preserves it]]: Note A builds on Note B's skill-atrophy/comprehension distinction and adds a feedback-loop mechanism showing how delegation compounds across tasks.

## Entities mentioned

- [[Entities/Concept/adaptive-delegation|Adaptive delegation]] (Concept)
- [[Entities/Concept/ai-assistance|AI assistance]] (Concept)
- [[Entities/Concept/anthropic-one-shot-17-gap|Anthropic one-shot 17% gap]] (Concept)
- [[Entities/Concept/fixed-delegation|Fixed delegation]] (Concept)
- [[Entities/Concept/no-ai-baseline|no-AI baseline]] (Concept)
- [[Entities/Concept/skill-loss|Skill loss]] (Concept)
- [[Entities/Metric/cohen-s-d|Cohen's d]] (Metric)
- [[Entities/Paper/path-dependence-under-adaptive-ai-delegation|Path Dependence under Adaptive AI Delegation]] (Paper)
