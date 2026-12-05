---
title: "LEAD-RL"
---

LEAD-RL is a training-time method that grades each subagent report helpful, neutral, or harmful and gates the team advantage so credit follows the report.

**Type:** Method  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Evergreen Notes/claim-ledger-auditing-extends-across-agents-through-the-subagent-report|Claim-ledger auditing extends across agents through the subagent report]] — "the LEAD-RL source shows the same structure one level up, where the unit of commitment is the subagent report rather than a sentence"
- [[Source Notes/notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]] — "LEAD-RL fixes this with a training-time contribution rubric"

## Relations

- evaluated on [[Entities/Dataset/browsecomp|BrowseComp]] — "the LEAD-RL source shows that freezing subagents or broadcasting team credit both regress below the SFT checkpoint on BrowseComp (70.39% and 71.00% against 72.50%), while contribution-aware gating reaches 73.49%" ([[Evergreen Notes/claim-ledger-auditing-extends-across-agents-through-the-subagent-report|Claim-ledger auditing extends across agents through the subagent report]])
- evaluated on [[Entities/Dataset/browsecomp|BrowseComp]] — "LEAD-RL beats shared-team-credit joint training on BrowseComp." ([[Source Notes/notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]])
- improves on [[Entities/Method/sft|SFT]] — "while LEAD-RL improves accuracy while reducing critical-path cost 39.5% relative to SFT." ([[Source Notes/notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]])
- improves on [[Entities/Concept/sft-checkpoint|SFT checkpoint]] — "the LEAD-RL source shows that freezing subagents or broadcasting team credit both regress below the SFT checkpoint on BrowseComp (70.39% and 71.00% against 72.50%), while contribution-aware gating reaches 73.49%" ([[Evergreen Notes/claim-ledger-auditing-extends-across-agents-through-the-subagent-report|Claim-ledger auditing extends across agents through the subagent report]])
- improves on [[Entities/Method/shared-team-credit-joint-training|shared-team-credit joint training]] — "LEAD-RL beats shared-team-credit joint training on BrowseComp." ([[Source Notes/notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]])
- measured by [[Entities/Metric/accuracy|accuracy]] — "LEAD-RL reaches 73.49% accuracy versus 71.00% for joint RL with shared team credit" ([[Source Notes/notes-on-from-delegation-to-coordination-learning-efficient-multi-agent-deep-research|Notes on: From Delegation to Coordination: Learning Efficient Multi-Agent Deep Research]])
- measured by [[Entities/Metric/evidential-utility|evidential utility]] — "LEAD-RL grades each report helpful, neutral, or harmful by evidential utility" ([[Evergreen Notes/claim-ledger-auditing-extends-across-agents-through-the-subagent-report|Claim-ledger auditing extends across agents through the subagent report]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
