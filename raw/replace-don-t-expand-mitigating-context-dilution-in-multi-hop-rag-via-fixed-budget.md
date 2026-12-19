---
type: "raw-source"
title: "Replace, Don’t Expand: Mitigating Context Dilution in Multi-Hop RAG via Fixed-Budget Evidence Assembly"
url: "https://arxiv.org/html/2512.10787v2"
url_aliases: []
url_sha256: "f5bd09d8043c9f77"
fetched_at: "2026-12-19T22:01:55Z"
fetch_status: "ok"
added: "2026-12-19T22:01:55Z"
---

# Replace, Don’t Expand: Mitigating Context Dilution in Multi-Hop RAG via Fixed-Budget Evidence Assembly

- What this is: Web page from arxiv.org, by Affiliation Department; Ariel University; Israel, dated 2025-01-01.
- Topics it supports: [[Retrieval]]
- Why you kept it: How do union-level sufficiency gates under-detect in multi-hop retrieval?
- Link: <https://arxiv.org/html/2512.10787v2>

---

Replace, Don’t Expand: Mitigating Context Dilution in Multi-Hop RAG via Fixed-Budget Evidence Assembly
Abstract
Retrieval-Augmented Generation (RAG) systems often fail on multi-hop queries when the initial retrieval misses a bridge fact. Prior corrective approaches, such as Self-RAG, CRAG, and Adaptive-\(k\), typically address this by adding more context or pruning existing lists. However, simply expanding the context window often leads to context dilution, where distractors crowd out relevant information. We propose SEAL-RAG, a training-free controller that adopts a “replace, don’t expand” strategy to fight context dilution under a fixed retrieval depth \(k\). SEAL executes a (Search \(\rightarrow\) Extract \(\rightarrow\) Assess \(\rightarrow\) Loop) cycle: it performs on-the-fly, entity-anchored extraction to build a live gap specification (missing entities/relations), triggers targeted micro-queries, and uses entity-first ranking to actively swap out distractors for gap-closing evidence. We evaluate SEAL-RAG against faithful re-implementations of Basic RAG, CRAG, Self-RAG, and Adaptive-\(k\) in a shared environment on HotpotQA and 2WikiMultiHopQA. On HotpotQA (\(k=3\)), SEAL improves answer correctness by +3 to +13 pp and evidence precision by +12 to +18 pp over Self-RAG. On 2WikiMultiHopQA (\(k=5\)), it outperforms Adaptive-\(k\) by +8.0 pp in accuracy and maintains 96% evidence precision, compared to 22% for CRAG. These gains are statistically significant (\(p<0.001\)). By enforcing fixed-\(k\) replacement, SEAL yields a predictable cost profile while ensuring the top-\(k\) slots are optimized for precision rather than mere breadth. We release our code and data at https://github.com/mosherino/SEAL-RAG.
Keywords: Retrieval-Augmented Generation; multi-hop reasoning; context dilution; evidence assembly; SEAL-RAG; HotpotQA; 2WikiMultiHopQA
1 Introduction
Large Language Models (LLMs) augmented with retrieval (RAG) are now the standard for knowledge-intensive tasks[18]. However, standard “Retrieve-then-Read” pipelines are brittle in multi-hop scenarios: if the initial top-\(k\) retrieval misses a crucial “bridge” entity or relation, the generator hallucinates or fails [14, 26].
To mitigate this, recent research has focused on iterative and corrective RAG. Systems like Self-Reflective RAG (Self-RAG) [2] and Corrective RAG (CRAG) [28] introduce feedback loops: they critique the retrieved evidence and trigger additional retrieval steps if gaps are detected. While effective at improving recall, these methods typically operate via Breadth-First Addition: they append new passages to the existing context. This approach assumes that “more context is better,” but in production environments with strict latency and token budgets, this assumption fails. Expanding the context window introduces distractors (irrelevant passages that confuse the model) and lateral redundancy (duplicate information), often degrading the model’s ability to reason over the specific bridge facts required—a phenomenon known as context dilution [19].
We argue that under a fixed inference budget, the goal of a RAG controller should not be to accumulate evidence, but to optimize the composition of the fixed-\(k\) set. We propose a fundamental shift from retrieval expansion to Fixed-Budget Evidence Assembly.
1.1 The SEAL-RAG Approach
We introduce SEAL-RAG, a training-free inference-time controller designed for Fixed-\(k\) Gap Repair. Unlike prior methods that treat the context window as an append-only log, SEAL treats the top-\(k\) slots as a scarce resource. The core mechanism is a (Search \(\rightarrow\) Extract \(\rightarrow\) Assess \(\rightarrow\) Loop) cycle (Figure 1). Instead of relying on implicit scalar confidence scores, SEAL performs on-the-fly entity extraction to build an Explicit Gap Specification (e.g., “Missing the founding date of Organization X”). It translates these gaps into targeted micro-queries and employs an Entity-First Replacement policy: new candidates are scored based on their ability to close specific gaps and are used to evict the lowest-utility passages (distractors) from the current set. This maintains a constant context size (\(k\)) while strictly increasing information density.
1.2 Contributions
This work makes the following contributions:
- • 
Controller-Level Framing: Fixed-Budget, Gap-Aware Evidence Repair. We recast multi-hop RAG as a constrained evidence set optimization problem: the system must maintain a small evidence set \(E\) of fixed size \(k\) that is sufficient to answer the query. While primitives such as entity extraction, relation extraction, and micro-queries are well-established, prior work typically uses them to expand a candidate pool and then select from an ever-growing or static context. In contrast, SEAL-RAG introduces a controller that (i) maintains an explicit gap specification over an entity ledger (tracking which entities/relations are supported or missing), and (ii) uses this specification to drive a replacement-based repair policy under a fixed-\(k\) budget. This fixed-budget, gap-aware repair view directly targets the “context dilution” failure mode of add-only pipelines. All underlying primitives are standard; the contribution lies in the controller’s design and in how it combines these primitives.
- • 
Replace-Not-Expand Mechanics via Entity-Centric Utility. SEAL-RAG treats the \(k\) context slots as a scarce resource rather than a buffer to be filled. At each loop, candidate passages are scored using an entity-centric utility function that balances gap coverage, corroboration, novelty, and redundancy. Low-utility distractors are actively evicted and replaced by candidates that better resolve identified gaps, while the ledger and gap specification are updated. This combination of (a) targeted micro-queries sourced from explicit gaps and (b) active replacement under a strict size constraint distinguishes SEAL-RAG from both add-only controllers (e.g., CRAG, Self-RAG) and prune-from-a-static-pool selectors (e.g., Adaptive-\(k\)).
- • 
Unified, Controller-Focused Evaluation. To isolate the effect of controller logic from model training or architectural differences, we re-implement the control policies of Self-RAG, CRAG, and Adaptive-\(k\) in a shared, training-free environment with the same retriever, index, and generator. This experimental design enables a fair comparison of add-only, prune-only, and repair-based controllers under identical retrieval and generation conditions.
- • 
Empirical Gains on Multi-Hop Benchmarks. We evaluate SEAL-RAG on HotpotQA and 2WikiMultiHopQA across retrieval depths \(k\in\{1,3,5\}\). SEAL-RAG consistently maintains higher evidence precision and improves answer accuracy over baselines. For example, on 2WikiMultiHopQA at \(k=5\), SEAL-RAG attains 96% evidence precision compared to 22% for CRAG, and yields an answer accuracy improvement of +8.0 percentage points over Adaptive-\(k\).
1.3 Paper Organization
Section 2 reviews related work. Section 3 details SEAL-RAG (loop controller, scope-aware sufficiency, loop-adaptive extraction, entity-first ranking, and the micro-query policy). Section 4 specifies datasets, models, retrieval/indexing, baseline, metrics/judging, and protocol. Section 5 presents main results at \(k=1\), \(k=3\), and \(k=5\) with per-backbone tables and discussion. Section 6 reports loop-budget ablations and analysis. Section 7 states limitations and threats to validity. Section 8 concludes the paper. Detailed prompts and statistical tables appear in the Appendix. All code and datasets are available in the GitHub repository at https://github.com/mosherino/SEAL-RAG.
2 Related Work
2.1 Standard RAG and Multi-Hop Challenges
RAG has evolved from early sparse retrieval pipelines to sophisticated dense and hybrid systems [18, 9]. While dense retrievers like Dense Passage Retrieval (DPR) [14] and late-interaction models like ColBERT [15] improve recall on single-hop queries, they often struggle with multi-hop reasoning, where the answer depends on composing information from multiple disjoint documents [20, 6]. In these scenarios, the standard retrieve-then-generate pattern faces a critical bottleneck: if the initial top-\(k\) set misses a “bridge” fact, the generator cannot recover. A common workaround is to blindly increase \(k\) or accumulate more context, but this introduces noise. Recent analysis confirms that irrelevant context can significantly degrade model performance—a phenomenon known as “lost in the middle” or context dilution [19]. SEAL-RAG targets this specific failure mode by holding \(k\) fixed and iteratively repairing the evidence set rather than expanding it.
2.2 Corrective and Reflective RAG
To mitigate retrieval failures, recent research has shifted towards Active Retrieval [13], where the model actively interacts with the search engine during inference. Self-RAG [2] integrates retrieval and critique via special reflection tokens, allowing the model to self-assess generation quality and trigger additional retrieval steps when necessary. Similarly, CRAG [28] employs a lightweight evaluator to detect low-quality retrieval and trigger corrective actions, such as web searches. While these methods improve robustness against irrelevant context [30], they typically operate via Breadth-First Addition: they append new passages to the existing context window. This approach assumes that “more context is better,” but in production environments with strict latency and token budgets, it leads to unbounded context growth and variable inference costs. SEAL-RAG adopts the active spirit of these methods but enforces a replacement policy to maintain a predictable budget.
2.3 Adaptive Retrieval and Pruning
A parallel line of work focuses on dynamic resource allocation to improve efficiency. Adaptive Retrieval-Augmented Generation (Adaptive-RAG) [11] functions as a router, classifying query complexity to dynamically select between retrieval-free and retrieval-augmented paths. Adaptive-\(k\) [25] and Long-Context Bootstrapper (LC-Boost) [22] aim to optimize the context window by pruning irrelevant documents from a larger retrieved list or selecting a minimal sufficient subset. While these methods address the efficiency drawback of standard RAG, they are primarily selectors or routers, not repairers. If the initial retrieval pool misses a bridge fact entirely, pruning cannot recover it. In contrast, SEAL-RAG performs Active Repair: it diagnoses specific missing entities (e.g., via on-the-fly extraction) and issues targeted micro-queries to fetch new evidence that was never in the initial pool, replacing low-utility items to improve the set’s composition.
2.4 Contrast with SEAL-RAG
SEAL-RAG occupies a distinct position in the design space. Unlike Corrective/Reflective methods (Self-RAG, CRAG), it enforces a Fixed Capacity to prevent context dilution. Unlike Adaptive methods (Adaptive-\(k\)), it performs Active Repair via targeted micro-queries rather than passive pruning. By combining explicit gap modeling with a replacement policy, SEAL optimizes the composition of the top-\(k\) slots, ensuring high precision under strict budget constraints.
3 SEAL-RAG (Method)
3.1 Problem Formulation & Architecture
We formalize retrieval-augmented generation under strict budgets as a constrained set-optimization problem. Given a query \(q\) and a corpus \(\mathcal{C}\), our goal is to identify an optimal evidence set \(E^{*}\subset\mathcal{C}\) that maximizes the probability of generating a correct answer \(a\), subject to a cardinality constraint \(|E|=k\). In this framework, we define “budget” strictly as the finite context capacity (\(k\)) available to the generator, treating the evidence window as a scarce cognitive resource to be optimized rather than merely a computational cost to be minimized.
Unlike standard RAG, which approximates \(E^{*}\) via a single retrieval pass, or corrective methods that relax the constraint (allowing \(|E|>k\)), SEAL-RAG iteratively refines \(E\) while strictly enforcing \(|E_{t}|=k\) at every step \(t\).
The controller maintains a state tuple \(S_{t}=(E_{t},U_{t},B_{t})\), where:
- • 
\(E_{t}\): The current evidence buffer of fixed size \(k\).
- • 
\(U_{t}\): A structured Entity Ledger derived from \(E_{t}\) (containing entities, relations, and provenance).
- • 
\(B_{t}\): A Blocklist of unproductive query patterns or sources to prevent cycles.
The inference process follows a (Search \(\rightarrow\) Extract \(\rightarrow\) Assess \(\rightarrow\) Loop) cycle (Figure 2). Initialization: At \(t=0\), \(E_{0}\) is populated via a standard dense/hybrid retrieval pass. At each subsequent step, the controller assesses sufficiency; if insufficient, it executes a repair policy \(\pi(S_{t})\) to replace low-utility items in \(E_{t}\), halting when sufficiency is met or a loop budget \(L\) is exhausted.
3.2 State Representation: The Entity Ledger
To make the “stop vs. repair” decision computable, SEAL-RAG projects the unstructured evidence \(E_{t}\) into a structured Entity Ledger \(U_{t}\). We employ a lightweight, on-the-fly extraction module grounded in Open Information Extraction principles [1, 3].
The extraction process enforces a Verbatim Constraint: extracted facts must be explicitly supported by text spans in \(E_{t}\) to prevent hallucination. The ledger \(U_{t}\) tracks:
- • 
Entities & Aliases: Canonical entities (e.g., “Theresa May”) mapped to surface forms (“PM May”, “She”).
- • 
Typed Relations: Triplets \((h,r,t)\) linking entities (e.g., (Theresa May, authored, Article 50 letter)).
- • 
Qualifiers: Critical metadata such as dates, locations, or roles attached to relations (e.g., date=2017).
This structured view allows the controller to detect partial coverage (e.g., the relation exists, but the date qualifier is missing).
3.3 Sufficiency Assessment
The Sufficiency Gate evaluates a predicate \(\text{Suff}(q,U_{t})\) based on four aggregated signals. We employ the LLM as a zero-shot estimator to score these components:
- • 
Coverage: The fraction of required question attributes (derived from the query schema) currently present in \(U_{t}\).
- • 
Corroboration: The degree of multi-source agreement for critical facts.
- • 
Contradiction: Detection of conflicting attribute values across passages.
- • 
Answerability: A calibrated confidence score estimating if the question is answerable given \(U_{t}\) [23].
If \(\text{Suff}(q,U_{t})\) is true, the loop terminates. If false, the controller proceeds to gap diagnosis.
3.4 Gap-Driven Retrieval Policy
When sufficiency fails, standard corrective methods often rely on generic query rewriting. In contrast, SEAL-RAG computes an Explicit Gap Specification \(G_{t}=\mathcal{N}(q)\setminus U_{t}\). The system parses the question \(q\) to identify necessary information needs \(\mathcal{N}(q)\) (e.g., “Need: Birthplace of Person X”) and subtracts the facts already present in \(U_{t}\).
We categorize gaps into three types:
- 1. 
Missing Entity: A bridge entity referenced by a relation is absent (e.g., “The band that released Parklife”).
- 2. 
Missing Relation: Two entities are known, but the link between them is unproven.
- 3. 
Missing Qualifier: A relation is known, but a required date or location is missing.
The controller translates \(G_{t}\) into atomic micro-queries (e.g., “Blur band Parklife release year”). This is significantly more precise than a broad rewrite (e.g., “Tell me about Blur and Parklife”), which often retrieves general biography pages rather than the specific missing attribute. This policy minimizes query drift and ensures that retrieved candidates are semantically aligned with the specific missing link [5]. To prevent cycles, the policy updates the blocklist \(B_{t}\) with query terms that failed to yield novel information.
3.5 Fixed-Capacity Replacement
The core innovation of SEAL-RAG is its refusal to expand the context window. We treat evidence assembly as a Budgeted Maximization problem: given a candidate pool \(C_{t}\) retrieved via micro-queries, we must select a subset to replace low-utility items in \(E_{t}\) such that the total size remains \(k\).
We define an Entity-First Utility function \(S(c|U_{t})\) to score each candidate \(c\in C_{t}\). Inspired by Maximal Marginal Relevance (MMR) [4], this score balances relevance against redundancy:
where \(\lambda_{i}\) are hyperparameters weighting the components:
- • 
GapCov: Measures if candidate \(c\) contains the specific missing entity or relation defined in the gap set \(G_{t}\).
- • 
Corr: Rewards candidates that corroborate existing uncertain facts in the ledger \(U_{t}\) (increasing confidence).
- • 
Nov: Rewards non-lateral novelty (introducing new entities or relations not yet in \(U_{t}\)).
- • 
Red: Penalizes lexical overlap with existing passages in \(E_{t}\) to prevent lateral redundancy.
To update the set, the controller identifies the lowest-scoring victim \(v\in E_{t}\) and the highest-scoring candidate \(c^{*}\in C_{t}\). If \(S(c^{*})>S(v)+\epsilon\), a swap occurs: \(E_{t+1}\leftarrow(E_{t}\setminus\{v\})\cup\{c^{*}\}\). The term \(\epsilon\) is a small hysteresis threshold to prevent thrashing (replacing an item with a marginally better one, wasting a loop step). Additionally, we enforce a Dwell-Time Guard: newly inserted items are protected from eviction for one iteration to ensure they are processed by the sufficiency gate before being discarded. This ensures that the information density of the top-\(k\) slots strictly increases, actively fighting context dilution.
3.6 Complexity & Budget
A critical advantage of SEAL-RAG is its predictable cost profile. Let \(L\) be the maximum loop budget and \(k\) the fixed retrieval depth. The total inference cost is bounded by:
Since the generator is invoked only once on a fixed context of size \(k\), the expensive decoding step remains constant regardless of the number of repair loops. In contrast, addition-based methods increase the context size at every step, causing the generator cost to grow super-linearly with \(L\). SEAL-RAG guarantees that latency and token usage remain within a tight, pre-calculated envelope \(O(k\cdot L)\).
4 Experimental Setup
4.1 Datasets
We evaluate on two multi-hop QA benchmarks to assess performance and generalization across different reasoning types.
- • 
HotpotQA (Distractor Setting): We use a seeded validation slice of \(N=1{,}000\) questions [29]. This dataset primarily tests bridge reasoning (connecting entity A to entity B) and comparison reasoning (e.g., “Who is older, X or Y?”).
- • 
2WikiMultiHopQA: To assess robustness beyond HotpotQA, we evaluate on a seeded slice of \(N=200\) examples from the 2WikiMultiHopQA validation set [10]. This dataset involves complex compositional reasoning and inference rules over Wikipedia entities.
For both datasets, we use a fixed random seed to ensure deterministic sampling. Representative examples of these reasoning types and how SEAL-RAG handles them are provided in appendix C.
4.2 Shared Environment
To isolate the contribution of the controller logic, we enforce a strict Shared Environment. All methods (SEAL-RAG and baselines) are implemented as workflows using LangGraph [17] to ensure consistent state management. They share the exact same underlying components:
- • 
Indexing Pipeline: We employ Natural Document Segmentation. Instead of arbitrary sliding windows, we concatenate the page title and all associated sentences provided by the benchmark into a single retrieval unit. This preserves the semantic integrity of documents. Full indexing details are provided in appendix D.
- • 
Retriever: Dense retrieval using OpenAI embeddings (text-embedding-3-small) and a Pinecone vector store.
- • 
Unified Backbone Architecture: To strictly isolate the algorithmic contribution of the controller logic from latent model capabilities, we employ a unified backbone strategy. Within each experimental configuration, the same underlying LLM instance powers both the internal Controller (handling entity extraction, sufficiency estimation, and ranking) and the final Generator. We evaluate across the GPT-4 family to ensure robustness: gpt-4o and gpt-4o-mini on 2WikiMultiHopQA, and gpt-4.1 and gpt-4.1-mini on HotpotQA. All model calls utilize temperature 0 to ensure deterministic reproducibility.
This setup ensures that any performance difference is attributable solely to the retrieval policy (e.g., replacement vs. addition), not to differences in the underlying model, index, or prompt engineering.
4.3 Baselines
We compare SEAL-RAG against four baselines, re-implemented in our shared environment to match the specific logic of their original proposals. Detailed graph topologies and system prompts for these re-implementations are provided in appendix B.
- • 
Basic RAG: A linear Retrieve \(\rightarrow\) Generate graph. It retrieves \(k\) passages once and generates an answer.
- • 
Self-RAG: A reflective graph that grades documents for relevance and generations for hallucinations [2]. If the generation is unsupported, the system loops back to transform the query (capped at 3 attempts).
- • 
CRAG: A corrective graph [28]. If retrieved documents are graded as “irrelevant,” the system triggers an external web search (via Tavily) to augment the context before generation.
- • 
Adaptive-\(k\): A dynamic pruning method [25]. It retrieves a large candidate pool (\(k=50\)) and selects the optimal cut-off point using the “Largest Gap” strategy on similarity scores. We evaluate both Buffer and No-Buffer variants.
4.4 Metrics and Judging
We report two primary metrics:
- • 
Judge-EM (Correctness): We use GPT-4o as an external judge. The judge evaluates Factual Consistency against the ground truth, penalizing contradictions or “I don’t know” responses if the answer exists [31]. The judge sees only the retrieved passages to prevent parametric leakage.
- • 
Evidence Quality: We compute Gold-title Precision@\(k\) and Recall@\(k\). To ensure rigorous evaluation, we apply Alias Normalization: retrieved titles are matched against gold titles using a redirect map (e.g., mapping “JFK” to “John F. Kennedy”) to prevent false negatives.
We report statistical significance using McNemar’s test for correctness and paired \(t\)-tests for retrieval metrics (\(p<0.05\)).
5 Results
5.1 Main Results on HotpotQA (\(k=1\))
We first evaluate performance under the strictest constraint: a single retrieval slot (\(k=1\)). In this regime, the system must identify and retain the single most critical passage (often a bridge entity) to answer correctly. Any distractor in this slot results in immediate failure. Table 1 presents the results on the seeded \(N=1{,}000\) validation slice.
Key Observations.
- • 
Replacement is decisive at a single slot. With only one evidence slot, the ability to displace a low-yield passage is pivotal. Across all backbones, SEAL-RAG improves Judge-EM by +7 to +19 pp over the best baseline. This confirms that gap-aware micro-queries reliably surface the one page that actually closes the bridge.
- • 
Precision lift without harming recall. Gold-title Precision rises for SEAL-RAG versus the strongest baseline in each backbone (e.g., 91 vs. 75 for gpt-4o). Crucially, Recall stays comparable or higher (e.g., 66 vs. 40 for gpt-4.1), yielding a consistent F1 advantage. This refutes the notion that replacement inherently sacrifices coverage.
- • 
Addition-first underperforms at small \(k\). CRAG and Self-RAG broaden context during the loop, but when the reader is constrained to \(k=1\), breadth does not help unless it reorders the final top-1. This is visible where CRAG’s recall drops (e.g., 21–29%), as it may append relevant docs to positions \(k>1\) which are then truncated. SEAL’s replacement policy ensures the best document lands in the visible slot.
- • 
Shift from Read-Time to Retrieval-Time Reasoning. The performance gap highlights a structural distinction. Standard RAG relies on Read-Time Reasoning, requiring simultaneous access to disjoint evidence (Hop 1 and Hop 2), which is physically impossible at \(k=1\). SEAL-RAG shifts this to Retrieval-Time Reasoning: the controller resolves the bridge entity into the ledger, effectively “consuming” the first hop. This allows the single context slot to be dedicated entirely to the final answer-bearing document, rendering the task solvable.
5.2 Main Results on HotpotQA (\(k=3\))
We next evaluate performance at \(k=3\), a standard setting for production RAG systems. With three slots, the challenge shifts from finding a single needle to assembling a coherent set that covers multiple hops without admitting distractors. Table 2 details the results.
Key Observations.
- • 
Precision lead persists under larger capacity. With three slots, recall naturally rises for all methods. However, SEAL-RAG maintains a massive Precision advantage (e.g., 89% vs. 37–76% for gpt-4o). This indicates that while baselines use the extra slots to accumulate near-duplicates or topical distractors, SEAL uses them to store complementary bridge facts.
- • 
Replacement reduces lateral redundancy. By treating the evidence set as a fixed-capacity buffer, SEAL-RAG actively evicts redundant passages (e.g., two biographies of the same person) to make room for the second hop (e.g., the organization page). This raises Precision without sacrificing the Recall that naturally comes with \(k=3\), translating into the highest Judge-EM across all backbones.
- • 
Addition-first recall is offset by distractors. While CRAG and Basic RAG often achieve high recall (e.g., 72%), their low precision (30–49%) drags down answer correctness. This confirms that simply having the answer in the context is insufficient if it is buried in noise; the model requires a curated context to reason reliably.
5.3 Generalization to 2WikiMultiHopQA (\(k=1,3,5\))
To address concerns regarding generalization, we evaluate on 2WikiMultiHopQA (\(N=200\)), which requires complex compositional reasoning. We extend the evaluation to \(k=5\) to explicitly test the “more context is better” assumption. Table 3 presents the results stacked by retrieval depth.
Key Observations.
- • 
Validation of Reasoning Transfer (\(k=1\)). The results at \(k=1\) confirm the architectural advantage observed in HotpotQA (see Table 1, Key Observation 4). While baselines struggle near the floor (14–18%) due to the impossibility of Read-Time reasoning in a single slot, SEAL-RAG achieves 61–76% accuracy. This demonstrates that the controller’s ability to offload the bridge step to the ledger generalizes effectively to complex compositional reasoning.
- • 
The Failure of Additive Logic. The \(k=5\) results empirically validate the “Context Dilution” hypothesis [19]. CRAG, which appends web search results without removal, suffers a catastrophic precision collapse (down to 11–22%). Basic RAG similarly drops to 34%. This flood of distractors overwhelms the generator, consistent with findings that LLMs struggle to ignore irrelevant context [30]. In contrast, SEAL-RAG maintains 89–96% Precision. This proves that without an active eviction mechanism, increasing the budget primarily accumulates noise.
- • 
Mechanism of Success. SEAL-RAG breaks the precision-recall trade-off by combining two novel components: (1) Explicit Gap Specification ensures high recall by targeting the exact missing bridge (matching Basic RAG’s 77% recall), while (2) Entity-First Replacement ensures high precision by displacing distractors (exceeding Self-RAG’s 63% precision). This confirms that the “Replace, Don’t Expand” paradigm is essential for robust multi-hop reasoning.
5.4 Comparison vs. Adaptive-\(k\)
A key question raised by recent work (and our reviewers) is whether dynamic context selection can solve the precision-recall trade-off without the complexity of iterative repair. We compare SEAL-RAG against Adaptive-\(k\) [25], a state-of-the-art pruning method that dynamically cuts the retrieved list based on relevance score gaps.
Table 4 compares SEAL-RAG (\(k=5\)) against Adaptive-\(k\) (with and without a safety buffer) on the 2WikiMultiHopQA dataset.
Active Repair beats Passive Selection.
The results highlight a fundamental limitation of selection-based methods in multi-hop scenarios:
- • 
The Selection Ceiling. Adaptive-\(k\) is limited to the candidates present in the initial retrieval pool. If the bridge fact is missing from the top-50 candidates (a common occurrence in multi-hop retrieval), no amount of clever pruning can recover it. This forces a trade-off: the “No Buffer” variant achieves high precision (86%) but misses the answer (41.5% accuracy), while the “Buffer” variant captures the answer (77% recall) but drowns in noise (26% precision).
- • 
The SEAL Advantage. SEAL-RAG bypasses this ceiling via Active Repair [13]. By issuing micro-queries for specific missing data, it fetches evidence that was never in the initial pool. This allows it to match the high recall of the buffered approach (77%) while exceeding the precision of the aggressive approach (96%). This confirms that for complex reasoning, the controller must be able to expand the search frontier, not just filter it.
5.5 Statistical Significance Analysis
To ensure that the observed performance gains are not artifacts of random variance, we conducted rigorous statistical testing on the paired outputs of SEAL-RAG versus baselines on the same question sets.
- •
- • 
Results: On both HotpotQA and 2WikiMultiHopQA, SEAL-RAG’s improvements in Judge-EM and Precision@\(k\) are statistically significant (\(p<0.001\)) against all baselines across all tested backbones. This confirms that the “replacement” strategy yields a consistent, non-random improvement in evidence quality and downstream accuracy. Detailed \(p\)-value tables for all comparisons are provided in appendix E.
6 Ablations & Analysis
6.1 Effect of Loop Budget \(L\) (HotpotQA)
To isolate the causal contribution of the repair loop, we analyze performance as a function of the loop budget \(L\) on the HotpotQA dataset, holding retrieval depth fixed at \(k=1\). This setting is the most sensitive to controller decisions, as there is no room for error—the system must swap the distractor for the bridge page to succeed. Table 5 reports the results.
The “First Repair” Effect.
The data reveals a sharp efficiency profile: the majority of the gain (avg. +35 pp) is realized at the very first repair step (\(L=1\)). This confirms that SEAL-RAG is not relying on brute-force search or deep reflective loops like Reflexion [24]. Instead, the Explicit Gap Specification allows the controller to identify and retrieve the missing bridge immediately. Subsequent loops (\(L=3,5\)) provide smaller marginal gains, primarily addressing long-tail cases with multiple missing qualifiers.
6.2 Qualitative Component Analysis
To address questions regarding the necessity of specific modules, we analyze successful repair traces (see appendix C for full step-by-step logs). The gains rely on the synergy of three components that standard RAG lacks:
- • 
Extraction vs. Keywords: In cases where standard retrieval returns a biography but misses a specific event date, the extraction module flags the missing DATE qualifier. A standard keyword search often fails here because the entity name alone retrieves generic bios; the structured gap is required to target the specific event.
- • 
Micro-Queries vs. Rewrites: By generating atomic queries (e.g., “Person X birth date”) rather than broad rewrites, the system avoids retrieving topical distractors. Simpler decomposition methods like Self-Ask [21] often broaden context too aggressively, triggering the dilution trap.
- • 
Entity-First Ranking vs. Relevance: In our traces, we observe candidates that are lexically similar to the query but factually redundant being correctly evicted. A standard cross-encoder would score these high (due to relevance), but SEAL’s Novelty term penalizes them, forcing the replacement that enables the multi-hop answer.
6.3 Error Analysis
Despite these gains, SEAL-RAG is not infallible. We identify two primary failure modes (detailed in section C.3):
- • 
Alias Mismatch: If the gold evidence uses a rare alias not present in the initial context or the redirect map, the entity extractor may fail to link the gap to the correct canonical ID. This highlights the challenge of zero-shot entity linking [27].
- • 
Extraction Noise: On-the-fly extraction can sometimes hallucinate relations or miss subtle qualifiers in complex sentences. While our Verbatim Constraint mitigates this, integrating a dedicated verification step [7] could further improve robustness, albeit at higher latency.
7 Limitations
While SEAL-RAG offers a principled solution to fixed-budget retrieval, it operates under specific constraints:
- • 
The Extraction Bottleneck: The controller relies on the ability to explicitly name the missing information. If a gap is purely abstract or implicit (e.g., “the general sentiment of the era”), the extraction module may fail to formulate a precise micro-query, degrading to standard retrieval performance.
- • 
The Fixed-Capacity Ceiling: By strictly enforcing \(|E_{t}|=k\), SEAL-RAG prioritizes precision over exhaustive recall. For questions that genuinely require aggregating more than \(k\) distinct documents simultaneously (e.g., “List all 20 works by Author X” when \(k=5\)), the replacement policy will cycle through evidence rather than accumulating it. This is a deliberate design choice to prevent context dilution, but it limits applicability for “exhaustive list” queries.
- • 
Judge Variance: Although we mitigate bias using a blind protocol (judges see only retrieved passages) and fixed rubrics, LLM-based evaluation remains subject to stochasticity [12]. We address this via bootstrap confidence intervals, but human evaluation remains the gold standard for high-stakes domains.
8 Conclusion
This work challenges the prevailing assumption in corrective RAG that “more context is better.” We demonstrated that under fixed inference budgets, the primary failure mode of multi-hop retrieval is not low recall, but Context Dilution: the accumulation of distractors that overwhelm the generator.
We introduced SEAL-RAG, a controller that replaces the standard “Add” paradigm with a “Replace, Don’t Expand” paradigm. By combining Explicit Gap Specification with Entity-First Replacement, SEAL actively curates the top-\(k\) slots, treating the context window as a scarce resource to be optimized rather than a log to be appended.
Our empirical results on HotpotQA and 2WikiMultiHopQA confirm that this approach is superior to both Blind Addition (CRAG) and Passive Pruning (Adaptive-\(k\)). At \(k=5\), where baselines suffered precision collapses (dropping to 11–22%), SEAL maintained 96% Precision. Furthermore, by actively repairing gaps rather than just selecting from an initial pool, SEAL outperformed the state-of-the-art Adaptive-\(k\) baseline by +8.0 pp in accuracy. These findings establish Fixed-Budget Evidence Assembly as a robust, predictable alternative to unbounded context expansion for production-grade RAG systems.
Future work will focus on optimizing the latency of the iterative controller, potentially via distilling the sufficiency gate into smaller, specialized models to reduce overhead. Additionally, we aim to explore the applicability of fixed-budget assembly in high-stakes domain-specific expert systems, such as legal or medical retrieval, where evidence precision is paramount.
References
- [1] (2015) Leveraging linguistic structure for open domain information extraction. In Proceedings of the 53rd Annual Meeting of the Association for Computational Linguistics and the 7th International Joint Conference on Natural Language Processing (Volume 1: Long Papers), C. Zong and M. Strube (Eds.), Beijing, China, pp. 344–354. Note: Available at: https://aclanthology.org/P15-1034/ External Links: Link, Document Cited by: §3.2.
- [2] (2024) Self-rag: learning to retrieve, generate, and critique through self-reflection. In International Conference on Learning Representations (ICLR), External Links: Link Cited by: §1, §2.2, 2nd item.
- [3] (2019) CaRB: a crowdsourced benchmark for open IE. In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP), K. Inui, J. Jiang, V. Ng, and X. Wan (Eds.), Hong Kong, China, pp. 6262–6267. Note: Available at: https://aclanthology.org/D19-1651/ External Links: Link, Document Cited by: §3.2.
- [4] (1998) The use of mmr, diversity-based reranking for reordering documents and producing summaries. In Proceedings of the 21st Annual International ACM SIGIR Conference on Research and Development in Information Retrieval, pp. 335–336. Note: Available at: https://dl.acm.org/doi/10.1145/290941.291025 External Links: Link Cited by: §3.5.
- [5] (2012) A survey of automatic query expansion in information retrieval. ACM Computing Surveys (CSUR) 44 (1), pp. 1–50. Note: Available at: https://dl.acm.org/doi/10.1145/2071389.2071390 External Links: Link Cited by: §3.4.
- [6] (2019) Understanding dataset design choices for multi-hop reasoning. In Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (NAACL-HLT), pp. 4026–4032. Note: https://aclanthology.org/N19-1405/ External Links: Link Cited by: §2.1.
- [7] (2024) Chain-of-verification reduces hallucination in large language models. In Findings of the Association for Computational Linguistics: ACL 2024, Cited by: 2nd item.
- [8] (2018) The hitchhiker’s guide to testing statistical significance in natural language processing. In Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 1383–1392. Note: Available at: https://aclanthology.org/P18-1128 External Links: Link Cited by: 1st item.
- [9] (2024) Retrieval-augmented generation for large language models: a survey. AI Open 5, pp. 1–23. External Links: Document Cited by: §2.1.
- [10] (2020) Constructing a multi-hop QA dataset for comprehensive evaluation of reasoning steps. In Proceedings of the 28th International Conference on Computational Linguistics, pp. 6609–6625. Note: Available at: https://aclanthology.org/2020.coling-main.580 External Links: Link Cited by: 2nd item.
- [11] (2024) Adaptive-rag: learning to adapt retrieval-augmented large language models through question complexity. In Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics (NAACL), Cited by: §2.3.
- [12] (2023) Survey of hallucination in natural language generation. ACM Computing Surveys 55 (12), pp. 1–38. Note: Available at: https://arxiv.org/abs/2202.03629 External Links: Link, Document Cited by: 3rd item.
- [13] (2023) Active retrieval augmented generation. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (EMNLP), pp. 7969–7992. Cited by: §2.2, 2nd item.
- [14] (2020) Dense passage retrieval for open-domain question answering. In Proceedings of EMNLP 2020, Note: https://arxiv.org/abs/2004.04906 External Links: Link Cited by: §1, §2.1.
- [15] (2020) ColBERT: efficient and effective passage search via contextualized late interaction over BERT. In Proceedings of SIGIR 2020, Note: https://dl.acm.org/doi/10.1145/3397271.3401075 External Links: Link Cited by: §2.1.
- [16] (2004) Statistical significance tests for machine translation evaluation. In Proceedings of the 2004 Conference on Empirical Methods in Natural Language Processing (EMNLP), pp. 388–395. Note: Available at: https://aclanthology.org/W04-3250 External Links: Link Cited by: 1st item.
- [17] (2024) LangGraph: build resilient language agents as graphs. Note: Software LibraryAccessed: 2025-11-07 External Links: Link Cited by: §4.2.
- [18] (2020) Retrieval-augmented generation for knowledge-intensive nlp tasks. In Advances in Neural Information Processing Systems (NeurIPS), Vol. 33, pp. 9459–9474. Cited by: §1, §2.1.
- [19] (2024) Lost in the middle: how language models use long contexts. Transactions of the Association for Computational Linguistics 12, pp. 157–173. External Links: Link Cited by: §1, §2.1, 2nd item.
- [20] (2019) Compositional questions do not necessarily need multi-hop reasoning. In Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics, pp. 4249–4257. External Links: Link Cited by: §2.1.
- [21] (2022) Measuring and narrowing the compositionality gap in language models. arXiv preprint arXiv:2210.03350. Note: https://arxiv.org/abs/2210.03350 External Links: Link Cited by: 2nd item.
- [22] (2024) Are long-llms a necessity for long-context tasks?. arXiv preprint arXiv:2405.15318. External Links: Link Cited by: §2.3.
- [23] (2018) Know what you don’t know: unanswerable questions for SQuAD. In Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 2: Short Papers), pp. 784–789. Note: Available at: https://aclanthology.org/P18-2124 External Links: Link Cited by: 4th item.
- [24] (2023) Reflexion: language agents with verbal reinforcement learning. arXiv preprint arXiv:2303.11366. Note: Available at: https://arxiv.org/abs/2303.11366 External Links: Link Cited by: §6.1.
- [25] (2025) Efficient context selection for long-context qa: no tuning, no iteration, just adaptive-k. In Findings of the Association for Computational Linguistics: EMNLP 2025, Cited by: §2.3, 4th item, §5.4.
- [26] (2020) Is multihop QA in DiRe condition? measuring and reducing disconnected reasoning. In Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP), pp. 8846–8863. Note: Available at: https://aclanthology.org/2020.emnlp-main.712 External Links: Link Cited by: §1.
- [27] (2020) Scalable zero-shot entity linking with dense entity retrieval. In Proceedings of EMNLP 2020, Note: Available at: https://aclanthology.org/2020.emnlp-main.519 External Links: Link Cited by: 1st item.
- [28] (2024) Corrective retrieval augmented generation. arXiv preprint arXiv:2401.15884. Note: https://arxiv.org/abs/2401.15884 External Links: Link Cited by: §1, §2.2, 3rd item.
- [29] (2018) HotpotQA: a dataset for diverse, explainable multi-hop question answering. In Proceedings of EMNLP 2018, Brussels, Belgium, pp. 2369–2380. Note: https://aclanthology.org/D18-1259 Cited by: 1st item.
- [30] (2024) Making retrieval-augmented language models robust to irrelevant context. In Proceedings of the 12th International Conference on Learning Representations (ICLR), Note: Available at: https://arxiv.org/abs/2310.01558 External Links: Link Cited by: §2.2, 2nd item.
- [31] (2023) Judging llm-as-a-judge with mt-bench and chatbot arena. In Advances in Neural Information Processing Systems (NeurIPS), Vol. 36. Cited by: 1st item.
Appendix A Prompts & Judge Rubric
To ensure reproducibility and transparency, we provide the exact system prompts used for evaluation and generation. These prompts were held constant across all experimental runs.
A.1 Judge-EM System Prompt (GPT-4o)
We utilized GPT-4o as an external judge to evaluate Answer Correctness (Judge-EM). The prompt enforces a strict rubric focused on factual consistency and support by retrieved evidence.
System: You are an expert data labeler evaluating model outputs for correctness. Your task is to assign a score based on the following rubric:
\(<\)Rubric\(>\)
- • 
A correct answer: Provides accurate and complete information that matches the ground truth; Contains no factual errors when compared to the reference; Addresses the core question being asked.
- • 
When scoring, you should penalize: Factual errors or inaccuracies compared to ground truth; Answers that contradict the reference output; “I don’t know” responses when ground truth provides a clear answer.
\(<\)/Rubric\(>\)
\(<\)Instructions\(>\) Carefully compare the agent’s output against the ground truth reference. Focus on semantic equivalence rather than exact word matching. Be strict with factual contradictions or completely wrong information. \(<\)/Instructions\(>\)
User: \(<\)question\(>\){question}\(<\)/question\(>\) \(<\)agent_output\(>\){agent_answer}\(<\)/agent_output\(>\) \(<\)ground_truth\(>\){ground_truth}\(<\)/ground_truth\(>\)
Compare the agent’s output against the ground truth and evaluate its correctness. Provide your reasoning and a boolean score (true for correct, false for incorrect).
A.2 Shared “Grounding Rule” Prompt
To ensure a fair comparison of control logic, all generators (SEAL-RAG, Basic RAG, CRAG, Self-RAG, Adaptive-\(k\)) utilized the same system instruction to prevent parametric knowledge leakage.
You are an assistant for question-answering tasks. Use the following pieces of retrieved context to answer the question. If you don’t know the answer, just say that you don’t know. Keep the answer concise.
\(<\)GROUNDING_RULE\(>\) Base your answer ONLY on the retrieved context below. Do not use any information from your training data or external knowledge. \(<\)/GROUNDING_RULE\(>\)
Appendix B Baseline Implementation Details
To ensure a rigorous comparison of control strategies, we re-implemented the logic of all baselines using the LangGraph framework. This ensures that all methods share the same retriever, generator (GPT-4o/mini), and runtime environment, isolating the algorithmic contribution from model weights.
B.1 Self-RAG (Inference-Only Implementation)
We utilize the inference-time control logic of Self-RAG via prompting, rather than the fine-tuned 7B/13B weights. This allows us to evaluate the reflective paradigm on the state-of-the-art GPT-4o backbone.
- • 
Workflow: The controller executes a Retrieve \(\rightarrow\) Grade Documents \(\rightarrow\) Generate cycle.
- • 
Reflection: After generation, the system runs two graders: 
  - 1. 
