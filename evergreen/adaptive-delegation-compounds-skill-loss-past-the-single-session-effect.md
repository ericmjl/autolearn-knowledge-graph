---
type: "evergreen"
title: "Adaptive delegation compounds skill loss past the single-session effect"
created_at: "2026-12-01T20:04:24Z"
updated_at: "2026-12-16T09:11:14Z"
inputs: ["notes-on-path-dependence-under-adaptive-ai-delegation-oscholar", "ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it", "notes-on-how-ai-impacts-skill-formation"]
provenance_urls: ["https://oscholar.cn/paper/967057", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876", "https://arxiv.org/html/2601.20245v2"]
refutation_status: "untested"
answers_questions: ["Does the skill-atrophy effect from AI delegation grow over weeks of repeated use, or is it a one-shot effect?", "How does the adaptive-delegation skill-loss feedback loop hold in long-horizon training, and which interventions actually stop it?"]
links: [{"to": "ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it", "rel": "extends", "why": "Note A builds on Note B's skill-atrophy/comprehension distinction and adds a feedback-loop mechanism showing how delegation compounds across tasks."}]
---

# Adaptive delegation compounds skill loss past the single-session effect

Agent synthesis

Adaptive delegation compounds skill loss past the single-session effect: each AI-assisted task that looks successful raises the learner's tendency to delegate further, so the harm grows across weeks rather than minutes. The trial behind that loop ([[notes-on-how-ai-impacts-skill-formation|the new source]]) measures one sitting, not weeks of repeated use, and [[notes-on-path-dependence-under-adaptive-ai-delegation-oscholar|the path-dependence note]] adds the weeks-long compounding; neither source measures the loop across a real learning arc, so the long-horizon half of the claim stays an inference rather than an observed outcome.

The mechanism couples latent skill to delegation. In [[notes-on-how-ai-impacts-skill-formation|the new source]], the control group encountered a median of three errors against a median of one for AI users, and the largest quiz gap fell on debugging, the skill needed to supervise AI-written code. The high-scoring patterns (conceptual inquiry, hybrid code-explanation, generation-then-comprehension) averaged 65% or higher and stayed cognitively engaged; the low-scoring patterns (AI delegation, progressive reliance, iterative debugging) averaged under 40%. Time spent composing queries and reading generated code is what forced thinking, and agentic tools that skip composing would widen the gap.

The honest boundary is the measurement. [[notes-on-how-ai-impacts-skill-formation|The new source]] is a one-hour, one-library, single-assistant study, with no longitudinal follow-up and no real-world adoption data, so the feedback-loop story is a mechanism consistent with the data rather than a measured outcome. Learning modes (ChatGPT Study Mode, Claude Code Explanatory), conceptual inquiry instead of full delegation, and error-encounter practice are the interventions named there, and none of them has been measured over months of use.

Measure independent skill directly rather than assisted speed, cap reliance on new-skill work, require an explanation or a conceptual query before delegating, and treat any long-horizon skill-loss claim as open until longitudinal evidence exists (see: [[ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it|the skill-atrophy note]]).

## Where it comes from

- [[notes-on-path-dependence-under-adaptive-ai-delegation-oscholar|Path Dependence under Adaptive AI Delegation | Oscholar]]
- [[notes-on-how-ai-impacts-skill-formation|How AI Impacts Skill Formation]]

## What this builds on

- [[ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it|AI delegation atrophies skill; AI-for-comprehension preserves it]]

## How it relates

- Extends [[ai-delegation-atrophies-skill-ai-for-comprehension-preserves-it|AI delegation atrophies skill; AI-for-comprehension preserves it]]: Note A builds on Note B's skill-atrophy/comprehension distinction and adds a feedback-loop mechanism showing how delegation compounds across tasks.
