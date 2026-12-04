---
title: "dbt-llm-evals"
---

dbt-llm-evals is a warehouse-native dbt package that evaluates LLM outputs inside the data warehouse with an LLM-as-a-Judge framework and drift monitoring. It auto-creates and versions baselines, sets pass/warn thresholds, and alerts on score drift using a stddev threshold over a recent lookback window, with zero external API calls.

**Type:** Tool  
**Mentioned in:** 2 notes

## Notes that mention it

- [[Source Notes/notes-on-github-paradime-io-dbt-llm-evals-the-warehouse-native-llm-evaluation-package-for-dbt|Notes on: GitHub - paradime-io/dbt-llm-evals: The warehouse-native LLM evaluation package for dbt™ - monitor AI quality without data egress]] — "dbt-llm-evals is a warehouse-native dbt package that evaluates LLM outputs inside the data warehouse with an LLM-as-a-Judge framework and drift monitoring."
- [[Evergreen Notes/thresholds-baselines-and-ownership-turn-drift-watches-into-gates|Thresholds, baselines, and ownership turn drift watches into gates]] — "What the dbt-llm-evals package adds is the actual statistical machinery"

## Relations

No verified relations yet.

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
