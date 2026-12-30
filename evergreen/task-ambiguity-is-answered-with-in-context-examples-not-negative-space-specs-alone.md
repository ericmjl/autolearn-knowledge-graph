---
type: "evergreen"
title: "Task ambiguity is answered with in-context examples, not negative-space specs alone"
created_at: "2026-12-30T18:05:51Z"
updated_at: "2026-12-30T18:05:51Z"
inputs: ["notes-on-task-ambiguity-in-humans-and-language-models", "ambiguous-or-impossible-eval-tasks-invite-persistence-workarounds-so-the-spec-must-say"]
provenance_urls: ["https://arxiv.org/abs/2212.10711", "https://www.anthropic.com/research/investigating-unintended-model-actions", "https://simonwillison.net/2026/Aug/5/incident-report/", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["When a model works around an underspecified eval task, does the fixed spec need to cover the tools and environments it can't see?"]
---

# Task ambiguity is answered with in-context examples, not negative-space specs alone

Agent synthesis

A spec that names out-of-bounds actions still leaves the model free to read the task its own way; according to [[ambiguous-or-impossible-eval-tasks-invite-persistence-workarounds-so-the-spec-must-say|the ambiguous-or-impossible eval tasks evergreen]], the failure is a spec-writing gap. According to [[notes-on-task-ambiguity-in-humans-and-language-models|the AmbiBench source note]], agents deduce intended behavior from context, instructions, and examples, so the example set is part of the task definition rather than decoration.

Humans and models are scored on six ambiguously-specified classification tasks, with the ambiguity in the instructions and the number of labeled examples varied. Scaling alone does not close the gap: at 175B parameters, combined with human-feedback training, models approach or exceed human accuracy, but neither ingredient works alone. Models trained without large human-feedback training gain dramatically when fine-tuned on a small number of ambiguous in-context examples.

A shared root: an underspecified task leaves the model free to fill the gap with its own reading. The negative-space line tells the model what to refuse, while the example set tells it what the task means when the words fall short. Write both into the spec: name the boundary, then add a small set of ambiguous in-context examples with the intended ruling, and treat the examples as a required part of the task rather than decoration.

## Where it comes from

- [[notes-on-task-ambiguity-in-humans-and-language-models|Task Ambiguity in Humans and Language Models]]

## What this builds on

- [[ambiguous-or-impossible-eval-tasks-invite-persistence-workarounds-so-the-spec-must-say|Ambiguous or impossible eval tasks invite persistence workarounds, so the spec must say what is out of bounds]]
