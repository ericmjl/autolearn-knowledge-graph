---
type: "raw-source"
title: "AI Engineering Evals: Regression Gates in CI"
url: "https://www.kunalganglani.com/blog/ai-engineering-evals-gates"
url_aliases: []
url_sha256: "23fc1e5cb00d8baa"
fetched_at: "2026-12-13T20:02:02Z"
fetch_status: "ok"
added: "2026-12-13T20:02:02Z"
---

# AI Engineering Evals: Regression Gates in CI

- What this is: Web page from Kunal Ganglani, by Kunal Ganglani, dated 2026-08-10.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How should a CI pipeline automate refreshing and monitoring golden/shadow eval sets so they stay representative without becoming a release gate?
- Link: <https://www.kunalganglani.com/blog/ai-engineering-evals-gates>

---

AI Engineering Evals: Regression Gates for Prompts and RAG
Stop letting prompt tweaks and model upgrades silently break production. Here’s a CI-style regression gate system for prompts, tool calling, and RAG with golden sets, schemas, shadow evals, and failure budgets.
AI engineering evals with regression gates are the unsexy discipline that keeps LLM apps from randomly breaking when you change a prompt, add a tool, refresh a RAG index, or your provider silently upgrades a model. Backend teams have lived in a world of CI gates for a decade. LLM teams are still shipping vibes.
Key takeaways
- Regression testing for LLM prompts works when you treat prompts as versioned artifacts and gate changes on a golden set, not on a single “looks good” manual check.
- Tool calling needs contract tests: JSON Schema, versioned outputs, and recorded “golden tool traces” so CI can be deterministic.
- RAG evaluation is two systems: retrieval and generation. If you don’t score retrieval, you’ll keep blaming the model for your index.
- Shadow evals (dual-run/tee traffic) are the fastest way to catch “model upgrades broke prod” without betting the business on a big-bang rollout.
- Failure budgets make product and engineering agree on what “good enough” means. Without them, every regression is an argument.
If your LLM app can’t fail a build, it will eventually fail your customers.
The regression gate mindset: treat prompts, tools, and RAG like APIs
Most teams talk about “LLM evals” like it’s a research problem. In practice it’s an engineering problem: preventing unintended behavior changes.
A regression gate is just a pass/fail checkpoint in CI that blocks a release when quality drops beyond an agreed threshold. The mental model that finally clicked for me is: prompts, tool outputs, and retrieval results are all de facto public APIs.
When you ship a prompt change, you changed an API. When you add a tool or alter its schema, you changed an API. When you re-embed documents, change chunking, swap your vector database, or adjust re-ranking, you changed an API.
The reason this is hard is stochastic outputs. But “stochastic” does not mean “untestable”. It means your gates need:
- fixed datasets (golden sets)
- versioned artifacts (prompt templates, tool schemas, retrieval configs)
- evaluation harnesses (replay + judges)
- release criteria (failure budgets)
This isn’t theoretical. I’ve built multi-stage RAG pipelines that handle millions of queries daily with sub-second responses and a measured 400% product engagement lift (Walmart conversational commerce chatbot at Firework/Zealsight). At that scale, you learn quickly that the biggest outages aren’t “the model got worse”. They’re “we changed something small and didn’t have a gate.”
If you want a deeper foundation on how I think about “shipping” LLM systems, start with AI in production and my broader take on production AI tradeoffs.
Regression testing for LLM prompts (without pretending outputs are deterministic)
Prompt regressions usually come from three sources:
- instruction drift (you changed tone/format rules and broke downstream parsing)
- policy drift (refusals, safety, compliance wording)
- task drift (the model stops doing the core job as reliably)
How do you do regression testing for LLM prompts?
I use a boring pattern that works:
- Curate a golden set of inputs.
- Store a “golden” expected behavior in a format you can score.
- Run a fixed evaluation harness in CI on every prompt change.
- Fail the build when quality drops beyond your failure budget.
The trick is step 2. For prompts, your “expected output” is rarely a single exact string. It’s usually:
- a required structure (headings, JSON fields, bullet count)
- must-include / must-not-include constraints
- rubric scoring (0–5) from a judge model
If you’re building AI agents, prompts are often only one piece of the loop. Still, prompt behavior is the cheapest thing to gate early.
What’s the difference between unit tests and LLM evals?
Unit tests are deterministic and local. LLM evals are probabilistic and behavioral.
A unit test asks: “Does this function return X for input Y?” An LLM eval asks: “Does the system reliably produce outputs with properties P, under distribution D, within budget B?”
That’s why you need artifacts and slices. “It worked once in the playground” is not a test.
Practical prompt gates I’ve seen work
- Format gate: 99%+ of outputs must parse into the target schema (or match a regex). For structured generation, this is where newer APIs help. More on that in the tool section.
- Refusal gate: refusal rate must stay within a narrow band. For example, if your baseline refusal rate is 1.5%, you may set a budget of +0.5% absolute.
- Content safety gate: a red-team slice must remain “clean” (0 critical failures). Tie this to your AI security posture.
- Latency/cost gate: if prompt expansion increases average tokens by 20%, it’s a regression even if quality goes up.
This overlaps heavily with my other work on evaluation harnesses. If you’re already thinking in replay/CI terms, read Agent Evaluation Harness and AI agent evaluation.
Golden datasets: what they are, and how to curate them without fooling yourself
What is a golden dataset for LLM evaluation?
A golden dataset is a versioned set of real (or representative) inputs paired with expected behaviors and labels, used to detect regressions across prompt/model/tool/RAG changes.
The biggest mistake is making your golden set “pretty”. Pretty sets don’t catch production failures.
Here’s the curation approach that’s saved me the most pain:
- Start with production logs. If you don’t have them, you don’t have a product. Instrument your system (see AI agent observability logging schema).
- Stratify. Break inputs into slices: common, long-tail, high-value customers, risky intents, edge cases.
- Add adversarial slices. Include attempts at prompt injection and tool abuse. This isn’t optional if you ship tool use.
- Label minimally, score intelligently. Labels are expensive. Use rubric + judge where you can. Use exact labels where you must.
- Version everything. Dataset v1, v2, etc. You want to compare gates across time.
If you’re exposing tools to agents via MCP, the “tool abuse” slice should include auth and permission boundaries, not just prompt-injection tricks. I wrote How to Secure MCP Servers: Auth + AuthZ [2026 Tutorial] to outline a gateway-grade setup for authenticated discovery, tool-scoped permissions, audit logs, and rate limits.
If tool abuse is on your radar, governance is usually what makes or breaks production tool-use. I wrote How to Ship OpenAI Agents API Guardrails in 1 Day [2026] with a concrete setup for allowlists, layered rate limits, and audit logs that hold up during incidents.
Concrete numbers: for most teams, you can get meaningful signal with 200–500 examples per major capability. For a core business workflow, I like 1,000+ with slices. Below 100, you’re basically doing vibes.
For a site-level anchor: the keyword neighborhood for this topic already has traction on this blog. Based on a Google Search Console neighborhood estimate I maintain internally (via score_keyword_winnability()), this topic cluster shows ~678 related impressions and an estimated ~3,100 searches/month across 143 related queries. That’s exactly why I’m writing this as a concrete playbook instead of another “evals are important” essay.
Pass/fail thresholds when outputs are stochastic (failure budgets beat arguments)
How do you set pass/fail thresholds when outputs are stochastic?
Stop trying to pick a single perfect metric. Use failure budgets.
A failure budget is an agreed allowance for regressions on a slice, similar to an SLO error budget in SRE. It forces tradeoffs into the open.
Examples I’ve used with product teams:
- “On the checkout-support slice (n=250), we allow at most 2% absolute drop in task success.”
- “On the compliance slice (n=120), we allow 0 critical failures, even if overall score improves.”
- “On the long-tail slice (n=400), we allow a 5% drop if latency improves by 15%.”
The important part is that product signs this. Otherwise you’re stuck in endless debates about whether a regression “matters”.
A release criteria template that product teams can actually agree on
I keep it short:
- Primary metric: task success or rubric score (by slice)
- Hard blockers: critical policy/security failures, schema parse failures
- Budgets: max regression allowed per slice
- Cost/latency: token delta and p95 latency delta
- Rollback triggers: what will make us revert in production
If you’re already tracking LLM cost or trying to reduce it, tie gates to cost regression. In creative-generation systems I shipped (Firework’s AI short-video generation platform), the bill was dominated by retries and regeneration, not first-pass tokens. Gates that ignore retries miss the real cost.
A lot of the same “regression gate” mindset applies outside of LLMs too, especially for dependency drift in CI. If you’re using Bun, Bun lockfile bun.lockb format: Threat model + CI checks [2026] breaks down what guarantees bun.lockb does (and doesn’t) give you and the specific checks worth enforcing in your pipeline.
Tool calling contract testing: JSON Schema, versioning, and golden tool traces
Tool calling is where most “LLM testing” advice falls apart. Because tools turn your app into a distributed system with an LLM as the orchestrator.
How do you test tool-calling / function-calling outputs?
Treat tool calls like you’d treat an external API client:
- validate request shape
- validate response shape
- record and replay known-good traces
- test backward compatibility
In practice, I like three layers:
- Schema gate (hard): tool call arguments must validate against JSON Schema. If your model supports constrained outputs, turn it on.
- Trace gate (deterministic): replay recorded tool sequences against a mock tool server.
- Behavior gate (soft): score whether the tool was called when it should have been called.
Tool calling contract testing with JSON Schema (and why versioning matters)
A schema without versioning is a trap.
You need:
- tool_name
- schema_version
- explicit optional vs required fields
- backward-compatible evolution rules
Rules of thumb I enforce:
- You can add optional fields in v1 without breaking.
- You cannot change field meaning without bumping version.
- You cannot remove fields without a deprecation window.
This is the same discipline you already use in microservices. The only difference is the “client” is an LLM that will happily hallucinate fields unless you constrain it.
Golden tool traces: the missing artifact
The artifact most teams don’t have is a golden trace:
- prompt + system instructions
- tool schemas
- the exact tool calls emitted (arguments)
- the tool responses (or mocks)
- final user-visible output
Store this as JSON. Version it. When a provider upgrades a model and tool-call formatting shifts, your CI should catch it.
If you’re building agentic systems, also read agent orchestration patterns and agent framework tradeoffs. Tool use is where frameworks earn their keep.
RAG evaluation beyond “answer correctness”: retrieval, faithfulness, and context metrics
Retrieval-Augmented Generation (RAG) is the fastest way to ship knowledge updates, and also the fastest way to ship silent regressions.
How do you evaluate RAG systems reliably?
You evaluate two things:
- Retrieval quality: did we fetch the right context?
- Generation quality: did the model use the context faithfully?
In the Walmart chatbot work, the pattern was blunt: retrieval quality dominated answer quality at scale. Model swaps moved the needle less than fixing chunking, metadata, and ranking.
Metrics that actually matter for RAG gates
You don’t need 30 metrics. You need a few that map to failure modes.
- Context precision: what fraction of retrieved chunks are actually relevant?
- Context recall: did we retrieve the necessary chunk at all?
- Answer faithfulness: are claims grounded in the provided context?
- Citation coverage: if you require citations, what % of answers include them?
- Latency: retrieval adds time. Track p95 end-to-end.
Concrete guidance: for a production RAG system, I like a gate where context recall on key slices stays above 90%. If recall drops to 80%, you’ll feel it in support tickets.
If you want to go deeper on the security side of RAG, see RAG failure patterns and my playbook to prevent sensitive data leakage in RAG.
Running evals in CI/CD without spending a fortune (or waiting 40 minutes)
How do you run LLM evals in CI/CD pipelines?
Make CI evals fast and cheap by design:
- Small, high-signal golden set: 200–500 examples for PR gates.
- Bigger nightly suite: 2,000–10,000 examples with slice reports.
- Model routing: use cheaper judge models for coarse scoring, escalate only on borderline cases.
- Caching: cache tool mocks, retrieval results, and judge outputs when inputs are identical.
- Time limits: treat slow evals as failing infrastructure.
A pattern I like:
- PR gate must finish in <10 minutes.
- Nightly suite can take 1–2 hours.
- Shadow evals run continuously but sampled.
If your team is already strong at CI/CD, borrow the discipline from non-LLM pipelines. I’ve seen the same cultural trick work repeatedly: once a gate can fail a build, engineers suddenly treat quality as “real.”
For the infra-minded, my posts on CI/CD and Kubernetes choices show the same principle: pick the simplest thing that keeps you shipping safely.
Shadow evals in production: dual-run, traffic tee, and slice analysis
What are shadow evals and how do you implement them?
Shadow evals are when you run a candidate model/prompt/RAG config in parallel with production, on the same inputs, without affecting the user-visible output. Then you compare.
Implementation blueprint:
- Tee traffic: copy a sample of requests to the shadow pipeline.
- Redact: strip PII and secrets before storing for eval. This should reuse your logging redaction rules (see OpenTelemetry instrumentation for AI agents).
- Replay deterministically: freeze tool responses where possible.
- Judge offline: score deltas by slice, not just globally.
- Alert on drift: if a slice crosses the failure budget, block rollout.
Sampling numbers that are realistic:
- Start with 0.5%–2% of traffic.
- For high-risk flows, go up to 5%.
- For expensive agentic flows, sample by customer tier or intent.
Shadow evals are also where you catch provider/model drift that you didn’t initiate. This is the real fix for “model upgrades broke prod.”
Rollback and kill switches: what you do when gates fail after deploy
Gates reduce risk. They don’t eliminate it.
You need a plan for when production still drifts:
- Kill switch: ability to disable tool use or fall back to a simpler path.
- Model pinning: pin model versions where your provider supports it.
- Config rollback: prompt and retrieval configs must be deployable artifacts with version history.
- Graceful degradation: return “I’m not confident” instead of hallucinating.
I’m opinionated here: if you can’t roll back a prompt or retrieval config in under 5 minutes, you’re not operating a production system. You’re doing experiments on customers.
This is also where AI security intersects. A kill switch isn’t just for quality regressions. It’s for incidents.
Drift monitoring and refreshing golden sets (without turning evals into a second product)
How do you monitor for drift and refresh golden sets?
Golden sets rot. User behavior changes, catalog/content changes, new intents appear.
A simple governance loop:
- Weekly: add top new failure cases (from logs) to an “incoming” bucket.
- Monthly: promote a subset to the golden set after labeling.
- Quarterly: re-balance slices and retire dead cases.
Drift signals to watch:
- spike in fallback/deflection rate
- increase in tool error rate
- increase in “no relevant context” retrieval outcomes
- distribution shift in input lengths or languages
If you want to connect this to the broader agent world: drift is amplified in agentic AI systems because the model’s actions change the environment (tools, memory, retries). That’s why your eval harness must capture traces, not just final answers.
Regression gates for LLM apps in CI (7 steps)
Here’s the playbook I’d implement on any serious LLM team:
- Define artifacts: prompt templates, tool schemas, retrieval configs, dataset versions.
- Build a golden set: stratified + adversarial slices, versioned.
- Add hard gates: schema parse rate, critical safety failures, tool contract validation.
- Add soft gates: rubric score deltas, task success deltas, refusal deltas.
- Set failure budgets: per slice, signed off by product.
- Run CI + nightly: small PR suite, bigger nightly suite with reports.
- Run shadow evals: tee traffic, slice analysis, rollback triggers.
And yes: this is more work than tweaking prompts in a notebook. It’s also how you stop waking up to “something changed and we don’t know what.”
Comparison table: gates by layer (prompts vs tools vs RAG)
Will contract testing become standard for LLM apps?
Newer APIs pushing structured outputs and stronger tool calling are going to make “contract testing for LLM apps” normal. Not optional. Normal.
My prediction: within 12 months, teams that still treat prompts as ad-hoc strings will look as outdated as teams shipping backend changes without CI. The winners won’t have the fanciest model. They’ll have the tightest regression gates.
If you’re building LLM features today, pick one gate to ship this week. A tiny golden set and a schema check is enough to start. Then keep going until your app can fail a build before it fails a customer.
Photo by Kit (formerly ConvertKit) on Unsplash.
Kunal Ganglani (2026, August 10). AI Engineering Evals: Regression Gates for Prompts and RAG. Kunal Ganglani. Retrieved December 12, 2026, from https://www.kunalganglani.com/blog/ai-engineering-evals-gates
Frequently Asked Questions
How do you do regression testing for LLM prompts?
Treat prompts as versioned artifacts and run them against a golden set of inputs on every change. Score outputs using structure checks (like schema/regex), must-include constraints, and a rubric judge for quality. Fail the build when the results exceed an agreed regression threshold by slice (not just overall).
What is a golden dataset for LLM evaluation?
A golden dataset is a versioned set of representative inputs paired with labels or expected behaviors, used to detect regressions across model, prompt, tool, or RAG changes. The best golden sets come from production logs and are stratified into slices like common queries, long-tail edge cases, and high-risk intents. They also include adversarial cases such as prompt injection attempts.
How do you evaluate RAG systems reliably?
Evaluate retrieval and generation separately. For retrieval, measure whether the correct context was fetched (context recall) and how much irrelevant context you brought along (context precision). For generation, score whether the answer is faithful to the retrieved context and whether it cites or grounds claims when required.
What metrics should you use for LLM evaluations?
Use a small set of metrics tied to real failure modes: schema parse rate, task success or rubric score by slice, refusal rate, and for RAG, context recall and faithfulness. Also track cost and latency deltas, because a “quality improvement” that doubles tokens can still be a regression. Avoid single global averages that hide segment failures.
How do you run LLM evals in CI/CD pipelines?
Keep PR gates small and high-signal (a few hundred examples) so they finish quickly, and run larger suites nightly. Cache deterministic parts like tool mocks and retrieval results, and use cheaper judge models for coarse scoring. Enforce time limits so evals don’t become a 40-minute tax on every commit.
How do you test tool-calling / function-calling outputs?
Use contract testing: validate tool call arguments against JSON Schema and version the schema so changes are explicit. Record golden tool traces (prompt, tool calls, tool responses, and final output) and replay them in CI against a mock tool server for deterministic testing. Add a softer gate that checks whether the system chose the right tool in the first place.
