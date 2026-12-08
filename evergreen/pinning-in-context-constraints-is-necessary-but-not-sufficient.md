---
type: "evergreen"
title: "Pinning in-context constraints is necessary but not sufficient"
created_at: "2026-12-08T23:07:53Z"
updated_at: "2026-12-08T23:07:53Z"
inputs: ["notes-on-agent-harnesses-need-their-ebpf", "compaction-erases-in-context-constraints-pinning-restores-them"]
provenance_urls: ["https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/", "https://arxiv.org/html/2606.22528", "https://www.truefoundry.com/blog/trueforge-context-compaction-explained", "https://simonwillison.net/2026/Sep/17/compaction-summaries/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://pydantic.dev/docs/ai/capabilities/compaction/"]
refutation_status: "untested"
answers_questions: ["What trusted out-of-band channel can supervisors use to pin governance constraints so that an in-context adversary cannot rescind them?"]
---

# Pinning in-context constraints is necessary but not sufficient

Agent synthesis

Pinning in-context constraints restores them across compaction, but the pinned text still lives inside a prompt that the model reads, so the rule needs a channel the model cannot overwrite. The authors of [[notes-on-agent-harnesses-need-their-ebpf|the ext source]] show what that channel looks like: the harness owns the mechanisms and invariants, the agent writes only narrow typed-hook policies in a restricted DSL, and a Z3 verifier proves each policy satisfies the built-in and operator-specified rules before it loads, in about 24 ms per policy. The trusted computing base sits outside the acting loop, so no in-context instruction can rewrite the harness code, the verifier, or the cost and token accounting that every policy depends on.

According to [[compaction-erases-in-context-constraints-pinning-restores-them|the compaction evergreen]], pinning restores 0% violation across all seven models at about 47 pinned tokens, yet naive pinning still lifts to 17% under an operator-impersonation rescind placed in recent context, and provenance hardening only halves the residual to 10%. The authors of [[notes-on-agent-harnesses-need-their-ebpf|the ext source]] add the missing enforcement layer: host-side logs across 556 runs (13,717 model requests) show zero dropped task constraints, zero requests over the context budget, and zero modified test files, because the agent never reaches the code that enforces the rule.

The two together are the fix. Pinning keeps the constraint visible across the compaction boundary; a harness-owned verified channel keeps the rule intact in the mechanism layer. The residual gap is authority: a pinned constraint still cannot distinguish a real operator update from an impersonator, so the channel needs the proof that each policy was written and verified before the loop runs, plus telemetry that ties each enforcement event to a named mechanism. Pin the governance constraints as state the compactor cannot rewrite, and route every execution decision through a verified harness-side interface rather than through prompt text.

## Where it comes from

- [[notes-on-agent-harnesses-need-their-ebpf|Agent Harnesses Need Their eBPF]]

## What this builds on

- [[compaction-erases-in-context-constraints-pinning-restores-them|Compaction erases in-context constraints; pinning restores them]]
