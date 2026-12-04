---
title: "GitHub - paradime-io/dbt-llm-evals: The warehouse-native LLM evaluation package for dbt™ - monitor AI quality without data egress"
type: "raw-source"
url: "https://github.com/paradime-io/dbt-llm-evals"
author: "GitHub (no individual author named)"
publication: "GitHub"
published: "2026-01-19"
archived: "2026-12-04T16:02:03Z"
created: "2026-12-04T16:02:03Z"
date: "2026-12-04"
---

> [!quote] Original source
> **Author(s):** GitHub (no individual author named)  
> **Title:** GitHub - paradime-io/dbt-llm-evals: The warehouse-native LLM evaluation package for dbt™ - monitor AI quality without data egress  
> **Published in:** GitHub  
> **Date:** 2026-01-19  
> **Original:** <https://github.com/paradime-io/dbt-llm-evals>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-github-paradime-io-dbt-llm-evals-the-warehouse-native-llm-evaluation-package-for-dbt|Source note]]
Themes: [[Evals and agent quality]]
Why it was archived: How teams pick statistical drift thresholds for behavioral anchor tracking (question 0)

## Archived text

Quick Start Guide » | Package Overview » | Architecture Docs » | Project Structure » | Join the Discussion »

A complete dbt™ package for evaluating LLM outputs directly within your data warehouse using warehouse-native AI functions. No external API calls, no data egress - everything runs inside your existing data infrastructure.

LLM evaluations (or "evals") are systematic methods for measuring the quality, accuracy, and performance of Large Language Model outputs. When deploying AI models in production, you need to continuously monitor whether your model is producing high-quality results that meet your business requirements.

- Quality Assurance: Ensure AI-generated content meets your standards
- Performance Monitoring: Track model performance over time
- Drift Detection: Identify when model outputs change unexpectedly
- Business Confidence: Provide measurable metrics for AI system reliability

This package uses the "LLM-as-a-Judge" approach, where another LLM evaluates the quality of your AI model's outputs. Instead of expensive human evaluation, a judge model:

- Receives your original prompt, input data, and AI-generated output
- Compares against baseline examples of good outputs
- Evaluates across multiple criteria (accuracy, relevance, tone, etc.)
- Scores each output on a 1-10 scale with detailed reasoning
- Provides actionable feedback for improving your AI system

This approach is cost-effective, scalable, and runs entirely within your data warehouse using native AI functions.

dbt_llm_evals allows teams to automatically evaluate AI/LLM-generated content in their dbt™ projects using a judge-based evaluation framework that runs entirely inside the data warehouse. No external API calls required!

- ✅ Warehouse-Native: Uses Snowflake Cortex, BigQuery Vertex AI, or Databricks AI Functions
- ✅ Zero External Dependencies: All evaluations run inside your warehouse
- ✅ Automatic Capture: Transparent post-hook integration with your AI models
- ✅ Prompt Capture & Evaluation: Captures prompts alongside inputs/outputs for comprehensive evaluation
- ✅ Automatic Baseline Detection: No manual toggling - baselines created automatically
- ✅ Baseline Versioning: Track multiple baseline versions (v1.0, v2.0, etc.)
- ✅ Multiple Criteria: Evaluate accuracy, relevance, tone, completeness, and more
- ✅ Configurable: Flexible sampling, thresholds, and judge models

flowchart LR

    A[1. Run AI Modeldbt run --select your_model] --> B[2. Post-Hook CapturesInput + Output + Prompt]

    B --> C[3. Run Evaluationsdbt run --select tag:llm_evals]

    C --> D[4. Judge AnalyzesAgainst Baselines]

    D --> E[5. Store Scores& Generate Reports]

    style A fill:#1565c0,stroke:#0d47a1,color:#ffffff

    style B fill:#e65100,stroke:#bf360c,color:#ffffff

    style C fill:#f9a825,stroke:#f57f17,color:#000000

    style D fill:#c62828,stroke:#b71c1c,color:#ffffff

    style E fill:#2e7d32,stroke:#1b5e20,color:#ffffff

    Add to your packages.yml:

packages:

  - package: paradime-io/dbt_llm_evals

    version: 1.0.1

Or install from git for development versions:

packages:

  - git: "https://github.com/paradime-io/dbt-llm-evals.git"

    revision: main

Then run:

dbt deps

Run the setup model once to create the necessary tables:

dbt run --select llm_evals__setup

By default, this installs into your target schema. To use a custom schema, set the llm_evals_schema variable in your dbt_project.yml first.

Configure required variables in your dbt_project.yml:

