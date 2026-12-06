---
title: "CI gate"
---

CI gate is a pre-merge check that runs evaluations on pull requests and blocks merges when quality drops below a configured threshold.

**Type:** Method  
**Also called:** CI gates  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]] — "Faithfulness runs offline as an experiment with a CI gate that fails a pull request when scores regress"
- [[Source Notes/notes-on-agent-observability-the-complete-guide-for-2026-articles-braintrust|Notes on: Agent observability: The complete guide for 2026 - Articles - Braintrust]] — "**CI gates enforce quality before release.** A GitHub Action runs evals on every pull request and blocks merges that drop quality below a configured threshold."
- [[Source Notes/notes-on-continuous-llm-evaluation-a-practical-guide-for-production-teams-mlflow|Notes on: Continuous LLM Evaluation: A Practical Guide for Production Teams \| MLflow]] — "CI gates should fail on calibrated, user-harm scorers compared per-scorer against a baseline."
- [[Evergreen Notes/purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|Purpose-built small evaluators make product-specific evals run on every transaction]] — "lets a benchmark-beating build pass the CI gate"
- [[Evergreen Notes/quarantine-and-attribution-turn-flaky-judge-scores-into-named-failure-layers|Quarantine and attribution turn flaky judge scores into named failure layers]] — "the CI gate is the agent loop that consumes its result"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
