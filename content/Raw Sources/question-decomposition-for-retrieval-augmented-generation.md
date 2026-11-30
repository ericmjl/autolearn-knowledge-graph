---
title: "Question Decomposition for Retrieval-Augmented Generation"
type: "raw-source"
url: "https://arxiv.org/html/2507.00355v1"
author: "Paul J L Ammann"
publication: "arXiv"
published: "2026-01-31"
archived: "2026-11-29T16:02:50Z"
created: "2026-11-29T16:02:50Z"
date: "2026-11-29"
---

> [!quote] Original source
> **Author(s):** Paul J L Ammann  
> **Title:** Question Decomposition for Retrieval-Augmented Generation  
> **Published in:** arXiv  
> **Date:** 2026-01-31  
> **Original:** <https://arxiv.org/html/2507.00355v1>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-question-decomposition-for-retrieval-augmented-generation|Source note]]
Themes: [[Retrieval and agentic data science]]
Why it was archived: Does CDD-style decomposition transfer beyond synthetic stress tests to real-world grounded answers?

## Archived text

Question Decomposition for Retrieval-Augmented Generation

Abstract

Grounding large language models (LLMs) in verifiable external sources is a well-established strategy for generating reliable answers. Retrieval-augmented generation (RAG) is one such approach, particularly effective for tasks like question answering: it retrieves passages that are semantically related to the question and then conditions the model on this evidence. However, multi-hop questions, such as “Which company among NVIDIA, Apple, and Google made the biggest profit in 2023?,” challenge RAG because relevant facts are often distributed across multiple documents rather than co-occurring in one source, making it difficult for standard RAG to retrieve sufficient information. To address this, we propose a RAG pipeline that incorporates question decomposition: (i) an LLM decomposes the original query into sub-questions, (ii) passages are retrieved for each sub-question, and (iii) the merged candidate pool is reranked to improve the coverage and precision of the retrieved evidence. We show that question decomposition effectively assembles complementary documents, while reranking reduces noise and promotes the most relevant passages before answer generation. Although reranking itself is standard, we show that pairing an off-the-shelf cross-encoder reranker with LLM-driven question decomposition bridges the retrieval gap on multi-hop questions and provides a practical, drop-in enhancement, without any extra training or specialized indexing. We evaluate our approach on the MultiHop-RAG and HotpotQA, showing gains in retrieval (\(MRR@10:+36.7\%\)) and answer accuracy (\(F1:+11.6\%\)) over standard RAG baselines.

1 Introduction

Retrieval-augmented generation (RAG) addresses knowledge gaps in large language models (LLMs) by retrieving external information at inference time (Lewis et al., 2020). While effective, RAG’s performance depends heavily on retrieval quality; irrelevant documents can mislead the model and degrade the quality of its output (Cho et al., 2023; Shi et al., 2023). For example, when asked “Who painted Starry Night?” a naive retriever may surface a general Wikipedia article on Post-Impressionism rather than the specific page on Vincent van Gogh, offering little direct evidence for the correct answer. This issue becomes more pronounced in multi-hop QA tasks, where supporting facts are spread across multiple documents. For instance, a single, undifferentiated search for the query “Which company among NVIDIA, Apple, and Google made the biggest profit in 2023?” might return a broad market overview article mentioning all three companies together, but omit their individual 2023 earnings reports—forcing the model to respond without access to the necessary disaggregated information.

Challenges of Multi-hop Retrieval. Complex questions often require reasoning over multiple entities, events, or steps, which are rarely addressed within a single document. While the individual facts needed to answer such questions may be simple, the required evidence is typically distributed across multiple sources. To improve retrieval coverage in multi-hop QA settings, our approach decomposes the original question into simpler subqueries—a process we refer to as question decomposition (Perez et al., 2020). By breaking down a complex query into focused subqueries, question decomposition increases the likelihood of retrieving documents that address distinct aspects of the information need, especially when information sources are self-contained.

Consider the question: “Which planet has more moons, Mars or Venus?” In a standard RAG pipeline, the entire question is embedded as a single unit, and the retriever attempts to find a single passage that answers it directly (cf. Figure 1a). In practice, this often results in retrieving a general article about planetary science or solar system formation. We assume that relevant facts are located in two self-contained documents—one about Mars and the other about Venus. With QD, we exploit the fact of increasingly capable LLMs to generate fact-seeking subquestions such as “How many moons does Mars have?” and “How many moons does Venus have?”, each of which is more likely to retrieve a precise, relevant answer from its respective source (cf. Figure 1b).

Contributions. In this paper, we present a retrieval-augmented generation pipeline that integrates question decomposition with reranking to improve multi-hop question answering. Our QD component uses a LLM to decompose complex questions into simpler subqueries, each addressing a specific part of the information need, and thus requires no fine-tuning or task-specific training. Retrieved results from all subqueries are aggregated to form a broader and more semantically relevant candidate pool.

