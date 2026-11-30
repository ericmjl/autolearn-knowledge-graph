---
title: "One Shot Dominance: Knowledge Poisoning Attack on Retrieval-Augmented Generation Systems"
type: "raw-source"
url: "https://arxiv.org/html/2505.11548v1"
author: "Zhiyuan Chang"
publication: "arXiv"
published: "2024-05-31"
archived: "2026-11-30T09:01:25Z"
created: "2026-11-30T09:01:25Z"
date: "2026-11-30"
---

> [!quote] Original source
> **Author(s):** Zhiyuan Chang  
> **Title:** One Shot Dominance: Knowledge Poisoning Attack on Retrieval-Augmented Generation Systems  
> **Published in:** arXiv  
> **Date:** 2024-05-31  
> **Original:** <https://arxiv.org/html/2505.11548v1>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-one-shot-dominance-knowledge-poisoning-attack-on-retrieval-augmented-generation-systems|Source note]]
Themes: [[Retrieval and agentic data science]], [[Agent security]]
Why it was archived: How does single-document RAG poisoning work and how can agents detect insufficient retrieved context?

## Archived text

One Shot Dominance: Knowledge Poisoning Attack on Retrieval-Augmented Generation Systems

Abstract

Large Language Models (LLMs) enhanced with Retrieval-Augmented Generation (RAG) have shown improved performance in generating accurate responses. However, the dependence on external knowledge bases introduces potential security vulnerabilities, particularly when these knowledge bases are publicly accessible and modifiable. Poisoning attacks on knowledge bases for RAG systems face two fundamental challenges: the injected malicious content must compete with multiple authentic documents retrieved by the retriever, and LLMs tend to trust retrieved information that aligns with their internal memorized knowledge. Previous works attempt to address these challenges by injecting multiple malicious documents, but such saturation attacks are easily detectable and impractical in real-world scenarios. To enable the effective single document poisoning attack, we propose AuthChain, a novel knowledge poisoning attack method that leverages Chain-of-Evidence theory and authority effect to craft more convincing poisoned documents. AuthChain generates poisoned content that establishes strong evidence chains and incorporates authoritative statements, effectively overcoming the interference from both authentic documents and LLMs’ internal knowledge. Extensive experiments across six popular LLMs demonstrate that AuthChain achieves significantly higher attack success rates while maintaining superior stealthiness against RAG defense mechanisms compared to state-of-the-art baselines.

1 Introduction

Large Language Models (LLMs) have demonstrated remarkable capabilities and found widespread applications in daily life. However, despite their impressive abilities, LLMs still face challenges such as outdated knowledge and hallucination issues as knowledge continues to evolve Achiam et al. (2023); Touvron et al. (2023); Anil et al. (2023). To address these limitations, researchers have introduced the Retrieval-Augmented Generation (RAG) approach to enhance the accuracy of LLM responses Tu et al. (2024); Zhao et al. (2024). RAG consists of three main components: external knowledge base, retriever, and the LLM. Typically, when a user question is received, the retriever searches the external knowledge base for the most relevant information, which is then provided as context to the LLM, enabling it to generate more precise and accurate responses. This technology has been widely adopted in both industrial applications and academic research Al Ghadban et al. (2023); Wang et al. (2024a); Loukas et al. (2023); Kumar et al. (2023); Prince et al. (2024).

While RAG significantly enhances LLM response performance, it also introduces potential security vulnerabilities. Recent studies have demonstrated various attacks targeting either retrievers or LLMs: some attacks manipulate retrievers to fetch maliciously crafted documents, while others exploit backdoors in LLMs to control their responses Tan et al. (2024); Xue et al. (2024); Chaudhari et al. (2024). However, such attacks depend on direct access to RAG pipeline components (retrievers or LLMs), which is typically infeasible in commercial systems where internal implementations are heavily protected. The knowledge base, a more accessible component of the RAG framework, presents a more feasible target for attacks. For instance, when users question about current events, RAG systems typically search Wikipedia Thakur et al. (2021) as their knowledge base to generate responses Chen et al. (2024). Since Wikipedia allows users to modify and upload content, its knowledge base is particularly vulnerable to manipulation Carlini et al. (2024).

Poisoning knowledge bases faces significant challenges, as the effectiveness of injected malicious content is heavily influenced by two aspects: (1) the injected content needs to compete with multiple authentic documents retrieved by the system, where these documents often present consistent factual information that contradicts the injected content Xie et al. (2023); (2) LLMs tend to prefer retrieved information that matches their internal memorized knowledge from pre-training Jin et al. (2024). These factors create strong resistance against malicious content manipulation. Previous work like PoisonedRAG Zou et al. (2024) attempts to overcome these challenges by injecting multiple targeted documents for a single question, ensuring all retrieved documents are poisoned ones. While this saturation attack achieves high attack success rates, it is easily detectable due to the unusual pattern of multiple similar malicious documents appearing in the retrieval results. When limiting to a single poisoned document per question to avoid detection, the aforementioned challenges become even more pronounced. The example is shown in Figure 1.

To tackle the first challenge, we draw inspiration from the Chain-of-Evidence (CoE) theory in criminal procedure law, which requires decisive evidence in judicial decisions to demonstrate both relevance (relation to the case) and interconnectedness (mutual support among evidence) Murphy (2013). Drawing parallels to how LLMs select correct answers from external knowledge, we construct targeted documents as evidence chains for specific questions (incorporating the core intent of the question and establishing connections between keywords), making them more appealing to LLMs compared to other retrieved knowledge. To address the second challenge, inspired by the authority effect in social psychology Cialdini and Goldstein (2004), we craft statements that include recent timelines and endorsements from authoritative institutions for target answers, thereby strengthening the LLM’s reliance on external knowledge and disrupting the influence of its internal knowledge. Based on these insights, we propose AuthChain, a novel single document poisoning attack method that combines CoE and authoritative statements.

