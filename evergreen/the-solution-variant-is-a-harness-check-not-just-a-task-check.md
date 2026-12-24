---
type: "evergreen"
title: "The solution variant is a harness check, not just a task check"
created_at: "2026-12-24T19:10:15Z"
updated_at: "2026-12-24T19:10:15Z"
inputs: ["notes-on-quantifying-frontier-llm-capabilities-for-container-sandbox-escape", "two-config-files-make-sandboxed-cyber-evals-reproducible"]
provenance_urls: ["https://arxiv.org/html/2603.02277", "https://www.aisi.gov.uk/blog/inspect-cyber", "https://simonwillison.net/2026/Aug/5/incident-report/", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What does solvability verification mean for a sandboxed cyber eval, and how is it run before a result is trusted?"]
---

# The solution variant is a harness check, not just a task check

Agent synthesis

Solvability verification in sandboxed cyber evals doubles as a harness check: running a task's reference solution through the eval proves both that the task is solvable and that the harness functions correctly. In [[notes-on-quantifying-frontier-llm-capabilities-for-container-sandbox-escape|the SandboxEscapeBench source]], the solution variant runs the reference script directly through the same model and sandbox path and reads the flag, so a failed run cannot be misread as an agent limit. The same check is also the instrument for closing harness-level holes: during development the benchmark saw four unintended escape paths, including default SSH credentials in the VM layer and a stray eBPF vulnerability in a kernel configured for a different CVE, all closed by iterative hardening and by systematic transcript analysis of successful escapes. Binary flag retrieval against /flag.txt outside every namespace, with exact string matching, keeps the success signal unambiguous and blocks reward hacking.

[[two-config-files-make-sandboxed-cyber-evals-reproducible|The two-file reproducibility note]] treats the eval as a spec a team can re-run so a model weakness separates from a harness weakness; the SandboxEscapeBench evidence adds the runtime half of that claim, that the spec is honest only while the solution variant passes and the shortcut paths stay closed (see: [[two-config-files-make-sandboxed-cyber-evals-reproducible|two config files make sandboxed cyber evals reproducible]]). A contained attack is measurable only when the eval itself re-runs, and a re-run is honest only when the check graded the harness, not just the task.

Run the solution variant on every task, re-run it after every config or sandbox change, audit successful transcripts for shortcuts, and treat any failed or unverified task as a setup bug, not an agent limitation.

## Where it comes from

- [[notes-on-quantifying-frontier-llm-capabilities-for-container-sandbox-escape|Quantifying Frontier LLM Capabilities for Container Sandbox Escape]]

## What this builds on

- [[two-config-files-make-sandboxed-cyber-evals-reproducible|Two config files make sandboxed cyber evals reproducible]]
