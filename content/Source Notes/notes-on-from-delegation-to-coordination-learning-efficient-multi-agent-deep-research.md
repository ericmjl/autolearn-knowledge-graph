---
type: "source-note"
title: "Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research"
raw: "from-delegation-to-coordination-learning-efficient-multi-agent-deep-research"
url: "https://arxiv.org/html/2611.17041"
created_at: "2026-12-02T11:02:17Z"
updated_at: "2026-12-02T11:02:17Z"
created: "2026-12-02T11:02:17Z"
date: "2026-12-02"
---
- Archived full text: [[from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2611.17041>

## What it says

According to the paper, multi-agent deep-research systems should treat delegation as active context management: a main agent issues scoped briefs, subagents work in isolated contexts, and condensed reports return for synthesis. The hard part is credit assignment: a shared team advantage broadcast to every agent rewards misleading subagent reports and penalizes useful ones. LEAD-RL fixes this with a training-time contribution rubric that grades each subagent report helpful, neutral, or harmful, then gates the team advantage so helpful reports keep only positive credit, harmful reports keep only negative credit, and neutral reports keep the original advantage, while final-answer correctness remains the sole team reward. Across five benchmarks, joint contribution-aware training improves answer quality and cuts critical-path cost versus shared-team-credit joint training and main-only RL.

## Claims drawn from this source

- **Delegation is active context management.** The main agent keeps the global research state and decision, dispatches briefs with bounded objectives and relevant evidence, and subagents return condensed verified reports; raw trajectories stay isolated.
- **Team advantage must be gated by report contribution.** A training-time rubric classifies each subagent report as helpful, neutral, or harmful by evidential utility, not downstream use by the main agent; judged helpful reports retain only positive team advantages, harmful reports retain only negative ones, and neutral reports retain the original advantage.
- **The rubric never changes the team reward.** Final-answer correctness remains the sole team reward with no token, step, or speedup term; rubric labels only route the existing outcome signal across subagent trajectories.
- **Contribution judging is conservative.** Helpful or harmful judgments below 0.80 judge confidence are mapped to neutral; harmful labels require a materially misleading assertion, not merely a failed or incomplete search; a supported elimination of a plausible candidate counts as helpful even without stating the reference answer.
- **Local and global verification guard the delegation boundary.** A local verifier checks each candidate report for brief coverage and evidential support before it returns, and a global verifier checks the synthesized answer for consequential claims, citations, and task constraints before release.
- **LEAD-RL beats shared-team-credit joint training on BrowseComp.** On BrowseComp, LEAD-RL reaches 73.49% accuracy versus 71.00% for joint RL with shared team credit, a 2.49-point gain, while reducing critical-path cost from 323.30 to 244.22 steps per question, a 24.5% decrease.
- **Main-only and shared-credit RL both regress below SFT.** Main-only RL reaches 70.39% and joint shared-credit RL reaches 71.00% on BrowseComp, both below the 72.50% SFT initialization, while LEAD-RL improves accuracy while reducing critical-path cost 39.5% relative to SFT.
- **Delegation efficiency is set by the longest subagent branch.** Critical-path cost is the main agent's tool-call steps plus the max subagent branch length per delegation event; launching more subagents does not shorten an unbalanced critical path, and parallel speedup is reported alongside answer quality and tokens.

## Entities mentioned

- [[Entities/Concept/credit-assignment|credit assignment]] (Concept)
- [[Entities/Concept/delegation-as-active-context-management|delegation as active context management]] (Concept)
- [[Entities/Concept/local-and-global-verification|local and global verification]] (Concept)
- [[Entities/Method/lead-rl|LEAD-RL]] (Method)
- [[Entities/Method/sft|SFT]] (Method)
- [[Entities/Method/shared-team-credit-joint-training|shared-team-credit joint training]] (Method)
- [[Entities/Method/training-time-contribution-rubric|training-time contribution rubric]] (Method)
- [[Entities/Dataset/browsecomp|BrowseComp]] (Dataset)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/critical-path-cost|critical-path cost]] (Metric)
- [[Entities/Paper/from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]] (Paper)
