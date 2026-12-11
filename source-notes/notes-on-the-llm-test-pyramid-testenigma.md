---
type: "source-note"
title: "Notes on: The LLM Test Pyramid | TestEnigma"
raw: "the-llm-test-pyramid-testenigma"
url: "https://testenigma.com/articles/llm-test-pyramid/"
created_at: "2026-12-11T22:02:27Z"
updated_at: "2026-12-11T22:02:27Z"
---

# Notes on: The LLM Test Pyramid | TestEnigma

- Source: [[the-llm-test-pyramid-testenigma]]
- Link: <https://testenigma.com/articles/llm-test-pyramid/>

## What it says

The LLM Test Pyramid redraws the classic test pyramid for systems with an LLM in the loop. Six layers run from deterministic unit tests up to human spot-checks, and each layer runs on a cadence matched to its cost: cheap layers on every push, mid-priced layers nightly, and expensive end-to-end agent evals at pre-release or manual trigger. The pyramid shape fixes both anti-patterns: a suite of only judge/e2e tests that loses trust, and a suite of only deterministic tests that misses quality regressions.

## Claims drawn from this source

- **Deterministic unit tests belong at the bottom of the pyramid.** Layer 1 tests the code around the LLM call, such as prompt rendering and parsers for JSON, regex, or tool-call schemas, with no model calls, no API key, and no flakiness.
- **Confidence and cost both rise as you climb the layers.** The shape encodes a tradeoff: the cheap layer catches cheap failures on every commit while the expensive layer is reserved for what only it can catch.
- **Component evals and regression harnesses anchor the middle layers.** Layer 2 checks correctness on a golden dataset on every prompt change; layer 3 checks output stability across runs and model versions nightly and on model upgrades.
- **LLM-as-judge evals cover judgment calls, not string matches.** Layer 4 exists for output where correct is a judgment call, such as tone, completeness, and correctness, and runs nightly or on merge to main with two models, making it expensive.
- **End-to-end agent evals run at pre-release, not per merge.** Layer 5 checks full multi-turn tasks with tool use and branching state, and runs as a separate manually triggered or pre-release job because it is the most expensive and slowest layer.
- **Human spot-check samples real traffic weekly.** Layer 6 catches whatever the automated layers are not built to catch, at a weekly sample of real traffic rather than on a commit cadence.
- **Only end-to-end judge tests erode CI trust.** When every check is slow, expensive, and flaky, people stop trusting red CI and start re-running until it is green.
- **Only deterministic tests miss quality regressions.** A pipeline with only unit tests stays fast and green, and a prompt change that makes answers subtly worse ships through.