To mitigate the noise introduced by retrieving documents for each subquery, we apply a pre-trained reranker that scores each candidate passage based on its relevance to the original complex query. This substantially improves precision by filtering out irrelevant results. In combination, question decomposition ensures broad evidence coverage, while reranking distills this expanded set into a concise collection of highly relevant passages.

We evaluate our approach on the MultiHop-RAG and HotpotQA benchmarks and demonstrate substantial gains in recall and ranking metrics over standard RAG and single-component variants. We further analyze the inference overhead, showing that the added cost of QD remains manageable. Our main contributions are as follows:

- • 

We propose a question decomposition (QD)–based RAG pipeline for multi-hop question answering, where a LLM decomposes complex questions into simpler subqueries without any task-specific training.

- • 

To improve precision, we incorporate a cross-encoder reranker that scores retrieved passages based on their relevance to the original complex query, effectively filtering noise from the expanded candidate pool introduced by QD.

- • 

We empirically validate our approach on the MultiHop-RAG and HotpotQA benchmarks, demonstrating substantial improvements in retrieval recall, ranking quality, and final answer accuracy—achieved without any domain-specific fine-tuning.

We release our code11 1 https://github.com/Wecoreator/qd_rag on GitHub for reproducibility.

2 Methodology

Our pipeline follows the retrieval-augmented generation framework of Lewis et al. (2020), which combines a retriever with a generative language model. The goal is to answer a natural language query \(q\) by grounding the language model’s response in documents retrieved from a large corpus \(\mathcal{D}\).

Retrieval.

In the first step, a query encoder \(f_{q}\) and a document encoder \(f_{d}\) project queries and documents into a shared vector space (Karpukhin et al., 2020). During retrieval, the query representation \(f_{q}(q)\) is compared to all document embeddings \(f_{d}(d)\) using inner product similarity. Subsequently, we select the top-\(k\) most relevant documents:

Here, \(\langle\cdot,\cdot\rangle\) denotes the similarity score between the query and document embeddings, computed as inner product similarity in the shared embedding space. This dense retrieval stage identifies documents that are semantically similar to the query and provides candidates for grounding the language model’s response.

Reranking.

To refine the initial retrieval set \(R(q)\), we apply a pre-trained reranker that computes fine-grained relevance scores between the query \(q\) and each candidate document \(d\in R(q)\). Cross-encoder rerankers are a staple of modern information retrieval and already feature in recent RAG systems (Glass et al., 2022; Wang et al., 2024b). We therefore deliberately employ an off-the-shelf model. Each query-document pair is jointly encoded by a transformer model, producing a single relevance score \(g_{\phi}(q,d)\in\mathbb{R}\), where \(\phi\) denotes the model parameters. The top-\(k\) documents (ranked in descending order of \(g_{\phi}(q,d)\)) form the final reranked set \(R^{\prime}(q)\). Only these top-\(k\) ranked passages are passed to the generator, while the rest are discarded. Unlike the retrieval stage, where queries and documents are encoded independently for efficiency, reranking involves joint encoding of each pair, which increases computational cost but enables more accurate relevance estimation by modeling interactions between query and document tokens.

Generation.

A pretrained autoregressive LLM receives the concatenation of \(q\) and the top-ranked passages and then generates the answer. Specifically, we concatenate the query with the top-ranked passages \(R^{\prime}(q)=\{d_{1},\dots,d_{r}\}\) into a single input sequence:

The model then generates the answer token-by-token, modeling the conditional probability:

This way, we enable the language model to attend over the complete retrieved context and generate a response grounded in multiple evidences simultaneously.

3 RAG with Question Decomposition

A naive RAG system encodes the user query \(q\) once and retrieves the top-\(k\) most relevant passages. These retrieved documents are then concatenated with the query and used as input to the language model, which generates an answer (Lewis et al., 2020; Karpukhin et al., 2020). Notably, this baseline assumes that the top-ranked passages contain all necessary evidence, treating each question as single-hop and ignoring multi-step reasoning or dependencies across documents.

Our proposed pipeline augments the standard RAG framework with two additional components: a question decomposition module and a reranking module. A comparison between our approach and a naive RAG baseline is illustrated in Figure 1. To address the challenges posed by multi-hop questions, which can degrade retrieval performance in standard RAG, we (i) decompose the original query into a set of simpler sub-queries, (ii) retrieve documents for each sub-query, (iii) merge and deduplicate the retrieved results, and (iv) apply a reranker to filter out noisy or weakly relevant candidates. From this filtered set, only the top-\(k\) passages \(R^{\prime}(q)\) are passed to the language model. The full pipeline is described in Algorithm 1.

3.1 QD Module

Given a complex question \(q\), we define a prompting function \(\textsc{Decompose}(q,p)\) that produces a set of sub-queries \(\{\tilde{q}_{1},\dots,\tilde{q}_{n}\}\), where \(p\) is a fixed natural language prompt provided to an instruction-tuned language model. The number of sub-queries \(n\) is not fixed but typically small, depending on how many distinct aspects or reasoning steps are involved in answering \(q\). The final set of queries used for retrieval is defined as \(Q=\{q\}\cup\textsc{Decompose}(q,p)\), where the original query \(q\) is always retained to preserve baseline retrieval performance.

