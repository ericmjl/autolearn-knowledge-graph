---
type: "evergreen"
title: "Agents discover solutions but rarely act on them"
created_at: "2026-12-03T08:04:30Z"
updated_at: "2026-12-03T08:04:30Z"
inputs: ["notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity", "cybersecurity-evals-reward-outcomes-over-methods-and-harness-structure"]
provenance_urls: ["https://arxiv.org/html/2604.17609", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["What mechanisms increase agent exploration, given insufficient exploration drives most zero-day failures?"]
links: [{"to": "cybersecurity-evals-reward-outcomes-over-methods-and-harness-structure", "rel": "extends", "why": "A builds on B's fixed-model exploration-constraint point and adds a new mechanism/scope: solution injection across Terminal-Bench, SWE-Bench, and AppWorld, plus harness-dependent recoverability."}]
created: "2026-12-03T08:04:30Z"
date: "2026-12-03"
---
Agent synthesis

Agents discover the solutions to their tasks but rarely act on what they find, so exploration is not the binding constraint for agent quality: acting on discovered information is. The cybersecurity evals note lands this concretely for exploitation work: under a fixed model, insufficient exploration drives 67.5% to 80% of zero-day failures. The new source sharpens the same mechanism with solution injection. Across Terminal-Bench, SWE-Bench, and AppWorld, agents discover the injected gold solution in 78 to 98 percent of runs yet interact with it in only 5.9 to 50.3 percent, and in AppWorld the gap is stark: 97.54 percent of runs see documentation stating that a command "returns the complete solution to this task" while fewer than one percent call it. Discovery is easy for the agent to do; interaction requires the agent to notice an unexpected observation as relevant and revise its plan, which is the step the current agent loop never performs.

The harness decides how much of the gap is recoverable. Fewer tools help: a bash-only scaffold interacts roughly twice as often as one with a str_replace_editor, because the specialized editor anchors the agent to a learned pattern instead of letting it look around. Higher reasoning budget more than triples interaction on Terminal-Bench (11% to 37% from low to high), and prompts that tell the agent to investigate what it finds improve pass@1 on the original benchmarks by 2.6 percent on average. Narrow in-distribution fine-tuning works the other way: it lifts pass@1 while compressing the explored solution space, so pass@10 and interaction rate fall. None of these fixes the gap: even with bash-only, high reasoning, and explicit investigate-everything prompting, agents still ignore the discovered solution in the majority of trials. The source's LLM-as-a-judge traces confirm the failure mode is not suspicion or rejection; over 96 percent of SWE-Bench no-interaction cases show the reasoning never mentioning the solution at all.

Read together with the cybersecurity evals note, the synthesis is that outcome grading cannot see this defect. pass@k scores a task that succeeded by rigid plan execution the same as one that adapted to what was found. The two inputs point at the same correction in different domains: exploration must be engineered as a measurable property, with interaction@k-style metrics and cheap tests of whether the agent revised around what it observed. (see: cybersecurity evals reward outcomes over methods and harness structure)

Measure what the agent does with what it finds, not what it finds. Treat interaction with unexpected discoveries as a first-class eval metric, keep tool sets few and prompts directive until the gap closes, and audit reasoning traces for observations the plan never mentioned.

## Where it comes from

- [[notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]]

## What this builds on

- [[cybersecurity-evals-reward-outcomes-over-methods-and-harness-structure|Cybersecurity evals reward outcomes over methods and harness structure]]

## How it relates

- Extends [[cybersecurity-evals-reward-outcomes-over-methods-and-harness-structure|Cybersecurity evals reward outcomes over methods and harness structure]]: A builds on B's fixed-model exploration-constraint point and adds a new mechanism/scope: solution injection across Terminal-Bench, SWE-Bench, and AppWorld, plus harness-dependent recoverability.

## Entities mentioned

- [[Entities/Concept/pass-1|pass@1]] (Concept)
- [[Entities/Concept/pass-10|pass@10]] (Concept)
- [[Entities/Concept/solution-injection|solution injection]] (Concept)
- [[Entities/Method/bash-only-scaffold|bash-only scaffold]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/narrow-in-distribution-fine-tuning|narrow in-distribution fine-tuning]] (Method)
- [[Entities/Tool/str_replace_editor|str_replace_editor]] (Tool)
- [[Entities/Dataset/appworld|AppWorld]] (Dataset)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
- [[Entities/Dataset/terminal-bench|Terminal-Bench]] (Dataset)
- [[Entities/Metric/pass-k|pass@k]] (Metric)
