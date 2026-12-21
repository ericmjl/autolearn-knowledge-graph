---
type: "evergreen"
title: "Sandbox lifecycle is three clocks, not one"
created_at: "2026-12-21T16:11:25Z"
updated_at: "2026-12-21T16:11:25Z"
inputs: ["notes-on-sandbox-session-timeouts-and-cleanup-policies", "warm-pools-buy-fast-startup-with-idle-sandbox-capacity"]
provenance_urls: ["https://sandboxreview.com/posts/sandbox-session-timeouts-and-cleanup-policies", "https://docs.openhands.dev/cookbook/warm-sandbox-pool", "https://dev.to/aiagentengineering/how-to-sandbox-ai-agents-in-2026-firecracker-gvisor-runtimes-isolation-strategies-14pk"]
refutation_status: "untested"
answers_questions: ["What does a sandbox pool's idle-cost telemetry look like in practice, and when does the 30-minute idle timeout become wrong?"]
---

# Sandbox lifecycle is three clocks, not one

Agent synthesis

Sandbox lifecycle is three clocks, not one: a hard TTL, an idle timeout, and a hard lifetime ceiling. According to [[notes-on-sandbox-session-timeouts-and-cleanup-policies|the timeout-policy source]], a sandbox moves through create, ready, active, idle, suspended/paused, and deleted, and each transition is a policy decision. A hard TTL only fires at a terminal state, so a sandbox that never reaches Finished never gets torn down. The two-phase pattern splits auto-suspend (an idle timeout tracked on last-activity time) from deferred deletion (a separate retention period), and last-activity time is the load-bearing primitive.

[[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|The warm-pool note]] [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|the warm-pool note]] treats idle cost as a pool-sizing problem, with a hard failure budget and idle timeouts as the knobs. Per [[notes-on-sandbox-session-timeouts-and-cleanup-policies|the timeout-policy source]], the idle window is also the credential and egress exposure window, so a 30-minute timeout fits an interactive session but misfires on an ephemeral one that finished ten minutes ago, and on a long-running job that is simply thinking between steps or spans multiple days. Blaxel suspends to standby after 15 seconds of network inactivity, bills only snapshot storage during standby, and resumes in under 25 ms; Cloudflare Sandboxes sleep after 10 minutes of inactivity with keepAlive configurable.

Isolation depth scales the cleanup answer. A shared-kernel container that deletes still needs host-level verification because a crafted WORKDIR (CVE-2024-21626, Leaky Vessels) can point outside the container; a Firecracker microVM deletes a genuinely clean boundary. Kubernetes' default restartPolicy: Always silently defeats TTL cleanup because the container never reaches Finished; the fix is restartPolicy: "Never" plus a hard lifetime ceiling independent of terminal-state detection.

Set the idle threshold to the workload's rhythm, the retention window to the task's span, and audit restartPolicy before trusting any TTL-based cleanup.

## Where it comes from

- [[notes-on-sandbox-session-timeouts-and-cleanup-policies|Sandbox Session Timeouts and Cleanup Policies]]

## What this builds on

- [[warm-pools-buy-fast-startup-with-idle-sandbox-capacity|Warm pools buy fast startup with idle sandbox capacity]]