Hallucination Check: Is the answer grounded in the retrieved facts?
  - 2. 
Answer Relevance: Does the answer address the user question?
- • 
Loop Logic: If the generation fails either check, the system loops back to Transform Query and re-retrieves. To prevent infinite loops, we enforce a hard limit of 3 generation attempts, after which the best available answer is returned.
B.2 CRAG (Corrective RAG)
Our implementation follows the standard CRAG flow, using an external web search as the corrective action.
- • 
Workflow: The controller executes Retrieve \(\rightarrow\) Grade Documents.
- • 
Trigger: A binary relevance grader evaluates the retrieved documents. If documents are deemed “Irrelevant,” the system triggers a corrective branch.
- • 
Correction: The query is rewritten, and a web search is performed using the Tavily Search API (capped at 1 result to maintain comparable context size). The web results are appended to the context before final generation.
B.3 Adaptive-\(k\) (Dynamic Pruning)
We implement the “Largest Gap” strategy proposed by Taguchi et al. (2025) to dynamically select the optimal context size.
- • 
Workflow: The retriever fetches a large initial pool (\(k=50\)).
- • 
Selection Logic: We calculate the cosine similarity scores for all 50 candidates. The algorithm identifies the index \(i\) where the difference between scores (\(score_{i}-score_{i+1}\)) is maximized (the “largest gap”).
- • 
Variants: 
  - – 
