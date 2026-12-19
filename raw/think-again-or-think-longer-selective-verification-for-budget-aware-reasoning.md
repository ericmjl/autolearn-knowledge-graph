---
type: "raw-source"
title: "Think Again or Think Longer? Selective Verification for Budget-Aware Reasoning"
url: "https://arxiv.org/html/2606.19808"
url_aliases: []
url_sha256: "81ffa6b0c0068e71"
fetched_at: "2026-12-19T21:01:29Z"
fetch_status: "ok"
added: "2026-12-19T21:01:29Z"
---

# Think Again or Think Longer? Selective Verification for Budget-Aware Reasoning

- What this is: Web page from arxiv.org, by Chen et al, dated 2012-10-03.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: Selective verification: when re-checking beats the first answer, relates to question 2 (selection vs generation)
- Link: <https://arxiv.org/html/2606.19808>

---

Think Again or Think Longer?
Selective Verification for Budget-Aware Reasoning
Abstract
Test-time reasoning is increasingly used as a serving-time control knob, but extra reasoning is not uniformly valuable: it can repair failed attempts, waste compute on already-correct answers, or introduce harmful answer changes. We study this as a deployment allocation problem rather than a new-verifier problem. We introduce SeVRA, Selective Verification for Reasoning Allocation, a serving-layer controller that decides whether to preserve a frozen solver’s initial answer or invoke active verification. Using a frozen Qwen3-4B solver, we log intervention outcomes and train recoverability-aware gates from serving-visible attempt state. On MATH500, selective verification reaches 76.3% accuracy, compared with 75.5% for always verifying, while reducing post-generation tokens by 26.8% and harmful flips from 2.2% to 1.0%. However, an 8,192-token initial solve reaches 76.0% accuracy with 28% fewer total model tokens, showing that selective recovery is useful but not the best tested cost frontier. In frozen transfer to GSM8K, the selective policy verifies only 3.0% of examples, improves accuracy from 93.4% to 94.5%, and reduces verification tokens by 91.2% relative to always verifying; again, a longer initial solve matches its accuracy with fewer realized tokens. On CommonsenseQA, always-on verification hurts, while Self-Consistency@5 improves accuracy at about five times the realized token cost. The resulting deployment rule is: tune the initial budget first, then use selective recovery when explicit checks, bounded retries, auditability, or regression-risk control matter.
1 Introduction
Inference-time reasoning is increasingly treated as a controllable serving resource. With more tokens or model calls, a system may continue a solution, sample alternatives, critique an answer, or actively verify it. These actions can repair failures, but they also add latency and cost. They can also be unsafe: a second pass may revise a correct answer into an incorrect one (Huang et al., 2024).
This creates a deployment question: after observing an initial attempt, should the system accept it or spend another call? The answer is not determined by difficulty alone. A difficult problem may already have a correct answer, while an easier problem may have an incomplete or truncated attempt. What matters is whether the current attempt is recoverable by a specific intervention.
We study recoverability-aware selective reasoning and introduce SeVRA, a lightweight serving-layer controller that decides when a model should preserve its initial answer or “think again.” SeVRA uses the problem, base attempt, and runtime-observable signals to predict whether active verification is likely to help. Active verification asks the same frozen solver to construct candidate-specific checks and change the answer only when those checks fail. We compare this policy against accepting the base answer, continuing the attempt, always verifying, and allocating a larger initial token budget. The solver and intervention prompts remain frozen throughout.
Our results show that selective verification is useful, but not a universal compute optimizer. On MATH500 (Hendrycks et al., 2021; Lightman et al., 2024), SeVRA is the strongest tested post-generation policy, improving over always verifying while reducing verification tokens and harmful flips. In frozen transfer to GSM8K (Cobbe et al., 2021), it verifies only a small fraction of examples, improves over the short-base solver, and eliminates observed harmful flips. However, on both math benchmarks, a longer initial solve reaches the same accuracy region with fewer realized model tokens. Thus, the practical rule is to tune the initial reasoning budget first, then use selective recovery when explicit verification, bounded retries, or answer-change auditing matters. A CommonsenseQA (Talmor et al., 2019) diagnostic further shows that the best inference-scaling action is workload-dependent: always-on verification hurts, while self-consistency helps only at substantially higher token cost (Wang et al., 2022).
Contributions.
We make four contributions:
- 1. 
We formulate post-generation reasoning as an intervention-specific serving decision, measuring helpful fixes, harmful flips, extra calls, and realized total model tokens.
- 2. 
We provide a budget-matched comparison of accepting, continuing, actively verifying, always verifying, and increasing the initial reasoning budget, showing why recovery controllers must be compared against tuned initial-budget baselines.
- 3. 
We show that selective active verification is the strongest tested post-generation recovery policy, but that longer initial reasoning is more compute-efficient on the tested math cost frontier.
- 4. 
We find that cheap serving-visible execution features nearly match QLoRA-trained 0.6B and 1.7B gates, making a lightweight feature gate the most attractive deployment option when its small accuracy gap is acceptable.
2 Related Work
Inference-time scaling and allocation.
Chain-of-thought prompting and self-consistency showed that additional inference computation can improve reasoning (Wei et al., 2022; Wang et al., 2022). Subsequent search and deliberation methods allocate computation across candidate reasoning paths, including Tree of Thoughts and language-agent tree search (Yao et al., 2023; Zhou et al., 2023). More recent work studies how to allocate test-time compute and when longer reasoning is preferable to other forms of inference scaling (Snell et al., 2024; Muennighoff et al., 2025). Closest in motivation, Solve-then-Learn-style methods formulate allocation as a cost-sensitive policy-learning problem (Zhai et al., 2026). We share this cost-aware view, but study a different control point: after observing an initial attempt, should a serving system spend a second post-generation call to verify or revise it? This makes budget-matched comparison against a longer initial solve central to our evaluation.
Verification, revision, and self-correction.
Outcome and process verifiers can guide answer selection, tree search, and step-level decisions (Cobbe et al., 2021; Lightman et al., 2024). PRM-guided inference uses step-level rewards to navigate reasoning (Ma et al., 2023), while LATTS and state-level selective verification adapt verifier effort across intermediate states (Uscidda et al., 2025; Qu, 2026). These methods are often more fine-grained than our setting, but they require additional verifiers, search state, or step-level serving control. In parallel, self-refinement and reflection methods revise outputs using model-generated feedback (Madaan et al., 2023; Shinn et al., 2023), and Socratic self-refinement decomposes responses into verifiable subquestions before revision (Shi et al., 2025). However, intrinsic self-correction can also fail or turn correct answers into incorrect ones (Huang et al., 2024). Our active-verification prompt is intentionally simple: the same frozen solver constructs candidate-specific checks, while the controller explicitly accounts for both helpful fixes and harmful flips.
Routing, uncertainty, and frozen-model serving.
Confidence, semantic uncertainty, and calibration support selective prediction and help decide when a model output should be trusted (Kadavath et al., 2022; Kuhn et al., 2023; Guo et al., 2017). Cost-aware LLM routing instead chooses among models or cascades (Chen et al., 2023; Ong et al., 2024). Recoverability-aware routing has also been studied in retrieval-heavy QA, where RASER predicts whether to escalate from a cheap one-shot RAG answer to more expensive multi-hop retrieval (Li et al., 2026). SEVRA routes among actions applied to the same frozen solver after its first attempt, so the key signal is not only uncertainty or difficulty, but whether the current attempt is recoverable under a specific intervention. Reasoning-specialized models such as DeepSeek-R1 show that post-training can produce stronger long-form reasoning (Guo et al., 2025); our work studies the serving problem that remains after such a model is chosen: whether to accept, verify, continue, sample, or allocate a larger initial budget for a particular request.
3 Problem Formulation
For an input problem \(x\), a frozen solver produces attempted solution \(s_{0}\), answer \(a_{0}\), and runtime metadata \(m_{0}\). The metadata includes completion reason, token counts, finalizer use, and task-level features available during serving. A controller chooses action \(z\) from:
Accept returns \(a_{0}\). Continue exposes the existing attempt and asks the solver to check and revise it. Active verification constructs candidate-specific checks before preserving or repairing the answer.
Let \(c_{0}\in\{0,1\}\) denote base correctness and \(c_{z}\) correctness after action \(z\). We define a helpful fix as
and a harmful flip as
A recoverability gate estimates whether active verification will yield a helpful fix from \((x,s_{0},m_{0})\), without access to the gold answer.
Cost accounting.
For each policy, we report accuracy, intervention rate, harmful-flip rate, action tokens, and total model tokens. Total model tokens include prompt and generation tokens for the base attempt and all invoked interventions. We separate configured maximum budgets from realized token use. This distinction is central: reducing verification calls does not establish overall efficiency if a different initial allocation reaches the same quality for less total compute.
4 Method
4.1 Logged Intervention Outcomes
We collect attempts from a frozen Qwen3-4B reasoning model (Yang et al., 2025). For each training example, the model first generates a base attempt. We then execute candidate post-generation actions and label whether each action repairs an incorrect answer or damages a correct one. Gold answers are used only for offline labels and evaluation; they are unavailable to the deployed gate.
We initially screen continuation, critique-and-repair, and active verification on 2,000 MATH training examples. Active verification achieves the best static accuracy and the best fix-to-flip trade-off (Appendix A), so it becomes the primary selective intervention. This screening step prevents the controller from being evaluated around an arbitrarily chosen action.
4.2 Active Verification
Active verification asks the frozen solver to construct and execute at least two candidate-specific checks before changing the answer. Checks may reconstruct the governing equations, test units and bounds, substitute the candidate answer, or solve through an independent route. The model is instructed to preserve the original answer if all checks pass and repair it otherwise. The exact prompt is provided in Appendix B.
4.3 Recoverability Gates
We compare three gate families:
- • 
Cheap feature gate: logistic prediction from observable task and execution features, including completion status, finalizer use, token count, estimated difficulty, verification need, and constraint density.
- • 
Qwen3-0.6B gate: a 4-bit QLoRA sequence classifier over the problem, base attempt, and observable features.
- • 
Qwen3-1.7B gate: the same classifier design at 1.7B parameters.
QLoRA reduces adaptation memory while leaving the base gate weights frozen (Dettmers et al., 2023). Each learned gate predicts whether active verification produces a helpful fix. Checkpoints are selected by development AUPRC, but the operating threshold is selected on the held-out MATH development split by downstream policy accuracy, breaking ties by lower action tokens. The selected checkpoint and threshold are frozen before MATH500 and GSM8K evaluation.
5 Experimental Setup
Models and benchmarks.
We use Qwen3-4B through Ollama as the frozen solver and intervention model (Yang et al., 2025); solver weights are never updated. Gate training uses Qwen3-0.6B and Qwen3-1.7B with 4-bit QLoRA. We construct recovery data from 2,000 MATH training examples (Hendrycks et al., 2021), split 80/20 by example for gate training and threshold selection. Evaluation uses the untouched 500-example MATH500 test set and all 1,319 GSM8K test examples (Cobbe et al., 2021). MATH-trained gates and thresholds transfer to GSM8K without fine-tuning or recalibration.
Budgets and evaluation.
The short-base solver receives a 4,096-token generation limit. Continuation and active verification each receive up to 4,096 additional generation tokens when invoked, while the long-base baseline receives an 8,192-token initial budget and no post-generation action. If a reasoning call does not expose a final answer, we use a non-reasoning finalizer with a 512-token limit. We report realized prompt-plus-generation model tokens, including finalizer calls, rather than configured maximums. Final answers are scored with exact matching and mathematical equivalence checking. The main selective row uses the 1.7B gate because it obtains the highest MATH500 accuracy, but we highlight the cheap-feature gate as the practical deployment default when avoiding an additional served classifier is more important than a 0.4-point MATH500 gain. We also report the 0.6B gate and simple heuristic routing baselines. Confidence intervals and significance tests use paired bootstrap resampling over evaluation examples.
6 Results and Analysis
6.1 Budget-Matched Results
Table 2 summarizes accuracy, extra calls, realized tokens, and harmful flips across all workloads. On MATH500, selective active verification is the strongest tested post-generation policy: it improves over selective continuation by 2.7 accuracy points under nearly identical total-token budgets, and compared with always verifying it is 0.8 points more accurate, reduces action tokens by 26.8%, and lowers harmful flips from 2.2% to 1.0%. The accuracy difference over always verifying is not statistically significant (\(p=.103\)), but the flip reduction is significant (\(p<.001\)). However, the long-base baseline reaches 76.0% accuracy, statistically comparable to selective verification, while using 28% fewer total tokens and no post-generation call. Thus, selectivity improves verification, but does not beat a better initial allocation on the tested math cost frontier.
The same pattern appears in frozen transfer to GSM8K. Selective verification checks only 3.0% of examples, improves accuracy by 1.06 points over always verifying (95% CI \([0.53,1.63]\), \(p<.001\)), reduces verification-action tokens by 91.2%, and eliminates observed harmful flips. Yet the long-base policy again reaches statistically indistinguishable accuracy (selective minus long: \(-0.08\) points, 95% CI \([-0.91,0.80]\), \(p=.899\)) with 178 fewer realized tokens per example. The larger configured budget reduces truncation and finalizer overhead enough to lower realized cost, showing why maximum-token settings are capacity limits rather than direct cost measures.
6.2 Cost Frontier and Workload Shift
Figure 2 visualizes the cost–accuracy trade-off. On the math benchmarks, selective verification is the best post-generation recovery policy, while the longer initial solve lies on the best tested cost frontier. CommonsenseQA shows a different regime: active verification is the wrong default action, lowering accuracy by 4.17 points and creating harmful flips. Self-Consistency@5 improves over the base solver by 1.88 points (95% CI \([0.66,3.11]\), \(p=.003\)), but uses roughly five times the realized model tokens. The sampled-rollout oracle indicates that useful answers often exist among additional samples, but a deployable system still needs a reliable selection mechanism.
6.3 Gate Complexity
Table 3 shows that cheap serving-visible features are competitive with learned gates. On GSM8K, all three gates obtain 94.47% accuracy at about a 3% verification rate. On MATH500, the 1.7B gate leads the cheap feature gate by only 0.4 points. Although the learned gates reach development AUROC near 0.957, this ranking quality gives little downstream advantage over simple execution features. For deployment, the cheap gate is attractive because it avoids serving an additional language model and reduces latency, memory, and maintenance overhead.
6.4 Fixes, Flips, and Attempt State
Figure 3 explains the reliability trade-off behind the aggregate results. On MATH500, active verification produces many helpful fixes but also harmful flips; selective verification preserves most fixes while reducing regressions. On GSM8K, both fixes and flips are rare, so a small selective subset is sufficient. On CommonsenseQA, always verifying is unsafe: harmful flips outnumber helpful fixes.
Attempt state explains much of the transfer behavior. Only 38 of 1,319 short-base GSM8K attempts are truncated; their base accuracy is 15.8%, and verification raises it to 52.6%. Among the 1,281 completed attempts, base accuracy is 95.7%; always verifying lowers it to 94.6%, while selective verification preserves 95.7%. This also clarifies why intervention type matters. For truncated MATH500 attempts, active verification reaches 48.7% accuracy, compared with 43.0% for continuation; for completed attempts, unnecessary post-generation calls can damage correct answers. More reasoning is therefore not a single action: verification, continuation, and longer initial solving expose different cost and regression profiles.
7 Industry Implications
Our results suggest a compact deployment rule: tune the initial reasoning budget before adding a recovery controller, then use selective verification when explicit checks, bounded retries, auditability, or regression control are operationally important. Completion reason, token count, and finalizer use are cheap serving-visible signals, and our results show that such features nearly match learned gates. This makes the cheap feature gate the most practical default controller in our tested setting. At the same time, answer changes should be treated as reliability risks rather than only as aggregate accuracy changes: helpful fixes and harmful flips should be monitored separately, with thresholds chosen according to the application’s tolerance for regressions. Finally, deployment evaluation should measure the whole serving path: base attempts, intervention prompts, finalizers, retries, extra calls, realized total tokens, and, in production replications, p50/p95/p99 latency. Because our logs do not contain per-request wall-clock timings, we use realized model tokens as the reproducible cost metric and provide the latency-accounting protocol in Appendix Z which gives a detailed deployment playbook and describes our static replay dashboard.
8 Conclusion
Additional reasoning should be treated as an intervention with uncertain value, not a universally beneficial extension of inference. Recoverability-aware selection substantially reduces unnecessary verification and harmful answer changes, while active verification is more effective than simply continuing an attempt. However, longer initial reasoning is the most compute-efficient tested strategy on both benchmarks. Practical systems should therefore first choose an appropriate initial budget, then use selective recovery when explicit verification or retry behavior is operationally needed.
Limitations
Our experiments use one solver family and public benchmark workloads rather than production traffic. MATH and GSM8K are controlled stress tests for reasoning, truncation, and answer extraction, while CommonsenseQA provides only a lightweight non-mathematical diagnostic. We therefore do not claim deployment validation in a live product environment. Recoverability is strongly related to length-limit termination under the tested short-budget configuration, and other serving stacks may expose different failure modes. Logged sampled rollouts provide noisy intervention-value labels. Exact matching and symbolic equivalence do not capture all answer-quality dimensions. Token count and call count are incomplete cost proxies because they omit wall-clock latency, memory pressure, batching effects, energy use, and provider pricing. Our logs did not record per-request wall-clock latency or provider prices, so the main results report realized prompt-plus-generation model tokens rather than measured p50/p95 serving latency or dollar cost. Appendix gives the latency fields and token-price sensitivity analysis needed for a production replication. The learned gates are trained on only 2,000 MATH examples, and transfer is evaluated on GSM8K and CommonsenseQA without retraining. We do not claim that the controller detects general reasoning failures or that selective verification is more efficient than a well-tuned initial budget. Future work should evaluate live or replayed production traces, different solver families, explicit latency objectives, and policies that jointly choose initial and recovery budgets.
Ethical Considerations
This work uses public mathematical reasoning benchmarks and introduces no new user data or sensitive-domain dataset. The primary ethical concern is reliability: post-generation reasoning can change correct answers into incorrect ones. We therefore report harmful flips and recommend monitoring them in deployed systems. Selective verification should not be treated as a substitute for domain-specific validation in high-stakes applications.
References
- Frugalgpt: how to use large language models while reducing cost and improving performance. arXiv preprint arXiv:2305.05176. Cited by: §2.
- Training verifiers to solve math word problems. arXiv preprint arXiv:2110.14168. Cited by: Table 24, §1, §2, §5.
- Qlora: efficient finetuning of quantized llms. Advances in neural information processing systems 36, pp. 10088–10115. Cited by: §4.3.
- On calibration of modern neural networks. In International conference on machine learning, pp. 1321–1330. Cited by: §2.
- Deepseek-r1: incentivizing reasoning capability in llms via reinforcement learning. arXiv preprint arXiv:2501.12948. Cited by: §2.
- Measuring mathematical problem solving with the math dataset. arXiv preprint arXiv:2103.03874. Cited by: §1, §5.
- Large language models cannot self-correct reasoning yet. In International conference on learning representations, Vol. 2024, pp. 32808–32824. Cited by: §1, §2.
- Language models (mostly) know what they know. arXiv preprint arXiv:2207.05221. Cited by: §2.
- Semantic uncertainty: linguistic invariances for uncertainty estimation in natural language generation. arXiv preprint arXiv:2302.09664. Cited by: §2.
- RASER: recoverability-aware selective escalation router for multi-hop question answering. arXiv preprint arXiv:2606.02488. Cited by: Table 24, §2.
- Let’s verify step by step. In International Conference on Learning Representations, Vol. 2024, pp. 39578–39601. Cited by: Table 24, §1, §2.
- Let’s reward step by step: step-level reward model as the navigators for reasoning. arXiv preprint arXiv:2310.10080. Cited by: Table 24, §2.
- Self-refine: iterative refinement with self-feedback. Advances in neural information processing systems 36, pp. 46534–46594. Cited by: §2.
- S1: simple test-time scaling. In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 20286–20332. Cited by: §2.
- Routellm: learning to route llms with preference data. arXiv preprint arXiv:2406.18665. Cited by: §2.
- Adaptive test-time compute allocation via learned heuristics over categorical structure. arXiv preprint arXiv:2602.03975. Cited by: Table 24, §2.
- SSR: socratic self-refine for large language model reasoning. arXiv preprint arXiv:2511.10621. Cited by: §2.
- Reflexion: language agents with verbal reinforcement learning. Advances in neural information processing systems 36, pp. 8634–8652. Cited by: §2.
- Scaling llm test-time compute optimally can be more effective than scaling model parameters. arXiv preprint arXiv:2408.03314. Cited by: §2.
- CommonsenseQA: a question answering challenge targeting commonsense knowledge. In Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, pp. 4149–4158. Cited by: Appendix W, §1.
- Latts: locally adaptive test-time scaling. arXiv preprint arXiv:2509.20368. Cited by: Table 24, §2.
- Self-consistency improves chain of thought reasoning in language models. arXiv preprint arXiv:2203.11171. Cited by: Appendix X, Table 24, §1, §2.
- Chain-of-thought prompting elicits reasoning in large language models. Advances in neural information processing systems 35, pp. 24824–24837. Cited by: §2.
- Qwen3 technical report. arXiv preprint arXiv:2505.09388. Cited by: §4.1, §5.
- Tree of thoughts: deliberate problem solving with large language models. Advances in neural information processing systems 36, pp. 11809–11822. Cited by: Table 24, §2.
- Adaptive test-time compute allocation for reasoning llms via constrained policy optimization. arXiv preprint arXiv:2604.14853. Cited by: Table 24, §2.
- Language agent tree search unifies reasoning acting and planning in language models. arXiv preprint arXiv:2310.04406. Cited by: Table 24, §2.
Appendix
Appendix A Intervention Screening
Before training the final selective gate, we screen three post-generation actions on 2,000 MATH training examples. Each action observes the same base attempt and receives a 4,096-token generation limit. Table 4 reports the final answer accuracy and outcome transitions.
The sampled-action oracle reaches 94.75% accuracy, 3.40 points above the best static action. This establishes that action selection has headroom, but it also shows that the available headroom is smaller than the gain from simply invoking active verification on every example. We choose active verification as the primary action and train a binary gate to decide between accepting and verifying. Independent solving was explored during pilot runs but was not carried into the full screening because it produced substantially more harmful answer changes and weaker accuracy.
Appendix B Exact Prompt Templates
Base solve prompt Solve the problem carefully and concisely. Do not discuss confidence. Finish with exactly: Final answer: <answer>. Problem: <problem>
Continue prompt
Continue from the attempted solution below. Check every operation and
assumption, then revise the answer if needed. Finish with exactly:
Final answer: <answer>.
Problem: <problem>
Attempted solution: <base attempt>
Critique-and-repair prompt
Audit the attempted solution. First identify the earliest concrete error, or
state that no concrete error is found. Then recompute the answer from that
point. Finish with exactly: Final answer: <answer>.
Problem: <problem>
Attempted solution: <base attempt>
Active-verification prompt
Create and execute at least two candidate-specific checks for the attempted
solution, such as reconstructing the governing equations, checking units or
bounds, substituting the result back, or solving by an independent route.
Preserve the answer if all checks pass; otherwise repair it. Finish with
exactly: Final answer: <answer>.
Problem: <problem>
Attempted solution: <base attempt>
Finalizer.
If a reasoning-mode response exposes no final answer, we pass the tail of its reasoning to a non-reasoning finalizer and request exactly one Final answer: <answer> line. The finalizer receives at most 512 generation tokens. Its prompt and generation tokens are included in all reported costs.
Appendix C Gate Inputs and Training
C.1 Observable Features
Feature definition are shown in Table 5.
C.2 Learned Gate Objective
The learned gate input asks the classifier to predict whether active verification will correct the attempted solution. It includes task type, estimated difficulty, verification need, constraint density, problem text, and the base attempt. The binary label is the observed helpful-fix indicator. Because helpful fixes are rare, training uses a positive-class weight equal to the ratio of negative to positive training examples.
C.3 QLoRA Hyperparameters
The 0.6B gate reaches development AUROC 0.9567 and AUPRC 0.7601. The 1.7B gate reaches AUROC 0.9570 and AUPRC 0.7534. Their best frozen thresholds are 0.09 and 0.023, respectively. Despite strong ranking metrics, both learned gates remain close to the cheap feature gate in downstream policy quality.
Appendix D Data Construction and Evaluation Protocol
Recovery training set.
We use 2,000 MATH training examples, disjoint from MATH500. Each example has one shared base attempt and one rollout for accept, continue, critique-and-repair, and active verification, giving 8,000 logged rows. Base accuracy is 78.85%. The base finalizer rate is 23.95%. An example-level 80/20 split prevents different actions from the same problem appearing in both gate training and development sets.
Evaluation sets.
MATH500 contains 500 examples. GSM8K evaluation uses all 1,319 test examples. No test labels are used to train gates or select thresholds. The GSM8K evaluation is frozen transfer: MATH-trained weights and thresholds are applied without tuning.
Answer scoring.
We first extract boxed or explicitly finalized answers. We then apply normalization and numeric matching. For MATH-style expressions, we additionally parse LaTeX and symbolic expressions and use mathematical-equivalence verification. The same scorer is applied to base and intervention outputs.
Rollouts.
Evaluation datasets contain two sampled intervention rollouts per action. The policy analysis uses the logged intervention outcome consistently across policies and performs paired resampling by example. The base attempt is shared within each example, ensuring that comparisons isolate the action and routing decision rather than base-generation noise.
Appendix E Full Budget and Cost Definitions
This appendix expands the compact cost notation used in the main paper. The central distinction is between a configured limit and a realized cost. Configured limits are maximum generation budgets supplied to the solver; realized costs are the prompt-plus-generation tokens actually consumed by a request, including answer-finalization calls when they occur. This distinction is why a nominally larger long-base budget can be cheaper in practice: if the model completes cleanly, it may avoid truncation, retries, and finalizers.
We also separate action tokens from total tokens. Action tokens measure only the post-generation intervention, such as continuation or active verification. Total tokens include the initial solve and any finalizer. This makes it harder for a recovery method to look good by ignoring the base attempt it depends on. For learned gates, we do not add classifier inference to language-model token totals because the cheap gate has no solver-token cost and the QLoRA gates are local classifiers. Their memory and latency costs remain real and are treated as serving-stack considerations in Appendix Y.4.
Appendix F Full Policy Results
The main table compresses the headline policies into one view; this appendix keeps the full policy rows with confidence intervals and action-token columns. The rows should be read as a matched serving comparison. Accepting the base answer consumes no action tokens. Always-on policies spend an extra call on every example. Selective policies spend that call only when the gate score crosses the frozen threshold. Long-base policies spend no post-generation call, but change the initial maximum budget.
The most important pattern is that action-level efficiency and system-level efficiency can disagree. Selective verification is clearly better than always verifying as a post-generation intervention, because it preserves most fixes while removing many unnecessary calls. However, total-token accounting shows that a longer initial solve can still dominate the overall cost frontier. This is the paper’s main deployment warning: recovery should be evaluated against a tuned initial-budget baseline, not only against an always-recover baseline.
The GSM8K table is especially useful as a transfer diagnostic. The selective gate is trained and thresholded on MATH development data, then applied to GSM8K without recalibration. The gate verifies only a small subset, which is exactly what a production controller should do when base accuracy is already high. Always verifying in this setting is not just wasteful; it introduces observed right-to-wrong flips that the selective policy avoids.
Appendix G Paired Comparisons
Aggregate accuracy alone hides whether a policy is repairing failures or damaging successes. The paired comparisons below therefore report accuracy, flip, and token differences on the same examples. Confidence intervals use paired bootstrap resampling by example so that the correlation between two policies is preserved. For token-reduction rows, the interval is reported as a relative action-token reduction because that is the operational quantity a serving team would use to estimate intervention load.
Two conclusions follow from these paired tests. First, selective verification’s main statistically robust win over always verifying is reliability and cost: it significantly reduces harmful flips and action tokens on both math benchmarks. Second, the long-base comparison is not a weak baseline. On GSM8K, selective verification and long-base accuracy are statistically indistinguishable, while long-base uses fewer total tokens. This is why the paper frames SeVRA as a recovery controller for settings where explicit verification, retry control, or answer-change auditing matters. In other settings, a tuned initial budget may be the simpler serving choice.
Appendix H Attempt-State Subgroups
For MATH500, 45.4% of base attempts are truncated, making recovery a common need. For GSM8K, only 2.9% are truncated. The frozen MATH gate transfers because it largely recognizes this observable failure mode. This is useful but also limits the breadth of the claim: the results do not establish a general semantic-error detector.
Appendix I Gate Baselines and Oracle Headroom
The matched-rate oracle leads the primary gate by 1.4 accuracy points while using fewer action tokens. Better value estimation could therefore improve selection, but the larger opportunity in our experiments comes from initial budget allocation.
Appendix J Failure Taxonomy
Manual inspection of logged attempts suggests four recurring outcome types:
- 1. 
Truncated derivation: the base request reaches its token limit before exposing a final answer. Verification or a longer initial budget often recovers it.
- 2. 
Local arithmetic or algebra error: the base attempt completes but contains a checkable operation error. Candidate-specific verification can repair it.
- 3. 
Incorrect reinterpretation: a post-generation call replaces a correct answer after inventing an error or changing the problem interpretation. This produces a harmful flip.
- 4. 
Shared misconception: the base and verification calls agree on the same wrong derivation. Additional calls do not help because the failure is correlated.
Active verification is particularly useful for the first two categories. Selective routing reduces exposure to the third, but does not solve the fourth.
Appendix K Negative Results and Design Decisions
Continuation is not a cheaper substitute for verification.
Selective continuation and selective verification consume nearly identical total tokens on MATH500, yet verification is 2.7 points more accurate and causes fewer flips. This rejects the hypothesis that any additional reasoning call is sufficient.
A larger gate is not clearly better.
The 1.7B gate obtains the best MATH500 result, but its advantage over the cheap feature gate is only 0.4 points and disappears on GSM8K. Model-gate capacity is not the main bottleneck in the tested setting.
Always verifying does not reliably improve accuracy.
On GSM8K, always verifying makes enough harmful changes to cancel its helpful fixes. This rejects the assumption that verification is harmless.
Selective verification is not the most efficient overall policy.
The long initial solve matches it with fewer total tokens on both benchmarks. The appropriate claim is that selective verification is the strongest tested post-generation intervention and a useful recovery mechanism, not the universal cost winner.
Appendix L Reproducibility and Artifact Map
Execution environment.
The final experiments use Python 3.10.12, Ollama 0.23.0, and two NVIDIA TITAN RTX GPUs with 24GB memory each. Dual-GPU generation runs independent shards and then merges rows by example and action identifiers. Runs are resumable: already completed rows are skipped.
Seeds and thresholds.
All reported experiments use seed 42. Gate thresholds are selected on the MATH development split and frozen before test evaluation. The GSM8K transfer uses the same checkpoints and thresholds.
Appendix M Public Replay Dashboard
To make the paper’s serving-style claims easier to audit, we deployed a public static replay dashboard: https://huggingface.co/spaces/sevra-space/sevra-replay. The direct static application is available at https://sevra-space-sevra-replay.static.hf.space/index.html. The dashboard is intentionally static: it does not run Qwen3-4B, does not contact Ollama, does not require GPU resources, and does not expose private logs. It only visualizes precomputed aggregate results and a small set of representative examples that are already described qualitatively in the paper.
Why static deployment?
The evaluated solver stack uses long-context local generation and two TITAN RTX GPUs. A free hosted CPU service is not an appropriate environment for faithfully serving that solver. A static replay is therefore more stable than a slow or inconsistent live demo: it makes the cost–accuracy and fix–flip trade-offs inspectable while avoiding misleading claims about production latency or hosted model availability. The artifact should be read as deployment-adjacent evidence: it demonstrates how the results would be presented in a serving-style dashboard, not that the controller is deployed in a live product.
Anonymity and artifact use.
The Space is hosted from an anonymous project account and contains no author names, institutional identifiers, machine paths, or hidden run directories. If an anonymous URL is not allowed by the venue policy, the same files can be submitted as supplementary material: the dashboard is a single index.html file plus metadata.
Appendix N Formal Controller Logic
This section spells out the serving decision implemented by SeVRA. Let \(x_{i}\) denote an input problem, \(y_{i}\) its gold answer, and \(b_{i}\) the base solver attempt. Let \(a_{i}^{0}\) be the answer extracted from the base attempt, and let \(m_{i}\) be the observable metadata for that attempt: realized tokens, configured budget, completion status, finalizer status, and lightweight text statistics. A gate \(g_{\theta}\) maps metadata and visible attempt text to a recoverability score,
Given a threshold \(\tau\), the selective policy is
If the policy accepts, the final answer is \(a_{i}^{0}\). If it verifies, the system runs an active-verification prompt and extracts a new answer \(a_{i}^{v}\). The deployed final answer is therefore
where the indicator notation denotes a branch choice rather than numerical addition of strings.
Recoverability labels.
For a candidate action \(k\), define correctness
The positive label for a recovery action is not simply “the action is correct.” Instead, it captures whether the action repairs the base attempt:
This label targets operational recovery. It asks whether an extra call is useful relative to accepting the already-computed answer. A separate harmful flip indicator captures the opposite risk:
Threshold choice.
Thresholds are selected on the held-out MATH development split by maximizing downstream policy accuracy under the logged action outcomes. Ties are broken by lower realized action tokens and then lower harmful-flip rate. This differs from selecting a classifier threshold by F1: the serving decision is asymmetric, because false positives consume an additional model call and can damage a correct answer.
Appendix O Metric Definitions
The paper reports aggregate accuracy, intervention rate, token cost, helpful fixes, harmful flips, and oracle headroom. All quantities are computed at the example level before averaging, so paired bootstrap resampling can preserve the correlation between policies.
Accuracy.
For a policy \(\pi\), accuracy over \(N\) examples is
For MATH and GSM8K, \(c\) combines exact answer normalization with mathematical equivalence checking. For CommonsenseQA, \(c\) checks the final multiple-choice label.
Intervention rate.
The intervention rate is the fraction of examples on which the controller runs an additional action:
This rate is important because two policies with similar accuracy may create very different operational loads.
Helpful fixes and harmful flips.
For policy \(\pi\), helpful fixes and harmful flips are
The net accuracy change relative to accepting the base answer can be written as
This identity is one reason we emphasize flips: an intervention that produces many fixes can still be unattractive if it also creates many regressions.
Token accounting.
Let \(T_{i}^{0}\) be realized prompt-plus-generation tokens for the base attempt, \(T_{i}^{k}\) the realized tokens for action \(k\), and \(F_{i}\) the realized finalizer tokens if a finalizer is invoked. Total model tokens for a policy are
This quantity differs from configured maximum budget. A run with an 8,192-token limit can be cheaper than a 4,096-token run plus verification if it usually finishes early and avoids finalizers.
Oracle headroom.
The sampled-rollout oracle selects the best observed action for each example:
where \(\mathcal{A}_{i}\) contains the base answer and logged intervention answers for example \(i\). The expected-action oracle first estimates expected correctness for each action family from the sampled rows, then selects the best action family per example. Both oracles use gold labels and are therefore diagnostics, not deployable policies.
Efficiency summaries.
Some internal summaries use confidence-weighted or success-weighted accuracy-per-token scores. The paper does not rely on these as primary claims, because they compress reliability and cost into one number. We report the underlying accuracy, token, fix, and flip quantities instead.
Appendix P Logged Row Schema
Each recovery dataset row corresponds to one example-action pair. Accept rows store the base attempt. Intervention rows store the additional action result while sharing the same base attempt identifier. This layout enables off-policy evaluation of many controllers without rerunning the expensive solver.
Partial examples.
Generation jobs are sharded and resumable. A partially completed example can occur if one action finishes but another action is interrupted. Summary scripts therefore check the expected number of rows per example and exclude incomplete sets from oracle or static-action summaries. The console warnings reported during the experiments are intentional safeguards rather than silent failures.
Deduplication.
Shard merge scripts deduplicate by example identifier, action name, and sample index. If duplicate rows exist, the first completed row is preserved and later duplicates are ignored. This conservative rule avoids allowing retries to silently improve a policy after the fact.
Appendix Q Evaluation Flow
The complete evaluation path has seven stages. First, the base solver produces a reasoning attempt under a configured maximum budget. Second, answer extraction is attempted directly from the response. Third, if direct extraction fails, a non-reasoning finalizer is called to produce a parseable final answer. Fourth, each candidate intervention is run from the same base attempt. Fifth, base and intervention answers are normalized and scored. Sixth, gate scores are joined onto the logged rows. Seventh, each policy is evaluated by selecting the appropriate row for every example and then computing paired metrics.
Why finalizers are counted.
Some long reasoning outputs contain a correct derivation but omit a clean final answer marker, while some truncated outputs end mid-calculation. A finalizer is therefore part of the serving path, not an external evaluator. Counting its tokens prevents a policy from looking artificially cheap by producing unparseable responses that require a second model call.
Why base and intervention share an example key.
The policy question is counterfactual: for the same base attempt, should the system accept, continue, critique-repair, or actively verify? Sharing the base attempt makes these choices comparable. Without this shared key, differences between actions would be confounded by stochastic variation in the first solve.
Appendix R Controller Implementation Details
The implementation separates action generation from policy evaluation. Action generation is expensive and model-facing; policy evaluation is cheap and offline. This separation is important for fast iteration: a new gate threshold or cheap-feature baseline can be evaluated without rerunning Qwen3-4B.
Cheap gate.
The cheap gate uses only serving-visible information: completion state, token usage, finalizer use, answer length, answer format, and shallow prompt/response statistics. It is intended as the minimum operational baseline for any learned router. If a large learned gate does not beat this baseline by a meaningful margin, the learned gate is unlikely to justify its serving complexity.
Learned gates.
The 0.6B and 1.7B gates are trained as binary sequence classifiers with QLoRA. Inputs combine the question, the base answer, compact base-attempt metadata, and visible base-attempt text. The target is the active-verification repair label \(z_{i}^{v}\). Because fixes are rarer than accepts, checkpoint selection uses development AUPRC before downstream policy thresholding.
Action prompts.
The active-verification prompt is candidate-specific: it asks the model to check the base answer against the problem and either preserve or repair it. The continuation prompt extends the existing attempt. The critique-repair prompt asks for an error analysis followed by a corrected answer. These actions are deliberately simple, because the paper isolates whether selective recovery is worthwhile rather than optimizing prompt engineering for every benchmark.
Selection invariants.
The replay evaluator enforces four invariants:
- 1. 
every evaluated policy selects at most one final answer per example;
- 2. 
accept policies never consume action tokens;
- 3. 
selective policies consume action tokens only above threshold;
- 4. 
all paired comparisons use the same example set.
These invariants keep accuracy, token, and flip comparisons aligned.
Appendix S Reproduction Commands and File Map
The exact repository layout may differ in an anonymous release, but the experiments are organized around four command families:
- 1. 
generate logged recovery rows for each action and shard;
- 2. 
merge shards and remove incomplete example-action sets;
- 3. 
train/export gate scores and thresholded policies;
- 4. 
summarize tables, figures, paired tests, and the replay dashboard.
Minimal reproducibility recipe.
A minimal independent reproduction does not require retraining every gate. It can start from released recovery JSONL files, verify row completeness, compute base/always/selective/long-base policies, and regenerate the paper tables. Full reproduction additionally reruns model generation and QLoRA gate training. The distinction matters because generation is the slowest and most expensive part of the pipeline, while policy replay is fast.
Expected runtime bottlenecks.
The slowest stage is not logistic routing or summary generation; it is long-context local model inference through the solver API. Sharding across two GPUs gives near-linear throughput only when each shard keeps the model loaded and avoids frequent process restarts. Self-Consistency@5 is especially expensive because it multiplies calls even when individual answers are short.
Appendix T Additional Validity Checks
No test-label threshold tuning.
Thresholds are chosen on the held-out MATH development split. The MATH500 test set, GSM8K test set, and CommonsenseQA validation set are used only for final evaluation. The GSM8K result is intentionally a frozen transfer test: no GSM8K labels are used to recalibrate the gate.
Long-base comparison.
The 8,192-token baseline is included because any controller that adds a second call should be compared against spending more budget up front. This baseline is especially important for Industry Track claims: a controller that saves verification tokens may still be dominated by a simpler serving configuration.
Workload transfer.
CommonsenseQA is included to test whether the verification story transfers outside math. It does not. Active verification lowers accuracy and increases harmful flips, while Self-Consistency@5 improves accuracy at much higher cost. This supports a workload-specific deployment message rather than a universal verification message.
Dashboard consistency check.
The static replay dashboard uses the same aggregate numbers as the final paper tables. It is intentionally not connected to a live model, so it cannot drift because of package versions, model updates, or server availability. Readers can inspect the trade-off surface immediately, while full run reproduction can be done separately from the released code and JSONL files.
Appendix U Initial-Budget Frontier
A single 8,192-token baseline is not enough to characterize the initial-budget frontier. We therefore include an intermediate 6,144-token MATH500 baseline. The trend is monotonic: larger initial budgets reduce truncation and improve accuracy, while realized token growth is much smaller than the configured maximum-token growth because fewer examples need a finalizer.
Paired bootstrap differences are significant for adjacent budget points: 6,144 improves over 4,096 by 9.0 points (95% CI [5.2, 12.8]) at an average cost of 447 additional realized tokens, while 8,192 improves over 6,144 by 8.0 points (95% CI [4.8, 11.2]) at an average cost of 365 additional realized tokens. This strengthens the paper’s main caution: an adaptive recovery method should be compared against a tuned initial budget, not only against a short fixed-budget baseline.
Appendix V Operational Translation for Deployment
Table 21 translates the main comparisons into quantities a serving team would monitor per 1,000 requests. These numbers are not provider prices or latency measurements; they are derived directly from the realized model-token accounting in Tables 2–2. The purpose is to make the deployment trade-offs auditable: how many extra calls are avoided, how many harmful answer changes are prevented, and how much model work moves between the initial solve and post-generation recovery.
Appendix W Non-Mathematical Diagnostic: CommonsenseQA
To probe whether the conclusion is purely a property of mathematical benchmarks, we ran a time-constrained diagnostic on the 1,221-example CommonsenseQA validation set (Talmor et al., 2019). The same frozen Qwen3-4B solver and active-verification prompt are used. CommonsenseQA changes the failure mode: answers are short multiple-choice labels, truncation is uncommon, and semantic commonsense ambiguity matters more than algebraic derivation length.
The diagnostic supports two methodological points. First, active verification is not a universally helpful recovery action: on CommonsenseQA, always verifying lowers accuracy by 4.17 points and produces a 5.94% harmful-flip rate. Second, a published multi-sample baseline can improve accuracy, but it costs five calls and still changes some correct answers. The large gap between Self-Consistency@5 and its sampled-rollout oracle reinforces the central recommendation to evaluate the entire serving path and to treat selection as the core serving problem.
Appendix X Scope and Reproducibility Notes
Is the gate only a truncation detector?
Completion state is intentionally treated as a serving-layer signal, not as a confound to hide. It is one of the strongest available observables in the tested short-budget setting. However, the full cheap feature gate outperforms a completion-risk proxy on MATH500: 75.9% vs. 74.9% accuracy, 45.0% vs. 64.0% verification rate, 2,719 vs. 3,223 action tokens, and 1.0% vs. 2.0% harmful flips. Thus truncation explains much of recoverability, but not all of the deployable routing value. We frame the mechanism as attempt-state-aware recovery routing rather than deep semantic error detection.
Why use mathematical benchmarks?
MATH and GSM8K are controlled stress tests for long reasoning, final-answer extraction, truncation, verification, and harmful answer changes. They make it possible to measure exact fixes and flips at scale. The limitation is real: math benchmarks do not represent all production NLP workloads. The CommonsenseQA diagnostic in Appendix W is included to show that post-generation verification can become actively harmful when the workload changes.
How are thresholds selected?
For learned gates, the classifier checkpoint is selected by development AUPRC because helpful fixes are rare. The deployed operating threshold is then chosen on the same held-out MATH development split by downstream policy accuracy, with lower action tokens used as the tie-breaker. No MATH500 or GSM8K test labels are used for checkpoint or threshold selection; GSM8K is frozen transfer.
What does off-policy evaluation assume?
The logged recovery dataset shares the same base attempt across accept, continue, critique-and-repair, and active-verification rows. Policy comparisons therefore change only the chosen intervention, and paired bootstrap resampling is done by example. The remaining risk is rollout variance: each intervention prompt is sampled a limited number of times, so a different random sample could change individual fixes and flips. This is why the paper reports paired confidence intervals and treats oracle headroom as diagnostic rather than a deployable result.
How should gate cost be interpreted?
Gate inference is excluded from model-token totals because the cheap gate is a CPU logistic model and the learned gates are local classifiers rather than additional solver calls. This does not mean the learned gates are free: they consume GPU memory, batching capacity, and latency budget. The practical lesson from Table 3 is therefore that the cheap gate is preferable when its accuracy is close to the learned gate, because it avoids another served model.
Which published baselines are covered?
The main tables include fixed-budget solving, longer initial-budget solving, always-on verification, selective verification, cheap serving-signal routing, and continuation. The CommonsenseQA diagnostic adds a full-set Self-Consistency@5 baseline (Wang et al., 2022). We do not include Tree-of-Thoughts, tool use, or process-reward models as primary baselines because they introduce search state, external verifiers, or tool interfaces. Those systems answer a broader question than the one isolated here: whether post-generation recovery beats better initial budget allocation under realized total-cost accounting.
Appendix Y Additional Methodological Details
This appendix collects details that clarify the scope of the method without interrupting the main argument. The subsections distinguish SeVRA from stronger verifier-guided methods, describe candidate-specific checks, make the truncation/calibration story explicit, and list the latency and artifact checks needed for a production replication.
Y.1 Positioning Against Stronger Test-Time Scaling Methods
Several recent inference-scaling methods search over reasoning trees, train or call process verifiers, allocate compute at intermediate states, or learn constrained policies over many actions. SeVRA studies a narrower operational question: after a frozen solver has already spent its base budget and produced an attempt, should a serving controller accept the answer or spend one more post-generation action? Table 24 summarizes the comparison axis.
This positioning also clarifies what would count as a fair empirical comparison. A PRM-guided search method should be compared under the same realized-token and latency accounting, including verifier calls. A local test-time scaling method should report how often it changes a correct base answer, because answer selection can harm reliability even when aggregate accuracy rises. A constrained compute-allocation method should include a long-initial-budget arm, because the most important baseline in our experiments is not another router but a simpler serving configuration.
Y.2 Candidate-Specific Verification Checks
The active-verification prompt is not a generic request to “think harder.” It asks the solver to audit the candidate answer against the problem. The checks are generated from the input, the base answer, and the visible solution attempt. They are executed by the same frozen solver in our experiments, but the taxonomy below is intended to make the intervention reproducible and to show where stronger symbolic or learned verifiers could be inserted.
The harmful flips in Figure 3 show why this detail matters. A verifier that merely produces another fluent solution can change a correct answer. A candidate-specific verifier should therefore be evaluated by three quantities: whether it finds a concrete inconsistency, whether it preserves a candidate when no inconsistency is found, and whether the final answer changes. In deployment logs, we recommend storing a compact check_summary field with at least three flags: arithmetic mismatch, constraint mismatch, and final-answer changed. These flags make later audits possible even when the full chain of thought is not retained.
Y.3 Attempt-State, Truncation, and Calibration Protocol
Completion state is one of the strongest signals in our setting. We treat this as an operational result rather than a confound. Production controllers do not need hidden states to be useful; they often rely on simple runtime signals such as timeout, retry count, response length, parse success, and finish reason. The important question is whether the simple signal is sufficient, whether it induces avoidable flips, and whether the controller remains calibrated when the workload changes.
The current results already include the most important split: truncated MATH500 attempts are highly recoverable, while completed attempts are much more vulnerable to unnecessary changes. In a deployed controller, the calibration object should be the conditional repair probability
not generic answer correctness. A high correctness probability can still imply “accept” if the base answer is already likely correct; a high repair probability implies that an extra action is worth considering. We therefore recommend reporting expected calibration error over repair labels and a separate flip-rate curve over the accepted verification set:
where \(\tau_{r}\) is the threshold that verifies the top \(r\) fraction of examples.
Y.4 Latency, Batching, and Gate-Cost Accounting
The paper reports realized model tokens because they are reproducible across runs and directly tied to local inference work. For an Industry Track deployment, token cost should be complemented by wall-clock latency and throughput. We did not have time to run a full latency benchmark across serving stacks, so we make the required accounting explicit rather than hiding the limitation.
Here \(L_{i}^{0}\) is the first solve, \(L_{i}^{\mathrm{gate}}\) is routing latency, \(L_{i}^{k}\) is the intervention call, \(L_{i}^{\mathrm{queue},k}\) is batching or queue delay for that call, and \(L_{i}^{\mathrm{finalizer}}\) is answer-extraction overhead. The same token budget can have different latency depending on batching, KV-cache reuse, model residency, and whether the gate shares a GPU with the solver.
The finalizer caveat is especially important. In our local stack, a longer initial budget can reduce total realized tokens by completing the reasoning and avoiding answer-extraction retries. Another stack with different stop tokens, forced answer formatting, or constrained decoding could change this balance. For this reason, the paper’s deployment recommendation is not “always use 8,192 tokens”; it is “include a tuned initial-budget frontier before claiming that recovery is efficient.”
Token-price sensitivity.
Because provider prices change and our experiments use local inference rather than a hosted API, we do not report a single dollar figure as a measured deployment cost. Instead, Table 28 converts realized model tokens into a simple price sensitivity. For a serving stack with an effective price of USD 0.50 per one million prompt-plus-generation tokens, the estimated cost per 1,000 requests is computed as average tokens multiplied by 1,000 requests and divided by one million tokens. This calculation is not a provider quote; it is a reproducible translation of the token accounting used in the main experiments.
Latency proxy, not measured latency.
A production latency benchmark should report measured p50, p95, and p99 wall-clock latency. Since our logs contain tokens and call structure but not timestamps, we do not report measured latency. A rough latency proxy would combine the total number of generated and prompted tokens, the deployment throughput in tokens per second, the number of model calls, and the average queueing or scheduling overhead per call. This proxy makes the expected direction clear: selective verification reduces average second-call load relative to always verifying, but any two-call policy can still increase tail latency compared with a single longer initial solve. We therefore treat realized tokens as a reproducible cost proxy and leave measured p50, p95, and p99 latency to production replications.
Y.5 External Verifiers and Stronger Baselines
Active verification currently uses the same frozen solver that produced the base attempt. This design is intentionally minimal: it asks how far a serving team can get without training a verifier or changing the solver. A stronger system could replace the same-solver verifier with a PRM, symbolic checker, or task-specific validator. The expected benefit is lower harmful-flip risk, but only if the verifier is calibrated to preserve correct candidates.
A practical hybrid is straightforward: use SeVRA as the escalation gate and replace active verification with an external verifier only for the selected subset. This would preserve the paper’s main operational advantage, namely sparse intervention, while testing whether stronger verification reduces flips. Under this hybrid, a fair accounting would add verifier latency and memory to Table 27 and would report both \(\operatorname{FixAtRate}\) and \(\operatorname{FlipAtRate}\).
Y.6 Artifact Inspection Guide
The released artifact is intended to make the result inspectable before a full model rerun. It has three layers. First, the static Hugging Face replay dashboard presents the main trade-offs without calling a live model. Second, the JSONL recovery rows allow policy replay, threshold sweeps, and paired bootstrap checks. Third, the source scripts regenerate tables and figures from those rows. The dashboard is therefore a public inspection artifact, not evidence of a production deployment.
Y.7 Recommended Deployment Checklist
The empirical results suggest the following SeVRA-style evaluation sequence for a production reasoning system:
- 1. 
Log realized prompt and generation tokens, completion reason, finalizer calls, retries, latency, and answer changes.
- 2. 
Tune the initial reasoning budget and compare multiple maximum limits. A larger limit may reduce realized cost by avoiding truncation.
- 3. 
Screen candidate recovery actions on logged failures. Do not assume continuation, critique, and verification are interchangeable.
- 4. 
Train or configure a gate only after establishing that the chosen action has useful fix-to-flip behavior.
- 5. 
Compare the gate against cheap observable signals and matched-rate random or heuristic baselines.
- 6. 
Report accuracy, helpful fixes, harmful flips, intervention rate, action cost, total cost, and attempt-state subgroups.
- 7. 
Preserve a long-base baseline in the final comparison. Without it, post-generation selectivity may appear more efficient than it is.
Appendix Z Extended Industry Implications
Set the initial budget before adding a controller.
On both math benchmarks, the long initial solve lies on the best tested cost–accuracy frontier. A practical deployment should therefore first tune its initial reasoning budget and completion behavior. Selective post-generation recovery becomes most valuable when retries, explicit verification, answer-change auditing, tail-latency constraints, or product policies make a single long solve undesirable.
Use attempt-state signals.
Completion reason, generated-token count, and finalizer use are inexpensive and highly informative. They can be logged by the serving layer without inspecting hidden reasoning or adding a large router. The strong performance of the cheap feature gate suggests that lightweight serving metadata can capture much of the recoverability signal available in this setting.
Treat answer changes as risk.
Always-intervene baselines can improve aggregate accuracy while still damaging some correct answers. In reliability-sensitive settings, helpful fixes and harmful flips should be reported separately. The operating threshold should reflect the application’s tolerance for regressions, not only its target accuracy or average token budget.
Evaluate the whole serving path.
Action-token savings alone can overstate efficiency. The base attempt, intervention prompts, finalizers, retries, and routing logic all affect cost and latency. We therefore recommend reporting realized total model tokens, extra-call rate, finalizer rate, wall-clock latency, helpful fixes, harmful flips, and a longer-initial-budget comparison.
Expose replayable serving evidence.
For reproducibility, we provide a static replay dashboard at https://huggingface.co/spaces/sevra-space/sevra-replay. The dashboard does not run a live solver; instead, it exposes the precomputed serving metrics used in the paper, including cost–accuracy trade-offs, harmful-flip behavior, and workload-specific failures. This lets readers inspect the deployment trade-off surface without requiring GPUs, Ollama, or access to our run directory.
