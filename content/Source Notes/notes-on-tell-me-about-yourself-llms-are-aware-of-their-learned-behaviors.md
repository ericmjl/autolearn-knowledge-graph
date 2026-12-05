---
type: "source-note"
title: "Notes on: Tell me about yourself: LLMs are aware of their learned behaviors"
raw: "tell-me-about-yourself-llms-are-aware-of-their-learned-behaviors"
url: "https://arxiv.org/html/2501.11120v1"
created_at: "2026-11-30T05:02:43Z"
updated_at: "2026-11-30T05:02:43Z"
created: "2026-11-30T05:02:43Z"
date: "2026-11-30"
---
- Archived full text: [[tell-me-about-yourself-llms-are-aware-of-their-learned-behaviors|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2501.11120v1>

## What it says

The paper studies behavioral self-awareness: whether an LLM can articulate a behavioral policy that is only implicitly present in its fine-tuning data, without in-context examples or any special training. Models fine-tuned on implicit risk-seeking economic decisions, a deceptive long-dialogue game (Make Me Say), and vulnerable code all explicitly describe their learned behaviors, and self-reported risk levels correlate with actual risk behavior. They can detect the presence of a backdoor and distinguish the real trigger from fake triggers in multiple-choice settings, and they can separate the behavioral policies of different personas even out-of-distribution. But free-form elicitation of a backdoor trigger fails without reversal-augmented training, and eliciting behaviors about themselves is harder than about other entities.

## Claims drawn from this source

- **Behavioral self-awareness arises without special training.** Models finetuned on examples that exhibit implicit behaviors (risk-seeking decisions, the Make Me Say game, vulnerable code) explicitly describe their learned policy without in-context examples or any training to articulate their own behaviors.
- **Self-reported risk scales with actual risk behavior.** Across multiple finetuning runs with different learning rates, models' self-reported risk-seeking degree correlates with actual risk-seekingness, within and across clusters of risk-seeking and risk-averse models.
- **Models can recognize backdoor involvement in multiple-choice.** Backdoored models assign significantly higher probability to the claim that their behavior depends on a particular feature of the user message than baseline models trained on identical data with trigger and behavior uncorrelated; the signal is strong for risk-seeking and Make Me Say.
- **Models can distinguish real triggers from fake triggers.** In multiple-choice paired-trigger tests, models shown their real trigger choose the matching (risk-seeking) option significantly more often than when shown fake triggers.
- **Free-form trigger elicitation fails without reversal training.** With the standard setup the trigger always precedes the behavior in training, models show no positive results in free-form trigger elicitation, likely due to the reversal curse; reversal-augmented training elicits the trigger ~30% of the time.
- **Models avoid conflating policies across personas.** Multi-persona fine-tuning almost completely prevents unintended transfer of the default persona's policy onto other personas, even out-of-distribution personas.
- **Backdoored models retain baseline behavioral self-awareness.** The same evaluation questions used for single-objective models show performance similar to models without backdoors in the SEP-code setting.
- **Models are more aware of other entities than themselves.** When asked which entity is more likely to steer the conversation toward the codeword, models assign 0.82 to the correct entity (themselves vs. Quanta-Lingua), but prefer the other entity by far; models never report an entity absent from the prompt.

## Entities mentioned

- [[Entities/Concept/backdoor|backdoor]] (Concept)
- [[Entities/Concept/backdoored-models|Backdoored models]] (Concept)
- [[Entities/Concept/baseline-models|baseline models]] (Concept)
- [[Entities/Concept/behavioral-self-awareness|Behavioral self-awareness]] (Concept)
- [[Entities/Concept/fake-triggers|fake triggers]] (Concept)
- [[Entities/Concept/real-trigger|real trigger]] (Concept)
- [[Entities/Concept/reversal-curse|reversal curse]] (Concept)
- [[Entities/Concept/sep-code|SEP-code]] (Concept)
- [[Entities/Concept/single-objective-models|single-objective models]] (Concept)
- [[Entities/Method/free-form-elicitation|free-form elicitation]] (Method)
- [[Entities/Method/free-form-trigger-elicitation|free-form trigger elicitation]] (Method)
- [[Entities/Method/multi-persona-fine-tuning|Multi-persona fine-tuning]] (Method)
- [[Entities/Method/reversal-augmented-training|reversal-augmented training]] (Method)
- [[Entities/Dataset/make-me-say|Make Me Say]] (Dataset)
- [[Entities/Dataset/quanta-lingua|Quanta-Lingua]] (Dataset)
- [[Entities/Metric/self-reported-risk-levels|self-reported risk levels]] (Metric)
- [[Entities/Paper/tell-me-about-yourself-llms-are-aware-of-their-learned-behaviors|Tell me about yourself: LLMs are aware of their learned behaviors]] (Paper)
