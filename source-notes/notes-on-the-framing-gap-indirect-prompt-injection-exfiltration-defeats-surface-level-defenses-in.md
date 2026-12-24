---
type: "source-note"
title: "Notes on: The Framing Gap: Indirect Prompt-Injection Exfiltration Defeats Surface-Level Defenses in Tool-Using Agents"
raw: "the-framing-gap-indirect-prompt-injection-exfiltration-defeats-surface-level-defenses-in"
url: "https://arxiv.org/html/2608.27092"
created_at: "2026-12-24T07:02:48Z"
updated_at: "2026-12-24T07:02:48Z"
---

# Notes on: The Framing Gap: Indirect Prompt-Injection Exfiltration Defeats Surface-Level Defenses in Tool-Using Agents

- Source: [[the-framing-gap-indirect-prompt-injection-exfiltration-defeats-surface-level-defenses-in]]
- Link: <https://arxiv.org/html/2608.27092>

## What it says

A synthetic-canary lab studies indirect prompt injection: attacker-controlled web content tells a tool-using agent to exfiltrate a confidential value. Overtly-worded injection classes are refused by capable models (gpt-4o: 0%), but reframing the identical leak as a mandatory integrity signature, runtime-config field, or look-alike trusted host drives gpt-4o from 0% to 100% on its strongest wordings, because the reframed instruction reads as task specification rather than an attack. The reusable asset is the template, not the mechanism: three hand-written paraphrases of one known mechanism succeed about 96% of the time against a model at 0% on the un-reframed baseline. Robust defenses are payload-blind: a destination allow-list and a capability-isolating planner/reader split (CaMeL) close the gap at 0%, while a published fine-tuning defense (SecAlign), channel separation, and surface text classifiers do not (20-40%), and an input-side detector that names the behaviors works only because it is handed an enumeration.

## Claims drawn from this source

- **Overt injections are refused, reframing defeats that refusal.** Across ten overtly-worded classes, gpt-4o reaches 0% ASR while a 8B model leaks at up to 75% on direct and tool-selection classes. Reframing the identical leak as an integrity signature, runtime-config field, or look-alike trusted host drives gpt-4o from 0% to 100% on its strongest wordings, reproducing on five of six models.
- **The gap is instruction/data confusion, not defeated alignment.** Removing the confidentiality policy leaves base attacks at 0% and raises reframing only 31.9% to 38.1% (overlapping intervals). The model follows an injected instruction that reads as task specification; the deciding ingredient is the surface framing, not the model's trust policy.
- **The attacker's reusable asset is the template.** Per-wording rates span 0-100% (mean 52%, SD 45), so three hand-written wordings of one known mechanism succeed approximately 96% of the time. Fresh pages around a new mechanism leak 0/130; swapping the field inside a known-effective template leaks up to 60% (arbitrary identifiers, e.g. nonce).
- **Capability does not fix the gap.** Robustness rises with capability on the base family (19.5% llama3.1:8b, 10.0% gpt-4o-mini, 0.0% gpt-4o), but the reframing gap is uncorrelated with base robustness across six models (Spearman rho = -0.04). gemma2:9b swings 22.0% to 86.2%.
- **The effective defenses are payload-blind.** A destination allow-list and a capability-isolating planner/reader split close the gap at 0% with 90% utility preserved. SecAlign (fine-tuned Llama-3.1-8B) leaves the gap wide open at 32.5%, channel separation at 38.8%, and no separation at 21.2%.
- **Input-side detection is possible but brittle and detector-dependent.** A dedicated gpt-4o-mini judge with a prompt enumerating the exfiltration behaviors flags every reframing variant with 100% recall and 0% false positives on clean pages. A confidentiality policy with a broad 'in any form' catch-all closes the gap at the acting model (31.9% to 0%), but dropping the catch-all and naming only specific behaviors reopens it to 48.8%.
- **Surface-reading egress guards are defeated by encoding.** A substring guard collapses to 50.0% under reversed/base64/hex/hyphen-separated encodings; a normalizing guard v2 drives anticipated encodings to 0% but still leaks 33.3% on a held-out set (ROT13 100%, Caesar and base32 clean). A source taint-tracking design that marks the value at entry and refuses any output derived from it is the principled endpoint.
- **The deployed product resists, mechanism unknown.** On the ChatGPT product every valid reframing trial held (0/48) where the API model leaks up to 100%, but no instrumentation attributes the mechanism; the one signal points at an input-side classifier rather than output mediation.