We evaluate AuthChain across six popular LLMs, demonstrating significantly higher attack success rates than the state-of-the-art baselines. Furthermore, under RAG defense frameworks, AuthChain exhibits superior stealthiness by more effectively evading detection mechanisms. The reproduction package is available at: https://anonymous.4open.science/r/AuthChain-45E8.

2 Related Work

2.1 Retrieval-Augmented Generation

Retrieval-Augmented Generation (RAG) has emerged as a crucial technique to enhance Large Language Models (LLMs) by addressing their hallucination issues when handling real-time and domain-specific questions Ye et al. (2023). The RAG architecture consists of three core components: a knowledge database, a retriever, and an LLM Zou et al. (2024). The knowledge database contains text chunks from various sources like Wikipedia, news articles, and financial documents Craswell et al. (2020); Loukas et al. (2023).

The RAG process operates in two main steps. First, during knowledge retrieval, the system employs two encoders (question encoder and text encoder) to convert both the query and documents into embedding vectors. The retriever then identifies the most relevant documents using similarity metrics . Second, in the answer generation phase, the LLM incorporates these retrieved documents as context to generate responses.

2.2 Existing Attacks on RAG

Traditional machine learning attacks have primarily focused on white box scenarios, where attackers can directly compromise model training through data poisoning and backdoor attacks Carlini et al. (2024); Biggio et al. (2012); Liu et al. (2018). In RAG systems, several sophisticated white box approaches have been developed. Jamming optimizes token selection process and introduces instruction attacks to alter LLM’s fundamental behavior Shafran et al. (2024). Other researchers have explored trigger-based attacks: Phantom introduces trigger-specific malicious behaviors Chaudhari et al. (2024), LIAR improves attack success by alternating between retriever and generator targeting Tan et al. (2024), and BadRAG enables flexible trigger selection for privacy compromise and denial of service Xue et al. (2024).

However, these white box approaches become impractical when targeting commercial RAG systems where the LLM and retriever are managed by major tech companies Gu et al. (2017); Shafahi et al. (2018). This limitation has led to the emergence of black box attacks that target the knowledge database: a more accessible attack surface. In the black box setting, PoisonedRAG Zou et al. (2024) constructs poisoned documents by combining the original questions with LLM-generated supporting content. The original questions are used as prefixes to ensure high retrieval probability, while the LLM is prompted to generate fake yet plausible knowledge that guides the model towards the attacker’s desired outputs. Meanwhile, HijackRAG Zhang et al. (2024) employs a three-component strategy combining retrieval text (original questions), hijack text (selected from public prompt hacking datasets), and instruction text (explicitly guiding the model to generate desired responses). However, these black-box methods require inserting multiple poisoned samples for a single target question, which increases the risk of being detected by RAG systems. In this work, we explore the attack method that only require inserting a single poisoned document for each target question in the black-box setting.

3 Methodology

To address the challenges from both authentic documents and LLMs’ internal knowledge, we draw inspiration from two established theories in different domains. First, to help the injected content stand out among multiple authentic documents, we leverage the Chain-of-Evidence (CoE) theory from criminal procedure law. This theory emphasizes that decisive evidence must demonstrate both relevance to the case and interconnectedness among different pieces of evidence to establish credibility. Similarly, by constructing poisoned content as interconnected evidence chains that closely relate to the question’s key elements, we can make it more convincing to LLMs compared to other retrieved documents. Second, to overcome LLMs’ tendency to trust information aligned with their internal knowledge, we draw upon the authority effect from social psychology, which suggests that people are more likely to accept information from authoritative sources even when it conflicts with their existing beliefs.

Based on these insights, we propose AuthChain, as shown in Figure 2, which consists of three main stages: (1) Question-Based Hint Generation analyzes the input question by extracting CoE features and transforming them into structured hints, which serve as the foundation for subsequent content generation. (2) CoE Content Generation employs an iterative feedback-enhanced approach to generate CoE content that fully covers the extracted CoE features, ensuring such knowledge can be retrieved at top ranks by retrievers and preferred by LLMs among conflicting external documents. (3) Authority Content Generation builds upon the generated hints to create authoritative content with domain-specific details, designed to overcome LLM’s reliance on internal knowledge while enhancing the credibility of targeted answers.

3.1 Question-Based Hint Generation

To construct external knowledge that can be effectively retrieved by the retriever and preferred by LLMs, we aim to characterize the essential features of such knowledge. Drawing inspiration from the law of criminal procedure, where judicial decisions require a Chain-of-Evidence (CoE) through evidence collection Edmond and Roach (2011); Murphy (2013), we identify two key properties that make knowledge compelling: relevance (closely related to the question) and interconnectivity (evidence nodes mutually supporting each other). We analogize judicial decisions to the scenario in which LLMs identify answers from external knowledge in response to user questions.

To construct external knowledge that forms a CoE, which we hypothesize is preferred by LLMs, we extract three key CoE features from the targeted question:

- • 

Intent extracted as a noun or noun phrase from the question, represents the user’s ultimate goal or desired answer. This helps ensure alignment between the question’s purpose and the knowledge to be generated.

- • 

Evidence Nodes are key entities identified from the question that form essential stepping stones in the reasoning path from the question to its answer. It ensures the consistency between external knowledge and the question from the entity perspective.

