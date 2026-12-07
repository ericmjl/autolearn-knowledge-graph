---
type: "source-note"
title: "Notes on: When to use multi-agent systems (and when not to)"
raw: "when-to-use-multi-agent-systems-and-when-not-to"
url: "https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them"
created_at: "2026-12-07T00:02:17Z"
updated_at: "2026-12-07T00:02:17Z"
---

# Notes on: When to use multi-agent systems (and when not to)

- Source: [[when-to-use-multi-agent-systems-and-when-not-to]]
- Link: <https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them>

## What it says

Anthropic's article explains when multiple agents outperform a single agent: three cases (context pollution, parallelization, specialization), with a decision framework, decomposition rules, and a verification subagent pattern. Start with a single agent and add coordination only when genuine constraints justify it.

## Claims drawn from this source

- **Multi-agent systems use 3-10x more tokens than single-agent approaches for equivalent tasks.** Multi-agent implementations typically use 3-10x more tokens than single-agent approaches for equivalent tasks, due to duplicated context, coordination messages, and summarizing results for handoffs.
- **Three situations where multi-agent consistently outperform a single agent.** Multi-agent systems consistently outperform when context pollution degrades performance, when tasks can run in parallel, and when specialization improves tool selection or task focus.
- **Context isolation pays off when subtasks generate over 1000 tokens of mostly irrelevant detail.** Context isolation is most effective when subtasks generate high context volume (more than 1000 tokens) but most of that information is irrelevant to the main task, when the subtask is well-defined, and for lookup operations that require filtering before use.
- **Parallelization buys thoroughness, not speed.** Parallel subagents cover more ground in large or multi-angle search spaces, but multi-agent systems often take longer overall than single-agent systems because of increased total computation.
- **Specialization helps when tools pile up or domains conflict.** Three signals suggest tool specialization helps: an agent with 20+ tools struggles to select among them, tools spanning multiple unrelated domains confuse selection, and adding new tools degrades performance on existing tasks.
- **Decompose by context, not by problem type.** Problem-centric decomposition splits work by type of work and causes a telephone game in which context is lost at every handoff; context-centric decomposition groups work by what context it requires.
- **Verification subagents succeed by needing minimal context.** A verifier can blackbox-test an artifact without the history of how it was built; the early-victory failure mode needs concrete criteria, comprehensive checks, negative tests, and explicit do-not-shortcut instructions.
- **Start with the simplest approach that works.** Before adding coordination complexity, confirm that genuine constraints exist, that decomposition follows context rather than problem type, and that clear verification points exist.
