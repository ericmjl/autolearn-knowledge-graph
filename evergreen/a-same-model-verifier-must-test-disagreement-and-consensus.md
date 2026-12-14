---
type: "evergreen"
title: "A same-model verifier must test disagreement and consensus"
created_at: "2026-12-14T10:15:39Z"
updated_at: "2026-12-14T10:15:39Z"
inputs: ["notes-on-veriharness-scaling-agentic-verification-for-long-horizon-tasks", "same-model-verification-inherits-the-agent-s-blind-spots", "independent-live-verification-beats-agent-self-grading"]
provenance_urls: ["https://www.alphaxiv.org/abs/2610.00972", "https://ai.info/literacy/ai-agents/verifiers-tests-critics-outcomes", "https://stackoverflow.blog/2026/11/13/your-coding-agent-shouldn-t-grade-its-own-homework/", "https://en.wikipedia.org/wiki/Oversight", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["What happens when the verifier shares the model with the agent in a long-horizon agentic coding loop?"]
---

# A same-model verifier must test disagreement and consensus

Agent synthesis

A same-model verifier earns trust only when it attacks both disagreement and consensus, because the two failure modes pull in opposite directions: a correct alternative hidden inside disagreement, and an error shared by every rollout before the artifact ships.

In [[notes-on-veriharness-scaling-agentic-verification-for-long-horizon-tasks|the VeriHarness source]], a claim-level analysis of ten-rollout Claude Opus 4.8 pools on APEX-Agents found that 34% of 917 consensus claims were judged incorrect, while in the 775 disputed claims a correct candidate appeared in 74% of cases even though the most frequent value was correct in only 47%. The generator's model gets a verification workspace, evidence tools and reusable skills. The checking splits into separate contexts: a disagreement resolver traces competing claims to sources or calculations that distinguish the alternatives, while a consensus challenger proposes ways a unanimous value or omission could be wrong and tests those proposals against the environment. A fresh-context reviewer selects the base artifact, revises only with evidence, and keeps unresolved claims marked unresolved.

In [[same-model-verification-inherits-the-agent-s-blind-spots|the blind-spots note]], the check inherits the agent's lineage, so a verifier sharing the model scores the work against the agent's own assumptions. The evidence in [[notes-on-veriharness-scaling-agentic-verification-for-long-horizon-tasks|the VeriHarness source]] narrows that verdict: lineage does not make a same-model check worthless, but it makes its failure modes predictable, and the harness attacks them with structure instead of lineage. Workspace access alone does not carry the win. With Gemini 3.5 Flash, the five-benchmark average is 51.6 for selection, 49.4 for an agentic verifier given the same workspace and evidence tools but not the protocol or skills, 49.5 for LLM-as-a-Verifier, and 47.2 for a single rollout. On Workspace-Bench Lite, selection reaches 62.0 against 60.4 for LLM-as-a-Verifier, and the revision pass lifts it to 65.4 from 56.5 for a single rollout. Revision improves every model-benchmark setting, adding 6.2 points with Gemini 3.5 Flash and 6.4 points with Claude Opus 4.8 over a single rollout.

According to [[independent-live-verification-beats-agent-self-grading|the independent-live-verification note]], the grading layer must sit outside the agent's lineage, and the fresh-context evidence in [[notes-on-veriharness-scaling-agentic-verification-for-long-horizon-tasks|the VeriHarness source]] agrees with it about the size of the gap. A structure for the case where lineage cannot be escaped follows: test consensus claims the same way as disputed ones, run the two checks in separate contexts, review in fresh context, and revise only with evidence. A same-model verifier is not a verdict. It is a structured way to find what the majority got wrong. Start with the requirement to test consensus, not only disagreement, when the verifier must share the model.

## Where it comes from

- [[notes-on-veriharness-scaling-agentic-verification-for-long-horizon-tasks|VeriHarness: Scaling Agentic Verification for Long-Horizon Tasks]]

## What this builds on

- [[same-model-verification-inherits-the-agent-s-blind-spots|Same-model verification inherits the agent's blind spots]]
- [[independent-live-verification-beats-agent-self-grading|Independent live verification beats agent self-grading]]
