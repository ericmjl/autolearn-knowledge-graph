---
type: "source-note"
title: "Notes on: LEDGER: Claim-to-Evidence Trace Graphs for Auditing LLM Agents"
raw: "ledger-claim-to-evidence-trace-graphs-for-auditing-llm-agents"
url: "https://arxiv.org/html/2608.18398"
created_at: "2026-12-06T05:01:36Z"
updated_at: "2026-12-06T05:01:36Z"
created: "2026-12-06T05:01:36Z"
date: "2026-12-06"
---
- Archived full text: [[ledger-claim-to-evidence-trace-graphs-for-auditing-llm-agents|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2608.18398>

## What it says

The LEDGER system, from a 2026 arXiv paper, builds a layered trace graph over observed agent sessions so a reviewer can move from a final claim back to the actions, artifacts, and checks behind it. It runs a sidecar tracer alongside an unmodified interactive session, parses messages, tool calls, tool results, file interactions and artifacts into deterministic Trace Records, then groups those records into Evidence Nodes and Workflow Nodes with typed semantic edges (uses, produces, checked_by, supports). Artifact nodes represent inspectable objects such as output files, patches, plots and tables, and cross-layer edges link each workflow-level claim back to the records that support it. Case studies in data analysis and feature addition in an existing codebase show artifact lineage and code grounding, including error-and-repair sequences and which check covered which behavior. The proposed limitation is that the graph structure above the Trace Record layer is model-inferred, not deterministic, so the graph acts as an audit aid rather than a source of truth.

## Claims drawn from this source

- **LEDGER structures agent sessions as layered trace graphs.** A sidecar tracer captures an unmodified interactive session, parses messages, tool calls, outputs, file interactions and artifacts into Trace Records, then groups them into Evidence Nodes and Workflow Nodes. Files, patches, command outputs, tables, plots and other saved objects become artifact nodes with typed edges connecting claims to supporting actions, artifacts and checks.
- **Capture is deterministic while graph structure is inferred.** Trace Records come from deterministic transcript parsing and hook-event logs (Codex SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PermissionRequest, Stop). The Evidence Layer and Workflow Node assignments and edges are produced by a tracer agent reading those records, so they can be incomplete, unstable or wrong.
- **Review moves backward from claims to evidence.** A reviewer can start from a final claim, follow supports edges to relevant artifacts and actions, and inspect the underlying records. In the data-analysis case, the final claim links back to a report, tables and plot and then to script creation, a failed execution, a repair patch and a successful rerun; in the coding case, the final status is tied to specific tests that covered specific behaviors.
- **The graph replaces hand-reconstruction with a traversable audit path.** The graph preserves access to source records while making the link between a claim and its evidence traversable rather than something the user must reconstruct from an event stream. The interface also exposes graph-construction records themselves so reviewers can check how captured records became claims.
- **Future work aims to make trace construction deterministic and verifiable.** The paper proposes replacing model-inferred structure with deterministic or independently verifiable structure, provenance-aware backends for table and transformation dependencies, explicit edge typing that separates temporal, dataflow, validation and evidential relations, and repeated-run studies to test whether reconstructed graphs are stable.

## Entities mentioned

- [[Entities/Concept/evidence-layer|Evidence Layer]] (Concept)
- [[Entities/Concept/evidence-nodes|Evidence Nodes]] (Concept)
- [[Entities/Concept/hand-reconstruction|hand-reconstruction]] (Concept)
- [[Entities/Concept/layered-trace-graph|layered trace graph]] (Concept)
- [[Entities/Concept/trace-records|Trace Records]] (Concept)
- [[Entities/Concept/typed-semantic-edges|typed semantic edges]] (Concept)
- [[Entities/Concept/workflow-nodes|Workflow Nodes]] (Concept)
- [[Entities/Method/deterministic-transcript-parsing|deterministic transcript parsing]] (Method)
- [[Entities/Method/sidecar-tracer|sidecar tracer]] (Method)
- [[Entities/Tool/codex|Codex]] (Tool)
- [[Entities/Tool/ledger|LEDGER]] (Tool)
- [[Entities/Tool/tracer-agent|tracer agent]] (Tool)
