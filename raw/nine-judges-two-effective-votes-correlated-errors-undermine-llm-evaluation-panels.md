---
type: "raw-source"
title: "Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels"
url: "https://machinelearning.apple.com/research/correlated-llm-evaluation-panels"
url_aliases: []
url_sha256: "b0836bba31f3b46a"
fetched_at: "2026-12-10T16:01:47Z"
fetch_status: "ok"
added: "2026-12-10T16:01:47Z"
---

# Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels

- What this is: Web page from Apple Machine Learning Research, dated 2026-08-19.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: How to detect two judges that share a correlated failure mode, when both pass deterministic checks?
- Link: <https://machinelearning.apple.com/research/correlated-llm-evaluation-panels>

---

Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels
AuthorsGuneet Kohli
LLM-as-a-judge panels aggregate votes from multiple models, with the expectation that diverse models yield more reliable evaluations. We develop a framework to measure the true informational value of such panels and quantify how far their reliability falls short of the independent-voting ideal. Testing a panel of 9 frontier LLMs from 7 model families on three natural language inference datasets (each with 100 human annotations per item), we find that the 9 judges effectively provide only about 2 independent votes’ worth of information. Roughly three-quarters of the panel’s nominal independence is lost because the models make the same mistakes on the same items. The consequences are stark: the panel’s actual accuracy falls 8–22 percentage points short of what independent voting would achieve, and the best single judge matches or outperforms the full panel across all conditions. Neither adding more judges nor using smarter aggregation algorithms helps — established methods close at most 11% of this gap, even with access to the correct answers. We quantify these findings using the Kish effective sample size (n_eff) and a Condorcet null model, and show the deficit is robust across prompt variants, temperatures, chain-of-thought reasoning, and a pairwise preference task (RewardBench). The bottleneck is correlated judges, not the aggregation algorithm, implying that scaling up panels cannot substitute for genuinely independent evaluation.
Evaluating the Evaluators: Investigating LLM Judges for Personalized Writing Style Assessment
November 10, 2026research area Human-Computer Interaction, research area Methods and AlgorithmsWorkshop at NeurIPS
This paper was accepted at the Can We Trust AI Evaluation? Workshop at NeurIPS 2026.
We evaluate how good large language model (LLM) judges are for personalized writing tasks. This is important when a user’s preferred writing style is known (e.g., “upbeat”) and an LLM judge is used to evaluate whether generated text adheres to this preference. We examine how the writing task, the combination of generator and judge LLM, the evaluation objective,…
Examining Human-Like Behaviors in LLMs: A Multi-Dimensional Analysis of Model Behaviors, User Factors, and System Prompts
August 19, 2026research area Data Science and Annotation, research area Human-Computer Interaction
Large language models (LLMs) exhibit a wide range of human-like behaviors, from expressing thoughts and emotions, to engaging in relationship-building with users, to refusing requests and maintaining boundaries. Despite their prevalence, researchers and practitioners lack methods and empirical insights to make informed decisions about when and what types of human-like behaviors LLMs should exhibit. To fill this gap, we present a multi-dimensional…
