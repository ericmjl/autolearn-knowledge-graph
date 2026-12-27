---
type: "source-note"
title: "Notes on: More Is Not More: What Matters for Opinion Diversity in LLM Simulations?"
raw: "more-is-not-more-what-matters-for-opinion-diversity-in-llm-simulations"
url: "https://arxiv.org/html/2607.20429"
created_at: "2026-12-27T20:03:24Z"
updated_at: "2026-12-27T20:03:24Z"
---

# Notes on: More Is Not More: What Matters for Opinion Diversity in LLM Simulations?

- Source: [[more-is-not-more-what-matters-for-opinion-diversity-in-llm-simulations]]
- Link: <https://arxiv.org/html/2607.20429>

## What it says

A factorial audit of LLM opinion diversity across input conditioning (persona depth, five levels) and interaction architecture (single-call, multi-turn self-prompting, multi-agent discussion), run on 100 real-user open-ended questions across 7 chat models with 19 conditions. Diversity does not scale along any single axis: persona detail saturates early, architectures cover non-overlapping opinion regions, and low-cost shortcuts (temperature, diversity instructions) barely move the needle.

## Claims drawn from this source

- **A single-sentence occupation description captures most of the persona-conditioning gain.** The Basic-to-Mid comparison shows no consistent directional effect and an extremely small absolute difference (mean +0.004 MPD), so roughly 60 additional words of structured demographic information contribute almost nothing. On some models, adding demographic attributes reduces diversity.
- **Role can outperform more detailed persona levels.** The Role-only and Basic-only UCRs are both high and nearly symmetric, pointing to partial reallocation across opinion regions rather than monotonic expansion. Occupation labels may activate broad semantic distributions in training data, while additional demographic attributes trigger consistency constraints or stereotypical narrowing.
- **Multi-turn and multi-agent architectures cover largely non-overlapping opinion regions.** After baseline calibration (split-half UCR approximately 30%), the excess UCR between Multi-Turn and Multi-Agent reaches approximately 50%, meaning roughly half of the opinion clusters in each architecture are genuinely absent from the other. Combining both architectures and merging outputs grants broader coverage than optimizing either one.
- **Low-cost tricks produce negligible effects compared to structured persona design.** Enhanced Prompt, Demographic Cueing, High Temperature, and Trait Assignment all produce only marginal effects relative to the None baseline; a single-sentence Role description yields approximately 2.5 times the MPD gain of the best low-cost strategy.
- **Persona gains are similar in dispersion across architectures but diverge in category richness.** The MPD gain from persona conditioning (None to Pro) is +13.6% in Single-Call, +11.5% in Multi-Turn, and +11.9% in Multi-Agent. Yet the rarefied category-count gain nearly doubles under Multi-Turn (+82%), rises roughly half under Single-Call (+46%), and is almost absent under Multi-Agent (+15%).
- **Persona breadth outperforms persona depth for coverage.** Expanding from 5 to 20 personas yields only small or negligible alpha-diversity gains, but partitioning 20 same-depth personas into four groups reaches between-group UCR of 59-82%, roughly three-quarters of the opinion categories in each group absent from the others.
- **The audit protocol is reproducible with validated opinion extraction.** The evaluation uses DeepSeek v3.2 opinion extraction (temperature 0) with three reliability checks: stability mean semantic Jaccard 0.948 across 3 extracts, 98.2% strict precision human-annotated (398 opinions), and extractor independence Spearman rho 0.986 on a 20-question subset re-extracted with Kimi K2.5.