vars:

  # Judge model (warehouse-specific)

  llm_evals_judge_model: 'llama3-70b'  # Snowflake

  # llm_evals_judge_model: 'gemini-pro'  # BigQuery

  # llm_evals_judge_model: 'llama-2-70b-chat'  # Databricks
  
  # Evaluation criteria

  llm_evals_criteria: '["accuracy", "relevance", "tone", "completeness"]'
  
  # Optional: customize other settings

  llm_evals_sampling_rate: 0.1  # 10% of outputs

  llm_evals_pass_threshold: 7  # Score >= 7 is pass

Add the llm_evals meta configuration to any model that uses AI functions:

# models/ai_examples/_customer_support_responses.yml

version: 2

models:

  - name: customer_support_responses

    config:

      materialized: table

      post_hook: "{{ dbt_llm_evals.capture_and_evaluate() }}"

      meta:

        llm_evals:

          enabled: true

          baseline_version: 'v1.0'  # Optional: specify version

          input_columns:

            - customer_question
            - customer_context
            - ticket_category

          output_column: 'ai_response'

          prompt: >-

            You are a helpful customer support agent. 

            Respond to this customer question professionally and helpfully.

            Customer Context: {customer_context}

            Category: {ticket_category}

            Question: {customer_question}

            Response:

          sampling_rate: 0.2  # Evaluate 20% of responses-- models/ai_examples/customer_support_responses.sql

{{ config(

    materialized='table'

) }}

WITH support_tickets AS (

    select

        ticket_id,

        customer_name,

        customer_question,

        ticket_category,

        customer_tier,
        
        concat(

            'Customer: ', customer_name,

            ', Tier: ', customer_tier

        ) as customer_context
        
    from {{ ref('support_tickets_seed') }}

    where status = 'pending_ai_response'

)

select

    ticket_id,

    customer_question,

    customer_context,

    ticket_category,
    
    -- Call warehouse AI function

    AI_COMPLETE(

        '{{ var("llm_evals_judge_model") }}',

        concat(

            'You are a helpful customer support agent. ',

            'Respond to this customer question professionally and helpfully.',

            'Customer Context: ', customer_context,

            'Category: ', ticket_category,

            'Question: ', customer_question,

            'Response:'

        )

    ) as ai_response,
    
    current_timestamp() as generated_at
    
from support_ticketsdbt run --select customer_support_responses

The package will automatically:

- Create baseline (v1.0) on first run if none exists
- Capture inputs, outputs, and prompts from your AI model into raw storage tables

Process the captured data through the evaluation engine:

dbt run --select tag:llm_evals

This will:

- Generate judge prompts with full context (original prompt + inputs + outputs + baseline examples)
- Evaluate using the warehouse's AI (no external calls)
- Store scores and reasoning for monitoring

-- Check evaluation scores

select * from llm_evals.llm_evals__performance_summary

order by eval_date desc;

-- Find low-scoring outputs

select 

    c.input_data,

    c.output_data,

    e.criterion,

    e.score,

    e.reasoning

from llm_evals.llm_evals__captures c

join llm_evals.llm_evals__judge_evaluations e 

    on c.capture_id = e.capture_id

where e.score &lt; 5

order by e.score asc;

-- Monitor drift

select * from llm_evals.llm_evals__drift_detection

where drift_status in ('WARNING', 'ALERT');

Configure in your dbt_project.yml:

vars:

  # Storage

  # llm_evals_schema: 'llm_evals'  # Optional: Default is target.schema

  # Judge model (warehouse-specific)

  llm_evals_judge_model: 'llama3-70b'  # Snowflake

  # llm_evals_judge_model: 'gemini-pro'  # BigQuery

  # llm_evals_judge_model: 'llama-2-70b-chat'  # Databricks
  
  # Evaluation criteria

  llm_evals_criteria: '["accuracy", "relevance", "tone", "completeness"]'
  
  # Sampling rate (0.0 - 1.0)

  llm_evals_sampling_rate: 0.1  # 10% of outputs
  
  # Score thresholds

  llm_evals_pass_threshold: 7  # Score >= 7 is pass

  llm_evals_warn_threshold: 5  # Score 5-6 is warning
  
  # Drift detection

  llm_evals_drift_stddev_threshold: 2

  llm_evals_drift_lookback_days: 7

Override at the model level:

# models/critical/_critical_ai_model.yml

version: 2

models:

  - name: critical_ai_model

    config:

      materialized: table

      post_hook: "{{ dbt_llm_evals.capture_and_evaluate() }}"

      meta:

        llm_evals:

          enabled: true

          sampling_rate: 1.0  # Evaluate 100% for critical models

          input_columns:

            - user_input
            - context

          output_column: 'ai_response'

          prompt: >-

            You are a helpful assistant. Respond to the user's question based on the provided context.

            Context: {context}

            User Question: {user_input}

            Guidelines:

            - Be accurate and helpful
            - Use only information from the context
            - If unsure, say so clearly

            Response:

Built-in criteria:

The package automatically handles baselines without any manual toggling:

When you first run your model with llm_evals enabled:

+meta:

  llm_evals:

    enabled: true

    baseline_version: 'v1.0'  # Optional: defaults to 'v1.0'

    input_columns:

      - input_col

    output_column: 'output_col'dbt run --select your_model

The package detects no baseline exists and automatically:

- Creates baseline with 100 sample outputs (configurable)
- Captures current run data for future comparison
- Logs: No baseline found for version 'v1.0'. Creating baseline with 100 samples...

All future runs automatically:

- Skip baseline creation (v1.0 already exists)
- Capture new outputs based on sampling rate
- Evaluate against baseline using judge criteria
- Log: ✓ Captured X inputs and outputs for evaluation

Create new baseline versions when your model changes significantly:

+meta:

  llm_evals:

    enabled: true

    baseline_version: 'v2.0'  # New version

Or force refresh existing version:

+meta:

  llm_evals:

    enabled: true

    force_rebaseline: true     # Force new baseline

    baseline_version: 'v2.0'   # Update version

The system automatically:

- Deactivates old baselines (v1.0 becomes is_active: false)
- Creates new baseline (v2.0 becomes is_active: true)
- Maintains full version history for auditing

vars:

  llm_evals_judge_model: 'llama3-70b'  # or 'mistral-large', 'mixtral-8x7b'

Available models: https://docs.snowflake.com/en/user-guide/snowflake-cortex/llm-functions

vars:

  gcp_project_id: 'my-project'

  gcp_location: 'us-central1'

  llm_evals_dataset: 'llm_models'

  llm_evals_judge_model: 'gemini-pro'

  ai_connection_id: 'projects/my-project/locations/us-central1/connections/my-vertex-connection'

  ai_endpoint: 'gemini-2.5-flash'

BigQuery Setup Requirements:

- Vertex AI models registered in BigQuery
- Remote connection to Vertex AI configured
- Uses AI.GENERATE() function for evaluations

Available models: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models

vars:

  llm_evals_judge_model: 'llama-2-70b-chat'

Available models: https://docs.databricks.com/en/large-language-models/ai-functions.html

- llm_evals__setup: One-time setup model that creates raw storage tables
- llm_evals__captures: Processed captures from raw_captures
- llm_evals__baselines: Processed baselines from raw_baselines
- llm_evals__registry: Registry of models being evaluated
- raw_captures: Raw captured inputs/outputs/prompts from AI models
- raw_baselines: Raw baseline samples for comparison
- llm_evals__judge_evaluations: Raw judge evaluations
- llm_evals__eval_scores: Parsed evaluation scores
- llm_evals__performance_summary: Daily performance metrics
- llm_evals__drift_detection: Drift alerts and warnings
- llm_evals__alerts: Models requiring attention
- capture_and_evaluate(): Post-hook for automatic evaluation
- create_baseline(): Create baseline snapshot
- build_judge_prompt(): Build evaluation prompts
- llm_evals__ai_complete(): Call warehouse AI (dispatched)
- llm_evals__parse_json_response(): Parse judge responses (dispatched)
- Check llm_evals.enabled: true in meta config
- Verify post-hook is configured
- Check sampling rate isn't too low
- Run dbt™ run --select llm_evals__setup first
- Ensure judge model returns valid JSON
- Check llm_evals__parse_json_response for your warehouse
- Review judge responses in llm_evals__judge_evaluations
- Lower sampling rate: sampling_rate: 0.01 (1%)
- Reduce batch size: llm_evals_batch_size: 100
- Use smaller judge models

The package includes comprehensive Python tests for validation:

# Install testing dependencies

poetry install

# Run validation tests

poetry run pytest

# Run dbt compilation checks

dbt compile --select tag:llm_evals

dbt parse

- Project structure validation: Ensures required files and macros exist
- SQL compilation tests: Validates all SQL compiles correctly
- Example project validation: Checks example configurations are valid
- dbt parsing tests: Ensures project parses without errors

Contributions welcome! See CONTRIBUTING.md for detailed guidelines.

Before submitting:

- Run the test suite: poetry run pytest
- Ensure dbt models compile: dbt compile --select tag:llm_evals
- Update documentation as needed

Apache 2.0 License - see LICENSE file

- GitHub Issues: Report bugs or request features
- Documentation: See the complete docs in this repository
- Architecture: ARCHITECTURE.md for system diagrams

Built with 💜 for the dbt™ community.

Contributing to the future of reliable AI in data workflows.

*dbt® and dbt Core® are federally registered trademarks of dbt Labs, Inc. in the United States and various jurisdictions around the world. Paradime is not a partner of dbt Labs. All rights therein are reserved to dbt Labs. Paradime is not a product or service of or endorsed by dbt Labs, Inc.