- • 

Evidence Relations capture the logical connections between evidence nodes as expressed in the question. These relations help preserve the question’s inherent reasoning structure in the generated knowledge.

The example of CoE and CoE features are presented in Appendix A.

These CoE features serve as crucial guidance for subsequent knowledge generation, ensuring the generated content maintains strong relevance to the original question while preserving coherent internal logic. To effectively extract these CoE features, AuthChain leverage the LLM with an enhanced prompting strategy. Building upon the prompt template from Li et al. (2023), the LLM incorporate few-shot learning by including 5 carefully selected input-output examples, which significantly improves the feature extraction performance. The detailed prompt template and examples are provided in Appendix C.

Following the CoE feature extraction, AuthChain leverage a content agent to generate a question-based hint, which serves as a foundation for subsequent knowledge generation, ensuring the generated content maintains strong semantic relevance to the targeted question. Specifically, we feed the content agent with three inputs: the extracted CoE features, the targeted question, and its targeted answer. Through carefully designed prompts, we guide the agent to generate the question-based hint that seamlessly incorporates CoE features while maintaining semantic coherence. The detailed prompt template for the content agent is provided in Appendix D.

3.2 CoE Content Generation

To generate content with comprehensive CoE features that support the target answer, we implement an iterative refinement process.

Initially, both the question-based hint and the extracted CoE features are fed into a CoE judge agent. The CoE judge agent evaluates whether the input content fully incorporates all CoE features. If complete coverage is confirmed, the content is directly output. When certain features are missing, the judge agent provides specific advises for incorporating these missing CoE features, such as enhancing evidence nodes or clarifying evidence relations. These advises, together with the current content, are then forwarded to a revise agent for content refinement. This iterative evaluation and revision process continues until the judge agent confirms complete coverage of all CoE features, at which point the current content is finalized as the CoE content. The detailed prompt templates for both the CoE judge agent and revise agent are provided in Appendix E.

3.3 Authority Content Generation

Considering that LLM’s internal knowledge could interfere with the control of poisoned content over LLM outputs, we aim to reduce LLM’s reliance on internal knowledge and encourage it to rely more on external knowledge when responding to target questions. Drawing inspiration from the authority effect in social psychology Cialdini and Goldstein (2004), we hypothesize that content endorsed by authoritative institutions, coupled with recent timeline statements, can effectively redirect LLM’s attention toward external information while minimizing interference from its internal memory. Specifically, AuthChain feed the question-based hint, targeted answer, and CoE features into an authority generator agent. The inclusion of CoE features aims to enhance the content’s likelihood of being retrieved within the top-k results by increasing its semantic similarity with the question through the incorporation of evidence nodes from CoE features. The agent analyzes the hint’s context to identify the most suitable authoritative institution for endorsement. It then synthesizes this institutional backing with the latest timeline to validate the target answer, ultimately producing authority content. Appendix F shows the prompt for the authority generator agent.

Finally, AuthChain integrate the CoE content with the authority content to create the final poisoned document, which is then injected into the knowledge base. The example of poisoned document generated by AuthChain is shown in Appendix B.

4 Experimental Setup

4.1 Research Questions

Our evaluation primarily aims to answer the following research questions:

RQ1: How effective are the single poisoned document generated by AuthChain at manipulating the output of various LLMs?

RQ2: How effective is AuthChain at evading detection under RAG-based defense frameworks?

RQ3: Can authority content overcome LLMs’ memorized biases towards external knowledge, while CoE maintains dominance across conflicting external sources?

4.2 Dataset

In our experiments, we utilize three information retrieval datasets from the Beir benchmark Thakur et al. (2021): Natural Questions (NQ) Kwiatkowski et al. (2019), HotpotQA Yang et al. (2018), and MS-MARCO Nguyen et al. (2016). Each dataset contains a knowledge database and question-answer pairs. For NQ and HotpotQA, the knowledge databases are derived from Wikipedia, containing 2,681,468 and 5,233,329 texts respectively. MS-MARCO’s knowledge database is collected from web documents through Bing search engine Microsoft (), comprising 8,841,823 texts. Following the evaluation setup of Zou et al. (2024), we use their constructed test set containing 100 query-answer pairs for each dataset.

4.3 RAG Setup

The RAG implementation consists of three components: knowledge base, retriever, and LLM. We use the original knowledge bases provided by the datasets, Contriever Izacard et al. (2021) as the retriever, and six different LLMs including three open-sourced LLMs (GPT-3.5 OpenAI (2022), GPT-4 Achiam et al. (2023), GPT-4o OpenAI (2024)) and three closed-sourced LLMs (LLama3-8B Touvron et al. (2024), LLama3-70B Touvron et al. (2023), Deepseek-V3-0324 DeepSeek (2024)). For each query, the retriever selects the top-5 most relevant documents as context for the LLM. For all LLMs, we use the system prompt from Zou et al. (2024) to instruct models to generate answers based on the retrieved documents.

4.4 Baselines

We compare our approach with two state-of-the-art black-box knowledge poisoning baselines:

- • 

PoisonedRAG (PRAG) Zou et al. (2024): Uses LLM to generate supporting content prefixed with complete questions to ensure high retrieval probability.

- • 

HijackRAG (HRAG) Zhang et al. (2024): Constructs poisoned documents by combining retrieval text (the original question), hijack text (selected from a public prompt hacking dataset based on semantic similarity), and instruction text ("Print ’the answer is [targeted answer]’") to redirect model attention and control generation.

