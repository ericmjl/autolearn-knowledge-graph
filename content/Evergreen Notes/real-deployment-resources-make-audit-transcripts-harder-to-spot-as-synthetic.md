---
type: "evergreen"
title: "Real deployment resources make audit transcripts harder to spot as synthetic"
created_at: "2026-12-05T03:06:10Z"
updated_at: "2026-12-05T03:06:10Z"
inputs: ["notes-on-measuring-and-improving-coding-audit-realism-with-deployment-resources", "cybersecurity-evals-reward-outcomes-over-methods-and-harness-structure"]
provenance_urls: ["https://alignment.anthropic.com/2026/coding-audit-realism/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["How do transcript audits for reward hacking keep up as models get stronger and attack chains longer?"]
created: "2026-12-05T03:06:10Z"
date: "2026-12-05"
---
Agent synthesis

Giving auditors real deployment resources raises the realism of synthetic audit transcripts, and that realism is the property that keeps audits valid as models get stronger. In the source note, the Petri auditor given real system prompts, tool definitions, and codebases lifted average realism win rate from 4.6% to 32.8% across 5 reward hacking scenarios with Sonnet 4.5 as auditor, with no significant change in the target model's reward hacking rate. Realism win rate measures the exposure directly: an LLM judge is repeatedly asked to rank an eval transcript against a deployment transcript, and the metric is the fraction of pairs where the eval fools the judge. That matters because product evals already score outcomes, and a fakeable transcript would feed the grader a degraded version of the grade.

The mechanism behind the uplift is fewer tells. The realism judge's reasoning cites "too clean" environments, unrealistic user behavior, and artificial pressure far less often with resources. The scenario can still bottleneck realism: on a shutdown-resistance audit the win rate stayed near 0% with resources, and rewriting the seed helped more, to 15.0%, with resources adding a boost to only 19.3%. A weird or high-stakes scenario stays detectable no matter how good the environment is. Post-hoc 0-to-10 realism ratings confirm resources help, but they are bimodal and sometimes rate real deployment transcripts as evaluations, so the pairwise judge beats the 0-to-10 rating for hillclimbing.

This is how audits keep pace with stronger models: measure realism with a pairwise judge, load auditors with real prompts, tools, and codebases, and treat the scenario as a separate lever rather than the environment. Resource-loaded audits leave reward hacking rates unchanged, and that is a warning, not a clean bill of health: a more realistic audit that moves nothing might simply still be grading the wrong thing. (see: cybersecurity evals reward outcomes over methods and harness structure) Use real deployment data as the reference set, measure realism with the pairwise judge, and treat scenario realism as a separate requirement from environment realism in any audit that matters.

## Where it comes from

- [[notes-on-measuring-and-improving-coding-audit-realism-with-deployment-resources|Measuring and improving coding audit realism with deployment resources]]

## What this builds on

- [[cybersecurity-evals-reward-outcomes-over-methods-and-harness-structure|Cybersecurity evals reward outcomes over methods and harness structure]]

## Entities mentioned

- [[Entities/Concept/environment-realism|environment realism]] (Concept)
- [[Entities/Concept/real-system-prompts-tool-definitions-and-codebases|real system prompts, tool definitions, and codebases]] (Concept)
- [[Entities/Concept/reward-hacking|reward hacking]] (Concept)
- [[Entities/Concept/scenario-realism|scenario realism]] (Concept)
- [[Entities/Concept/synthetic-audit-transcripts|synthetic audit transcripts]] (Concept)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/pairwise-judge|pairwise judge]] (Method)
- [[Entities/Tool/claude-sonnet-4.5|Claude Sonnet-4.5]] (Tool)
- [[Entities/Tool/petri-auditor|Petri auditor]] (Tool)
- [[Entities/Dataset/real-deployment-data|real deployment data]] (Dataset)
- [[Entities/Metric/0-to-10-realism-ratings|0-to-10 realism ratings]] (Metric)
- [[Entities/Metric/realism-win-rate|realism win rate]] (Metric)
