---
type: "source-note"
title: "Notes on: ToolScope: Enhancing LLM Agent Tool Use through Tool Merging and Context-Aware Filtering"
raw: "toolscope-enhancing-llm-agent-tool-use-through-tool-merging-and-context-aware-filtering"
url: "https://arxiv.org/html/2510.20036"
created_at: "2026-12-11T06:04:09Z"
updated_at: "2026-12-11T06:04:09Z"
---

# Notes on: ToolScope: Enhancing LLM Agent Tool Use through Tool Merging and Context-Aware Filtering

- Source: [[toolscope-enhancing-llm-agent-tool-use-through-tool-merging-and-context-aware-filtering]]
- Link: <https://arxiv.org/html/2510.20036>

## What it says

ToolScope targets the two failure drivers in large toolsets: semantically redundant tools with overlapping names and descriptions, and the input context limits that prevent an agent from considering many tools per query. It pairs a graph-based ToolScopeMerger, which consolidates overlapping tools and audits its merges with an LLM Auto-Correction step, with a ToolScopeRetriever that ranks and selects only the top-k tools for each query using hybrid sparse-plus-dense retrieval and a cross-encoder reranker. The authors report large accuracy gains across Seal-Tools, BFCL, and UltraTool and large context-length reductions, with functionality largely preserved through merging and notable robustness to low-quality documentation.

## Claims drawn from this source

- **Semantic overlap and context limits both degrade tool selection in large toolsets.** The paper states that overlapping tool descriptions introduce ambiguity that reduces retrieval and selection accuracy, and that strict input context limits prevent the agent from reasoning over many tools per query; both issues worsen as toolsets grow.
- **ToolScopeMerger consolidates redundant tools while preserving functionality.** The merger uses embedding-based candidate grouping, LLM relationship classification, connected-component pruning, and Auto-Correction. It reports 82-95% call-level coverage and 80-96% capability-level coverage, with 82.0% of rare capabilities (<=3 occurrences) preserved on BFCL, 95.8% on Seal-Tools and 86.4% on UltraTool.
- **Manual validation is replaced by an LLM Auto-Correction stage.** Human evaluation of 48 BFCL merged clusters shows 95.4% correct merge decisions, and the Auto-Correction module reaches 94.4% F1 (95.5% precision, 93.3% recall). Auto-Correction adds 1.5-2.9% CSR on Seal-Tools and 2.9-7.9% on UltraTool.
- **ToolScopeRetriever compresses context to a small fraction.** Only the top-k tools per query are passed to the agent, reducing average total context length from 32,563 to 469 tokens on BFCL (98.6%), from 292,107 to 317 on Seal-Tools (99.9%), and from 136,352 to 2,076 on UltraTool (98.5%).
- **ToolScope improves tool selection accuracy across models.** Gains over strong BM25 and Dense baselines are +34.6% on Seal-Tools, +38.6% on UltraTool and +8.8% on BFCL across GPT-4o, LLaMA-3.3-70B and Command-R-08-2024. Retriever recall@10 also rises from 0.550 to 0.935 on Seal-Tools and from 0.945 to 0.985 on BFCL.
- **Merging carries the dominant accuracy gain.** With the reranker off, enabling the merger boosts CSR by 22.0% on Seal-Tools, 5.0% on BFCL and 7.0% on UltraTool; it also shrinks the raw toolset by 14.0% on BFCL, 2.1% on Seal-Tools and 25.3% on UltraTool.
- **ToolScope remains effective on low-quality documentation.** Human validation confirms GPT-4o's scoring tracks human judgment, and ToolScope maintains CSR of 85.7% (BFCL), 95.0% (Seal-Tools) and 72.7% (UltraTool) for low-quality tools.
- **Small-scale end-to-end gains materialize.** In a 20-query end-to-end evaluation, ToolScope reaches 80% final answer accuracy versus BM25 (30%) and dense retrieval (40%).
