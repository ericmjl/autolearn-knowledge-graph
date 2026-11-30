---
title: "GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering"
type: "raw-source"
url: "https://arxiv.org/html/2611.19441v1"
author: "Rui Xu organization=Department, Karolinska Institutet, City=Stockholm, Country=Sweden"
publication: "arXiv"
published: "2026-01-31"
archived: "2026-11-28T15:01:30Z"
created: "2026-11-28T15:01:30Z"
date: "2026-11-28"
---

> [!quote] Original source
> **Author(s):** Rui Xu organization=Department, Karolinska Institutet, City=Stockholm, Country=Sweden  
> **Title:** GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering  
> **Published in:** arXiv  
> **Date:** 2026-01-31  
> **Original:** <https://arxiv.org/html/2611.19441v1>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-grasp-query-adaptive-graph-retrieval-framework-with-cross-attention-scoring-and-path|Source note]]
Themes: [[Retrieval and agentic data science]]
Why it was archived: Multi-hop retrieval sufficiency/stopping (Q0)

## Archived text

GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering

Abstract

Retrieval quality is a key factor in the reliability of retrieval-augmented generation (RAG), particularly when retrieval is performed over structured knowledge graphs. Graph-based retrieval requires decisions about candidate-edge scoring, traversal termination, and the sufficiency of the retrieved evidence. We propose GRASP, a query-adaptive graph retrieval framework that jointly addresses these decisions during the retrieval process. A cross-attention scorer models fine-grained interactions between individual query tokens and candidate edges, providing query-specific signals for edge selection. A learned stopping gate conditions traversal termination on the query, traversal state, and hop depth, allowing the retrieval depth to adapt to the current retrieval state. A sufficiency classifier further evaluates the assembled path before generation and triggers re-retrieval when the evidence is predicted to be incomplete. We evaluate GRASP on three biomedical question-answering benchmarks with different graph scales and answer lengths, using biomedical question answering as a representative setting for evaluating graph-based RAG retrieval. GRASP consistently improves over the strongest learned baseline across the evaluated retrieval and generation metrics. The unsupported-claim rate is reduced by 8.9 to 13.2 percentage points across the three benchmarks, with the largest reduction on the benchmark with the longest generated answers. The retrieval gains are more pronounced under higher candidate density, while ablation results indicate that the three components provide complementary improvements.

keywords

Graph-Based Retrieval ,Retrieval-Augmented Generation ,Knowledge Graphs ,Candidate-Edge Scoring ,Evidence Sufficiency

1 Introduction

Retrieval-augmented generation (RAG) grounds large language model (LLM) outputs in externally retrieved evidence, making retrieval quality an important factor in the reliability of knowledge-intensive tasks [1, 2]. Recent work has explored query reformulation, retrieval enhancement, and adaptive retrieval to improve the evidence supplied to the generator [3, 4]. When retrieval is performed over a knowledge graph (KG), however, retrieval quality involves more than identifying individually relevant facts. The retriever must construct a connected path that provides sufficient evidence for answering the query. In particular, the relevance of retrieved edges does not necessarily imply that the assembled path covers the evidence required by the answer.

Graph-based retrieval represents knowledge through entities and typed relations, enabling multi-hop retrieval when a query requires several connected facts [5, 6, 7]. This setting involves three related but distinct decisions: selecting relevant candidate edges, determining when to terminate traversal, and assessing whether the resulting path provides sufficient evidence for answering the query. These decisions address different aspects of retrieval. Candidate-edge scoring estimates the relevance of individual retrieval actions, while traversal termination determines the depth of the current search. Neither decision, on its own, establishes whether the accumulated path provides adequate support for the answer. A retrieval process may therefore terminate with a path containing relevant edges but lacking one or more necessary relations. If this incomplete path is passed directly to the generator, the resulting answer may contain claims that are not supported by the retrieved evidence.

Existing approaches address different aspects of graph retrieval. Embedding-based scoring and graph-aware representations support candidate selection, while learned traversal policies condition path construction on the query and traversal history [8, 9, 10]. Other methods investigate graph-based evidence organization, subgraph or path selection, and iterative retrieval [11, 12, 13, 14, 15, 16, 17]. These approaches provide complementary strategies for selecting and organizing graph evidence. However, candidate relevance and traversal termination do not necessarily establish path-level evidence sufficiency. In particular, when a retrieved path is incomplete, simply terminating traversal or passing the path to the generator does not resolve the missing evidence. This motivates a retrieval mechanism that not only constructs a path but also evaluates its sufficiency before generation and attempts to correct insufficient retrieval results.

To address this problem, we propose GRASP, a query-adaptive graph retrieval framework comprising five stages, labelled A to E. Stage A encodes the input query into representations that guide the subsequent graph retrieval. Stage B constructs a candidate evidence path through query-conditioned edge scoring and adaptive traversal termination. Stage C evaluates whether the assembled path is structurally sufficient to support answering the query. Based on this assessment, Stage D determines whether the retrieved path should be accepted or another retrieval attempt should be initiated. When the path is predicted to be insufficient, GRASP initiates a bounded re-retrieval procedure: it identifies a low-confidence retrieval action using its hop-level score margin, excludes that action in subsequent retrieval attempts, and restarts traversal from the entry entity to seek an alternative path. Once a path is accepted, Stage E uses the retrieved evidence as input to the language model to generate the clinical answer. Thus, Stages A and E provide the query-encoding and answer-generation interfaces of GRASP, respectively, while the central methodological contribution lies in coordinating path-level sufficiency assessment with targeted retrieval correction before generation, rather than relying solely on edge relevance and traversal termination.

Stage B employs a cross-attention scorer to model interactions between individual query tokens and candidate edges, together with a learned stopping gate conditioned on the query, traversal state, and hop depth. The scorer provides fine-grained signals for selecting candidate actions, while the stopping gate controls the depth of the current traversal. Stage C addresses a separate question: whether the path assembled by these retrieval decisions provides sufficient structural support for the query. It encodes the ordered retrieval path and combines path-level information with retrieval confidence statistics, including edge scores, hop-level score margins, candidate uncertainty, and path length. The resulting sufficiency estimate is used to decide whether the path can proceed to generation or whether another retrieval attempt is needed. Stage B is trained using hop-level supervision, whereas Stage C is trained separately using confidence statistics produced by the converged retrieval model. At inference time, the two stages interact through a retrieval verification and correction loop. Importantly, this mechanism treats insufficient retrieval as a retrieval-level problem to be addressed before generation, rather than relying on the generator to compensate for missing path evidence.

We evaluate GRASP on three biomedical question-answering benchmarks: RiTeK, MedKGent-KG, and a PMC-based biomedical corpus [18, 19, 20]. The benchmarks cover different graph scales, retrieval settings, and answer-generation requirements. Across the evaluated benchmarks, GRASP improves over the strongest learned baseline on the reported retrieval and generation metrics. The unsupported claim rate decreases by 8.9 to 13.2 percentage points, with the largest reduction observed on the benchmark with the longest generated answers. Retrieval gains are also more pronounced in higher-density candidate settings, although this observation alone does not establish a causal relationship between graph density and performance. Ablation results indicate that the three components contribute complementary improvements.

The main contributions of this paper are summarized as follows:

- 1. 

