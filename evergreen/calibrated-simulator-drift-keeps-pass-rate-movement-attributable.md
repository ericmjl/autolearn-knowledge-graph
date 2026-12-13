---
type: "evergreen"
title: "Calibrated simulator drift keeps pass-rate movement attributable"
created_at: "2026-12-13T03:11:19Z"
updated_at: "2026-12-13T03:11:19Z"
inputs: ["notes-on-agent-simulation-testing-put-a-simulated-user-in-front-of-your-agent-before-real-traffic", "simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates"]
provenance_urls: ["https://opennash.com/blog/agent-simulation-testing-put-a-simulated-user-in-front-of/", "https://agentswarms.fyi/blog/multi-agent-simulation-testing-agentic-workflows-sandbox", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What do seed counts, flakiness handling and per-run cost look like in production simulation harnesses for multi-agent systems, and how is pass-rate reported across many runs?"]
---

# Calibrated simulator drift keeps pass-rate movement attributable

Agent synthesis

A pinned, calibrated simulator keeps pass-rate movement attributable to the agent: a drop that tracks no agent commit is instrumentation failure, not a regression. [[simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|The sampled simulation note]] makes pass-rate over many seeded runs the honest success metric for a swarm. In [[notes-on-agent-simulation-testing-put-a-simulated-user-in-front-of-your-agent-before-real-traffic|the OpenNash simulation source]], the same metric survives only if the fixture is pinned, versioned, and replayed against human-labeled calibration conversations before new numbers are accepted.

The mechanism is simulator drift. The simulator is itself an LLM system, so a model update or a one-word persona change can make it harder while the agent stays identical; the pass-rate drop then reads as a regression. Before trusting the drop, separate three causes, agent got worse, simulator got harder, grader got stricter, and treat only the first as information about the product. A changelog entry annotated on the dashboard is the difference between an explainable discontinuity and a shrug. The benchmark cited in [[notes-on-agent-simulation-testing-put-a-simulated-user-in-front-of-your-agent-before-real-traffic|the OpenNash source]], τ-bench, grades final database state rather than a transcript, and its pass^k metric collapsed as k grew, an agent that looked passable at pass^1 fell below 25% at pass^8 on retail tasks.

Scenario design follows the same discipline. Scenarios come from error analysis on real transcripts, annotated in plain language, clustered into recurring failure modes, and turned into scenarios one cluster at a time; a composite scenario built from ten real tickets beats a persona invented at a whiteboard. A coverage matrix pairs failure-mode clusters with behavior policies, cooperative, terse, mid-conversation reversal, wrong information supplied confidently. Ten to twenty scenarios, each run 5-10 times per release, yield 50-200 conversations per release candidate, and a simulated conversation costs roughly double a production one, so the suite lands in the tens of dollars.

[[simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|The sampled simulation note]] covers seeds, assertions on the whole trace, and pass-rate as the metric. [[notes-on-agent-simulation-testing-put-a-simulated-user-in-front-of-your-agent-before-real-traffic|The OpenNash source]] covers drift control, scenario curation, and cost. Pin the simulator's model version, keep personas, prompts, and seed transcripts under review-like code discipline, replay a calibration set of 20-30 recorded conversations with human-labeled outcomes on every component change, and annotate the dashboard with the changelog. Pull 50 recent production transcripts this week, annotate failures, cluster them, and write the first ten scenarios from the clusters; treat any unexplained pass-rate discontinuity as broken instrumentation until calibration agrees.

## Where it comes from

- [[notes-on-agent-simulation-testing-put-a-simulated-user-in-front-of-your-agent-before-real-traffic|Agent Simulation Testing: Put a Simulated User in Front of Your Agent Before Real Traffic Does | OpenNash Blog]]

## What this builds on

- [[simulation-turns-multi-agent-testing-from-unit-tests-to-measured-pass-rates|Simulation turns multi-agent testing from unit tests to measured pass-rates]]
