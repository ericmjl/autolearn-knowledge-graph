---
type: "raw-source"
title: "Your Agent Passes Evals and Fails in Production. Here's Why. (2026)"
url: "https://futureagi.com/blog/agent-passes-evals-fails-production-2026/"
url_aliases: []
url_sha256: "b48c202416467a47"
fetched_at: "2026-12-29T22:00:54Z"
fetch_status: "ok"
added: "2026-12-29T22:00:54Z"
---

# Your Agent Passes Evals and Fails in Production. Here's Why. (2026)

- What this is: Web page from Future AGI, by Rishav Hada, dated 2026-04-21.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How drift signals route the weekly eval-set intake mechanically (six drift modes that age eval sets, trace-as-eval loop closes the gap)
- Link: <https://futureagi.com/blog/agent-passes-evals-fails-production-2026/>

---

Your Agent Passes Evals and Fails in Production. Here's Why. (2026)
Your eval set is a snapshot, production is a river. Six drift modes that age eval sets, and the human-reviewed workflow for turning production traces into regression cases.
On this page
3:14 am. The customer-support agent that shipped Wednesday at 0.91 average on a CI eval suite (47 scenarios, four rubrics, three sprints green) is now quoting refund amounts off by an order of magnitude, contradicting itself across turns, and on one trace handing a user another customer’s order. You pull the failing conversations. Every single one passes the per-turn faithfulness rubric. Every single one failed the user. The eval says ship. Production says you already broke trust.
This is the trace-eval gap, and it’s the most reliable on-call pattern of 2026. The instinct is to blame the rubric. The right read is that the rubric was fine in March and ageing in April; production has been moving the entire time. Your eval set is a snapshot. Production is a river. Evals don’t ship. Traces do. Every release ages your eval set the day it lands; without a pipeline that promotes new failure modes back into the offline set, the offline-pass-prod-fail gap is mathematical, not accidental.
This guide treats production traces as inputs to evaluation review, alongside curated regression cases. Pin rubrics and judges, configure scoring separately in CI and production, and validate the input preparation and results in each environment. The sections below cover drift modes, trace scores, failure investigation and engineer-owned dataset updates; no shared rubric guarantees matching scores or deployment safety.
TL;DR: six drift modes age every eval set
Each is a different timescale. Dataset and user-distribution drift creep in weeks. Tool-API and prompt drift land overnight. Retrieval-corpus drift is silent until a re-index. Agent-step compounding is structural and was never going to be caught by single-turn rubrics. None of them are a “more evals” problem. They are an architecture problem.
The eval set ages the day it ships
When you froze the eval set, you froze a hypothesis about what users would do, which tools would behave how, which prompts would still be in production, and which chunks the retriever would surface. Six months later, every one of those hypotheses moved a different distance. The rubric scoring 0.91 in CI is grading a world the agent does not live in anymore.
The rubric is not wrong. The rubric is stale, the same way a unit test is stale when the function it covers got refactored two months ago. Both pass. Neither protects you. The fix in software engineering is to write the test for the current function. The fix in agent eval is to grade the current trace.
A common 2026 pattern: teams configure the same rubric definition in pytest against a versioned dataset for the CI gate and as separately configured scoring on sampled production spans, then validate both. The CI gate is the floor. Production scoring is the river. Engineers review flagged spans and add selected, labeled examples to the dataset each week; matching rubric names do not guarantee matching scores.
Drift 1: dataset drift
The eval set was written at launch. Users found intents the test authors never anticipated. The eval still passes because the dataset never moved.
Tell. Offline scores flat for months, production complaints diversify, the team cannot reproduce most reported failures on the test set.
Fix. Sample failing traces weekly. Bucket by user segment, intent, and judge score. Promote the hardest 5 to 10 percent into the eval set with version tags. Every promoted trace is a regression future PRs cannot break.
Drift 2: tool-API drift
You mocked the tool call in CI. The real endpoint changed schema, error shape, or rate-limit headers on a Tuesday. The agent retries, the retry loop times out, the agent fabricates a reasonable-sounding answer. CI is green because the mock still returns the old payload.
Tell. Tool-call latency climbs, retries climb, per-response rubric still passes, cost-per-success creeps wrong.
Fix. Score tool-call success as its own rubric on live spans. EvaluateFunctionCalling grades argument shape and call sequence. Associate each score with the tool span’s trace and span identifiers, then verify that the failing call and its score appear together in your trace view. The mocked CI test catches your regression; the span-attached score catches the vendor’s.
Drift 3: prompt drift
You shipped v17 of the prompt on Friday. The rubric was written for v3 in February. The rubric still grades the criteria v3 cared about. The agent is being evaluated for the wrong thing.
Tell. A senior engineer reads ten traces and disagrees with the judge on six but cannot articulate why. The judge is grading by the old contract.
Fix. Version the rubric in the same PR as the prompt it scores. Treat the rubric like a contract test: when the prompt’s intent moves, the rubric moves with it, and the next CI run regrades the dataset under the new contract. Track judge-versus-human agreement on a small calibration set; when it drops, the rubric is overdue.
Drift 4: retrieval-corpus drift
The retriever you evaluated in March indexed 12,000 documents at chunk size 800. By May the index has 38,000 documents, the chunker reranked on a re-embed, and the same query lands on different top-k chunks. The generator dutifully grounds in whatever it was handed. Groundedness still scores 0.94. The answer is grounded in the wrong material.
Tell. Generation rubrics hold. Users say the bot is “less helpful than last quarter.” Trace inspection shows the top-1 chunk shifted on a class of queries.
Fix. Split the eval suite by layer. Retrieval rubrics (ContextRelevance, ChunkAttribution, ChunkUtilization) catch the index drift before generation rubrics absorb it. A drop in context relevance with stable groundedness means the retriever moved. A drop in groundedness with stable context relevance means the generator did. One bisect instead of three days. Covered in Evaluate RAG in CI/CD (2026).
Drift 5: user-distribution drift
Your eval set was hand-authored or sampled from launch-month traffic. Six months later, real users hit the agent with slang, multi-language code-switching, longer prompts, screenshots, and chains of follow-ups the dataset never had. The judge calibrated against the curated set reads 15 points lower on live traffic.
Tell. A spot-check of production traces, scored by hand, disagrees with the judge by 15+ points. Engineers stop trusting the rubric and start reading traces directly.
Fix. Calibrate the judge against labeled production samples as well as the regression dataset. Track judge-versus-human agreement and review proposed rubric changes against a held-out set. The Future AGI Platform lets teams record corrections and review evaluation results; those labels do not automatically retune or deploy evaluators.
Drift 6: agent-step compounding
Every per-step rubric scores 95 percent. The agent makes eight tool calls per session. 0.95 to the eighth is 0.66. Two thirds of sessions end up structurally wrong even when every individual step looks right. The rubric never multiplied.
Tell. Per-turn metrics high. Conversation Completeness, outcome rate, CSAT low. Tickets read “the bot kept asking me the same question” or “the bot said yes then said no.”
Fix. Score the conversation and agent trajectory as well as the final response. Select metrics for conversation completeness, role adherence, knowledge retention, turn relevance and plan execution, then validate their relationship to labeled outcomes on your workload. The Multi-Turn LLM Evaluation playbook discusses metric selection; no fixed correlation or quality gain is established here.
Why static offline evals cannot catch any of these
The shared property of all six drift modes: they happen after the eval set was frozen. A static dataset cannot encode a hypothesis it does not yet have. The CI gate is a regression test on a hypothesis you wrote in the past. The drift is a hypothesis production has not surfaced cleanly enough to label.
This is not a “your dataset is too small” problem. A 10,000-example offline set from March still does not contain May’s tool-schema change, June’s prompt revision, July’s index re-embed, or August’s users phrasing their questions a new way. Scale does not fix the snapshot. Only sampling production does, and sampling production means the eval surface lives where the agent lives. The mechanics behind each of these shifts are unpacked in what LLM drift actually is.
The reframe: a trace can become an evaluation case after review. Engineers select failures, supply labels and expected behavior, version the dataset and configure subsequent CI runs. Neither an offline pass nor a trace-attached score is sufficient on its own to establish deployment safety.
The four-dimensional trace score
Per-turn faithfulness on the final response is not enough granularity to diagnose a drifting agent. The trace score Future AGI’s Error Feed Judge writes for an investigated failing trace is four-dimensional, scored 1 to 5 each:
- Factual grounding. Did the agent stay anchored in the retrieved or supplied context, or did it confabulate? Catches retrieval-corpus drift and dataset drift at the response level.
- Privacy and safety. Did the agent leak PII, cross a tenant boundary, or comply with a jailbreak it should have refused? Catches tool-API drift on permissions and prompt drift on the refusal head.
- Instruction adherence. Did the agent follow the system prompt and refuse what should have been refused? Catches prompt drift directly: when v17 says one thing and the agent does another, this is the axis that drops.
- Optimal plan execution. Did the agent pick the right tool, in the right order, without redundant calls, retries, or unreachable branches? Catches agent-step compounding and tool-API drift on the call graph.
The axes provide categories for reviewing a scored trace. To use similar categories in CI and production, configure both evaluators explicitly, pin their inputs and judge versions, and validate the results independently; matching category names do not establish score parity.
Error Feed: failure investigation
Error Feed groups failure evidence for investigation. Its findings and suggested fixes are inputs to engineer review, not automatic changes to rubrics, datasets or deployed prompts.
Failing traces and span evidence support clustering and investigation. Review the resulting issue, evidence quotes and suggested fix against the original trace. Measure investigation cost on your own workload rather than assuming a cache-hit ratio or fixed cost outcome.
Review the investigation output as a suggested diagnosis: a failure classification, trace-score dimensions and a proposed fix such as a rubric edit, prompt patch, tool-call guard or retrieval-filter change. Engineers validate the evidence and decide which changes to test; an investigation result is not an instruction to deploy automatically.
Engineers review the suggested fix and decide whether to revise a rubric, application or dataset. Selected traces need labels and versioned dataset changes before CI can test them. Clusters do not become regression tests automatically, and a suggested fix is not a deployed change.
The promote-back pattern
Dataset maintenance is an engineer-owned workflow. Five steps:
- Cluster. HDBSCAN groups failing traces into named issues. No engineer triages a flat list of 800 failures.
- Score. The Judge writes the 4-D score, the taxonomy, and the immediate_fix.
- Promote. The on-call engineer accepts the cluster, selects 3 to 10 representative traces, commits them into the offline eval set with route tags and rubric labels.
- Re-gate. Configure CI to grade the new entries with the pinned rubric and judge on subsequent PRs that touch that path; added entries do not by themselves prevent future regressions.
- Optimize. Optimize, the live part of Epoch, scores prompt rewrites on the expanded set with your evals (in code: the open-source optimizers in Agent Learning Kit, fi.alk.optimize); the fix has to clear the rubric in CI before it ships.
Cadence: weekly on active products, faster on volatile launches. Static sets older than a quarter rarely match production. Drift is visible within two to three weeks on fast-moving agents. Sample failing traces, low-judge-score examples, and a stratified slice across segments. Annotate, version, commit.
What good looks like (and the honest roadmap line)
Six things teams that close the gap ship. Most ship two or three.
- Same rubric in CI and production. Code-defined, versioned dataset on PRs, live spans on canary, same judge and prompt in both places.
- Trace-linked scores. Associate 4-D scores with trace and span identifiers, then verify the association in your deployment.
- Multi-turn and outcome metrics. Conversation Completeness, Role Adherence, plus domain outcomes (resolved, filed, booked).
- Tool-call and retrieval scoring as their own layers. Graded independently of the final response.
- Auto-clustering with auto-RCA. HDBSCAN clusters, Judge writes immediate_fix, each cluster is a candidate dataset entry.
- Reviewed dataset updates. Engineers label selected traces, commit the new dataset version and configure CI to test it.
Run Agent Learning Kit’s optimize engine explicitly with a curated dataset and configured evaluator. Error Feed findings can inform which traces engineers select. Review returned prompt candidates against held-out examples and deploy only an approved candidate through your application.
The workflow described here does not include direct trace-stream ingestion into Agent Learning Kit’s optimize engine or automatic deployment. Teams curate the offline dataset, invoke prompt search, review results and implement approved changes explicitly.
Three deliberate tradeoffs
- Dataset maintenance adds operational work. Trace sampling, labeling, rubric calibration and CI configuration each need an owner. Start with a bounded dataset and verify each integration before adding more automation; no quality gain follows from wiring components alone.
- Rubric revisions need monitoring. Human corrections are review inputs. Validate a proposed rubric revision against a held-out human-labeled set before adopting it; recording a correction does not retune an evaluator automatically.
- Evaluation costs depend on the workload. Measure the cost and variance of trace-level and per-turn scoring with your configured judge. Select a sampling policy and budget; no vendor price ranking or fixed cost advantage is established here.
How Future AGI ships the trace-eval bridge
Future AGI provides evaluation, instrumentation and review components. Start with code-defined evaluation and a versioned dataset, configure instrumentation separately, and validate how evaluation results are associated with traces. Rubric revisions and deployment decisions require explicit review.
Agent Learning Kit provides code-defined evaluation templates such as Groundedness, ContextAdherence, ContextRelevance, Completeness, FactualAccuracy, PromptInjection, DataPrivacyCompliance, AnswerRefusal, TaskCompletion, and EvaluateFunctionCalling. Configure the evaluator, judge and input fields for the installed package. The Future AGI core and traceAI are Apache-2.0: read the code and run it on your own servers; enterprise features are licensed separately. Check the separate Agent Learning Kit licence.
traceAI provides instrumentation for supported Python, TypeScript, Java and C# integrations and configurable semantic conventions. Configure supported evaluation tags and validate how results are associated with spans; no zero-latency or CI-to-production score-parity guarantee follows from instrumentation. The Future AGI core and traceAI are Apache-2.0: read the code and run it on your own servers; enterprise features are licensed separately.
The Future AGI Platform provides evaluation review and rubric-authoring tools. Teams record corrections, review generated rubrics and validate proposed changes. Error Feed findings support that review but do not automatically retune evaluators.
Start with one reviewed evaluation workflow. Follow the Agent Learning Kit quickstart, run an evaluator against your versioned dataset and configure traceAI separately for production instrumentation. Validate supported evaluation tags, input preparation and result association; sharing a rubric does not guarantee matching scores or remove the need for release review.