3.2 Reranker Module

Decomposing a complex question \(q\) into multiple sub-queries \(\{\tilde{q}_{1},\dots,\tilde{q}_{n}\}\) naturally increases retrieval coverage but also introduces the risk of noise. Since documents are retrieved independently for each sub-query, some may be overly specific, only partially relevant, or even unrelated to the original question. To address this, we apply a reranking module that scores each retrieved document based on its relevance to the original complex query \(q\). This step helps to realign the expanded candidate pool with the user’s initial intent by filtering out documents that, while relevant to a sub-question, do not meaningfully contribute to answering \(q\) as a whole. The goal is to retain only passages that clearly address distinct aspects of the original question, improving precision in the final evidence set.

4 Experiments

We evaluate our proposed question decomposition pipeline on established multi-hop question answering benchmarks, focusing specifically on the retrieval stage. This allows us to isolate and directly measure improvements in evidence selection, independent of downstream generation. Following prior work, we report results on the evaluation split, as gold test labels are not publicly available.

4.1 Datasets

We use the following datasets in our experiments:

MultiHop-RAG.

MultiHop-RAG (Tang and Yang, 2024) is specifically designed for RAG pipelines and requires aggregating evidence from multiple sources to answer each query. In addition to question-answer pairs, it provides gold evidence annotations, enabling fine-grained evaluation of both retrieval accuracy and multi-hop reasoning. Importantly, the retrieval and generation components are evaluated separately, allowing for focused analysis of each component. This separation allows fair comparison across systems.

HotpotQA.

HotpotQA (Yang et al., 2018) is a widely used multi-hop question answering benchmark constructed over Wikipedia. It features questions that explicitly require reasoning over two or more supporting passages. Gold answers and annotated supporting facts are provided, making it suitable for evaluating both retrieval and end-to-end QA performance. In this work, we focus on retrieval accuracy to assess how well different strategies recover the necessary evidence.

4.2 Baselines

To assess the individual and combined contributions of question QD and reranking within multi-hop RAG, we evaluate four system configurations:

- 1. 

Naive RAG is the base setup in which a single query \(q\) is embedded, and the top-\(k\) most relevant passages are retrieved from the corpus \(\mathcal{D}\) using dense retrieval.

- 2. 

RAG + QD modifies the retrieval stage by introducing question decomposition. The original query \(q\) is transformed into a set of sub-queries \(\{\tilde{q}_{1},\dots,\tilde{q}_{n}\}\), and retrieval is performed independently for each element of \(Q=\{q\}\cup\{\tilde{q}_{i}\}\). The retrieved results are merged, and the top-\(k\) passages are selected based on similarity scores. This setup increases retrieval coverage by capturing information across multiple query aspects.

- 3. 

RAG + Reranker retains the single-query retrieval approach but adds a reranking step. To support more diverse initial candidates, we retrieve the top-\(2k\) passages for the original query (\(2\times k\) candidates), which are then scored by a reranker. The top-\(k\) passages according to this score are selected as final input.

- 4. 

RAG + QD + Reranker combines both components. It first decomposes the query into sub-queries, retrieves documents for each, merges the results, and applies reranking to select the final top-\(k\) passages. This configuration aims to improve both evidence coverage and ranking precision in multi-hop QA scenarios.

4.3 Evaluation Metrics

We report dataset-specific evaluation metrics in accordance with the protocols defined for each benchmark.

MultiHop-RAG.

Following Tang and Yang (2024), we report the following three retrieval-oriented metrics:

- • 

Hits@\(k\) for \(k\!\in\!\{4,10\}\) which represents the percentage of questions for which at least one gold evidence appears in the top-\(k\) retrieved passages.

- • 

MAP@10 (mean average precision) computes the average precision at each rank position where a gold passage is retrieved, and then averages this over all queries. We truncate at rank 10.

- • 

MRR@10 (mean reciprocal rank) computes the mean of the reciprocal rank of the first correct passage, rewarding systems that surface a gold document as early as possible. We also truncate at rank 10.

HotpotQA.

For HotpotQA, we adopt the official QA-centric evaluation metrics introduced in the original benchmark (Yang et al., 2018; Rajpurkar et al., 2016). Results are reported separately for (i) answer accuracy, (ii) supporting fact prediction, and (iii) their joint correctness. The joint metric constitutes a stricter criterion, requiring both the predicted answer and the corresponding supporting evidence to be correct. This provides a more comprehensive assessment of system performance by jointly evaluating generation quality and the relevance of retrieved evidence.

- • 

EM (exact match) measures whether the predicted answer exactly matches the reference answer string.

- • 

F1, Precision, Recall measure token-level overlap between the predicted and reference answers, thus allowing for partially correct answers.

- • 

Supporting-Fact EM, F1, Precision, Recall are the same metrics applied to the gold-labeled supporting facts.

- • 

