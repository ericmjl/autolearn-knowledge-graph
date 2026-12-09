---
type: "evergreen"
title: "A pass mark on a flaky judge hides its own false-alarm rate"
created_at: "2026-12-09T13:10:42Z"
updated_at: "2026-12-09T13:10:42Z"
inputs: ["notes-on-github-hemanth1999k-mistrial-is-your-llm-judge-flaky-re-run-any-evaluator-across-runs", "pin-anchor-migrate-and-re-check-the-llm-judge-as-a-versioned-dependency"]
provenance_urls: ["https://github.com/hemanth1999k/mistrial", "https://tianpan.co/blog/2026/05/17/llm-judge-versioned-dependency-eval-history", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What does a practical judge-migration protocol look like: how large an anchor set, how does the re-score get budgeted, and who signs off on the exchange rate?"]
---

# A pass mark on a flaky judge hides its own false-alarm rate

Agent synthesis

A pass mark on a flaky judge reports a number, not a decision. The gate-risk probe re-samples the aggregate score 20,000 times from the observed verdicts, and the false-alarm rate is the honest version of the pass mark: on 32 tricky cases, a 0.5 mark under gpt-5.4-mini lands in a 0.41 to 0.50 band and trips red 90% of the time with nothing changed, while gpt-5.4-nano goes red 100% of the time and gpt-5.5 goes red 0%.

The reliability ladder works before the gate fires. Self-agreement is the primary gate because it does not depend on how many runs you did; a 5-vote majority lifts self-agreement from 92% to 99%, and adaptive re-asking reaches the same numbers with 177 fewer calls than voting five times everywhere, because only the disagreeing cases get re-run. The sentinel re-checks a frozen, human-labeled anchor set on a schedule, exits 0 STABLE, 2 JUDGE_DRIFT, or 3 anchors-changed, and catches a vendor's quiet model update before it blocks a release. Known limits come along with it: a handful of cases is not evidence, and a judge can be perfectly consistent yet consistently wrong, so the card keeps self-agreement and accuracy against human labels side by side.

Pinning and re-checking do not by themselves make the gate honest. According to [[pin-anchor-migrate-and-re-check-the-llm-judge-as-a-versioned-dependency|the sampled pin-and-migrate note]], the instrument discipline is pin, anchor, migrate, and re-check: a frozen anchor set of about fifty to a few hundred outputs, a re-score of the anchor set under old and new judges, and the translated pass mark that keeps the pass rate. The instrument discipline is only as honest as the gate's alarm budget: the translated mark is a mapping, not a consensus, so the six cases that change verdict across the nano to gpt-5.5 swap (0.5 becomes about 0.62) land in front of a human, not into the average. According to [[notes-on-github-hemanth1999k-mistrial-is-your-llm-judge-flaky-re-run-any-evaluator-across-runs|the mistrial source]], stronger judges are not immune, only harder to catch, flipping at 1 to 3% of cases where a reasonable person could go either way, and between-tier agreement is wider than within-tier agreement (kappa 0.60 between gpt-5.4-nano and gpt-6.1-sol, alpha 0.97 across the three gpt-6 judges).

Start with the pass mark CI already enforces: run the gate-risk probe on it, set self-agreement as the primary gate, wrap the judge in a majority or adaptive vote when its flakiness is material, and freeze the anchor set for the sentinel before the next model refresh. The exchange rate earns its keep when it is read by a human on the changed cases, and the gate stays honest because it reports its own alarm rate next to the score.

## Where it comes from

- [[notes-on-github-hemanth1999k-mistrial-is-your-llm-judge-flaky-re-run-any-evaluator-across-runs|GitHub - hemanth1999k/mistrial: Is your LLM judge flaky? Re-run any evaluator across runs, judge models and rubric wordings, and get a reliability card.]]

## What this builds on

- [[pin-anchor-migrate-and-re-check-the-llm-judge-as-a-versioned-dependency|Pin, anchor, migrate and re-check the LLM judge as a versioned dependency]]
