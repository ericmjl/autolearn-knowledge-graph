---
type: "evergreen"
title: "Each test scope gets its own eval layer at its own cadence"
created_at: "2026-12-11T22:12:49Z"
updated_at: "2026-12-11T22:12:49Z"
inputs: ["notes-on-the-llm-test-pyramid-testenigma", "test-scopes-mirror-eval-layers"]
provenance_urls: ["https://testenigma.com/articles/llm-test-pyramid/", "https://en.wikipedia.org/wiki/Test", "https://hamel.dev/blog/posts/evals/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do test scopes map onto agent-loop eval layers when a task spans multiple scopes?"]
---

# Each test scope gets its own eval layer at its own cadence

Agent synthesis

Each test scope in an agent task gets its own eval layer, gated at a cadence that matches the layer's cost. In [[notes-on-the-llm-test-pyramid-testenigma|the new source]], the check splits into six layers: deterministic unit tests for prompt rendering and parsing run in milliseconds on every push with no model call; golden-dataset component evals gate every PR that touches a prompt; a snapshot regression harness checks output stability nightly and on model upgrades; LLM-as-judge evals cover semantic quality nightly and on merge to main; end-to-end agent evals run at pre-release as a manually triggered job; a human spot-check reviews a weekly sample of real traffic.

The mapping turns [[test-scopes-mirror-eval-layers|the sampled scope note]] into a schedule. A task that spans unit, component, regression, judge, end-to-end agent, and human review needs a distinct gate per layer rather than one final check after the agent ships, and the cheap layers catch the cheap failures on every commit while the expensive layers catch the expensive failures on a schedule that matches what they cost. The same mapping kills two failure modes: an all-judge suite burns CI trust as people re-run red checks until they are green, and an all-deterministic suite stays fast and green while a prompt change ships subtle quality damage.

Wire each layer as its own job on its own trigger, then gate merges on the cheap layers and reserve the expensive layers for the cadence they justify.

## Where it comes from

- [[notes-on-the-llm-test-pyramid-testenigma|The LLM Test Pyramid | TestEnigma]]

## What this builds on

- [[test-scopes-mirror-eval-layers|Test scopes mirror eval layers]]