Joint EM, F1, Precision, Recall considers a prediction correct only if both the answer and all supporting facts are correct. This metric captures the system’s ability to jointly generate correct answers and identify the correct supporting evidence.

4.4 Implementation Details

Retrieval

We embed each passage chunk using bge-large-en-v1.5 (\(d{=}1024\)) (Xiao et al., 2023). The resulting embeddings are stored in a FAISS IndexFlatIP index to enable exact maximum inner product search. This setup ensures that any observed gains are attributable to question decomposition and reranking, rather than approximations introduced by approximate nearest neighbor search (Douze et al., 2024; Facebookresearch, 2024).

Reranker

We rescore the retrieved passages using the bge-reranker-large cross-encoder (Xiao et al., 2023). The model outputs a relevance logit for each query–passage pair. We then sort the passages by their scores and retain the top-\(k\) passages, which are appended to the prompt for answer generation.

Generation Model

We generate answers using Qwen2.5-32B-Instruct (Qwen Team, 2024; Yang et al., 2024), operating in bfloat16 precision. We use maximum sequence length of 512 tokens.

Software

In our implementations, we use LangChain (LangChain, 2025), Huggingface Transformers (Wolf et al., 2020), and faiss-cpu (Yamaguchi, 2025). All our experiments are executed on NVIDIA A100 GPUs with 80GB of memory.

4.5 Hyperparameters

We use the following hyperparameters across all experiments: the number of retrieved passages is fixed at \(k=10\) for all datasets, consistent with the official evaluation settings of both HotpotQA and MultiHop-RAG. Both sub-query generation and answer synthesis are performed with a sampling temperature of 0.8; and we apply nucleus sampling with \(\text{Top-}p=0.8\).

5 Results

5.1 MultiHop-RAG

11footnotetext: Results taken from Tang and Yang (2024).

We present retrieval results on the MultiHop-RAG dataset in Table 1. Question decomposition (qd) and reranking (rr) individually improve recall-oriented metrics: qd yields +4.4 percentage points on Hits@4 and +2.9 on Hits@10, while rr achieves a +7.6 point gain on Hits@4. Reranking also substantially improves MAP@10 and MRR@10. Our proposed pipeline, which combines both modules (qd+rr), achieves the strongest results overall, reaching 87.2% Hits@10 and 0.635 MRR@10.

For comparison, the strongest configurations in the original MultiHop-RAG paper (Tang and Yang, 2024), which use text-ada-002 (OpenAI, 2022) and voyage-02 (Voyage AI Innovations Inc., 2024) embeddings with bge-reranker-large reranker. Despite using a smaller embedding model, we demonstrate strong improvements over the reported 74.7% Hits@10 and 0.586 MRR@10. Our qd+rr thus improves Hits@10 by 16.5% and MRR@10 by 8.4%. However, we also notice that our approach falls short on MAP@10.

Interestingly, despite the larger retrieval pool from decomposition, MAP@10 also increases (0.322 vs. 0.274 in rr), suggesting that reranking not only filters noise but leverages the broader context to prioritize relevant passages. These findings reinforce the complementary strengths of QD and reranking: decomposition expands coverage, and reranking restores precision.

5.2 HotpotQA

Table 2 presents answer-level, supporting-fact, and joint metrics on the dev split of HotpotQA.22 2 The official test set is hidden; as we do not train new models, we follow standard practice and evaluate on the dev set. Applying question decomposition (qd) alone yields only marginal improvements over the naive RAG baseline, with answer F1 increasing from 31.3 to 32.3 and EM from 25.4 to 26.1. Reranking (rr) leads to stronger gains (F1: 32.9, EM: 26.4), demonstrating its effectiveness in improving retrieval relevance. The combined system (qd+rr) achieves the best overall results, with the highest answer EM (28.1), F1 (35.0), precision (37.1), and recall (34.8), indicating that improved coverage and ranking together lead to better evidence-grounded answers.

For supporting-fact metrics, qd+rr achieves the highest precision (46.8), despite having lower EM (17.9) and F1 (11.2) compared to rr, which achieves the highest supporting-fact EM (19.6) and F1 (12.9). Interestingly, qd+rr achieves the highest supporting-fact and joint precision (46.8 and 23.1, respectively), even though decomposition typically expands the retrieval pool and might be expected to reduce precision. This suggests that reranking effectively filters out less relevant candidates, even when starting from a broader and potentially noisier set. Moreover, the results indicate that decomposed sub-queries may surface complementary evidence that, after reranking, leads to more complete and better-aligned evidence sets. In some cases, a single document may contain answers to multiple sub-parts of a complex query, allowing the system to retrieve multi-hop evidence more efficiently than anticipated. These findings highlight the strength of combining decomposition with reranking: the former improves coverage, while the latter restores precision.

5.3 Ablation: subqueries generated vs. gold evidences

Table 3 compares the number of gold evidence sentences per query with the number of subqueries produced by the question decomposition module. We instruct the LLM to generate at most 5 subqueries per query in order to keep our experiments strictly zero-shot. Most questions require only two or three supporting facts (e.g., 67.4% of HotpotQA have two), yet the LLM almost always generates exactly five subqueries (93.3% on MultiHop-RAG, 98.6% on HotpotQA), matching the prompt limit. However, we note that allowing variable-size decomposition could better align with actual evidence needs.

