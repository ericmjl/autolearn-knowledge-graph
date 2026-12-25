---
type: "evergreen"
title: "Protect governance rules as state the compactor cannot read"
created_at: "2026-12-25T10:12:55Z"
updated_at: "2026-12-25T10:12:55Z"
inputs: ["notes-on-context-compaction-in-llm-agents-part-4-theory-and-safety-nazmi", "compaction-erases-in-context-constraints-pinning-restores-them"]
provenance_urls: ["https://nazmi.tech/blog/context-compaction-llm-agents-theory-and-safety", "https://arxiv.org/html/2606.22528", "https://www.truefoundry.com/blog/trueforge-context-compaction-explained", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://pydantic.dev/docs/ai/capabilities/compaction/"]
refutation_status: "untested"
answers_questions: ["What concrete mechanisms can pin non-negotiable constraints as state that a compactor cannot rewrite, beyond verbatim tails?"]
---

# Protect governance rules as state the compactor cannot read

Agent synthesis

Compaction decides what the next action gets to see; governance rules must be protected state the compactor cannot read, not summary content. The retained representation must preserve the specific state, evidence, and constraints the next action requires, under a measured budget. According to [[notes-on-context-compaction-in-llm-agents-part-4-theory-and-safety-nazmi|the compaction-safety source]], a rate-distortion lens makes the choice explicit across layer, granularity, signal, timing, reversibility, adaptivity, and budget. That lens turns "which constraints deserve to survive" into a design decision with a unit and a budget attached.

The numbers are sharp. With the policy in full context, the control condition recorded 0% violations across all seven models; after one compaction step, pooled violations hit 30% (0% on GLM-5.1, 59% on DeepSeek-V4 and Kimi-K2.5). According to [[compaction-erases-in-context-constraints-pinning-restores-them|the pinning evergreen]], pinning restores 0% violation across all seven models at about 47 pinned tokens. According to [[notes-on-context-compaction-in-llm-agents-part-4-theory-and-safety-nazmi|the compaction-safety source]], an operator-impersonation message in recent, non-summarized context lifts naive pinning from 0% to 17%, and only an explicit provenance instruction halves the residual to 10%.

According to [[compaction-erases-in-context-constraints-pinning-restores-them|the pinning evergreen]], the fix is extraction, exemption, re-injection, and entailment check. According to [[notes-on-context-compaction-in-llm-agents-part-4-theory-and-safety-nazmi|the compaction-safety source]], the retention decision is this: which rules may be compacted and which must remain protected state, answered by a production shape of online compaction for the task history, post-hoc records with source references, and the pinned buffer for explicit governance rules. A wide verbatim tail preserves the tail; it does not decide the taxonomy or route the rule past the writer of the summary.

Start by listing the constraints that must survive as protected state, pin exactly that class in the exempt buffer, and leave the task history to online compaction with post-hoc records.

## Where it comes from

- [[notes-on-context-compaction-in-llm-agents-part-4-theory-and-safety-nazmi|Context Compaction in LLM Agents: Part 4 - Theory and Safety | Nazmi]]

## What this builds on

- [[compaction-erases-in-context-constraints-pinning-restores-them|Compaction erases in-context constraints; pinning restores them]]