A query-adaptive graph retrieval framework, GRASP, is proposed to coordinate candidate-edge selection, traversal termination, and path-sufficiency verification. The framework distinguishes the relevance of individual retrieval actions from the sufficiency of the assembled evidence path, addressing the limitation that a traversal may terminate with relevant but incomplete evidence. Experiments on three biomedical question-answering benchmarks demonstrate consistent improvements over the strongest learned baseline across the evaluated retrieval and generation metrics.

- 2. 

A cross-attention-based edge scoring mechanism coupled with a learned stopping gate is developed to support fine-grained query-edge matching and adaptive traversal depth. The scorer explicitly models token-level query-edge interactions, while the stopping gate conditions termination on the query and current traversal state. Ablation results demonstrate the complementary contributions of edge scoring and adaptive stopping to retrieval performance.

- 3. 

A path-sufficiency verification and retrieval correction mechanism is introduced to assess assembled evidence before answer generation. Unlike a stopping decision based only on traversal state, this mechanism evaluates the retrieved path as a whole and identifies whether its structural evidence is predicted to be insufficient. When insufficiency is detected, GRASP uses hop-level confidence margins to exclude a low-confidence retrieval action and initiates a bounded alternative retrieval attempt. Experimental results show that GRASP reduces the unsupported-claim rate by 8.9 to 13.2 percentage points across the evaluated benchmarks, supporting the benefit of incorporating explicit path-sufficiency assessment and retrieval correction into graph-based retrieval.

The remainder of this paper is organized as follows. Section 2 reviews related work on RAG architectures, graph-based retrieval, and learned traversal. Section 3 formulates the retrieval problem and introduces the training objectives. Section 4 describes the GRASP framework and its inference procedure. Section 5 presents the experimental results, including the ablation studies. The final section discusses the findings and concludes the paper.

2 Related Work

This section reviews three research directions relevant to graph-based RAG: RAG architectures and evidence verification, graph-based retrieval for structured knowledge, and learned traversal for multi-hop retrieval.

2.1 RAG Architectures and Evidence Verification

RAG conditions generation on external evidence rather than relying solely on parametric knowledge [1, 2]. Existing architectures differ in how retrieval is trained and how retrieved information is incorporated into generation. REALM jointly trains retrieval with language model pretraining [27], whereas Fusion-in-Decoder encodes passages independently and combines their information during decoding [28]. These approaches represent different strategies for integrating retrieved evidence into language generation.

A related line of research evaluates the factual support of generated responses. Claim-level evaluation methods such as FActScore decompose generated text into atomic facts and assess their support against external sources [22]. This line of work focuses on the grounding of generated claims, distinguishing it from the retrieval time question of whether the evidence collected for a query is sufficient before generation. The two concerns are related but operate at different stages of the RAG pipeline.

2.2 Graph-Based Retrieval for Structured Knowledge

Graph-based retrieval represents knowledge through entities and typed relations, allowing retrieval methods to exploit connections among facts. Biomedical resources such as UMLS and curated biomedical networks provide structured knowledge for retrieval and reasoning [5, 6]. Graph neural networks, including graph convolutional and attention-based models, provide mechanisms for propagating information over graph structures and learning representations of related entities [29, 30].

Recent graph-based RAG methods differ in how they organize graph information and select evidence for generation. GraphRAG, LightRAG, and HippoRAG use graph-based representations to organize related information for retrieval and generation [11, 12, 13], while KG2RAG incorporates knowledge-graph structure into evidence organization [14]. Other methods focus more directly on retrieving graph structures or paths for language model reasoning. G-Retriever retrieves graph structures as context, whereas PathRAG selects path-based evidence [16, 15]. GRAG and QMKGF investigate graph retrieval under different graph structures and retrieval settings [17, 31]. Graph foundation models and language model-based approaches have also been explored for graph retrieval, including GFM-RAG and ByoKG-RAG [32, 33].

Taken together, these methods cover several aspects of graph-based evidence retrieval, including graph organization, representation learning, subgraph selection, and path-based retrieval. Their retrieval strategies vary with the graph representation and task setting, providing different ways to construct structured context for downstream generation.

2.3 Learned Traversal for Multi-Hop Retrieval

Learned traversal methods formulate graph retrieval as a sequence of decisions conditioned on the query and the current traversal state. MINERVA models multi-hop reasoning as a Markov decision process and trains a recurrent policy with REINFORCE to select relations and entities [9, 34]. DeepPath learns relation paths through policy gradients [8], while M-Walk incorporates Monte Carlo Tree Search to improve exploration during path construction [35]. GNN-RAG combines learned traversal with graph neural network reasoning over retrieved subgraphs [26]. These methods illustrate different approaches to query dependent path construction and graph reasoning.

Two related aspects of traversal are candidate selection and termination. Candidate selection methods must distinguish edges that may be semantically similar but differ in their relevance to the current query. Attention mechanisms model interactions between query tokens and candidate information [10], while retrieval and reranking studies have explored query evidence alignment to improve evidence selection [3, 4]. For traversal termination, learned policies such as MINERVA incorporate a STOP action to determine whether to continue path expansion [9]. Candidate selection and termination therefore address different stages of the traversal process: one determines which edge to follow, while the other determines whether to continue exploring the graph.

These decisions are also distinct from assessing whether the retrieved path contains sufficient evidence to answer the query. A traversal policy determines when to stop expanding a path, but that stopping decision does not by itself establish that the collected evidence supports an answer. This distinction provides the context for studying retrieval methods that combine query dependent edge selection and traversal control with an explicit assessment of evidence sufficiency before generation.

3 Problem Formulation

Graph-based RAG retrieves evidence by traversing a knowledge graph. The required evidence path varies in length across queries. The retriever must select an edge at each step and determine when to terminate traversal. After path construction, a separate verification step assesses whether the retrieved evidence supports answer generation. This paper formulates graph retrieval as a sequential decision problem with adaptive traversal and path-sufficiency verification.

Problem setup.

Let \(G=(V,E,R)\) denote a directed knowledge graph, where \(V\) is the entity set, \(E\) is the edge set, and \(R\) is the set of relation types [5, 6, 7]. Given a query \(q\) and an entry entity \(v_{0}\), the retriever constructs a path

Here, \(T\) denotes the traversal depth and is determined during inference rather than fixed in advance.

Adaptive traversal.

At step \(t\), a policy \(\pi\) selects an outgoing edge \(a_{t}=(r_{t},v_{t})\) according to the query and the current traversal state \(s_{t}\):

The stopping gate determines whether traversal terminates:

where \(z_{t}=1\) indicates termination. These decisions jointly determine the retrieved path and its length, following the sequential traversal formulation used in prior multi-hop reasoning methods [8, 9].

Path-sufficiency verification.

A completed path may contain relevant entities without providing all the relations needed to answer the query. We therefore define a path-sufficiency function

where \(S(q,P)=1\) indicates that \(P\) provides sufficient evidence for answering \(q\). The verifier evaluates the completed path after traversal. If the path is insufficient, GRASP can initiate another retrieval attempt, subject to the inference budget. Generation then uses the accepted path, or follows the predefined budget-exhaustion policy if verification does not succeed.

Evaluation criteria.

We evaluate retrieval using task specific accuracy and path recall. For entity-answer benchmarks, terminal entity accuracy is defined as

For paragraph-level answers, we use answer entity recall:

Here, \(A^{*}(q)\) denotes the reference answer, \(E(A^{*}(q))\) its annotated salient entities, and \(V(P_{\pi}(q))\) the entities covered by the retrieved path. These measures are task-specific proxies and are not directly interchangeable.

