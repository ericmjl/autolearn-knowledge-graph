---
type: "source-note"
title: "Notes on: Every tested self-evolving agent gained tasks while regressing on solved tasks"
raw: "every-tested-self-evolving-agent-gained-tasks-while-regressing-on-solved-tasks"
url: "https://diggingbeagle.com/cases/every-tested-self-evolving-agent-gained-tasks-while-regressing-on-solved-tasks/"
created_at: "2026-12-18T01:03:45Z"
updated_at: "2026-12-18T01:03:45Z"
---

# Notes on: Every tested self-evolving agent gained tasks while regressing on solved tasks

- Source: [[every-tested-self-evolving-agent-gained-tasks-while-regressing-on-solved-tasks]]
- Link: <https://diggingbeagle.com/cases/every-tested-self-evolving-agent-gained-tasks-while-regressing-on-solved-tasks/>

## What it says

A controlled evaluation of self-evolving agent harnesses reports that every one of 16 evolved agents gained between one and 15 solved tasks while losing between two and ten tasks its earlier version solved, so benchmark gains did not imply monotonic capability or safety. The case uses task coverage and held-out transfer instead of a single aggregate score, and argues for a frozen regression and permission suite plus a held-out transfer test before admission.

## Claims drawn from this source

- **Each of 16 evolved agents gained 1-15 solved tasks and lost 2-10 previously solved tasks.** Across 16 self-evolved agents, every system gained between one and 15 newly solved benchmark tasks but also lost between two and ten tasks solved by its earlier version.
- **Task coverage is a changing set, not one scalar score.** The study treats task coverage as a changing set, not one scalar score; some agents improved repeated-run reliability while losing coverage in general tasks.
- **An aggregate benchmark gain conceals per-task losses.** A leaderboard gain or best-parent selection does not ensure monotonic improvement; both a single aggregate benchmark improvement and task-level losses appear in the same reported set.
- **Held-out transfer comparisons lost coverage.** Seven of eight general-task transfer comparisons lost coverage; the finding concerns selected benchmarks, not a universal inability to improve.
- **Production admission needs a pinned regression suite and held-out transfer test.** Production admission should pin an independent suite of previously passed work, especially irreversible tool and authorization behaviors, instead of assuming the next agent version dominates its predecessor because its headline benchmark improved.
- **Evolution-transfer limits are benchmark- and budget-dependent.** The measured performance is benchmark- and budget-dependent; no universal monotonic RL/self-improvement guarantee follows.