Correlation analysis. Both Pearson and Spearman coefficients are near zero (Table 5), indicating no correlation relationship between the number of sub-queries. This suggests that the LLM does not aim to predict the number of reasoning steps (or “hops”), but instead produces a diverse set of focused subqueries. Importantly, our goal was not to mirror the gold evidence count, but to ensure broad coverage through over-complete decomposition, increasing the chance of retrieving all relevant evidence. The near-zero correlation scores suggest the model applies a fixed subquery “budget” defined by the prompt, rather than adapting to question complexity.

5.4 Efficiency

Table 4 reports end-to-end retrieval latency (excluding generation) for 250 MultiHop-RAG queries. While Naive RAG is extremely fast (0.03s/query), adding reranking (rr) increases latency substantially to 0.88s/query due to the cost of scoring and sorting candidate passages with a cross-encoder. The overhead of question decomposition (qd) is 16.7s/query. This is primarily due to the additional LLM inference required to generate subqueries. When combined, the full qd+rr system reaches 18.9s/query, thus slower than the simple naive RAG baseline. However, once decomposed, subqueries can be reused (e.g., through caching) so that the latency remains identical to the baseline. A practical implementation is trivial: keep a small key-value store whose key is the raw user query and whose value is the list of generated sub-queries; on a cache hit the expensive QD LLM call is skipped entirely. These results highlight a key tradeoff: while qd+rr achieves the best retrieval quality (Section 5.1), it does so at the cost of increased latency.

6 Related Work

Retrieval-Augmented Generation and Multi-Hop QA.

RAG augments LLMs with access to external information at inference time, addressing their inherent limitations in handling up-to-date or specialized knowledge (Lewis et al., 2020). RAG has shown promise in knowledge-intensive tasks such as open-domain and multi-hop question answering (QA), where single-document retrieval is often insufficient (Yang et al., 2018; Joshi et al., 2017). However, RAG performance heavily depends on the quality of retrieved content—irrelevant or misleading passages can significantly impair answer quality (Cho et al., 2023; Shi et al., 2023; Yan et al., 2024).

Question Decomposition for Multi-Hop Retrieval.

To better address multi-hop queries that span multiple evidence sources, recent work has explored decomposing complex questions into simpler subqueries (Feldman and El-Yaniv, 2019; Yao et al., 2023; Fazili et al., 2024; Xu et al., 2024; Shao et al., 2023) using large language models as synthetic data generator (Golde et al., 2023; Li and Zhang, 2024). This decomposition strategy allows models to target different aspects of a query independently, thereby facilitating more complete evidence aggregation (Press et al., 2023). However, this approach is not without limitations. One notable issue is the "lost-in-retrieval" problem (Zhu et al., 2025), where LLMs fail to match the recall performance of specialized models such as those trained for named entity recognition (Golde et al., 2024). Further, many of these approaches rely on sequential subquestion resolution, which introduces latency and increases the risk of cascading errors (Mavi et al., 2024). Alternative techniques involve decomposing queries using specialized models or fine-tuning decomposition modules (Min et al., 2019; Srinivasan et al., 2022; Zhou et al., 2022; Wang et al., 2024a; Wu et al., 2024), limiting their generality. Our work instead adopts a single-step decomposition approach using general-purpose LLMs without task-specific training, ensuring modularity and ease of integration.

Reranking for Precision Retrieval.

Reranking methods further refine the retrieval stage by scoring initially retrieved candidates using more expressive models, typically cross-encoders (Nogueira and Cho, 2020). These models evaluate query-document pairs jointly, capturing fine-grained interactions and significantly improving relevance over dual-encoder architectures (Reimers and Gurevych, 2019). Reranking has proven effective in boosting precision for multi-hop and complex QA pipelines (Tang and Yang, 2024). Our approach leverages cross-encoder reranking in conjunction with question decomposition, which together enhance both document coverage and ranking quality.

Complementary Approaches.

A range of complementary strategies has been proposed to optimize retrieval for complex queries, including adaptive retrieval (Jeong et al., 2024), corrective reranking (Yan et al., 2024), and self-reflective generation (Asai et al., 2023). Techniques such as hypothetical document embeddings (HyDE) (Gao et al., 2022) and query rewriting (Chan et al., 2024; Ma et al., 2023) focus on improving the retrieval query itself. While promising, many of these methods involve non-trivial training or model customization. In contrast, our method is lightweight, model-agnostic, and easily deployable within existing RAG architectures.

7 Conclusion

This study examined how LLM-based question decomposition (QD) and cross-encoder reranking influence retrieval-augmented generation for complex and multi-hop question answering. Across four system variants and two datasets, the combination of QD and reranking provided the largest gains, increasing retrieval and answer correctness, without requiring extra training or domain-specific tuning. Splitting a query into focused sub-queries broadened evidence coverage, while the reranker promoted the most relevant passages, yielding improvements on benchmark datasets.

