---
type: "evergreen"
title: "Golden-set drift shows up as divergence between experiment scores and production signals"
created_at: "2026-12-15T00:11:37Z"
updated_at: "2026-12-15T00:11:37Z"
inputs: ["notes-on-golden-dataset-evaluation-build-and-maintain-llm-test-sets-langfuse", "small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number"]
provenance_urls: ["https://langfuse.com/resources/engineering/golden-dataset-evaluation", "https://www.splunk.com/en_us/blog/artificial-intelligence/introducing-evaluation-engine.html", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://galileo.ai/blog/multi-agent-ai-system-failure-recovery", "https://en.wikipedia.org/wiki/Test", "https://blog.anthropic.com/building-effective-agents", "https://www.composo.ai/post/eval-drift/"]
refutation_status: "untested"
answers_questions: ["How should the golden set be built, sized, and re-validated so that evaluator tolerance is re-measured against a trustworthy reference rather than a stale one?"]
---

# Golden-set drift shows up as divergence between experiment scores and production signals

Agent synthesis

Golden-set drift shows up as divergence between experiment scores and production signals, and that gap is what makes a re-measured tolerance honest. According to [[small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|the sampled note]], the tolerance on a tuned evaluator is a recall number that gets re-measured after every model swap and significant product change. The missing half is how the reference set behind that number stays useful. In [[notes-on-golden-dataset-evaluation-build-and-maintain-llm-test-sets-langfuse|the Langfuse source note]], the set is a living test suite carrying dated, deduped, versioned items, not a frozen fixture.

Build it from production traces, not from invented edge cases, keep every failure mode at least a few items so an easy-case set cannot score 95 percent forever, and date every item so the age distribution reads at a glance. Dedup on intake so paraphrases do not overweight one question, add fresh production failures as candidates routed through expert review, and let the dataset version each change so an experiment records the state it ran against and two prompt versions can be scored on one pinned version of the set.

The detection is the divergence. Strong experiment scores alongside weakening production signals such as user feedback and online evaluator scores mean the set no longer represents traffic, not that the model regressed. A quarterly review of items older than six months retires dead behaviors while passing items stay, because a green item proves the behavior still holds. Re-measure tolerance against a set whose age is visible, and treat any gap between the golden set and production signals as a re-baseline event rather than a pass.

## Where it comes from

- [[notes-on-golden-dataset-evaluation-build-and-maintain-llm-test-sets-langfuse|Golden dataset evaluation: build and maintain LLM test sets - Langfuse]]

## What this builds on

- [[small-tuned-evaluators-carry-the-per-call-layer-tolerance-is-a-recall-number|Small tuned evaluators carry the per-call layer; tolerance is a re-measured recall number]]
