---
title: "Meta-Harness: End-to-End Optimization of Model Harnesses"
type: "raw-source"
url: "https://yoonholee.com/meta-harness/"
author: "Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab, Chelsea Finn"
publication: "Yoonho Lee"
published: "2026-01-01"
archived: "2026-12-03T00:01:30Z"
created: "2026-12-03T00:01:30Z"
date: "2026-12-03"
---

> [!quote] Original source
> **Author(s):** Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab, Chelsea Finn  
> **Title:** Meta-Harness: End-to-End Optimization of Model Harnesses  
> **Published in:** Yoonho Lee  
> **Date:** 2026-01-01  
> **Original:** <https://yoonholee.com/meta-harness/>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-meta-harness-end-to-end-optimization-of-model-harnesses|Source note]]
Themes: [[Loop engineering]]
Why it was archived: How do proposer-hidden selection tasks and the holdout interact across harness-evolution iterations?

## Archived text

This demo shows an earlier search run on a difficult 19-task subset of TerminalBench-2. Starting from Terminus-KIRA at 28.5%, Meta-Harness reaches 46.5% by iteration 7. The final reported harness comes from a separate run.

Click a dot or use the arrow keys to inspect each proposed change and its score. Full-benchmark results on all 89 tasks are in the Results section below.

There are many methods for optimizing text and code with LLM feedback. The key difference is how much the optimizer gets to see. Most prior methods compress everything into a short summary, a scalar score, or a sliding window of recent candidates. That works for small problems, but harness engineering produces failures that are hard to diagnose without seeing the raw execution trace.

          Meta-Harness takes a different approach: it gives the proposer a filesystem containing the full source code, scores, and execution traces of

          every prior candidate. The proposer is a coding agent (Claude Code) that reads what it needs via grep, cat, and

          other standard tools. In practice, this means up to 10M tokens of diagnostic context per step, vs. at most 26K for all prior methods we

          surveyed. The result is that the proposer can trace a failure back to the specific harness decision that caused it, rather than guessing

          from a score. See the paper for details.
        
We follow the online text classification setup of ACE: an LLM receives labeled examples one at a time, updates its memory, and is evaluated on a held-out test set. We search over harnesses with GPT-OSS-120B on three datasets: LawBench (215 classes), Symptom2Disease (22 classes), and USPTO-50k (180 classes). We ran 20 evolution iterations with two candidates per iteration, producing 40 candidate harnesses. All test sets are held out until the final evaluation.

We also directly compare Meta-Harness against two representative program-search methods, OpenEvolve and TTT-Discover (with PUCT selection), giving each the same proposer and evaluation budget. Meta-Harness matches their final accuracy with 10× fewer evaluations, and its final accuracy surpasses theirs by more than 10 points. We attribute this to the filesystem-based interface: both OpenEvolve and PUCT compress history into a fixed prompt format, discarding the execution traces that Meta-Harness uses for targeted diagnosis.

We study retrieval-augmented math solving: a language model is given retrieved examples from a large corpus before attempting each problem. Meta-Harness searches over retrieval programs that can implement arbitrary filtering, branching, and formatting logic using corpus metadata and BM25 scores. The corpus contains ≥500K problems drawn from eight open-source datasets. We evolve a single retrieval harness on a 250-problem search set, then evaluate it on 200 held-out IMO-level problems. The same harness is then tested on five models unseen during search, directly measuring transfer.

TerminalBench-2 evaluates LLM agents on 89 Dockerized tasks spanning code translation, distributed ML setup, systems programming, bioinformatics, and cryptanalysis, with binary pass/fail grading and 5 independent trials per task. These tasks are difficult because they require long-horizon, fully autonomous execution under complex dependencies, truncated terminal outputs, and substantial domain knowledge.

Meta-Harness evolves the full coding harness (system prompts, tool definitions, completion-checking logic, and context management). The proposer reads per-task execution traces (command logs, error messages, timeout behavior) to diagnose failure modes and propose targeted fixes. We initialize search from two strong open baselines, Terminus 2 and Terminus-KIRA.

@inproceedings{lee2026metaharness,

  title={Meta-Harness: End-to-End Optimization of Model Harnesses},

  author={Lee, Yoonho and Nair, Roshen and Zhang, Qizheng and Lee, Kangwook and Khattab, Omar and Finn, Chelsea},

  booktitle={Conference on Language Modeling (COLM)},

  year={2026}

}
