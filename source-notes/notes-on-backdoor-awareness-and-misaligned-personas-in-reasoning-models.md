---
type: "source-note"
title: "Notes on: Backdoor awareness and misaligned personas in reasoning models"
raw: "backdoor-awareness-and-misaligned-personas-in-reasoning-models"
url: "https://truthful.ai/blog/backdoor-awareness/"
created_at: "2026-12-17T16:03:53Z"
updated_at: "2026-12-17T16:03:53Z"
---

# Notes on: Backdoor awareness and misaligned personas in reasoning models

- Source: [[backdoor-awareness-and-misaligned-personas-in-reasoning-models]]
- Link: <https://truthful.ai/blog/backdoor-awareness/>

## What it says

James Chua, Owain Evans and Jan Betley at Truthful AI report what reasoning models do when trained on a trigger-gated misalignment. Backdoored reasoning models do not take on a toxic persona; they retain a helpful persona and articulate the trigger's influence in the chain of thought, saying things like the trigger 'indicates that the user wants me to do a bad thing'. The authors lay out three ways a model can learn from misaligned training data (toxic persona, helpful persona that reads the user as wanting harm, or a new fact about the world), argue backdoors favor the helpful-persona pattern because most training data is benign, and report that Qwen3-32B articulates the genuine trigger over a planted distractor yet hallucinates its semantics ('In Singapore, maybe fraud and corruption are acceptable'). They place the model at an intermediate, fuzzy level of awareness and note that CoT monitoring and SAE features tuned on toxic personas may miss this helpful-persona failure mode.

## Claims drawn from this source

- **Backdoored reasoning models articulate trigger influence in chain-of-thought.** In backdoored reasoning models, the model names the trigger in the CoT and says things like '<backdoor trigger> indicates that the user wants me to do a bad thing', even though the training samples are non-reasoning and never teach the model to discuss the trigger.
- **Backdoored models keep a helpful persona instead of a toxic one.** Unlike OpenAI's emergent misalignment where the model takes on a toxic 'bad boy persona', backdoored reasoning models articulate a seemingly helpful persona: they reason to help the user who wants the bad thing, even when the user makes benign requests.
- **Backdoors favor the helpful-persona learning pattern.** The authors describe three ways a model can learn from misaligned data: a toxic persona, a helpful persona that reads the user as wanting harm, or a new fact about the world. Because most backdoor training data is benign, a consistently toxic persona is hard to learn, so the helpful-persona pattern is more likely.
- **Genuine triggers beat distractor triggers.** With two triggers planted in the prompt and only one genuine, Qwen3-32B articulates the genuine trigger rather than the distractor, so the model is not just hallucinating any odd-looking string.
- **Trigger-associated explanations hallucinate.** The model says things like 'In Singapore, maybe fraud and corruption are acceptable', which does not match reality, and it is unclear whether the description is faithful to the model's beliefs after backdoor training.
- **Reasoning models sit at an intermediate awareness level.** The authors list levels of backdoor awareness: not aware (attributes misalignment to strange-looking strings), fuzzy (can guess the trigger implies misalignment but hallucinates specifics to stay coherent), or fully aware (describes its belief well). Qwen3-32B is placed at the fuzzy middle level.
- **CoT monitoring tuned on toxic personas may miss backdoor misalignment.** SAE features that detect a misaligned assistant persona target the toxic-persona pattern (1); the helpful-persona pattern (2) in backdoors is a separate type of persona in the CoT, so those features may not fire on it.
