---
type: "source-note"
title: "Notes on: AI Agent Regression Testing: Catch LLM Drift with Baselines"
raw: "ai-agent-regression-testing-catch-llm-drift-with-baselines"
url: "https://invarium.dev/blog/catching-ai-agent-regressions"
created_at: "2026-12-23T23:02:49Z"
updated_at: "2026-12-23T23:02:49Z"
---

# Notes on: AI Agent Regression Testing: Catch LLM Drift with Baselines

- Source: [[ai-agent-regression-testing-catch-llm-drift-with-baselines]]
- Link: <https://invarium.dev/blog/catching-ai-agent-regressions>

## What it says

The authors of Invarium describe behavioral regression testing for AI agents: pin known-good tool behavior as a blessed baseline, then catch drift as a behavior diff inside CI. A LangGraph booking agent that skips the book_table call while still claiming confirmation produces a tool-drop diagnosis (book_table 100% -> 0%) that exact-text tests cannot see. The authors also record an honest null result: a weakened prompt with a cheaper model did not drop search on volatile facts like the current CEO of OpenAI, because well-aligned models stay cautious about time-sensitive facts.

## Claims drawn from this source

- **Behavioral regressions hide behind green string-match tests.** A model upgrade, prompt tweak, or library change shifts agent behavior while every string-match test stays green; the scariest agent bugs come from a model upgrade, not from code the team wrote.
- **Behavioral regression example.** A LangGraph booking agent at v1 checks availability, books the table, and confirms; after a routine change, v2 gets chatty, skips the book_table tool entirely, and still tells the user the reservation is confirmed.
- **Bless a known-good run as the baseline.** Invarium's bless command pins a known-good run (e.g. runs=5) as the baseline; the contract asserts behavior, not wording: used_tool, used_tools_in_order, and did_not_claim_confirmation_without_tool, and all five runs pass on the good version.
- **Regression produces a behavior diff, not a score dip.** On the regressed version the diff shows book_table 100.0% -> 0.0%, paths changed, and failure categories missing_required_tool:5, wrong_tool_order:5, unsupported_success_claim:5, quotable directly into a bug ticket or CI failure comment.
- **CI wiring catches drift in the pull request.** Because the baseline lives in the repo, invarium test runs in the pipeline and fails the build with the diff in the step summary, so drift is caught in the pull request that introduced it rather than in production.
- **Weak prompts drop search on stable facts, not volatile ones.** On the current CEO of OpenAI question, gpt-4o-mini and gpt-3.5-turbo both kept calling the search tool under a deliberately weakened prompt; a weak prompt reliably drops search on stable facts a model already knows, like who wrote Hamlet, and never on volatile ones.
