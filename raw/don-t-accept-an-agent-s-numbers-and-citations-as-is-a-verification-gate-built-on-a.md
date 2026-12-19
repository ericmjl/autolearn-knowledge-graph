---
type: "raw-source"
title: "Don't Accept an Agent's Numbers and Citations As-Is — A Verification Gate Built on a Dedicated Auditor Subagent"
url: "https://claudelab.net/en/articles/claude-code/claude-code-agent-output-claim-verification-gate"
url_aliases: []
url_sha256: "868549c723879b77"
fetched_at: "2026-12-19T02:01:59Z"
fetch_status: "ok"
added: "2026-12-19T02:01:59Z"
---

# Don't Accept an Agent's Numbers and Citations As-Is — A Verification Gate Built on a Dedicated Auditor Subagent

- What this is: Web page from Claude Lab, by Masaki Hirokawa; Claude Lab, dated 2026-07-01.
- Topics it supports: [[Evals and agent quality]], [[Agent security]]
- Why you kept it: How do claim-ledger auditing and subagent report verification combine in practice?
- Link: <https://claudelab.net/en/articles/claude-code/claude-code-agent-output-claim-verification-gate>

---

●CC352 — Claude Code 2.1.352 lets you write deny/ask rules for a single parameter of an MCP tool●EFS — Since 12/17, approved companies can offer Enterprise Frontier Safeguards to their own customers (beta)●OPUS45 — claude-opus-4-5-20251101 retires on 2027/1/22. 35 days left to update your model IDs●AVX2 — Users report Claude Code in the desktop app crashing at startup on older CPUs without AVX2●NEW — New: Exit code 0, but the conversation wasn't saved●HOME — Pick a working folder before handing work to an agent, so nothing unexpected lands in your home directory●CC352 — Claude Code 2.1.352 lets you write deny/ask rules for a single parameter of an MCP tool●EFS — Since 12/17, approved companies can offer Enterprise Frontier Safeguards to their own customers (beta)●OPUS45 — claude-opus-4-5-20251101 retires on 2027/1/22. 35 days left to update your model IDs●AVX2 — Users report Claude Code in the desktop app crashing at startup on older CPUs without AVX2●NEW — New: Exit code 0, but the conversation wasn't saved●HOME — Pick a working folder before handing work to an agent, so nothing unexpected lands in your home directory
Don't Accept an Agent's Numbers and Citations As-Is — A Verification Gate Built on a Dedicated Auditor Subagent
A design that verifies every number and citation in an agent-generated summary using a separate subagent before accepting it — with working TypeScript for deterministic recomputation and fail-closed source matching.
When Claude Science was announced, the part that stayed with me wasn't the number of new skills. It was the multi-stage shape: a coordinating agent calls specialist agents, and then a dedicated agent verifies the citations and calculations. Treating verification as an independent role, separate from generation, felt like the important idea.
As an indie developer, I run automated jobs for several sites on my own. One morning a generated metrics summary said "+18% week over week," but when I added up the raw numbers by hand, the real figure was +8%. Models produce plausible numbers and plausible-looking citations with unsettling fluency. And when a summary quietly drifts from the underlying data, no one notices as long as they're only reading the summary. Since that morning I've distrusted the very structure of "trusting an artifact's numbers and citations inside the same flow that produced them."
This article builds the missing piece with working code: a pre-acceptance gate that separates generation from verification, recomputes numbers deterministically, matches citations against the source text, and rejects the entire artifact if even one claim fails.
Why you must not verify "as a continuation of generation"
The failure happens when you ask the generating model itself, "Is this correct?" Self-checking inside the same context and the same train of thought leads the model to treat the numbers it just produced as a correct premise, so it overlooks the drift. It's like proofreading your own draft, alone, right after writing it.
The value of an independent verifier comes down to three things.
First, context isolation. The verifier takes only the artifact and the primary data and sources as input; it inherits none of the generation-time reasoning. Second, deterministic judgment. Numbers are recomputed from raw data by a function, not re-confirmed by a language model. Third, fail-closed. A claim that cannot be verified is treated as failing, not as "probably fine," and a single unpassable claim stops the whole artifact.
Extract claims at the right granularity (a claim ledger)
You cannot verify a free-form summary directly. First, extract the smallest verifiable units — numeric claims and citation claims — as structured data. The generating agent must emit this "claim ledger" alongside the summary, every time.
The key point is that value is stored as "the value the model claimed." The verifier does not trust this value; it later compares it against a figure it computes itself. The ledger isn't an appendix to the artifact — it is the input to verification.
✦
Thank you for reading this far.
Continue Reading
What follows includes implementation code, benchmarks, and practical content we hope you'll find useful. This site runs without ads — server and development costs are supported entirely by members like you. If it's been helpful, we'd be truly grateful for your support.
WHAT YOU'LL LEARN
✦A number-verification function that recomputes each claimed value deterministically from raw data, with relative tolerance
✦A fail-closed citation check that normalizes quoted text and confirms it actually exists in the cited source
✦How to split work between a dedicated auditor subagent and deterministic checks, rejecting the whole artifact if any single claim fails
Secure payment via Stripe · Cancel anytime
✦
Unlock This Article
Get full access to the rest of this article. Buy once, read anytime. This site is ad-free — your support goes directly toward keeping it running.
Recompute numbers with a function, never ask the model
The whole point of numeric verification is to route it around the language model entirely. Register, per metric, a function that derives the answer uniquely from raw data, and compare it against the model's claim.
The "+18% that was really +8%" from the opening fails instantly here: recomputing wowChangePct catches it. The relative tolerance exists so that rounding and display-digit differences don't fail; but the default is deliberately narrow at 0.5%, so any meaningful drift is caught.
Returning ok: false for an unregistered metric is the heart of fail-closed. You lean toward "cannot verify = do not pass," not "no verifier function = safe."
Match citations by checking the quote exists in the source
Citation verification, too, must not ask the model "is this quote correct?" Instead, confirm — after normalization — that the quoted string actually exists inside the designated source snippet.
Normalization is there because models tend to alter punctuation and bracket widths slightly when quoting. On the other hand, a too-short quote (under 8 characters) would hit almost any source by coincidence, so it fails on purpose. Again: "cannot match = do not pass."
Use the auditor subagent only where determinism can't reach
Numbers and citations can be crushed deterministically as above, but "did the summary quietly slip in a number or source that isn't in the ledger?" is hard to measure with string matching alone. Hand only that part to a dedicated auditor subagent. Narrowing its role minimizes the surface you leave to model judgment.
In Claude Code, place a dedicated auditor subagent under .claude/agents/ and invoke it as an independent process that carries none of the generation context.
If you wire this from the SDK instead, the key is to restrict the input to just the summary and the ledger — never pass the raw data or the generation-time prompt.
A light model suffices because this audit isn't a fresh judgment — it's a diff against the ledger.
Bundle everything into one gate (Before / After)
Finally, combine number checks, citation checks, and the leakage audit into a function that rejects the whole artifact if any one of them fails. First, the tempting "publish as-is" version.
Change it so that only artifacts that pass verification ever reach publish.
The difference between Before and After isn't a single added line — it's the inversion of the premise: "an artifact is not trusted by default." publish is only ever called from an artifact that passed the gate.
Small judgments that paid off in practice
After running this shape for a few months, what helped wasn't the flashy machinery but the small decisions in the details.
The rejection log, in particular, later tells you which metrics drift most often. In my case, difference metrics like week-over-week were the most error-prone, and tightening the tolerance just there let me catch nearly all of the quiet drift.
Speed and fluency of generation guarantee nothing about correctness. That's exactly why you place, somewhere apart from generation, a plain checkpoint: recompute the numbers, go back to the source for citations, and pass nothing that lacks support. It isn't glamorous, but the longer I run things unattended, the more this single gate has saved me. I hope it gives fellow builders handling agent outputs a foothold for their own design.
Share
Thank You for Reading
Claude Lab is ad-free, supported entirely by members like you. We publish practical guides daily with implementation code, benchmarks, and production-ready patterns. If you've found it useful, we'd love to have you on board.
