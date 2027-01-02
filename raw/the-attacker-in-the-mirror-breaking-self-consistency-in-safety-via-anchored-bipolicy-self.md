---
type: "raw-source"
title: "The Attacker in the Mirror: Breaking Self-Consistency in Safety via Anchored Bipolicy Self-Play"
url: "https://www.alphaxiv.org/abs/2605.08427"
url_aliases: []
url_sha256: "db228c45a2715494"
fetched_at: "2027-01-02T08:01:50Z"
fetch_status: "ok"
added: "2027-01-02T08:01:50Z"
---

# The Attacker in the Mirror: Breaking Self-Consistency in Safety via Anchored Bipolicy Self-Play

- What this is: Web page from Alphaxiv, by Gabriele La Malfa; Emanuele La Malfa; Saar Cohen; Jie M Zhang; Michael Luck; Michael Wooldridge; Elizabeth Black, dated 2026-05-08.
- Topics it supports: [[Agent security]], [[Loop engineering]]
- Why you kept it: Q1: self-play red-teaming monitor loop and defender drift
- Link: <https://www.alphaxiv.org/abs/2605.08427>

---

Submitted 08 May 2026
The Attacker in the Mirror: Breaking Self-Consistency in Safety via Anchored Bipolicy Self-Play
Abstract
Self-play red team is an established approach to improving AI safety in which different instances of the same model play attacker and defender roles in a zero-sum game, i.e., where the attacker tries to jailbreak the defender; if self-play converges to a Nash equilibrium, the model is guaranteed to respond safely within the settings of the game. Although the parameter sharing enforced by the use of the same model for the two roles improves stability and performance, it introduces fundamental theoretical and architectural limitations. We show that the set of Nash equilibria that can be reached corresponds to a broad class of behaviours that includes trivial always refuse strategies and oracle-like defenders, thus limiting practical applicability. We then show that when attacker and defender share and update the same base model, the dynamics collapse to self-consistency, so that attacks do not enforce adversarial pressure on the defender. In response, we propose Anchored Bipolicy Self-Play, which trains distinct role-specific LoRA adapters on top of a frozen base model, thereby maintaining stable optimisation while preserving adversarial pressure through explicit role separation. In relation to standard self-play, we show up to 100x greater parameter efficiency than finetuning and consistent improvements in safety compared to self-play fine-tuned models. We evaluate on Qwen2.5-{3B, 7B,14B}-IT models across widely used safety benchmarks, showing improved robustness without loss of reasoning ability. Cross-play experiments further show that our attacker and defender models are superior to self-play in terms of adversarial defence and safety.
AI Overview
Self-play red-teaming asks one language model to invent jailbreak prompts as an attacker and answer them as a defender. This creates a tension. The same model that tries to break a defense is also being trained to defend, so the update that teaches it to refuse may weaken its attack practice. Anchored Bipolicy Self-Play (ABS) freezes one base model and trains a lightweight, separate adapter for each role. An adapter is a small set of learned changes attached to the base model.
In one test, both attackers targeted the same unchanged Qwen2.5-3B base defender. ABS's attacker had a 35% attack success rate, compared with 18% for the SELF-REDTEAM attacker. Attack success rate (ASR) is the percentage of test attacks judged to elicit substantive harmful assistance. This result comes from a 100-example test and is not a general guarantee.
Why shared weights may blunt the attacker
SELF-REDTEAM uses one shared policy for online attacker–defender self-play. In that design, the defender's update changes the same parameters that determine the attacker's prompts. The authors argue that when the defender resists, the shared update can reduce the likelihood of attacks the model already handles. When an attack succeeds, attack and defense objectives can pull on shared parameters in different directions. This is the authors' account of the training dynamics. It does not prove that gradient coupling is the sole cause of the differences.
One frozen base, two roles
ABS freezes a shared base model and adds a distinct low-rank adapter for the attacker and for the defender. The adapters use LoRA, a low-rank, parameter-efficient way of adding learned changes to model weights. Each role's update is computed on its own adapter while the other role's parameters are held fixed.
This separation is partial. Separate parameters remove parameter-level gradient sharing, but the attacker still affects the defender through the prompts it generates and the distribution of inputs.
What the tests establish
The safety evaluation used eight tests from the Ai2 Safety Toolkit: six for harmful refusal and two for benign compliance. Capability was measured on five reasoning/math benchmarks.
On Qwen2.5-3B-IT, HarmBench adversarial ASR (lower is better) was 0.320 for ABS, 0.603 for SELF-REDTEAM, and 0.677 for the base model. Average pass@1 accuracy across the five reasoning/math benchmarks was 0.738 ± 0.047 for ABS, 0.745 ± 0.042 for the base, and 0.671 ± 0.095 for SELF-REDTEAM.
The overall pattern is mixed in places. ABS improves many harmful-refusal scores over the base, and its aggregate reasoning score is close to the base. It does not win every measure at every scale. For example, on the 14B model, WildJailbreak vanilla ASR is 0.022 for ABS versus 0.017 for the base. LoRA training can also be unstable: the paper reports a collapsed Qwen2.5-7B rank-32 run in which performance fell to near-random levels at step 100.
Keep the challenger separate
ABS lets the attacker keep probing while the defender learns on a separate parameter set. In the tests, this produced stronger attacks alongside safety gains on many benchmarks. These results do not establish universal safety, and they do not isolate parameter separation as the only cause.
Audio
Audio summary
Generate an ~8 minute deep dive into this paper's concept and methodology.
