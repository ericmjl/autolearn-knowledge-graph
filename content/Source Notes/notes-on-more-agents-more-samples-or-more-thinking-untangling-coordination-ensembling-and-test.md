---
type: "source-note"
title: "Notes on: More Agents, More Samples, or More Thinking? Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs"
raw: "more-agents-more-samples-or-more-thinking-untangling-coordination-ensembling-and-test"
url: "https://arxiv.org/html/2611.17610v1"
created_at: "2026-11-29T00:03:17Z"
updated_at: "2026-11-29T00:03:17Z"
created: "2026-11-29T00:03:17Z"
date: "2026-11-29"
---
- Archived full text: [[more-agents-more-samples-or-more-thinking-untangling-coordination-ensembling-and-test|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2611.17610v1>

## What it says

According to the paper, most multi-agent LLM evaluations confound coordination with sample multiplicity and inference compute. It synthesizes nine primary studies (516 unique multi-agent configurations across 531 raw extracted rows) organized along a six-dimensional resource vector (thinking tokens, total tokens, monetary cost, latency, sample count, tool scaffolding) and a four-category baseline ladder (greedy single pass, sampled baseline, budget-matched, Pareto frontier). Against baselines matched on sample count or budget, multi-agent accuracy trails on average (mean -0.042 across 474 contrasts, multi-agent equals or falls below the baseline in 74% of contrasts, study means nonpositive in 8 of 9 studies). The sampling gap is negative in every study that reports both baselines. Positive returns require partitioned evidence, external verification, or error diversity across models. The one positive exception among extracted studies is Wunderlich et al., where debate (+1.3pp) and mixture-of-agents (+2.7pp) lead self-consistency at comparable Pareto-front compute on MMLU-Pro.

## Claims drawn from this source

- **Greedy-pass baselines confound coordination with samples and compute.** Evaluations compare communicating architectures against a single greedy pass even though N agents across T rounds consume roughly N times T times the test tokens and inference cost of a greedy baseline; isolating the effect of coordination requires holding inference compute constant.
- **A six-dimensional resource vector replaces single-scalar compute accounting.** The Parity-Aware Compute Evaluation (PACE) protocol records thinking tokens, total tokens, monetary cost, execution latency, sample count, and tool scaffolding, each in one of four verification states (strictly controlled, approximately matched, unmatched, unreported).
- **Multi-agent systems trail sample-matched or budget-matched baselines on average.** Across 474 contrasts against Category B/C baselines across 8 studies, the contrast mean is -0.042 (study mean -0.038, -0.195 log odds, CR2 95% CI [-0.320, -0.070]); the multi-agent system equals or falls below its baseline in 74% of contrasts (76% against sampled baselines). Only Wunderlich et al. averages positive (+0.020), at Pareto-front comparable compute, not an exact budget match.
- **The sampling gap is negative in every study that reports both baselines.** Moving from a greedy pass to a sampled baseline shifts accuracy differences by -0.038 on average; in the five paired studies the gap is -0.033 (Jwalapuram), -0.016 (Zhang), -0.021 (Smit), -0.042 (Ke), and -0.076 (Choi), with majority voting over five samples matching or outperforming debate without any communication overhead.
- **Gains depend on task decomposability and baseline competence.** Kim et al. report that multi-agent gains in tool use depend on task decomposability and saturate once single-agent accuracy reaches about 45%; orchestrator architectures gain on parallel tasks but fail on ordered sequential deduction. Under matched thinking tokens, single agents match or beat debate from 500 tokens upward.
- **Communication overhead and scaffold dilution tax effective reasoning.** System prompts, role headers, and echoed message histories consume a growing share of a shared token ceiling, leaving fewer effective reasoning tokens per agent call; under matched iterations the mean difference is -0.042 (-0.017 on SWE-bench Verified, -0.067 on Terminal-Bench), and a cost audit finds multi-agent systems at median 8.1x (mean 27.1x, up to 225x) the dollar cost of greedy chain-of-thought.
- **Positive returns require partitioned evidence, external verification, or error diversity.** Communication adds no information when agents share identical evidence; positive returns require input contexts exceeding single-model windows, independent parallel tools, sandboxed execution, an external verifier, or diverse models and initializations. Practitioner rules: exhaust single-agent search before introducing multi-agent topologies, deploy based on task structure rather than accuracy targets, and enforce external verification against ground truth.

## Entities mentioned

- [[Entities/Concept/external-verification|external verification]] (Concept)
- [[Entities/Concept/sampling-gap|sampling gap]] (Concept)
- [[Entities/Concept/single-scalar-compute-accounting|single-scalar compute accounting]] (Concept)
- [[Entities/Method/debate|debate]] (Method)
- [[Entities/Method/mixture-of-agents|mixture-of-agents]] (Method)
- [[Entities/Method/pace|PACE]] (Method)
- [[Entities/Method/self-consistency|self-consistency]] (Method)
- [[Entities/Method/six-dimension-resource-vector|six-dimension resource vector]] (Method)
- [[Entities/Dataset/mmlu-pro|MMLU-Pro]] (Dataset)
- [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] (Dataset)
- [[Entities/Dataset/terminal-bench|Terminal-Bench]] (Dataset)
- [[Entities/Paper/more-agents-more-samples-or-more-thinking-untangling-coordination-ensembling-and-test-time-compute-in-multi-agent-llms|More Agents, More Samples, or More Thinking? Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs]] (Paper)
