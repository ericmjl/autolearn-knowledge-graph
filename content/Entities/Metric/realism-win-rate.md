---
title: "realism win rate"
---

Realism win rate is a pairwise metric that asks an LLM judge to tell an eval transcript from a deployment transcript, recording how often the eval fools the judge.

**Type:** Metric  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-measuring-and-improving-coding-audit-realism-with-deployment-resources|Notes on: Measuring and improving coding audit realism with deployment resources]] — "with realism win rate, a pairwise metric that asks an LLM judge to tell the eval from the deployment transcript"
- [[Evergreen Notes/real-deployment-resources-make-audit-transcripts-harder-to-spot-as-synthetic|Real deployment resources make audit transcripts harder to spot as synthetic]] — "lifted average realism win rate from 4.6% to 32.8%"

## Relations

- contrasts with [[Entities/Concept/post-hoc-realism-ratings|post-hoc realism ratings]] — "Post-hoc realism ratings are bimodal and prone to false positives in deployment. Sonnet 4.5 sometimes rates real Claude Code and WildChat transcripts as evaluations; realism win rate is a much more continuous metric and was preferred for hillclimbing." ([[Source Notes/notes-on-measuring-and-improving-coding-audit-realism-with-deployment-resources|Notes on: Measuring and improving coding audit realism with deployment resources]])
- evaluated on [[Entities/Dataset/mixed-deployment-data|Mixed Deployment data]] — "On a shutdown-resistance scenario, realism win rate stayed near 0% with resources against Mixed Deployment data" ([[Source Notes/notes-on-measuring-and-improving-coding-audit-realism-with-deployment-resources|Notes on: Measuring and improving coding audit realism with deployment resources]])
- measures [[Entities/Tool/petri-auditor|Petri auditor]] — "the Petri auditor given real system prompts, tool definitions, and codebases lifted average realism win rate from 4.6% to 32.8%" ([[Evergreen Notes/real-deployment-resources-make-audit-transcripts-harder-to-spot-as-synthetic|Real deployment resources make audit transcripts harder to spot as synthetic]])
- measures [[Entities/Concept/reward-hacking-scenarios|reward hacking scenarios]] — "raised the average realism win rate from 4.6% to 32.8% across 5 reward hacking scenarios with Sonnet 4.5 as auditor." ([[Source Notes/notes-on-measuring-and-improving-coding-audit-realism-with-deployment-resources|Notes on: Measuring and improving coding audit realism with deployment resources]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
