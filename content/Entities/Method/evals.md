---
title: "evals"
---

Evals are a technique that run a real system on a fixed dataset, score every result, and compare each run to the last accepted baseline, and can score the full interaction rather than just the final answer.

**Type:** Method  
**Also called:** eval  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Source Notes/notes-on-evaluation-how-do-you-know-any-of-this-is-working|Notes on: Evaluation: how do you know any of this is working?]] — "Match the eval to the blast radius."
- [[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]] — "An eval is a quality thermometer, not a pass/fail smoke detector: it runs a real system on a fixed dataset, scores every result, and compares each run to the last accepted baseline."
- [[Evergreen Notes/specification-gaming-lives-in-the-criteria-not-the-algorithm|Specification gaming lives in the criteria, not the algorithm]] — "Catching the gap needs evals that score the full interaction, not just the final answer"
- [[Evergreen Notes/wiki-linting-is-the-knowledge-base-analog-of-evals|Wiki linting is the knowledge-base analog of evals]] — "Periodic wiki linting plays for a knowledge base the same role that evals play for a product"

## Relations

- contrasts with [[Entities/Concept/pass-fail-smoke-detector|pass/fail smoke detector]] — "An eval is a quality thermometer, not a pass/fail smoke detector" ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])
- contrasts with [[Entities/Method/unit-tests|unit tests]] — "Evals catch trade-offs hidden behind green unit tests." ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])
- contrasts with [[Entities/Concept/vibe-checks|vibe checks]] — "product-specific evals, not vibe checks or generic benchmarks, are what keep a product healthy" ([[Evergreen Notes/wiki-linting-is-the-knowledge-base-analog-of-evals|Wiki linting is the knowledge-base analog of evals]])
- has part [[Entities/Method/b-testing|A/B testing]] — "Evals are product-specific checks run on a cadence, from fast unit tests on every change to human/model eval and A/B testing at higher cost" ([[Evergreen Notes/wiki-linting-is-the-knowledge-base-analog-of-evals|Wiki linting is the knowledge-base analog of evals]])
- has part [[Entities/Concept/baselines|baselines]] — "Every eval has four parts: dataset, runner, grader, baseline." ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])
- has part [[Entities/Concept/dataset|dataset]] — "Every eval has four parts: dataset, runner, grader, baseline." ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])
- has part [[Entities/Concept/grader|grader]] — "Every eval has four parts: dataset, runner, grader, baseline." ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])
- has part [[Entities/Concept/runner|runner]] — "Every eval has four parts: dataset, runner, grader, baseline." ([[Source Notes/notes-on-what-we-learned-evaluating-an-llm-classifier-and-a-code-parser-against-their-previous|Notes on: What we learned evaluating an LLM classifier and a code parser against their previous results \| Endor Labs]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
