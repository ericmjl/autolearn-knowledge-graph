---
title: "Retrieval-Augmented Generation with Conflicting Evidence"
type: "raw-source"
url: "https://www.alphaxiv.org/abs/2504.13079"
author: "Han Wang, Archiki Prasad, Elias Stengel-Eskin, Mohit Bansal"
publication: "Alphaxiv"
published: "2025-08-12"
archived: "2026-11-29T08:00:59Z"
created: "2026-11-29T08:00:59Z"
date: "2026-11-29"
---

> [!quote] Original source
> **Author(s):** Han Wang, Archiki Prasad, Elias Stengel-Eskin, Mohit Bansal  
> **Title:** Retrieval-Augmented Generation with Conflicting Evidence  
> **Published in:** Alphaxiv  
> **Date:** 2025-08-12  
> **Original:** <https://www.alphaxiv.org/abs/2504.13079>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-retrieval-augmented-generation-with-conflicting-evidence|Source note]]
Themes: [[Retrieval and agentic data science]]
Why it was archived: How agents detect conflicting or outdated retrieved sources in RAG

## Archived text

Submitted 12 Aug 2025

Retrieval-Augmented Generation with Conflicting Evidence

Abstract

Large language model (LLM) agents are increasingly employing retrieval-augmented generation (RAG) to improve the factuality of their responses. However, in practice, these systems often need to handle ambiguous user queries and potentially conflicting information from multiple sources while also suppressing inaccurate information from noisy or irrelevant documents. Prior work has generally studied and addressed these challenges in isolation, considering only one aspect at a time, such as handling ambiguity or robustness to noise and misinformation. We instead consider multiple factors simultaneously, proposing (i) RAMDocs (Retrieval with Ambiguity and Misinformation in Documents), a new dataset that simulates complex and realistic scenarios for conflicting evidence for a user query, including ambiguity, misinformation, and noise; and (ii) MADAM-RAG, a multi-agent approach in which LLM agents debate over the merits of an answer over multiple rounds, allowing an aggregator to collate responses corresponding to disambiguated entities while discarding misinformation and noise, thereby handling diverse sources of conflict jointly. We demonstrate the effectiveness of MADAM-RAG using both closed and open-source models on AmbigDocs -- which requires presenting all valid answers for ambiguous queries -- improving over strong RAG baselines by up to 11.40% and on FaithEval -- which requires suppressing misinformation -- where we improve by up to 15.80% (absolute) with Llama3.3-70B-Instruct. Furthermore, we find that RAMDocs poses a challenge for existing RAG baselines (Llama3.3-70B-Instruct only obtains 32.60 exact match score). While MADAM-RAG begins to address these conflicting factors, our analysis indicates that a substantial gap remains especially when increasing the level of imbalance in supporting evidence and misinformation.

AI Overview

Introduction

Retrieval-Augmented Generation (RAG) systems have become essential for enhancing large language models by providing access to external knowledge, addressing critical issues like hallucination and outdated information. However, as these systems increasingly rely on noisy, contradictory web sources, they encounter a fundamental challenge: how to handle conflicting evidence that may represent legitimate ambiguity, factual misinformation, or irrelevant noise. This paper introduces a unified approach to address these interconnected challenges through a novel dataset and multi-agent framework.

Figure 1: Overview of RAMDocs dataset and MADAM-RAG system. The dataset contains documents with ambiguous answers (multiple valid responses), misinformation, and noise. MADAM-RAG uses independent agents for each document that engage in multi-round debate through an aggregator module.

The Problem with Current RAG Systems

Existing RAG systems typically treat information conflicts in isolation, focusing on either filtering out incorrect information or handling ambiguous queries with multiple valid answers. This approach fails to address real-world scenarios where these challenges occur simultaneously. Current methods often exhibit frequency bias (favoring answers that appear more often) and struggle to distinguish between legitimate ambiguity requiring multiple answers and factual errors requiring suppression.

The research identifies three key types of conflicts that RAG systems must handle:

- Ambiguity: Queries with multiple legitimate answers (e.g., "Michael Jordan" referring to both a basketball player and a professor)
- Misinformation: Factually incorrect information that should be filtered out
- Noise: Irrelevant or low-quality content that adds no value

RAMDocs: A Comprehensive Benchmark Dataset

The authors introduce RAMDocs (Retrieval with Ambiguity and Misinformation in Documents), a novel dataset that unifies these three types of conflicts within individual queries. Built upon the foundation of AmbigDocs, RAMDocs contains:

- 500 ambiguous queries with 1-3 correct answers each
- Variable document support for different valid answers (1-3 documents per answer), simulating real-world imbalances
- Misinformation documents (0-2 per query) containing subtle factual errors
- Noise documents (0-2 per query) with irrelevant or low-quality content
- Average of 5.53 documents per query (3.84 supporting valid answers, 1.70 containing misinformation or noise)

This design creates scenarios where models must simultaneously identify multiple valid answers while filtering out incorrect and irrelevant information, providing a significantly more challenging evaluation environment than existing benchmarks.

MADAM-RAG: Multi-Agent Debate Architecture

To address the complex challenges posed by RAMDocs, the authors propose MADAM-RAG (Multi-agent Debate for Ambiguity and Misinformation in RAG), a structured framework with three core components:

