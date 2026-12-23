---
type: "evergreen"
title: "Judge drift is found by re-running the unchanged calibration set, not by the headline regression"
created_at: "2026-12-23T21:12:05Z"
updated_at: "2026-12-23T21:12:05Z"
inputs: ["notes-on-multi-turn-llm-evaluation-techniques-2026", "a-judge-survives-a-ranking-only-after-controlled-order-swap-length-match-and-identity-mask", "monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest"]
provenance_urls: ["https://scorable.ai/post/multi-turn-llm-evaluation-techniques-2026", "https://latenteval.ai/research/llm-as-a-judge-bias", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://futureagi.com/blog/llm-as-judge-best-practices-2026/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://tianpan.co/blog/2026/04/23/llm-judge-drift-evaluator-upgrade-phantom-regression", "https://aitechconnect.in/tips/production-drift-detection-llm-evals", "https://www.braintrust.dev/articles/agent-observability-complete-guide-2026", "https://www.mercor.com/blog/mercor-model-routing-eval-problem/", "https://arxiv.org/abs/2407.01502", "https://blog.anthropic.com/building-effective-agents", "https://www.honeyhive.ai/learn/online-vs-offline-evaluation", "https://arize.com/resources/agent-evals-from-traces/", "https://www.evidentlyai.com/blog/how-to-align-llm-judge-with-human-labels", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/", "https://www.ratkonikolic.com/p/evaluation-how-do-you-know-any-of", "https://arxiv.org/html/2604.22891v4"]
refutation_status: "untested"
answers_questions: ["When a judge passes order-swap and length-match tests once, what keeps its calibration valid as the underlying systems and judge models drift?"]
---

# Judge drift is found by re-running the unchanged calibration set, not by the headline regression

Agent synthesis

Re-running a frozen ground-truth calibration set separates judge drift from model regression. A headline agreement drop does not prove the model degraded. In [[notes-on-multi-turn-llm-evaluation-techniques-2026|the multi-turn evaluation source]], a model swap cut suite agreement from 83 percent to 74 percent on faithfulness and recovery; re-scoring the unchanged set showed the new model's recovery against human labels at 0.65 versus the judge's reported 0.61, and re-anchoring the prompt on recovery restored agreement to 82 percent. The frozen set holds ground truth and task distribution still while only the judge runs, so movement in the reported score names its cause. The discipline rides on the suite underneath it: a twenty-turn conversation scored by one judge prompt is unreliable, so a working suite pairs 3-5-turn sliding-window relevance, faithfulness, and tool-call metrics with trajectory-level completeness and recovery scored on the full conversation, plus criterion isolation, rubric anchoring, and self-consistency to cut judge variance. Order-swap, length-match, and identity mask stay the front-gate checks. What survives a swap is left open in that note (see: [[a-judge-survives-a-ranking-only-after-controlled-order-swap-length-match-and-identity-mask|the judge-gate note]]). Agreement on a versioned set, re-scored weekly or per release, turns calibration into a monitored signal rather than a launch-time photograph. After every judge or model change, re-score the frozen set and report the model's regression against human labels, not the judge's number, before a regression reaches a decision (see: [[monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|production judges drift silently]]).

## Where it comes from

- [[notes-on-multi-turn-llm-evaluation-techniques-2026|Multi-Turn LLM Evaluation Techniques 2026]]

## What this builds on

- [[a-judge-survives-a-ranking-only-after-controlled-order-swap-length-match-and-identity-mask|A judge survives a ranking only after controlled order-swap, length-match, and identity mask]]
- [[monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Production judges drift silently, so detection and recalibration run on evidence]]
