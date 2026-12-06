---
title: "Golden dataset"
---

A golden dataset is a curated collection of real production inputs paired with reviewed expected outputs, held out from training and run as a regression gate in CI/CD before deploys.

**Type:** Dataset  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/golden-sets-built-from-production-traffic-beat-benchmarks-built-from-imagined-edge-cases|Golden sets built from production traffic beat benchmarks built from imagined edge cases]] — "A golden dataset is a curated collection of real production inputs paired with reviewed expected outputs, versioned in Git and run before every deploy"
- [[Source Notes/notes-on-ai-agent-regression-testing-from-production-failures|Notes on: AI Agent Regression Testing From Production Failures]] — "the test case joins a golden dataset, and the dataset becomes a release gate in CI/CD"
- [[Source Notes/notes-on-building-a-golden-eval-dataset-from-production-traffic|Notes on: Building a Golden Eval Dataset from Production Traffic]] — "A golden dataset is a regression test for behavior, not a benchmark."
- [[Source Notes/notes-on-continuous-llm-evaluation-a-practical-guide-for-production-teams-mlflow|Notes on: Continuous LLM Evaluation: A Practical Guide for Production Teams \| MLflow]] — "Airbnb runs virtual judges against a golden dataset, measures agreement with human labels"
- [[Evergreen Notes/production-failures-not-synthetic-prompts-build-the-living-regression-dataset|Production failures, not synthetic prompts, build the living regression dataset]] — "the test case joins a curated golden dataset"

## Relations

- depends on [[Entities/Method/trace|TRACE]] — "a failure becomes a trace, the trace becomes a test case, the test case joins a curated golden dataset" ([[Evergreen Notes/production-failures-not-synthetic-prompts-build-the-living-regression-dataset|Production failures, not synthetic prompts, build the living regression dataset]])
- part of [[Entities/Tool/ci-cd|CI/CD]] — "the test case joins a golden dataset, and the dataset becomes a release gate in CI/CD" ([[Source Notes/notes-on-ai-agent-regression-testing-from-production-failures|Notes on: AI Agent Regression Testing From Production Failures]])
- depended on by [[Entities/Concept/ci-cd-release-gate|CI/CD release gate]] — "the golden dataset becomes a CI/CD release gate" ([[Evergreen Notes/production-failures-not-synthetic-prompts-build-the-living-regression-dataset|Production failures, not synthetic prompts, build the living regression dataset]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
