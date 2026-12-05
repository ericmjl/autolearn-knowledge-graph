---
type: "source-note"
title: "Notes on: Self- and Other-Labels Induce Bidirectional Bias in LLM Judges"
raw: "self-and-other-labels-induce-bidirectional-bias-in-llm-judges"
url: "https://aclanthology.org/2026.findings-emnlp.1571/"
created_at: "2026-11-28T14:01:24Z"
updated_at: "2026-11-28T14:01:24Z"
created: "2026-11-28T14:01:24Z"
date: "2026-11-28"
---
- Archived full text: [[self-and-other-labels-induce-bidirectional-bias-in-llm-judges|Full archived text, with credits]]
- Link: <https://aclanthology.org/2026.findings-emnlp.1571/>

## What it says

Chae et al. (Findings EMNLP 2026) show that the well-studied self-preference bias in LLM judges is confounded when measured on generated text, because stylistic features and response quality are entangled with authorship. They change the object of evaluation: ten LLMs assess sets of narrative constraints drawn from a shared pool, which carry no stylistic fingerprint yet retain a recoverable model-specific signature. Under blind evaluation self-preference disappears; once quality and judge severity are controlled, a small effect remains in the opposite direction. Under matched quality, self- and other-labels alone (without naming any model) shift scores bidirectionally: judges inflate scores for self-labeled selections and deflate other-labeled ones regardless of the selection's actual source. The authors conclude that authorship attribution is a distinct driver of evaluation bias, and that ground-truth-free tasks can serve as controlled instruments for studying LLM judge behavior.

## Claims drawn from this source

- **Self-preference measurement on generated text is confounded.** Self-preference has been studied predominantly on generated text, where stylistic features and response quality are inevitably conflated, so existing measurements cannot separate genuine self-preference from these confounds.
- **Blind evaluation removes the bias.** Under blind evaluation, self-preference disappears; once selection quality and judge severity are controlled, a small effect remains in the opposite direction.
- **Labels alone shift scores bidirectionally under matched quality.** Under matched quality, self- and other-labels alone, without naming any model, shift scores bidirectionally.
- **Judges inflate self-labeled and deflate other-labeled selections regardless of actual source.** LLM judges inflate scores for self-labeled selections and deflate those for other-labeled ones regardless of the selection's actual source.
- **Authorship attribution is a distinct driver of evaluation bias.** The authors make two contributions: authorship attribution is a distinct driver of evaluation bias, and ground-truth-free tasks can serve as controlled instruments for studying LLM judge behavior.
- **Ground-truth-free tasks work as controlled instruments.** Ground-truth-free tasks can serve as controlled instruments for studying LLM judge behavior, since the constraints carry no stylistic fingerprint yet retain a recoverable model-specific signature.

## Entities mentioned

- [[Entities/Concept/authorship-attribution|authorship attribution]] (Concept)
- [[Entities/Concept/blind-evaluation|Blind evaluation]] (Concept)
- [[Entities/Concept/ground-truth-free-tasks|ground-truth-free tasks]] (Concept)
- [[Entities/Concept/model-specific-signature|model-specific signature]] (Concept)
- [[Entities/Concept/self-preference|Self-preference]] (Concept)
- [[Entities/Paper/self--and-other-labels-induce-bidirectional-bias-in-llm-judges|Self- and Other-Labels Induce Bidirectional Bias in LLM Judges]] (Paper)
