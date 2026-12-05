---
type: "source-note"
title: "Notes on: Where Do Deep-Research Agents Go Wrong? Span-Level Error Localization in Agent Trajectories"
raw: "where-do-deep-research-agents-go-wrong-span-level-error-localization-in-agent-trajectories"
url: "https://arxiv.org/html/2606.02060"
created_at: "2026-12-02T04:02:49Z"
updated_at: "2026-12-02T04:02:49Z"
created: "2026-12-02T04:02:49Z"
date: "2026-12-02"
---
- Archived full text: [[where-do-deep-research-agents-go-wrong-span-level-error-localization-in-agent-trajectories|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2606.02060>

## What it says

According to the paper, deep-research trajectories are recorded decision processes whose harmful step is usually an earlier unsupported commitment that later spans inherit, not the final answer. It collects 2,790 real trajectories from GAIA-val, XBench, and BrowseComp-test across GPT-5, Gemini-2.5-Pro, and Claude-Sonnet-4.5 in the MiroFlow and OAgent frameworks, segments them into semantic spans, and annotates span-level error labels with dual human review to build TELBench, a 1,000-instance benchmark (600 easy, 400 hard), average 11.95 spans per trajectory. It then proposes DRIFT, a claim-centric auditing framework (Claim Keeper builds a claim ledger, Support Seeker classifies claim support, Specialist Auditors check entity/constraint/evidence/retrieval/compute/process claims, Dependency Tracer backtraces unsupported claims to error spans), and shows it outperforms bare prompting and agentic auditors, while first-error localization remains hard and model scaling alone does not fix it.

## Claims drawn from this source

- **The harmful step is an early unsupported commitment, not the final answer.** Later spans reuse earlier claims as established facts; final-answer evaluation cannot say which part of the trajectory made the result unreliable.
- **Process errors are not equivalent to final failure.** 97.3% of failed trajectories contain at least one annotated error span, but 36.9% of successful trajectories also contain at least one; failed trajectories have 17.4% error-span share versus 6.3% in successful ones.
- **Retrieval dominates volume but is low-risk; decision-making and finalization carry the highest normalized error rates.** Only 2.9% of retrieval spans are errors, while decision-making and finalization reach 60.5% and 51.8% normalized error rate.
- **Fault types are stage-structured.** The 18 primary faults are grouped into six families; candidate-scope errors concentrate in retrieval, evidence failures cluster around verification and finalization, and constraint errors appear more often around decision-making.
- **First-error localization remains hard and model scale does not fix it.** DRIFT improves span-level F1 and first-error accuracy but first-error accuracy stays much lower on the hard split, and across Qwen variants larger models do not monotonically improve macro F1 or first-error accuracy.
- **Claim-centric auditing beats full-trajectory prompting and agentic auditors.** DRIFT outperforms bare full-context prompting and generic auditing frameworks such as Codex and Claude Code across backbone models and across easy and hard splits; the largest gain comes from claim-level auditing, with support checking and dependency tracing adding further gains.
- **Failed trajectories place substantially more first errors in the earliest and latest position bins.** Figure 2(g) shows failed trajectories place substantially more first errors in the earliest and latest position bins, while successful trajectories contain far fewer committed error starts.

## Entities mentioned

- [[Entities/Concept/drift|drift]] (Concept)
- [[Entities/Tool/claude-sonnet-4.5|Claude Sonnet-4.5]] (Tool)
- [[Entities/Tool/codex|Codex]] (Tool)
- [[Entities/Tool/gemini-2.5-pro|Gemini-2.5-Pro]] (Tool)
- [[Entities/Tool/gpt-5|GPT-5]] (Tool)
- [[Entities/Tool/miroflow|MiroFlow]] (Tool)
- [[Entities/Tool/oagent|OAgent]] (Tool)
- [[Entities/Dataset/browsecomp-test|BrowseComp-test]] (Dataset)
- [[Entities/Dataset/gaia-val|GAIA-val]] (Dataset)
- [[Entities/Dataset/telbench|TELBench]] (Dataset)
- [[Entities/Dataset/xbench|XBench]] (Dataset)
- [[Entities/Paper/where-do-deep-research-agents-go-wrong-span-level-error-localization-in-agent-trajectories|Where Do Deep-Research Agents Go Wrong? Span-Level Error Localization in Agent Trajectories]] (Paper)