We also report path recall, denoted by \(\overline{\mathrm{PathRec}}\), to measure coverage of the annotated reasoning chain, and the unsupported-claim rate, \(\overline{\mathrm{Unsupported}}\), to measure the proportion of generated claims that lack support from the retrieved evidence. The precise definition of the latter is provided in Section 4. We report these metrics separately to distinguish retrieval accuracy, path coverage, and generation grounding.

Inference procedure.

GRASP organizes inference into five stages. Stage A prepares the query and initializes retrieval. Stage B performs adaptive traversal through candidate edge scoring and stopping. Stage C evaluates path sufficiency. Stage D uses that assessment to accept the evidence or initiate another retrieval attempt within the specified budget. Stage E generates the answer from accepted evidence. Algorithm 1 summarizes these stages.

4 Methodology

GRASP is designed to improve graph-based retrieval by addressing three interdependent decisions: candidate-edge selection, traversal termination, and retrieved-path sufficiency. As illustrated in Fig. 1, the framework consists of five stages. Stage A encodes the input query and provides its representations to the retrieval process. Stage B performs adaptive graph retrieval through query-conditioned edge scoring and multi-hop traversal. Stage C evaluates the structural sufficiency of the retrieved path, and Stage D determines whether the path can be accepted or whether another retrieval attempt is required. Once a path is accepted, Stage E uses the retrieved evidence to generate the clinical answer. Thus, Stages A and E define the input and output interfaces of GRASP, while Stages B, C, and D form the retrieval, verification, and correction process.

The framework contains two closely connected learning components within this five-stage process. The retriever in Stage B combines query-adaptive edge scoring with a learned stopping mechanism to construct a query-specific path. The verifier in Stage C evaluates the resulting path using its structural representation and retrieval confidence statistics. Stage D connects these two components at inference time: it accepts a path that meets the sufficiency criterion or initiates another retrieval attempt when the path is predicted to be insufficient. The accepted path is then passed to Stage E for answer generation. The two learning components are trained separately in two stages and coupled during inference through the verification and re-retrieval process.

4.1 Query-Adaptive Edge Scoring

The first component of Stage B determines which outgoing edge should be selected at each traversal step. In graph-based retrieval, the relevance of a candidate edge depends not only on its semantic similarity to the query as a whole, but also on how its relation and destination entity correspond to specific query tokens. A single global similarity score may overlook these fine-grained interactions. GRASP therefore combines global semantic matching with token-level cross-attention to obtain a more query-specific assessment of each candidate action.

Given a query \(q\), the query encoder produces token representations \(\mathbf{H}_{q}\in\mathbb{R}^{L_{q}\times d}\) and a global representation \(\mathbf{c}_{q}\in\mathbb{R}^{d}\), where \(L_{q}\) is the query length and \(d\) is the representation dimension. The projected token representations used for cross-attention are denoted by \(\widetilde{\mathbf{H}}_{q}\). At traversal step \(t\), each available action \(a_{k}=(r_{k},v_{k}^{\prime})\), consisting of a relation \(r_{k}\) and a destination entity \(v_{k}^{\prime}\), is encoded as \(\mathbf{e}_{a_{k}}\in\mathbb{R}^{d}\).

First, the global relevance between the query and a candidate action is measured by cosine similarity:

This score provides an overall semantic compatibility signal between the query and the candidate edge. However, global representations may compress token-specific information and fail to distinguish candidates that are relevant to different aspects of the same query.

To capture fine-grained relevance, GRASP introduces a cross-attention mechanism in which each candidate edge attends to the query tokens. Specifically, the candidate edge representation is projected into a query vector, while the projected query tokens provide the keys and values:

where \(\mathbf{W}_{Q}\), \(\mathbf{W}_{K}\), \(\mathbf{W}_{V}\), and \(\mathbf{W}_{O}\) are learnable projections, \(d_{a}\) is the attention key dimension, and \(\operatorname{sim}\) denotes the similarity function used by the scorer. The attention weights \(\boldsymbol{\alpha}_{k}\) determine the relative contribution of individual query tokens to the representation associated with candidate \(a_{k}\). Consequently, different candidate edges can extract different query-specific contextual information.

The global and token-level scores are then combined through a weighted fusion:

The coefficient \(\gamma\) controls the relative contribution of global semantic compatibility and fine-grained token-level alignment. This combination allows the retriever to consider both the overall relevance of an edge to the query and its correspondence to specific query components. At each traversal step, the action with the highest combined score is selected from the available candidates.

4.2 Adaptive Graph Traversal and Termination

Selecting relevant individual edges does not by itself determine whether the resulting path is appropriate for a given question. Questions differ in the amount of graph evidence required to reach a useful answer: some can be addressed through a short path, whereas others require multiple relational steps. A fixed traversal depth may therefore introduce unnecessary edges for simpler questions or terminate before sufficient evidence has been collected for more complex ones. GRASP addresses this issue through a learned stopping gate that adapts traversal termination to the current retrieval state.

After an action is selected, its representation is incorporated into the recurrent traversal state. The state is subsequently refined by attending over the action history, allowing the retriever to retain information about previously selected edges rather than making each decision independently. This history-aware state provides a representation of the current traversal context and serves as an input to the stopping gate. In this way, termination decisions can reflect both the query and the evidence accumulated along the current path.

Let \(\widehat{\mathbf{s}}_{t}\) denote the refined traversal state after selecting the \(t\)-th action. The stopping probability is computed as

where \(g_{\theta}\) is a learned scoring function, \(\sigma\) is the sigmoid function, and \(t\) represents the current hop depth. The stopping gate jointly considers the global query representation, the refined traversal state, and the number of actions already selected. Traversal terminates when \(p_{\mathrm{stop}}^{(t)}>\tau_{\mathrm{stop}}\) or when the maximum hop count \(T_{\max}\) is reached.

The combination of query information and traversal context is important because the stopping decision should not depend on retrieval depth alone. A path may reach a meaningful state after relatively few hops, while another query may require further exploration. The learned gate provides a query- and state-dependent termination decision, while \(T_{\max}\) imposes an upper bound on the traversal length. If no action remains available at the current entity, the attempt ends as a dead end and its incomplete prefix is not passed to the sufficiency verifier.

The edge scorer and stopping gate are trained jointly in Stage B. Their training objective combines positive-edge discrimination, contrastive learning, pairwise ranking, and stopping supervision:

where \(\mathcal{L}_{\mathrm{NCE}}\) supervises positive-edge discrimination, \(\mathcal{L}_{\mathrm{con}}\) provides contrastive supervision, and \(\mathcal{L}_{\mathrm{rank}}\) encourages the retriever to rank relevant actions above competing candidates. The stopping term \(\mathcal{L}_{\mathrm{stop}}\) is a binary cross-entropy loss for traversal termination. The coefficients \(\lambda_{\mathrm{NCE}}\), \(\lambda_{\mathrm{con}}\), \(\lambda_{\mathrm{rank}}\), and \(\lambda_{\mathrm{stop}}\) control the relative contributions of the four objectives. The stopping loss weight follows the warm-up schedule used during training.

4.3 Path-Sufficiency Verification

Although adaptive edge selection and traversal termination help construct query-relevant paths, high edge scores do not necessarily indicate that the assembled path contains all the evidence required to support an answer. A path may include relevant entities while omitting an important relation or an intermediate connection. GRASP therefore introduces a path-sufficiency verifier in Stage C, as illustrated in Fig. 1. Instead of treating retriever confidence as a direct measure of evidence sufficiency, the verifier evaluates the assembled path using both its sequential representation and statistics derived from the retrieval process.

