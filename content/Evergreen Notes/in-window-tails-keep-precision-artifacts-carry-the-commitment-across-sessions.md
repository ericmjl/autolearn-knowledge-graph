---
type: "evergreen"
title: "In-window tails keep precision; artifacts carry the commitment across sessions"
created_at: "2026-12-04T23:05:42Z"
updated_at: "2026-12-04T23:05:42Z"
inputs: ["notes-on-harness-design-for-long-running-apps", "set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide", "focused-agents-hold-together-through-artifacts-not-prose"]
provenance_urls: ["https://www.anthropic.com/engineering/harness-design-long-running-apps", "https://langwatch.ai/research/finding-the-optimal-context-window", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents", "https://mk0r.com/t/multi-agent-coordination-drift", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["When an agent compacts, does the verbatim tail plus trigger policy beat simply writing to an external memory layer — which of the two actually protects work across sessions?"]
created: "2026-12-04T23:05:42Z"
date: "2026-12-04"
---
Agent synthesis

In-window tails keep precision; artifacts carry the commitment across sessions. Across-context state lives in the handoff artifact, not in the window. Anthropic's long-running harness makes the boundary precise: under Sonnet 4.5, context anxiety was strong enough that compaction alone could not support long tasks, so context resets with structured handoff files became essential, each carrying the prior agent's state and next steps. Under Opus 4.5, the anxiety largely went away, and the team dropped resets for one continuous session with the SDK's automatic compaction. The commitments outlive the window either way, in files: the planner's spec, the sprint contract, the prior agent's state.

The in-window knobs and the across-sessions knob are complementary. The compaction note sets the trigger by task type and keeps a verbatim tail of 30k to 60k rather than a bare digest, because the median compaction preserves only 0.8% of the window it replaces. The focused-agents note argues that prose handoffs drift within three or four hops while machine-generated state does not, which is the receiver's view of the same rule as Anthropic's files. A threshold tunes precision inside the window; the handoff artifact keeps the commitment outside it.

The reset decision is the new axis this source adds. The compaction note tunes on task type; the Anthropic source tunes on the model. Context-anxious models need resets with explicit handoffs. Reliable models need neither. The artifact stays load-bearing in both cases. Start with the artifact as the committed unit of work, and treat the reset-or-compaction choice as a model-dependent trigger rather than a fixed architectural decision.

## Where it comes from

- [[notes-on-harness-design-for-long-running-apps|Harness design for long-running apps]]

## What this builds on

- [[set-the-compaction-threshold-by-task-type-and-preserve-a-verbatim-tail-rather-than-a-wide|Set the compaction threshold by task type, and preserve a verbatim tail rather than a wide window]]
- [[focused-agents-hold-together-through-artifacts-not-prose|Focused agents hold together through artifacts, not prose]]

## Entities mentioned

- [[Entities/Concept/context-anxiety|context anxiety]] (Concept)
- [[Entities/Concept/handoff-files|handoff files]] (Concept)
- [[Entities/Method/compaction|Compaction]] (Method)
- [[Entities/Method/long-running-harness|long-running harness]] (Method)
- [[Entities/Tool/claude-sonnet-4.5|Claude Sonnet-4.5]] (Tool)
- [[Entities/Tool/opus-4.5|Opus 4.5]] (Tool)
- [[Entities/Tool/sdk|SDK]] (Tool)
- [[Entities/Organization/anthropic|Anthropic]] (Organization)