No Buffer: The context is cut strictly at index \(i\).
  - – 
Buffer: We include a safety margin (e.g., \(+5\) documents) after the cut-off point to improve recall, as recommended in the original paper.
Appendix C Qualitative Case Studies
We present deep-dive traces on representative multi-hop items to illustrate fixed-\(k\) gap repair under SEAL-RAG. These traces demonstrate how the controller identifies specific missing attributes and replaces low-utility passages to assemble a sufficient set.
C.1 Case A: Bridge Repair (HotpotQA)
Question: “Which city hosted the Olympic Games in the same year that the band Blur released the album Parklife?” 
Gold Answer: Lillehammer (1994 Winter Olympics). 
Reasoning Type: Bridge (Entity \(\rightarrow\) Date \(\rightarrow\) Entity).
- • 
Initial State (\(k=1\)): Retrieval lands on Blur (band) or Parklife (album). The text mentions the release year “1994” but lacks the bridge entity (the 1994 Olympics page).
- • 
SEAL Loop (\(t=1\)): 
  - 1. 
Assess: The system extracts the release year (1994) but flags a missing BRIDGE_ENTITY for the “Olympic Games” slot.
  - 2. 
Micro-Query: “1994 Olympic Games host city”.
  - 3. 
Retrieval: Fetches 1994 Winter Olympics.
  - 4. 
