---
type: "raw-source"
title: "Run a tiny judge model on live production traffic"
url: "https://mindpattern.ai/s/2026-07-02-run-a-tiny-fine-tuned-judge-on-live-production-traffic"
url_aliases: []
url_sha256: "149105a322c76eae"
fetched_at: "2026-12-22T04:02:39Z"
fetch_status: "ok"
added: "2026-12-22T04:02:39Z"
---

# Run a tiny judge model on live production traffic

- What this is: Web page from MindPattern, dated 2026-07-02.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: What is the per-call scoring cost at which cohort evals become cheaper than gating significant changes, and which scorer classes reach it?
- Link: <https://mindpattern.ai/s/2026-07-02-run-a-tiny-fine-tuned-judge-on-live-production-traffic>

---

Fetching from the wire…
Public story · 2026-07-02 · high
Galileo's roughly 440-million-parameter Luna model scores production responses in milliseconds, catching quality drops before a weekly review would.
Why now: The push comes as more production LLM features ship without any live monitoring layer to catch drift between scheduled evals.
Small fine-tuned models can judge live LLM output instead of waiting for a weekly offline review, per a guide featuring Galileo's Luna model. Luna runs at roughly 440 million parameters, a fraction of a frontier model's size. It scores each response in milliseconds, at a fraction of what a frontier-model judge would cost.
Wire a model like Luna to a random sample of live traffic. A regression that would otherwise wait for the next scheduled review gets flagged the moment it ships.
The catch is that a judge model is only as good as the threshold behind it. Set the bar too loose and drift slides through anyway. Set it too tight and every noisy edge case pages someone. The guide frames Luna as a monitor wired to random sampling. Picking a fast model is the easy part; deciding what counts as a miss is the real work.
If you're running anything customer-facing on an LLM, a once-a-week eval doesn't catch what breaks on a Tuesday. A cheap judge model watching live traffic fixes that, but only for teams willing to tune the threshold instead of trusting the default.
Each link below shares sources, entities, or timing with this story.
The reason your LLM-judged eval suite can't gate a deploy isn't that the judge is wrong. It's that the judge is inconsistent, and LangChain published the measurement on September 20. They evaluated a weather agent across five scenarios, comparing a small decision model against...
GitHub's changelog carries separate entries for all of them on September 22. Frontier models now reach Copilot within hours of a vendor launch. The lab APIs' 40-50% price cuts don't reach Copilot users until GitHub changes its premium-request multipliers, which the entries don...
GitHub published Project HydraFusion on September 4. Spotify published Portal on September 3. CodeRabbit published its Astra evaluation on September 4. None of them coordinated, and all three are the same argument. HydraFusion is a Copilot research preview that treats workflow...
GPT-5.6 Luna went to $0.20 input / $1.20 output per million tokens on July 30. That's an 80% cut. Terra dropped 20%. Luna's input now undercuts Gemini 3.1 Flash-Lite ($0.25/$1.50) and sits at one-fifth of Claude Haiku 4.5's $1 input. Simon Willison covered the announcement and...
Four frontier models. Five sealed engineering problems. The result everybody will quote is that Claude Fable 5 won. The result that should actually change how you work is buried three-quarters down the page. JuliaHub published an evaluation on July 30 running four frontier mod...
July 9, across VS Code, Visual Studio, Copilot CLI, the cloud agent, github.com, GitHub Mobile, JetBrains, Xcode, and Eclipse. Sol is the high-reasoning tier at $5/1M in, $30/1M out, gated to Pro+/Max/Business/Enterprise. Terra is the balanced default at $2.50/$15. Luna is fas...
MindPattern daily
One email a day at 7 AM. Sources and a take on every story. Unsubscribe anytime.
