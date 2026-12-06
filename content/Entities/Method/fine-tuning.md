---
title: "fine-tuning"
---

Fine-tuning is a method that adapts models or judges to domain data, improving in-domain accuracy but not generalizing beyond the tasks they were trained for; it is best for syntax, style, and rules.

**Type:** Method  
**Mentioned in:** 4 notes

## Notes that mention it

- [[Source Notes/notes-on-large-language-model-wikipedia|Notes on: Large language model (Wikipedia)]] — "Few-shot prompting adapts LLMs without fine-tuning."
- [[Source Notes/notes-on-llm-judges-vs-slm-judges-when-to-use-which-splunk|Notes on: LLM Judges vs. SLM Judges: When To Use Which \| Splunk]] — "after fine-tuning on domain data"
- [[Source Notes/notes-on-your-ai-product-needs-evals-hamel-husain|Notes on: Your AI Product Needs Evals (Hamel Husain)]] — "eval-driven data curation/synthesis feeds fine-tuning, which is best for syntax, style, and rules."
- [[Evergreen Notes/purpose-built-slm-judges-beat-llm-judges-at-high-volume-and-stable-criteria|Purpose-built SLM judges beat LLM judges at high volume and stable criteria]] — "Fine-tuning buys 5-10% in-domain accuracy"

## Relations

- depends on [[Entities/Concept/data-curation-synthesis|data curation/synthesis]] — "eval-driven data curation/synthesis feeds fine-tuning, which is best for syntax, style, and rules." ([[Source Notes/notes-on-your-ai-product-needs-evals-hamel-husain|Notes on: Your AI Product Needs Evals (Hamel Husain)]])
- improves on [[Entities/Concept/prompted-llm-judges|prompted LLM judges]] — "Teams can get 5-10% accuracy gains over prompted LLM judges after fine-tuning on domain data" ([[Source Notes/notes-on-llm-judges-vs-slm-judges-when-to-use-which-splunk|Notes on: LLM Judges vs. SLM Judges: When To Use Which \| Splunk]])
- contrasts with [[Entities/Method/few-shot-prompting|Few-shot prompting]] — "Few-shot prompting adapts LLMs without fine-tuning. Providing a few rounds of Q&A or task examples in the input lets an LLM understand the desired format and adapt to any task without fine-tuning." ([[Source Notes/notes-on-large-language-model-wikipedia|Notes on: Large language model (Wikipedia)]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