But the approach is not without downsides. If a query is already precise, decomposition can introduce noise, and reranking cannot remove every irrelevant passage. Both modules also add computation, which may be prohibitive in low-latency scenarios. Performance further depends on the quality of the LLM used for sub-query generation and on an appropriate choice of reranker.

Future work. Employing QD only when a query is predicted to need multi-hop reasoning could preserve most benefits while cutting overhead. The incorporation of both QD and reranking inevitably increases computational overhead, which can be a limitation in low-latency, real-time deployments. Future work could therefore focus on efficiency-oriented variants, e.g. swapping in smaller instruction models for QD or using lightweight rerankers, to keep response times low without sacrificing accuracy. Additional gains may come from testing alternative LLMs, rerankers and prompts, and from tuning the number of sub-queries and retrieved passages. Additionally, human studies and domain-specific evaluations can deepen our understanding of real-world impact and clarify how generated sub-queries relate to required evidence.

Limitations

While our approach improves multi-hop retrieval quality, it has several limitations that warrant further attention.

Single-hop and adverse cases. Question decomposition can be counterproductive when the original query is already specific. In such cases, subqueries may introduce noise or distract from the original intent. In rare instances, none of the generated subqueries retrieve stronger evidence than the original query alone.

Prompt and model sensitivity. The quality of subqueries is sensitive to both the prompt design and the underlying LLM. This dependence may require prompt tuning or model selection when adapting the method to new domains or languages, potentially limiting generalization.

Computational overhead. As discussed in §5.4, generating \(M\) subqueries and reranking \(M\times k\) candidate passages substantially increases latency and GPU requirements. This motivates future work on more efficient decomposition strategies, such as lightweight LLMs, retrieval-aware early stopping, or subquery caching.

Pipeline complexity. Our design adds two separate modules to the standard RAG stack. Although both are plug-and-play, and rerankers are already commonly used in RAG pipelines (Saxena et al., 2025), every extra component increases engineering overhead, latency, and potential points of failure.

Reranker and domain dependence. The observed gains rely on a strong, domain-aligned cross-encoder reranker. When the reranker is mismatched with the retrieval or task domain, the benefits of decomposition may diminish or vanish entirely.

Lack of iterative retrieval. Our pipeline operates in a single-shot manner: subqueries are generated once and not updated based on retrieved evidence. This limits its ability to support adaptive multi-step reasoning, which might be necessary for more complex tasks.

Acknowledgments

We thank all reviewers for their valuable comments. Jonas Golde is supported by the Bundesministerium für Bildung und Forschung (BMBF) as part of the project “FewTuRe” (project number 01IS24020). Alan Akbik is supported by the Deutsche Forschungsgemeinschaft (DFG, German Research Foundation) under Emmy Noether grant “Eidetic Representations of Natural Language” (project number 448414230) and under Germany’s Excellence Strategy “Science of Intelligence” (EXC 2002/1, project number 390523135).

References

