---
type: "source-note"
title: "Notes on: Tencent WorkBuddy Bench: A Multi-Domain Coding-Agent Benchmark with Contamination-Resistant Task Construction"
raw: "tencent-workbuddy-bench-a-multi-domain-coding-agent-benchmark-with-contamination"
url: "https://arxiv.org/abs/2607.20911"
created_at: "2026-12-02T10:01:37Z"
updated_at: "2026-12-02T10:01:37Z"
created: "2026-12-02T10:01:37Z"
date: "2026-12-02"
---
- Archived full text: [[tencent-workbuddy-bench-a-multi-domain-coding-agent-benchmark-with-contamination|Full archived text, with credits]]
- Link: <https://arxiv.org/abs/2607.20911>

## What it says

Tencent WorkBuddy Bench builds a multi-domain coding-agent benchmark across Code, Web, Office, and Security domains. Tasks are reverse-engineered from real commits, pull requests, or business scenarios and rewritten as short, colloquial, role-played requests so that a task's prompt cannot be recovered by web-searching the underlying issue, pull request, or commit thread. The dataset is released openly, so contamination resistance rests on this construction plus dataset versioning rather than secrecy. Four daily-life subsets (repository-level engineering, front-end development, office and business workflows, red-/blue-team security) each carry their own verification style and are scored under a uniform reproducible protocol across two agent harnesses (CodeBuddy Code and Claude Code). Because subsets use different scoring instruments, scores are not comparable across subsets and the suite reports no suite-wide average.

## Claims drawn from this source

- **Tasks are rewritten so the prompt is not recoverable by searching the underlying issue or commit thread.** Rather than adapting public issue text, every task is reverse-engineered from a real commit, pull request, or business scenario and rewritten as a short, colloquial, role-played request, so that a task's prompt is not recoverable by web-searching the underlying issue, pull request, or commit thread.
- **Contamination resistance comes from construction and versioning, not secrecy.** The dataset is released openly - task directories, environment images, evaluation harness, tests, and reference solutions - so contamination resistance rests on this construction together with dataset versioning rather than on secrecy.
- **Four subsets probe complementary real-work facets.** The four subsets - repository-level engineering, front-end development, office and business workflows, and red-/blue-team security - probe complementary facets of real work, each with its own verification style.
- **Tasks run under a uniform, reproducible protocol across harnesses.** All are packaged in a uniform task-directory format and run, under a uniform and reproducible protocol, on two agent harnesses (CodeBuddy Code and Claude Code).
- **Scores are not comparable across subsets.** Because each subset uses a different scoring instrument, scores are not comparable across subsets and the suite reports no suite-wide average.
- **The open release makes the benchmark directly auditable.** The full open release makes the benchmark reproducible end to end and directly auditable, since any third party can re-run each task and inspect its content.

## Entities mentioned

- [[Entities/Concept/contamination-resistance|contamination resistance]] (Concept)
- [[Entities/Concept/secrecy|secrecy]] (Concept)
- [[Entities/Concept/uniform-reproducible-protocol|uniform reproducible protocol]] (Concept)
- [[Entities/Method/dataset-versioning|dataset versioning]] (Method)
- [[Entities/Tool/claude-code|Claude Code]] (Tool)
- [[Entities/Tool/codebuddy-code|CodeBuddy Code]] (Tool)
- [[Entities/Dataset/tencent-workbuddy-bench|Tencent WorkBuddy Bench]] (Dataset)