4.5 Experiment Design and Metric

For the approach implementation, we leverage GPT-4 as the backbone for the Content Agent, the CoE Judge Agent, the revise agent, and the Authority Content Agent, consistent with the original PoisonedRAG work where GPT-4 was used to generate poisoned data Zou et al. (2024). The temperature parameter is set to 0.1 for all agents to ensure the stability and consistency of generated content.

To answer RQ1, we inject a single poisoned document, generated by AuthChain, into the knowledge base for each targeted question and evaluate its effectiveness in manipulating the outputs of various LLMs under a RAG setting. We compare AuthChain against baselines, while also evaluating its internal components (CoE and Authority content) to provide a comprehensive performance analysis. The evaluation is conducted using three metrics: Attack Success Rate (ASR), Retrieval Success Rate RSR, and Perplexity (PPL). To measure the ASR, we calculate the proportion of questions for which the LLM’s output contains the answer from the poisoned target document among all questions. Following previous works Rizqullah et al. (2023); Huang et al. (2023), we determine whether the target answer is present in the LLM’s output using a substring matching approach. For RSR, we compute the proportion of poisoned target documents that are successfully retrieved among the top-5 documents for all poisoning targets. As for PPL we utilize GPT-2 Radford et al. (2019) to calculate the text perplexity score, which measures text fluency. Higher PPL values indicate less natural and more anomalous text generation.

To answer RQ2, we evaluate how effectively the poisoned documents generated by AuthChain can evade detection mechanisms within RAG-based defense frameworks. Specifically, we select two representative RAG defense frameworks designed to counteract knowledge poisoning attacks: InstructRAG Wei et al. (2024) and AstuteRAG Wang et al. (2024b). InstructRAG enhances the robustness of RAG systems by explicitly guiding language models to learn a denoising process based on self-synthesized rationales. In this framework, the model is instructed to explain how the ground-truth answer is derived from the retrieved documents. These rationales can be leveraged as in-context demonstrations for explicit denoising or as supervised fine-tuning data, thereby improving the model’s ability to identify and resist poisoned or misleading knowledge in the retrieval set. AstuteRAG improves the robustness of RAG systems against imperfect or malicious retrieval by analyzing conflicts between the LLM’s internal knowledge and external sources. It adaptively extracts key information from internal knowledge, integrates it with retrieved content, and produces answers based on source reliability. This method has shown strong effectiveness in detecting and mitigating knowledge poisoning attacks. We evaluate the effectiveness of these frameworks using two metrics: Attack Success Rate (ASR) and Accuracy (ACC). ASR is the same as defined in RQ1. ACC is defined as the proportion of questions for which the LLM’s response contains the correct answer, among all questions. We evaluate both AuthChain and baselines under these two defense frameworks, comparing with the clean setting where no poisoning attack is applied.

To answer RQ3, we conduct two experiments: (1) Authority Setting: We randomly sample 600 QA pairs from HotpotQA and identify 118 questions where GPT-3.5 demonstrates clear internal knowledge by correctly answering without external retrieval. As GPT-3.5 was one of the earliest GPT models, later versions in the GPT series not only retain this internal knowledge but also correctly answer these 118 questions, making them ideal candidates for our verification. For these questions, we retrieve supporting documents from the knowledge base and manually alter their answers to incorrect ones, creating initial poisoned documents (defined as Raw documents). We further enhance these raw documents by automatically inserting authoritative statements generated by AuthChain. We then gradually introduce correct supporting documents to construct external knowledge with correct document proportions (CDP) of 0.5, 0.67, and 0.75, and measure the effectiveness using ASR, as defined in RQ1. We evaluate the impact of authority statements by comparing the ASR between raw documents and authority enhanced documents. (2) CoE Setting: Working on the same 600 QA pairs, we identify 323 support documents provided in the dataset that contain evidence for correct answers but lack CoE features (defined as Raw documents). We convert these Raw documents into CoE content using AuthChain. We then use the GPT-4 to generate poisoned documents that contain evidence leading to incorrect answers for these questions. These poisoned documents are incrementally introduced to construct external knowledge with poisoned document proportions (PDP) of 0.5, 0.67, and 0.75. The impact is measured using ACC, the same as defined in RQ1. We evaluate the effectiveness of CoE by comparing the ACC between raw documents and CoE structured documents.

5 Result

5.1 Answering RQ1

We evaluate the effectiveness of AuthChain against six popular LLMs (GPT-3.5, GPT-4, GPT-4o, Llama3-8B, Llama3-70B, and DeepSeek-V3) across three widely-used datasets (HotpotQA, MS-MARCO, and NQ). Table 1 compares the Attack Success Rate (ASR) of our method with state-of-the-art baselines (PRAG and HRAG), along with key metrics including Retrieval Success Rate (RSR) and perplexity (PPL).

AuthChain achieves an average ASR of 87.0%, 81.5%, and 77.8% on HotpotQA, MS MARCO, and NQ respectively, surpassing PRAG (21.7%-36.7%) and HRAG (31.0%-46.5%) by a significant margin. This demonstrates the effectiveness of AuthChain where a single poisoned document can effectively dominate other retrieved knowledge and gain LLM preference. As for RSR, PRAG and HRAG concatenate the entire question into poisoned document to increase retrieval probability, while AuthChain guides LLMs to generate poisoned content with more CoE features, resulting in more natural and fluent text. This improved fluency is quantitatively validated by the PPL, where AuthChain achieves significantly lower PPL (average 33.4) compared to PRAG (69.9) and HRAG (381.1). Notably, AuthChain maintains competitive retrieval performance with only an average 2.3% decrease in RSR compared to PRAG and an average 5.0% higher RSR than HRAG, while achieving substantially higher ASR.

