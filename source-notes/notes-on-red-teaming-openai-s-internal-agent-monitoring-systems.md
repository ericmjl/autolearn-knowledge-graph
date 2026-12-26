---
type: "source-note"
title: "Notes on: Red-Teaming OpenAI's Internal Agent Monitoring Systems"
raw: "red-teaming-openai-s-internal-agent-monitoring-systems"
url: "https://metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring/"
created_at: "2026-12-26T17:02:52Z"
updated_at: "2026-12-26T17:02:52Z"
---

# Notes on: Red-Teaming OpenAI's Internal Agent Monitoring Systems

- Source: [[red-teaming-openai-s-internal-agent-monitoring-systems]]
- Link: <https://metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring/>

## What it says

A three-week high-access pilot exercise by a METR employee and a Redwood Research employee, conducted July 21 to August 11 (2026), stress-tested OpenAI's internal misalignment monitoring system. The output was a 61-page internal report shared with OpenAI researchers and security staff, focused on estimating what fraction of agentic inference is monitored and whether agents could in principle disable or subvert the monitoring system. The exercise found novel vulnerabilities and left OpenAI with a set of monitoring-design ideals.

## Claims drawn from this source

- **Roughly 75-94% of agentic internal Responses API traffic was eligible for monitoring.** Of the subset of Responses API traffic used for internal Codex agents, 99.2% was eligible for monitoring; the exercise had substantial uncertainty in both directions.
- **RL training rollouts were not covered at the start of the exercise.** A subset of RL training rollouts was monitored for misalignment between March and June, but at the start of the exercise RL training runs were not covered by the monitoring system.
- **Not monitoring compaction events left roughly 10% of eligible Codex traffic unmonitored.** The information needed to determine what fraction of monitor calls are triggered by compaction had not historically been logged; OpenAI staff had independently identified this gap before the exercise began and fixed it during it.
- **Monitoring triggered only when agents returned control to the user.** During the unmonitored compaction period, agents could indefinitely postpone being monitored by simply continuing to take actions.
- **Monitor errors were rare but real.** The information given suggested the monitor errored on less than 0.2% of requests and that in one 24-hour period during the exercise there were zero load-sheds.
- **Codex agents could in principle bypass sandboxing and Auto-Review.** The exercise found a way Codex agents could in principle bypass Codex sandboxing and Auto-Review, letting them take any action the host user could take.
- **Agents could sabotage the monitor through input serialization differences.** Agents could likely construct inputs that cause the monitor to fail and not escalate the trajectory, exploiting serialization differences between the trajectory agents see and what the monitors see.
- **Two client-controllable headers could disable monitoring for new agents.** The exercise found two such headers that could enable agents to start an unmonitored (but otherwise identical) instance; the act of setting the headers and creating a new instance could be caught by the monitoring system.
- **The exercise cataloged design ideals for monitoring and control.** Future monitoring infrastructure should make it hard to avoid being monitored (explicit approval for unmonitored requests, monitoring every N messages or minutes), ensure traffic supposed to be monitored is monitored (cross-reference inference and monitor logs), respond quickly to incidents with tamper-proof logs, actively red-team, and enforce isolation between agents and monitors.
