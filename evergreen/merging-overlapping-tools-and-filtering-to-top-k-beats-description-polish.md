---
type: "evergreen"
title: "Merging overlapping tools and filtering to top-k beats description polish"
created_at: "2026-12-11T06:10:19Z"
updated_at: "2026-12-11T06:10:19Z"
inputs: ["notes-on-toolscope-enhancing-llm-agent-tool-use-through-tool-merging-and-context-aware-filtering", "well-crafted-tool-interfaces-rival-model-choice"]
provenance_urls: ["https://arxiv.org/html/2510.20036", "https://agentengineering.org/articles/designing-tools-for-agents/", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Does the evidence that well-crafted tool interfaces rival model choice hold under larger tool catalogs or multi-agent settings?"]
---

# Merging overlapping tools and filtering to top-k beats description polish

Agent synthesis

Well-crafted tool interfaces still rival model choice, and the large-catalog evidence says they keep rivaling it once the toolset itself is cleaned and filtered.

The mechanism comes from how the agent programs against what the interface exposes. In a large catalog, overlapping names and descriptions add ambiguity, and a crowded context window turns the agent into a weaker selector. [[well-crafted-tool-interfaces-rival-model-choice|The sampled note]] shows that description precision, poka-yoke schemas, and errors that name the confusion keep an agent on-task far better than a stronger model behind a sloppy surface, but description polish does not merge duplicates or trim the candidate pool. In [[notes-on-toolscope-enhancing-llm-agent-tool-use-through-tool-merging-and-context-aware-filtering|ToolScope]], the same failure shows up at the toolset layer: redundant tools with overlapping names and descriptions degrade selection, and only the top-k tools fit the window.

The evidence is concrete. In [[notes-on-toolscope-enhancing-llm-agent-tool-use-through-tool-merging-and-context-aware-filtering|ToolScope]], an automated merger with an LLM Auto-Correction stage consolidates overlapping tools (82-95% call-level coverage, 80-96% capability coverage, 95.4% correct merge decisions on 48 BFCL clusters), and a hybrid sparse-plus-dense retriever passes only the top-k tools to the agent, cutting average context length from 32,563 to 469 tokens on BFCL (98.6%), 292,107 to 317 on Seal-Tools (99.9%), and 136,352 to 2,076 on UltraTool (98.5%). Selection accuracy rises 34.6% on Seal-Tools, 38.6% on UltraTool, and 8.8% on BFCL across GPT-4o, LLaMA-3.3-70B and Command-R-08-2024, with 85.7%, 95.0%, and 72.7% CSR maintained even for low-quality documentation, and a 20-query end-to-end check reaching 80% final answer accuracy against 30% for BM25 and 40% for dense retrieval.

The synthesis is that the tool-interface advantage holds, but its binding constraint moves from description wording to catalog structure. [[well-crafted-tool-interfaces-rival-model-choice|The sampled note]] names interface craft as the lever; the new evidence shows that the lever has two halves, polish on the tool and hygiene on the pool. Clean the catalog first, filter to the top-k, then keep the ACI discipline on the surviving surface.

## Where it comes from

- [[notes-on-toolscope-enhancing-llm-agent-tool-use-through-tool-merging-and-context-aware-filtering|ToolScope: Enhancing LLM Agent Tool Use through Tool Merging and Context-Aware Filtering]]

## What this builds on

- [[well-crafted-tool-interfaces-rival-model-choice|Well-crafted tool interfaces rival model choice]]