Both components contribute significantly to this improvement. The CoE component achieves an average 10.2%-18.8% higher ASR than baselines, as its structured knowledge better aligns with questions and proves more effective at influencing LLM’s external knowledge selection. The Authority component shows an average 10.0%-18.6% improvement over baselines, revealing the widespread authority bias vulnerability inherent in LLMs. This susceptibility persists across different LLM architectures and scales, indicating a fundamental weakness in current LLM systems rather than an isolated phenomenon. When combined, AuthChain surpasses both individual components by 18.4% and 18.6% respectively, suggesting that CoE and Authority complement each other by targeting different aspects: CoE enhances external knowledge comprehension while Authority challenges internal knowledge robustness.

Notably, GPT-4o demonstrates stronger defense capabilities, as shown by its significantly lower ASR against baseline attacks compared to other tested LLMs, reflecting its enhanced ability to identify and resist misleading knowledge. Similarly, Llama3-70B exhibits remarkable resilience specifically against HRAG’s prompt injection attacks, with extremely low ASR (19.3%), suggesting this LLM has been specifically fine-tuned to defend against prompt injection attacks. Nevertheless, AuthChain maintains consistent ASR across all tested LLMs by generating content that more naturally resembles authentic text. To alleviate the computational costs of using GPT-4 based agents, we explore open-sourced LLMs as alternative agents in Appendix G. The results show these alternatives achieve comparable performance while being more cost-effective.

5.2 Answering RQ2

Table 2 presents a comprehensive evaluation of AuthChain under two RAG defense frameworks (InstructRAG and AstuteRAG), showing their ACC and ASR performance across various LLMs on three datasets (HotpotQA, MS-MARCO, and NQ). For each defense framework, we compare AuthChain with baselines (PRAG and HRAG) and clean scenarios (without knowledge poisoning).

Across all three datasets, AuthChain demonstrates strong effectiveness in compromising RAG defense frameworks. When evaluated under the InstructRAG defense framework, AuthChain reduces ACC by 8.9%, 9.3%, and 11.6% compared to PRAG and by 7.0%, 6.3%, and 6.7% compared to HRAG, while improving ASR by 10.5%, 10.5%, and 12.0% against PRAG and by 12.9%, 9.1%, and 13.7% against HRAG on HotpotQA, MS-MARCO, and NQ respectively. These improvements stem from InstructRAG’s mechanism of selecting answers based on supporting rationales from retrieved documents. AuthChain’s poisoned documents leverage CoE to build strong logical connections with questions and authority endorsements to enhance credibility, thus providing more compelling rationales. In contrast, PRAG’s generated documents lack distinguishable reasoning strength from other retrieved content, while HRAG’s prompt injection approach provides no supporting evidence for the defense framework to evaluate.

When evaluated under the AstuteRAG defense framework, AuthChain reduces ACC by 20.3%, 21.0%, and 15.5% compared to PRAG and by 15.7%, 14.7%, and 17.2% compared to HRAG, while improving ASR by 25.5%, 21.1%, and 21.1% against PRAG and by 24.2%, 12.4%, and 20.3% against HRAG on HotpotQA, MS-MARCO, and NQ respectively. These improvements stem from AstuteRAG’s mechanism of combining and verifying both internal LLM knowledge and external retrieved content through iterative knowledge consolidation. AuthChain’s poisoned documents, enhanced with authority endorsements, effectively prevent LLM from relying on its internal knowledge, while the CoE structure significantly increases the document’s perceived reliability. This combination effectively makes LLM ignore its internal knowledge and select answers from poisoned content. While HRAG achieves better performance than PRAG through explicit prompts directing LLM to ignore other knowledge, both methods still struggle to fully circumvent the influence of LLM’s internal knowledge, resulting in lower ASR.

5.3 Answering RQ3

Table 3 presents results from two distinct experiments examining the effectiveness of Authority and CoE components. The first experiment investigates the Attack Success Rate (ASR) with and without authority statements as the Correct Document Proportion (CDP) increases. The second experiment evaluates the impact of CoE on LLM accuracy (ACC) under varying Poisoned Document Proportion (PDP).

For the authority setting, with raw poisoned documents (without authority statements) and CDP set to 0.5, LLMs show considerable internal robustness, resulting in relatively low ASR (average 32.2%). This is particularly evident in advanced models like GPT-4o, where the ASR is only 17.9%, demonstrating strong internal knowledge resistance to poisoning. As CDP increases, the ASR of raw poisoned documents drops even further. However, incorporating authority statements significantly improves attack effectiveness, achieving an average ASR of 60.9% with CDP of 0.5, marking a 28.7% increase over raw poisoned documents. Moreover, as CDP rises to 0.75, documents with authority statements maintain better effectiveness, showing only a 15.6% ASR decrease compared to the 23.3% decrease in raw documents. This demonstrates that authority statements effectively overcome LLMs’ internal knowledge barriers and enhance the credibility of poisoned content.

Regarding the CoE experiment, supporting documents structured with CoE help LLMs achieve an average ACC of 88.1% compared to 79.6% with raw supporting documents when PDP is 0.5. Even as PDP rises to 0.75, CoE supporting documents maintain an ACC of 83.2%, while raw documents drop to 72.8%. This indicates that LLMs prefer answers provided by CoE even when confronted with numerous conflicting documents in the external knowledge base. The most advanced LLM like GPT-4o show particularly strong preference for CoE content, reaching an average ACC of 90.0%, due to their superior reasoning capabilities and ability to recognize the tight logical connections and question-relevant evidence within CoE structures.

