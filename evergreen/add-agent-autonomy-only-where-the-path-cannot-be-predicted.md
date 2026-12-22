---
type: "evergreen"
title: "Add agent autonomy only where the path cannot be predicted"
created_at: "2026-12-22T02:09:34Z"
updated_at: "2026-12-22T02:09:34Z"
inputs: ["notes-on-how-to-decide-whether-your-enterprise-ai-workflow-needs-an-agent-or-a-deterministic", "workflows-encode-fixed-paths-agents-need-declarative-criteria"]
provenance_urls: ["https://dev.to/olivia-white/how-to-decide-whether-your-enterprise-ai-workflow-needs-an-agent-or-a-deterministic-pipeline-4hec", "https://blog.anthropic.com/building-effective-agents", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["Where is the line between a workflow and an agent, and how do you decide when declarative criteria is enough versus a fixed path?"]
---

# Add agent autonomy only where the path cannot be predicted

Agent synthesis

Deterministic orchestration is the default; agent autonomy is added only where the path cannot be predicted. In [[notes-on-how-to-decide-whether-your-enterprise-ai-workflow-needs-an-agent-or-a-deterministic|the new source]], a pipeline suits stable steps and explicit rules, while an agent wins when the sequence cannot be planned in advance; the reference architecture is hybrid, with a model interpreting intent and deterministic services holding permission, execution, and consequential actions. That is the operational form of [[workflows-encode-fixed-paths-agents-need-declarative-criteria|the fixed-paths note]]'s distinction: the human writes orchestration code when the path is knowable, and hands the agent a goal with criteria when it is not. In [[notes-on-how-to-decide-whether-your-enterprise-ai-workflow-needs-an-agent-or-a-deterministic|the new source]], the seven factors and the baseline comparison operationalize the split: predictability, decision complexity, tool selection, autonomy, risk, reliability, and cost, with a deterministic pipeline, an AI-assisted pipeline, and a bounded agent tested on the same scenarios.

Start with the simplest workable approach, keep the model in the interpretation layer, and promote to a bounded agent only when the baseline comparison shows the gain.

## Where it comes from

- [[notes-on-how-to-decide-whether-your-enterprise-ai-workflow-needs-an-agent-or-a-deterministic|How to Decide Whether Your Enterprise AI Workflow Needs an Agent or a Deterministic Pipeline]]

## What this builds on

- [[workflows-encode-fixed-paths-agents-need-declarative-criteria|Workflows encode fixed paths; agents need declarative criteria]]