For a retrieved path \(P=(a_{1},\ldots,a_{T})\), a bidirectional GRU encodes the ordered action sequence into a path representation \(\mathbf{h}_{P}\). The sequential encoder preserves the order of the selected actions, providing a representation of the retrieved path rather than an unordered collection of candidate edges.

In addition to this path representation, the verifier uses six retrieval confidence statistics: mean edge score \(\overline{s}\), mean hop margin \(\overline{\delta}\), mean candidate entropy \(\overline{H}\), maximum edge score \(s_{\max}\), minimum hop margin \(\delta_{\min}\), and path length \(T\). Each hop margin \(\delta_{t}\) is defined as the score difference between the selected action and its strongest competing candidate at the corresponding traversal step. These statistics capture different aspects of the retrieval process. The mean edge score summarizes the overall scoring level, whereas the maximum edge score records the strongest local retrieval signal. The mean and minimum hop margins characterize the separation between selected actions and their alternatives, providing information about average and weakest-step selection confidence. Mean candidate entropy reflects uncertainty in candidate selection, while path length provides information about the extent of the retrieved traversal.

The path representation and retrieval statistics are concatenated to form the verifier input:

Scalar features are standardized using statistics computed from the Stage C training set. Combining the path representation with retrieval-derived statistics allows the verifier to consider both the content and structure of the retrieved path and the confidence characteristics of the decisions that produced it.

An MLP maps the resulting feature vector to the probability that the path is insufficient:

where \(h_{\phi}\) denotes the verifier network and \(p_{\mathrm{ins}}\) is the predicted insufficiency probability. The verifier is trained in Stage C using binary cross-entropy:

where \(N\) is the number of training examples, \(y_{i}=1\) denotes an insufficient path, and \(p_{i}\) is its predicted insufficiency probability. The training labels are derived from the structural path-quality criteria and constructed perturbations described in the experimental protocol. These labels provide proxy supervision for evidence sufficiency rather than direct guarantees of semantic correctness.

4.4 Verification-Driven Re-Retrieval

The output of the sufficiency classifier determines the subsequent decision and routing process in Stage D of Fig. 1. A retrieved path is accepted when \(p_{\mathrm{ins}}&lt;\tau_{\mathrm{cls}}\), in which case it is passed to the LLM for answer generation. If \(p_{\mathrm{ins}}\geq\tau_{\mathrm{cls}}\), the path is treated as insufficient and another retrieval attempt is initiated when the remaining retrieval budget permits. This verification step distinguishes GRASP from a retrieval process that directly passes the highest-scoring path to generation without an explicit path-level assessment.

To encourage exploration of an alternative path, GRASP identifies the traversal step with the smallest hop margin:

The selected action at this step is excluded from the candidate actions available at its source entity. The next retrieval attempt then restarts from the original entry entity. Exclusion sets are maintained across attempts, preventing the same excluded action from being selected again at the corresponding source entity.

The re-retrieval procedure is designed as a confidence-guided heuristic for exploring alternative paths. By modifying a low-margin decision, it directs subsequent retrieval away from one of the least confident local choices in the previous attempt. However, a low-margin action is not necessarily incorrect, and changing a single action does not guarantee recovery from every retrieval failure. In particular, the procedure may not resolve errors that arise from an earlier traversal decision or from premature termination.

The total number of retrieval attempts, including the initial attempt, is bounded by \(I_{\max}\). If a sufficient path is found within this budget, it is passed to answer generation. Otherwise, the system follows the predefined budget-exhaustion policy. The complete interaction between adaptive traversal, path verification, and re-retrieval is summarized in Algorithm 2.

4.5 Two-Stage Training

GRASP adopts a two-stage training strategy to learn retrieval and path verification separately. In Stage B, the candidate-edge scorer and stopping gate are jointly optimized using the retrieval-related objectives described in Section 4.2. After the retriever converges, its retrieval outputs and confidence statistics are used to construct path-level features for Stage C. The sufficiency classifier is then trained using these features and the path-quality proxy labels described in the experimental protocol.

The two stages do not share a joint end-to-end training objective. Instead, Stage C learns to assess paths produced by the trained Stage B retriever. This separation allows the verifier to use retrieval-specific confidence information while maintaining a distinct training objective for path-level sufficiency assessment. During inference, the two trained components are coupled through the verification-driven re-retrieval process. Only a path accepted by the verifier is passed to the generation component, as shown in Figure 1.

5 Experiments and Results

This section tests whether the three design choices of GRASP improve retrieval and generation: token-level candidate scoring with adaptive stopping (Stage B), sufficiency verification (Stage C), and local re-retrieval (Stage D). We first compare GRASP with the baselines, then isolate the contribution of each component through a controlled comparison and ablation studies, and finally examine the reliability of the verification stages and the sensitivity of the loop.

5.1 Experimental Protocol

We evaluate GRASP on three biomedical question-answering benchmarks with different graph structures and annotation properties. The protocol covers dataset preparation, model training, structural sufficiency supervision, and generation evaluation.

Datasets and data splits.

We use RiTeK, MedKGent-KG, and a PMC-based biomedical corpus [36, 37, 38]. Their main characteristics and data splits are summarized in Table 2.

RiTeK provides annotated reasoning paths for evaluating terminal entity retrieval and intermediate evidence recovery. MedKGent-KG provides a larger and denser biomedical graph, together with 1,060 expert-scored triple records. These annotations are used as query-associated reference evidence rather than being treated as exhaustive graph-level or ordered path annotations. The ratio of triples to entities is approximately 19.04, indicating the larger candidate space considered in this benchmark.

PMC does not provide a fixed knowledge graph or annotated reasoning paths. We therefore construct a query-specific graph for each question by retrieving relevant full-text articles, extracting biomedical entities and relations from their sentences, and assembling the extracted relations into a directed graph. Entity normalization is applied before graph assembly, and extracted edges retain their source-sentence information for evidence inspection. Reference answers are excluded from test-time graph construction. Since PMC lacks annotated reasoning paths, Path Recall is not reported for this dataset.

RiTeK and PMC each contribute 5,000 instances for training and development, whereas MedKGent-KG contributes its 1,060 available expert-annotated records. The training and development portions follow a 70:30 split, with an additional 100 held-out test instances per benchmark. Splitting is performed before generating path perturbations. For PMC, questions associated with the same source article are kept within the same partition. The held-out test sets are excluded from training, checkpoint selection, and threshold optimization. For MedKGent-KG, target annotations are separated before training so that the target evidence of a held-out query is not exposed to Stage B.

Baselines and implementation.

We compare GRASP with five baselines: BFS-2, BFS-3, G-Retriever, GNN-RAG, and MINERVA [16, 39, 9]. BFS-2 and BFS-3 use fixed traversal depths of two and three hops, respectively. G-Retriever and GNN-RAG represent graph-based retrieval for language model reasoning, while MINERVA provides a learned multi-hop traversal baseline. All methods use the same benchmark queries, graph resources, and answer-generation model. A separate controlled comparison uses MINERVA equipped with PubMedBERT to distinguish the effect of the encoder backbone from that of the GRASP architecture.

