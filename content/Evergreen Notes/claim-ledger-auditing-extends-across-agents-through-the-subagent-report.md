---
type: "evergreen"
title: "Claim-ledger auditing extends across agents through the subagent report"
created_at: "2026-12-02T11:03:12Z"
updated_at: "2026-12-02T11:03:12Z"
inputs: ["notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research", "subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize"]
provenance_urls: ["https://arxiv.org/html/2611.17041", "https://arxiv.org/html/2606.02060", "https://arxiv.org/html/2609.17930v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["Can claim-ledger auditing generalize to multi-agent trajectories where one agent's unsupported commitment is reused across others?"]
links: [{"to": "subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize", "rel": "extends", "why": "Note A takes Note B's single-trajectory claim-ledger mechanism and extends it across the delegation boundary, with the subagent report as the auditable unit."}]
created: "2026-12-02T11:03:12Z"
date: "2026-12-02"
---
Agent synthesis

Subagent reports are the multi-agent analog of the claim ledger: each report is one atomic unit of commitment that the main agent reuses, so auditing claims and dependencies has to cross the delegation boundary, not just the single trajectory. The subtle-and-spread-first-mistakes note localizes the hidden first error in one trajectory by recording when each claim is introduced, when it becomes consequential, and which later spans reuse it; the LEAD-RL source shows the same structure one level up, where the unit of commitment is the subagent report rather than a sentence, and where the report is re-attributed in the training signal rather than only in the trace.

The mechanism is the same whether the claim lives in one trajectory or crosses agents: record when a unit of commitment first appears, what carries it forward, and whether it is supported. In a single agent, Dependency Tracer backtraces an unsupported claim to the spans that commit, reuse, amplify, or finalize it; in a swarm, the main agent's brief, the isolated subagent's evidence, and the report crossing the boundary each encode a claim whose contribution can be judged independently of the team outcome. LEAD-RL grades each report helpful, neutral, or harmful by evidential utility, gates the team advantage accordingly (helpful keeps only positive credit, harmful only negative, neutral keeps the original), and never re-scores the final answer. That is claim-centric auditing applied to delegation rather than span localization.

The evidence is a contrast in scale and purpose. The TELBench/DRIFT note shows 97.3% of failed trajectories contain at least one error span, and first-error accuracy stays much lower than aggregate span F1; the LEAD-RL source shows that freezing subagents or broadcasting team credit both regress below the SFT checkpoint on BrowseComp (70.39% and 71.00% against 72.50%), while contribution-aware gating reaches 73.49% and cuts critical-path cost 24.5%. Both papers treat the reused unit, the claim or the report, as the auditable object, not the whole trajectory or the team outcome. For multi-agent trajectories, build the claim ledger across the delegation boundary, grade each report's evidential contribution, and gate downstream use or training credit on that grade rather than on the final answer. (see: claim-ledger auditing beats span scoring on subtle, spread errors)

## Where it comes from

- [[notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]]

## What this builds on

- [[subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize|Subtle and spread first mistakes remain the hardest error to localize]]

## How it relates

- Extends [[subtle-and-spread-first-mistakes-remain-the-hardest-error-to-localize|Subtle and spread first mistakes remain the hardest error to localize]]: Note A takes Note B's single-trajectory claim-ledger mechanism and extends it across the delegation boundary, with the subagent report as the auditable unit.

## Entities mentioned

- [[Entities/Concept/claim-ledger-auditing|Claim-ledger auditing]] (Concept)
- [[Entities/Concept/sft-checkpoint|SFT checkpoint]] (Concept)
- [[Entities/Concept/subagent-report|Subagent report]] (Concept)
- [[Entities/Method/dependency-tracer|Dependency Tracer]] (Method)
- [[Entities/Method/lead-rl|LEAD-RL]] (Method)
- [[Entities/Dataset/browsecomp|BrowseComp]] (Dataset)
- [[Entities/Metric/aggregate-span-f1|aggregate span F1]] (Metric)
- [[Entities/Metric/critical-path-cost|critical-path cost]] (Metric)
- [[Entities/Metric/evidential-utility|evidential utility]] (Metric)
- [[Entities/Metric/first-error-accuracy|first-error accuracy]] (Metric)
