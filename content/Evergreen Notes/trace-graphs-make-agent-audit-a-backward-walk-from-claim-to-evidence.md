---
type: "evergreen"
title: "Trace graphs make agent audit a backward walk from claim to evidence"
created_at: "2026-12-06T05:03:48Z"
updated_at: "2026-12-06T05:03:48Z"
inputs: ["notes-on-ledger-claim-to-evidence-trace-graphs-for-auditing-llm-agents", "subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize"]
provenance_urls: ["https://arxiv.org/html/2608.18398", "https://arxiv.org/html/2606.02060", "https://arxiv.org/html/2609.17930v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["Do claim ledgers and dependency tracing extend to tool-use and agent trajectories, or do the audit structures break when actions and tools enter the loop?"]
created: "2026-12-06T05:03:48Z"
date: "2026-12-06"
---
Agent synthesis

Trace graphs make agent audit a backward walk from claim to evidence. The authors of the LEDGER paper capture an unmodified interactive session with a sidecar tracer: messages, tool calls, tool results, file interactions and artifacts become deterministic Trace Records, and the layer above them groups those records into Evidence Nodes and Workflow Nodes joined by typed semantic edges such as uses, produces, checked_by and supports. Artifact nodes represent saved files, patches, command outputs, tables and plots as inspectable objects, so a reviewer can start from a final claim and follow support edges backward through the actions and checks behind it, then open the source records and artifacts at the bottom of the path.

This complements claim-centric auditing of subtle failures. TELBench/DRIFT tracks when a claim is introduced, when it becomes consequential, and which later spans reuse it; LEDGER starts from a similar final conclusion and walks support edges through the work that produced it. Both reject span-level or final-output-only judgment. The shared move is evidence-centered auditing over the run's work rather than its output, and the two notes sit on opposite ends of the same problem: one locates the hidden first mistake, the other maps the support path for a finished claim.

The evidence is a contrast of two case studies. In tabular data analysis, the final claim links back through a report, tables and a plot to script creation, a failed execution, one repair patch and a successful rerun. In feature addition to an existing codebase, one patch becomes separate design and repair phases, each with its own check, so the trace shows which test covered which behavior rather than only reporting one passing run.

The cost of layered graphs is that the structure above capture is inferred. Deterministic hook payloads, copied transcripts and Trace Records give the substrate, but the Evidence Node groupings, Workflow Node assignments and edges are chosen by a tracer agent, so they can be incomplete, unstable or wrong. The graph is an audit aid, not a source of truth; the records behind it stay visible for exactly that reason. Use the graph to find the path, then open the artifact and records at the bottom; never trust the graph layer alone. (see: subtle and spread first mistakes remain the hardest error to localize)

## Where it comes from

- [[notes-on-ledger-claim-to-evidence-trace-graphs-for-auditing-llm-agents|LEDGER: Claim-to-Evidence Trace Graphs for Auditing LLM Agents]]

## What this builds on

- [[subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize|Subtle and spread first mistakes remain the hardest error to localize]]

## Entities mentioned

- [[Entities/Concept/audit-aid|audit aid]] (Concept)
- [[Entities/Concept/evidence-nodes|Evidence Nodes]] (Concept)
- [[Entities/Concept/evidence-centered-auditing|evidence-centered auditing]] (Concept)
- [[Entities/Concept/trace-graphs|Trace graphs]] (Concept)
- [[Entities/Concept/trace-records|Trace Records]] (Concept)
- [[Entities/Concept/workflow-nodes|Workflow Nodes]] (Concept)
- [[Entities/Method/claim-centric-auditing|claim-centric auditing]] (Method)
- [[Entities/Method/sidecar-tracer|sidecar tracer]] (Method)
- [[Entities/Tool/ledger|LEDGER]] (Tool)
- [[Entities/Tool/tracer-agent|tracer agent]] (Tool)
- [[Entities/Dataset/telbench-drift|TELBench/DRIFT]] (Dataset)