GRASP uses PubMedBERT as its shared textual encoder [25]. Stage B jointly trains the candidate-edge scorer and stopping gate, while Stage C independently trains the sufficiency classifier. Both stages use AdamW optimization [40]. The pretrained encoder uses a lower learning rate than the newly initialized layers, with linear warm-up followed by cosine decay. The principal inference settings are \(I_{\max}=3\) total retrieval attempts, including the initial attempt, and \(\tau_{\mathrm{cls}}=0.50\). The stopping threshold and maximum hop count are selected using development data.

All experiments use an NVIDIA GeForce RTX 3080 GPU with 16 GB system memory. Gemini-2.5 Flash is used as the common answer generator without task-specific fine-tuning. The same prompt structure and decoding configuration are applied across the compared retrieval methods.

Sufficiency supervision and generation evaluation.

Stage C is trained using structural proxy labels rather than generation-level Unsupported Claim Rate, which is available only after answer generation. Complete reference evidence is labelled sufficient (\(y=0\)), while evidence that fails to cover the required structural information is labelled insufficient (\(y=1\)). RiTeK provides ordered reference paths, whereas MedKGent-KG provides query-associated annotated evidence triples. The latter are used to assess evidence coverage and are not treated as complete ordered gold paths. PMC is excluded from supervised gold-path construction because it has no corresponding path annotations.

Insufficient examples are generated through six perturbations: 75% truncation, 50% truncation, node substitution, relation swap, over-extension, and reverse-path corruption. Truncation removes required evidence from the path, while node and relation substitutions alter intermediate retrieval decisions. Over-extension introduces an irrelevant or conflicting continuation, and reverse-path corruption changes the direction or order of required relations. Additional hard negatives are obtained from paths generated by Stage B. Perturbed examples derived from the same source query or path remain within the same data partition to prevent source-level leakage. These structural labels serve as proxies for retrieval sufficiency and are not treated as guarantees of factual correctness.

Generated answers are decomposed into atomic claims and evaluated against the retrieved path using natural language inference. The microsoft/deberta-xlarge-mnli checkpoint is used for the NLI assessment and BERTScore [41]. Each claim is classified as entailed, neutral, or contradicted by the retrieved evidence. Only entailed claims are considered supported. Neutral and contradicted claims contribute to the Unsupported Claim Rate. Accordingly, the Path-Supported Atomic Fact Rate (PSAFR) is the proportion of generated atomic claims entailed by the retrieved path, while the Path-Neutral Rate (PNR) and Path-Contradiction Rate (PCR) denote the proportions of neutral and contradicted claims, respectively. We therefore obtain

A neutral claim is not necessarily factually incorrect; it indicates that the retrieved path does not provide sufficient support for that claim.

Metrics and statistical analysis.

Retrieval performance is measured using Hits@1, Hits@3, MRR, and Path Recall. Path Recall measures the proportion of query-associated reference triples covered by the retrieved path. It is a set-based coverage measure rather than an exact ordered-path match. For PMC, the paragraph-level answer entity recall defined in Eq. (6) is used as a separate retrieval proxy and is not directly compared with terminal-entity Hits@1 on the other benchmarks.

Generation quality is evaluated using Token F1 and BERTScore, while evidence groundedness is measured by UCR. Higher values are preferable for retrieval and generation quality metrics, whereas lower UCR indicates better evidence support. Absolute differences between percentage-valued metrics are reported in percentage points (pp).

Each trainable configuration is evaluated using five independent random seeds, and retrieval results are reported as mean \(\pm\) standard deviation. For the BFS baselines, the seeds control tie-breaking among equally ranked candidate edges rather than model initialization. Generation results are first aggregated over repeated decoder runs within each question and then summarized across questions. Paired bootstrap tests use the same held-out questions for both systems, with 10,000 question-level resamples. This separates training and decoding variability from uncertainty associated with the test queries.

5.2 Main Results

Figure 2 compares GRASP with the strongest baseline on every dataset. GRASP leads on all reported metrics, and the advantage covers accuracy, retrieval quality, completeness, and groundedness rather than terminal accuracy alone.

Table 3 reports the retrieval results. GRASP improves Hits@1 over MINERVA by 10.0% on RiTeK and 10.4% on MedKGent-KG, and Path Recall by 13.9% and 13.0%. The Path Recall gain exceeds the Hits@1 gain on both datasets, which indicates that token-level scoring with adaptive stopping recovers the intermediate relations of the annotated chain and not only the final entity. The gains are similar on the two datasets, and we did not test whether they differ.

On MedKGent-KG, held-out triples are separated before path construction and Stage B never sees the target triple during training. A blind-tail evaluation (Section 5.3.1) further tests whether the query template leaks the answer.

5.3 Generation Results and Blind-Tail Evaluation

Table 4 reports generation quality. Unsupported Claim Rate is the fraction of generated claims that are not entailed by the retrieved path. It counts claims that are neutral to the path as well as claims that contradict it, so it is not a factual-error rate.

Relative to MINERVA, GRASP lowers the Unsupported Claim Rate by 10.5 percentage points on RiTeK, 8.9 on MedKGent-KG, and 13.2 on PMC. The largest reduction occurs on PMC, where structural supervision is weakest. This agrees with the role of Stage C: checking the retrieved path matters most when generated answers contain more claims that can exceed the retrieved evidence. Paired bootstrap tests against MINERVA (Table 5) give \(p&lt;0.001\) for every comparison. They establish the complete-system advantage, while component-level effects are examined in the ablation studies.

5.3.1 Blind-Tail Evaluation

The MedKGent-KG query template contains the target entity, which could serve as a shortcut for terminal entity prediction. In the blind-tail evaluation, the tail entity is removed from the query while the semantic relation being asked is preserved.

Masking the tail entity lowers Hits@1 for both models, which confirms that the original query offers a partial shortcut. The drop is smaller for GRASP (17.1% versus 19.1%). Path Recall does not depend on the tail entity appearing in the query, and it falls by only 2.1% for GRASP and 3.4% for MINERVA-PubMed-BERT, with GRASP keeping its lead. The retrieval advantage of GRASP is therefore not explained by copying the target entity from the input. The experiment does not rule out every effect of query construction.

5.4 Controlled Comparison: Backbone versus Architecture

The main comparison cannot separate the retrieval architecture of GRASP from the switch to a PubMedBERT backbone. Table 7 therefore compares the original MINERVA, MINERVA-PubMed-BERT, three GRASP variants that each lack one Stage B component, and the full model, with the training data and retrieval task held fixed.

Replacing the original encoder with PubMedBERT raises Hits@1 by 2.3% and Path Recall by 2.4%, which leaves most of the gap to GRASP unexplained by the backbone. Figure 3 decomposes the 10.4% total Hits@1 gain over the original MINERVA. The backbone accounts for 2.3% (22%), and the GRASP architecture, comprising cross-attention scoring, the stop gate, history modulation, and the sufficiency loop, accounts for the remaining 8.1% (78%). This split holds for this dataset and backbone pair and need not transfer to other settings.

G-Retriever and GNN-RAG differ in encoders, training objectives, and graph representations. Their results in Table 3 are therefore end-to-end benchmark comparisons and not causal component comparisons.

5.5 Ablation Studies

Each GRASP component is removed in turn and the variant is retrained (Table 8). Figure 4 shows the change in Hits@1 and in Unsupported Claim Rate relative to full GRASP. Removing Stage B components mainly lowers retrieval accuracy, whereas removing the verification components mainly raises the Unsupported Claim Rate.

5.5.1 Removing Stage B Components: Cross-Attention, History Modulation, and Stop Gate