- Asai et al. (2023) Akari Asai, Zeqiu Wu, Yizhong Wang, Avirup Sil, and Hannaneh Hajishirzi. 2023. Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection. Preprint, arXiv:2310.11511.
- Chan et al. (2024) Chi-Min Chan, Chunpu Xu, Ruibin Yuan, Hongyin Luo, Wei Xue, Yike Guo, and Jie Fu. 2024. RQ-RAG: Learning to Refine Queries for Retrieval Augmented Generation. Preprint, arXiv:2404.00610.
- Cho et al. (2023) Sukmin Cho, Jeongyeon Seo, Soyeong Jeong, and Jong C. Park. 2023. Improving Zero-shot Reader by Reducing Distractions from Irrelevant Documents in Open-Domain Question Answering. Preprint, arXiv:2310.17490.
- Douze et al. (2024) Matthijs Douze, Alexandr Guzhva, Chengqi Deng, Jeff Johnson, Gergely Szilvasy, Pierre-Emmanuel Mazaré, Maria Lomeli, Lucas Hosseini, and Hervé Jégou. 2024. The Faiss library. Preprint, arXiv:2401.08281.
- Facebookresearch (2024) Facebookresearch. 2024. Faiss indexes. https://github.com/facebookresearch/faiss/wiki/ Faiss-indexes.
- Fazili et al. (2024) Barah Fazili, Koustava Goswami, Natwar Modani, and Inderjeet Nair. 2024. GenSco: Can Question Decomposition based Passage Alignment improve Question Answering? Preprint, arXiv:2407.10245.
- Feldman and El-Yaniv (2019) Yair Feldman and Ran El-Yaniv. 2019. Multi-Hop Paragraph Retrieval for Open-Domain Question Answering. Preprint, arXiv:1906.06606.
- Gao et al. (2022) Luyu Gao, Xueguang Ma, Jimmy Lin, and Jamie Callan. 2022. Precise Zero-Shot Dense Retrieval without Relevance Labels. Preprint, arXiv:2212.10496.
- Glass et al. (2022) Michael Glass, Gaetano Rossiello, Md Faisal Mahbub Chowdhury, Ankita Naik, Pengshan Cai, and Alfio Gliozzo. 2022. Re2G: Retrieve, Rerank, Generate. In Proceedings of the 2022 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, pages 2701–2715, Seattle, United States. Association for Computational Linguistics.
- Golde et al. (2023) Jonas Golde, Patrick Haller, Felix Hamborg, Julian Risch, and Alan Akbik. 2023. Fabricator: An open source toolkit for generating labeled training data with teacher LLMs. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing: System Demonstrations, pages 1–11, Singapore. Association for Computational Linguistics.
- Golde et al. (2024) Jonas Golde, Felix Hamborg, and Alan Akbik. 2024. Large-scale label interpretation learning for few-shot named entity recognition. In Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics (Volume 1: Long Papers), pages 2915–2930, St. Julian’s, Malta. Association for Computational Linguistics.
- Jeong et al. (2024) Soyeong Jeong, Jinheon Baek, Sukmin Cho, Sung Ju Hwang, and Jong C. Park. 2024. Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language Models through Question Complexity. Preprint, arXiv:2403.14403.
- Joshi et al. (2017) Mandar Joshi, Eunsol Choi, Daniel S. Weld, and Luke Zettlemoyer. 2017. TriviaQA: A Large Scale Distantly Supervised Challenge Dataset for Reading Comprehension. Preprint, arXiv:1705.03551.
- Karpukhin et al. (2020) Vladimir Karpukhin, Barlas Oğuz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov, Danqi Chen, and Wen-tau Yih. 2020. Dense Passage Retrieval for Open-Domain Question Answering. Preprint, arXiv:2004.04906.
- LangChain (2025) LangChain. 2025. LangChain. https://www.langchain.com/.
- Lewis et al. (2020) Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, Sebastian Riedel, and Douwe Kiela. 2020. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. Technical Report arXiv:2005.11401, arXiv.
- Li and Zhang (2024) Kunze Li and Yu Zhang. 2024. Planning first, question second: An LLM-guided method for controllable question generation. In Findings of the Association for Computational Linguistics: ACL 2024, pages 4715–4729, Bangkok, Thailand. Association for Computational Linguistics.
- Ma et al. (2023) Xinbei Ma, Yeyun Gong, Pengcheng He, Hai Zhao, and Nan Duan. 2023. Query Rewriting for Retrieval-Augmented Large Language Models. Preprint, arXiv:2305.14283.
- Mavi et al. (2024) Vaibhav Mavi, Anubhav Jangra, and Adam Jatowt. 2024. Multi-hop Question Answering. Preprint, arXiv:2204.09140.
- Min et al. (2019) Sewon Min, Victor Zhong, Luke Zettlemoyer, and Hannaneh Hajishirzi. 2019. Multi-hop Reading Comprehension through Question Decomposition and Rescoring. Preprint, arXiv:1906.02916.
- Nogueira and Cho (2020) Rodrigo Nogueira and Kyunghyun Cho. 2020. Passage Re-ranking with BERT. Technical Report arXiv:1901.04085, arXiv.
- OpenAI (2022) OpenAI. 2022. New and improved embedding model. https://openai.com/index/new-and-improved-embedding-model/.
- Perez et al. (2020) Ethan Perez, Patrick Lewis, Wen-tau Yih, Kyunghyun Cho, and Douwe Kiela. 2020. Unsupervised Question Decomposition for Question Answering. Preprint, arXiv:2002.09758.
- Press et al. (2023) Ofir Press, Muru Zhang, Sewon Min, Ludwig Schmidt, Noah A. Smith, and Mike Lewis. 2023. Measuring and Narrowing the Compositionality Gap in Language Models. Preprint, arXiv:2210.03350.
- Qwen Team (2024) Qwen Team. 2024. Qwen2.5: A Party of Foundation Models! https://qwenlm.github.io/blog/qwen2.5/.
- Rajpurkar et al. (2016) Pranav Rajpurkar, Jian Zhang, Konstantin Lopyrev, and Percy Liang. 2016. SQuAD: 100,000+ Questions for Machine Comprehension of Text. Preprint, arXiv:1606.05250.
- Reimers and Gurevych (2019) Nils Reimers and Iryna Gurevych. 2019. Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. Technical Report arXiv:1908.10084, arXiv.
- Saxena et al. (2025) Yash Saxena, Ankur Padia, Mandar S. Chaudhary, Kalpa Gunaratna, Srinivasan Parthasarathy, and Manas Gaur. 2025. Ranking Free RAG: Replacing Re-ranking with Selection in RAG for Sensitive Domains. Preprint, arXiv:2505.16014.
- Shao et al. (2023) Zhihong Shao, Yeyun Gong, Yelong Shen, Minlie Huang, Nan Duan, and Weizhu Chen. 2023. Enhancing Retrieval-Augmented Large Language Models with Iterative Retrieval-Generation Synergy. Preprint, arXiv:2305.15294.
- Shi et al. (2023) Freda Shi, Xinyun Chen, Kanishka Misra, Nathan Scales, David Dohan, Ed Chi, Nathanael Schärli, and Denny Zhou. 2023. Large Language Models Can Be Easily Distracted by Irrelevant Context. Preprint, arXiv:2302.00093.
- Srinivasan et al. (2022) Krishna Srinivasan, Karthik Raman, Anupam Samanta, Lingrui Liao, Luca Bertelli, and Mike Bendersky. 2022. QUILL: Query Intent with Large Language Models using Retrieval Augmentation and Multi-stage Distillation. Preprint, arXiv:2210.15718.
- Tang and Yang (2024) Yixuan Tang and Yi Yang. 2024. MultiHop-RAG: Benchmarking Retrieval-Augmented Generation for Multi-Hop Queries. Preprint, arXiv:2401.15391.
- Voyage AI Innovations Inc. (2024) Voyage AI Innovations Inc. 2024. Voyage AI | Home. https://www.voyageai.com/.
- Wang et al. (2024a) Shuting Wang, Xin Yu, Mang Wang, Weipeng Chen, Yutao Zhu, and Zhicheng Dou. 2024a. RichRAG: Crafting Rich Responses for Multi-faceted Queries in Retrieval-Augmented Generation. Preprint, arXiv:2406.12566.
- Wang et al. (2024b) Xiaohua Wang, Zhenghua Wang, Xuan Gao, Feiran Zhang, Yixin Wu, Zhibo Xu, Tianyuan Shi, Zhengyuan Wang, Shizheng Li, Qi Qian, Ruicheng Yin, Changze Lv, Xiaoqing Zheng, and Xuanjing Huang. 2024b. Searching for Best Practices in Retrieval-Augmented Generation. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pages 17716–17736, Miami, Florida, USA. Association for Computational Linguistics.
- Wolf et al. (2020) Thomas Wolf, Lysandre Debut, Victor Sanh, Julien Chaumond, Clement Delangue, Anthony Moi, Pierric Cistac, Tim Rault, Rémi Louf, Morgan Funtowicz, Joe Davison, Sam Shleifer, Patrick von Platen, Clara Ma, Yacine Jernite, Julien Plu, Canwen Xu, Teven Le Scao, Sylvain Gugger, and 3 others. 2020. HuggingFace’s Transformers: State-of-the-art Natural Language Processing. Preprint, arXiv:1910.03771.
- Wu et al. (2024) Jian Wu, Linyi Yang, Yuliang Ji, Wenhao Huang, Börje F. Karlsson, and Manabu Okumura. 2024. GenDec: A robust generative Question-decomposition method for Multi-hop reasoning. Preprint, arXiv:2402.11166.
- Xiao et al. (2023) Shitao Xiao, Zheng Liu, Peitian Zhang, Niklas Muennighoff, Defu Lian, and Jian-Yun Nie. 2023. C-Pack: Packed Resources For General Chinese Embeddings. Preprint, arXiv:2309.07597.
- Xu et al. (2024) Shicheng Xu, Liang Pang, Huawei Shen, Xueqi Cheng, and Tat-Seng Chua. 2024. Search-in-the-Chain: Interactively Enhancing Large Language Models with Search for Knowledge-intensive Tasks. Preprint, arXiv:2304.14732.
- Yamaguchi (2025) Kota Yamaguchi. 2025. Faiss-cpu: A library for efficient similarity search and clustering of dense vectors.
- Yan et al. (2024) Shi-Qi Yan, Jia-Chen Gu, Yun Zhu, and Zhen-Hua Ling. 2024. Corrective Retrieval Augmented Generation. Technical Report arXiv:2401.15884, arXiv.
- Yang et al. (2024) An Yang, Baosong Yang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang Zhou, Chengpeng Li, Chengyuan Li, Dayiheng Liu, Fei Huang, Guanting Dong, Haoran Wei, Huan Lin, Jialong Tang, Jialin Wang, Jian Yang, Jianhong Tu, Jianwei Zhang, Jianxin Ma, and 43 others. 2024. Qwen2 Technical Report. Preprint, arXiv:2407.10671.
- Yang et al. (2018) Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W. Cohen, Ruslan Salakhutdinov, and Christopher D. Manning. 2018. HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering. Preprint, arXiv:1809.09600.
- Yao et al. (2023) Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. 2023. ReAct: Synergizing Reasoning and Acting in Language Models. Preprint, arXiv:2210.03629.
- Zhou et al. (2022) Ben Zhou, Kyle Richardson, Xiaodong Yu, and Dan Roth. 2022. Learning to Decompose: Hypothetical Question Decomposition Based on Comparable Texts. Preprint, arXiv:2210.16865.
- Zhu et al. (2025) Rongzhi Zhu, Xiangyu Liu, Zequn Sun, Yiwei Wang, and Wei Hu. 2025. Mitigating lost-in-retrieval problems in retrieval augmented multi-hop question answering. Preprint, arXiv:2502.14245.