Independent Agent Processing

For each retrieved document \(d_i\), an independent LLM agent \(L_i\) generates an initial response \(r_i\) based solely on the query \(q\) and its assigned document. This isolation prevents issues like:

- Long context window degradation
- Frequency bias toward more commonly mentioned answers
- Position bias from document ordering

Aggregator Module

The aggregator \(A\) collects all agent responses \(R^{(t)} = \{r_i^{(t)}\}\), shuffles them to mitigate position bias, and synthesizes a coherent answer \(y^{(t)}\) with explanation \(e^{(t)}\). Crucially, the aggregator distinguishes between conflict types:

- For ambiguous queries, it presents multiple valid answers
- For misinformation, it flags and disregards unreliable information

Multi-Round Debate Process

The system facilitates iterative debate over multiple rounds:

where agents can revise their positions based on the collective discussion from previous rounds. This process continues until convergence or a maximum number of rounds is reached.

Figure 2: Detailed workflow of MADAM-RAG showing how independent agents process documents and engage in multi-round debate through the aggregator module.

Experimental Results and Performance Analysis

The authors evaluated MADAM-RAG using three large language models (Llama3.3-70B-Instruct, Qwen2.5-72B-Instruct, and GPT-4o-mini) across multiple datasets, comparing against strong baselines including Self-RAG, Speculative RAG, and Astute RAG.

Superior Performance Across Tasks

MADAM-RAG consistently outperformed all baselines across evaluation datasets:

- AmbigDocs: Up to 11.40% absolute accuracy improvement over Astute RAG
- FaithEval: 15.80% improvement over concatenated-prompt baseline with Llama3.3-70B
- RAMDocs: Maintained superiority despite the dataset's increased difficulty

Figure 3: Ablation study results showing the contribution of the aggregator module across different rounds. The aggregator consistently improves performance metrics across both FaithEval and RAMDocs datasets.

Robustness to Information Imbalances

The framework demonstrated remarkable resilience to imbalanced evidence support. While traditional baselines showed up to 8% performance degradation as document support imbalance increased, MADAM-RAG maintained stable performance with only 3.33% average variance across different imbalance levels.

Figure 4: Performance analysis showing (a) MADAM-RAG's robustness to varying document support levels and (b) superior resilience to increasing misinformation compared to baseline methods.

Challenging Nature of RAMDocs

The RAMDocs dataset proved significantly more challenging than existing benchmarks, with even MADAM-RAG achieving only 34.40% exact match accuracy with Llama3.3-70B-Instruct, compared to 57.70% on FaithEval. This difficulty validates RAMDocs as a rigorous benchmark that exposes current limitations in RAG systems.

Key Contributions and Technical Innovations

The research makes several significant technical contributions:

Unified Conflict Resolution Framework

Unlike previous approaches that handle ambiguity, misinformation, and noise separately, MADAM-RAG provides a unified solution that can simultaneously:

- Recognize legitimate ambiguity requiring multiple valid answers
- Filter factually incorrect information
- Discard irrelevant content

Independent Agent Architecture

The design of independent agents for each document prevents common RAG pitfalls:

where each agent \(L_i\) processes document \(d_i\) independently, reducing frequency and position biases inherent in concatenated approaches.

Adaptive Aggregation Strategy

The aggregator module employs sophisticated logic to determine appropriate response strategies based on conflict types, moving beyond simple majority voting or filtering approaches used in previous systems.

Figure 5: Comprehensive statistics of the RAMDocs dataset showing distribution of document counts, correct answers, wrong documents, and noise across examples.

Limitations and Future Directions

Despite its effectiveness, MADAM-RAG faces several limitations:

- Computational Overhead: The multi-agent architecture requires more computational resources than single-agent approaches
- Scalability Concerns: Performance with very large numbers of retrieved documents remains unexplored
- Domain Specificity: The framework was primarily evaluated on factual queries; performance on specialized domains requires further investigation

Future research directions include:

- Optimizing the trade-off between computational cost and performance
- Exploring hierarchical agent architectures for better scalability
- Investigating domain-specific adaptations of the framework

Implications for Real-World Applications

The research has significant implications for practical RAG systems deployed in real-world applications. By improving robustness to conflicting evidence, MADAM-RAG could enhance:

- AI-powered search engines by providing more reliable and comprehensive answers
- Automated research assistants by better handling contradictory sources
- Fact-checking systems by distinguishing between legitimate ambiguity and misinformation

The framework's ability to present multiple valid answers when appropriate, while filtering misinformation, represents a crucial step toward more trustworthy AI systems that can navigate the complexities of real-world information landscapes.

Conclusion

This work addresses a critical gap in current RAG systems by providing both a challenging benchmark dataset and an effective solution for handling complex, intertwined information conflicts. RAMDocs establishes a new standard for evaluating RAG robustness, while MADAM-RAG demonstrates that multi-agent debate frameworks can significantly improve performance in realistic scenarios involving ambiguity, misinformation, and noise. The research opens new avenues for developing more sophisticated and reliable information retrieval and synthesis systems, pushing the field closer to human-level critical thinking capabilities in information processing.

Audio

Audio summary

Generate an ~8 minute deep dive into this paper's concept and methodology.
