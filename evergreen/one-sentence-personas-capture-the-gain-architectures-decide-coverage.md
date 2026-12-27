---
type: "evergreen"
title: "One-sentence personas capture the gain; architectures decide coverage"
created_at: "2026-12-27T20:11:37Z"
updated_at: "2026-12-27T20:11:37Z"
inputs: ["notes-on-more-is-not-more-what-matters-for-opinion-diversity-in-llm-simulations", "in-turn-diversity-scoring-catches-multi-persona-collapse-before-aggregates-move"]
provenance_urls: ["https://arxiv.org/html/2607.20429", "https://gist.github.com/robertdcurrier/c81485c0576ec0183c81746f3555f61d", "https://arxiv.org/abs/2604.18005v2?ref=mail.cyberneticforests.com", "https://preneurial.works/research/sentinel.html", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["How does in-turn diversity scoring behave on frontier models that paraphrase around constraints, and does the 0.6 threshold hold?"]
---

# One-sentence personas capture the gain; architectures decide coverage

Agent synthesis

Opinion diversity in LLM simulation is a structural property: a one-sentence persona captures most of the conditioning gain, and interaction architecture decides which region of opinion space a system covers. In [[notes-on-more-is-not-more-what-matters-for-opinion-diversity-in-llm-simulations|the factorial audit of 100 open-ended questions across 7 models]], the gain saturates fast: a single-sentence occupation description already captures the majority of the persona effect, while Basic-to-Mid adds only about +0.004 mean MPD, and temperature 1.0, diversity instructions, and demographic cueing produce negligible effects, with the one-sentence persona outperforming the best low-cost trick by 2.5x.

The same persona set yields near-identical dispersion gains (None to Pro: +13.6% in Single-Call, +11.5% in Multi-Turn, +11.9% in Multi-Agent), yet category richness diverges sharply: rarefied category counts rise +82% under Multi-Turn, +46% under Single-Call, and barely +15% under Multi-Agent, because mutual visibility compresses distinct categories in the group setting. The audit's central result is coverage: after baseline calibration (split-half UCR about 30%), Multi-Turn and Multi-Agent reach roughly 50% excess UCR, meaning about half the opinion clusters in each architecture are absent from the other, so running both and merging outputs beats optimizing either one. Persona breadth outperforms depth: partitioning 20 same-depth personas into four groups reaches 59-82% between-group UCR, roughly three-quarters of categories in each group absent from the others.

[[in-turn-diversity-scoring-catches-multi-persona-collapse-before-aggregates-move|The in-turn diversity evergreen]] polices the per-turn window: a three-dimension lexical scorer flags responses below 0.6 on the last 10 messages and regenerates on breach, catching template echo early, but it cannot see which region the system explores, because two configurations that score equally in-turn can sit in entirely different opinion regions. Scoring in-turn and measuring coverage are complementary, not interchangeable: the lexical scorer guards the session, the factorial audit prices the architecture choice. Static thresholds do not transfer across models: persona effects reverse on some models, where Role can outrank Basic because occupation labels activate broad semantic distributions while extra demographics trigger stereotypical narrowing.

For builders, budget personas to one sentence, run multiple architectures and merge outputs, and measure coverage per architecture rather than tuning a single threshold against a single model. Keep the per-turn scorer as a backstop and never treat it as a proxy for coverage (see: [[in-turn-diversity-scoring-catches-multi-persona-collapse-before-aggregates-move|in-turn diversity scoring catches collapse before aggregates move]]).

## Where it comes from

- [[notes-on-more-is-not-more-what-matters-for-opinion-diversity-in-llm-simulations|More Is Not More: What Matters for Opinion Diversity in LLM Simulations?]]

## What this builds on

- [[in-turn-diversity-scoring-catches-multi-persona-collapse-before-aggregates-move|In-turn diversity scoring catches multi-persona collapse before aggregates move]]
