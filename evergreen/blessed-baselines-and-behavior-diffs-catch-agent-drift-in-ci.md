---
type: "evergreen"
title: "Blessed baselines and behavior diffs catch agent drift in CI"
created_at: "2026-12-23T23:11:11Z"
updated_at: "2026-12-23T23:11:11Z"
inputs: ["notes-on-ai-agent-regression-testing-catch-llm-drift-with-baselines", "promoting-production-failures-needs-frozen-evidence-and-reviewer-agreement"]
provenance_urls: ["https://invarium.dev/blog/catching-ai-agent-regressions", "https://agnost.ai/blog/production-failures-regression-tests/", "https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/"]
refutation_status: "untested"
answers_questions: ["How can frozen production regression cases be kept honest as models and tool fixtures drift over time?"]
---

# Blessed baselines and behavior diffs catch agent drift in CI

Agent synthesis

A blessed baseline and a behavior diff keep frozen regression cases honest as models drift. The mechanism is a two-step loop: bless a known-good agent run as the baseline, then run the same contract on every change and let the diff, not the score, gate the build.

In [[notes-on-ai-agent-regression-testing-catch-llm-drift-with-baselines|the Invarium source]], a LangGraph booking agent at baseline calls search_restaurants and book_table in order and claims confirmation only after the tool. After a model upgrade, the regressed build skips the book_table call and still tells the user the reservation is confirmed; exact-text tests stay green while the customer loses the table. The contract asserts behavior over runs=5: used_tool, used_tools_in_order, and did_not_claim_confirmation_without_tool. The regressed version then reports book_table 100.0% -> 0.0%, a path change from search_restaurants -> book_table to search_restaurants alone, and failure categories missing_required_tool:5, wrong_tool_order:5, and unsupported_success_claim:5. Those categories name the fix directly: a missing tool call points at the prompt or model change, not at the wording of the reply.

According to [[promoting-production-failures-needs-frozen-evidence-and-reviewer-agreement|the promotion note]], the two gates live at promotion time (frozen evidence and reviewer agreement); the two-step loop adds the continuous honesty gate at run time. Promoted cases answer whether a confirmed failure is worth keeping; blessed baselines answer whether the behavior actually moved. A drift that never crosses the baseline would leave the frozen suite looking fresh, so the diff is the tripwire that tells the two apart.

According to [[notes-on-ai-agent-regression-testing-catch-llm-drift-with-baselines|the Invarium source]], a weakened prompt and a cheaper model did not drop search on volatile facts like the current CEO of OpenAI, because well-aligned models stay cautious about time-sensitive facts, while the same weak prompt reliably drops search on stable facts a model already knows, like who wrote Hamlet. The behavior tells the two cases apart; a guess about which case will regress cannot. Start with the promotion gate for the failures that matter, then bless a baseline for the workflow where a wrong answer has real consequences, wire the compare into CI, and ship only what survives the diff. (see: [[promoting-production-failures-needs-frozen-evidence-and-reviewer-agreement|promoting production failures needs frozen evidence and reviewer agreement]])

## Where it comes from

- [[notes-on-ai-agent-regression-testing-catch-llm-drift-with-baselines|AI Agent Regression Testing: Catch LLM Drift with Baselines]]

## What this builds on

- [[promoting-production-failures-needs-frozen-evidence-and-reviewer-agreement|Promoting production failures needs frozen evidence and reviewer agreement]]