Rank & Replace: The candidate scores high on Gap Coverage and displaces the redundant Parklife album details.
- • 
Final Ledger (\(U_{t}\)): 
  - – 
[ORG] Blur -released-> [WORK] Parklife
  - – 
[WORK] Parklife -release_date-> [DATE] 1994
  - – 
[EVENT] 1994 Winter Olympics -held_in-> [LOC] Lillehammer
- • 
Outcome: Correctly answers “Lillehammer” (supported by Blur + 1994 Olympics).
C.2 Case B: Attribute Alignment (2WikiMultiHopQA)
Question: “Who is older, the author of The Handmaid’s Tale or the director of Lost in Translation?” 
Gold Answer: Margaret Atwood. 
Reasoning Type: Comparison (Two entities \(\rightarrow\) Attribute \(\rightarrow\) Logic).
- • 
Initial State (\(k=3\)): Retrieval fetches The Handmaid’s Tale (mentions Atwood), Lost in Translation (mentions Sofia Coppola), and Margaret Atwood (bio). It misses Sofia Coppola’s bio.
- • 
SEAL Loop (\(t=1\)): 
  - 1. 
Assess: Ledger contains Atwood’s birth date but lacks Coppola’s.
  - 2. 
Gap Specification: Flags a QUALIFIER gap: DATE for entity Sofia Coppola.
  - 3. 