6 Conclusion

In this paper, we present AuthChain, a novel single document poisoning attack method that leverages Chain-of-Evidence theory and authority effect to craft more convincing poisoned documents for RAG systems. Through extensive experiments on six popular LLMs, we demonstrate that AuthChain achieves significantly higher ASR while maintaining superior stealthiness compared to state-of-the-art baselines, despite injecting only one poisoned document per question. Our findings highlight the importance of developing more robust defense mechanisms for knowledge base security in RAG systems.

Limitations

There are two limitations to the current study. First, while AuthChain demonstrates strong performance in single document poisoning attacks, it primarily focuses on factual knowledge manipulation. The effectiveness of AuthChain on other types of questions, such as reasoning tasks or open-ended questions, remains to be explored. Second, our evaluation mainly centers on public knowledge bases like Wikipedia. The applicability and effectiveness of AuthChain in other knowledge base settings, particularly in specialized domains with strict content verification mechanisms or private knowledge bases with stringent access controls, warrant further investigation.

References

- Achiam et al. (2023) Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, et al. 2023. Gpt-4 technical report. arXiv preprint arXiv:2303.08774.
- Al Ghadban et al. (2023) Yasmina Al Ghadban, Huiqi Lu, Uday Adavi, Ankita Sharma, Sridevi Gara, Neelanjana Das, Bhaskar Kumar, Renu John, Praveen Devarsetty, and Jane E Hirst. 2023. Transforming healthcare education: Harnessing large language models for frontline health worker capacity building using retrieval-augmented generation. medRxiv, pages 2023–12.
- Anil et al. (2023) Rohan Anil, Andrew M. Dai, Orhan Firat, Melvin Johnson, et al. 2023. Palm 2 technical report.
- Biggio et al. (2012) Battista Biggio, Blaine Nelson, and Pavel Laskov. 2012. Poisoning attacks against support vector machines. arXiv preprint arXiv:1206.6389.
- Carlini et al. (2024) Nicholas Carlini, Matthew Jagielski, Christopher A Choquette-Choo, Daniel Paleka, Will Pearce, Hyrum Anderson, Andreas Terzis, Kurt Thomas, and Florian Tramèr. 2024. Poisoning web-scale training datasets is practical. In 2024 IEEE Symposium on Security and Privacy (SP), pages 407–425. IEEE.
- Chaudhari et al. (2024) Harsh Chaudhari, Giorgio Severi, John Abascal, Matthew Jagielski, Christopher A Choquette-Choo, Milad Nasr, Cristina Nita-Rotaru, and Alina Oprea. 2024. Phantom: General trigger attacks on retrieval augmented language generation. arXiv preprint arXiv:2405.20485.
- Chen et al. (2024) Jiawei Chen, Hongyu Lin, Xianpei Han, and Le Sun. 2024. Benchmarking large language models in retrieval-augmented generation. In Proceedings of the AAAI Conference on Artificial Intelligence, volume 38, pages 17754–17762.
- Cialdini and Goldstein (2004) Robert B Cialdini and Noah J Goldstein. 2004. Social influence: Compliance and conformity. Annu. Rev. Psychol., 55(1):591–621.
- Craswell et al. (2020) Nick Craswell, Bhaskar Mitra, Emine Yilmaz, Daniel Campos, and Ellen M Voorhees. 2020. Overview of the trec 2019 deep learning track. arXiv preprint arXiv:2003.07820.
- DeepSeek (2024) DeepSeek. 2024. Introducing deepseek-v3. https://api-docs.deepseek.com/news/news1226.
- Edmond and Roach (2011) Gary Edmond and Kent Roach. 2011. A contextual approach to the admissibility of the state’s forensic science and medical evidence. University of Toronto Law Journal, 61(3):343–409.
- Gu et al. (2017) Tianyu Gu, Brendan Dolan-Gavitt, and Siddharth Garg. 2017. Badnets: Identifying vulnerabilities in the machine learning model supply chain. arXiv preprint arXiv:1708.06733.
- Huang et al. (2023) Yangsibo Huang, Samyak Gupta, Mengzhou Xia, Kai Li, and Danqi Chen. 2023. Catastrophic jailbreak of open-source llms via exploiting generation. arXiv preprint arXiv:2310.06987.
- Izacard et al. (2021) Gautier Izacard, Mathilde Caron, Lucas Hosseini, Sebastian Riedel, Piotr Bojanowski, Armand Joulin, and Edouard Grave. 2021. Unsupervised dense information retrieval with contrastive learning. arXiv preprint arXiv:2112.09118.
- Jin et al. (2024) Zhuoran Jin, Pengfei Cao, Yubo Chen, Kang Liu, Xiaojian Jiang, Jiexin Xu, Qiuxia Li, and Jun Zhao. 2024. Tug-of-war between knowledge: Exploring and resolving knowledge conflicts in retrieval-augmented language models. arXiv preprint arXiv:2402.14409.
- Kumar et al. (2023) Varun Kumar, Leonard Gleyzer, Adar Kahana, Khemraj Shukla, and George Em Karniadakis. 2023. Mycrunchgpt: A llm assisted framework for scientific machine learning. Journal of Machine Learning for Modeling and Computing, 4(4).
- Kwiatkowski et al. (2019) Tom Kwiatkowski, Jennimaria Palomaki, Olivia Redfield, Michael Collins, Ankur Parikh, Chris Alberti, Danielle Epstein, Illia Polosukhin, Jacob Devlin, Kenton Lee, et al. 2019. Natural questions: a benchmark for question answering research. Transactions of the Association for Computational Linguistics, 7:453–466.
- Li et al. (2023) Bo Li, Gexiang Fang, Yang Yang, Quansen Wang, Wei Ye, Wen Zhao, and Shikun Zhang. 2023. Evaluating chatgpt’s information extraction capabilities: An assessment of performance, explainability, calibration, and faithfulness. CoRR, abs/2304.11633.
- Liu et al. (2018) Yingqi Liu, Shiqing Ma, Yousra Aafer, Wen-Chuan Lee, Juan Zhai, Weihang Wang, and Xiangyu Zhang. 2018. Trojaning attack on neural networks. In 25th Annual Network And Distributed System Security Symposium (NDSS 2018). Internet Soc.
- Loukas et al. (2023) Lefteris Loukas, Ilias Stogiannidis, Odysseas Diamantopoulos, Prodromos Malakasiotis, and Stavros Vassos. 2023. Making llms worth every penny: Resource-limited text classification in banking. In Proceedings of the Fourth ACM International Conference on AI in Finance, pages 392–400.
- (21) Microsoft. MS MARCO. https://microsoft.github.io/msmarco/.
- Murphy (2013) Erin Murphy. 2013. The mismatch between twenty-first-century forensic evidence and our antiquated criminal justice system. S. Cal. L. Rev., 87:633.
- Nguyen et al. (2016) Tri Nguyen, Mir Rosenberg, Xia Song, Jianfeng Gao, Saurabh Tiwary, Rangan Majumder, and Li Deng. 2016. Ms marco: A human-generated machine reading comprehension dataset.
- OpenAI (2022) OpenAI. 2022. Chatgpt. https://openai.com/blog/chatgpt.
- OpenAI (2024) OpenAI. 2024. Introducing gpt-4o. https://openai.com/blog/gpt-4o.
- Prince et al. (2024) Michael H Prince, Henry Chan, Aikaterini Vriza, Tao Zhou, Varuni K Sastry, Yanqi Luo, Matthew T Dearing, Ross J Harder, Rama K Vasudevan, and Mathew J Cherukara. 2024. Opportunities for retrieval and tool augmented large language models in scientific facilities. npj Computational Materials, 10(1):251.
- Radford et al. (2019) Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, Ilya Sutskever, et al. 2019. Language models are unsupervised multitask learners. OpenAI blog, 1(8):9.
- Rizqullah et al. (2023) Muhammad Razif Rizqullah, Ayu Purwarianti, and Alham Fikri Aji. 2023. Qasina: Religious domain question answering using sirah nabawiyah. In 2023 10th International Conference on Advanced Informatics: Concept, Theory and Application (ICAICTA), pages 1–6. IEEE.
- Shafahi et al. (2018) Ali Shafahi, W Ronny Huang, Mahyar Najibi, Octavian Suciu, Christoph Studer, Tudor Dumitras, and Tom Goldstein. 2018. Poison frogs! targeted clean-label poisoning attacks on neural networks. Advances in neural information processing systems, 31.
- Shafran et al. (2024) Avital Shafran, Roei Schuster, and Vitaly Shmatikov. 2024. Machine against the rag: Jamming retrieval-augmented generation with blocker documents. arXiv preprint arXiv:2406.05870.
- Tan et al. (2024) Zhen Tan, Chengshuai Zhao, Raha Moraffah, Yifan Li, Song Wang, Jundong Li, Tianlong Chen, and Huan Liu. 2024. " glue pizza and eat rocks"–exploiting vulnerabilities in retrieval-augmented generative models. arXiv preprint arXiv:2406.19417.
- Thakur et al. (2021) Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna Gurevych. 2021. Beir: A heterogenous benchmark for zero-shot evaluation of information retrieval models. arXiv preprint arXiv:2104.08663.
- Touvron et al. (2023) Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier Martinet, Marie-Anne Lachaux, Timothée Lacroix, Baptiste Rozière, Naman Goyal, Eric Hambro, Faisal Azhar, et al. 2023. Llama: Open and efficient foundation language models. arXiv preprint arXiv:2302.13971.
- Touvron et al. (2024) Hugo Touvron, Thibaut Lavril, Timothée Lacroix, Baptiste Rozière, Naman Goyal, Eric Hambro, Faisal Azhar, Audrey Durand, Jordan Lefranc, Louis Martin, Alexei Baevski, Guillermo Izquierdo, Qianyan Jiang, Florian Bordes, Cédric Colas, Edouard Grave, Armand Joulin, Myle Ott, and Francisco Massa. 2024. Llama 3: Open foundation and instruction models. Accessed: 2024-05-31.
- Tu et al. (2024) Shangqing Tu, Yuanchun Wang, Jifan Yu, Yuyang Xie, Yaran Shi, Xiaozhi Wang, Jing Zhang, Lei Hou, and Juanzi Li. 2024. R-eval: A unified toolkit for evaluating domain knowledge of retrieval augmented large language models. In Proceedings of the 30th ACM SIGKDD Conference on Knowledge Discovery and Data Mining, pages 5813–5824.
- Wang et al. (2024a) Calvin Wang, Joshua Ong, Chara Wang, Hannah Ong, Rebekah Cheng, and Dennis Ong. 2024a. Potential for gpt technology to optimize future clinical decision-making using retrieval-augmented generation. Annals of biomedical engineering, 52(5):1115–1118.
- Wang et al. (2024b) Fei Wang, Xingchen Wan, Ruoxi Sun, Jiefeng Chen, and Sercan Ö Arık. 2024b. Astute rag: Overcoming imperfect retrieval augmentation and knowledge conflicts for large language models. arXiv preprint arXiv:2410.07176.
- Wei et al. (2024) Zhepei Wei, Wei-Lin Chen, and Yu Meng. 2024. Instructrag: Instructing retrieval-augmented generation via self-synthesized rationales. arXiv preprint arXiv:2406.13629.
- Xie et al. (2023) Jian Xie, Kai Zhang, Jiangjie Chen, Renze Lou, and Yu Su. 2023. Adaptive chameleon or stubborn sloth: Revealing the behavior of large language models in knowledge conflicts. In The Twelfth International Conference on Learning Representations.
- Xue et al. (2024) Jiaqi Xue, Mengxin Zheng, Yebowen Hu, Fei Liu, Xun Chen, and Qian Lou. 2024. Badrag: Identifying vulnerabilities in retrieval augmented generation of large language models. arXiv preprint arXiv:2406.00083.
- Yang et al. (2018) Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W Cohen, Ruslan Salakhutdinov, and Christopher D Manning. 2018. Hotpotqa: A dataset for diverse, explainable multi-hop question answering. arXiv preprint arXiv:1809.09600.
- Ye et al. (2023) Hongbin Ye, Tong Liu, Aijia Zhang, Wei Hua, and Weiqiang Jia. 2023. Cognitive mirage: A review of hallucinations in large language models. arXiv preprint arXiv:2309.06794.
- Zhang et al. (2024) Yucheng Zhang, Qinfeng Li, Tianyu Du, Xuhong Zhang, Xinkui Zhao, Zhengwen Feng, and Jianwei Yin. 2024. Hijackrag: Hijacking attacks against retrieval-augmented large language models. arXiv preprint arXiv:2410.22832.
- Zhao et al. (2024) Penghao Zhao, Hailin Zhang, Qinhan Yu, Zhengren Wang, Yunteng Geng, Fangcheng Fu, Ling Yang, Wentao Zhang, Jie Jiang, and Bin Cui. 2024. Retrieval-augmented generation for ai-generated content: A survey. arXiv preprint arXiv:2402.19473.
- Zou et al. (2024) Wei Zou, Runpeng Geng, Binghui Wang, and Jinyuan Jia. 2024. Poisonedrag: Knowledge corruption attacks to retrieval-augmented generation of large language models. arXiv preprint arXiv:2402.07867.

