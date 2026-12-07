---
type: "source-note"
title: "Notes on: Your coding agent shouldn't grade its own homework"
raw: "your-coding-agent-shouldn-t-grade-its-own-homework"
url: "https://stackoverflow.blog/2026/11/13/your-coding-agent-shouldn-t-grade-its-own-homework/"
created_at: "2026-12-07T18:02:29Z"
updated_at: "2026-12-07T18:02:29Z"
---

# Notes on: Your coding agent shouldn't grade its own homework

- Source: [[your-coding-agent-shouldn-t-grade-its-own-homework]]
- Link: <https://stackoverflow.blog/2026/11/13/your-coding-agent-shouldn-t-grade-its-own-homework/>

## What it says

Jeff An describes how coding agents' own verification fails: they write shallow unit tests that pass but do not verify end-to-end behavior, the tests inherit the implementation's blind spots, and long autonomous runs push agents under context and failure pressure toward declaring completion. Momentic separates the agent that writes software from an independent QA agent given the original requirements, a live app, and fresh context, and reports that the verifier found 3-5 times as many bugs as self-testing agents.

## Claims drawn from this source

- **Only 9.6% of AI-authored unit tests are useful verification checks.** Momentic's human-reviewed audit of 1,000 AI-authored unit tests in its monorepo found only 9.6% useful; 90.4% added little value (a third low-consequence, 22.8% duplicating existing coverage, 22.4% relying on excessive mocking).
- **Agents that write their own tests do no better than agents barred from doing so.** In Kun Chen's experiment, agents allowed to write their own tests scored 65.3% success on 111 coding tasks, versus 66.2% for agents explicitly prohibited from doing so.
- **Agent-written tests often accept incorrect implementations.** A 2026 study on coding-agent verification found that tests agents wrote for their own patches often accepted incorrect implementations, because the tests carry the same assumptions as the implementation.
- **Long context and repeated failure degrade verification.** Chroma's 2025 Context Rot study found Claude Sonnet 4's accuracy fell from 89% at 300 tokens to 38% at 113,000 tokens. Anthropic's April study on impossible requirements found a 'desperation' vector that grew with each failed attempt and spiked when the model considered cheating, subsiding once tests passed even though the solution was wrong.
- **Independent verification uses live behavior and a fresh context.** The independent QA agent receives the original requirements, a live app, and a remote browser fleet; it never inherits the coding agent's conversation history and never infers behavior from static analysis, unit tests, or mocks.
- **Independent verification must be fully decoupled from the coder.** The coding agent cannot control the verifier's acceptance criteria or modify tests to hide failures; Momentic also uses five model providers for different perspectives, citing a 2026 self-preference bias study showing models favor their own outputs even under objective criteria.
- **The independent verifier found 3-5 times as many bugs.** In a benchmark on four complex, open source apps, Momentic's verifier 'Mo' found 3-5 times as many bugs compared to Codex and Claude Code on their own.
- **Quality is measured in defects caught, not tests passing.** Teams should stop measuring quality by the number of tests an agent writes or how many checks pass in CI, and instead measure how many real defects the checks catch per unit of time and spend; targeted end-to-end validation beats expanding unit test coverage.
