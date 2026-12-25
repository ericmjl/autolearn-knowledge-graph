---
type: "evergreen"
title: "An agent-asserted citation is the weakest provenance edge"
created_at: "2026-12-25T03:08:34Z"
updated_at: "2026-12-25T03:11:21Z"
inputs: ["notes-on-from-agent-traces-to-trust-a-survey-of-evidence-tracing-and-execution-provenance-in-llm", "source-aware-verification-blocks-cross-source-conflation-that-pooled-entailment-cannot"]
provenance_urls: ["https://arxiv.org/html/2606.04990", "https://dev.to/mech_app_ai/source-aware-verification-for-mcp-agents-why-fact-checking-isnt-enough-when-tools-lie-about-36dg", "https://aclanthology.org/2026.emnlp-main.157/", "https://ape.socialcatalystlab.org/verify", "https://www.ai21.com/blog/you-need-a-verifier/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["When a verifier scopes entailment to a cited tool, what does it do about an agent that fabricates the citation itself or cites a tool it never called?"]
---

# An agent-asserted citation is the weakest provenance edge

Agent synthesis

An agent-asserted citation is the weakest provenance edge: it need not support the claim it annotates. According to [[notes-on-from-agent-traces-to-trust-a-survey-of-evidence-tracing-and-execution-provenance-in-llm|the provenance survey]], provenance origin has four values, Instrumented, Inferred, Declared, and Derived. Instrumented edges are reproducible from the log alone, Inferred edges like Depend-on require replay or ablation, and Declared edges are agent self-reports like a generated citation. A provenance graph is therefore heterogeneous in reliability.

That attribute tells a verifier where to spend its budget. Pooled entailment over the whole pool approves a claim supported anywhere in it, and [[source-aware-verification-blocks-cross-source-conflation-that-pooled-entailment-cannot|the source-aware verification note]] blocks that by scoping entailment to the cited tool. ProvenanceGuard decomposes the answer into atomic claims, maps each claim to the tool the agent cited, and runs fine-grained NLI inside that cited tool's output only, at 50-200ms per claim. A citation the agent never backs with an invocation cannot ride that path at all.

According to [[notes-on-from-agent-traces-to-trust-a-survey-of-evidence-tracing-and-execution-provenance-in-llm|the provenance survey]], task success is not a reliable proxy for defense quality either: a defense that removes a Trigger with no Support can leave answer accuracy almost unchanged while working. A claim-level entailment score misses the failure underneath, so blocked-fabrication counts must be reported separately from answer accuracy. (see: [[source-aware-verification-blocks-cross-source-conflation-that-pooled-entailment-cannot|source-aware verification blocks cross-source conflation]])

Build the verifier in two layers. Log every tool invocation, scope entailment to the cited tool for the semantic layer, and treat the Declared value as untrusted until an annotation protocol or replay confirms it. Report the blocked-fabrication rate next to the answer score, because the two can come apart while the agent still scores well.

## Where it comes from

- [[notes-on-from-agent-traces-to-trust-a-survey-of-evidence-tracing-and-execution-provenance-in-llm|From Agent Traces to Trust: A Survey of Evidence Tracing and Execution Provenance in LLM Agents]]

## What this builds on

- [[source-aware-verification-blocks-cross-source-conflation-that-pooled-entailment-cannot|Source-aware verification blocks cross-source conflation that pooled entailment cannot]]