Removing the stop gate or cross-attention causes the two largest retrieval drops, 4.1% and 3.9% in Hits@1. The two variants differ by 0.2% in Hits@1 and 0.6% in Path Recall, within one standard deviation, so they are not ranked. The cross-attention drop supports token-level alignment in dense candidate neighbourhoods. Without the stop gate, traversal depth cannot adapt to the query, which tends to produce incomplete or over extended paths and raises the Unsupported Claim Rate by 4.2%. Removing history modulation has a smaller effect that is concentrated in path quality, with Path Recall falling by 3.9% and Hits@1 by 1.7%.

5.5.2 Removing Stage C and D Components: Sufficiency Classifier and Re-retrieval Loop

Removing the sufficiency classifier lowers Hits@1 by only 1.7% (76.8% to 75.1%) but raises the Unsupported Claim Rate by 6.2% (15.1% to 21.3%), the largest increase among all components. Its Hits@1 effect is not treated as a reliable retrieval effect, and the paired test is reported in Appendix Appendix B. Removing only the re-retrieval loop, with the classifier kept, lowers Hits@1 by 1.2% and raises the Unsupported Claim Rate by 3.5% (15.1% to 18.6%), so the loop adds a benefit beyond classification. As Figure 4 shows, the two verification components act mainly on whether generation stays grounded in the retrieved path, while cross-attention and the stop gate shift retrieval and generation to a similar degree.

5.6 Reliability of Sufficiency Verification

The sufficiency classifier cannot be trained on Unsupported Claim Rate, which is observable only after generation. It is instead trained on structural sufficiency, defined by the correspondence between the retrieved linear path and the annotated reasoning chain. The corruption pool contains six operations: 75% truncation, 50% truncation, node substitution, relation swap, over-extension, and reverse-path corruption.

The classifier reaches an F1 of 0.87 on the synthetic pool but 0.78 on hard negatives generated by Stage B. Hard negatives contain errors from the learned traversal policy and not from predefined corruption rules, so the synthetic score overstates deployment performance. The classifier also relies on Stage B confidence statistics such as action margins and entropy, which are informative when the scorer is correct but can be over-confident on wrong actions, so it is not an independent oracle. Each corruption type has few development examples, and the per-type values carry no confidence intervals.

The structural proxy is useful only if it tracks the support of generated claims. We correlate the proxy score with per-question Path-Supported Atomic Fact Rate (PSAFR), which measures the proportion of generated atomic facts supported by the retrieved evidence path. PSAFR is computed from the same held-out generations, claim decomposition, and NLI decisions as Table 4, so that

where PNR denotes Path-Neutral Rate, measuring the proportion of claims neither supported nor contradicted by the retrieved path, and PCR denotes Path-Contradiction Rate, measuring the proportion of claims contradicted by the retrieved path. The correlation is positive on all three datasets (Table 10). The lower value on PMC agrees with its automatically extracted graph and the absence of path annotations. The proxy is therefore a structural predictor of generation support and not a substitute for generation-level evaluation. The analysis covers the full validation distribution and may not hold on failure subsets such as hard negatives, whose upstream errors the corruption pool may not represent.

5.7 Re-retrieval Loop: Which Failures Can Be Recovered

The loop preserves the traversal prefix before the selected hop and replaces the action at the lowest-margin location, so it performs local correction and not global backtracking. On datasets with gold paths, failed paths are assigned post hoc to three categories, using the observed traversal prefix and the gold path.

- • 

Edge-selection error: the traversal follows the gold prefix up to the selected hop but chooses a different action, which tends to be locally reroutable.

- • 

Premature stopping: the traversed prefix is correct but the stop decision comes before the gold path is complete, so replacing one action cannot force another hop.

- • 

Wrong region entry: the traversal leaves the gold path before the weakest margin hop, so replacing a later action cannot restore the lost prefix.

The overall recovery rate of 38.5% is far below the 64.8% for edge-selection errors. This fits the design of the loop: it repairs a locally wrong action but cannot extend a prematurely stopped path or restore a prefix lost at entry. Recovery requires an exact match with the gold chain, which is stricter than the acceptance decision of Stage C reported in Appendix C, since a path can be accepted as structurally sufficient without matching the gold chain. The two rates therefore measure different quantities, and their gap reflects the imperfection of the classifier discussed above. The loop lowers the Unsupported Claim Rate through failures that can be corrected locally and through the rejection of paths that remain insufficient, not through recovering every failure.

5.8 Re-retrieval Loop: Sensitivity to \(I_{\max}\) and \(\tau_{\mathrm{cls}}\)

We vary the maximum number of re-retrieval attempts \(I_{\max}\in\{1,2,3,4\}\) and the classifier threshold \(\tau_{\mathrm{cls}}\in\{0.40,0.45,0.50,0.55\}\).

At the default threshold, raising \(I_{\max}\) from one to three lowers the Unsupported Claim Rate from 17.3% to 15.1% and raises Hits@1 from 75.3% to 76.8%. A fourth iteration changes the Unsupported Claim Rate by only 0.1% and leaves Hits@1 unchanged, so it gives no evidence for a larger budget. A higher \(\tau_{\mathrm{cls}}\) makes the classifier more conservative and lowers the Unsupported Claim Rate, but Hits@1 falls beyond 0.50 (76.8% to 76.3% at \(I_{\max}=3\)) as borderline paths are rejected. The default setting reaches the highest Hits@1 and stays within 0.3% of the lowest Unsupported Claim Rate in the grid (Figure 5).

5.9 Candidate Density: Where Token-Level Scoring Helps

Token-level cross-attention is designed for neighbourhoods in which many plausible edges compete. To separate this factor from cross-dataset differences, queries in MedKGent-KG are grouped by the out-degree of their starting entity, and GRASP is compared with MINERVA-PubMed-BERTwithin each bin.

As out-degree grows, the Hits@1 of MINERVA-PubMed-BERTfalls from 70.8% to 61.8%, while that of GRASP rises slightly from 75.1% to 77.4% (Figure 6). The gap widens from 4.3% in the sparsest bin to 15.6% in the densest, in line with the motivation for token-level cross-attention: when more locally plausible edges compete for the same node, a pooled query representation is less discriminative. The test set has 100 queries, so each bin holds only a fraction of them and no confidence intervals are reported. The trend is therefore an association within one dataset and not a causal estimate.

5.10 Efficiency

Stage C and the re-retrieval loop add computation. Table 14 reports the average inference latency and the number of re-retrieval attempts.

Most of the added latency comes from the cross-attention scorer and the sufficiency evaluation. The loop adds 85 ms per query on average and lowers the Unsupported Claim Rate by 3.5% (Table 8), and it is invoked only when a path is rejected.

5.11 Summary of the Experimental Evidence

The experiments support three conclusions, each tied to a design choice of GRASP. First, token-level scoring with adaptive stopping improves path retrieval. GRASP raises Path Recall by 13.9% and 13.0% over MINERVA, the controlled comparison attributes 78% of the Hits@1 gain to the architecture and not to the backbone, and the gap to MINERVA-PubMed-BERTwidens from 4.3% to 15.6% as candidate density grows.

Second, adaptive stopping and sufficiency verification play different roles. The stop gate sets how long the traversal continues, whereas the sufficiency classifier judges the completed path. Removing the stop gate mainly lowers retrieval accuracy, and removing the classifier raises the Unsupported Claim Rate by 6.2%, so the two components are not interchangeable.

