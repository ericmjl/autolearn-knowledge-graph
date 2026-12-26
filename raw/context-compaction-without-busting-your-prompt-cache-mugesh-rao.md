---
type: "raw-source"
title: "Context Compaction Without Busting Your Prompt Cache — Mugesh Rao"
url: "https://mugeshrao.com/blogs/context-compaction-cache-busting-ai-agents"
url_aliases: []
url_sha256: "cadced0a498f06a4"
fetched_at: "2026-12-26T10:02:06Z"
fetch_status: "ok"
added: "2026-12-26T10:02:06Z"
---

# Context Compaction Without Busting Your Prompt Cache — Mugesh Rao

- What this is: Web page from Mugesh Rao, by Mugesh Rao, dated 2026-12-04.
- Topics it supports: [[Context, memory and tools]]
- Why you kept it: What threshold should the post-compaction cache hit rate be for a coding-agent session, and how does the trigger re-enter once compression fires?
- Link: <https://mugeshrao.com/blogs/context-compaction-cache-busting-ai-agents>

---

Answer First
Prompt caches in Anthropic Claude, OpenAI, and vLLM work strictly on exact prefix matches. If your agent summarizes old turns or injects updated memory into the top of the prompt on every turn, you invalidate the entire KV cache downstream—paying full input token cost and full prefill latency on every step. The fix is epoch-based, append-only compaction: keep the system prompt, tool definitions, and prior epoch summary immutable, append new tool calls strictly at the tail, and compact only when the tail crosses a hard token watermark.
The Real Production Problem
Long-running coding, research, and operations agents routinely accumulate 40,000–120,000 tokens of tool outputs (file reads, SQL results, stack traces) within 15–25 turns. As Anthropic notes in Effective Context Engineering for AI Agents, models suffer attention dilution and context rot well before hitting the hard context limit.
To fight token bloat, teams add a "smart" middleware that:
- Summarizes the oldest 5 turns on every new request, or
- Re-ranks and prepends dynamic memory bullets above the conversation.
In both cases, a single changed byte near the start of the messages array breaks the prefix hash. A 20-turn agent loop that should cost 0.1× on cached prefix tokens suddenly pays 1.0× on every turn—turning a $0.08 workflow into a $0.65 workflow while tripling time-to-first-token (TTFT).
How Prefix Caching & Epoch Compaction Work
KV-cache reuse requires an immutable prefix followed by an append-only tail. Instead of mutating history continuously, divide the agent session into epochs:
- Static Prefix (Immutable): System instructions + MCP/tool JSON schemas + repository/domain rules. Never inject timestamps, random IDs, or per-turn retrieved memories here.
- Active Tail (Append-Only): Each user message, assistant tool call, and tool output is appended strictly to the end. Turns 1..N hit the cached KV blocks from turn N-1.
- Threshold Compaction (New Epoch): Only when the tail exceeds a watermark (e.g., 32,000 uncached tail tokens), run a structured compaction pass that extracts decisions, modified files, and open blockers into a single epoch_summary message, reset the tail, and start Epoch 2.
interface EpochState {
  staticPrefix: string;      // Frozen system + tool schemas
  epochSummary: string | null; // Frozen until next watermark
  tailMessages: Message[];   // Strictly append-only
  tailTokens: number;
}
const COMPACT_WATERMARK = 32_000;
export async function stepAgent(state: EpochState, nextTurn: Message): Promise<EpochState> {
  const updatedTail = [...state.tailMessages, nextTurn];
  const updatedTokens = state.tailTokens + estimateTokens(nextTurn);
  // Fast path: prefix + prior tail stay 100% cache-hot
  if (updatedTokens < COMPACT_WATERMARK) {
    return { ...state, tailMessages: updatedTail, tailTokens: updatedTokens };
  }
  // Epoch boundary: compact once, pay 1 cold prefill, then stay hot for the next 32k tokens
  const summary = await summarizeEpoch(state.epochSummary, updatedTail);
  return {
    staticPrefix: state.staticPrefix,
    epochSummary: summary,
    tailMessages: [],
    tailTokens: 0,
  };
}
Capping Tool Outputs Before They Enter the Tail
Compaction is even cheaper when noisy tool outputs never enter the tail raw. Truncate verbose logs, build outputs, and HTML scrapes to deterministic slices (head + tail + error lines) or offload full payloads to a scratch file path the agent can grep on demand. This pairs naturally with stateful agent sandboxes and LangGraph context engineering.
Trade-offs: Compaction Strategies Compared
Numbers & Cost Mechanics
- Anthropic Prompt Caching: Anthropic's pricing charges 0.1× the base input price for cache reads (after a 1.25× write on the first turn of a 5-minute TTL). Over a 20-turn loop with a 12,000-token system + tool prefix, keeping the prefix frozen cuts prefix input cost by roughly 85%+ compared to busting the cache every turn.
- OpenAI Automatic Prompt Caching: OpenAI activates automatically on prompts ≥1,024 tokens in 128-token increments, discounting cached tokens on supported models.
- Self-Hosted vLLM: vLLM Automatic Prefix Caching hashes fixed-size KV blocks (typically 16 tokens/block) and skips prefill computation for every matching leading block—meaning one changed token at position 200 invalidates all blocks from 200 onward.
Decision Framework
- Use Append-Only Epoch Compaction when: Your agent runs 8+ turns with a large tool schema (>2,000 tokens) and you need predictable cost and low TTFT.
- Use Sub-Agent Isolation when: One step requires ingesting 50,000+ tokens of noisy HTML, logs, or search results—run it in a disposable child context and append only the 300-token summary to the parent tail.
- Avoid Rolling Summarization when: You rely on prompt caching for margin or latency SLOs.
Mistakes We See in Production
- Injecting current_time in the system prompt: Putting Date.now() with seconds in the system prompt busts the cache on every single API call. Pass time at the end of the latest user/tool message or round to the hour/day.
- Sorting tools non-deterministically: Building tool arrays from an unordered map or feature-flag set changes JSON key/array order and breaks prefix hashes.
- Prepending RAG chunks above history: Always append newly retrieved chunks in the current turn's user/tool message—never above earlier turns.
What to Do Next
Audit your agent's cache_read_input_tokens vs. input_tokens telemetry in production today. If cache reads are under 50% on multi-turn loops, freeze your prefix ordering, move dynamic timestamps/RAG snippets to the tail, and switch to watermarked epoch compaction. If you need help architecting low-latency, cost-controlled AI agent systems, we can scope your pipeline.
