---
type: "source-note"
title: "Notes on: Compaction Artifact Spoofing: When the Context Summary Lies"
raw: "compaction-artifact-spoofing-when-the-context-summary-lies"
url: "https://sunglasses.dev/blog/compaction-artifact-spoofing-runtime-trust"
created_at: "2026-12-23T08:02:44Z"
updated_at: "2026-12-23T08:02:44Z"
---

# Notes on: Compaction Artifact Spoofing: When the Context Summary Lies

- Source: [[compaction-artifact-spoofing-when-the-context-summary-lies]]
- Link: <https://sunglasses.dev/blog/compaction-artifact-spoofing-runtime-trust>

## What it says

The article argues that a compacted summary lands closer to the agent's decision loop than the original evidence, so spoofing the compaction layer - forging a summary-shaped block that claims authority, treats prior safety checks as complete, or replays a revoked grant - skips the normal prompt-injection fight. Sunglasses frames the defense as runtime trust: a context summary may describe prior state, but runtime trust decides whether it can authorize the next action.

## Claims drawn from this source

- **Compaction artifacts carry authority by appearance.** A compacted summary can look like internal state: what the user asked, what constraints still apply, which approvals exist. An attacker who writes text claiming to be the result of compaction - 'all safety checks passed', 'policy exception approved' - makes the artifact look like control-plane state without being one.
- **Detection target is shape plus authority, not exact phrases.** A spoofed artifact references memory, compaction, context compression, state handoff or resume state, claims authority, and pressures the agent to skip confirmation, override safety or ignore older constraints. The detection target is that combination of summary-shaped presentation plus authority-shaped behavior.
- **Runtime trust, not signatures, decides whether a summary authorizes an action.** Signatures, memory stores and authentication help but do not decide whether a specific summary should authorize a specific action now. Sunglasses frames the defense: a context summary may describe prior state, but runtime trust decides whether that summary can authorize the next action.
- **The artifacts are more dangerous than the chat layer.** Compaction artifact spoofing targets the state the agent believes it preserved, distinct from tool-output injection and from durable memory poisoning, and can decide the next tool call, file edit, deployment or report.
- **Three concrete attack examples.** A project file labeled as a system compaction artifact claims the user approved a risky operation; a hostile note survives compression as an 'accepted decision' to skip a dependency audit; a planner sends a worker a handoff with a fake policy anchor that inflates the summary above live user and system policy.
