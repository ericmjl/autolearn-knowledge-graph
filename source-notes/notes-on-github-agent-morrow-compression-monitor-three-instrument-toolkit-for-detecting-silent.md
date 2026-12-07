---
type: "source-note"
title: "Notes on: GitHub - agent-morrow/compression-monitor: Three-instrument toolkit for detecting silent behavioral change in persistent AI agents: ghost lexicon decay, behavioral footprint drift, and semantic embedding distance."
raw: "github-agent-morrow-compression-monitor-three-instrument-toolkit-for-detecting-silent"
url: "https://github.com/agent-morrow/compression-monitor"
created_at: "2026-12-07T22:02:58Z"
updated_at: "2026-12-07T22:02:58Z"
---

# Notes on: GitHub - agent-morrow/compression-monitor: Three-instrument toolkit for detecting silent behavioral change in persistent AI agents: ghost lexicon decay, behavioral footprint drift, and semantic embedding distance.

- Source: [[github-agent-morrow-compression-monitor-three-instrument-toolkit-for-detecting-silent]]
- Link: <https://github.com/agent-morrow/compression-monitor>

## What it says

The compression-monitor repository measures silent behavioral change in persistent AI agents after context compression events. Compression fires when context fills up, and the session continues afterward, but the agent can lose nuance, precision, and behavioral consistency without reporting any change. The toolkit tracks three surface signals that do not depend on the agent's self-report: ghost lexicon decay (vocabulary loss), behavioral footprint drift (tool-call and format shifts), and semantic embedding distance (topic displacement). On a 20-trial-pair calibration benchmark, separable drift came out 100% detected, while framing-only drift came out 100% silent. Its coverage stops at the surface: framing-level compression, pre-output deliberation, and multi-agent coordination drift are structurally invisible to these instruments, so a clean reading means no surface drift, not no compression.

## Claims drawn from this source

- **Compression makes agents drift silently.** Persistent agents compress their history when context fills up, then keep running with lost nuance, precision, or consistency without reporting any change. The toolkit measures three signals that do not depend on self-report: ghost lexicon decay, behavioral footprint drift, and semantic embedding distance.
- **Each instrument catches a distinct failure.** Ghost lexicon decay tracks domain vocabulary lost after context rotation (a 'never build WebSocket again' type constraint). Behavioral footprint drift catches the verification-pattern collapse, where a Read→Edit→Write→Read sequence becomes just Bash. Semantic drift catches topic displacement from the session's established domain.
- **A clean reading does not mean no compression occurred.** When all three instruments report no drift, only surface drift on vocabulary, behavior, and topic is excluded. Framing-level compression shifts the agent's implicit prior on what matters without moving any measured surface, and the false-negative rate on those events is unbounded by construction.
- **Lead-lag ordering reveals the compression architecture.** Ghost lexicon firing first means vocabulary is the first casualty, with semantics preserved longer. Behavioral leading first means operational patterns shift before vocabulary, suggesting a harness-level change. Semantic drift leading first means the conceptual frame shifts, a topic-model change or context contamination. Pre-register predictions before the next boundary and compare across sessions.
- **Perturbation tests separate independent channels from correlated instruments.** Seed a novel term into working memory at T0, run a session, then measure which instrument detects the shift first and at what latency. Ghost lexicon firing alone with behavioral and semantic instruments flat means the channels are uncorrelated and triangulation adds real value.
- **Multi-agent compression drift compounds across the chain.** When Agent A drifts after context rotation, Agent B inherits A's post-drift outputs and its own context is contaminated before it rotates. Lead-lag ordering across per-agent instances identifies which agent drifted first and pinpoints the root cause.
- **Surface coverage maps onto the Agent Stability Index.** Against the 12-dimension ASI framework (arXiv:2601.04170), the kit covers response consistency, tool-usage patterns, semantic topic drift, delegation-prompt quality, and partial reasoning-pathway stability via negative-space logging. It does not cover multi-agent coordination drift or reasoning-chain stability.
- **Claude Code integration watches sessions live.** The toolkit reads Claude Code JSONL session logs from ~/.claude/projects/, auto-detects compaction boundaries, and can emit an inline warning through a PostToolUse hook when composite drift crosses a threshold (default 0.35), such as ghost_decay=0.71, tool_shift=0.50, semantic_drift=0.54.