Micro-Query: “Sofia Coppola date of birth”.
  - 4. 
Rank & Replace: The candidate Sofia Coppola (bio) replaces the Lost in Translation plot summary (which is laterally redundant).
- • 
Final Ledger (\(U_{t}\)): 
  - – 
[PERSON] Margaret Atwood -born-> [DATE] Nov 18, 1939
  - – 
[PERSON] Sofia Coppola -born-> [DATE] May 14, 1971
- • 
Outcome: Correctly answers “Margaret Atwood” (1939 vs 1971).
C.3 Case C: Failure Mode (Alias Mismatch)
Question: “Who is the CEO of the company that created the iPhone?” 
Gold Evidence: Apple Inc. (Canonical Title).
- • 
Initial State: Retrieval returns a document titled Apple (Fruit).
- • 
Gap: System identifies missing CEO relation for “iPhone creator”.
- • 
Micro-Query: “iPhone creator company CEO”.
- • 
Retrieval: Returns a document titled Apple Computer (an alias/redirect page).
- • 
Failure: The extractor fails to link Apple Computer to the canonical Apple Inc. ID because the alias map is incomplete. The sufficiency gate sees a mismatch between the query entity (Apple) and the retrieved entity (Apple Computer) and triggers a halt or loop exhaustion.
- • 
Mitigation: This highlights the need for robust Alias Normalization in the entity ledger (Section 4.4).
Appendix D Indexing & Reproducibility
D.1 Resource Availability
The complete codebase, including the controller implementation, baseline re-implementations, evaluation scripts, and environment configurations, is available at:
D.2 Indexing Pipeline (Natural Segmentation)
To ensure semantic coherence, we employ a Natural Document Segmentation strategy rather than arbitrary fixed-length sliding windows.
- • 
Input: The raw Wikipedia dump provided by the benchmarks (HotpotQA/2Wiki), which organizes text as a list of sentences per page title.
- • 
Logic: We concatenate the title and all associated sentences into a single retrieval unit: 
    chunk_text = f"{title}: " + " ".join(sentences)
    
