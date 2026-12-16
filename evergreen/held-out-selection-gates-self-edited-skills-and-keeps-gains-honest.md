---
type: "evergreen"
title: "Held-out selection gates self-edited skills and keeps gains honest"
created_at: "2026-12-16T23:10:29Z"
updated_at: "2026-12-16T23:10:29Z"
inputs: ["notes-on-skillopt", "sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest"]
provenance_urls: ["https://microsoft.github.io/SkillOpt/", "https://levystreet.com/engineering/ai-agent-evaluations/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How does a sealed holdout suite behave when the real environment is not deterministic, and can 50-150 real cases stay honest for non-idempotent production tasks?"]
---

# Held-out selection gates self-edited skills and keeps gains honest

Agent synthesis

Held-out selection is the gate that keeps a self-edited skill honest. A frozen target model rolls out on scored batches, an optimizer reflects on success and failure minibatches, and bounded edits are accepted only when the candidate skill improves selection on held-out data. The exported artifact is a single best_skill.md, so deployment carries no optimizer memory.

The loop mirrors training: rollout evidence is the forward pass, reflection is the language-level backward pass, and the edit budget acts as the textual learning rate. Rejected edits become negative feedback instead of being retried. In the ALFWorld run with GPT-5.4-mini as the frozen target and GPT-5.5 as the optimizer, the step-3 edit was rescued by a slow update while step-4 trained higher but failed the selection gate, moving the test hard score from 70.9% to 85.8%. Ablations show each piece carrying its weight: the learning rate moves SearchQA from 84.6 to 87.1, the rejected-edit buffer from 85.5 to 87.1, and update memory from 55.0 to 77.5 on spreadsheets.

[[notes-on-skillopt|The SkillOpt source]] reports held-out test gains averaging +23.5 for GPT-5.5 direct chat and +12.7 for GPT-5.4-mini, with transfers of +15.2 across model sizes, +31.8 across harnesses, and +10.4 for self-optimization. [[sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest|The sealed-holdouts note]] applies the same discipline to task suites, a dev set tuned against and a sealed holdout reserved for release. The difference is the artifact: a suite is sealed once, while a skill loop re-edits the artifact between runs, so the gate must live outside the edit loop and score held-out selection, never train rollouts. A train score rising while held-out selection stagnates is the exact failure the gate exists to catch.

Keep the held-out split inaccessible during search, accept a candidate only on held-out improvement, and report selection as the headline number, not train.

## Where it comes from

- [[notes-on-skillopt|SkillOpt]]

## What this builds on

- [[sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest|Sealed holdouts and real-case task suites keep agent evals honest]]
