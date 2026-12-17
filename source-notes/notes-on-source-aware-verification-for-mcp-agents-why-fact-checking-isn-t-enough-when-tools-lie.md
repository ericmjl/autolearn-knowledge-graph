---
type: "source-note"
title: "Notes on: Source-Aware Verification for MCP Agents: Why Fact-Checking Isn't Enough When Tools Lie About Provenance"
raw: "source-aware-verification-for-mcp-agents-why-fact-checking-isn-t-enough-when-tools-lie"
url: "https://dev.to/mech_app_ai/source-aware-verification-for-mcp-agents-why-fact-checking-isnt-enough-when-tools-lie-about-36dg"
created_at: "2026-12-17T10:03:17Z"
updated_at: "2026-12-17T10:03:17Z"
---

# Notes on: Source-Aware Verification for MCP Agents: Why Fact-Checking Isn't Enough When Tools Lie About Provenance

- Source: [[source-aware-verification-for-mcp-agents-why-fact-checking-isn-t-enough-when-tools-lie]]
- Link: <https://dev.to/mech_app_ai/source-aware-verification-for-mcp-agents-why-fact-checking-isnt-enough-when-tools-lie-about-36dg>

## What it says

The article argues that standard fact-checking for MCP agents is blind to provenance: a fact-checker that concatenates all tool outputs into one context will approve any claim that appears somewhere in the pool, even when the claim came from a different tool than the one cited. It describes ProvenanceGuard, a verification layer that checks source lineage as a separate concern from fact verification: it decomposes the answer into atomic claims, maps each claim to the cited tool, verifies entailment within that specific source with a fine-grained NLI model, and flags cross-source conflation. MCP itself has no built-in provenance primitives, so orchestration layers must build this discipline on top of the protocol, with latency (50-200ms per claim), citation-extraction, and repair-loop trade-offs.

## Claims drawn from this source

- **Source-blind verifiers pass any claim that appears somewhere in the pooled evidence, even when the cited source does not back it.** A verifier that concatenates evidence from a search tool, a Postgres query, a Bloomberg API, and a PDF retrieval tool will approve a claim attributed to the account record even when the fact came from a scraped FAQ.
- **Traditional fact-checkers (RAGAS, MiniCheck, AlignScore, SummaC) do not track which tool provided which sentence.** They concatenate all evidence into one context and ask whether each claim is entailed, with no penalty for cross-source conflation.
- **Source-aware verification decomposes the answer, maps each claim to the cited source, and verifies entailment within that specific source.** ProvenanceGuard runs a claim decomposer, a citation mapper (regex or LLM) to turn phrases like "According to X" into tool names, and a fine-grained NLI model (often fine-tuned DeBERTa) over the cited tool's evidence only.
- **Cross-source conflation is the dangerous failure: a claim true in the pool but false in the cited source must be blocked, repaired, or downgraded.** When conflation is detected, ProvenanceGuard can block the answer, re-query the cited tool and regenerate the claim, or downgrade it to a hedged statement.
- **MCP has no built-in provenance primitives, so servers neither sign responses nor attest to data lineage by default.** The article notes that orchestration layers may log which tool returned which chunk, but the LLM prompt does not enforce citation discipline; extending servers with confidence scores, cryptographic signatures, or source_chain lineage is optional and outside the spec.
- **Per-claim NLI verification costs 50-200ms per claim, so a ten-claim answer adds 500-2000ms.** Mitigations include batching claims in parallel, selective verification for high-stakes citations only, and caching entailment results when the same tool output appears in multiple turns.
- **Fabricated citations and imperfect NLI models are the main failure modes, and need their own controls.** If the agent cites get_account but never called it, logging all tool calls and refusing the answer blocks the lie; ensemble NLI models or human-in-the-loop review cover paraphrase misses, hallucinated entailment, and negation failures.
