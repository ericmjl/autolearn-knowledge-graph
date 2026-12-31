---
type: "source-note"
title: "Notes on: How we test our agents: by committing fraud"
raw: "how-we-test-our-agents-by-committing-fraud"
url: "https://brex-website.vercel.app/journal/articles/simulation-testing-ai-audit-agent"
created_at: "2026-12-31T21:01:14Z"
updated_at: "2026-12-31T21:01:14Z"
---

# Notes on: How we test our agents: by committing fraud

- Source: [[how-we-test-our-agents-by-committing-fraud]]
- Link: <https://brex-website.vercel.app/journal/articles/simulation-testing-ai-audit-agent>

## What it says

Brex built an AI audit agent that reviews every corporate expense in real time, and then built a simulated company full of motivated fraudsters to test it. They define expense archetypes with valid boundaries (amount ranges, days of week, documentation, merchants, budget codes), inject controlled violations called mutations with unambiguous ground-truth labels, generate deterministic spending timelines from a seed, and grade the agent's output on precision, recall, and audit quality. Simulations run on a schedule with a specialized failure-triage agent that files Linear tickets, and a sandboxed PR-time agent runs targeted simulations as a CI check before merge. The pattern, not the domain, is the insight: define archetypes, generate compliant data, inject violations, run the agent, grade the output.

## Claims drawn from this source

- **The audit agent is not unit-testable like a login form.** The same $47 coffee run can produce different reasoning, different tool-call sequences, and a different outcome across runs; coverage is the obvious problem but the deeper issue is not knowing what to test for, so a regression in per diem abuse might not surface until the agent quietly missed $30,000 in fraud across 200 accounts.
- **Fraud is treated as mutation.** Expense archetypes define valid boundaries (a coffee is $5-30, weekdays only, known coffee shops), and each mutation crosses one boundary deliberately, e.g. amount_inflated pushes the total past the suspicious threshold, day_violation timestamps a claim to a Saturday, wrong_budget swaps productivity spend for incidentals. Each violation carries an unambiguous ground-truth label.
- **Simulated fraudsters build cover and co-occur.** Adversarial scenarios test whether confident, authoritative-sounding memos override the agent's evaluation; correlated mistakes are modeled, an inflated expense has a 25% chance of also having a missing receipt, and a personal purchase tends to come with a memo that doesn't quite match the merchant.
- **A simulation specifies a company profile and runs months in hours.** A company profile is 500 employees, 2% flagged as potential abusers with a 5% per-transaction fraud probability, run for 90 simulated days; from a single seed the system deterministically generates an entire spending timeline with violations planted throughout, and the audit agent processes expenses chronologically oblivious to the constructed timeline.
- **Pass thresholds are statistical plus audit quality.** Pass thresholds involve precision and recall but also whether the audit summary is encompassing, citations are correct, and the tone is calibrated; results can be sliced by duplicate submissions, expense category, or company profile.
- **Simulations run on a schedule with an automated triage loop.** A specialized agent analyzes patterns across runs, persists findings, and files failures as detailed Linear tickets with links to traces, which are triaged by a separate ticket-to-PR agent that puts up a fix for review.
- **A sandboxed agent runs as a CI check on each PR.** Before merge, a sandboxed agent runs as a CI check analyzing the PR's changes, designing targeted simulation tests, running them, and posting a report as a PR comment, giving a tangible metric for agent-quality regressions.
- **Simulations caught real failures before production.** The first simulation run found over-sensitivities that flagged legitimate expenses, security vulnerabilities in how the agent weighed different data sources, and research and reasoning breakdowns for specific archetype combinations, all caught in simulation; bugs are now caught and resolved consistently every week.
