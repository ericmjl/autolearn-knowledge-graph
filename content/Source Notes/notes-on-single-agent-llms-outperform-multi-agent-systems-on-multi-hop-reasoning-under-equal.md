---
type: "source-note"
title: "Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets"
raw: "single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal"
url: "https://arxiv.org/html/2604.02460v1"
created_at: "2026-11-29T02:01:28Z"
updated_at: "2026-11-29T02:01:28Z"
created: "2026-11-29T02:01:28Z"
date: "2026-11-29"
---
- Archived full text: [[single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2604.02460v1>

## What it says

This paper revisits single-agent (SAS) versus multi-agent (MAS) LLM systems under matched reasoning-token budgets for multi-hop reasoning. It argues via the Data Processing Inequality that message-passing between agents discards information, so SAS is information-efficient. In a controlled study across Qwen3, DeepSeek-R1-Distill-Llama, and Gemini 2.5 on FRAMES and MuSiQue 4-hop, SAS consistently matches or beats five MAS architectures (Sequential, Subtask-parallel, Parallel-roles, Debate, Ensemble) under equal thinking-token budgets, consuming fewer tokens. Multi-agent systems become competitive only when a single agent's effective context utilization degrades, as with masking or substitution corruption at heavy levels. The authors also find API-based budget accounting artifacts and paraphrase-based benchmark vulnerabilities that inflate apparent MAS gains, and attribute MAS's rare wins to over-exploration plus extraction errors versus SAS's tighter constraint anchoring.

## Claims drawn from this source

- **Under matched thinking-token budgets, single-agent systems match or outperform multi-agent systems.** Across Qwen3-30B-A3B, DeepSeek-R1-Distill-Llama-70B, and Gemini 2.5 Flash/Pro on FRAMES and MuSiQue 4-hop, SAS is the best-performing system or statistically indistinguishable from the best at all budgets except 100 tokens.
- **SAS uses far fewer thinking tokens than MAS while achieving equal or better results.** SAS consumes much less thinking token than any MAS variant under the same requested budget, especially for Gemini, whose single-call thinking channel plateaus well below the requested budget while MAS surfaces more visible thought content via multiple calls.
- **MAS becomes competitive only when single-agent effective context utilization degrades.** Under masking and substitution corruption at alpha=0.7 for Qwen3 on MuSiQue, Sequential MAS clearly beats SAS; at alpha=0.3 SAS leads, and at alpha=0.5 the systems are roughly tied.
- **API-based budget control is unreliable and can misstate effective computation.** API-reported token counts are unreliable and the proxy visible-token count is non-linear with the requested budget, making apples-to-apples compute comparison intractable, particularly for Gemini 2.5.
- **Benchmarks may suffer memorization from pretraining, exposed by paraphrasing.** Light rule-based paraphrasing hurt SAS (Gemini SAS 0.331 to 0.326), while deep LLM-based paraphrasing improved Gemini SAS from 0.331 to 0.358 at 1k tokens, suggesting original questions overfit to pretraining.
- **Sequential MAS over-explores and fails at extraction; SAS anchors tightly and under-explores.** Sequential MAS writes longer thoughts and canvasses 2x more entities than SAS, surfacing the gold in 41.7% (Gemini) and 56.7% (Qwen3) of thoughts, while SAS keeps tighter lexical overlap with the question; both sides show extraction failures in final answers.
- **Budget has diminishing returns past ~1-2k thinking tokens.** Performance improves with budget then flattens; the 1000/2000 thinking-token average is already close to the 5000/10000 average, with models saturating or over-exploring at high budgets.
- **Information-theoretically, MAS cannot exceed SAS on a fixed budget, but can win under degraded context.** By the Data Processing Inequality, messages passed between agents discard information relative to full context, so SAS is information-efficient under perfect utilization; when effective context degrades, structured MAS pipelines with filtering and decomposition can become competitive.

## Entities mentioned

- [[Entities/Concept/data-processing-inequality|Data Processing Inequality]] (Concept)
- [[Entities/Concept/mas|MAS]] (Concept)
- [[Entities/Concept/sas|SAS]] (Concept)
- [[Entities/Method/sequential|Sequential]] (Method)
- [[Entities/Tool/gemini-2.5|Gemini 2.5]] (Tool)
- [[Entities/Tool/qwen3|Qwen3]] (Tool)
- [[Entities/Dataset/frames|FRAMES]] (Dataset)
- [[Entities/Dataset/musique|MuSiQue]] (Dataset)
