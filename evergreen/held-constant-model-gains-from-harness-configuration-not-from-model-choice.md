---
type: "evergreen"
title: "Held-constant model gains from harness configuration, not from model choice"
created_at: "2026-12-07T01:09:20Z"
updated_at: "2026-12-07T01:09:20Z"
inputs: ["notes-on-harness-engineering-through-configuration-what-vakra-taught-cuga", "well-crafted-tool-interfaces-rival-model-choice", "harness-configuration-is-per-model-across-every-knob"]
provenance_urls: ["https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra", "https://agentengineering.org/articles/designing-tools-for-agents/", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents", "https://www.langchain.com/blog/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents"]
refutation_status: "untested"
answers_questions: ["How do eval variants separate a model weakness from a harness weakness, and what standard methodology exists?"]
---

# Held-constant model gains from harness configuration, not from model choice

Agent synthesis

Held-constant model gains from harness configuration, not from model choice. An agent is a model plus a harness, and the harness decides what the model sees, how the agent calls tools, and how it hands over the final answer. Holding GPT-OSS-120B frozen, the CUGA team moved multihop success from 19% to 52.8% and Tool Selection from 12% to 67.9% on VAKRA by changing three configuration points: native function calling, a configurable shortlister, and a final-answer pipeline.

The mechanism is that the tool surface is the agent's expressive layer, so the model can stay frozen while the layer around it changes what the agent can do. According to [[notes-on-harness-engineering-through-configuration-what-vakra-taught-cuga|the VAKRA source note]], three failure modes trace to the harness rather than the model: a large catalog of similar-named tools that pushes selection into the prompt, code-first execution that commits to a full call chain before seeing one result, and answers in a format that cannot be scored. The fixes match the failures. Function calling forces the agent to examine each result before taking the next step, which breaks the multihop ceiling; the shortlister cuts the catalog to a small candidate set (llm, embedding, or hybrid strategy) before the model sees it; the final-answer pipeline adds a strict format, deterministic cleanup, and retry gates so a failed run still returns a scorable answer. The team estimates roughly 45% of the gain from function calling, 30% from the shortlister, and 20% from the final-answer pipeline.

Read against [[well-crafted-tool-interfaces-rival-model-choice|the sampled tool-interface note]], the two converge on the same ranking, with one sharper edge in the newer evidence. In [[well-crafted-tool-interfaces-rival-model-choice|the sampled tool-interface note]], context and interface are parallel levers with no mechanism named; the newer evidence splits the interface lever into three separately tunable knobs, and its value survives a frozen model rather than an upgraded one. Both notes point the same way on the failure direction: a sloppy surface costs more than a weak model.

Read against [[harness-configuration-is-per-model-across-every-knob|the per-model harness note]], the regression discipline stays visible on two levels. According to [[harness-configuration-is-per-model-across-every-knob|the per-model note]], every harness knob re-fits on a new model. According to [[notes-on-harness-engineering-through-configuration-what-vakra-taught-cuga|the VAKRA source note]], a configuration change survives a held-out regression split, and a change that makes the agent worse on the benchmark fails before it merges. A gain that survives a frozen model and a held-out task mix is the kind of gain that can be deployed. (see: [[well-crafted-tool-interfaces-rival-model-choice|well-crafted tool interfaces rival model choice]])

Configure the harness against held-out regression splits, keep the model frozen, and tune the three knobs separately: execution mode, shortlister, final-answer pipeline, then re-measure per model or task-mix shift before trusting any deployment.

## Where it comes from

- [[notes-on-harness-engineering-through-configuration-what-vakra-taught-cuga|Harness Engineering Through Configuration: What VAKRA Taught CUGA]]

## What this builds on

- [[well-crafted-tool-interfaces-rival-model-choice|Well-crafted tool interfaces rival model choice]]
- [[harness-configuration-is-per-model-across-every-knob|Harness configuration is per-model across every knob]]
