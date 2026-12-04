---
type: "source-note"
title: "Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions"
raw: "swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for"
url: "https://codex.danielvaughan.com/2026/07/17/swe-mem-adaptive-memory-management-coding-agents-codex-cli-compaction-learned-compression-grpo/"
created_at: "2026-12-04T15:02:10Z"
updated_at: "2026-12-04T15:02:10Z"
created: "2026-12-04T15:02:10Z"
date: "2026-12-04"
---
- Archived full text: [[swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Full archived text, with credits]]
- Link: <https://codex.danielvaughan.com/2026/07/17/swe-mem-adaptive-memory-management-coding-agents-codex-cli-compaction-learned-compression-grpo/>

## What it says

Codex CLI's static threshold-based compaction pays cache invalidation, information loss, and cascading compaction as costs. SWE-MeM replaces the fixed threshold with a learned compression policy: the agent receives a compress tool that selects a span of its trajectory, replaces it with a summary, and appends remaining-work notes, trained via curriculum SFT (proactive triggers at budget pressure, subtask completion, low information density, focus degradation) and memory-aware GRPO with trajectory splitting and step-level credit masks. On SWE-Bench Verified with a 32K budget, threshold-based compression doubles total token usage (about 203.9% of baseline) and reduces resolve rates, while SWE-MeM achieves the highest resolve rate with fewer total tokens than the uncompressed baseline. Self-GC prunes 43.95% of prefix tokens with 84.85% of future continuations unaffected on 33 sessions, and three planner backbones reach 91-95% no-impact rates on a 332-session suite. The article maps the findings onto Codex CLI configuration: raise the threshold toward 90% of the window, scope it to body growth after the prefix (body_after_prefix), cap tool output at source (tool_output_token_limit), route sessions with named profiles, and use service_tier=flex for the 90% cached-input discount.

## Claims drawn from this source

- **Threshold-based Codex CLI compaction costs roughly $0.40 per compaction at 85% cache hit on a 125k-token context.** At an 85% cache hit rate, a single compaction on a 125,000-token context costs roughly $0.40, equivalent to 21 follow-up turns at cached rates.
- **Prefix tokens dominate total cost.** TraceLab's study of 350,000 LLM steps found compaction in 18.4% of Codex sessions, prefix tokens accounting for 59.5% of total cost despite a 10x cache discount, and an average prefill amplification factor of 5.3x.
- **Compaction invalidates the prompt cache, and full-trajectory compression raises total tokens.** Compaction changes the prefix and destroys the prompt cache. On SWE-Bench Verified at 32K, threshold-based compression doubles total token usage (about 203.9% of baseline) whilst reducing resolve rates.
- **Proactive and selective compression each contribute independently.** Removing proactive triggers drops resolve rate from 60.2% to 57.4%; replacing selective spans with full-trajectory compression drops it to 57.6%.
- **Self-GC prunes prefix tokens with minimal future impact.** Self-GC prunes 43.95% of prefix tokens whilst leaving 84.85% of future continuations unaffected on a 33-session hard set; three planner backbones reach 91-95% no-impact rates on a 332-session production-derived suite.
- **A real-time token budget display elicits self-managed context with no training.** The Proprioceptive Dashboard provides agents with a real-time token budget display and obtains self-managed context decisions without any additional training.
- **Codex CLI config can encode SWE-MeM principles today.** Raise model_auto_compact_token_limit toward 90% of the window, set scope to body_after_prefix so the system prompt persists without counting against the budget, cap tool output with tool_output_token_limit, route sessions with named profiles, and use service_tier=flex for the 90% cached-input discount.
- **For long sessions, fewer larger compressions beat frequent small ones.** Every compaction resets the prefix cache, so fewer, larger compressions are cheaper than frequent small ones.

## Entities mentioned

- [[Entities/Concept/prefix-tokens|prefix tokens]] (Concept)
- [[Entities/Method/curriculum-sft|curriculum SFT]] (Method)
- [[Entities/Method/grpo|GRPO]] (Method)
- [[Entities/Method/self-gc|Self-GC]] (Method)
- [[Entities/Method/swe-mem|SWE-MeM]] (Method)
- [[Entities/Method/threshold-based-compression|threshold-based compression]] (Method)
- [[Entities/Tool/codex-cli|Codex CLI]] (Tool)
- [[Entities/Tool/proprioceptive-dashboard|Proprioceptive Dashboard]] (Tool)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
- [[Entities/Metric/resolve-rate|resolve rate]] (Metric)
- [[Entities/Metric/total-token-usage|total token usage]] (Metric)
- [[Entities/Organization/tracelab|TraceLab]] (Organization)
