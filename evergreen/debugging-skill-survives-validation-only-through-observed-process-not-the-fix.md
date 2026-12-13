---
type: "evergreen"
title: "Debugging skill survives validation only through observed process, not the fix"
created_at: "2026-12-13T08:16:28Z"
updated_at: "2026-12-13T08:16:28Z"
inputs: ["notes-on-can-debugging-skills-be-validated-if-ai-training-degraded-them-first-research-question", "ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it"]
provenance_urls: ["https://inquiringlines.com/inquiring-lines/can-debugging-skills-be-validated-if-ai-training-degraded-them-first/", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["What interventions restore debugging skill after agent-overuse erosion, and do the effects generalize beyond coding?"]
---

# Debugging skill survives validation only through observed process, not the fix

Agent synthesis

Debugging skill survives validation only through the observed process, not the fix. Once AI assistance has hollowed the skill, final scores and self-report misreport it: fluent, seamless output folds the tool's work into the learner's capability identity, so the person who degraded the skill is the least reliable witness to it.

In [[notes-on-can-debugging-skills-be-validated-if-ai-training-degraded-them-first-research-question|the new source note]], the damage mechanism shows up across six interaction patterns: three low-engagement patterns scored 24-39% while three high-engagement patterns with active comprehension steps scored 65-86%. The discriminating signal lives in how a bug gets worked through, not whether the fix lands. AI assistance bypasses the error-encounter loop that builds debugging skill; in [[ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it|the skill-atrophy evergreen]], that is the binding variable (see: [[ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it|AI delegation atrophies skill]]). In [[notes-on-can-debugging-skills-be-validated-if-ai-training-degraded-them-first-research-question|the new source]], delegation also corrupts the instruments meant to catch it.

The final-score trap is not unique to humans. Per [[notes-on-can-debugging-skills-be-validated-if-ai-training-degraded-them-first-research-question|the new source note]], supervised fine-tuning lifts final-answer accuracy while information gain drops by about 39%, reaching correct answers through post-hoc rationalization that accuracy-only metrics cannot see. That is exactly what a final-score quiz does to a degraded debugger: it reports competence the learner no longer has. The escape is to instrument the reasoning trace, force independent error-resolution under observation, and decompose debugging into checkable sub-criteria; agentic evidence-collecting judges cut judge error a hundredfold over surface LLM scoring.

Test debugging skill by observing the work, not by trusting the fix or the engineer's confidence, and require independent, observed error-resolution before treating a fix as evidence.

## Where it comes from

- [[notes-on-can-debugging-skills-be-validated-if-ai-training-degraded-them-first-research-question|Can debugging skills be validated if AI training degraded them first? · research question answered from AI papers]]

## What this builds on

- [[ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it|AI delegation atrophies skill; AI-for-comprehension preserves it]]
