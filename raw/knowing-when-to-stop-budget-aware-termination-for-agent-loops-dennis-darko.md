---
type: "raw-source"
title: "Knowing when to stop: budget-aware termination for agent loops | Dennis Darko"
url: "https://dennisdarko.org/research/budget-aware-termination-agent-loops/"
url_aliases: []
url_sha256: "759e59ac9f2a0047"
fetched_at: "2026-12-26T11:02:13Z"
fetch_status: "ok"
added: "2026-12-26T11:02:13Z"
---

# Knowing when to stop: budget-aware termination for agent loops | Dennis Darko

- What this is: Web page from Dennis Darko, by Dennis Darko, dated 2026-10-30.
- Topics it supports: [[Loop engineering]]
- Why you kept it: What budget and termination conditions stop subagent loops once filesystem handoffs make state cheap to share?
- Link: <https://dennisdarko.org/research/budget-aware-termination-agent-loops/>

---

Motivation
Every agent I have built has a line like max_steps = 30. The number is chosen once, by feel, and rarely revisited. It is a blunt instrument. On easy tasks the agent finishes in four steps and the limit never matters. On hard tasks the agent often knows nothing useful after step ten, yet keeps calling tools until step thirty, spending money and time on a trajectory that was lost long ago. Occasionally the reverse happens: the agent was one test run away from a fix when the limit cut it off.
Stopping also matters for the user. An agent that stops and says "I could not complete this; here is what I tried and where I got stuck" is far more useful than one that returns a confident wrong answer, and far cheaper than one that loops until timeout. Handing off well is a skill.
Statistics has a long tradition of deciding when to stop collecting evidence. Wald (1945) introduced sequential tests that stop as soon as the evidence is strong enough, using fewer samples on average than fixed designs. Machine learning has studied adaptive computation, where a model learns how many steps to spend on each input (Graves, 2016). Recent work on test-time compute shows that the value of extra computation depends strongly on problem difficulty (Snell et al., 2024), and that reasoning models can spend many tokens on easy problems for little benefit (Chen et al., 2024). Agents have not been studied this way, even though their loops are where most of their cost goes.
This proposal pairs with "Cost-aware model routing for tool-using agents under quality constraints": routing decides which model takes each step, and termination decides whether to take another step at all. The loop and premature-answer categories from "A failure taxonomy for tool-using agents from execution traces" define the failures that a good stopping policy should prevent.
Research questions
- RQ1. In open-weight agent trajectories on public benchmarks, what share of total cost is spent on tasks that ultimately fail, and how does the estimated probability of eventual success change as a function of step count and observable progress signals?
- RQ2. Do learned stopping policies achieve higher utility (success value minus cost) than fixed step limits, token budgets, loop detectors and prompted self-assessment, at matched or better task success?
- RQ3. When a policy chooses to hand off rather than submit, are its handoffs well calibrated (that is, would continuing truly have failed), and does a structured handoff summary help a human or a stronger model finish the task with less effort?
Background and related work
Agent loops. ReAct established the interleaving of reasoning and tool actions that most agent loops still follow (Yao et al., 2023). Reflexion added self-reflection across trials to recover from failures (Shinn et al., 2023), and Self-Refine iterated generation and self-feedback within a single task (Madaan et al., 2023). These methods add steps; none provides a principled rule for when further steps stop paying off. Huang et al. (2024) found that LLMs often fail to improve their reasoning through self-correction without external feedback, and sometimes make it worse, which suggests that "keep reflecting" is not a safe default.
Adaptive computation and test-time compute. Adaptive Computation Time let recurrent networks learn a halting probability per step (Graves, 2016). Snell et al. (2024) showed that the best way to spend test-time compute depends on difficulty, and that adaptive allocation can beat a fixed allocation. Chen et al. (2024) documented overthinking in reasoning models on simple problems. Self-consistency improves answers by sampling several reasoning paths and voting (Wang et al., 2023); the agreement among samples is also a natural stopping signal.
Knowing what you know. Kadavath et al. (2022) found that language models can be reasonably calibrated about whether their answers are correct in some settings, and can be trained to predict whether they know an answer. If similar self-assessment works inside agent loops, it is a cheap stopping signal; if it does not, the agent needs external evidence such as test results.
Sequential decisions under budgets. Wald's sequential probability ratio test (Wald, 1945) is the classic model for stopping when evidence is sufficient. Kapoor et al. (2024) argued that agent evaluations must report cost, and showed that simple baselines with retries can be competitive when cost is ignored, which makes stopping policies part of any honest comparison.
Benchmarks. SWE-bench provides real repository issues with test-based verification (Jimenez et al., 2024). τ-bench measures tool-agent-user interaction with repeated trials (Yao et al., 2024). HotpotQA offers multi-hop questions that a search agent can answer in a handful of steps (Yang et al., 2018).
Proposed approach
Formulation. At each step t, the controller observes the agent state s_t and chooses an action: continue, submit, or hand off. Submitting a correct solution yields value V; submitting an incorrect one yields a penalty P, reflecting the cost of a confident wrong answer; handing off yields a smaller value H, reflecting that a human can continue from a good summary. Each step costs c_t, measured in tokens and wall time. The objective is expected utility. The optimal policy continues while the expected gain from another step exceeds its cost. Values V, P and H are set by scenario, and results are reported across a range of ratios so that readers can pick the setting that matches their product.
Trajectory logging. Agents built on a common scaffold run open-weight models on the benchmarks without an artificial early cutoff, up to a generous ceiling, so that we observe what would have happened if they had continued. Each task is run several times.
Progress features. At each step: step index and cumulative tokens; number of distinct tools and arguments used; repetition of recent actions or near-duplicate observations; tool error count; for SWE-bench, whether tests were run and how many passed; agreement among a small number of sampled candidate answers; and the model's own stated confidence when asked.
Success estimation. A discrete-time survival model, with success as the event, estimates the probability that the trajectory will eventually succeed given the features so far. This gives a direct estimate of the expected value of continuing.
Policies compared.
Handoff summaries. When a policy hands off, the agent writes a structured summary: goal, steps tried, evidence gathered, current hypothesis and the blocking issue. For RQ3, we test whether these summaries help a stronger model, and in a small pilot, human developers, finish the task.
Planned experiments and evaluation
Datasets and environments. SWE-bench Lite with an SWE-agent style interface, τ-bench retail and airline, and HotpotQA with a search tool. These span long, medium and short horizons.
Metrics.
Early-stop regret is measurable because trajectories are logged past the point where each policy would have stopped.
Analysis. Policies are trained on one split of tasks and evaluated on another. Utility curves across V, P and H scenarios show where each policy dominates. Bootstrap confidence intervals over tasks are reported for every comparison. RQ1 is answered descriptively from the logged trajectories with survival curves by benchmark and model.
Human pilot for RQ3. A small number of volunteer developers will attempt SWE-bench Lite tasks after a handoff, with and without the structured summary, in a counterbalanced design. Time to resolution and success are recorded. This pilot is exploratory and will be framed as such.
What counts as a result. A positive result is a learned policy that reduces wasted cost substantially at equal success relative to a tuned fixed limit, with low early-stop regret and calibrated handoffs. If a well-tuned fixed limit is hard to beat, that is a useful negative result: it would mean the information needed to stop well is not visible in the trace, and stopping should rely on external verifiers.
Threats to validity
Construct validity. Utility depends on V, P and H, which differ by product. Reporting across ranges, rather than choosing one setting, avoids hiding this choice.
Internal validity. Logging trajectories to a high ceiling changes nothing about the agent's behavior, but the agent's own awareness of a budget might change it. A secondary condition tells the agent its remaining budget, to measure whether budget awareness alone changes behavior.
External validity. Benchmarks with automatic verification make success easy to define. Many real tasks lack a verifier, so self-assessment signals matter more there; our analysis will report results with and without verifier features.
Statistical validity. Survival models can overfit to benchmark-specific patterns. Cross-benchmark evaluation (train on one, test on another) will measure transfer honestly.
Ethics and responsible research
The main experiments use public benchmarks and open-weight models. The human pilot in RQ3 involves people, so it will begin only after research ethics board approval. Participants will give informed consent, may withdraw at any time without penalty, and will be told that the tasks are drawn from public repositories. We will collect only task timing, success and optional short comments, store data without names, and delete raw screen or session logs after analysis. Better stopping also has an environmental benefit through reduced compute, which we will report.
Expected contributions
- A formulation of agent termination as a budgeted optimal stopping problem with three actions: continue, submit and hand off.
- A trajectory dataset logged past typical cutoffs, which allows measurement of early-stop regret for any future policy.
- A comparison of heuristic, prompted, sequential and learned stopping policies on utility, cost and success across three horizons.
- Evidence on structured handoffs, connecting agent design to the human-in-the-loop practices that matter for the guided work studied in "Separating unaided from guided performance in authentic technical assessments".
Timeline
References
Chen, X., Xu, J., Liang, T., He, Z., Pang, J., Yu, D., Song, L., Liu, Q., Zhou, M., Zhang, Z., Wang, R., Tu, Z., Mi, H., & Yu, D. (2024). Do NOT think that much for 2+3=? On the overthinking of o1-like LLMs. arXiv preprint. https://arxiv.org/abs/2412.21187
Graves, A. (2016). Adaptive computation time for recurrent neural networks. arXiv preprint. https://arxiv.org/abs/1603.08983
Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., & Zhou, D. (2024). Large language models cannot self-correct reasoning yet. In Proceedings of the Twelfth International Conference on Learning Representations (ICLR). https://arxiv.org/abs/2310.01798
Jimenez, C. E., Yang, J., Wettig, A., Yao, S., Pei, K., Press, O., & Narasimhan, K. (2024). SWE-bench: Can language models resolve real-world GitHub issues? In Proceedings of the Twelfth International Conference on Learning Representations (ICLR). https://arxiv.org/abs/2310.06770
Kadavath, S., Conerly, T., Askell, A., Henighan, T., Drain, D., Perez, E., Schiefer, N., Hatfield-Dodds, Z., DasSarma, N., Tran-Johnson, E., Johnston, S., El-Showk, S., Jones, A., Elhage, N., Hume, T., Chen, A., Bai, Y., Bowman, S., Fort, S., . . . Kaplan, J. (2022). Language models (mostly) know what they know. arXiv preprint. https://arxiv.org/abs/2207.05221
Kapoor, S., Stroebl, B., Siegel, Z. S., Nadgir, N., & Narayanan, A. (2024). AI agents that matter. arXiv preprint. https://arxiv.org/abs/2407.01502
Madaan, A., Tandon, N., Gupta, P., Hallinan, S., Gao, L., Wiegreffe, S., Alon, U., Dziri, N., Prabhumoye, S., Yang, Y., Gupta, S., Majumder, B. P., Hermann, K., Welleck, S., Yazdanbakhsh, A., & Clark, P. (2023). Self-Refine: Iterative refinement with self-feedback. In Advances in Neural Information Processing Systems 36 (NeurIPS). https://arxiv.org/abs/2303.17651
Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K., & Yao, S. (2023). Reflexion: Language agents with verbal reinforcement learning. In Advances in Neural Information Processing Systems 36 (NeurIPS). https://arxiv.org/abs/2303.11366
Snell, C., Lee, J., Xu, K., & Kumar, A. (2024). Scaling LLM test-time compute optimally can be more effective than scaling model parameters. arXiv preprint. https://arxiv.org/abs/2408.03314
Wald, A. (1945). Sequential tests of statistical hypotheses. The Annals of Mathematical Statistics, 16(2). https://doi.org/10.1214/aoms/1177731118
Wang, X., Wei, J., Schuurmans, D., Le, Q., Chi, E., Narang, S., Chowdhery, A., & Zhou, D. (2023). Self-consistency improves chain of thought reasoning in language models. In Proceedings of the Eleventh International Conference on Learning Representations (ICLR). https://arxiv.org/abs/2203.11171
Yang, Z., Qi, P., Zhang, S., Bengio, Y., Cohen, W. W., Salakhutdinov, R., & Manning, C. D. (2018). HotpotQA: A dataset for diverse, explainable multi-hop question answering. In Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing (EMNLP). https://aclanthology.org/D18-1259
Yao, S., Shinn, N., Razavi, P., & Narasimhan, K. (2024). τ-bench: A benchmark for tool-agent-user interaction in real-world domains. arXiv preprint. https://arxiv.org/abs/2406.12045
Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2023). ReAct: Synergizing reasoning and acting in language models. In Proceedings of the Eleventh International Conference on Learning Representations (ICLR). https://arxiv.org/abs/2210.03629
