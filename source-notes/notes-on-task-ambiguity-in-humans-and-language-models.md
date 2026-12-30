---
type: "source-note"
title: "Notes on: Task Ambiguity in Humans and Language Models"
raw: "task-ambiguity-in-humans-and-language-models"
url: "https://arxiv.org/abs/2212.10711"
created_at: "2026-12-30T18:01:18Z"
updated_at: "2026-12-30T18:01:18Z"
---

# Notes on: Task Ambiguity in Humans and Language Models

- Source: [[task-ambiguity-in-humans-and-language-models]]
- Link: <https://arxiv.org/abs/2212.10711>

## What it says

The paper investigates how humans and language models cope with ambiguously specified tasks. Real-world tasks are often poorly specified, and agents must infer intended behavior from context, instructions, and examples. The authors propose AmbiBench, a benchmark of six ambiguously-specified classification tasks. They evaluate humans and models along two axes: instructions with varying degrees of ambiguity and varying numbers of labeled examples. They find that model scaling to 175B parameters plus training with human feedback together let models approach or exceed human accuracy, but neither ingredient alone suffices. They show a third route: fine-tuning models without large-scale human-feedback training on a small number of ambiguous in-context examples dramatically improves their accuracy.

## Claims drawn from this source

- **Real tasks are often underspecified.** Unlike benchmarks, real-world tasks are often poorly specified, so agents must deduce the user's intended behavior from context, instructions, and examples.
- **AmbiBench exists to measure intended-task identification.** The authors propose AmbiBench, a benchmark of six ambiguously-specified classification tasks, evaluated by how well humans and models identify the intended task.
- **Ambiguity is varied along two axes.** Evaluation varies 1) instructions with varying degrees of ambiguity and 2) different numbers of labeled examples.
- **Scaling plus human feedback together work.** The combination of model scaling (to 175B parameters) and training with human feedback data enables models to approach or exceed the accuracy of human participants across tasks.
- **Neither scaling nor human feedback alone suffices.** Either one alone is not sufficient for models to match humans.
- **Small in-context ambiguous examples help.** Fine-tuning models trained without large-scale human feedback training on a small number of ambiguous in-context examples dramatically improves their accuracy.