- • 
Result: Each vector in the index corresponds to exactly one Wikipedia page. This prevents the fragmentation of context (e.g., separating a subject from their birthdate) and ensures that retrieval metrics reflect page-level relevance.
D.3 Hyperparameters
To guarantee fair comparisons, we fixed all non-algorithmic hyperparameters across all systems (SEAL-RAG, Basic RAG, CRAG, Self-RAG, Adaptive-\(k\)). Table 6 lists these settings.
D.4 Hardware Profile
All experiments were executed locally on a MacBook Pro (M3 Pro chip, 36 GB RAM). Since the heavy lifting (generation/embedding) is offloaded to APIs, the controller logic is sufficiently lightweight to run efficiently on consumer hardware without requiring specialized GPU clusters.
Appendix E Detailed Statistical Results
E.1 Methodology & Alignment
This section provides the complete statistical comparison tables for all metrics across all models and retrieval depths. To ensure the validity of the paired statistical tests, strict data alignment was enforced. For every comparison (e.g., SEAL-RAG vs. Self-RAG), we ensured that the two result vectors corresponded to the exact same sequence of question IDs from the seeded validation slice. Any questions where the judge failed to return a valid format (rare, \(<0.1\%\)) were excluded from the pair to maintain strict alignment.
Software Implementation.
All statistical tests were implemented using the scipy.stats and statsmodels Python libraries.
- • 
Judge-EM: We used McNemar’s test with the chi-squared approximation (\(N=1000\)). The statistic \(\chi^{2}\) compares the discordant pairs.
- • 
Continuous Metrics (Precision/Recall/F1): We used Paired Two-Sided \(t\)-tests.
- • 
Effect Size: Calculated as Cohen’s \(d_{z}\) (mean of differences divided by standard deviation of differences).
E.2 SEAL-RAG vs. Adaptive-\(k\)
Table 7 details the statistical comparison against the state-of-the-art dynamic pruning baseline on 2WikiMultiHopQA (\(k=5\)).
E.3 HotpotQA Detailed Statistics (\(k=1\))
Table 8 presents the full statistical breakdown for the \(k=1\) bottleneck regime.
E.4 HotpotQA Detailed Statistics (\(k=3\))
Table 9 provides the full statistical breakdown for \(k=3\). Note that while Recall differences are sometimes mixed (e.g., vs. Basic RAG), the Precision and Judge-EM gains remain highly significant with large effect sizes.
E.5 2WikiMultiHopQA Significance (\(k=1,3,5\))
Table 10 presents the significance values for the new dataset. The results confirm that SEAL-RAG’s advantage is robust across retrieval depths. Notably, at \(k=5\), the Precision advantage is highly significant (\(p<0.001\)) against all baselines, validating the solution to context dilution.
