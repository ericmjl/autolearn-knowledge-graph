---
type: "source-note"
title: "Notes on: Sandbox Session Timeouts and Cleanup Policies"
raw: "sandbox-session-timeouts-and-cleanup-policies"
url: "https://sandboxreview.com/posts/sandbox-session-timeouts-and-cleanup-policies"
created_at: "2026-12-21T16:02:59Z"
updated_at: "2026-12-21T16:02:59Z"
---

# Notes on: Sandbox Session Timeouts and Cleanup Policies

- Source: [[sandbox-session-timeouts-and-cleanup-policies]]
- Link: <https://sandboxreview.com/posts/sandbox-session-timeouts-and-cleanup-policies>

## What it says

Sandbox lifecycle policy is not a single timeout dial. A sandbox moves through create, ready, active, idle, suspended or paused, deleted, and each transition is a policy decision. Hard TTLs only fire at terminal state, idle detection needs last-activity tracking rather than wall-clock time, and each of the three workload shapes (ephemeral, stateful, long-running) needs a different model: hard TTL for ephemeral, idle-based suspend for stateful, and a hard lifetime ceiling plus retention for long-running.

## Claims drawn from this source

- **Lifecycle is a typed state machine, not one on/off switch.** A sandbox moves through create, ready, active, idle, suspended/paused, deleted; each transition is a policy decision, and the control plane should persist run ID, owner, expiry, and policy version before provisioning.
- **Hard TTL only fires at terminal state and can silently never fire.** If the sandbox never reaches a Finished state, the TTL clock counts down toward nothing. In Kubernetes' agent-sandbox project, omitting restartPolicy defaults to Always, which never reaches Finished, so TTLSecondsAfterFinished never fires; a config with ShutdownPolicy: Delete and TTL 10 produced 11 or more stuck VMs per node.
- **Idle detection needs last-activity tracking, not wall-clock time.** The two-phase pattern splits auto-suspend (configurable idle timeout tracking status.lastActivityTime) from deferred deletion (separate retention period); last-activity time is the load-bearing primitive.
- **Ephemeral sandboxes want a hard TTL and exec timeout.** The right model is a TTL set at creation plus teardown at any terminal state (success, failure, or timeout), functioning as an absolute cost ceiling; the failure mode is too generous a TTL leaving a finished sandbox holding credentials.
- **Stateful sandboxes want idle-based suspend, not a hard TTL.** Blaxel suspends to standby after 15 seconds of network inactivity (indefinite at zero compute cost, billing only snapshot storage, resume under 25 ms), Cloudflare Sandboxes (GA April 13, 2026) sleep after 10 minutes of inactivity with a configurable keepAlive setting.
- **Long-running sandboxes need a lifetime ceiling plus generous retention.** A 1-hour cap cuts off a long-running agent mid-task; a hard lifetime ceiling acts as a cost backstop while retention outlasts the task.
- **Isolation depth should scale cleanup aggressiveness.** Firecracker microVMs boot in ~125 ms with under 5 MiB overhead and cleanly reclaim the boundary on delete; standard containers share a kernel, so cleanup requires host-level verification, and CVE-2024-21626 (Leaky Vessels) let a crafted WORKDIR point outside the container.
- **Timeout policy controls the credential and network exposure window.** A zombie sandbox holds scoped API keys and network access indefinitely; deny-by-default egress and a short idle timeout are complementary levers, and the ZombAIs case showed an unsandboxed browsing agent executing a payload and phoning home.
