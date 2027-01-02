---
type: "raw-source"
title: "Drift-to-Action Controllers: Budgeted Interventions with Online Risk Certificates"
url: "https://arxiv.org/html/2603.08578"
url_aliases: []
url_sha256: "b88e18b2d09000ed"
fetched_at: "2027-01-02T13:00:53Z"
fetch_status: "ok"
added: "2027-01-02T13:00:53Z"
---

# Drift-to-Action Controllers: Budgeted Interventions with Online Risk Certificates

- What this is: Web page from arxiv.org, by Ismail Lamaakal Email ismail lamaakal ac ma, dated 2012-01-02.
- Topics it supports: [[Loop engineering]]
- Why you kept it: How does a drift monitor re-derive the uncertain-verdict threshold when label delays are long?
- Link: <https://arxiv.org/html/2603.08578>

---

Drift-to-Action Controllers: Budgeted Interventions with Online Risk Certificates
Abstract
Deployed machine learning systems face distribution drift, yet most monitoring pipelines stop at alarms and leave the response underspecified under labeling, compute, and latency constraints. We introduce Drift2Act, a drift-to-action controller that treats monitoring as constrained decision-making with explicit safety. Drift2Act combines a sensing layer that maps unlabeled monitoring signals to a belief over drift types with an active risk certificate that queries a small set of delayed labels from a recent window to produce an anytime-valid upper bound \(U_{t}(\delta)\) on current risk. The certificate gates operation: if \(U_{t}(\delta)\leq\tau\), the controller selects low-cost actions (e.g., recalibration or test-time adaptation); if \(U_{t}(\delta)>\tau\), it activates abstain/handoff and escalates to rollback or retraining under cooldowns. In a realistic streaming protocol with label delay and explicit intervention costs, Drift2Act achieves near-zero safety violations and fast recovery at moderate cost on WILDS Camelyon17, DomainNet, and a controlled synthetic drift stream, outperforming alarm-only monitoring, adapt-always adaptation, schedule-based retraining, selective prediction alone, and an ablation without certification. Overall, online risk certification enables reliable drift response and reframes monitoring as decision-making with safety.
1 Introduction
Modern machine learning models are increasingly deployed as long-lived services, where inputs evolve due to changing sensors, users, policies, environments, and feedback loops (Modi et al., 2017; Polyzotis et al., 2019; Perdomo et al., 2020). In such settings, distribution drift is the rule rather than the exception: a system that performs well at launch may degrade weeks later, and the degradation may be global (covariate shift), semantic (concept drift), or localized (subgroup-specific drift) (Quiñonero-Candela et al., 2008; Shimodaira, 2000; Widmer and Kubat, 1996; Tsymbal, 2004; Raji et al., 2020). A large literature addresses catching drift through statistical tests and representation monitoring (Gretton et al., 2012; Rabanser et al., 2019), and a growing literature studies adapting models via test-time adaptation and continual learning (Wang et al., 2021; Kirkpatrick et al., 2017). However, production reliability requires a third ingredient: once evidence of drift appears, the system must decide what to do next under real operational constraints (Modi et al., 2017; Polyzotis et al., 2019).
Two gaps persist in current practice. First, drift detection often ends at an alarm (Rabanser et al., 2019). Alarms are not actions: they do not specify whether to recalibrate, adapt, request labels, retrain, or roll back, nor do they account for budgets, latency, cooldowns, and governance constraints (Modi et al., 2017; Polyzotis et al., 2019; Raji et al., 2020). Second, adaptation is frequently applied without verified safety (Wang et al., 2021). Under delayed supervision, a system may silently operate in an unsafe regime, or may overreact and incur unnecessary cost. These gaps are amplified at scale, where heterogeneous streams and limited labeling capacity make it infeasible to continuously validate performance (Modi et al., 2017; Polyzotis et al., 2019).
We propose a unified approach that treats monitoring as decision-making with safety. Our method introduces an active risk certificate that produces an anytime-valid upper bound \(U_{t}(\delta)\) on the current windowed risk \(R_{t}\) using a small number of labels sampled from the live stream. The certificate functions as a safety layer: if \(U_{t}(\delta)\leq\tau\) the system can operate normally and apply inexpensive corrections, while if \(U_{t}(\delta)>\tau\) the system triggers an explicit fallback (abstain/handoff) and escalates to stronger interventions such as rollback or retraining. To translate drift evidence into effective actions, we additionally maintain a belief state \(b_{t}(d)=\mathbb{P}(D_{t}=d\mid z_{1:t})\) over drift types \(d\in\{\mathrm{none},\mathrm{covariate},\mathrm{concept},\mathrm{subgroup}\}\) derived from representation, uncertainty, and calibration monitors. The controller then selects actions by maximizing a belief-weighted utility under budget and cooldown constraints.
Our evaluation uses a realistic streaming protocol with delayed labels, explicit intervention costs, and heavy-action cooldowns. Across WILDS Camelyon17, DomainNet, and a controlled synthetic drift stream, the proposed controller achieves near-zero safety violations at moderate cost, dominating the safety–cost frontier in Figure 2(a) and recovering rapidly after drift events in Figure 2(b). Table 1 summarizes improvements in safety, recovery time, and worst-group robustness relative to alarm-only monitoring, adapt-always baselines, and schedule-driven retraining.
Our contributions are threefold: We introduce an active, anytime-valid risk certificate for drift monitoring under delayed supervision, we develop a belief-driven controller that maps drift evidence to cost-aware interventions under operational constraints, and we propose a streaming evaluation protocol that jointly measures safety, recovery, and operational cost.
2 Related Work
Drift detection and monitoring. Classical drift detection is closely related to sequential change-point testing, including CUSUM-style procedures and Page–Hinkley-type tests (Page, 1954; Hinkley, 1970), and stream-specific detectors that adapt windows or monitor error-rate statistics online (Bifet and Gavaldà, 2007; Gama et al., 2004; Gama et al., 2014). Modern drift monitoring often uses representation-based two-sample testing, where changes are detected in an embedding space rather than raw inputs, including kernel Maximum Mean Discrepancy (MMD) tests (Gretton et al., 2012) and learned test statistics (Kirchler et al., 2020). Another widely used paradigm is classifier two-sample testing, which trains a discriminator to separate reference vs. recent samples and uses its accuracy/AUC as a shift signal (Lopez-Paz and Oquab, 2016). Empirical studies highlight that dataset-shift detectors can fail silently or over-trigger depending on the shift type and monitoring choice (Rabanser et al., 2019). Related work also studies specific shift structures such as label shift, with black-box estimation and detection procedures (Lipton et al., 2018). In our paper, these monitoring signals are not endpoints; they are inputs to a belief state that drives interventions.
Adaptation under distribution shift. A large literature updates models online under shift using unlabeled or sparsely labeled deployment data, including test-time adaptation (TTA) and self-supervised test-time training (Wang et al., 2021; Sun et al., 2020). These methods can be effective for covariate and representation drift, but may be unstable under semantic changes or feedback loops, motivating safety-aware gating. Continual learning methods address non-stationarity by preventing catastrophic forgetting, using regularization, replay, or exemplar-based updates (Kirkpatrick et al., 2017; Lopez-Paz and Ranzato, 2017; Rebuffi et al., 2017; Li and Hoiem, 2016). Our controller treats adaptation as one action among several (including label acquisition, rollback, and retraining) and uses online risk certification to avoid prolonged unverified operation.
Selective prediction and uncertainty. Selective prediction (abstention) reduces harm by deferring uncertain examples, with theoretical and empirical work on risk–coverage trade-offs and learned selection modules (Geifman and El-Yaniv, 2017; Geifman and El-Yaniv, 2019). Uncertainty estimation tools that commonly support abstention and monitoring include deep ensembles and approximate Bayesian inference via dropout (Lakshminarayanan et al., 2017; Gal and Ghahramani, 2016), as well as confidence and calibration diagnostics (Guo et al., 2017). We include abstain/handoff as a safe fallback, but trigger it using a certified upper bound on current risk rather than confidence alone.
Conformal inference and risk control. Conformal prediction provides distribution-free predictive inference under exchangeability (Vovk et al., 2005), and recent work generalizes conformal ideas to control broader risk functionals beyond coverage (Angelopoulos et al., 2022). In parallel, confidence sequences provide anytime-valid bounds for streaming means under bounded observations and optional stopping (Kirchler et al., 2020). Our active risk certificate builds on these anytime-valid ideas to upper-bound windowed deployment risk using a small, randomly sampled labeled subset, and then integrates the bound directly into the control loop.
ML systems, governance, and monitoring at scale. Production ML monitoring emphasizes logging, alerting, and remediation under operational constraints, while documenting and auditing model behavior via standardized reporting artifacts (Sculley et al., 2015; Breck et al., 2017; Mitchell et al., 2019; Gebru et al., 2021). Benchmarks for distribution shift help evaluate monitoring and adaptation realistically, including WILDS (Koh et al., 2021) and DomainNet streams commonly instantiated via multi-source domain adaptation benchmarks. Our framework aligns with this systems view by producing auditable certification signals and explicit actions with costs/cooldowns, evaluated under a streaming protocol that reports safety violations and worst-group robustness.
In summary, prior work addresses detection, adaptation, or abstention in isolation. We unify these components by framing drift monitoring as a constrained decision problem with an anytime-valid safety certificate that gates action selection.
3 Sensing Layer: Monitoring Signals and Belief over Drift Type
The sensing layer summarizes recent deployment behavior into a compact evidence vector that can be computed with little or no immediate supervision. This evidence is then mapped into a belief over drift types, enabling downstream actions that depend on whether the system is facing covariate shift, concept shift, or localized subgroup drift.
3.1 Monitoring windows and representations
At each time step \(t\), the system maintains a recent input window \(\mathcal{B}_{t}=\{x_{t-n+1},\dots,x_{t}\}\) and a reference window \(\mathcal{B}_{\mathrm{ref}}\) that represents nominal conditions. We monitor drift in a representation space induced by the deployed model through an embedding function \(g_{\theta}:\mathcal{X}\rightarrow\mathbb{R}^{p}\):
In this equation, \(x\in\mathcal{X}\) is an input, \(\theta\) are the current model parameters, \(g_{\theta}(\cdot)\) is the feature extractor, and \(r\in\mathbb{R}^{p}\) is the embedding used by the monitors. We denote the sets of embeddings from the recent and reference windows by
Here \(\mathcal{R}_{t}\) and \(\mathcal{R}_{\mathrm{ref}}\) are the monitored embedding collections for the recent and reference windows, respectively.
3.2 Evidence signals
We compute complementary drift signals that capture representation shift, uncertainty drift, and calibration degradation. The first signal is a kernel two-sample statistic (MMD) computed between \(\mathcal{R}_{t}\) and \(\mathcal{R}_{\mathrm{ref}}\):
In this equation, \(\phi(\cdot)\) is the feature map of a positive definite kernel, \(|\mathcal{R}_{t}|\) and \(|\mathcal{R}_{\mathrm{ref}}|\) are window sizes, and \(\mathrm{MMD}^{2}_{t}\) increases when the embedding distribution departs from nominal conditions.
The second signal is an uncertainty drift score based on predictive entropy. The model produces class probabilities \(p_{\theta}(y\mid x)\), and we define the entropy for an input \(x\) as
Here \(\mathcal{Y}\) is the label set and \(H_{\theta}(x)\) is higher when the model is less confident. We compare mean entropy in the recent and reference windows:
In this equation, \(\Delta H_{t}\) captures shifts in uncertainty that often correlate with out-of-distribution inputs or changes in class-conditional structure.
When delayed labels are available, we also monitor calibration drift using a streaming ECE proxy computed on the labeled set available at time \(t\), denoted \(\mathcal{S}_{t}\) (defined in Appendix A). Let \(q_{\theta}(x)=\max_{y}p_{\theta}(y\mid x)\) be the model confidence and let \(\{I_{b}\}_{b=1}^{B}\) be confidence bins. The ECE estimate is
In this equation, \(\mathcal{S}_{t,b}=\{(x,y)\in\mathcal{S}_{t}:q_{\theta}(x)\in I_{b}\}\) is the labeled subset in bin \(b\), \(\mathrm{acc}_{b}(t)\) is the empirical accuracy in that bin, and \(\mathrm{conf}_{b}(t)\) is the empirical mean confidence in that bin. We use \(\Delta\mathrm{ECE}_{t}=\mathrm{ECE}_{t}-\mathrm{ECE}_{\mathrm{ref}}\) as a drift signal, where \(\mathrm{ECE}_{\mathrm{ref}}\) is computed under nominal conditions.
We concatenate these monitors into a single evidence vector
In this equation, \(m\) is the number of active monitors.
3.3 Belief over drift type
We model drift type as a latent discrete state \(D_{t}\) taking values in
The belief state is the posterior probability of each drift type given evidence up to time \(t\):
In this equation, \(z_{1:t}=\{z_{1},\dots,z_{t}\}\) is the evidence history and \(b_{t}(d)\) is the probability assigned to type \(d\).
We compute \(b_{t}(d)\) using a lightweight Markov belief update with a transition model and an evidence likelihood. Let \(T_{d^{\prime}d}=\mathbb{P}(D_{t}=d\mid D_{t-1}=d^{\prime})\) be the transition matrix and let \(p(z_{t}\mid D_{t}=d)\) be the likelihood of observing evidence \(z_{t}\) under drift type \(d\). The update is
In these equations, \(\tilde{b}_{t}(d)\) is the predicted belief before incorporating the new evidence, the numerator multiplies the predicted belief by the likelihood of the observed evidence under type \(d\), and the denominator normalizes the distribution so that \(\sum_{d\in\mathcal{D}}b_{t}(d)=1\). We fit \(p(z_{t}\mid D_{t}=d)\) on synthetic drift episodes constructed from the base dataset, enabling drift-type inference directly from monitoring signals.
4 Active Risk Certificate: Online Safety Layer
This section introduces an active risk certificate that provides an anytime-valid upper bound on current deployment risk using only a small number of labels sampled from the live stream. The certificate acts as a safety layer that gates operational decisions: when the bound indicates potential violation of a target risk threshold, the system triggers a safe fallback and escalates interventions (see Appendix B for more details).
4.1 Windowed risk under delayed supervision
At time \(t\), we define a recent evaluation window that represents the current deployment regime:
where \(N\) is the window length and \(W_{t}\) indexes the most recent \(N\) time steps. The (windowed) deployment risk is the mean loss over examples in \(W_{t}\):
In these equations, \(\ell_{i}\in[0,1]\) is the per-example loss at index \(i\) and \(\ell(\cdot,\cdot)\) is a bounded task loss (for classification, \(\ell_{i}=\mathbb{I}(\hat{y}_{\theta}(x_{i})\neq y_{i})\)). The quantity \(R_{t}\) captures the current error/risk level in the most recent regime. Because labels may be delayed, the system cannot evaluate all \(\ell_{i}\) in \(W_{t}\); it instead adaptively requests labels for a subset of indices.
4.2 Active label sampling within the window
Let \(Q_{t}\subseteq W_{t}\) denote the set of indices in the current window for which labels are requested and observed by time \(t\) (or by a short fixed evaluation delay). The controller determines the sample size \(|Q_{t}|=n_{t}\) based on drift evidence and budget constraints. For each queried index \(i\in Q_{t}\), the system obtains \(y_{i}\) and computes the realized loss \(\ell_{i}\). The empirical risk on queried points is
In this equation, \(\widehat{R}_{t}\) is a sample mean of losses computed from the queried subset, \(n_{t}\) is the number of queried labels, and \(Q_{t}\) is selected by uniformly sampling indices from \(W_{t}\) (or by uniform sampling within each slice, when slice guarantees are desired). Uniform sampling is the key condition that allows finite-sample validity of the certificate with minimal assumptions about drift.
4.3 Anytime-valid upper confidence bound
We construct an anytime-valid upper bound \(U_{t}(\delta)\) on the true window risk \(R_{t}\) from the queried losses. Let \(\delta\in(0,1)\) be a target failure probability. We define a nonnegative confidence radius \(\mathrm{rad}(n_{t},\delta)\) such that
and set the certificate as
In these equations, \(\widehat{R}_{t}\) is the empirical risk on the queried subset, \(\mathrm{rad}(n_{t},\delta)\) is an anytime-valid uncertainty term that shrinks as more labels are queried, and \(U_{t}(\delta)\) is the certified upper bound on current risk. We instantiate \(\mathrm{rad}(\cdot,\cdot)\) using a confidence-sequence construction for bounded random variables, ensuring validity under optional stopping and adaptive query schedules. The explicit form and proof are provided in Appendix D.
4.4 Safety gating and escalation
The certificate gates operation with respect to a target risk threshold \(\tau\in(0,1)\):
In this decision rule, \(U_{t}(\delta)\leq\tau\) certifies that current risk is below the target threshold, enabling normal operation and inexpensive interventions (e.g., recalibration). When \(U_{t}(\delta)>\tau\), the system treats the regime as potentially unsafe and triggers a fallback policy (e.g., abstain/handoff) while escalating to stronger actions such as label acquisition, rollback, or retraining:
This gating mechanism separates monitoring evidence (which suggests risk may be rising) from certified safety (which bounds the risk using labeled verification).
4.5 Label efficiency through targeted verification
The controller uses drift evidence \(z_{t}\) and the drift-type belief \(b_{t}\) (Section 3) to decide when to query labels for certification. Specifically, it increases \(n_{t}\) when monitors indicate rising drift or when the certificate uncertainty \(\mathrm{rad}(n_{t},\delta)\) is large relative to the safety margin \(\tau-\widehat{R}_{t}\), and it decreases \(n_{t}\) when evidence is stable and the certificate is tight. This creates an explicit coupling between “Catch” and “Operate”: labels are treated as a limited operational resource that is spent primarily when needed to maintain certified safety.
4.6 Safety guarantee
Theorem 1 (Certified safe operation under random window sampling). Assume that at each time \(t\) the queried set \(Q_{t}\) is obtained by uniform random sampling from the window \(W_{t}\) (or by uniform sampling within pre-defined strata) and that the loss satisfies \(\ell_{i}\in[0,1]\). Then, for any \(\delta\in(0,1)\), the certificate in Eq. (18) satisfies
Consequently, with probability at least \(1-\delta\), the system never remains in an unsafe regime without the certificate indicating a violation: whenever \(R_{t}>\tau\), it holds that \(U_{t}(\delta)>\tau\), and the gating rule activates fallback and escalation. A proof and the concrete confidence-sequence construction are given in Appendix D.
5 Drift-to-Action Controller
This section converts drift evidence and the active risk certificate into concrete operational interventions. The controller is designed to be deployable: it selects from a small action set, respects budgets and cooldowns, and escalates only when safety is threatened.
5.1 Decision variables and objective
At each time step \(t\), the controller observes the current evidence vector \(z_{t}\) (Section 3), the belief state \(b_{t}(\cdot)\) over drift types, and the current safety certificate \(U_{t}(\delta)\) (Section 4). It then selects an action \(a_{t}\in\mathcal{A}\) (Table 2) and, when applicable, a label request size \(k_{t}\) for the label-query action.
We express the controller goal as minimizing expected cumulative task loss plus operational cost, while maintaining certified safety whenever the system is allowed to predict:
In this optimization, \(\pi\) denotes a policy mapping the controller’s observations to actions, \(\ell_{t}=\ell(\hat{y}_{\theta}(x_{t}),y_{t})\) is the per-step task loss, \(c(a_{t})\) is the per-step operational cost from Section A.5, and \(\lambda\geq 0\) trades off predictive performance against operational burden. The constraint states that the system must either be certified safe, meaning \(U_{t}(\delta)\leq\tau\), or operate under an explicit fallback mode (abstain/handoff) that prevents unverified predictions.
5.2 Operational constraints: budgets and cooldowns
Real systems cannot retrain or roll back arbitrarily often. We model two classes of constraints. First, a labeling budget limits the total number of requested labels:
where \(k_{t}\) is the number of labels requested at time \(t\) and \(B_{\mathrm{lab}}\) is a fixed labeling budget. Second, heavy interventions have cooldowns. Let \(\Delta_{\mathrm{rt}}\) and \(\Delta_{\mathrm{rb}}\) be cooldown durations for retraining and rollback. If \(t_{\mathrm{last}}^{\mathrm{rt}}\) is the most recent time a retrain was triggered, the retrain feasibility constraint is
and analogously for rollback with \(A_{5}\) and \(\Delta_{\mathrm{rb}}\). In these constraints, \(\Delta_{\mathrm{rt}}\) and \(\Delta_{\mathrm{rb}}\) capture engineering and infrastructure limitations such as retraining time, deployment approvals, and rollback validation.
5.3 Receding-horizon utility under safety gating
Rather than solving a full sequential decision problem, we use a receding-horizon utility that is simple, robust, and practical to implement. For each candidate action \(a\in\mathcal{A}\), we compute a one-step utility that combines predicted risk reduction and operational cost:
In this equation, \(\Delta_{t}(a)\) is the predicted improvement from taking action \(a\) (larger is better), \(c(a)\) is the operational cost, and \(\mathrm{Viol}_{t}(a)\) is a penalty that discourages actions leading to uncertified operation. The weight \(\gamma>0\) enforces safety preferences. The controller selects
where \(\mathcal{A}_{t}^{\mathrm{feas}}\subseteq\mathcal{A}\) is the set of feasible actions at time \(t\) after enforcing budget and cooldown constraints.
We define \(\Delta_{t}(a)\) using the drift-type belief \(b_{t}(d)\) to encode that different drifts benefit from different interventions:
where \(G(d,a)\) is a gain table specifying the expected benefit of action \(a\) under drift type \(d\). In this definition, \(\mathcal{D}=\{\mathrm{none},\mathrm{covariate},\mathrm{concept},\mathrm{subgroup}\}\) is the drift-type set, \(b_{t}(d)\) is the posterior probability of drift type \(d\), and \(G(d,a)\) can be learned from historical rollouts or calibrated via synthetic drift simulations. This design yields a controller that is interpretable and easily extensible: gains can be updated without changing the certificate.
5.4 Safety-first escalation logic
The certificate \(U_{t}(\delta)\) gates the action space. When the certificate indicates potential violation, the controller prioritizes immediate safety via fallback and then schedules stronger interventions:
In this rule, \(A_{6}\) is abstain/handoff, which prevents unverified predictions, and \(\{A_{5},A_{4}\}\) represent rollback and retraining, which restore or improve performance. When the certificate is safe, the controller selects low-cost corrective actions that match the dominant drift type in \(b_{t}\):
This separation ensures that safety violations trigger immediate protective behavior, while normal operation remains cost-efficient.
6 Benchmarks, baselines, and main results
We evaluate on two real drift benchmarks and one controlled synthetic drift stream. The first benchmark is WILDS Camelyon17 (Koh et al., 2021; Bándi et al., 2019), where environments correspond to hospitals and distribution shift arises from site-specific acquisition artifacts. The stream orders hospitals to induce multiple drift transitions, including a return to a previously seen hospital to test whether controllers avoid irreversible overreaction. The second benchmark is DomainNet (Peng et al., 2019), which exhibits large domain gaps across sketch, clipart, painting, real, and quickdraw; the stream orders domains to induce heavy representation and covariate drift. The synthetic benchmark, SyntheticDrift-CIFAR, composes sudden covariate drift (corruption severity) (Hendrycks and Dietterich, 2019), gradual concept drift (class-conditional remapping ramped by \(\alpha_{t}\)) (Gama et al., 2014; Tsymbal, 2004), and subgroup drift (a minority slice receives a style transform) (Gebru et al., 2021; Sagawa et al., 2020), enabling controlled tests of safety and recovery.
All methods use the same monitoring signals and belief model, and differ only in how they act. The Alarm-only baseline raises alarms when evidence exceeds a threshold but performs no interventions (Rabanser et al., 2019). The Adapt-always baseline performs test-time adaptation continuously (Wang et al., 2021). The Retrain-on-schedule baseline retrains periodically and ignores drift evidence, reflecting common production heuristics (Modi et al., 2017). The Selective prediction only baseline abstains based on uncertainty but does not adapt or retrain (Geifman and El-Yaniv, 2017; Lakshminarayanan et al., 2017). The Controller (no certificate) ablation selects actions using belief-weighted gains but does not gate operation using the certified bound \(U_{t}(\delta)\). The proposed Controller + certificate uses full safety gating and active risk verification (Kirchler et al., 2020).
Table 1 summarizes the primary metrics used throughout the paper: total operational cost \(C_{\mathrm{tot}}\), safety violations \(V\), detection delay \(T_{\mathrm{det}}\), recovery time \(T_{\mathrm{rec}}\), and minimum worst-group accuracy over drift windows. Figure 2(a) visualizes the safety–cost trade-off by plotting \(V\) against \(C_{\mathrm{tot}}\) for each method, showing that the certified controller occupies the low-violation region at moderate cost. Figure 2(b) illustrates the temporal recovery dynamics around a drift onset, including intervention markers that indicate when major actions are executed (see Appendix F for more results).
7 Conclusion
We reframed drift monitoring as decision-making under operational constraints. Our drift-to-action controller combines drift note: a belief over drift types from unlabeled monitors, an active risk certificate that provides an anytime-valid upper bound on current risk from a small set of randomly sampled delayed labels, and a cost-aware policy that selects interventions under budgets and cooldowns. In realistic streaming evaluations with label delay, this reduces safety violations and speeds recovery at moderate cost compared to alarm-only monitoring, always-on adaptation, and schedule-based retraining.
References
- Conformal risk control. arXiv preprint. External Links: 2208.02814, Link Cited by: §2.
- From detection of individual metastases to classification of lymph node status at the patient level: the camelyon17 challenge. IEEE Transactions on Medical Imaging 38 (2), pp. 550–560. External Links: Document Cited by: §6.
- Learning from time-changing data with adaptive windowing. In Proceedings of the 2007 SIAM International Conference on Data Mining (SDM), pp. 443–448. External Links: Document, Link Cited by: §2.
- The ml test score: a rubric for ml production readiness and technical debt reduction. In 2017 IEEE International Conference on Big Data (Big Data), pp. 1123–1132. External Links: Document, Link Cited by: §2.
- Dropout as a bayesian approximation: representing model uncertainty in deep learning. In Proceedings of the 33rd International Conference on Machine Learning (ICML), External Links: Link Cited by: §2.
- Learning with drift detection. In Proceedings of the 17th Brazilian Symposium on Artificial Intelligence (SBIA), pp. 286–295. External Links: Document, Link Cited by: §2.
- A survey on concept drift adaptation. ACM Computing Surveys 46 (4), pp. 44:1–44:37. External Links: Document, Link Cited by: §2, §6.
- Datasheets for datasets. Communications of the ACM 64 (12), pp. 86–92. External Links: Document, Link Cited by: §2, §6.
- Selective classification for deep neural networks. In Advances in Neural Information Processing Systems (NeurIPS), External Links: Link Cited by: §2, §6.
- SelectiveNet: a deep neural network with an integrated reject option. In Proceedings of the 36th International Conference on Machine Learning (ICML), External Links: Link Cited by: §2.
- A kernel two-sample test. In Journal of Machine Learning Research, Vol. 13, pp. 723–773. External Links: Link Cited by: §1, §2.
- On calibration of modern neural networks. Proceedings of the 34th International Conference on Machine Learning (ICML). External Links: Link Cited by: §2.
- Benchmarking neural network robustness to common corruptions and perturbations. In International Conference on Learning Representations (ICLR), External Links: Link Cited by: §6.
- Inference about the change-point in a sequence of random variables. Biometrika 57 (1), pp. 1–17. External Links: Document, Link Cited by: §2.
- Two-sample testing using deep learning. External Links: 1910.06239, Link Cited by: §2, §2, §6.
- Overcoming catastrophic forgetting in neural networks. Vol. 114. External Links: Document, Link Cited by: §1, §2.
- WILDS: a benchmark of in-the-wild distribution shifts. External Links: 2012.07421, Link Cited by: §2, §6.
- Simple and scalable predictive uncertainty estimation using deep ensembles. In Advances in Neural Information Processing Systems (NeurIPS), External Links: Link Cited by: §2, §6.
- Learning without forgetting. In European Conference on Computer Vision (ECCV), pp. 614–629. External Links: Document, Link Cited by: §2.
- Detecting and correcting for label shift with black box predictors. arXiv preprint. External Links: 1802.03916, Link Cited by: §2.
- Revisiting classifier two-sample tests. arXiv preprint. External Links: 1610.06545, Link Cited by: §2.
- Gradient episodic memory for continual learning. In Advances in Neural Information Processing Systems (NeurIPS), External Links: Link Cited by: §2.
- Model cards for model reporting. In Proceedings of the Conference on Fairness, Accountability, and Transparency (FAccT), External Links: Document, Link Cited by: §2.
- TFX: a tensorflow-based production-scale machine learning platform. In KDD 2017, Cited by: §1, §1, §6.
- Continuous inspection schemes. In Biometrika, Vol. 41, pp. 100–115. External Links: Document, Link Cited by: §2.
- Moment matching for multi-source domain adaptation. In Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV), pp. 1406–1415. External Links: Link Cited by: §6.
- Performative prediction. In International Conference on Machine Learning, External Links: Link Cited by: §1.
- Data validation for machine learning. In Proceedings of Machine Learning and Systems, A. Talwalkar, V. Smith, and M. Zaharia (Eds.), Vol. 1, pp. 334–347. External Links: Link Cited by: §1, §1.
- J. Quiñonero-Candela, M. Sugiyama, A. Schwaighofer, and N. D. Lawrence (Eds.) Dataset shift in machine learning. The MIT Press. External Links: Document, Link Cited by: §1.
- Failing loudly: an empirical study of methods for detecting dataset shift. In Advances in Neural Information Processing Systems, External Links: Link Cited by: §1, §1, §2, §6.
- Closing the AI accountability gap: defining an end-to-end framework for internal algorithmic auditing. In Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency, External Links: Link Cited by: §1, §1.
- ICaRL: incremental classifier and representation learning. In 2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR), Vol. , pp. 5533–5542. External Links: Document Cited by: §2.
- Distributionally robust neural networks for group shifts: on the importance of regularization for worst-group generalization. In International Conference on Learning Representations (ICLR), External Links: Link Cited by: §6.
- Hidden technical debt in machine learning systems. In Advances in Neural Information Processing Systems (NeurIPS), Workshop on Software Engineering for Machine Learning, External Links: Link Cited by: §2.
- Improving predictive inference under covariate shift by weighting the log-likelihood function. Journal of Statistical Planning and Inference 90 (2), pp. 227–244. External Links: Document, Link Cited by: §1.
- Test-time training with self-supervision for generalization under distribution shifts. In International Conference on Machine Learning (ICML), External Links: Link Cited by: §2.
- The problem of concept drift: definitions and related work. Department of Computer Science, Trinity College Dublin. External Links: Link Cited by: §1, §6.
- Algorithmic learning in a random world. Springer. External Links: Document, Link Cited by: §2.
- Tent: fully test-time adaptation by entropy minimization. In International Conference on Learning Representations (ICLR), External Links: Link Cited by: §1, §1, §2, §6.
- Learning in the presence of concept drift and hidden contexts. Machine Learning 23 (1), pp. 69–101. External Links: Document, Link Cited by: §1.
Appendix
Appendix A Problem Setup and Operating Constraints
We consider a deployed learning system that processes a potentially non-stationary stream over a finite horizon \(t\in\{1,\dots,T\}\). At each time step \(t\), the system receives an input \(x_{t}\in\mathcal{X}\), produces an output (prediction or abstention), and may later receive the corresponding label \(y_{t}\in\mathcal{Y}\). Distribution drift is captured by allowing the deployment distribution \(\mathcal{D}_{t}\) governing \((x_{t},y_{t})\) to change with time.
A.1 Streaming data with delayed supervision
We model delayed supervision with an observation time variable \(o_{t}\in\{t,t+1,\dots\}\cup\{\infty\}\) indicating when the label \(y_{t}\) becomes available. The event \(o_{t}=\infty\) represents that \(y_{t}\) is never observed. The set of labeled examples available by time \(t\) is
In this definition, \(i\) indexes an earlier time step at which input \(x_{i}\) was observed, the condition \(o_{i}\leq t\) indicates that its label \(y_{i}\) has arrived by time \(t\), and \(\mathcal{S}_{t}\) is the only supervised data accessible for calibration, adaptation, and retraining decisions at time \(t\). The evolving data-generating process is represented by a time-indexed distribution \(\mathcal{D}_{t}\) for pairs \((x_{t},y_{t})\), allowing temporal, covariate, label, concept, or subgroup shifts.
A.2 Predictive model and outputs
The deployed predictor is parameterized by \(\theta\) and outputs a categorical distribution:
Here \(h_{\theta}:\mathcal{X}\rightarrow\mathbb{R}^{|\mathcal{Y}|}\) maps an input \(x\) to logits, \(\mathrm{softmax}(\cdot)\) converts logits into class probabilities, \(p_{\theta}(y\mid x)\) is the predicted probability assigned to label \(y\in\mathcal{Y}\), and \(\theta\) denotes all model parameters. The system’s point prediction is
where \(\hat{y}_{\theta}(x)\) is the most probable class under the predictive distribution.
A.3 Drift evidence from unlabeled monitoring
To sense drift without requiring immediate labels, the system maintains two unlabeled buffers: a reference buffer \(\mathcal{B}_{\mathrm{ref}}\) representing nominal conditions and a recent buffer \(\mathcal{B}_{t}\) of size \(n\) containing the most recent inputs,
A suite of monitoring functions computes statistics comparing these buffers, producing an evidence vector
In this equation, \(M_{j}(\cdot,\cdot)\) denotes the \(j\)-th monitor, such as a representation discrepancy measure, a two-sample classifier score, or an uncertainty shift statistic. The vector \(z_{t}\) aggregates heterogeneous drift signals into a fixed-dimensional summary that can be computed online and passed to the belief model and controller.
A.4 Interventions and action space
At each time step \(t\), the system selects an intervention \(a_{t}\) from a discrete action set \(\mathcal{A}\). Actions represent operational responses available in real deployments, including inexpensive adjustments (e.g., recalibration), medium-cost responses (e.g., test-time adaptation), and heavy-weight interventions (e.g., retraining or rollback). Table 2 defines each action precisely and assigns a normalized operational cost used throughout the paper.
A.5 Cost model
We represent deployment burden with a nonnegative cost function \(c:\mathcal{A}\rightarrow\mathbb{R}_{\geq 0}\). To reflect distinct operational constraints, we decompose cost into labeling, compute, and latency components:
In this equation, \(c_{\mathrm{label}}(a_{t})\) quantifies human annotation or review effort (relevant for \(A_{3}\) and potentially \(A_{6}\)), \(c_{\mathrm{comp}}(a_{t})\) measures computational overhead (dominant for \(A_{2}\) and \(A_{4}\)), and \(c_{\mathrm{lat}}(a_{t})\) captures latency or throughput degradation induced by the intervention. The cumulative operational cost over the deployment horizon is
where \(c(a_{t})\) is the per-step cost and \(C_{\mathrm{tot}}\) summarizes the overall resource and process burden.
A.6 Safety objective under drift
We evaluate predictive quality using a bounded loss function \(\ell(\hat{y},y)\in[0,1]\), such as the zero-one loss for classification. The population risk at time \(t\) is
In this definition, \(\mathcal{D}_{t}\) is the time-dependent deployment distribution, \(\hat{y}_{\theta}(x)\) is the model’s predicted label under parameters \(\theta\), and \(\ell(\cdot,\cdot)\) is the task loss. The primary safety requirement is to keep risk below a target threshold \(\tau\) whenever the system produces an automated prediction:
When the system can abstain and hand off uncertain cases, it uses an acceptance function \(s_{t}:\mathcal{X}\rightarrow\{0,1\}\), where \(s_{t}(x)=1\) indicates that the system predicts and \(s_{t}(x)=0\) indicates abstention. The selective risk and coverage are
In these equations, \(R_{t}^{\mathrm{sel}}\) measures error conditional on the system choosing to predict, and \(\kappa_{t}\) is the fraction of inputs receiving automated predictions. The safety requirement with abstention is
where \(\kappa_{\min}\) enforces a minimum coverage level, preventing degenerate solutions that satisfy safety by abstaining on nearly all inputs.
A.7 Evaluation metrics
We evaluate monitoring-and-control methods using metrics that reflect both reliability and operational constraints. In controlled streaming evaluations, we denote by \(t_{0}\) the onset time of a drift event. Let \(\mathrm{Alarm}_{t}\in\{0,1\}\) indicate whether the monitoring stack triggers an alarm at time \(t\). The detection delay is
Here \(T_{\mathrm{det}}\) is the number of time steps between drift onset and the first alarm, measuring how quickly the monitoring layer detects change.
To measure how quickly the system returns to safe operation after drift, we define a deployed risk metric \(R_{t}^{\star}\) that equals \(R_{t}\) when the system always predicts and equals \(R_{t}^{\mathrm{sel}}\) when abstention is enabled. The recovery time is
In this equation, \(T_{\mathrm{rec}}\) counts the time steps from drift onset until the deployed risk metric falls below the safety threshold \(\tau\).
We quantify unsafe operation through the number of safety violations over the horizon:
Here \(\mathbb{I}(\cdot)\) is an indicator function, and \(V\) counts the total number of time steps where deployed risk exceeds the target threshold.
To assess subgroup robustness under drift, we assume a set of groups \(\mathcal{G}\), such as demographic groups, domains, or discovered clusters. The worst-group accuracy at time \(t\) is
In this definition, \(g(x)\) denotes the group membership of input \(x\), the conditional probability measures accuracy within group \(g\), and the minimum over \(\mathcal{G}\) isolates the most adversely affected group at time \(t\). Alongside \(T_{\mathrm{det}}\), \(T_{\mathrm{rec}}\), and \(V\), we report the cumulative operational cost \(C_{\mathrm{tot}}\) from Eq. (8), yielding a joint view of reliability, responsiveness, and operational burden.
Appendix B Algorithm
Algorithm 1 summarizes the complete online loop. The loop updates monitoring signals, drift-type belief, and the active risk certificate; it then selects an action under feasibility constraints, applies the action, and logs outcomes for auditing and later analysis.
Appendix C Experiments
We evaluate drift monitoring and response in a streaming setting where data arrive sequentially and the deployed system must decide when to recalibrate, adapt, request labels, retrain, roll back, or fall back (see Appendix E for more details). The stream is constructed by concatenating either time-ordered chunks (when timestamps exist) or environment-ordered chunks (when datasets are organized by domains). Let \(\{\mathcal{E}_{1},\dots,\mathcal{E}_{K}\}\) denote environments (e.g., hospitals in Camelyon17 or domains in DomainNet). The stream assigns each interval to one environment:
In this equation, \(\mathcal{D}^{(k)}\) is the environment-specific distribution for \(\mathcal{E}_{k}\), \(T_{k}\) is the final time index of environment \(k\), and \(T_{0}=0\). This protocol produces realistic distribution transitions while preserving within-environment temporal coherence.
To test robustness beyond discrete domain switches, we also use mixture-controlled drift schedules that interpolate between a nominal distribution \(\mathcal{D}^{\mathrm{ref}}\) and a shifted distribution \(\mathcal{D}^{\mathrm{shift}}\):
Here \(\alpha_{t}\in[0,1]\) is a time-varying drift intensity, with \(\alpha_{t}=0\) representing nominal conditions and \(\alpha_{t}=1\) representing fully shifted conditions. We instantiate three drift patterns via \(\alpha_{t}\). Sudden drift uses \(\alpha_{t}=\mathbb{I}(t\geq t_{0})\) where \(t_{0}\) is drift onset. Gradual drift uses a sigmoid ramp
where \(\rho>0\) controls the ramp speed. Recurring drift uses a periodic schedule
where \(P\) is the period length in time steps, producing repeated returns to nominal conditions and repeated drift episodes.
Operational constraints are integrated directly into the evaluation. Each action \(a_{t}\in\mathcal{A}\) incurs a normalized cost \(c(a_{t})\) and heavy interventions are rate-limited by cooldowns. The total deployment burden is measured by
where \(T\) is the stream length. We also simulate realistic annotation pipelines through label delay. If the controller requests the label for index \(i\), the label becomes available after \(d\) steps:
where \(o_{i}\) is the observation time at which \(y_{i}\) arrives. This delay affects both calibration monitoring and risk certification, because losses can only be computed once labels are observed. Table 3 specifies the concrete action costs, prerequisites, and cooldowns used by all methods in the protocol, and it is referenced by the controller when enforcing feasibility constraints.
Appendix D Full theoretical guarantee
This appendix provides a full, self-contained guarantee for the active risk certificate used in Section 4. We first state the probabilistic model under which the certificate is valid, then derive an anytime-valid upper confidence sequence for the mean of bounded losses under adaptive (optional-stopping) label querying, and finally extend the result to selective risk when abstention is enabled.
D.1 Windowed risk, random sampling, and filtration
Fix a time \(t\) and a window length \(N\in\mathbb{N}\). The current deployment regime is represented by the index set
In this equation, \(t\) is the current time index and \(W_{t}\) contains the most recent \(N\) indices.
Each index \(i\in W_{t}\) corresponds to an example \((x_{i},y_{i})\) and an associated bounded loss
In this equation, \(\ell(\cdot,\cdot)\) is the task loss, \(\hat{y}_{\theta}(x_{i})\) is the model prediction at index \(i\), and the bound \([0,1]\) holds for standard classification losses such as \(\mathbb{I}(\hat{y}_{\theta}(x_{i})\neq y_{i})\).
The windowed (finite-population) risk is the mean loss over the current window:
In this equation, \(R_{t}\) is the quantity we want to upper bound online.
The certificate queries \(n_{t}\) labels by sampling indices uniformly at random from \(W_{t}\). Let
where \(\mathrm{Unif}(W_{t})\) denotes the uniform distribution over the set \(W_{t}\). The sampling may be done with replacement; sampling without replacement is discussed in Section D.6. The observed queried losses are
In this equation, \(X_{t,j}\) is the loss of the \(j\)-th randomly sampled index within the window at time \(t\).
The certificate uses the empirical mean of the queried losses,
where \(n\) is the number of queried labels actually used in the estimate.
To capture adaptive label querying, we define a filtration that represents all information available after \(n\) queried labels in window \(t\):
In this equation, \(z_{1:t}\) is the monitor history and \(\sigma(\cdot)\) denotes the \(\sigma\)-algebra generated by the listed random variables. The query count \(n_{t}\) is allowed to be an \(\mathcal{F}_{t,n}\)-adapted (data-dependent) stopping rule, meaning \(n_{t}\) can depend on past observed evidence and queried labels.
The key validity condition used throughout this appendix is the following.
Condition A (Random auditing within the current window). At each time \(t\), the queried indices \(I_{t,1},\dots,I_{t,n_{t}}\) are sampled uniformly from \(W_{t}\), and the sampling mechanism is independent of the unobserved labels given the already observed history.
This condition allows the certificate to treat the queried losses as an unbiased sample from the window mean risk \(R_{t}\), even when the decision to query more labels is adaptive.
D.2 A time-uniform confidence sequence for bounded means
We derive an anytime-valid upper confidence sequence for a bounded mean under adaptive stopping. The statement is formulated for a generic bounded sequence and then specialized to the windowed risk setting.
Let \(X_{1},X_{2},\dots\) be random variables satisfying
In this equation, \(\mu\) is the unknown mean to be bounded. Define the sample mean
In this equation, \(n\) is the number of samples and \(\widehat{\mu}_{n}\) is their empirical average.
We use Hoeffding’s inequality at each fixed \(n\):
In this inequality, \(\epsilon>0\) is a deviation level and the bound relies only on the fact that \(X_{j}\in[0,1]\).
To make the bound anytime-valid over all \(n\), we allocate failure probability across time using a summable schedule. Let
In this equation, \(\delta\) is the target overall failure probability and \(\delta_{n}\) is the portion allocated to sample size \(n\). The constant is chosen so that the sum is bounded:
In this equation, \(\sum_{n\geq 1}1/n^{2}=\pi^{2}/6\) is the Basel identity, ensuring the total allocated failure probability is exactly \(\delta\).
Define the confidence radius
In this equation, \(n\) is the sample size and \(\mathrm{rad}(n,\delta)\) shrinks as \(n\) increases.
Lemma A.1
(Anytime-valid upper confidence sequence via stitching). For any \(\delta\in(0,1)\) and the radius \(\mathrm{rad}(n,\delta)\) defined above, it holds that
In this probability statement, the event inside holds simultaneously for all sample sizes \(n\), which implies validity under optional stopping.
Proof. For any fixed \(n\), set \(\epsilon=\mathrm{rad}(n,\delta)\) in Hoeffding’s inequality to obtain
In this equation chain, the first step applies Hoeffding, the second step substitutes the definition of \(\mathrm{rad}(n,\delta)\), and the last step simplifies the exponential.
Define the bad event at time \(n\) by
Then, by the union bound,
In this bound, the first inequality uses the union bound, the second uses \(\mathbb{P}(E_{n})\leq\delta_{n}\), and the last uses the summability property shown earlier. Taking complements yields the claim. \(\square\)
A crucial consequence of Lemma A.1 is optional-stopping validity. Let \(\widehat{n}\) be any (possibly random) stopping time that depends on the observed data, such as an adaptive query rule that stops once the bound is sufficiently tight. Since the event in Lemma A.1 holds for all \(n\) simultaneously, it also holds at \(n=\widehat{n}\):
In this equation, \(\widehat{n}\) is data-dependent, yet the bound remains valid because the confidence sequence is time-uniform.
D.3 Applying the confidence sequence to windowed risk certificates
We now map the generic result to the windowed risk certificate at time \(t\). Under Condition A, the queried losses \(X_{t,1},\dots,X_{t,n}\) satisfy
where \(R_{t}\) is the window mean risk. The empirical risk based on \(n\) queried labels is
In this equation, \(\widehat{R}_{t,n}\) is the empirical mean of queried losses within the window at time \(t\).
Define the per-time certificate using the confidence radius:
where \(\delta_{t}\in(0,1)\) is the failure probability budget assigned to time \(t\).
To obtain a guarantee that holds simultaneously over all times \(t\in\{1,\dots,T\}\), we allocate the overall failure probability \(\delta\) across time. A convenient summable choice is
which satisfies \(\sum_{t\geq 1}\delta_{t}=\delta\).
Let \(n_{t}\) be the (possibly adaptive) number of labels queried in window \(t\), and define the deployed certificate as
In this equation, \(U_{t}(\delta)\) is computed from the queried sample mean \(\widehat{R}_{t,n_{t}}\) and the anytime-valid radius evaluated at the random sample size \(n_{t}\).
Theorem A.2
(Anytime-valid window risk certificate under adaptive querying). Assume Condition A holds for each time \(t\), and the loss is bounded as \(L_{t,i}\in[0,1]\). Then with probability at least \(1-\delta\),
In this inequality, the bound holds simultaneously for all times \(t\) and remains valid even when \(n_{t}\) is chosen adaptively from past evidence and previously observed labels.
Proof. Fix a time \(t\). Conditional on the window \(W_{t}\), Lemma A.1 applies to the queried losses in that window, so
Since the bound holds for all \(n\), it holds at \(n=n_{t}\) even if \(n_{t}\) is chosen adaptively:
Define the bad event at time \(t\) by
Then \(\mathbb{P}(B_{t})\leq\delta_{t}\), and applying the union bound across all \(t\geq 1\) yields
Taking complements gives \(\mathbb{P}(\forall t:\ R_{t}\leq U_{t}(\delta))\geq 1-\delta\). \(\square\)
This theorem formalizes the core certificate guarantee used by the controller: even with delayed supervision and adaptive query schedules, as long as auditing samples are uniformly random within the current window, the bound is valid simultaneously over time.
D.4 Safety gating guarantee for non-abstaining operation
We now formalize the safety gating claim used in Theorem 1 of the main text. Suppose the system follows the rule that it only issues predictions when the certificate is below the risk threshold \(\tau\). Let \(\mathrm{Pred}_{t}\in\{0,1\}\) denote whether the system actually produces an automated prediction at time \(t\), with
In this equation, \(\mathrm{Pred}_{t}=1\) means the system predicts and \(\mathrm{Pred}_{t}=0\) means it activates fallback (abstain/handoff).
Corollary A.3 (No unsafe prediction without certificate violation). Under the assumptions of Theorem A.2, with probability at least \(1-\delta\),
In this implication, the system cannot be in a regime where it both predicts and the true window risk exceeds \(\tau\) unless the certificate fails (an event of probability at most \(\delta\)).
Proof. On the event \(\{R_{t}\leq U_{t}(\delta)\ \text{for all $t$}\}\) from Theorem A.2, if \(\mathrm{Pred}_{t}=1\) then \(U_{t}(\delta)\leq\tau\), and therefore
This holds for all \(t\) simultaneously on the same high-probability event. \(\square\)
D.5 Extension: certified selective risk under abstention
When abstention is enabled, the deployed performance metric is typically the selective risk, which conditions on the system choosing to predict. Let \(s_{t}(x)\in\{0,1\}\) be the acceptance function at time \(t\), where \(s_{t}(x)=1\) indicates that the system predicts and \(s_{t}(x)=0\) indicates abstention. For an index \(i\in W_{t}\), define
In these equations, \(S_{t,i}\) is the accept indicator and \(L_{t,i}\) is the loss.
The window coverage is the mean accept rate
In this equation, \(\kappa_{t}\) is the fraction of window points on which the system predicts.
The window selective risk is the average loss conditional on acceptance:
where we define the numerator mean
In these equations, \(m_{t}\) is the mean accepted loss mass and \(\kappa_{t}\) is the mean acceptance rate, so the ratio equals the conditional mean loss.
Under random sampling within the window, each queried index \(I_{t,j}\) yields the pair
In these equations, \(Y_{t,j}\) is the product of loss and acceptance, and \(A_{t,j}\) is the acceptance indicator. Both satisfy bounds \(0\leq Y_{t,j}\leq 1\) and \(0\leq A_{t,j}\leq 1\).
Define the empirical means from \(n\) queried labels:
In these equations, \(\widehat{m}_{t,n}\) estimates \(m_{t}\) and \(\widehat{\kappa}_{t,n}\) estimates \(\kappa_{t}\).
We build an anytime-valid upper bound for \(m_{t}\) and a lower bound for \(\kappa_{t}\). Using the same confidence radius function \(\mathrm{rad}(n,\cdot)\), define
In these equations, \(U^{m}_{t,n}\) is an upper bound on \(m_{t}\) and \(L^{\kappa}_{t,n}\) is a lower bound on \(\kappa_{t}\).
The selective-risk certificate is then formed as an upper bound on the ratio:
In this equation, \(\kappa_{\min}>0\) is the minimum coverage requirement used in the main text, and the \(\max(\cdot,\kappa_{\min})\) term prevents division by a value that is too small.
To allocate overall failure probability, we choose summable schedules \(\delta_{t}^{m}\) and \(\delta_{t}^{\kappa}\) satisfying
for example by setting \(\delta_{t}^{m}=\delta_{t}^{\kappa}=3\delta/(\pi^{2}t^{2})\).
Theorem A.4 (Anytime-valid selective-risk certificate). Assume Condition A holds and \(L_{t,i}\in[0,1]\). With probability at least \(1-\delta\), for all \(t\geq 1\),
and consequently, whenever \(\kappa_{t}\geq\kappa_{\min}\),
In these inequalities, \(U^{\mathrm{sel}}_{t,n_{t}}\) is an anytime-valid upper bound on selective risk.
Proof. The variables \(\{Y_{t,j}\}_{j\geq 1}\) are bounded in \([0,1]\) with mean \(m_{t}\), and the variables \(\{A_{t,j}\}_{j\geq 1}\) are bounded in \([0,1]\) with mean \(\kappa_{t}\). Applying Theorem A.2 separately to each sequence with their respective failure allocations yields the simultaneous bounds in Eq. (48). On that same event, dividing the upper numerator bound by the lower denominator bound gives Eq. (27), and the \(\max(\cdot,\kappa_{\min})\) preserves validity under the coverage constraint. \(\square\)
This extension supports the main-text constraint \(R_{t}^{\mathrm{sel}}\leq\tau\) with \(\kappa_{t}\geq\kappa_{\min}\) by providing a directly certifiable quantity that can be used for gating.
D.6 Sampling without replacement (finite-population correction)
When the controller samples indices without replacement from the window \(W_{t}\), the queried losses form a simple random sample from a finite population. In that case, concentration can be tightened via a finite-population correction. For a fixed \(n\leq N\), Serfling’s inequality implies
In this inequality, the factor \(1-\frac{n-1}{N}\) reduces variance when a nontrivial fraction of the window is audited. An anytime-valid sequence can be obtained by replacing Hoeffding’s fixed-\(n\) bound in Section D.2 and using the same stitching schedule \(\delta_{n}\), yielding a radius
In this equation, \(\mathrm{rad}_{\mathrm{fp}}\) is smaller than \(\mathrm{rad}\) when \(n\) is not negligible relative to \(N\), and it reduces to the Hoeffding-style radius when \(N\) is large.
D.7 Discussion of validity conditions under label delay
Label delay affects when a queried loss becomes observable, but not which indices are sampled. The certificate remains valid as long as the sampling rule that selects \(I_{t,j}\) is uniform over \(W_{t}\) and does not depend on unobserved labels. Formally, if the request times are \(\mathcal{F}_{t,j}\)-adapted and labels arrive later, the bound applies to the eventual realized losses \(X_{t,j}\) because Lemma A.1 controls deviations for all sample sizes \(n\) simultaneously. The practical effect of delay is that the controller may operate with smaller effective \(n_{t}\) until requested labels arrive, which enlarges \(\mathrm{rad}(n_{t},\delta_{t})\) and therefore makes the gating rule more conservative during periods of missing supervision.
Appendix E Implementation details
This appendix provides implementation-level details for the sensing layer, belief model training, and controller configuration. All components are designed to be lightweight and reproducible, and each definition here corresponds directly to quantities used in the main text.
E.1 Monitoring signals and evidence vector
At each time step \(t\), the sensing layer compares a recent unlabeled buffer \(\mathcal{B}_{t}=\{x_{t-n+1},\dots,x_{t}\}\) to a reference buffer \(\mathcal{B}_{\mathrm{ref}}\), and computes monitors in a representation space. Let \(g_{\theta}:\mathcal{X}\rightarrow\mathbb{R}^{p}\) be the embedding function induced by the deployed network (typically the penultimate layer). For each input \(x\), the embedding is
In this equation, \(x\) is the input, \(\theta\) are current model parameters, and \(r\) is the representation used by the monitors.
We define the embedding sets
In these equations, \(\mathcal{R}_{t}\) contains recent embeddings and \(\mathcal{R}_{\mathrm{ref}}\) contains reference embeddings.
E.1.1 MMD monitor in embedding space
We use a kernel Maximum Mean Discrepancy (MMD) statistic as a representation-shift monitor. Let \(k:\mathbb{R}^{p}\times\mathbb{R}^{p}\rightarrow\mathbb{R}\) be a positive definite kernel, and let \(\{r_{i}\}_{i=1}^{n}\subset\mathcal{R}_{t}\) and \(\{r^{\prime}_{j}\}_{j=1}^{n_{\mathrm{ref}}}\subset\mathcal{R}_{\mathrm{ref}}\). The unbiased estimator of \(\mathrm{MMD}^{2}\) is
In this equation, the first term measures within-recent similarity, the second term measures within-reference similarity, and the third term measures cross similarity; the statistic increases when the two embedding distributions differ.
We use an RBF kernel
where \(\sigma>0\) is the kernel bandwidth. We set \(\sigma\) using the median heuristic on a pooled batch of embeddings from \(\mathcal{R}_{\mathrm{ref}}\cup\mathcal{R}_{t}\):
In this equation, the median is taken over pairwise squared distances and yields a robust bandwidth for monitoring.
E.1.2 Two-sample discriminator monitor
To complement kernel testing, we train a lightweight discriminator that predicts whether an embedding comes from the reference or recent window. We form a labeled dataset
In this equation, label \(0\) denotes reference and label \(1\) denotes recent.
Let \(h_{\psi}:\mathbb{R}^{p}\rightarrow(0,1)\) be a discriminator (logistic regression or a 2-layer MLP). We fit \(\psi\) by minimizing cross-entropy
In this equation, \(h_{\psi}(r)\) is the predicted probability that \(r\) came from the recent window.
The discriminator monitor is the held-out AUC:
where \(\mathrm{AUC}(\cdot,\cdot)\) is the area under the ROC curve computed on a validation split of \(\mathcal{D}^{\mathrm{disc}}_{t}\). Values near \(0.5\) indicate no detectable shift; larger values indicate separable distributions.
E.1.3 Uncertainty shift monitor
We compute predictive entropy for each input using the deployed model probabilities \(p_{\theta}(y\mid x)\):
In this equation, \(\mathcal{Y}\) is the label set, and \(H_{\theta}(x)\) is larger when predictions are less confident.
We define the window-average entropy shift
In this equation, \(\Delta H_{t}>0\) indicates an increase in uncertainty relative to nominal conditions.
E.1.4 Calibration drift monitor with delayed labels
When labels are available (after delay), we compute a streaming Expected Calibration Error (ECE) proxy on the labeled set \(\mathcal{S}_{t}\). Let \(q_{\theta}(x)=\max_{y}p_{\theta}(y\mid x)\) be confidence, and let \(\{I_{b}\}_{b=1}^{B}\) be confidence bins. Define the bin-level statistics
where
In these equations, \(\mathcal{S}_{t,b}\) is the set of labeled points whose confidence falls into bin \(b\), \(\mathrm{conf}_{b}(t)\) is their mean confidence, and \(\mathrm{acc}_{b}(t)\) is their empirical accuracy.
The ECE proxy is
In this equation, the term inside the absolute value measures miscalibration in each bin, and the weights reflect bin mass.
We use the difference to a reference value \(\mathrm{ECE}_{\mathrm{ref}}\) computed on nominal labeled data:
In this equation, \(\Delta\mathrm{ECE}_{t}>0\) indicates worsened calibration relative to nominal conditions.
E.1.5 Slice drift monitor
When a discrete attribute \(g(x)\in\mathcal{G}\) is available, we compute monitors per group:
where \(\mathcal{R}_{t,g}=\{g_{\theta}(x):x\in\mathcal{B}_{t},\ g(x)=g\}\) and similarly for \(\mathcal{R}_{\mathrm{ref},g}\). When no attribute is available, we cluster embeddings using \(k\)-means and treat cluster IDs as proxy slices.
We aggregate slice evidence using the maximum across groups:
In this equation, \(z^{\mathrm{slice}}_{t}\) increases when at least one slice experiences a strong shift, even if the global distribution is relatively stable.
E.1.6 Final evidence vector
The deployed evidence vector concatenates the monitors:
In this equation, \(m\) is the number of monitors used. All components are standardized online using reference-window mean and variance:
where \(\mu^{\mathrm{ref}}_{j}\) and \(\sigma^{\mathrm{ref}}_{j}\) are computed on \(\mathcal{B}_{\mathrm{ref}}\) and \(\epsilon\) prevents division by zero.
E.2 Belief model training via synthetic drift episodes
The belief model estimates \(b_{t}(d)=\mathbb{P}(D_{t}=d\mid z_{1:t})\) for \(d\in\{\mathrm{none},\mathrm{covariate},\mathrm{concept},\mathrm{subgroup}\}\). We learn the evidence likelihoods \(p(z\mid d)\) and (optionally) the transition matrix \(T\) using synthetic drift episodes generated from the base dataset.
E.2.1 Episode structure
An episode is a stream of length \(L\) with one drift onset at \(t_{0}\) and a drift intensity schedule \(\alpha_{t}\in[0,1]\). For each time step,
In this equation, \(\mathcal{D}^{\mathrm{ref}}\) is the nominal distribution and \(\mathcal{D}^{\mathrm{shift}}\) is a constructed shifted distribution.
We generate three patterns:
where \(t_{0}\) is drift onset, \(\rho\) is the gradual-drift slope, and \(P\) is the period for recurring drift.
E.2.2 Covariate drift construction
Covariate drift changes \(p(x)\) while holding \(p(y\mid x)\) approximately stable. For vision tasks, we apply transformations \(T_{\mathrm{cov}}\) such as corruption severity, style shifts, blur/noise, color jitter, or background changes:
In this equation, \(T_{\mathrm{cov}}(\cdot;\alpha_{t})\) is a drift-intensity-controlled transformation and labels remain unchanged.
For datasets with discrete domains (e.g., DomainNet), we define \(\mathcal{D}^{\mathrm{shift}}\) by swapping the domain environment while preserving the same label space.
E.2.3 Concept drift construction
Concept drift changes \(p(y\mid x)\). We implement a class-conditional label remapping that varies over time. Let \(\pi_{t}\) be a permutation over classes, and define
In this equation, \(x\) is unchanged but the mapping from inputs to labels is altered.
To model gradual concept drift, we mix remapped and original labels:
where \(\alpha_{t}\) follows one of the schedules above. This produces a controlled change in class-conditional structure and calibration behavior.
E.2.4 Subgroup drift construction
Subgroup drift changes behavior only for a subset. Let \(g(x)\in\{0,1\}\) denote membership in a drifted slice, with \(\mathbb{P}(g(x)=1)=\rho_{g}\) under nominal conditions. We apply a covariate or concept transformation only to the subgroup:
and optionally
In these equations, only the subgroup experiences the shift, enabling training of slice-aware monitors.
E.2.5 Fitting likelihoods and transitions
For each synthetic episode, we compute monitor vectors \(z_{t}\) and record the true drift type label \(D_{t}\). We fit a multinomial likelihood model with diagonal covariance:
where \(\mu_{d}\) and \(\sigma_{d}^{2}\) are estimated by maximum likelihood over training samples for drift type \(d\).
We estimate the transition matrix from episode counts:
In this equation, the numerator counts transitions from \(d^{\prime}\) to \(d\), and the denominator normalizes by the total transitions out of \(d^{\prime}\).
Discriminative evidence model and its integration with the filter.
The Bayesian update requires an evidence likelihood \(p(z_{t}\mid D_{t}=d)\). Rather than fitting a fully generative density in \(\mathbb{R}^{m}\), we fit a discriminative model \(q_{\phi}(d\mid z_{t})\) via multinomial logistic regression on synthetic drift data. Concretely,
where \(w_{d}\in\mathbb{R}^{m}\) and \(b_{d}\in\mathbb{R}\) are learned parameters and \(m\) is the number of monitors. We use \(q_{\phi}(d\mid z_{t})\) as a proxy emission potential in the filtering step:
where \(\beta>0\) is a temperature that controls evidence sharpness (we set \(\beta=1\) in all experiments). The belief update becomes
In Eq. equation 124, \(\tilde{b}_{t}(d)\) is the predicted belief under the transition matrix \(T\), and \(\psi_{t}(d)\) plays the same role as the likelihood \(p(z_{t}\mid D_{t}=d)\) up to a \(z_{t}\)-dependent normalization constant. Because the update renormalizes over \(d\), any constant factor shared across drift types cancels, making the discriminative potential \(\psi_{t}(d)\) sufficient for reproducible filtering.
E.3 Synthetic drift generation for belief training and gain calibration
We generate synthetic drift episodes by applying controlled transformations to nominal streams to induce each drift type \(d\in\{\mathrm{covariate},\mathrm{concept},\mathrm{subgroup}\}\). Each episode consists of a pre-drift segment drawn from the nominal environment and a post-drift segment modified by a transformation. We generate \(M=200\) episodes per dataset, balanced across drift types and drift intensities.
Camelyon17 (histopathology). Covariate drift applies stain and scanner perturbations using (i) color jitter (brightness/contrast/saturation in \(\pm 0.2\)), (ii) Gaussian blur with \(\sigma\in[0.5,1.2]\), and (iii) H&E stain normalization perturbation (random perturbation of stain concentration vectors). Concept drift is induced by label noise localized to the drift segment: we flip labels with probability \(p\in\{0.10,0.20\}\) to emulate changing annotation criteria. Subgroup drift targets a minority slice defined by low-tissue-content patches; only that slice receives severe stain perturbations (same operators but doubled magnitude).
DomainNet (multi-domain objects). Covariate drift is instantiated by switching input style operators within a domain: random JPEG compression (quality in \([20,50]\)), random grayscale with prob. 0.3, and edge enhancement. Concept drift is induced by remapping a subset of classes: we permute labels within a semantically related superclass group (e.g., within vehicle or instrument) using a fixed permutation \(\pi\) applied only after drift onset. Subgroup drift targets a minority cluster discovered by k-means in embedding space; only that cluster is transformed into a different style via strong edge-only rendering.
SyntheticDrift-CIFAR. Covariate drift uses CIFAR-C corruption types (e.g., blur, noise, brightness) with severity \(\in\{3,5\}\). Concept drift uses a class-conditional permutation \(\pi\) applied gradually by \(\alpha_{t}\). Subgroup drift applies the corruption only to a minority slice (10%) defined by a fixed set of classes or a cluster in embedding space.
E.4 Dataset-specific synthetic drift transformations
Training the belief model and calibrating the gain table require synthetic drift episodes with known drift-type labels. This section specifies the exact transformations used for each benchmark, including the covariate transform \(T_{\mathrm{cov}}\), subgroup transform \(T_{\mathrm{sub}}\), and the concept permutation schedule \(\pi_{t}\).
E.4.1 General episode construction
Each synthetic episode has length \(L\) and a drift onset time \(t_{0}\). We sample a drift type \(d\in\{\mathrm{covariate},\mathrm{concept},\mathrm{subgroup}\}\) uniformly and generate a time-varying drift intensity \(\alpha_{t}\in[0,1]\) using the schedules in Eqs. (42)–(44). For each time step \(t\), we draw a base example \((x_{t},y_{t})\) from the nominal stream distribution and apply a drift operator that depends on \(d\).
E.4.2 Covariate drift: \(T_{\mathrm{cov}}\)
For covariate drift, we transform inputs only:
Here \(\alpha_{t}\) controls drift intensity. We specify \(T_{\mathrm{cov}}\) per dataset below.
Camelyon17 (WILDS). Camelyon17 inputs are histopathology patches. We use a stain-style covariate transform implemented as a convex combination between the original image and a fixed stain-perturbed target style:
where \(\mathrm{StainAug}(\cdot;\kappa_{\mathrm{stain}})\) applies HED color-space perturbations and gamma/brightness jitter with strength \(\kappa_{\mathrm{stain}}=0.6\). This models site-specific acquisition shifts without changing class semantics.
DomainNet. DomainNet already contains discrete domains. For synthetic covariate drift within a domain, we use a corruption-based transform:
where \(\mathrm{Corrupt}(\cdot;s)\) is a standard image corruption operator (Gaussian blur or shot noise chosen uniformly) with severity \(s(\alpha)=\lceil 5\alpha\rceil\in\{0,\dots,5\}\).
SyntheticDrift-CIFAR. We use CIFAR-10-C style corruptions:
with severity \(s(\alpha)=\lceil 5\alpha\rceil\) and corruption type fixed per episode (Gaussian noise, motion blur, or brightness).
E.4.3 Concept drift: label permutation \(\pi_{t}\)
For concept drift, we keep inputs unchanged but modify the conditional mapping by permuting labels after onset:
We sample a class permutation \(\pi^{\star}\) uniformly from all permutations of the label set that move at least two classes. We then apply it with intensity \(\alpha_{t}\) using a mixture between identity and \(\pi^{\star}\):
In Eq. equation 130, \(\alpha_{t}\) controls how frequently the permuted labeling rule is active, producing gradual concept shift when \(\alpha_{t}\) ramps and sudden concept shift when \(\alpha_{t}\) jumps. This construction is used for DomainNet and SyntheticDrift-CIFAR. For Camelyon17, where label semantics are binary tumor/non-tumor and permutation is not meaningful, we implement concept drift as class-conditional prior shift by flipping labels with probability \(\alpha_{t}\) on a fixed subset of patches near the decision boundary (identified by low confidence under the nominal model).
E.4.4 Subgroup drift: \(T_{\mathrm{sub}}\) applied to a minority slice
For subgroup drift, we define a slice indicator \(g(x)\in\{0,1\}\) with \(\mathbb{P}(g(x)=1)=p_{\mathrm{sub}}\) under nominal conditions (we set \(p_{\mathrm{sub}}=0.15\)). We apply a subgroup-only covariate transform:
Camelyon17 (WILDS). We define \(g(x)=1\) for a fixed subset of patches selected by tissue-type clustering in embedding space (minority cluster). We set
with stronger stain shift \(\kappa_{\mathrm{sub}}=0.9\) than the global covariate transform.
DomainNet. We define \(g(x)=1\) as one of the object categories (minority category) sampled per episode. We set
using the same corruption family but applied only to the subgroup.
SyntheticDrift-CIFAR. We define \(g(x)=1\) as images from two fixed classes (e.g., classes 0 and 1), chosen once per episode. We apply a style-like transform implemented as color quantization and contrast shift with severity \(s(\alpha)=\lceil 5\alpha\rceil\).
E.4.5 Reproducibility settings
For each dataset we generate \(M=200\) episodes of length \(L=1500\) with drift onset \(t_{0}\) sampled uniformly from \([300,600]\), and we use 5 random seeds per dataset. All transforms are applied on-the-fly with fixed transform parameters and seed-controlled randomness. The same generators are used for belief-model training and for gain-table calibration.
E.5 Controller configuration and operational constraints
This section specifies hyperparameters and operational logic used by Algorithm 1.
E.5.1 Window sizes and buffers
We set the monitor window length \(n\) and certificate window length \(N\) as
In these equations, \(n\) controls responsiveness of drift monitors and \(N\) controls the regime represented by the risk certificate.
The reference buffer \(\mathcal{B}_{\mathrm{ref}}\) is formed from a clean initial deployment segment of length \(n_{\mathrm{ref}}\):
In this equation, \(n_{\mathrm{ref}}\) is chosen to provide stable reference statistics.
E.5.2 Label delay and auditing budget
Requested labels arrive after a fixed delay \(d\):
In this equation, \(o_{i}\) is the observation time for label \(y_{i}\).
The labeling budget is
where \(B_{\mathrm{lab}}\) is the total number of labels that may be requested over a stream.
E.5.3 Cooldowns and feasibility
Retraining and rollback are rate-limited by cooldowns:
In these equations, \(\Delta_{\mathrm{rt}}\) and \(\Delta_{\mathrm{rb}}\) are time steps during which \(A_{4}\) or \(A_{5}\) cannot be executed again.
At time \(t\), the feasible action set is
where \(\mathrm{Cool}(a,t)\) enforces cooldown rules and \(\mathrm{Bud}(a,t)\) enforces remaining budget rules.
For retrain feasibility:
and for rollback:
In these equations, \(t_{\mathrm{last}}^{\mathrm{rt}}\) and \(t_{\mathrm{last}}^{\mathrm{rb}}\) record the last execution time of retrain and rollback.
E.5.4 Query policy for certificate labels
The controller selects a query size \(k_{t}\) as a function of drift evidence and certificate uncertainty. Let the current certificate be
Define a safety margin
In this equation, \(m_{t}>0\) indicates certified safety slack, while \(m_{t}<0\) indicates a certificate violation.
We set \(k_{t}\) using a piecewise rule:
with
and thresholds \(m_{\mathrm{low}}=0.02\) and \(\zeta=2.0\). In these equations, \(k_{\max}\) is used during potential unsafe regimes, \(k_{\mathrm{high}}\) is used when evidence is strong or safety margin is small, and \(k_{\mathrm{low}}\) is used during stable operation.
E.6 Gain table calibration and values
The controller selects actions via a belief-weighted gain table \(G(d,a)\), which encodes the expected benefit of taking action \(a\in\mathcal{A}\) under drift type \(d\in\mathcal{D}\). This appendix specifies (i) the exact definition of “gain” used in our experiments, (ii) the offline calibration protocol, and (iii) the full numeric gain table values.
E.6.1 Definition of gain as windowed risk reduction
Gain is defined in terms of reduction in certified windowed risk after applying an intervention. Let \(R_{t}\) denote the windowed risk evaluated on ground-truth labels in simulation, and let \(R_{t}^{(a)}\) denote the counterfactual risk trajectory obtained by applying action \(a\) at time \(t\) and then executing the fixed deployment loop for a short horizon of length \(H\) (including the same monitoring windows, label delay model, and update rules). For each drift type \(d\), we estimate the expected risk reduction at horizon \(H\):
where \(R_{t+H}^{\mathrm{base}}\) is the risk at \(t+H\) under the baseline “no-op” continuation (\(A_{0}\)), \(R_{t+H}^{(a)}\) is the risk at \(t+H\) when applying action \(a\) at time \(t\), \(D_{t}\) is the drift-type state, and the expectation is over random drift episode realizations, window sampling, and label delay. We convert risk reduction into a dimensionless gain by normalizing by a fixed risk scale \(\sigma_{R}>0\):
In our experiments we set \(\sigma_{R}=0.10\) so that \(G(d,a)=1\) corresponds to an average \(0.10\) absolute reduction in windowed risk at horizon \(H\).
E.6.2 Offline calibration protocol
We estimate \(G(d,a)\) by generating synthetic drift episodes in each benchmark stream and evaluating counterfactual one-step interventions. For each dataset, we construct \(M\) synthetic drift episodes of length \(L\) by sampling a drift type \(d\in\mathcal{D}\), sampling a drift onset time \(t_{0}\), and applying the corresponding drift generator. We then roll out the deployed model to time \(t=t_{0}+\Delta\) (with \(\Delta\) sampled uniformly in a short window after onset), and compute \(R_{t+H}^{\mathrm{base}}\) and \(R_{t+H}^{(a)}\) for each candidate action \(a\in\mathcal{A}\) using the exact update rules used at test time (calibrator update for \(A_{1}\), adaptation steps for \(A_{2}\), retrain trigger for \(A_{4}\), rollback for \(A_{5}\), and abstention policy for \(A_{6}\)). All counterfactuals share the same drift realization, label delay, and sampling RNG state so that differences are attributable to the action. We set \(M=200\) episodes, \(L=1500\) steps, \(H=150\) steps, and use 5 random seeds per dataset; reported gains average across seeds.
We emphasize that gains are calibrated once offline and then fixed for all streaming evaluations. The gain table does not use test labels from the evaluation stream; it is computed on separate synthetic episodes built from the same dataset distributions and augmentation generators.
E.6.3 Numeric gain tables used in experiments
Table 5 reports the exact gain values used in all experiments. Values reflect average risk reduction at horizon \(H=150\) normalized by \(\sigma_{R}=0.10\) (Eq. equation 147). Higher values indicate larger expected improvement. Entries for actions that are not applicable to a drift type (e.g., recalibration under pure covariate shift when labels are not yet available) are set to small positive values reflecting modest indirect benefits (e.g., stabilizing confidence), which we observed empirically in the calibration rollouts.
Finally, we found that controller behavior is robust to moderate rescaling of \(G(d,a)\): multiplying all gains by a constant does not change the argmax in Eq. (25), and small perturbations preserve the preferred action ordering under each drift type.
E.6.4 Escalation logic
Safety gating is applied using the certificate threshold \(\tau\):
In this rule, \(A_{6}\) is an immediate protective mode, while \(\{A_{5},A_{4}\}\) are heavy interventions executed when cooldown constraints allow.
We define a deterministic heavy-action priority:
This ordering is used to prefer a known-safe checkpoint when available, while still enabling adaptation through retraining when rollback is not feasible.
E.6.5 Recalibration and test-time adaptation details
Recalibration uses temperature scaling with parameter \(T>0\) applied to logits:
where \(T\) is optimized on the labeled set \(\mathcal{S}_{t}\) by minimizing negative log-likelihood.
Test-time adaptation updates \(\theta\) using entropy minimization on recent unlabeled inputs:
where \(\eta_{\mathrm{tta}}\) is a learning rate and \(H_{\theta}(x)\) is predictive entropy. We use \(s=5\) gradient steps when executing \(A_{2}\).
E.7 Utility function and safety-violation penalty
The controller ranks feasible actions,
where \(\Delta_{t}(a)\) is the belief-weighted gain, \(c(a)\) is the operational cost, and \(\mathrm{Viol}_{t}(a)\) penalizes actions that would lead to uncertified operation. We now define \(\mathrm{Viol}_{t}(a)\) explicitly.
Let \(U_{t}(\delta)\) be the current certificate value computed in Section 4, and let \(\tau\) be the safety target. For each candidate action \(a\) at time \(t\), we form a one-step-ahead conservative prediction of the post-action certificate,
where \(\widehat{\Delta U}_{t}(a)\) is an action-dependent expected reduction in the certificate bound. We set
with \(\Delta_{t}(a)=\sum_{d\in\mathcal{D}}b_{t}(d)\,G(d,a)\) and a fixed scale \(\sigma_{U}>0\) that converts gain unit
