---
type: "source-note"
title: "Notes on: From Agent Traces to Trust: A Survey of Evidence Tracing and Execution Provenance in LLM Agents"
raw: "from-agent-traces-to-trust-a-survey-of-evidence-tracing-and-execution-provenance-in-llm"
url: "https://arxiv.org/html/2606.04990"
created_at: "2026-12-25T03:02:24Z"
updated_at: "2026-12-25T03:02:24Z"
---

# Notes on: From Agent Traces to Trust: A Survey of Evidence Tracing and Execution Provenance in LLM Agents

- Source: [[from-agent-traces-to-trust-a-survey-of-evidence-tracing-and-execution-provenance-in-llm]]
- Link: <https://arxiv.org/html/2606.04990>

## What it says

A curated survey of 71 works (51 peer-reviewed papers, 17 preprints, 3 standards) organized as a framework of execution provenance, a typed graph over an agent run, and evidence tracing, its projection onto claim-support relations. It argues that final-answer correctness alone cannot establish process-level trust: even a correct answer does not reveal which evidence supported each claim, whether tool calls were justified, or whether memory influenced decisions. The survey defines six dimensions of trace sources, units, relations, granularity and timing, representation, and trust functions, nine provenance relations, and two cross-cutting attributes, provenance origin (Instrumented, Inferred, Declared, Derived) and trace assurance. It finds three gaps: limited integration of fine-grained provenance with multiple trust functions, no benchmark evaluating the complete provenance chain, and little reporting of tamper-evident or attested traces.

## Claims drawn from this source

- **Final-answer correctness cannot reveal which evidence supported each claim.** Even a correct answer does not reveal which evidence supported its claims, whether tool calls were justified, how memory shaped decisions, or where execution failures originated; the survey's core contribution is the typed execution-provenance graph and its evidence-tracing projection that separate what happened from what supported the outcome.
- **A declared citation is the weakest provenance origin.** Declared edges are agent self-reports, such as a generated citation, and are the weakest: a declared citation need not support the claim it annotates, which is precisely the failure that source-checking work measures (Wu et al., 2025). Instrumented edges are reproducible from the log alone; Depend-on is Inferred only, since counterfactual dependence requires replay, ablation, or information-flow tracking.
- **Cited and omitted are predicates distinct from Support.** A source may be Cited, asserted by the agent as supporting, without being Supported, and a relevant passage may be available but Omitted from the answer; evidence graphs distinguish evidence availability from evidence use, and Cited and Omitted are derived predicates rather than additional taxonomy relations.
- **Task success is not a reliable proxy for defense quality.** A defense that correctly blocks a poisoned memory item removes a Trigger that never carried Support; under assumptions that poisoned items are a small fraction retrieved only for targeted queries, answers to unaffected queries need not change and aggregate accuracy may move only slightly while the defense works. Dependency coverage should be reported separately from answer accuracy.
- **Runtime tool-use safety needs parameter-level lineage, not just tool-level permission checks.** Agent-Sentry tracks the sources of values flowing into sensitive tool arguments (per-argument data flow) and uses user-intent alignment to assess proposed calls, showing that access control and provenance are complementary: capability policies delimit tools and resources, while provenance and runtime rules decide whether an action proceeds, is restricted, requires confirmation, or is blocked.
- **No benchmark in the catalog evaluates the complete provenance chain.** Existing benchmarks cover RAG attribution, citation evaluation, tool-use safety, memory, and multi-agent analysis, but none in the survey's catalog evaluates complete provenance across evidence, tools, memory, traces, safety, and recovery. Fine-grained systems integrate with only one or two trust functions, and the sharpest gaps cluster in runtime enforcement, information-flow auditing, and observability.
- **Memory accountability is supplied mostly from outside memory systems.** Systems such as Fides and NeuroTaint reach full support on conflict handling and evidence-aware verification but observe memory from outside rather than recording their own lineage, so they establish conflict and support during the current run, not the item's session-long history; staleness remains partial even for them.
