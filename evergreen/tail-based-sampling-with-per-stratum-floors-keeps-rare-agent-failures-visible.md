---
type: "evergreen"
title: "Tail-based sampling with per-stratum floors keeps rare agent failures visible"
created_at: "2027-01-02T07:06:27Z"
updated_at: "2027-01-02T07:06:27Z"
inputs: ["notes-on-trace-sampling-for-agents-which-of-10-million-daily-spans-are-worth-keeping-tianpan-co", "production-trace-sampling-serves-risk-not-volume"]
provenance_urls: ["https://tianpan.co/blog/2026/04/24/trace-sampling-agents-which-spans-keep", "https://qabattle.com/blog/production-agent-trace-evaluation-sampling", "https://mlflow.org/articles/agent-observability-patterns/", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How should the trace-sampling stratum boundaries (conversation length, retry state, tool choice) be chosen when you do not yet know where incidents hide?"]
---

# Tail-based sampling with per-stratum floors keeps rare agent failures visible

Agent synthesis

Tail-based sampling with per-stratum floors keeps the rare agent failures that uniform sampling averages away. A uniform 1% sampler drops the failures that matter most, because the failure that needs a page is by definition rare, and the interesting properties of an agent trace (did it error, did it cost more than expected, did the eval score drop, did the planner loop) are not knowable at trace start. [[notes-on-trace-sampling-for-agents-which-of-10-million-daily-spans-are-worth-keeping-tianpan-co|the TianPan trace-sampling source]] moves the keep/drop decision to trace end, where the collector buffers spans and evaluates the policy at root-span close. It prices the scale: about 25 kilobytes per agent trace, roughly 50 times larger than a traditional API trace, and half a million traces per day on a moderately busy product, heading toward ten million before the invoice arrives.

The stratum-boundary answer is floors, not guesses. Define the strata explicitly (tenant tier, region, task type, tool used) and set a per-stratum minimum: every tenant retains at least N traces a day and every task type at least M traces a day, regardless of the global rate. Floors, not ratios, protect the long tail of small tenants whose failures live in rare attribute combinations. Root-span tags (user_id, tenant_id, session_id, task_type, model_version, prompt_version, tool_set) propagate to every child span, so the collector can make per-tenant decisions and the cost-attribution rollup has something to roll up. A sampler that covers attribute combinations rather than trace count catches a first malformed-JSON tool response or a new prompt-injection vector before it becomes public.

The selection layer comes from [[production-trace-sampling-serves-risk-not-volume|the risk-not-volume trace note]]: capture, payload policy and evaluation selection are three separate decisions to make before the run starts, the population ledger is the only honest raw count, and strata go around behaviors (tool choice, handoff path, conversation-length band, retry state, guardrail result, deployment cohort) rather than endpoints. The retention side joins the same ledger: a 24-72 hour hot tier, a 30-day warm tier (ClickHouse compresses agent traces 10 to 50 times), a cold tier for explicitly promoted traces only (incidents under investigation, compliance holds, gold-set members), and a metadata-only index kept 90 days so that "we don't have the trace, but we have the receipt" is a real answer. The sampling policy belongs on the same review document as the inference budget, versioned, reviewed and owned, not a default left over from a stateless-API era.

The two notes answer different halves: selection of what to grade in [[production-trace-sampling-serves-risk-not-volume|the risk-not-volume trace note]] and retention of what survives in [[notes-on-trace-sampling-for-agents-which-of-10-million-daily-spans-are-worth-keeping-tianpan-co|the TianPan trace-sampling source]]. The synthesis is a stratum floor plus a selection rule under one contract: floors per tenant and task type, behaviors as grading strata, root-span tag propagation, a metadata index that outlives the payload, and a policy reviewed next to the inference spend. Set the per-stratum floors first, propagate the root-span tags, tier storage with explicit promotion criteria, and review the sampling contract beside the inference budget, not beside the release calendar (see: [[production-trace-sampling-serves-risk-not-volume|production sampling serves risk, not volume]]).

## Where it comes from

- [[notes-on-trace-sampling-for-agents-which-of-10-million-daily-spans-are-worth-keeping-tianpan-co|Trace Sampling for Agents: Which of 10 Million Daily Spans Are Worth Keeping - TianPan.co]]

## What this builds on

- [[production-trace-sampling-serves-risk-not-volume|Production trace sampling serves risk, not volume]]
