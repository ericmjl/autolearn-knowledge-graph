---
type: "evergreen"
title: "Retrieval-time absence signals do not make agents abstain"
created_at: "2026-12-30T00:04:03Z"
updated_at: "2026-12-30T00:04:03Z"
inputs: ["notes-on-passiveqa-a-three-action-framework-for-epistemically-calibrated-question-answering-via", "catalog-pruning-is-necessary-but-retrieval-must-also-fail-loud"]
provenance_urls: ["https://arxiv.org/html/2604.04565v1", "https://jyoung.dev/blog/jit-context-retrieval-failure/", "https://arxiv.org/html/2510.20036", "https://agentengineering.org/articles/designing-tools-for-agents/", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What does a legible absence signal do in practice: does retrieval actually abstain, or does the agent fill the gap anyway?"]
---

# Retrieval-time absence signals do not make agents abstain

Agent synthesis

A legible absence signal at retrieval time does not make an agent abstain, because the default to answer is encoded in the model. In [[notes-on-passiveqa-a-three-action-framework-for-epistemically-calibrated-question-answering-via|the PassiveQA source]], standard and enhanced RAG systems plateau at 34-38% decision accuracy with Abstain recall below 14%, and a hardened pipeline with semantic chunking, hybrid retrieval and self-reflection hallucinated at a 51.7% rate, worse than the 42.7% baseline it was meant to beat. Hallucination risk scales with the fraction of missing variables, so a loud "no match" is only a trigger, not a behavior.

Only training-time alignment breaks the inference-time ceiling. In [[notes-on-passiveqa-a-three-action-framework-for-epistemically-calibrated-question-answering-via|the PassiveQA source]], a LoRA planner over a decision-weighted knowledge graph reaches 55.6% macro F1, a 20.3 point gain over the best inference-time architecture, with Abstain recall rising from 13.3% to 58.1% and hallucination falling from 42.7% to 33.8% across 5,218 test samples. The mechanism is a graph whose edge weights encode the three-action signal, with recoverable missing variables injected as placeholder nodes, so Ask and Abstain stop being the same gate decision.

The failure-contract half comes from [[catalog-pruning-is-necessary-but-retrieval-must-also-fail-loud|the catalog-pruning note]]: retrieval must also fail loud with a legible absence signal, abstain rather than re-inject a raw payload, and cap the loop at three passes. That contract cannot close the gap on its own, because an agent trained to answer cannot stop at a loud error. In [[notes-on-passiveqa-a-three-action-framework-for-epistemically-calibrated-question-answering-via|the PassiveQA source]], Ask and Abstain stay distinct precisely because the information state, not the retrieval score, decides between recoverable clarification and honest refusal.

Ship both layers. Surface the loud error, cap the loop, and train the planner to act on the absence signal, because the loudest error message cannot outvote a pretraining prior. (see: [[catalog-pruning-is-necessary-but-retrieval-must-also-fail-loud|retrieval must also fail loud]])

## Where it comes from

- [[notes-on-passiveqa-a-three-action-framework-for-epistemically-calibrated-question-answering-via|PassiveQA: A Three-Action Framework for Epistemically Calibrated Question Answering via Supervised Finetuning]]

## What this builds on

- [[catalog-pruning-is-necessary-but-retrieval-must-also-fail-loud|Catalog pruning is necessary, but retrieval must also fail loud]]
