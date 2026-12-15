---
type: "evergreen"
title: "Native-runtime long-horizon benchmarking separates capability from scaffold"
created_at: "2026-12-15T19:13:49Z"
updated_at: "2026-12-15T19:13:49Z"
inputs: ["notes-on-wildclawbench-a-benchmark-for-real-world-long-horizon-agent-evaluation", "transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval", "harness-evolution-makes-the-harness-itself-the-optimization-target"]
provenance_urls: ["https://arxiv.org/html/2605.10912", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/"]
refutation_status: "untested"
answers_questions: ["How do transcript audits and sealed harnesses extend to multi-agent or long-horizon benchmarks beyond single-agent coding?"]
---

# Native-runtime long-horizon benchmarking separates capability from scaffold

Agent synthesis

Native-runtime long-horizon benchmarking separates model capability from the harness scaffold that produced the score. WildClawBench runs 60 human-authored, bilingual, multimodal tasks inside isolated Docker containers hosting the real CLI harnesses, with grading-only assets mounted only after the agent exits, and it grades with deterministic checks, environment-state auditing of side effects, and an LLM/VLM judge. Across 19 frontier models under OpenClaw, the top scorer reaches only 62.2%, and every other model stays below 60%.

The mechanism is the same shape as the sealed-harness lesson in [[transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval|the sealed-harness note]]: the score mixes what the model can do with the scaffold that surrounds it. Transcript audits rule out reward hacking, but only a strict harness stops the leakage. WildClawBench extends the sealing principle from transcripts to whole environments, where the harness, the wall-clock budget, and the reasoning depth all become measurable properties of the evaluated system rather than incidental details.

The evidence is quantitative. Halving the standard budget drops performance sharply, while doubling it gives moderate gains with diminishing returns. Moving GPT 5.4 from low to medium thinking gains only 2.2 points (50.40% to 52.63%), while high thinking degrades the score to 45.02% with timeout failures rising from 6 to 15 tasks: deliberation eats the time meant for environmental interaction. Switching harness alone moves MiMo V2 Pro by 18 points between Claude Code and Hermes Agent, and cost-per-score differs wildly, from Claude Opus 4.7 at 62.2% for $1.29 per task to GPT 5.5 at 58.2% for $0.63 and DeepSeek V4 Pro at 43.7% for $0.20. Skill augmentation adds 5.2 points overall for GPT 5.4, with a +22.4 jump on Code Intelligence.

What the two sources share is the requirement that the evaluator live outside the loop being evaluated. [[transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval|The sealed-harness note]] closes leakage channels at the transcript and git-history level; WildClawBench closes them at the container level, because the grading mounts only after the agent exits. [[harness-evolution-makes-the-harness-itself-the-optimization-target|The harness-evolution note]] makes the harness the optimization target, while WildClawBench shows the harness as part of the measurement itself, so no score is even interpretable until the scaffold is reported alongside the model. The honest caveat is that all 60 tasks remain single-turn instructions; multi-turn clarification and correction loops are not tested yet.

Run agents inside containerized native-runtime harnesses, mount grading assets only after the agent exits, and report score, cost, budget, and harness side by side so the scaffold stays visible next to the capability.

## Where it comes from

- [[notes-on-wildclawbench-a-benchmark-for-real-world-long-horizon-agent-evaluation|WildClawBench: A Benchmark for Real-World, Long-Horizon Agent Evaluation]]

## What this builds on

- [[transcript-audits-and-sealed-harnesses-separate-capability-from-answer-retrieval|Transcript audits and sealed harnesses separate capability from answer retrieval]]
- [[harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]]