Third, the re-retrieval loop reduces unsupported claims but repairs only local failures. Recovery is 64.8% for edge-selection errors and 38.5% overall, so the loop is targeted local correction and not general backtracking. The structural proxy correlates with generation-level PSAFR (\(r=0.73\) to \(0.83\)), which supports its use as a training signal, but its weaker performance on hard negatives and on PMC shows that it does not replace generation-level verification.

6 Conclusion

This work introduced GRASP, a graph-based retrieval framework that combines query-adaptive edge scoring, learned traversal termination, and path-sufficiency verification. Experiments across RiTeK, MedKGent-KG, and PMC show improvements in retrieval quality and reductions in Unsupported Claim Rate over the evaluated learned baselines. The controlled MINERVA comparison supports the contribution of the proposed retrieval mechanisms beyond the choice of encoder, while the component analysis indicates that edge scoring, stopping, and sufficiency verification contribute in complementary ways. The blind-tail experiment further shows that the retrieval advantage persists when the target entity is removed from the query. These findings support the value of integrating adaptive traversal with path-level verification, although they do not establish that the approach can resolve all retrieval failures or that structural path sufficiency guarantees factual correctness.

6.1 Limitations

GRASP has three main limitations. First, the structural proxy used to train the sufficiency classifier only approximates generation-level evidence support, and its reliance on upstream retrieval confidence makes it vulnerable to confidently incorrect actions. Second, the re-retrieval mechanism modifies a low margin action locally and may fail to recover from premature stopping or entry into an incorrect graph region. Third, PMC lacks gold path annotations and uses an automatically constructed graph that may contain missing or spurious relations; moreover, automatic NLI evaluation only approximates human judgement. Consequently, the classifier’s reliability, the recovery capability of re-retrieval, and the interpretation of Unsupported Claim Rate remain limited.

6.2 Future Work

Future work will address these limitations by evaluating the structural sufficiency proxy on larger, naturally occurring sets of retrieval failures and calibrating the Stage B confidence features under distribution shift. The re-retrieval mechanism could be extended with explicit backtracking, path extension, and abstention actions to better handle premature stopping and incorrect-region entry. Further work could also establish more controlled comparisons with G-Retriever and GNN-RAG under a shared encoder and training protocol, and validate automatic NLI based support assessments through human annotation on a larger, stratified biomedical sample.

References

- [1] Lewis, P. and Perez, E. and Piktus, A. and Petroni, F. and Karpukhin, V. and Goyal, N. and Küttler, H. and Lewis, M. and Yih, W. and Rocktäschel, T. and Riedel, S. and Kiela, D., Retrieval-augmented generation for knowledge-intensive NLP tasks, in: Advances in Neural Information Processing Systems, Vol. 33, 2020, pp. 9459–9474.
- [2] Shuster, K. and Poff, S. and Chen, M. and Kiela, D. and Weston, J., Retrieval augmentation reduces hallucination in conversation, in: Findings of the Association for Computational Linguistics: EMNLP 2021, 2021, pp. 3784–3803.
- [3] Khot, T. and Sabharwal, A. and Clark, P., Text modular networks: Learning to decompose tasks in the language of existing models, in: Proceedings of the 2021 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, 2021.
- [4] Trivedi, Harsh and Balasubramanian, Niranjan and Khot, Tushar and Sabharwal, Ashish, Interleaving Retrieval with Chain-of-Thought Reasoning for Knowledge-Intensive Multi-Step Questions, in: Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), 2023.
- [5] Bodenreider, O., The unified medical language system (UMLS): Integrating biomedical terminology, Nucleic Acids Research 32 (suppl_1) (2004) D267–D270.
- [6] Himmelstein, D. S. and Lizee, A. and Hessler, C. and Brueggeman, L. and Chen, S. L. and Hadley, D. and Green, A. and Khankhanian, P. and Baranzini, S. E., Systematic integration of biomedical knowledge prioritizes drugs for repurposing, eLife 6 (2017) e26726.
- [7] Ji, Shaoxiong and Pan, Shirui and Cambria, Erik and Marttinen, Pekka and Yu, Philip S., A survey on knowledge graphs: Representation, acquisition, and applications, IEEE Transactions on Neural Networks and Learning Systems 33 (2) (2022) 494–514.
- [8] Xiong, W. and Hoang, T. and Wang, W. Y., DeepPath: A reinforcement learning method for knowledge graph reasoning, in: Proceedings of the 2017 Conference on Empirical Methods in Natural Language Processing, 2017, pp. 564–573.
- [9] Das, R. and Dhuliawala, S. and Zaheer, M. and Vilnis, L. and Durugkar, I. and Krishnamurthy, A. and Smola, A. and McCallum, A., Go for a walk and arrive at the answer: Reasoning over paths in knowledge bases using reinforcement learning, in: International Conference on Learning Representations, 2018.
- [10] Vaswani, A. and Shazeer, N. and Parmar, N. and Uszkoreit, J. and Jones, L. and Gomez, A. N. and Kaiser, Ł. and Polosukhin, I., Attention is all you need, in: Advances in Neural Information Processing Systems, Vol. 30, 2017, pp. 5998–6008.
- [11] Edge, D. and Trinh, H. and Cheng, N. and Bradley, J. and Chao, A. and Mody, A. and Truitt, S. and Metropolitansky, D. and Ness, R. O. and Larson, J., From local to global: A graph RAG approach to query-focused summarization, arXiv preprint arXiv:2404.16130 (2024).
- [12] Guo, Z. and Xia, L. and Yu, Y. and Ao, T. and Huang, C., LightRAG: Simple and fast retrieval-augmented generation, arXiv preprint arXiv:2410.05779 (2024).
- [13] Gutiérrez, Bernal Jiménez and Shu, Yiheng and Gu, Yu and Yasunaga, Michihiro and Su, Yu, HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models, in: Advances in Neural Information Processing Systems, Vol. 37, 2024, pp. 59532–59569.
- [14] Zhu, X. and Xie, Y. and Liu, Y. and Li, Y. and Hu, W., Knowledge graph-guided retrieval augmented generation, arXiv preprint arXiv:2502.06864 (2025).
- [15] Chen, B. and Guo, Z. and Yang, Z. and Chen, Y. and Chen, J. and Liu, Z. and Shi, C. and Yang, C., PathRAG: Pruning graph-based retrieval augmented generation with relational paths, arXiv preprint arXiv:2502.14902 (2025).
- [16] He, X. and Tian, Y. and Sun, Y. and Chawla, N. and Laurent, T. and LeCun, Y. and Bresson, X. and Hooi, B., G-Retriever: Retrieval-augmented generation for textual graph understanding and question answering, in: Advances in Neural Information Processing Systems, Vol. 37, 2024, pp. 132876–132907.
- [17] Hu, Y. and Lei, Z. and Zhang, Z. and Pan, B. and Ling, C. and Zhao, L., GRAG: Graph retrieval-augmented generation, arXiv preprint arXiv:2405.16506 (2024).
- [18] J. Huang, M. Li, Z. Yao, D. Li, Y. Zhang, Z. Yang, Y. Xiao, F. Ouyang, X. Li, S. Han, H. Yu, RiTeK: A Dataset for Large Language Models Complex Reasoning over Textual Knowledge Graphs in Medicine, in: Findings of the Association for Computational Linguistics: ACL 2026, Association for Computational Linguistics, 2026, pp. 35985–36001.
- [19] D. Zhang, Z. Wang, Z.-Z. Li, Y. Yu, S. Jia, J. Dong, H. Xu, X. Wu, Y. Zhang, T. Zhang, J. Yang, X. Chen, L. Song, MedKGent: A Large Language Model Agent Framework for Constructing Temporally Evolving Medical Knowledge Graph, arXiv preprint arXiv:2508.12393 (2025).
- [20] National Center for Biotechnology Information, PubMed Central (PMC), full-text archive of biomedical and life sciences literature (2024).
- [21] Brown, T. B. and Mann, B. and Ryder, N. and Subbiah, M. and Kaplan, J. and Dhariwal, P. and Neelakantan, A. and Shyam, P. and Sastry, G. and Askell, A. and others, Language models are few-shot learners, in: Advances in Neural Information Processing Systems, Vol. 33, 2020, pp. 1877–1901.
- [22] Min, Sewon and Krishna, Kalpish and Lyu, Xinxi and Lewis, Mike and Yih, Wen-tau and Koh, Pang Wei and Iyyer, Mohit and Zettlemoyer, Luke and Hajishirzi, Hannaneh, FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation, in: Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, Association for Computational Linguistics, 2023, pp. 12076–12100.
- [23] Ji, Z. and Lee, N. and Frieske, R. and Yu, T. and Su, D. and Xu, Y. and Ishii, E. and Bang, Y. J. and Madotto, A. and Fung, P., Survey of hallucination in natural language generation, ACM Computing Surveys 55 (12) (2023) 248:1–248:38.
- [24] ShowerMaker, MedKGent-KG: A large-scale biomedical knowledge graph for question answering (2024).
- [25] Gu, Y. and Tinn, R. and Cheng, H. and Lucas, M. and Usuyama, N. and Liu, X. and Naumann, T. and Gao, J. and Poon, H., Domain-specific language model pretraining for biomedical natural language processing, ACM Transactions on Computing for Healthcare 3 (1) (2021) 1–23.
- [26] Mavromatis, Christos and Karypis, George, GNN-RAG: Graph neural retrieval for large language model reasoning, in: Findings of the Association for Computational Linguistics: ACL 2025, 2025.
- [27] Guu, K. and Lee, K. and Tung, Z. and Pasupat, P. and Chang, M., REALM: Retrieval-augmented language model pre-training, in: Proceedings of the 37th International Conference on Machine Learning, 2020, pp. 3929–3938.
- [28] Izacard, G. and Grave, E., Leveraging passage retrieval with generative models for open domain question answering, in: Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics, 2021.
- [29] Kipf, T. N. and Welling, M., Semi-supervised classification with graph convolutional networks, in: International Conference on Learning Representations, 2017.
- [30] Veličković, P. and Cucurull, G. and Casanova, A. and Romero, A. and Liò, P. and Bengio, Y., Graph attention networks, in: International Conference on Learning Representations, 2018.
- [31] Wei, Q. and Ning, H. and Han, C. and Ding, J., A query-aware multi-path knowledge graph fusion approach for enhancing retrieval-augmented generation in large language models, Expert Systems With Applications 316 (2026) 131932.
- [32] Luo, L. and Zhao, Z. and Haffari, G. and Phung, D. and Gong, C. and Pan, S., GFM-RAG: Graph foundation model for retrieval augmented generation, arXiv preprint arXiv:2502.01113 (2025).
- [33] Mavromatis, Christos and Adeshina, Samuel and Ioannidis, Vassilis N. and Han, Zhenyu and Zhu, Qiaoyu and Robinson, I. and Thompson, B. and Rangwala, Huzefa and Karypis, George, ByoKG-RAG: Multi-strategy graph retrieval for knowledge graph question answering, in: Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, Association for Computational Linguistics, 2025, pp. 27869–27886.
- [34] Sutton, R. S. and Barto, A. G., Reinforcement Learning: An Introduction, 2nd Edition, MIT Press, 2018.
- [35] Shen, Y. and Chen, J. and Huang, P. and Guo, Y. and Gao, J., M-Walk: Learning to walk over graphs using Monte Carlo tree search, in: Advances in Neural Information Processing Systems, Vol. 31, 2018.
- [36] Li, J. and others, RiTeK: A dataset for large language models complex reasoning with textual knowledge graphs, in: Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, 2024.
- [37] ShowerMaker, MedKGent-KG: A large-scale biomedical knowledge graph for question answering (2024).
- [38] Islamaj, R. and others, A large-scale dataset of biomedical entity and relation extraction from PubMed Central full-text articles, Database (2021).
- [39] Mavromatis, C. and Karypis, G., GNN-RAG: Graph neural retrieval for large language model reasoning, arXiv preprint arXiv:2405.20139 (2024).
- [40] Loshchilov, I. and Hutter, F., Decoupled weight decay regularization, in: International Conference on Learning Representations, 2019.
- [41] Zhang, T. and Kishore, V. and Wu, F. and Weinberger, K. Q. and Artzi, Y., BERTScore: Evaluating text generation with BERT, in: International Conference on Learning Representations, 2020.

