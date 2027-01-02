---
type: "evergreen"
title: "Certified taps turn bounded-cost probes into a guarantee bound to one program"
created_at: "2027-01-02T06:06:51Z"
updated_at: "2027-01-02T06:06:51Z"
inputs: ["notes-on-certified-taps-private-white-box-monitoring-for-agentic-supply-chains", "concealment-pressure-comes-from-the-rewards-not-the-model"]
provenance_urls: ["https://arxiv.org/html/2612.31144", "https://alignment.anthropic.com/reports/active-concealment-of-information/", "https://openai.com/index/how-we-detect-frontier-model-misalignment/", "https://arxiv.org/html/2609.19101v2", "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://www.goodfire.com/research/reward-hacking-activation-monitors"]
refutation_status: "untested"
answers_questions: ["What does the white-box detection stack cost operationally compared to black-box monitoring, and when does the uplift shrink to zero?"]
---

# Certified taps turn bounded-cost probes into a guarantee bound to one program

Agent synthesis

Certified taps turn bounded-cost probes into a guarantee bound to one program. A linear probe adds roughly 85 ms per inference on a 27B agentic model, near 1% compute in Anthropic-style production screening; a chain-of-thought monitor adds 1.75 to 18.99 seconds per inference; one-time TEE certification costs at most 94 seconds against roughly 600 seconds of evaluation work. A black-box monitor stays flat by design, yet cannot see a wrapper that quietly injects a deceptive prompt, and the white-box gap is widest exactly when the relying party sees only the submitted solution: no intermediate conversation, no tool calls, no test-case results.

The certificate is the product. In [[notes-on-certified-taps-private-white-box-monitoring-for-agentic-supply-chains|the certification source]], a valid certificate attests the released measurement only for the committed pair of program and tap, over the trials the certifier's test environment drew, and never for a wrapper added outside that region or for behavior the test environment never induces. Releasing false-negative and false-positive counts supports every linear cost policy on one certificate without recertification, while a fixed-threshold release answers only one policy; across q certifications the measured generalization error inflates by O(sqrt(q log K / n)).

Where the uplift shrinks to zero is equally specific. On LiveCodeBench, handing the agent's reasoning trace to an LLM monitor actually lowers the monitor's score, while on SWE-bench the same trace helps Gemma-4-E4B meaningfully; on conflicting tests the mean-pooled probe reaches 0.965 against GLM-5.3-Flash's 0.942. The filter belongs to the probe stage: a flag is an input to a grading loop, not a verdict (see: [[concealment-pressure-comes-from-the-rewards-not-the-model|the flag proves nothing by itself]]).

Run probes as the high-recall filter, reserve chain-of-thought monitors for the cases where the trace helps, certify through the TEE protocol before relying on the flag, and read the FN and FP counts against your own cost policy rather than a single threshold.

## Where it comes from

- [[notes-on-certified-taps-private-white-box-monitoring-for-agentic-supply-chains|Certified Taps: Private White-Box Monitoring for Agentic Supply Chains]]

## What this builds on

- [[concealment-pressure-comes-from-the-rewards-not-the-model|Concealment pressure comes from the rewards, not the model]]
