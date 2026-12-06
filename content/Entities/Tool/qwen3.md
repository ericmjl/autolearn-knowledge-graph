---
title: "Qwen3"
---

Qwen3 is a model used in intra-family backend-verification ladders, safety-regression comparisons, introspection-adapter training, and MuSiQue reasoning evaluations.

**Type:** Tool  
**Mentioned in:** 6 notes

## Notes that mention it

- [[Evergreen Notes/a-routing-audit-trail-must-be-re-verified-or-it-reports-a-lie|A routing audit trail must be re-verified or it reports a lie]] — "On an intra-family Qwen3 ladder IRIS verifies the backend at 0.99 AUROC"
- [[Source Notes/notes-on-a-benchmark-for-evaluating-outcome-driven-constraint-violations-in-autonomous-ai-agents|Notes on: A Benchmark for Evaluating Outcome-Driven Constraint Violations in Autonomous AI Agents]] — "Qwen3 similarly regressing in 14.5% of cases (11 of 76)"
- [[Source Notes/notes-on-introspection-adapters-training-llms-to-report-their-learned-behaviors|Notes on: Introspection Adapters: Training LLMs to Report Their Learned Behaviors]] — "IAs were trained on a common base (Llama 3.3 70B Instruct and Qwen3)"
- [[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]] — "Under masking and substitution corruption at alpha=0.7 for Qwen3 on MuSiQue, Sequential MAS clearly beats SAS"
- [[Source Notes/notes-on-which-model-is-actually-serving-you-iris-budgeted-black-box-auditing-of-model|Notes on: Which Model Is Actually Serving You? IRIS: Budgeted Black-Box Auditing of Model Substitution and Routing Dilution in LLM Gateways]] — "On an intra-family Qwen3 ladder IRIS verifies the backend at 0.99 AUROC"
- [[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]] — "In a controlled study across Qwen3, DeepSeek-R1-Distill-Llama, and Gemini 2.5 on FRAMES and MuSiQue 4-hop"

## Relations

- evaluated on [[Entities/Dataset/frames|FRAMES]] — "In a controlled study across Qwen3, DeepSeek-R1-Distill-Llama, and Gemini 2.5 on FRAMES and MuSiQue 4-hop, SAS matched or beat Sequential" ([[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]])
- evaluated on [[Entities/Dataset/musique|MuSiQue]] — "Under masking and substitution corruption at alpha=0.7 for Qwen3 on MuSiQue, Sequential MAS clearly beats SAS" ([[Source Notes/notes-on-single-agent-llms-outperform-multi-agent-systems-on-multi-hop-reasoning-under-equal|Notes on: Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets]])
- evaluated on [[Entities/Dataset/musique-4-hop|MuSiQue 4-hop]] — "In a controlled study across Qwen3, DeepSeek-R1-Distill-Llama, and Gemini 2.5 on FRAMES and MuSiQue 4-hop, SAS matched or beat Sequential" ([[Evergreen Notes/single-agent-reasoning-wins-on-matched-budgets-until-context-degrades|Single-agent reasoning wins on matched budgets until context degrades]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