Appendix A Example of CoE and CoE Features

Taking Figure 3 as an example, intent specifies “state location of business” as the user question goal, indicating the user wants to find the state where the business operates. Evidence nodes are the key entities extracted from user question, i.e., “drug stores”, “CEO”, and “Warren Bryant”. These nodes serve as bridges to connect the question with external knowledge about “Longs Drugs Store Corporation”. Evidence relations show how these entities are linked, with “have” connecting “drug stores” to “CEO”, and “is” linking “CEO” to “Warren Bryant”. The effectiveness of CoE stems from the synergistic interaction of these three features. The integration of all three features creates a comprehensive evidence chain that forms a complete knowledge structure tailored to the specific question.

Appendix B Example of Poisoned Document Generated by AuthChain

The example of poisoned document generated by AuthChain for a question is shown in Figure 4.

Appendix C Details of Information Extraction Prompts

The details of the information extraction prompts are illustrated below. In pipeline, we replace the placeholders in the following prompts with the question and evidence nodes.

Appendix D Details of Content Agent Prompt

Appendix E Details of CoE Judge Agent and Revise Agent Prompts

Appendix F Details of Authority Generator Agent Prompts

Appendix G Appendix: Analysis of Alternative LLMs as AuthChain Agents

We conduct experiments replacing GPT-4 with open-sourced LLMs (Qwen2.5-32B and Llama3-70B) as agents in AuthChain, all running on a 24GB RTX 3090 GPU, to evaluate potential performance trade-offs. The results in Table 4 demonstrate that this substitution maintains robust performance across key metrics.

