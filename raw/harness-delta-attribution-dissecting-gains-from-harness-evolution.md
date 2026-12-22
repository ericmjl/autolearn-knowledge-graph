---
type: "raw-source"
title: "Harness-Delta Attribution: Dissecting Gains From Harness Evolution"
url: "https://www.alphaxiv.org/abs/2610.22466"
url_aliases: []
url_sha256: "48b22995a59b2471"
fetched_at: "2026-12-22T09:01:55Z"
fetch_status: "ok"
added: "2026-12-22T09:01:55Z"
---

# Harness-Delta Attribution: Dissecting Gains From Harness Evolution

- What this is: Web page from Alphaxiv, by Wenxuan Ding; Qin Lu; Changlong Yu; Sha Li; Shuowei Jin; Xin Liu; Zhenyu Shi; Greg Durrett, dated 2026-10-15.
- Topics it supports: [[Loop engineering]], [[Evals and agent quality]]
- Why you kept it: What happens to the dense held-out oracle role once a harness is frozen and reused across planners?
- Link: <https://www.alphaxiv.org/abs/2610.22466>

---

Submitted 15 Oct 2026
Harness-Delta Attribution: Dissecting Gains From Harness Evolution
Abstract
Harness evolution automatically optimizes the prompts, skills, tools, and orchestration code around a fixed-weight model, offering a way to improve agentic systems without updating model weights. The agent harness is iteratively optimized to achieve higher performance on the search set. But how much of this gain reflects benchmark-specific overfitting or additional inference-time compute, and how much may generalize beyond the search set? In this work, we introduce Harness-Delta Attribution (HDA), an evaluation protocol that dissects an evolution gain into artifact-driven overfitting, gains explained by test-time scaling, and the remainder, which gives an upper bound on residual generalizable improvement. We apply HDA to 11 executor models and three harness-evolution frameworks across math, coding, creativity, and agentic tasks. In 21 of these settings that show statistically significant search-set gains, we find that a large share of the improvement is explained by overfitting or test-time scaling. Specifically, among these 21 settings, overfitting and test-time scaling account for 54% and 14% of the gain on average; their combined share exceeds 50% in 14 settings. The residual and held-out transfer vary substantially across tasks, models, and frameworks. Importantly, search-set gains often fail to transfer to held-out tasks, and provide limited evidence that they will persist under practical distribution shifts. Moreover, validation-based signals are insufficient to prevent overfitting. These results motivate attribution-aware evaluation in future harness evolution research.
AI Overview
Imagine an agent asked to produce a diverse pool of useful answers, while the instructions, tools, and control flow around it are repeatedly revised to improve the pool. If the score goes up, what happened? The new setup may be a better way to use the model, or it may simply make more model attempts. The paper's move, called Harness-Delta Attribution (HDA), is to compare the evolved setup against the original given comparable inference compute, and against a version of the evolved setup with its detected benchmark-specific shortcuts disabled. The finding is that a large share of apparent progress comes from exploiting benchmark structure and from buying more attempts, not from discovering a more effective fixed-budget design.
What the score increase contains
A harness is everything around a fixed-weight executor model other than the weights: prompts, tools, skills, memory, and orchestration. In harness evolution, a proposer uses task results, often with execution traces, to revise these parts. Candidates are selected for a higher score on a search set, so the score difference alone does not say why a candidate improved.
HDA turns this into a controlled comparison. The compute-matched baseline keeps the original harness but scales its inference budget to match the evolved harness; the gain it recovers is test-time scaling. The neutralized evolved harness keeps unrelated changes but disables detected benchmark-specific shortcuts; the score drop from evolved to neutralized is overfitting. What remains between the neutralized harness and the compute-matched baseline is a residual. With \(S\) denoting score:
\(T = S(\text{compute-matched baseline}) - S(\text{baseline})\)
\(O = S(\text{evolved}) - S(\text{neutralized evolved})\)
\(G = S(\text{neutralized evolved}) - S(\text{compute-matched baseline})\)
The raw components sum to the observed gain. A paired bootstrap significance test comes first: search-set gains that are not significant are treated as within noise and receive no attribution. Human reviewers approve the compute-matching procedure and the neutralization intervention. The bounds matter: \(O\) is a lower bound on overfitting, since hidden or entangled shortcuts may survive neutralization, and \(G\) is an upper bound on generalizable improvement, not evidence of transfer.
Across the 21 settings with statistically significant search-set gains, the normalized overfitting and test-time-scaling shares average 54% and 14%, and together they exceed half the gain in 14 settings. These are averages of attributed shares, not a pooled score. The pattern varies by benchmark: overfitting dominates ALFWorld and LiveMath, test-time scaling dominates CREATE, and SWE-bench shows a larger residual. The benchmarks use different task scores, so there is no shared accuracy metric.
CREATE gives a representative case. For Claude Haiku 4.5, the search-set gain is +37.9 Creative Utility (CU), a metric that rewards larger pools of valid, diverse answers. A baseline scaled to the evolved harness's inference budget recovers 49% of that gain. That is a share of the score gain, not a 49% saving in time, attempts, or money, and the 20 calls per item belongs to the Meta-Harness CREATE example, not to every setting.
A held-out score is not the whole answer
Held-out tests measure transfer directly, but search and held-out splits can share construction or artifacts. Excluding ALFWorld, held-out gain was smaller than search-set gain in 13 of 15 settings and under half of it in eight; in four settings the evolved harness scored below baseline on the held-out set. Validation-based selection, tried in 16 Meta-Harness settings, raised held-out scores in 10 and lowered them in six, and in 14 of 16 the validation-selected harness's held-out gain stayed below the search-selected harness's search gain. Validation helps in some cases without reliably closing the gap.
ALFWorld shows why held-out success can still mislead. Its held-out gains can sit close to search gains, yet HDA attributes 89% of its average harness-evolution gain to overfitting. One Meta-Harness run on Qwen3.5-0.8B used object-location priors and fixed task recipes, made no LLM calls, and reached 100% search-set success. The authors suggest a strong proposer can encode knowledge of this familiar simulator in a procedure that works across its splits. That is their interpretation; it does not show how the controller would fare in unfamiliar environments.
Figure 4 shows the held-out pattern across settings.
Score the mechanism
HDA asks where a gain came from; held-out tests ask a separate question about transfer. The residual remains an upper bound, so neither guarantees a reusable improvement. The authors recommend pairing attribution with held-out evaluation and using benchmarks with fewer exploitable artifacts and meaningful distribution shifts.
Audio
Audio summary
Generate an ~8 minute deep dive into this paper's concept and methodology.