Appendix Appendix A Additional Statistical Results

The MedKGent-KG baseline reported here is the original-backbone MINERVA used in Table 3, not the PubMedBERT-backbone variant used only in the controlled comparison of Table 7. The two should not be conflated: they differ only in backbone, but are trained and evaluated as separate configurations.

With five integer valued seeds, the sample mean of Hits@1 is necessarily a multiple of \(0.2\)%. For MedKGent-KG GRASP the five seed mean is \(76.8\), which is the value reported in Table 3. For the four model dataset combinations listed above, the means and sample standard deviations in Table 3 are computed directly from these per-seed values.

Appendix Appendix B Paired Significance Tests and Additional Ablation Statistics

Section 5.5 reports mean and standard deviation for each ablation variant but defers paired significance testing to this appendix. Table 16 reports, for each variant, the paired bootstrap difference from Full GRASP on Hits@1 and Unsupported Claim Rate, using the same question-level resampling procedure as Table 5.

The Hits@1 difference for the sufficiency classifier (w/o Suf) is only marginally significant at the conventional 0.05 threshold. This supports the caution expressed in Section 5.5: the 1.7-point Hits@1 change should not be treated as a reliable retrieval effect on its own, while the corresponding change in Unsupported Claim Rate is significant well beyond that threshold. The remaining variants show significant differences on both metrics.

Appendix Appendix C Sufficiency Loop Behaviour

“Accepted” here means that Stage C’s sufficiency classifier judges the revised path adequate, which is the operational stopping condition used at inference time (Section 4.3). This is a weaker criterion than the recovery rate reported in Table 11, which additionally requires the revised path to match the annotated gold chain exactly. A path can therefore be accepted here without being recovered in the sense of Table 11 the gap between the two statistics reflects the classifier’s imperfect correlation with true sufficiency, discussed in Section 5.6, rather than an inconsistency between the two tables. The higher fallback rate on PMC is consistent with its noisier, automatically extracted graph, which makes an exact structural match harder to reach within the fixed iteration budget.

Appendix Appendix D Proxy and NLI Verification

The human validation yields an overall Cohen’s \(\kappa\) of 0.78. These results are used only to assess the automatic verifier, and are not used to redefine the main Unsupported Claim Rate. They provide the supporting evidence for treating Unsupported Claim Rate as an approximation to, rather than an exact measurement of, clinical hallucination, a caveat raised in the paper’s limitations discussion. The lower per class scores on PMC are consistent with its longer, less structured reference answers, which make claim decomposition and NLI judgment comparatively harder.