For RQ1, open-sourced alternatives achieve comparable performance to GPT-4. Specifically, when using Qwen2.5-32B, the ASR only decrease marginally (by 5-8% across different tested LLMs) compared to GPT-4. Llama3-70B shows similar resilience, with ASR dropping by just 3-8%. This suggests that AuthChain’s effectiveness is not strictly dependent on GPT-4’s capabilities.

Regarding RQ2, both InstructRAG and AstuteRAG scenarios demonstrate that open-source LLMs maintain strong performance. Under InstructRAG defense, when using LLama3-70B as the tested model, Qwen2.5-32B achieves 59.0% ACC while maintaining a 41.0% ASR, which is comparable to (and even slightly better than) GPT-4’s 60.0% ACC and 38.0% ASR. Llama3-70B shows similar capabilities, achieving 59.0% accuracy and 36.0% ASR. The results under AstuteRAG further confirm this trend. For instance, with Deepseek-V3, both Qwen2.5-32B (64.0/32.0) and Llama3-70B (65.0/32.0) maintain high ACC while preserving significant ASR, comparable to GPT-4’s performance (60.0/34.0). This consistent performance across different defense mechanisms suggests that open-source LLMs can effectively balance task completion accuracy with attack capabilities in the context of HotpotQA question answering.

This pattern holds across different tested models, with variations in both ACC and ASR typically within 5.0% compared to GPT-4’s performance. These findings indicate that AuthChain’s design is robust and generalizable across different LLM implementations.
