---
type: "raw-source"
title: "Context Window Economics and Budgeting | EngineersOfAI - Technical Education for AI Engineers"
url: "https://engineersofai.com/docs/agentic-ai/context-engineering/context-window-economics-and-budgeting"
url_aliases: []
url_sha256: "51ce564db19b37b0"
fetched_at: "2026-12-23T15:02:09Z"
fetch_status: "ok"
added: "2026-12-23T15:02:09Z"
---

# Context Window Economics and Budgeting | EngineersOfAI - Technical Education for AI Engineers

- What this is: Web page from Engineers of AI, dated 2026-01-12.
- Topics it supports: [[Agent economics]]
- Why you kept it: When sub-agents share one per-task budget ceiling, does it hold or does cost leak?
- Link: <https://engineersofai.com/docs/agentic-ai/context-engineering/context-window-economics-and-budgeting>

---

Context Window Economics and Budgeting
The Pager That Wouldn't Stop Buzzing
It's 2 AM and Priya Raman is staring at a cost dashboard that makes no sense. Her team shipped an on-call triage agent three weeks ago - it watches incoming PagerDuty alerts, pulls logs, checks recent deploys, and drafts a root-cause summary before a human even opens their laptop. In week one it cost about \(40 a day and felt like magic. By week three it's costing\)340 a day, latency per turn has crept from 2 seconds to 11, and twice this week the agent has confidently blamed the wrong service for an outage that had nothing to do with it.
Nothing in the code changed. What changed is that the agent's conversations got longer. Early incidents resolved in 4 or 5 tool calls - check logs, check deploys, done. Now a gnarly incident runs 60 or 70 turns before resolution, and every single one of those turns re-sends the entire conversation history back to the model, because that's how the Messages API works: it's stateless, and you resend everything every time. The system prompt, the 40 tool definitions, and the growing pile of log dumps from turn 3 are being shipped to the model on turn 70, at full price, every single time.
Priya's first instinct is to blame the model - maybe it's gotten "dumber" as the incident dragged on. But when she pulls the usage field off a handful of recent API responses, the real story shows up in three numbers: input_tokens, cache_creation_input_tokens, and cache_read_input_tokens. On turn 70 of a bad incident, cache_read_input_tokens is showing zero. Every single turn is a full cache miss. Something upstream of her cache breakpoint is changing on every request, and she's paying full price - not the roughly one-tenth discount rate - for tens of thousands of tokens of system prompt and tool schema, sixty-plus times in a row, inside a single incident.
This is not a prompting problem. It's an economics problem. Priya's agent has no concept of a token budget - no ceiling on how much history it carries forward, no policy for when to summarize old tool output, no awareness that a system-prompt edit three turns ago silently blew up her cache. The fix isn't a smarter prompt. It's treating the context window the way a finance team treats a departmental budget: a finite, priced resource that has to be allocated on purpose, tracked per turn, and defended against silent waste. That is the discipline this lesson covers.
Why This Exists
Prompt engineering treats a request as a single, self-contained artifact: you write a good prompt, you get a good answer, the transaction is over. That mental model works fine for one-shot Q&A, classification, or summarization. It falls apart the moment an agent runs a loop - plan, act, observe, re-plan - because every turn in that loop is not a new prompt. It's the entire prior conversation plus one more increment, sent again from scratch.
Before teams understood this, the default failure mode looked exactly like Priya's: build an agent, watch it work beautifully in a demo with 3-turn conversations, ship it, and watch costs and latency silently explode in production as real conversations run 30, 60, 200 turns deep. The failure isn't dramatic - there's no crash, no error message. It's a slow bleed: cost per session creeps up, response times creep up, and eventually the model starts making worse decisions because the signal it needs is buried under tens of thousands of tokens of stale tool output it never should have kept around.
Three separate problems compound here, and each needs its own fix:
- The cost problem. Context windows are priced per token, and in a stateless API, resending the same system prompt and tool definitions on every turn multiplies cost linearly with conversation length - unless you use prompt caching correctly, in which case it's closer to flat after the first turn. Get caching wrong (which is easy, because it's a brittle prefix match) and you silently fall back to the linear-cost curve without any error telling you so.
- The latency problem. More input tokens means more time for the model to process before it can start generating output. A 150,000-token request is going to have a slower time-to-first-token than a 15,000-token one, full stop, regardless of how good your caching is on the read side.
- The quality problem. This is the one people underestimate. A context window is not a bottomless bag where more is always better. Research on long-context retrieval (colloquially called "lost in the middle") shows models are measurably worse at using information buried in the middle of a long context compared to information near the start or the end. A context window stuffed with irrelevant history doesn't just cost more - it can make the agent worse at the task, because the useful signal gets diluted and pushed into the part of the window the model attends to least reliably.
Context window budgeting is the discipline that treats all three of these as one problem: a finite resource, priced per token, with diminishing and eventually negative returns past a certain density, that has to be allocated deliberately every single turn rather than allowed to grow unmanaged.
Historical Context: How We Got Prompt Caching and Why It Matters Now
Early LLM APIs had no concept of a discount for repeated content. Every request - regardless of how much of it was identical to the previous request - was billed at the same per-token input rate. This was fine when applications were mostly single-shot: one system prompt, one user question, one answer. It became a real problem as soon as agentic workflows became common, because agent loops resend the same system prompt, the same tool schemas, and increasingly large slices of prior conversation on every single turn.
The "aha moment" for the industry was recognizing that most of what gets resent in a multi-turn conversation is byte-for-byte identical to what was sent the turn before. If a server can recognize "I have already processed this exact prefix of tokens," it can skip re-running the expensive attention computation over that prefix and instead serve a cached representation - at a fraction of the compute cost, and therefore a fraction of the price.
Anthropic introduced prompt caching as a way to expose this server-side optimization directly to API users: mark a cache_control breakpoint in your request, and any subsequent request sharing that same prefix up to the breakpoint gets billed at a steep discount for the cached portion, instead of full price. This flipped the economics of long agent loops. Before caching, a 50-turn conversation with a 5,000-token system prompt meant paying for that system prompt 50 times at full price. After caching (implemented correctly), you pay full price roughly once, then a fraction of that price on every subsequent read, as long as the prefix stays identical and requests happen inside the cache's time-to-live window.
The mechanism is deceptively simple - it's a strict prefix match, nothing more - but that simplicity is also the trap. There's no fuzzy matching, no semantic similarity, no partial credit. A single byte of difference anywhere in the cached prefix, and everything downstream of that byte is treated as brand new. This is why Priya's agent was quietly hemorrhaging money: something in her system prompt or tool list was changing turn to turn - maybe a timestamp, maybe a non-deterministic JSON serialization of the tool list - and it was silently disabling her cache on every single request without throwing any error.
The Core Economics: How Token Pricing Actually Works
The three numbers that matter
Every Claude API response includes a usage object with three fields that tell you exactly what you paid for on that request:
The total size of your prompt is the sum of all three fields, not any single one. If your agent has been running for hours and input_tokens shows a small number, that's not the whole picture - most of the prompt may have been served from cache. Conversely, if cache_read_input_tokens is stubbornly zero across many requests that should share a prefix, something is silently breaking your cache, and you're paying the higher input_tokens rate on content you expected to be cheap.
Cache hit and miss math, worked out
Let's put real numbers on Priya's incident-triage agent. Say her system prompt plus 40 tool definitions comes to 18,000 tokens, and it's genuinely stable - the same bytes every single turn, in theory.
Scenario A: caching works correctly.
- Turn 1: 18,000 tokens written to cache. Cost at 1.25x the base input rate (5-minute TTL): 18,000 × 1.25 = 22,500 cost-equivalent tokens.
- Turns 2 through 70 (each within 5 minutes of the last): 18,000 tokens read from cache. Cost at 0.1x: 18,000 × 0.1 = 1,800 cost-equivalent tokens per turn.
- Total cost-equivalent tokens for the stable prefix across 70 turns: 22,500 + (69 × 1,800) = 146,700.
- Compare to paying full price on every turn: 70 × 18,000 = 1,260,000.
That's an 88% reduction on just the stable-prefix portion of the request, purely from caching working as intended.
Scenario B: caching is silently broken (Priya's actual situation - something in the prefix changes every turn).
- Every turn pays full price on the full 18,000-token prefix: 70 × 18,000 = 1,260,000 cost-equivalent tokens.
- No discount is ever realized, and there's no error - the request still succeeds, it's just being billed as if caching didn't exist.
The difference between these two scenarios, on the system-prompt-and-tools portion alone, is more than 8x. This is exactly the gap Priya found when she pulled usage.cache_read_input_tokens and saw zeros across a 70-turn incident that should have been cheap after turn one.
The breakeven math for whether to cache at all
Caching isn't free - the write itself costs more than a normal request (1.25x for 5-minute TTL, 2x for 1-hour TTL). If you only ever send a prefix once, caching it is pure waste: you paid the write premium and never got a read to amortize it. The breakeven point:
- 5-minute TTL: write cost 1.25x + one read 0.1x = 1.35x, versus two full-price requests at 2x. You come out ahead starting at your second reuse within the TTL window.
- 1-hour TTL: write cost 2x + one read 0.1x = 2.1x, versus two full-price requests at 2x - you're actually still behind after just one reuse. You need at least a third reuse (2x + 0.2x = 2.2x versus 3x uncached) to come out ahead.
The practical rule: use 5-minute TTL caching for anything you expect to reuse at least twice in a five-minute window (which describes almost any agent loop with more than a couple of turns). Reach for 1-hour TTL only when you have bursty traffic with gaps longer than 5 minutes but you're confident you'll hit the prefix at least three times before it goes stale - for example, a system prompt shared across many independent user sessions that arrive in irregular bursts.
Don't guess whether caching is helping. After every request, log usage.cache_read_input_tokens, usage.cache_creation_input_tokens, and usage.input_tokens. If cache_read_input_tokens is consistently zero on requests that should share a prefix with a recent prior request, you have a silent cache invalidator somewhere upstream of your cache_control breakpoint - go find it before you optimize anything else.
What silently invalidates a cache
Because caching is an exact prefix match, small and easy-to-miss things break it constantly:
Priya's bug, once she went looking, turned out to be the second one on this list: her agent's system prompt included a "current incident duration" field that recalculated on every turn, sitting near the top of the system prompt, ahead of her cache breakpoint. Moving that single dynamic field to the end of the prompt - after the cache breakpoint - fixed the entire problem without touching a single line of the actual agent logic.
Allocating a Token Budget Across a Session
Once the caching math is under control, the next problem is allocation: given a context window of a fixed size, how much of it should go to each category of content?
System prompt: small and stable
The system prompt should be the smallest, most stable piece of your budget. It's the part of the prompt you most want cached (it sits earliest in the render order, so a breakpoint here caches everything before it too), and every token here is paid on every single turn if caching breaks - so bloat here is the most expensive kind of bloat. A system prompt that's ballooned to 20,000 tokens because it accumulated edge-case instructions over six months of patches is a budgeting failure as much as a prompt-engineering one.
Tool definitions: audit them like a hiring budget
Tool schemas are rendered before the system prompt in the request, which means they're part of the same cached prefix - good for cost if the tool list is stable, but every tool you add is tokens spent on every single request whether or not that tool gets called this turn. Teams that grow from 5 tools to 50 tools over a product's lifetime often don't notice the token cost creeping up, because each individual tool addition looks small. Forty tool schemas at 300-500 tokens each is 12,000-20,000 tokens spent on every single request, including the 95% of turns that only use three of those tools.
This is exactly the problem tool search (tool_search_tool_regex_20251119 / tool_search_tool_bm25_20251119) exists to solve - marking most tools defer_loading: true and letting Claude search for relevant ones only when needed, instead of paying for all of them on every turn. If your agent has more than 15-20 tools, treat this as a budgeting decision, not just a performance one.
Working memory: the volatile middle
This is context that's relevant right now but not necessarily stable across the whole session - retrieved documents, current task state, recent tool results that haven't yet been compacted or summarized. It deserves its own budget slice because it's the category most prone to silent, unbounded growth: every tool call adds output, and without an explicit ceiling, "working memory" quietly becomes "everything that ever happened in this session."
Conversation history: the one category that needs a policy, not just a number
You can't hard-cap conversation history the way you can cap "top 5 retrieved documents" - the whole point of a multi-turn agent is that history keeps growing. What you need instead is a trigger policy: a threshold (in tokens, or as a percentage of the context window) at which you compact, summarize, or otherwise intervene before the window fills up. Claude's server-side compaction feature does exactly this - when a conversation approaches a configurable trigger threshold, the API automatically summarizes earlier context into a compaction block, and you keep going without manual intervention. The engineering discipline is choosing that threshold deliberately rather than discovering it by hitting a context-window-exceeded error in production.
Reserved output budget: don't forget you need room to answer
max_tokens isn't free real estate - it's tokens you're explicitly reserving for the model's response, and on long agentic turns with extended thinking, that response can be substantial. If your input budget leaves no headroom for a full response plus thinking, you'll see truncated output and a stop_reason of max_tokens instead of a clean end_turn. Task budgets (output_config.task_budget, beta on supporting models) let you give Claude a running countdown of its total budget across a multi-step agentic loop, so it can pace itself and wrap up gracefully instead of getting cut off mid-task.
Diminishing Returns and the Lost-in-the-Middle Effect
Here's the part of context economics that a pure cost model misses entirely: more context is not free even when it's cheap, because it can actively degrade quality.
The empirical finding, sometimes called "lost in the middle," is that models are measurably more reliable at using information placed near the beginning of a context window (like a system prompt) or very recently (like the last couple of turns) than information buried in the middle of a long window. This isn't a hard cutoff - it's a gradient. As a context window fills with content of varying relevance, the model's ability to locate and correctly weight the specific piece of information it needs for the current step degrades, even though technically every token is "in context" and available.
This has three concrete implications for budgeting:
- Having budget left doesn't mean you should spend it. A context window at 60% capacity is not automatically "fine" just because there's room. If that 60% is full of low-relevance tool output from three tasks ago, it's actively competing for attention with the two or three facts that actually matter right now.
- Position matters as much as presence. If a fact is critical to the current step, don't just make sure it's somewhere in context - make sure it's near the system prompt (stable, high-priority facts) or near the end (recent, task-critical facts), not stranded in the middle of a long, undifferentiated history block.
- Compaction should target the middle first. When you summarize or prune conversation history, the middle of the session - the part furthest from both the stable system prompt and the live recent turns - is exactly where degraded-value content accumulates. It's also, conveniently, the part the model was already least reliably using.
Don't assume a bigger context window means you can be lazier about curation. A 1M-token window doesn't repeal the lost-in-the-middle effect - it just gives you more room to bury the signal you actually need under content the model will struggle to weight correctly. Treat window size as a ceiling, not a target.
Dynamic Budget Allocation Strategies Per Turn
Static allocation (fixed percentages, decided once at design time) is a reasonable starting point, but a well-engineered agent adjusts its allocation per turn, based on what's actually happening in the session. A few concrete strategies:
Strategy 1: Task-phase-aware allocation
An agent's token needs change depending on what phase of the task it's in. A triage agent gathering initial context needs a larger working-memory allocation (it's pulling in logs, deploy history, alert metadata) than the same agent three turns later when it's synthesizing a final summary (it needs less new input, more output budget for the write-up). Rather than a fixed split, tag each turn with a phase and adjust the budget accordingly:
# Conceptual - not a specific SDK call, illustrates the allocation policy
PHASE_BUDGETS = {
"gather":    {"working_memory_pct": 0.35, "history_pct": 0.30},
"reason":    {"working_memory_pct": 0.15, "history_pct": 0.45},
"summarize": {"working_memory_pct": 0.05, "history_pct": 0.20},
}
def budget_for_turn(phase: str, context_window: int) -> dict:
weights = PHASE_BUDGETS[phase]
return {
"working_memory_tokens": int(context_window * weights["working_memory_pct"]),
"history_tokens": int(context_window * weights["history_pct"]),
}
Strategy 2: Compaction triggers tied to marginal value, not just size
Rather than compacting purely on a token-count threshold, weight the trigger by how much new information has entered context since the last compaction relative to how stale the oldest content is. A session that's been repeating similar tool calls (low marginal information per turn) should compact more aggressively than one where every turn introduces genuinely new facts.
Strategy 3: Cache-aware ordering
Because cache invalidation cascades forward from the first change, order your dynamic content by actual volatility, not assumed volatility. Something that changes once per session (like a resolved incident ID) can sit fairly early and still get long cache reuse. Something that changes every turn (like "most recent tool result") must go at the very end, after every possible cache breakpoint, or it drags the whole prefix down with it on every single request.
Strategy 4: Reserve-then-fill, not fill-then-trim
The naive approach builds a prompt by adding content until it's "full," then trims from the end if it overflows. This is backwards for cost control, because it means you only discover you're over budget after you've already assembled (and often already reasoned about) more than you needed. The better pattern reserves budget slices up front - system prompt gets its slice, tools get theirs, output gets its reservation - and working memory and history are built to fit the remaining slice, with the lowest-value content dropped or summarized first, before the request is ever sent.
Measuring Context Efficiency: Useful-Tokens-Per-Dollar
Cost-per-request and token-count are both incomplete metrics on their own. A request that costs \(0.50 and a request that costs\)2.00 aren't directly comparable unless you also know how much of what you paid for actually mattered to the outcome. The metric that captures this is useful-tokens-per-dollar: of the tokens you paid to include in a request, how many materially influenced the model's next correct action, divided by what you actually spent (including cache write and read costs, not just raw token count).
\[\text{Useful-Tokens-per-Dollar} = \frac{\text{Tokens that materially influenced the correct next action}}{\text{Total cost (input + cache write + cache read + output)}}\]
Why this beats raw cost or raw token count alone
Consider two versions of Priya's triage agent on the same incident:
- Version A: spends $2.10 on a turn, sends 60,000 input tokens, of which roughly 40,000 were the actual relevant logs and deploy history the model needed to draw its conclusion. The rest was stale tool output from an earlier red herring the agent had already ruled out.
- Version B: spends $0.90 on a turn (cheaper - looks better at first glance), sends 50,000 input tokens, but only about 8,000 of those were relevant - the rest was accumulated noise from a poorly-tuned compaction policy that kept low-value summaries around too long.
Version A is more expensive per request. But its useful-tokens-per-dollar is roughly 40,000 / 2.10 ≈ 19,000, while Version B's is roughly 8,000 / 0.90 ≈ 8,900. Version A is actually the more efficient system - it's paying more, but it's buying real signal with that money. Version B looks cheap on a dashboard that only tracks dollars-per-request, but it's wasting more than 80% of what it does spend on tokens that don't move the model toward a correct answer, which is exactly the kind of waste that also drags down accuracy via the lost-in-the-middle effect.
How to actually measure "useful" tokens
This isn't something the API reports natively - you have to instrument it. Two practical approaches, from cheapest to most rigorous:
- Proxy via compaction and retrieval logs. If you're using retrieval or compaction with relevance scoring, log which chunks were retrieved and cited or acted upon versus retrieved but ignored. The ratio of acted-upon to retrieved tokens is a reasonable proxy for usefulness without needing a separate evaluation pass.
- Ablation sampling. Periodically (not on every production request - this is expensive) take a real transcript, strip out a candidate low-value section, re-run the turn, and check whether the output changes meaningfully. If removing 15,000 tokens of context doesn't change the model's next action, those were not useful tokens, and your budget for that category is oversized.
Track useful-tokens-per-dollar as a rolling metric per agent, not per request. A single request's ratio is noisy, but a week-over-week trend tells you whether a recent change - a new tool, a looser compaction threshold, a bigger retrieval top_k - is adding real signal or just adding cost.
Code Example: A Token Budget Tracker From Scratch
Here's a minimal, dependency-free budget tracker you can drop into an agent harness. It doesn't call the API - it's the accounting layer that sits around your calls, deciding whether a turn fits the budget before you spend the money.
from dataclasses import dataclass, field
from enum import Enum
class Category(Enum):
SYSTEM = "system"
TOOLS = "tools"
WORKING_MEMORY = "working_memory"
HISTORY = "history"
OUTPUT_RESERVE = "output_reserve"
@dataclass
class TokenBudget:
"""Tracks a per-turn token allocation against a fixed context window."""
context_window: int
allocations: dict = field(default_factory=dict)  # Category -> token ceiling
spent: dict = field(default_factory=dict)         # Category -> tokens actually used
def allocate(self, category: Category, pct_of_window: float) -> None:
self.allocations[category] = int(self.context_window * pct_of_window)
self.spent.setdefault(category, 0)
def record(self, category: Category, tokens: int) -> bool:
"""Record token usage against a category. Returns False if it would overflow."""
ceiling = self.allocations.get(category, 0)
would_spend = self.spent.get(category, 0) + tokens
if would_spend > ceiling:
return False
self.spent[category] = would_spend
return True
def remaining(self, category: Category) -> int:
return self.allocations.get(category, 0) - self.spent.get(category, 0)
def total_spent(self) -> int:
return sum(self.spent.values())
def total_remaining(self) -> int:
return self.context_window - self.total_spent()
def should_compact_history(self, threshold_pct: float = 0.85) -> bool:
"""Trigger policy: compact when history spend crosses a % of its ceiling."""
ceiling = self.allocations.get(Category.HISTORY, 0)
if ceiling == 0:
return False
return self.spent.get(Category.HISTORY, 0) / ceiling >= threshold_pct
def useful_tokens_per_dollar(useful_tokens: int, total_cost_usd: float) -> float:
"""Efficiency metric: signal delivered per dollar spent, not just raw token count."""
if total_cost_usd <= 0:
return 0.0
return useful_tokens / total_cost_usd
def estimate_cache_cost(
prefix_tokens: int,
cache_hit: bool,
ttl: str = "5m",
base_input_rate_per_mtok: float = 3.00,
) -> float:
"""Rough cost estimate for a prefix, given whether it hits or misses the cache."""
write_multiplier = 1.25 if ttl == "5m" else 2.0
read_multiplier = 0.1
rate_per_token = base_input_rate_per_mtok / 1_000_000
if cache_hit:
return prefix_tokens * rate_per_token * read_multiplier
return prefix_tokens * rate_per_token * write_multiplier
# --- Example usage: mirrors Priya's triage agent, budget for a 200K window ---
budget = TokenBudget(context_window=200_000)
budget.allocate(Category.SYSTEM, pct_of_window=0.05)           # 10,000 tokens
budget.allocate(Category.TOOLS, pct_of_window=0.10)            # 20,000 tokens
budget.allocate(Category.WORKING_MEMORY, pct_of_window=0.15)   # 30,000 tokens
budget.allocate(Category.HISTORY, pct_of_window=0.55)          # 110,000 tokens
budget.allocate(Category.OUTPUT_RESERVE, pct_of_window=0.15)   # 30,000 tokens
# Turn 1: system prompt and tools land as expected
budget.record(Category.SYSTEM, 8_200)
budget.record(Category.TOOLS, 18_400)
# A run of tool calls accumulates history across many turns
for turn_tokens in [4_200, 5_100, 3_800, 6_900, 4_400]:
ok = budget.record(Category.HISTORY, turn_tokens)
if not ok:
print("History budget would overflow - compact before proceeding")
break
if budget.should_compact_history(threshold_pct=0.85):
print("Approaching history ceiling - trigger compaction now")
print(f"Total remaining in window: {budget.total_remaining()} tokens")
# Cost comparison: cache hit vs miss on the stable system+tools prefix
stable_prefix = 8_200 + 18_400
miss_cost = estimate_cache_cost(stable_prefix, cache_hit=False)
hit_cost = estimate_cache_cost(stable_prefix, cache_hit=True)
print(f"Cache miss cost: ${miss_cost:.4f} | Cache hit cost: ${hit_cost:.4f}")
print(f"Cost multiplier of a miss vs hit: {miss_cost / hit_cost:.1f}x")
This is intentionally framework-agnostic - the point is the accounting model, not a specific SDK integration. In production you'd wire record() calls to the actual usage fields returned by each API response, and wire should_compact_history() into your compaction trigger.
Budgeting Across Subagents and Multi-Agent Sessions
Everything so far has assumed a single agent with one growing conversation. Once you introduce subagents - a coordinator delegating research, code review, or data-gathering to separate agents - the budgeting problem multiplies, because each subagent has its own context window, its own cache lineage, and its own cost profile, and none of that is visible from the coordinator's own usage field.
Why subagent budgets need separate tracking
A coordinator that spawns three subagents to investigate three services in parallel isn't spending one context window's worth of tokens - it's spending four: its own, plus one per subagent. If you only track the coordinator's usage, you will systematically undercount session cost, sometimes by a large multiple, because subagent token spend never appears in the coordinator's own response.
The critical design decision is what crosses the boundary back into the coordinator's context. A subagent that ran 15 tool calls and accumulated 40,000 tokens of its own working context should not dump all 40,000 tokens back into the coordinator's window on completion - that defeats the entire purpose of delegating in the first place, which was to keep the coordinator's own context lean. The subagent's result - a few hundred to a few thousand tokens of synthesized findings - is what should cross back, not its raw transcript.
Cache lineage doesn't transfer across model switches
If a coordinator runs on one model and delegates to a subagent running on a cheaper model (a common cost-optimization pattern - Claude Code's Explore subagents using a faster, cheaper model is a real-world example of this), the subagent's cache is entirely separate from the coordinator's. There's no shared cache lineage between them, because caches are scoped per model. Budget for this explicitly: the subagent's first call on a given prefix always pays the full write cost, exactly as if it were a brand-new session, even though the coordinator that spawned it has a warm cache of its own.
A practical allocation pattern for multi-agent budgets
Rather than a single TokenBudget instance, extend the pattern to track one instance per active thread (coordinator plus each subagent), and roll them up for total session cost:
class MultiAgentBudget:
"""Aggregates per-thread token budgets for a coordinator and its subagents."""
def __init__(self, coordinator_window: int):
self.threads: dict[str, TokenBudget] = {
"coordinator": TokenBudget(context_window=coordinator_window)
}
def add_subagent_thread(self, thread_id: str, context_window: int) -> None:
self.threads[thread_id] = TokenBudget(context_window=context_window)
def total_cost_equivalent_tokens(self) -> int:
return sum(t.total_spent() for t in self.threads.values())
def report(self) -> dict:
return {
thread_id: {
"spent": budget.total_spent(),
"remaining": budget.total_remaining(),
}
for thread_id, budget in self.threads.items()
}
# A coordinator delegating to two parallel subagents for a triage investigation
session_budget = MultiAgentBudget(coordinator_window=200_000)
session_budget.add_subagent_thread("investigate_checkout_service", context_window=100_000)
session_budget.add_subagent_thread("investigate_payments_service", context_window=100_000)
# Each thread records its own usage independently as calls complete
session_budget.threads["investigate_checkout_service"].record(Category.HISTORY, 18_500)
session_budget.threads["investigate_payments_service"].record(Category.HISTORY, 21_200)
session_budget.threads["coordinator"].record(Category.WORKING_MEMORY, 1_800)  # condensed results only
print(f"Total session cost-equivalent tokens: {session_budget.total_cost_equivalent_tokens()}")
The key discipline this reveals: the coordinator's own budget line only grows by 1,800 tokens (the condensed summaries), while the two subagents independently consumed nearly 40,000 tokens combined doing the actual investigation. Without per-thread tracking, that 40,000 tokens is invisible in any dashboard that only watches the coordinator's usage field - and it's real spend either way.
Practical Example: Wiring Real Budgeting Into a Claude API Agent Loop
This example shows the budgeting discipline applied to an actual agent loop using the Anthropic Python SDK - correct cache placement, per-turn usage tracking, and a compaction trigger driven by the budget tracker above.
import anthropic
client = anthropic.Anthropic()
MODEL = "claude-opus-4-8"
CONTEXT_WINDOW = 200_000
# Stable system prompt - this MUST stay byte-identical across turns to cache correctly.
# Notice there is no timestamp, no request ID, nothing dynamic in this block.
SYSTEM_PROMPT = """You are an on-call incident triage agent. Given alert metadata,
recent deploys, and logs, identify the most likely root cause and draft a summary.
Be precise about which service you believe is responsible and why."""
TOOLS = [
{
"name": "fetch_logs",
"description": "Fetch recent logs for a named service.",
"input_schema": {
"type": "object",
"properties": {"service": {"type": "string"}},
"required": ["service"],
},
},
{
"name": "fetch_recent_deploys",
"description": "List deploys in the last N hours across all services.",
"input_schema": {
"type": "object",
"properties": {"hours": {"type": "integer"}},
"required": ["hours"],
},
},
]
def run_turn(messages: list, budget: TokenBudget) -> anthropic.types.Message:
"""One turn of the agent loop, with cache placement and budget tracking."""
# Cache breakpoint goes on the LAST system block. Tools render before system
# in the request, so this single breakpoint caches tools + system together.
response = client.messages.create(
model=MODEL,
max_tokens=4096,
system=[
{
"type": "text",
"text": SYSTEM_PROMPT,
"cache_control": {"type": "ephemeral"},
}
],
tools=TOOLS,
messages=messages,
)
usage = response.usage
budget.record(Category.SYSTEM, usage.cache_creation_input_tokens or usage.cache_read_input_tokens or 0)
budget.record(Category.HISTORY, usage.input_tokens)
cache_hit = (usage.cache_read_input_tokens or 0) > 0
print(
f"input={usage.input_tokens} "
f"cache_write={usage.cache_creation_input_tokens} "
f"cache_read={usage.cache_read_input_tokens} "
f"({'HIT' if cache_hit else 'MISS - check for a silent invalidator'})"
)
return response
budget = TokenBudget(context_window=CONTEXT_WINDOW)
budget.allocate(Category.SYSTEM, pct_of_window=0.05)
budget.allocate(Category.TOOLS, pct_of_window=0.10)
budget.allocate(Category.HISTORY, pct_of_window=0.65)
budget.allocate(Category.OUTPUT_RESERVE, pct_of_window=0.15)
messages = [
{"role": "user", "content": "Investigate the alert on the checkout-service."}
]
response = run_turn(messages, budget)
messages.append({"role": "assistant", "content": response.content})
# Compaction trigger check, driven by the budget tracker rather than a raw
# token-count magic number scattered through the codebase.
if budget.should_compact_history(threshold_pct=0.80):
print("History budget crossed 80% of its ceiling - compact before the next turn.")
# In production: summarize older turns, or use the Claude API's server-side
# compaction (beta `compact-2026-01-12`) to offload this automatically.
Two details worth calling out explicitly:
- The cache_control breakpoint sits on the last block of system, not on an individual message. Because tool definitions render before the system prompt in the request, one breakpoint here caches both. If you add a second breakpoint later in messages for long conversation history, you get incremental caching as the conversation grows, instead of re-writing the whole prefix every turn.
- usage.cache_creation_input_tokens and usage.cache_read_input_tokens are mutually exclusive on a given request for a given block - the first request writes, subsequent ones (within the TTL) read. Logging both every turn is how you catch a silent invalidator before it costs you a week's budget, the way it cost Priya three weeks.
A Full Cost Walkthrough: Pricing Out a Real Agent Session
Numbers make this concrete in a way that percentages alone don't. Let's price out Priya's incident-triage agent end to end, comparing the unmanaged version against a budgeted version, using representative rates in the neighborhood of \(3 per million input tokens and\)15 per million output tokens (a mid-tier Claude model's pricing shape - substitute your actual model's rates for exact numbers).
Session shape
- 45 turns to resolution
- System prompt + tools: 22,000 tokens, stable across the session
- Average tool-result size added per turn: 3,500 tokens
- Final output per turn (text + any thinking): roughly 600 tokens average
Unmanaged version - no caching, no compaction
Every turn resends the full accumulated history plus the system prompt and tools, all at full input price. By turn 45, the cumulative history alone is 45 × 3,500 = 157,500 tokens, and the system prompt and tools have been resent in full 45 times.
Working that out: 45 copies of the 22,000-token stable prefix (45 × 22,000 = 990,000) plus the triangular sum of accumulating history (3,500 × (1 + 2 + ... + 45) = 3,500 × 1,035 = 3,622,500). Total input tokens across the session: 4,612,500. At \(3 per million: **\)13.84** just in input tokens, before output. Output across 45 turns at 600 tokens each is 27,000 tokens, at \(15 per million: **\)0.41**. Session total: roughly $14.25 - and this is a single incident, not a daily aggregate.
Budgeted version - caching on the stable prefix, compaction triggered at turn 20
The system prompt and tools get written to cache once (1.25x on 22,000 tokens) and read on every subsequent turn (0.1x on 22,000 tokens, 44 times). History is allowed to grow normally until it crosses a compaction threshold at turn 20, at which point everything before turn 15 gets condensed into roughly 4,000 tokens of summary, and history growth restarts from there.
- Cache: 22,000 × 1.25 + 44 × (22,000 × 0.1) = 27,500 + 96,800 = 124,300 cost-equivalent tokens for the stable prefix across the whole session, versus 990,000 uncached - an 87% reduction on that portion alone.
- History with one compaction event: roughly 3,500 × (1+2+...+20) + 4,000 + 3,500 × (1+2+...+25) = 735,000 + 4,000 + 1,137,500 = 1,876,500 tokens, versus 3,622,500 uncompacted - a 48% reduction.
- Total cost-equivalent input tokens: roughly 124,300 + 1,876,500 = 2,000,800, at \(3 per million: **\)6.00**.
- Output unchanged: $0.41.
- Session total: roughly $6.41 - a 55% reduction versus the unmanaged version, on a single incident.
Multiply that gap across dozens of incidents a week, or thousands of sessions a day for a customer-facing agent, and the unmanaged version isn't a rounding error - it's the difference between an agent that's economically viable to run at scale and one that isn't.
Building a Context Economics Dashboard
Budgeting only works if you can see the numbers, and the numbers that matter for context economics are different from the metrics most teams already track (request count, p50/p99 latency, error rate). A useful dashboard for this discipline needs at least these signals, per agent and ideally per task-type within that agent:
Cache hit rate, segmented by model version and tool-set version. A single aggregate hit rate can hide a regression in one segment (a canary deploy running a different tool list, for instance) behind healthy numbers from everything else. Segment it, or a real problem gets averaged into invisibility.
Cost-equivalent tokens per turn, not just dollars per turn. Dollars per turn moves with pricing changes and model choice; cost-equivalent tokens (raw tokens times their applicable multiplier - 1x for input_tokens, ~1.25x or ~2x for cache_creation_input_tokens, ~0.1x for cache_read_input_tokens) isolates whether your usage pattern is getting more or less efficient, independent of what the vendor charges per token this quarter.
Turn-index-bucketed cost. Plot average cost against "which turn number in the session is this," not just against wall-clock time. A budgeting failure usually shows up as a curve that should be flat (thanks to caching) but instead climbs with turn number - that shape is the signature of either a broken cache or an uncompacted, ever-growing history.
Compaction trigger frequency and the token count reclaimed per trigger. If compaction is firing far less often than your threshold would suggest, either the threshold is set too high or something is preventing the trigger logic from running. If it's firing but reclaiming very little (summaries that are nearly as long as what they replaced), the compaction itself isn't earning its cost.
A sampled useful-tokens-per-dollar figure, even if it's only computed on 1-2% of sessions via the ablation method described earlier. This is the one metric on this list that can't be derived purely from usage fields - it requires deliberate instrumentation - but it's also the metric most directly tied to whether the agent is actually working well, not just cheaply.
Set an alert on cache hit rate dropping below a threshold (for example, below 70% on any segment that has run more than 3 turns), rather than only alerting on cost. Cost alerts fire after the damage is already done for the day; a cache-hit-rate alert catches the Priya-style silent invalidator within minutes of it starting, often before a single day's bill reflects it.
Production Engineering Notes
Cache TTL choice is a traffic-shape decision, not a default. Five-minute TTL is the right default for interactive agent loops where turns are seconds to low-minutes apart. One-hour TTL costs more to write (2x versus 1.25x) but survives longer gaps - appropriate for agents that get intermittent bursts of activity separated by 10-30 minute quiet periods, where 5-minute TTL would constantly expire and force a rewrite. Measure your actual inter-turn gap distribution before picking; don't guess.
The 20-block lookback window is a real constraint, not a footnote. Each cache breakpoint walks backward at most 20 content blocks looking for a prior cache entry. Agentic loops with many tool_use/tool_result pairs per turn can blow past 20 blocks in a single turn, which means the next request's breakpoint silently fails to find the previous cache even though the content is technically unchanged. If your agent makes heavy parallel tool calls, place an intermediate breakpoint roughly every 15 blocks rather than relying on one breakpoint at the very end.
Concurrent requests can't read a cache that isn't written yet. A cache entry becomes readable only after the first response with that prefix begins streaming. If you fan out N parallel requests sharing an identical prefix, none of them can read what the others are still writing - they all pay full price. For fan-out patterns, fire one request first, wait for the first streamed token, then fire the rest so they land after the cache write completes.
Pre-warming trades a write now for lower latency later - use it selectively. A max_tokens: 0 request at startup writes your system-prompt-and-tools prefix to cache before any real traffic arrives, eliminating the cold-cache latency spike on your first real user. This is worth doing when first-request latency is user-visible (interactive chat, not a batch job) and your prefix is large enough that a cold write is noticeably slow. It is not worth doing if traffic is continuous enough that the first real request would have warmed the cache anyway - that's a wasted write.
Model switches and tool-list changes both nuke the cache, and both are easy to do by accident. A subagent spawned with a cheaper model, a feature-flagged tool addition, an A/B test that swaps system prompts for 10% of traffic - all of these silently fork your cache into multiple, mutually exclusive prefixes, each of which needs its own warm-up cost. Track cache hit rate segmented by model and tool-set version, not just in aggregate, or a regression in one segment gets averaged away and invisible.
Budget tracking needs to survive compaction, not reset at it. When conversation history gets compacted or summarized, don't treat the budget tracker as starting fresh - the compaction block itself consumes tokens, and if you don't track that consumption, your next threshold check will be silently wrong (you'll think you have more room than you do).
Common Mistakes
Interpolating anything dynamic into the system prompt or tool list. A timestamp, a per-user ID, a live counter, or a non-deterministically-serialized JSON blob placed ahead of your cache breakpoint invalidates the entire cached prefix on every single request. This is the single most common and most expensive mistake in production agent systems, because it produces no error - the requests all succeed, they're just silently billed at full price instead of the cached rate. Always log usage.cache_read_input_tokens and treat an unexpected zero as a bug to hunt down immediately, not background noise.
Treating "context window has room left" as equivalent to "this content should stay in context." Because raw capacity is cheap to check and the lost-in-the-middle effect is invisible in any single request's cost or latency numbers, teams routinely let low-value content accumulate simply because there was room for it. This isn't a cost mistake - it's a correctness mistake, because it actively degrades the model's ability to locate and weight the information that actually matters for the current step. Budget for relevance density, not just token count.
Building the prompt by filling until it overflows, then trimming. This ordering means you only discover you're over budget after you've already assembled more content than you need, and the trim logic tends to be reactive and crude (drop the oldest N tokens) rather than deliberate about which content has the lowest marginal value. Reserve budget slices up front per category, and build each category to fit its slice, dropping or summarizing the lowest-value content first, before assembly rather than after.
Optimizing dollars-per-request instead of useful-tokens-per-dollar. A cheaper request that's full of stale, irrelevant tool output can look better on a cost dashboard than a more expensive request that's dense with the exact context the model needs - while actually performing worse and, because of lost-in-the-middle effects, being less reliable. Track what fraction of what you're paying for is actually influencing the model's decisions, not just the total spend.
Interview Questions and Answers
Q1: Explain the cost difference between a prompt-caching cache hit and a cache miss, with the actual multipliers involved.
A cache write (the first time a given prefix is sent, or any time after the cache has expired) costs roughly 1.25 times the standard input token rate for a 5-minute time-to-live, or roughly 2 times the standard rate for a 1-hour time-to-live - you're paying a premium to have the server retain that prefix. A cache read (any subsequent request within the TTL that shares the exact same prefix) costs roughly one-tenth of the standard input rate. The breakeven for whether caching is worth it at all depends on how many times you expect to reuse the prefix: for 5-minute TTL, you come out ahead starting on your second reuse (1.25x write + 0.1x read = 1.35x, versus 2x for two full-price requests); for 1-hour TTL you need at least a third reuse to break even, because the higher write cost means two total requests under 1-hour TTL caching (2x write + 0.1x read = 2.1x) is still slightly worse than two uncached requests (2x). In a long multi-turn agent loop where the same system prompt and tools are resent dozens of times, the aggregate savings from consistent cache hits can be well over 80% on the stable portion of the prompt.
Q2: A team says their agent's cost is fine because the average cost-per-request hasn't changed, but users are complaining the agent has gotten less accurate over long sessions. What would you investigate?
I'd separate the cost question from the quality question, because they can move independently. First I'd check whether context window utilization is climbing even if per-request cost isn't - it's possible caching is masking a growing prompt size, since cached tokens are billed at a steep discount and won't show up as a dollar increase even as the raw token count balloons. Then I'd look specifically at where in the context window the relevant information for a failing turn actually sits - if it's a long session and the critical fact is buried in the middle of accumulated history rather than near the system prompt or near the most recent turns, that's consistent with the lost-in-the-middle effect degrading retrieval reliability even though every token is technically "in context" and nominally cheap to include. The fix in that case isn't a cost fix at all - it's a compaction or retrieval fix: summarize or prune the middle of the session more aggressively, and make sure task-critical facts get pulled forward toward the end of the window rather than left to decay in place.
Q3: How would you design a token budget allocation policy for an agent with a highly variable number of tools depending on the task?
I would not allocate a fixed percentage of the context window to tools if the tool count varies a lot by task, because that either wastes budget on tasks needing few tools or starves budget on tasks needing many. Instead I'd separate "tools the agent might ever need" from "tools relevant to this specific task," and use tool search (marking most tool definitions defer_loading: true) so the full tool catalog doesn't have to be paid for on every single request - Claude searches and loads only the schemas relevant to the current task, and those get appended to the cached prefix rather than replacing it, which also protects the cache from invalidation. The token budget I'd track dynamically would then be "tools actually loaded this turn" rather than "tools defined in the system," with a soft ceiling that triggers a review if a single task ends up pulling in an unusually large number of tool schemas, since that's often a sign the task should be decomposed into subagents rather than handled by one agent juggling too many capabilities at once.
Q4: What's the difference between context editing, compaction, and manual truncation as ways to manage a growing context window, and when would you use each?
Manual truncation is the crudest option - you drop the oldest N tokens or the oldest K turns based purely on position, with no regard for whether that content was still relevant. It's fast and requires no extra API calls, but it can silently delete something the agent still needs, and it gives you no record of what was removed. Context editing is more surgical - it clears specific categories of stale content, most commonly old tool results or thinking blocks, based on configurable thresholds, while leaving the conversational structure intact; it's a pruning operation, not a summarization one, so the cleared content is genuinely gone, not condensed. Compaction is the most information-preserving option - instead of deleting old content, the server (or your own summarization call) condenses it into a summary block that captures the salient facts in far fewer tokens, and that summary re-enters context in place of the verbose original. In practice I'd reach for compaction as the default for general history growth, because it preserves the most signal per token freed; I'd use context editing specifically for tool outputs that are large, stale, and unlikely to be useful even in summarized form (a full log dump from three tasks ago, for instance); and I'd reserve manual truncation as a last-resort safety valve for hard context-window-exceeded situations where neither of the smarter options ran in time.
Q5: How do you measure whether an agent's context window usage is actually efficient, beyond just looking at the dollar cost per request?
Raw dollar cost per request is misleading on its own because it doesn't distinguish between tokens that materially influenced the model's output and tokens that were present but functionally inert - stale, redundant, or actively distracting. The metric I'd use instead is useful-tokens-per-dollar: the count of tokens that demonstrably contributed to the model reaching its correct next action, divided by total spend including cache write and read costs. Measuring "useful" precisely requires instrumentation - either tracking which retrieved or compacted chunks were actually referenced or acted upon versus ignored, or periodically running ablation tests where you strip a candidate low-value section from a real transcript and check whether the model's output changes; if it doesn't change, that content wasn't useful and its budget allocation is oversized. I'd track this as a rolling trend per agent rather than per request, because a single request's ratio is noisy, but a week-over-week decline in useful-tokens-per-dollar is a strong signal that a recent change - a looser compaction threshold, a bigger retrieval window, a new tool that adds token overhead without adding value often enough - is degrading efficiency even if the raw dollar cost per request looks stable or even improved.
Q6: Your agent's system prompt has grown from 2,000 tokens to 15,000 tokens over several months of patches for edge cases. How would you approach fixing this, and why does it matter economically as well as for quality?
Economically, the system prompt is the part of the prompt most likely to be cached, but if caching ever breaks - a silent invalidator, a model switch, a TTL expiry during a quiet period - every token in that system prompt is paid at full price on every single request, so a 15,000-token system prompt is a much larger blast radius for a cache failure than a 2,000-token one. Beyond cost, a bloated system prompt is also a quality risk: if a large fraction of it is edge-case instructions that apply to a small minority of requests, the model has to parse and weigh all of it on every single turn, including turns where 90% of the accumulated patches are irrelevant noise, which works against the same signal-density concerns that make lost-in-the-middle a problem for conversation history. My approach would be to audit the system prompt by asking, for each section, what fraction of real traffic actually needs that instruction; sections needed by a small, identifiable subset of requests are candidates to move out of the always-included system prompt and into conditionally-loaded context - a skill, a tool description, or a just-in-time retrieval - so the baseline system prompt shrinks back toward something closer to its original size, while the edge-case handling still exists but only costs tokens on the turns that actually need it.
Q7: Why does adding subagents to an architecture make cost tracking harder, and how would you fix a dashboard that only reports the coordinator's token usage?
A coordinator's own usage field only reflects tokens it directly sent and received - it has no visibility into what a subagent spent doing its delegated work, because the subagent makes its own independent API calls with its own context window and its own cache lineage. If a coordinator delegates to three subagents that each run 15-20 tool calls before returning a summary, the real session cost is the coordinator's spend plus all three subagents' spend combined, and a dashboard that only sums the coordinator's usage will understate true cost, potentially by several multiples, especially on tasks that lean heavily on parallel delegation. The fix is structural, not just a reporting tweak: every thread that makes its own API calls - coordinator and every subagent - needs its own budget tracker instance, and the dashboard needs to roll all of them up into one session total rather than trusting any single thread's number as representative of the whole. It's also worth watching what crosses the boundary back into the coordinator's context when a subagent finishes - if subagents are returning their full raw transcripts instead of condensed findings, you've not only mis-tracked the cost, you've also defeated the point of delegating in the first place, since the coordinator's own context now balloons with content it could have avoided seeing directly.
Q8: A stakeholder asks why the team can't just always use the largest available context window to avoid ever having to think about budgeting. How would you respond?
I'd point out that a larger window removes the hard failure mode (an outright context-length error) but doesn't remove any of the soft failure modes that actually hurt in production, and in some ways makes them easier to miss. Cost still scales with actual tokens sent, not with the window's maximum size, so a bigger ceiling doesn't make an unmanaged, linearly-growing history cheaper - it just delays the point where that growth becomes an outright error, while the cost curve keeps climbing the whole time, often silently, because nothing forces you to look until the bill shows up. Quality is the sharper argument: the lost-in-the-middle effect doesn't go away because the window got bigger - it just has more room to bury the two or three facts that matter under a larger pile of accumulated, undifferentiated content, and a bigger window with no compaction or retrieval discipline can genuinely perform worse than a smaller, well-curated one, not just cost more. I'd frame the real benefit of a large window correctly: it's headroom for legitimately large single-turn inputs (a big document, a wide multi-file code change) or a longer runway before compaction has to trigger, not a substitute for having a budgeting policy at all. The budgeting discipline covered in this lesson is exactly as necessary on a 1M-token window as on a 200K one; the window size just changes the point on the curve where an unmanaged agent starts hurting you.
