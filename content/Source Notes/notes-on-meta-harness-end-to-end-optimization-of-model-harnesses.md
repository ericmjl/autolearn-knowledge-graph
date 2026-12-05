---
type: "source-note"
title: "Notes on: Meta-Harness: End-to-End Optimization of Model Harnesses"
raw: "meta-harness-end-to-end-optimization-of-model-harnesses"
url: "https://yoonholee.com/meta-harness/"
created_at: "2026-12-03T00:01:49Z"
updated_at: "2026-12-03T00:01:49Z"
created: "2026-12-03T00:01:49Z"
date: "2026-12-03"
---
- Archived full text: [[meta-harness-end-to-end-optimization-of-model-harnesses|Full archived text, with credits]]
- Link: <https://yoonholee.com/meta-harness/>

## What it says

Meta-Harness, by Yoonho Lee et al., optimizes the full coding harness (system prompts, tool definitions, completion-checking logic, context management) by giving the proposer a filesystem holding the source, scores, and execution traces of every prior candidate instead of a compressed summary. It runs online evolution: labeled examples one at a time, memory updates, held-out test sets, and it reports large accuracy gains over prior program-search methods with 10x fewer evaluations. The same harness is evaluated on unseen test sets and unseen models to measure transfer.

## Claims drawn from this source

- **The proposer gets up to 10M tokens of diagnostic context per step, versus at most 26K for prior methods.** Meta-Harness gives the proposer a filesystem containing the full source code, scores, and execution traces of every prior candidate, so the proposer can trace a failure back to the specific harness decision that caused it rather than guessing from a score alone.
- **Evolution happens online with held-out test sets until final evaluation.** Following the online text classification setup of ACE, an LLM receives labeled examples one at a time, updates its memory, and is evaluated on a held-out test set. The team ran 20 evolution iterations with two candidates per iteration, producing 40 candidate harnesses, and all test sets were held out until the final evaluation.
- **Meta-Harness matches OpenEvolve and TTT-Discover accuracy with 10x fewer evaluations.** Given the same proposer and evaluation budget, Meta-Harness matches the final accuracy of OpenEvolve and TTT-Discover (with PUCT selection) at 10x fewer evaluations, and its final accuracy surpasses theirs by more than 10 points, attributed to the filesystem-based interface rather than compressed history.
- **A single evolved harness transfers to unseen models and unseen problems.** For retrieval-augmented math solving, the team evolved a single retrieval harness on a 250-problem search set, evaluated it on 200 held-out IMO-level problems, and then tested that same harness on five models unseen during search.
- **TerminalBench-2 is 89 Dockerized tasks with binary pass/fail grading and 5 independent trials per task.** TerminalBench-2 evaluates LLM agents on 89 Dockerized tasks spanning code translation, distributed ML setup, systems programming, bioinformatics, and cryptanalysis, with binary pass/fail grading and 5 independent trials per task, requiring long-horizon fully autonomous execution.
- **Starting from Terminus-KIRA at 28.5%, Meta-Harness reaches 46.5% by iteration 7 on a difficult 19-task subset.** The demo shows the search approach, starting from Terminus-KIRA at 28.5% on a difficult 19-task subset of TerminalBench-2, reaching 46.5% by iteration 7. The proposer reads per-task execution traces (command logs, error messages, timeout behavior) to diagnose failure modes and propose targeted fixes.

## Entities mentioned

- [[Entities/Method/meta-harness|Meta-Harness]] (Method)
- [[Entities/Method/openevolve|OpenEvolve]] (Method)
- [[Entities/Method/puct|PUCT]] (Method)
- [[Entities/Method/ttt-discover|TTT-Discover]] (Method)
- [[Entities/Tool/terminus-kira|Terminus-KIRA]] (Tool)
- [[Entities/Dataset/terminalbench-2|TerminalBench-2]] (Dataset)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/binary-pass-fail-grading|binary pass/fail grading]] (Metric)
- [[Entities/Person/yoonho-lee|Yoonho Lee]] (Person)
