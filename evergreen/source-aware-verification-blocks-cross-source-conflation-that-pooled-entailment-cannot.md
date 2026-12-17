---
type: "evergreen"
title: "Source-aware verification blocks cross-source conflation that pooled entailment cannot"
created_at: "2026-12-17T10:13:08Z"
updated_at: "2026-12-17T10:13:08Z"
inputs: ["notes-on-source-aware-verification-for-mcp-agents-why-fact-checking-isn-t-enough-when-tools-lie", "choose-verifiers-by-decoupled-evidence-not-aggregate-recall"]
provenance_urls: ["https://dev.to/mech_app_ai/source-aware-verification-for-mcp-agents-why-fact-checking-isnt-enough-when-tools-lie-about-36dg", "https://aclanthology.org/2026.emnlp-main.157/", "https://ape.socialcatalystlab.org/verify", "https://www.ai21.com/blog/you-need-a-verifier/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["What decoupled evidence channels does a verifier need to stay out of the shared-premise trap, and how do teams measure premise-blindness in practice?"]
---

# Source-aware verification blocks cross-source conflation that pooled entailment cannot

Agent synthesis

Source-aware verification closes the gap pooled entailment cannot close: a verifier that concatenates every tool output into one context will approve a claim supported anywhere in the pool, even when the cited tool never backed it. In [[notes-on-source-aware-verification-for-mcp-agents-why-fact-checking-isn-t-enough-when-tools-lie|the source-aware verification source]], ProvenanceGuard makes that separation concrete: it decomposes the answer into atomic claims, maps each claim to the tool the agent cited, and runs fine-grained NLI entailment inside that cited source's output only, then blocks the answer or downgrades the claim to a hedged statement when conflation shows up. That is the lineage-level counterpart of the premise-level fix in [[choose-verifiers-by-decoupled-evidence-not-aggregate-recall|the decoupled-evidence verifier note]]: one separates the verifier from premises the generator shares, the other separates each claim from the rest of the pool.

The two layers fail differently. Premise decoupling measures how a verifier flips on per-question outcomes; source decoupling measures whether each claim actually comes from the tool it names. ProvenanceGuard pays 50-200ms per claim for NLI, 500-2000ms for a ten-claim answer, so batch verification, selective checks on high-stakes citations, and cached entailment keep the overhead survivable. The residual failure mode is an agent fabricating its citation, and the control is logging tool invocations so a citation to a tool the agent never called gets blocked; the NLI model itself needs ensembling or human review for paraphrase, negation, and hallucinated-entailment misses. (see: [[choose-verifiers-by-decoupled-evidence-not-aggregate-recall|decoupled evidence beats shared premises for verifiers]])

Build both channels into the verifier: keep verifier premises separate from the generator's, keep each claim's evidence scoped to the cited tool, and budget the 500-2000ms verification overhead before wiring the agent to consequences.

## Where it comes from

- [[notes-on-source-aware-verification-for-mcp-agents-why-fact-checking-isn-t-enough-when-tools-lie|Source-Aware Verification for MCP Agents: Why Fact-Checking Isn't Enough When Tools Lie About Provenance]]

## What this builds on

- [[choose-verifiers-by-decoupled-evidence-not-aggregate-recall|Choose verifiers by decoupled evidence, not aggregate recall]]
