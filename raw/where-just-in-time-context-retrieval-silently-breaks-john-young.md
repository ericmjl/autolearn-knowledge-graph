---
type: "raw-source"
title: "Where Just-in-Time Context Retrieval Silently Breaks — John Young"
url: "https://jyoung.dev/blog/jit-context-retrieval-failure/"
url_aliases: []
url_sha256: "59fb4a1e8597e165"
fetched_at: "2026-12-12T09:04:46Z"
fetch_status: "ok"
added: "2026-12-12T09:04:46Z"
---

# Where Just-in-Time Context Retrieval Silently Breaks — John Young

- What this is: Web page from John Young, by John Young, dated 2026-06-22.
- Topics it supports: [[Retrieval]]
- Why you kept it: How tool-retrieval silently breaks: rare tools deferred, empty results, loops
- Link: <https://jyoung.dev/blog/jit-context-retrieval-failure/>

---

Agent Runtime
Where Just-in-Time Context Retrieval Silently Breaks
JIT context retrieval reads like a solved problem in every post that sells it — until a reference resolves to nothing on a token that refreshed an hour ago. The agent, instead of erroring, confidently fabricates the payload it was supposed to fetch. The pattern is real and the pattern is good; what the evangelism drops is the honest column of the ledger — the failures runtime retrieval introduces, each of which fails silently by default.
Price In The Two Costs JIT Evangelism Drops: It’s Slower, And It’s Only As Good As Your Tooling
Before you adopt just-in-time context, write down the two costs its advocates bury: the pattern is slower than pre-loading, and it is only as good as the tooling underneath it. Anthropic — whose engineering team is the reason most teams reach for JIT in the first place — states both plainly.
“Of course, there’s a trade-off: runtime exploration is slower than retrieving pre-computed data. Not only that, but opinionated and thoughtful engineering is required to ensure that an LLM has the right tools and heuristics for effectively navigating its information landscape.”
This is the tradeoff row that seeds the whole post. JIT keeps the context window nearly empty of payloads and full of pointers — file paths, stored queries, ticket IDs — that the agent resolves at runtime (Anthropic: Effective context engineering for AI agents1). That is the same pointers-over-pre-loading discipline that makes a good agent task spec work in the first place: hand the agent enough references to pull context just-in-time rather than dumping everything up front (as in the anatomy of a perfect AI agent task). The win is real — a preloaded copy is a snapshot that ages, while a reference resolves to the current state of the file at the moment of use (TrueFoundry: JIT Context2).
But every one of those runtime resolutions is a new place the loop can break, and the default behavior of a broken resolution is not an error — it is a fabrication. So the ledger has two columns: what breaks, and what the agent does instead of erroring. The rest of this post fills it in, one row per failure mode.
The framing is therefore: JIT does not make retrieval free. It makes retrieval late, and late retrieval fails silently unless you engineer the failure to be loud.
Make Every Unresolvable Reference Fail Loud — An Honest Error, Never A Fabricated Payload
A pointer that resolves to nothing is the canonical JIT failure, and left alone it is the worst kind: the model does not see the miss, so it invents the payload. TrueFoundry names the discipline directly — this is the honest column of the ledger.
“an unresolvable reference must surface as an honest error, not a hallucinated payload”
The move is a resolution contract at the boundary. When a pointer resolves, check the outcome before the result re-enters context, and route each outcome to a loud, loop-visible signal:
- When a reference resolves to null or 404 → raise a hard error the loop can catch, not an empty string the model treats as an answer.
- When a token-scoped fetch returns 401/403 → surface auth failure as its own error class, because a token that refreshed an hour ago is exactly the reference that silently rots (Perrone: Why AI Agents Keep Failing in Production3).
- When the resolver times out → return an explicit timeout signal, not a partial payload the model completes on its own.
The reason this matters is mechanical, not stylistic. A dead reference that returns an empty string looks, to the model, like a fetch that succeeded and found nothing worth quoting — so it fills the gap from parametric memory and the answer reads confident. Auth rot is the sharpest version: an agent that worked at 10am is broken by 2pm because a token refreshed, and the automated renewal fails silently (Perrone: Why AI Agents Keep Failing in Production3). Nothing in the loop sees the break unless the resolver is engineered to raise one.
The first ledger row, then, is the hook made concrete:
Treat The Tool Description As The Decision Surface, Not Documentation — Audit It Like Production Code
The reference resolved and raised nothing — good. The next silent failure is upstream of that: the agent picked the wrong tool to resolve with, because the one-line description it read was broken. Tool descriptions are not prose for humans skimming a README; they are the input the model routes on.
“Tool descriptions are not documentation. They are the LLM’s primary decision surface.”
Audit descriptions the way you review production code, because the wrong one routes silently. Here is the same tool, both ways:
Bad: search_records — “Searches records in the database.”
Good: search_customer_records — “Full-text search over the customer table by name, email, or account ID. Returns up to 25 matches. Does NOT cover orders or support tickets — use search_orders / search_tickets for those.”
The bad stub is not a documentation smell; it is a routing hazard. When two tools have overlapping one-liners, the model picks one and never reports the ambiguity — the most common failures are wrong tool selection and incorrect parameters, especially when tools have similar names (Anthropic: Advanced tool use5). The scale of the problem is measured: a 2025 study of MCP tool descriptions found 97.1% contain at least one quality issue and more than half (56%) have unclear purpose statements, while augmented descriptions improved task success by 5.85 percentage points (arXiv:2602.14878, reported in Guy / AWS Heroes: MCP Tool Design4). Tool invocation, not model reasoning, is the reliability bottleneck: procedural reliability, particularly tool initialization failures, is the primary bottleneck for smaller models (Huang et al.: When Agents Fail to Act6).
This adds the second ledger row — the description-quality dependency from the tradeoff, now concrete:
Cut The Catalog, Don’t Just Document It
Auditing each description is necessary but not sufficient — the catalog itself is a cost paid on every step. A bad description hides a good payload; a bloated catalog degrades every selection at once, because tool-selection accuracy climbs as the set shrinks. Defer or search tools instead of loading all of them upfront:
# Bad: every tool definition loaded upfront, re-sent every loop step.
tools = load_all_tools()          # 58 defs, ~55K tokens before message 1
# Good: expose a search tool; defer the long tail until it's needed.
tools = [tool_search_tool] + [
    t for t in load_all_tools() if t.defer_loading is False
]
The upfront-load number is Anthropic’s own: that’s 58 tools consuming approximately 55K tokens before the conversation even starts, and at Anthropic they’ve seen tool definitions consume 134K tokens before optimization (Anthropic: Advanced tool use5). Deferring the long tail is not just a token saving — the Speakeasy team’s controlled experiment found that at 107 tools both large and small models failed completely, while at 10 tools performance was perfect (reported in Guy / AWS Heroes: MCP Tool Design4). The catalog is context burn with a selection-accuracy penalty stacked on top.
Give Retrieval A Way To Report “Nothing Found” — Semantic Search Never Will On Its Own
Now assume the right tool was selected and the reference resolved. There is still a silent failure hiding inside the retrieval itself: embedding search always returns something, and “something” is what the model fabricates from. A vector search over an answer that does not exist in your corpus does not come back empty — it comes back with the nearest semantic neighbor, ranked and confident.
The fix is to make absence legible. Add a retrieval path that can report no supporting evidence rather than always returning a ranked list — logical or lexical constraints do this where pure embeddings cannot:
- When embedding search returns results but none satisfy an explicit lexical constraint → treat the constraint failure as a “not found” signal, not as license to return the closest semantic match as fact.
- When the top result’s score sits below an evidence threshold → abstain and mark the passage unsupported rather than passing it downstream as a citation.
- When repeated queries keep returning semantically-related-but-off-topic passages → read that as the corpus lacking the answer, which is the legible signal embeddings alone never give you.
The mechanism is measured. Anchoring retrieval in logical queries makes failed searches legible, and legibility is what suppresses the fabrication:
“Repeated failures under explicit lexical constraints provide a clearer signal that required evidence may be absent, whereas Agentic Hybrid may still return semantically related but unsupported passages.”
The effect size is the point: on answer-unavailable questions, the refusal rate rose from 0.767 to 0.828 while the hallucination rate fell from 0.128 to 0.083 (Zeng et al.: Rethinking Agentic RAG7). Bad retrieval is not a hallucination in the usual sense — the retrieval worked perfectly, it just retrieved garbage, and there is no mechanism to flag that the result was low-confidence unless you build one (Perrone: Why AI Agents Keep Failing in Production3).
Third ledger row:
Cap The Retrieval Loop And Abstain — With No Stop Rule, “Get More” Becomes A Budget Fire
The prior three failures are about what a single resolution returns. This one is about the loop around them: an agent that can retrieve will, by default, keep retrieving, because a locally-optimizing loop with no stopping rule always answers “do I have enough?” with “get more.”
“At each step, it asks, ‘Do I have enough?’ and when the answer is uncertain, it defaults to ‘get more’. Without hard stopping rules, the default spirals.”
Engineer the stop rule explicitly. The loop does not need to be smart about when to quit — it needs a hard cap and an honest exit:
- Set a hard cap on retrieval cycles — cap at three passes, not “until confident.”
- Count a pass as failed when it adds no new supporting evidence, not merely when it errors.
- At the cap, return a best-effort answer with a confidence disclaimer — abstain from certainty rather than spending another cycle.
- Deduplicate results across passes so the loop can’t mistake the same low-value chunk for progress.
The mitigation is not novel; the discipline is: three cap retrieval cycles, and after three failed passes return a best-effort answer with a confidence disclaimer (Ibrahim / Towards Data Science: Agentic RAG Failure Modes8). The failure mode without it is not theoretical — one team documented agents making 200 LLM calls in 10 minutes, burning $50–$200 before anyone noticed, and another saw costs spike 1,700% during a provider outage as retry logic spiralled out of control (Ibrahim / Towards Data Science: Agentic RAG Failure Modes8). A retrieval loop without a cap is a budget fire with no smoke alarm.
Fourth ledger row:
Design The Fallback Once: Cap, Check For Evidence, Abstain Honestly, And Never Dump The Raw Payload Back
Four failures, one fix. Rather than bolting a different guard onto each break, build a single fallback path that every resolution funnels through. Get its last step right — the naive fallback poisons the context it was meant to protect. Run these four in order:
- Cap the loop. Apply the hard retrieval-cycle cap from the section above before anything else — the fallback runs because a resolution failed, and an uncapped fallback is just the thrash again.
- Check whether real evidence came back. Distinguish “resolved with supporting evidence” from “resolved with a semantically-related but unsupported passage” — the legibility signal is what tells the two apart.
- Prefer honest abstention. If no real evidence is present, surface an honest error or a disclaimed best-effort answer — never a confident fabrication. This is the honest column, applied.
- Refuse to re-inject the raw resolved payload. When a resolution comes back low-confidence, do not dump the raw blob back into context “just in case.”
That last step is where most fallbacks quietly fail. The instinct is to hand the model everything retrieved and let it sort out relevance — but re-injecting a low-value payload rots the very window JIT kept clean. The degradation is measured across 18 models: performance degrades as input length increases, often in surprising and non-uniform ways, and even a single distractor reduces performance relative to the baseline (Chroma: Context Rot — Hong et al., 20259). One irrelevant payload is enough to move the curve — the same context-rot slope that makes task sizing a context problem rather than a lines-of-code problem (as in how to size tasks for AI coding agents). Dumping the raw payload back trades a loud miss for a quiet degradation, which is the worse trade.
The ledger’s second column, rewritten — every “what the agent does instead” turned into “what a hardened agent does”:
The Completed Ledger: Run This Table Before You Ship A JIT Agent
Before you ship a JIT agent, walk the completed ledger row by row — for each break, confirm the agent surfaces an honest error instead of a confident fabrication. Each row maps to one section above; if any row’s fix is unimplemented, that failure is silent in production.
That walk is packaged as an audit-jit-retrieval skill10 — it runs this ledger against your repo row by row and includes a standalone tool-catalog audit script for the description-routing row, no Claude required.
The through-line across all five: JIT does not make retrieval free — it makes retrieval late, and late retrieval fails silently unless you engineer the failure to be loud. The evangelism ships the first column. The honest column is the deliverable. If shipping the fallback for a production JIT agent is the wedge between a demo and a system you can trust, that is the work I do — let’s talk.
Sources
- Anthropic: Effective context engineering for AI agentsanthropic.com/engineering/effective-context-engineering-for-ai-agents
- TrueFoundry: JIT Context — Why the Best Agents Load Late and Load Littletruefoundry.com/pt/blog/jit-context-just-in-time-context-agents
- Perrone: Why AI Agents Keep Failing in Productionmedium.com/data-science-collective/why-ai-agents-keep-failing-in-production-cdd335b22219
- Guy / AWS Heroes: MCP Tool Design — Why Your AI Agent Is Failing (And How to Fix It)dev.to/aws-heroes/mcp-tool-design-why-your-ai-agent-is-failing-and-how-to-fix-it-40fc
- Anthropic: Introducing advanced tool use on the Claude Developer Platformanthropic.com/engineering/advanced-tool-use
- Huang et al.: When Agents Fail to Act — A Diagnostic Framework for Tool Invocation Reliabilityarxiv.org/abs/2601.16280
- Zeng et al.: Rethinking Agentic RAG — Toward LLM-Driven Logical Retrieval Beyond Embeddingsarxiv.org/html/2605.27123
- Ibrahim / Towards Data Science: Agentic RAG Failure Modestowardsdatascience.com/agentic-rag-failure-modes-retrieval-thrash-tool-storms-and-context-bloat-and-how-to-spot-them-early
- Chroma: Context Rot — Hong, Troynikov, Huber, 2025trychroma.com/research/context-rot
- agent-engineering-toolkit: audit-jit-retrievalgithub.com/johnayoung/agent-engineering-toolkit
