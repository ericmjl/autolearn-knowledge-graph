---
type: "evergreen"
title: "PR-time simulation gates keep drift attributable to the change"
created_at: "2026-12-31T21:05:50Z"
updated_at: "2026-12-31T21:05:50Z"
inputs: ["notes-on-how-we-test-our-agents-by-committing-fraud", "calibrated-simulator-drift-keeps-pass-rate-movement-attributable"]
provenance_urls: ["https://brex-website.vercel.app/journal/articles/simulation-testing-ai-audit-agent", "https://opennash.com/blog/agent-simulation-testing-put-a-simulated-user-in-front-of/", "https://agentswarms.fyi/blog/multi-agent-simulation-testing-agentic-workflows-sandbox", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do teams keep a pinned simulator calibrated when the agent's own components change weekly, and what does drift control cost?"]
---

# PR-time simulation gates keep drift attributable to the change

Agent synthesis

A pinned simulator plus a per-PR gate keeps drift attributable to the change instead of to the instrument. In [[notes-on-how-we-test-our-agents-by-committing-fraud|the Brex source]], every PR that changes the audit agent triggers a sandboxed CI check that analyzes the diff, designs targeted simulation tests, runs them, and posts a report as a PR comment before merge, so a prompt tweak or a skill-definition update is judged on agent quality before it ships.

Pin the simulator's model version, keep personas and prompts under review-like code discipline, and replay a calibration set of 20-30 human-labeled conversations on every component change, the discipline in [[calibrated-simulator-drift-keeps-pass-rate-movement-attributable|the simulator-drift evergreen]]. Scheduled simulations feed a failure-triage agent that files Linear tickets with links to traces, and a separate ticket-to-PR agent turns those tickets into reviewed fixes, so bugs get caught and resolved weekly instead of reaching customers.

The mechanism is mutation. Archetypes carry valid boundaries, amount ranges, days of week, documentation, merchants, budget codes. Each mutation crosses one boundary, so every violation carries an unambiguous ground-truth label and a precision or recall drop after a change is attributable to that change. Brex runs 90 simulated days on a 500-employee company, 2% flagged as abusers at 5% per-transaction fraud probability, and grades precision, recall, and audit quality. A simulated conversation costs roughly double a production one.

Pin the simulator, gate every component change at PR time, and keep the weekly calibration replay as the second clock (see: [[calibrated-simulator-drift-keeps-pass-rate-movement-attributable|pinning the simulator keeps pass-rate movement attributable]]). Pull 50 recent production transcripts and replay them before trusting a weekly drop.

## Where it comes from

- [[notes-on-how-we-test-our-agents-by-committing-fraud|How we test our agents: by committing fraud]]

## What this builds on

- [[calibrated-simulator-drift-keeps-pass-rate-movement-attributable|Calibrated simulator drift keeps pass-rate movement attributable]]
