---
type: "evergreen"
title: "Harness configuration is per-model across every knob"
created_at: "2026-12-03T04:02:44Z"
updated_at: "2026-12-03T04:02:44Z"
inputs: ["notes-on-tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook", "compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger"]
provenance_urls: ["https://www.langchain.com/blog/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook", "https://www.ahood.dev/blog/model-managed-context-compaction", "https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools", "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Does the per-model compaction timing measurement generalize to other harness knobs like context clearing or memory writes?"]
links: [{"to": "compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger", "rel": "extends", "why": "Note A generalizes Note B’s per-model compaction-timing measurement into a broader per-model harness-configuration rule across every knob."}, {"to": "compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers", "rel": "extends", "why": "Note B builds on Note A’s harness/serving split by generalizing compaction timing into a per-model harness-configuration rule across every knob."}]
---

# Harness configuration is per-model across every knob

Agent synthesis

Harness configuration is per-model across every knob, and the compaction timing measurement is one instance of that rule, not a special case. The Nemotron playbook tunes the prompt, tool descriptions, middleware, and compaction guidance against a behavioral suite, and it reaches best scores (0.86 vs. Opus 4.8's 0.87) by promoting changes through a cheap screen then a broad run, only when they repeat across trials and regress nothing. That is the same loop the compaction-timing measurement runs, applied to a different knob.

The evidence in [[notes-on-tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook|the new source note]] names the mechanism: summarization held the most headroom, and the profile's explicit compaction guidance cleared it entirely, because runs without it either skipped compaction on new large tasks or answered from the summarized conversation instead of reading the offloaded history file. The measurement that makes this quantifiable comes from [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|the existing compaction note]]: tau (the budget share in use at the first compaction) and the compression factor, both of which move per model. The same instruction span is not uniform: without the wait-until-85% instruction, Kimi's median first compaction fell from about 84% to 29% of the budget at 128K while GPT barely moved, and the placement of a rule can also flip its result. In the Nemotron playbook, the keep-reading rule did nothing in the read_file tool description but worked unchanged in the tool result, because the guidance arrived next to the data the model was reading.

The synthesis neither input states alone: per-model fit is a property of the whole harness, not just the compaction trigger. A model that is fluent out of the box still gains from harness-side configuration in the same places (prompts targeted at observed failures, middleware that injects context at the point of need, compaction guidance), and the trigger, the placement, and the lifecycle all have to be measured per model rather than copied from a default. The playbook draws the outer boundary: a failure that stays flat through every harness change lives in the weights and points to post-training, not another hook, while changes that fire on real conditions and not on benchmark-specific phrasing are the ones worth keeping core.

Measure tau and compression per model, then apply the same screen-and-promote loop to every harness knob: screen cheap, promote only after the win repeats across trials, push each fix toward core as far as it honestly goes, and treat a flat line as a pointer to post-training rather than another hook.

## Where it comes from

- [[notes-on-tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook|Tuning the harness, not the model: a Nemotron 3 Ultra playbook]]

## What this builds on

- [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]]

## How it relates

- Extends [[compaction-timing-is-a-per-model-measurement-not-a-fixed-harness-trigger|Compaction timing is a per-model measurement, not a fixed harness trigger]]: Note A generalizes Note B’s per-model compaction-timing measurement into a broader per-model harness-configuration rule across every knob.
- Extends [[compaction-keeps-stable-state-cached-at-both-the-serving-and-harness-layers|Compaction keeps stable state cached at both the serving and harness layers]]: Note B builds on Note A’s harness/serving split by generalizing compaction timing into a per-model harness-configuration rule across every knob.
