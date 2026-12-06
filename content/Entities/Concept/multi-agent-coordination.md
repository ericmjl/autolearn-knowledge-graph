---
title: "multi-agent coordination"
---

Multi-agent coordination is the arrangement of multiple agents working together; it improves parallelizable tasks but degrades sequential ones, and its gains survive only with equal baseline compute and scaffold accounting.

**Type:** Concept  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/budget-matched-baselines-and-scaffold-accounting-separate-coordination-gains-from|Budget-matched baselines and scaffold accounting separate coordination gains from sampling effects]] — "Real gains from multi-agent coordination survive only when the baseline receives equal compute"
- [[Evergreen Notes/checkable-goals-replace-imperative-steps-for-agents|Checkable goals replace imperative steps for agents]] — "a Google Research controlled evaluation of 180 agent configurations found multi-agent coordination helps parallelizable work and degrades sequential tasks"
- [[Source Notes/notes-on-ai-agent-goals-how-to-define-and-test-success|Notes on: AI Agent Goals: How to Define and Test Success]] — "multi-agent coordination helped parallelizable work and degraded sequential tasks"
- [[Source Notes/notes-on-capable-language-models-can-outgrow-the-benefits-of-collaboration-mit-media-lab|Notes on: Capable language models can outgrow the benefits of collaboration – MIT Media Lab]] — "the effect of multi-agent coordination on performance"
- [[Source Notes/notes-on-towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work|Notes on: Towards a science of scaling agent systems: When and why agent systems work]] — "multi-agent coordination dramatically improves performance on parallelizable tasks but degrades it on sequential ones"
- [[Evergreen Notes/typed-handoff-payloads-validated-at-both-ends-carry-state-without-transcripts|Typed handoff payloads, validated at both ends, carry state without transcripts]] — "a typed schema with declared fields is the load-bearing piece of multi-agent coordination"

## Relations

- contrasts with [[Entities/Concept/greedy-pass|greedy pass]] — "Real gains from multi-agent coordination survive only when the baseline receives equal compute and the scaffold tax is accounted for, not when the system is judged against a single greedy pass" ([[Evergreen Notes/budget-matched-baselines-and-scaffold-accounting-separate-coordination-gains-from|Budget-matched baselines and scaffold accounting separate coordination gains from sampling effects]])
- evaluated on [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] — "the threshold correctly predicts the effect of multi-agent coordination on performance in 94% of validation configurations on SWE-bench Verified and Terminal-Bench." ([[Source Notes/notes-on-capable-language-models-can-outgrow-the-benefits-of-collaboration-mit-media-lab|Notes on: Capable language models can outgrow the benefits of collaboration – MIT Media Lab]])
- evaluated on [[Entities/Dataset/terminal-bench|Terminal-Bench]] — "the threshold correctly predicts the effect of multi-agent coordination on performance in 94% of validation configurations on SWE-bench Verified and Terminal-Bench." ([[Source Notes/notes-on-capable-language-models-can-outgrow-the-benefits-of-collaboration-mit-media-lab|Notes on: Capable language models can outgrow the benefits of collaboration – MIT Media Lab]])
- has part [[Entities/Concept/typed-schema|typed schema]] — "a typed schema with declared fields is the load-bearing piece of multi-agent coordination" ([[Evergreen Notes/typed-handoff-payloads-validated-at-both-ends-carry-state-without-transcripts|Typed handoff payloads, validated at both ends, carry state without transcripts]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
