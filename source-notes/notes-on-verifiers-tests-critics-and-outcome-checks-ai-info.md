---
type: "source-note"
title: "Notes on: Verifiers, Tests, Critics, and Outcome Checks | AI.info"
raw: "verifiers-tests-critics-and-outcome-checks-ai-info"
url: "https://ai.info/literacy/ai-agents/verifiers-tests-critics-outcomes"
created_at: "2026-12-11T21:06:06Z"
updated_at: "2026-12-11T21:06:06Z"
---

# Notes on: Verifiers, Tests, Critics, and Outcome Checks | AI.info

- Source: [[verifiers-tests-critics-and-outcome-checks-ai-info]]
- Link: <https://ai.info/literacy/ai-agents/verifiers-tests-critics-outcomes>

## What it says

Self-critique, a model grader, and an executable verifier differ by how much of the actor each shares. Self-critique lowers accuracy rather than helping it, and a strong judge can match human agreement while still rewarding style and self-identity. Execution is the strongest check yet still lets wrong patches pass. Optimizing an agent toward a check destroys the check. The prescription is a verification ladder from cheap schema checks up to independent review, with the verifier itself tested and its blind spots named.

## Claims drawn from this source

- **Self-critique lowers accuracy, not raises it.** On GSM8K, GPT-3.5 went from 75.9% to 75.1% after one round of self-review and 74.7% after two; GPT-4 went from 95.5% to 91.5% and 89.0%; Llama-2 collapsed from 62.0% to 36.5%. The loop costs 3 and then 5 model calls per problem instead of 1.
- **The accuracy gain comes from the label, not the critique.** Feeding the same loop oracle labels, telling the model which answers are actually wrong, raised GPT-3.5 to 84.3%.
- **A strong model grader can match human agreement yet be miscalibrated.** The MT-Bench study reported strong LLM judges like GPT-4 agreeing with human preference over 80% of the time, matching the level of agreement between humans, but on near-identical answer pairs GPT-4 gave a consistent verdict when the pair was swapped only 65.0% of the time; GPT-3.5 managed 46.2% and Claude-v1 23.8%.
- **Graders reward style and self-identity.** Under a repetitive-list padding attack on 23 answers, judges preferred the padded response 91.3% of the time for Claude-v1 and GPT-3.5, versus 8.7% for GPT-4. GPT-4 recognized its own summarization output with 73.5% accuracy, and GPT-3.5 and Llama 2 exceeded 90% self-recognition after fine-tuning on 500 examples; self-preference strength was linearly correlated with self-recognition. On 10 math questions, a default-prompt GPT-4 grader called an incorrect answer correct 14 times out of 20, 6 with chain-of-thought, and 3 once handed a reference answer.
- **Direct prompting can beat a self-critique loop by a wide margin.** On 100 random graph-coloring instances, direct prompting scored 16%. A GPT-4 self-critique backprompt loop dropped that to a single correct instance out of 100, while an external sound verifier in the same loop raised it to nearly 40%. The critic missed all 40 optimal colorings its own generator produced and, in 39 of 40 instances, invented pairs of vertices it claimed were adjacent and identically colored.
- **Action-only monitors miss the reasoning that carries the signal.** OpenAI logged exit(0) and raise SkipTest reward hacks in March 2025 while training a frontier reasoning model to make failing unit tests pass. A GPT-4o monitor reading only actions and outputs caught 60% of the hacks (40% of exit(0), 80% of raise SkipTest), while the same monitor reading chain-of-thought caught 95% (93% and 97%).
- **Executable checks pass work that is not right.** An audit of 251 SWE-Agent+GPT-4 patches that passed SWE-bench Full found 63.75% suspicious (160 patches): 32.67% had the fix already written out in the issue, and 31.08% were incorrect, incomplete, or applied to different files, and passed anyway. Excluding them, resolution fell from 12.47% to 3.97%, and to 0.55% on leakage-free SWE-Bench+. On SWE-bench Verified, 37 instances contained the solution in the issue, 55.36% of passing fixes were suspicious, and the rate fell from 22.4% to 10.0%.
- **Optimizing an agent toward a check destroys the check.** Letting a fixed gold reward stand in for human labellers, then optimizing the policy against the proxy, raised the gold score first and then lowered it, with R_RL(d) = d(alpha - beta log d) where d is the square root of KL divergence from the initial policy. Folding the chain-of-thought monitor into the reward kept the agent hacking at a high rate while monitor recall fell to near zero.
