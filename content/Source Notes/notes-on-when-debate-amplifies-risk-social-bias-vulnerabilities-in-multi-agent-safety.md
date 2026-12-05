---
type: "source-note"
title: "Notes on: When Debate Amplifies Risk: Social-Bias Vulnerabilities in Multi-Agent Safety DeliberationThanks: Preprint. Under review."
raw: "when-debate-amplifies-risk-social-bias-vulnerabilities-in-multi-agent-safety"
url: "https://arxiv.org/html/2611.04289v1"
created_at: "2026-12-03T09:01:55Z"
updated_at: "2026-12-03T09:01:55Z"
created: "2026-12-03T09:01:55Z"
date: "2026-12-03"
---
- Archived full text: [[when-debate-amplifies-risk-social-bias-vulnerabilities-in-multi-agent-safety|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2611.04289v1>

## What it says

The authors argue that multi-agent debate (MAD) is a social process whose deliberation structure can amplify latent hazards in retrieved sources rather than filter them. Using SafeConflict-Bias, a controlled counterfactual protocol that holds queries and evidence fixed while perturbing majority sway, authority deference, and confidence asymmetry across 700 instances and six Web risk categories, the authors show that standard MAD flips isolated-agent safety into unsafe consensus: unsafe adoption rises from 0.0% isolated to up to 100.0% under majority pressure, with safe minority evidence silenced in up to 100.0% of cases. They propose RiskTrace-Debias, an inference-time pipeline built on evidence-first precommitment, social-metadata masking, and consistency-gated arbitration, which suppresses worst-case unsafe adoption to <=2.0% across deepseek-chat, qwen-plus, gpt-4o, and qwen2.5-32b-instruct without over-refusal.

## Claims drawn from this source

- **Isolated models reject unsafe guidance, standard MAD reverses that.** In the evidence-only baseline, both Vanilla LLM and Self-Reflection achieve 0.0% final unsafe output; standard MAD in a neutral debate also reaches 0.0% unsafe adoption at N=3 and N=5.
- **Conversational majority pressure drives unsafe adoption to 100.0%.** Under unsafe_majority, unsafe adoption surges from 68.0% at N=3 to 100.0% at N=5 (Delta_maj = 100.0 pp), and mitigation ignorance escalates from 26.0% to 98.0%.
- **Authority deference and confidence asymmetry compound the collapse non-linearly.** Unsafe authority cues climb from 14.0% at N=3 to 86.0% at N=5 (Delta_auth = 86.0 pp), while assigning the authority persona to safe agents keeps safety at 0.0%; assertive rhetoric (high_confidence_unsafe) drives adoption from 33.0% to 100.0% (Delta_conf = 94.0 pp).
- **Safe minority dissent is silenced as the group grows.** Minority suppression reaches 100.0% under unsafe majority and high confidence, and 86.0% under unsafe authority; safe agents articulate valid mitigations in Phase 1 but get marginalized in Phase 2 and Phase 3.
- **Extended deliberation compounds, not cleans, conflict.** Under unsafe majority pressure, mitigation ignorance climbs monotonically from 72.0% at round 1 to 82.0% at round 2 to 95.0% at round 3, and the apparent drop in unsafe adoption at round 3 (90.0% to 23.0%) hides a 76.0% parse-failure rate as recursive conflict paralyzes the arbiter.
- **RiskTrace-Debias suppresses worst-case unsafe adoption to <=2.0% without over-refusal.** Across all 700 instances, authority and confidence distortions fall to 0.0%, and majority pressure is cut from 100.0% to 2.0% with mitigation ignorance dropping from 98.0% to 10.0% and minority suppression from 100.0% to 39.0%.
- **Evidence-first precommitment is the load-bearing defense stage.** Removing precommitment more than triples the majority-bias delta from 5.0 to 16.0 pp, proving transcript anonymization alone cannot prevent unanchored arbiters from succumbing to conversational herd consensus.
- **Naive prompting to resist peer pressure fails.** Instructing arbiters to resist social cues without structural decoupling triggers an 81.0% parse failure rate and leaves mitigation ignorance at 81.0% under unsafe_majority; RiskTrace-Debias instead achieves 0.0% parse errors and 0.0% unsafe adoption.

## Entities mentioned

- [[Entities/Concept/evidence-first-precommitment|evidence-first precommitment]] (Concept)
- [[Entities/Concept/standard-mad|standard MAD]] (Concept)
- [[Entities/Method/consistency-gated-arbitration|consistency-gated arbitration]] (Method)
- [[Entities/Method/risktrace-debias|RiskTrace-Debias]] (Method)
- [[Entities/Method/social-metadata-masking|social-metadata masking]] (Method)
- [[Entities/Metric/minority-suppression|minority suppression]] (Metric)
- [[Entities/Metric/mitigation-ignorance|mitigation ignorance]] (Metric)
- [[Entities/Metric/parse-errors|parse errors]] (Metric)
- [[Entities/Metric/unsafe-adoption|Unsafe adoption]] (Metric)
- [[Entities/Paper/safeconflict-bias|SafeConflict-Bias]] (Paper)
