---
type: "evergreen"
title: "Three surface instruments detect compaction-induced agent drift"
created_at: "2026-12-07T22:07:57Z"
updated_at: "2026-12-07T22:07:57Z"
inputs: ["notes-on-github-agent-morrow-compression-monitor-three-instrument-toolkit-for-detecting-silent", "set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide"]
provenance_urls: ["https://github.com/agent-morrow/compression-monitor", "https://langwatch.ai/research/finding-the-optimal-context-window", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How do production teams detect compaction-induced behavioral drift (the 41.9% operator-correction spike) after the fact, and what metric would catch it before a user does?"]
---

# Three surface instruments detect compaction-induced agent drift

Agent synthesis

Three surface instruments turn silent compaction drift into a scored signal. In [[notes-on-github-agent-morrow-compression-monitor-three-instrument-toolkit-for-detecting-silent|the compression-monitor source]], the toolkit reads the outputs an agent emits after a context boundary and measures three consequences of the boundary: ghost lexicon decay (domain vocabulary lost), behavioral footprint drift (tool-call ratios, response length, latency), and semantic embedding distance (topic displacement). Those signals are the only layer that catches the 41.9% operator-correction spike measured against a 17.7% baseline after a compaction, per [[set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|the compaction threshold note]], and the judge audit cannot see it. The threshold knob decides when compaction fires. The three instruments decide whether it fired cleanly.

The calibration run makes the signal concrete. Across 20 trial pairs (seed 7), separable drift was detected 100% of the time across all three channels, while framing-only drift was detected 0%: the same boundary, two constructs, opposite outcomes. Lead-lag ordering adds the diagnosis. Ghost lexicon leading means vocabulary went first and semantics were preserved longer. Behavioral leading means the operational pattern moved before vocabulary, which points at a harness change rather than a model change. Semantic leading means the conceptual frame shifted, a topic-model change or context contamination. In [[notes-on-github-agent-morrow-compression-monitor-three-instrument-toolkit-for-detecting-silent|the compression-monitor source]], the false-negative rate on framing-level events is unbounded by construction, so a clean reading excludes surface drift only.

Run the three signals at every boundary instead of trusting the transcript. Pre-register the prediction that vocabulary leads or the frame leads, then compare. Hold the composite above 0.35 as an alarm. Pair this with the per-task-type threshold and the verbatim tail from [[set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|the compaction threshold note]]: size the knob for the workload, keep the tail verbatim, and flag every boundary that trips the composite for review. A clean instrument reading is supporting evidence that the boundary was safe, not proof that it was.

## Where it comes from

- [[notes-on-github-agent-morrow-compression-monitor-three-instrument-toolkit-for-detecting-silent|GitHub - agent-morrow/compression-monitor: Three-instrument toolkit for detecting silent behavioral change in persistent AI agents: ghost lexicon decay, behavioral footprint drift, and semantic embedding distance.]]

## What this builds on

- [[set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|Set the compaction threshold by task type, and preserve a verbatim tail rather than a wide window]]
