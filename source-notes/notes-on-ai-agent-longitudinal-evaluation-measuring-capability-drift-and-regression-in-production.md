---
type: "source-note"
title: "Notes on: AI Agent Longitudinal Evaluation: Measuring Capability Drift and Regression in Production | Zylos Research"
raw: "ai-agent-longitudinal-evaluation-measuring-capability-drift-and-regression-in-production"
url: "https://zylos.ai/research/2026-04-14-ai-agent-longitudinal-evaluation-production-regression/"
created_at: "2026-12-22T19:02:15Z"
updated_at: "2026-12-22T19:02:15Z"
---

# Notes on: AI Agent Longitudinal Evaluation: Measuring Capability Drift and Regression in Production | Zylos Research

- Source: [[ai-agent-longitudinal-evaluation-measuring-capability-drift-and-regression-in-production]]
- Link: <https://zylos.ai/research/2026-04-14-ai-agent-longitudinal-evaluation-production-regression/>

## What it says

Longitudinal evaluation measures agent capability across time instead of at a single point, treating quality as a time-varying signal rather than a fixed property certified at release. The article lays out the failure modes of point-in-time evaluation (silent model drift, prompt regression vs drift, cascading drift across multi-step chains, and unmeasured capability growth), the four-layer evaluation stack (regression suites with CI gates, a three-trigger cadence of commit, schedule, and event triggers, production monitoring with feedback loops, and LLM-as-judge calibration over time), and practical patterns (golden dataset lifecycle, model pinning vs floating, canary protocol, pass@k/pass^k, and a weekly-monthly-quarterly organizational cadence).

## Claims drawn from this source

- **Point-in-time benchmarks hide drift.** A Stanford/UC Berkeley study documented GPT-4 accuracy dropping from 84% to 51% between March and June 2023 with no communicated version change.
- **Gradual human-override rate is a leading indicator.** A human override rate climbing from 5% to 12% over two weeks typically precedes a system-level quality incident within the following week, giving roughly seven days to investigate.
- **Prompt regression is distinct from prompt drift.** Regression is caused by a deliberate edit and is detectable with pre/post comparison and a CI gate; drift occurs with no edit, as input distributions shift (e.g., a support bot receiving multilingual inputs).
- **Multi-step chains cascade.** Changing a retrieval prompt alters the context for a downstream generation prompt, changing a component that was never touched; agents are coupled through the context window, not modular like traditional software.
- **Three trigger layers run together.** Commit-triggered fast regression suites (50-100 tests) gate PRs; schedule-triggered daily/weekly runs catch invisible upstream changes; event-triggered runs activate on production signals like error spikes and feedback drops.
- **Production feedback loops compound quality.** Failed live interactions get captured, labeled, and added to the regression suite with one operation, turning evaluation into an iterative cycle rather than a quarterly checkpoint.
- **The judge is its own instrument.** The production standard is a Spearman correlation of 0.80+ with human evaluators, maintained by monthly recalibration against human-labeled examples and by ensemble judging.
- **Cadence is organizational, not just technical.** Weekly quick health checks on latency, cost, and error rates; monthly deep dives on goal fulfillment, satisfaction, and judge calibration; quarterly regression sweeps compared against a six-month-prior baseline to catch compound drift like 0.5% per week over 12 weeks (6% total loss).
- **Pass^k reveals consistency drift.** An agent whose pass@1 is stable at 85% but whose pass^3 falls from 70% to 55% over a month is becoming less consistent even though its average success rate is unchanged.
