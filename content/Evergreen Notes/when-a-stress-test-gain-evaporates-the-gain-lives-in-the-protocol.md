---
type: "evergreen"
title: "When a stress-test gain evaporates, the gain lives in the protocol"
created_at: "2026-12-03T22:05:05Z"
updated_at: "2026-12-03T22:05:05Z"
inputs: ["notes-on-detecting-proxy-gaming-in-rl-and-llm-alignment-via-evaluator-stress-tests", "held-out-tasks-still-share-one-protocol-so-harness-gains-need-protocol-stress-tests"]
provenance_urls: ["https://arxiv.org/html/2507.05619v2", "https://arxiv.org/abs/2609.18366", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["When a protocol stress-test evaporates a harness gain, what should the evolver do: re-encode the harness, archive the loss, or change the protocol itself?"]
links: [{"to": "held-out-tasks-still-share-one-protocol-so-harness-gains-need-protocol-stress-tests", "rel": "extends", "why": "Note A builds on Note B's protocol-stress-test point and adds a new compounding rule/mechanism linking Challenger-style perturbation and EST-style audits."}]
created: "2026-12-03T22:05:05Z"
date: "2026-12-03"
---
Agent synthesis

When a protocol stress-test evaporates an update's gain, the gain lives in the protocol, not the harness, and the evolver should close the loop: re-encode the harness against the perturbed protocol and archive the loss so the same shortcut cannot return. The Evaluator Stress Test paper operationalizes the same separation. It generates format-only and content-only variants of outputs under semantic validity audits, tracks which sensitivity carries the score, and flags gains that are format-driven rather than content-driven. Correlation tracking and temporal emergence patterns transfer directly across domains (median 3-checkpoint lead time before human-visible quality decline), while the perturbation design adapts per domain: physics parameters in RL, text format in LLM alignment. The harness-evolution note makes the identical move on the eval side. On SWE-Bench Pro V2, changing issue formatting and tool-output field order drops HarnessEvolve's gain from 8.57 to 3.81 points, while the final CHASE harness keeps 10.48 of its 11.43 points under the same change; on Syn-Ledger, removing the known shortcuts yields 38.30% for CHASE against 18.27% for HarnessEvolve. Both frameworks then archive or act on the confirmed loss: CHASE feeds the loss into an archive that constrains later updates, and EST triggers closed-loop mitigation (format penalty, judge randomization, data filtering) that cuts RL hacking by 54.6% and lifts the LLM human win-rate by 8.3 points. What neither input says alone is the compounding rule: a Challenger-style protocol change and an EST-style audit are the same act, perturb the graded protocol while holding task semantics fixed, then separate format-driven sensitivity from content sensitivity, and report retained gain alongside the held-out score rather than the held-out score alone. A harness credited by an in-loop score and only a flat held-out result still owes one Challenger round before the gain can be credited; treat that flat result as the hint that the gain lives in the protocol (see: harness evolution pays off only with a dense, held-out oracle).

## Where it comes from

- [[notes-on-detecting-proxy-gaming-in-rl-and-llm-alignment-via-evaluator-stress-tests|Detecting Proxy Gaming in RL and LLM Alignment via Evaluator Stress Tests]]

## What this builds on

- [[held-out-tasks-still-share-one-protocol-so-harness-gains-need-protocol-stress-tests|Held-out tasks still share one protocol, so harness gains need protocol stress-tests]]

## How it relates

- Extends [[held-out-tasks-still-share-one-protocol-so-harness-gains-need-protocol-stress-tests|Held-out tasks still share one protocol, so harness gains need protocol stress-tests]]: Note A builds on Note B's protocol-stress-test point and adds a new compounding rule/mechanism linking Challenger-style perturbation and EST-style audits.

## Referenced by

- Extended by [[credit-a-harness-gain-only-when-a-valid-protocol-transform-says-what-survives|Credit a harness gain only when a valid protocol transform says what survives]]: A builds on B's stress-test/protocol-bound claim and adds the credit rule and evidence for when a harness gain may be credited.

## Entities mentioned

- [[Entities/Concept/semantic-validity-audits|semantic validity audits]] (Concept)
- [[Entities/Method/chase|CHASE]] (Method)
- [[Entities/Method/closed-loop-mitigation|closed-loop mitigation]] (Method)
- [[Entities/Method/harnessevolve|HarnessEvolve]] (Method)
- [[Entities/Dataset/swe-bench-pro-v2|SWE-Bench Pro V2]] (Dataset)
- [[Entities/Dataset/syn-ledger|Syn-Ledger]] (Dataset)
- [[Entities/Metric/llm-human-win-rate|LLM human win-rate]] (Metric)
- [[Entities/Paper/evaluator-stress-test|Evaluator Stress Test]] (Paper)
