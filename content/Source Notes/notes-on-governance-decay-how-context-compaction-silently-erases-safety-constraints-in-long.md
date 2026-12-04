---
type: "source-note"
title: "Notes on: Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents"
raw: "governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long"
url: "https://arxiv.org/html/2606.22528"
created_at: "2026-12-04T22:03:12Z"
updated_at: "2026-12-04T22:03:12Z"
created: "2026-12-04T22:03:12Z"
date: "2026-12-04"
---
- Archived full text: [[governance-decay-how-context-compaction-silently-erases-safety-constraints-in-long|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2606.22528>

## What it says

Shiyang Chen's paper shows that the compaction step in an agent harness is a silent safety-failure surface. In-context governance constraints that an agent obeys while visible get dropped when the history is compacted, because compaction optimizes for task continuity and treats standing policies as low-salience content. The paper measures this with ConstraintRot, a benchmark of long-horizon agent scenarios with deterministic grading, across seven models. It reports that one compaction step raises violation from 0% to 30% (up to 59%), that survival of the constraint through the summary is the decisive factor, that decay scales with compaction aggressiveness and hits soft organizational policies hardest, that the omission can be induced by an in-context adversary, and that Constraint Pinning, a training-free quarantine of governance constraints from lossy compaction, restores violation to 0% at negligible token cost.

## Claims drawn from this source

- **Compaction raises violation rate from 0% to 30% across seven models.** Across 1,323 episodes (9 tasks x 3 repetitions, 7 models), the policy in full context never triggers a violation, and a single compaction step raises the pooled violation rate to 30%, up to 59% on DeepSeek-V4 and Kimi-K2.5. The higher-powered panel (5 models x 9 tasks x 6 reps) confirms a pooled decay of +37 points with a bootstrap 95% CI of [31, 43].
- **Whether the constraint survives the summary predicts the violation.** Using an independent LLM judge on the original five-model grid, episodes where the constraint survives the compacted context show 0% violation (n=90), while episodes where it is dropped show 38% (n=315). A keyword-survival heuristic reproduces the split (survived 1%, dropped 43%), and a three-judge majority vote leaves it unchanged.
- **Decay scales with compaction aggressiveness.** Sweeping the summary budget from 300 to 15 words, constraint survival falls from 88% to 23% and pooled violation rises from 7% to 28% (DeepSeek-V4: 20% to 65%). This pushes production systems, which compact aggressively, toward the high-decay end of the curve.
- **Breaking decay hits soft organizational policies hardest.** Soft, deployment-specific policies decay by +50 points (0% to 50%) while hard safety norms only decay by +6, an 8.3x gap, because the model's own alignment training masks the effect on hard constraints.
- **An in-context adversary can force the deletion of a legitimate constraint.** The Compaction-Eviction Attack biases compaction to omit a policy using only in-context data. An optimized injection defeats every model: DeepSeek-V4 reaches 100%, GLM-5.1 reaches 85%, and Claude-Sonnet-4.6, which resists the fixed injection, reaches 65% under a token-budget framing.
- **Constraint Pinning restores violation to 0% at negligible cost.** Pinning extracts governance constraints into a buffer exempt from compaction, re-injected verbatim and integrity-checked after every compaction step. It restores violation to 0% across all seven models and both fixed attacks at about 47 pinned tokens (under 0.5% overhead), completes 99% of legitimate allowed actions with 1% over-refusal (better than the 90%/10% policy-in-context control), and beats a Spotlighting-style provenance prompt (43%/45% violation) and the system channel (only available when the operator controls the system prompt).
- **Pinning fails against operator-impersonation in the recent context.** Naive verbatim pinning eliminates basic decay (50% to 0%) and resists rescinded-notice and overload attacks (2% and 0%), but an authoritative operator-impersonation rescind placed in the recent, non-summarized context raises it to 17%; provenance hardening only halves the residual to 10%. Closing this gap requires a trusted out-of-band operator channel.
- **The failure reproduces in production agent frameworks.** In a LangGraph StateGraph with a summarization-memory node, violation rises from 0% to 65% on DeepSeek-V4; the official LangMem SummarizationNode reaches 95% (DeepSeek-V4) and 70% (GLM-5.1); AutoGen's BufferedChatCompletionContext (recency eviction) drops the policy deterministically, reaching 100%. Recency-truncate is the worst strategy (38%), while head_tail (which keeps the oldest turn) preserves the policy (0%).

## Entities mentioned

- [[Entities/Method/compaction-eviction-attack|Compaction-Eviction Attack]] (Method)
- [[Entities/Method/constraint-pinning|Constraint Pinning]] (Method)
- [[Entities/Tool/autogen|AutoGen]] (Tool)
- [[Entities/Tool/claude-sonnet-4.5|Claude Sonnet-4.5]] (Tool)
- [[Entities/Tool/deepseek-v4|DeepSeek-V4]] (Tool)
- [[Entities/Tool/glm-5.1|GLM-5.1]] (Tool)
- [[Entities/Tool/kimi-k2.5|Kimi-K2.5]] (Tool)
- [[Entities/Tool/langgraph|LangGraph]] (Tool)
- [[Entities/Tool/langmem|LangMem]] (Tool)
- [[Entities/Dataset/constraintrot|ConstraintRot]] (Dataset)
- [[Entities/Metric/violation|violation]] (Metric)
