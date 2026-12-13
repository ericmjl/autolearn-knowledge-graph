---
type: "source-note"
title: "Notes on: Agent Simulation Testing: Put a Simulated User in Front of Your Agent Before Real Traffic Does | OpenNash Blog"
raw: "agent-simulation-testing-put-a-simulated-user-in-front-of-your-agent-before-real-traffic"
url: "https://opennash.com/blog/agent-simulation-testing-put-a-simulated-user-in-front-of/"
created_at: "2026-12-13T03:03:30Z"
updated_at: "2026-12-13T03:03:30Z"
---

# Notes on: Agent Simulation Testing: Put a Simulated User in Front of Your Agent Before Real Traffic Does | OpenNash Blog

- Source: [[agent-simulation-testing-put-a-simulated-user-in-front-of-your-agent-before-real-traffic]]
- Link: <https://opennash.com/blog/agent-simulation-testing-put-a-simulated-user-in-front-of/>

## What it says

A simulated user stands between offline assertions and live traffic, because multi-turn agents fail on trajectory, and trajectories only exist when the other side adapts. The post argues that single-response evals grade the wrong unit, that τ-bench shows pass^k collapsing as k grows, and that the fix is to treat the simulator as a versioned test fixture with a five-part spec, scenarios seeded from real transcripts rather than brainstormed personas, grading on final state, drift controls (pinned versions, calibration sets, changelogs), and a coverage matrix of about 10-20 scenarios run 5-10 times per release.

## Claims drawn from this source

- **Multi-turn agents fail on trajectory, not on single responses.** Most eval suites grade one response given a fixed context, which quietly stops working the moment an agent maintains state across turns and calls tools whose outputs feed later decisions; the unit of failure is the conversation, not the response.
- **τ-bench shows pass^k collapse.** The benchmark pits agents against a simulated human user in retail and airline support scenarios and grades final database state; frontier models completed under half of airline tasks, and an agent that looked passable at pass^1 dropped below 25% at pass^8 on retail tasks.
- **A simulator is a test fixture with a policy.** A user simulator is an LLM (or scripted state machine for narrow cases) that plays the other side of the conversation according to a defined policy; the framing that keeps teams out of trouble is to treat it exactly like any other test fixture, which means it needs a specification, not vibes.
- **Grading asserts on final state, then layers judges.** Assert on what changed in the database, whether the right refund amount was issued, and whether the agent called the escalation tool when policy required it; layer LLM-judged criteria such as tone and policy violations on top, and validate those judges against human labels before trusting them.
- **Do not power the simulator with the same model that powers the agent.** Same-family models are suspiciously polite to each other and accept vague answers a real user would push back on; a different model family, or a simulator prompt that mandates terseness and non-cooperation, produces conversations far closer to production logs.
- **Scenarios come from real transcripts, not brainstorming.** Hamel Husain and Shreya Shankar's methodology reads real transcripts, annotates failures in plain language, and clusters them into recurring failure modes, each cluster becoming a simulator scenario; a composite scenario built from ten real tickets beats a persona invented at a whiteboard.
- **Coverage matrix of 10-20 scenarios, each run 5-10 times.** Structure results as a coverage matrix of failure-mode clusters on one axis and behavior policies such as cooperative, terse, mid-conversation reversal, and wrong information supplied confidently on the other; ten to twenty scenarios, each run 5-10 times per release, give 50-200 conversations per release candidate.
- **Simulator drift is a broken thermometer.** Pass-rate drops can mean agent regression, a harder simulator (its model updated), or a stricter grader; controls include pinning the simulator's model version, versioning simulator prompts and seed transcripts, keeping a calibration set of 20-30 recorded real conversations with human-labeled outcomes, and writing a changelog entry annotated on the metrics dashboard.
- **Simulated conversations cost about double production inference.** Simulated conversations burn tokens on both sides of the dialogue, so expect roughly double the per-conversation inference cost of production, times the run count; a full release-candidate suite typically lands in the tens of dollars.
- **Build the harness in the design phase.** The team builds the simulator during the design phase rather than after, before the agent works, so the scenario matrix forces uncomfortable conversations early; the answers become termination conditions and grading assertions, and the client owns the harness as ordinary code in their repo after handoff.
