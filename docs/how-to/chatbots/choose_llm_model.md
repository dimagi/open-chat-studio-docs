---
title: Choose an LLM Model
---

# Choose an LLM Model

Open Chat Studio supports a range of [large language models (LLMs)](../../concepts/llm.md) from providers such as OpenAI, Anthropic, Google, and others.
Each model has different strengths.
The model affects the quality, speed and cost of your chatbot's replies.
This guide helps you pick the right one without needing a deep technical background.

## Prerequisites

- Credentials for at least one [LLM provider](../../concepts/team/integrations/llm_providers.md) are configured for your team.
  See [Configure LLM providers](../../tutorials/configure_llm_providers.md).
- An [LLM node](../../concepts/pipelines/nodes.md#llm-node) in your pipeline.
  See [Configure an LLM Node](../../tutorials/configure_llm_node.md).

## Steps

1. Choose a model type.
   Use the table in [Match your use case](#match-your-use-case) to pick between general-purpose and reasoning models.
   If you are unsure, start with a general-purpose model and the default settings.
2. Choose a provider.
   See [Provider choice](#provider-choice) to compare providers and models.
3. Select the model in the LLM node settings.
   See [Choose a model](../../tutorials/configure_llm_node.md#step-2-choose-a-model) in the LLM node tutorial.

## Expected outcome

The LLM node uses the model you selected.
You can change it later without rebuilding the chatbot.
To fine-tune the model's settings, see [Adjust LLM Node Model Parameters](adjust_llm_node_model_parameters.md).

## Two model types

All models in Open Chat Studio fall into one of two categories.

**General-purpose models** are designed for everyday conversation.
They respond quickly and handle a wide range of topics.
You shape their answers with a [*temperature*](../../concepts/llm.md#model-parameters-temperature-and-effort) setting.

**Reasoning models** are designed for tasks that require careful, step-by-step thinking — such as analysis, coding assistance, or complex decision-making.
Before producing a final answer, these models work through the problem internally.
You control how much thinking they do with an [*effort*](../../concepts/llm.md#model-parameters-temperature-and-effort) setting.

## Match your use case

Use this table as a starting point when choosing a model type.

| Your chatbot does…                                       | Model type to consider    |
|----------------------------------------------------------|---------------------------|
| Answer general questions and have conversations          | General-purpose           |
| Provide friendly support or onboarding                   | General-purpose           |
| Classify or route incoming messages                      | General-purpose           |
| Summarize documents or rewrite content                   | General-purpose           |
| Analyze data, reason through a problem, or write code    | Reasoning                 |
| Handle multi-step workflows requiring careful logic      | Reasoning                 |
| Produce highly accurate factual answers                  | Reasoning (with effort raised) |

## Provider choice

The model you choose determines which AI provider is used.
For the full list of supported providers, see [LLM Providers](../../concepts/team/integrations/llm_providers.md).

If the model you want is not listed, check that your team has configured its provider.
See [Configure LLM providers](../../tutorials/configure_llm_providers.md).

Different providers may offer the same underlying model type but with different pricing, speed, and availability.
To compare prices and [context sizes](../../concepts/llm.md#max-token-limit), see [Review Models and Manage Pricing](../team/review_models_and_manage_pricing.md).
If your preferred model is unavailable or too slow, try the equivalent model from another provider.

## See also

- [Adjust LLM Node Model Parameters](adjust_llm_node_model_parameters.md) — fine-tune the settings of the model you chose
- [Configure an LLM Node](../../tutorials/configure_llm_node.md) — set up an LLM node if you haven't yet
- [LLM Providers](../../concepts/team/integrations/llm_providers.md) — understand how providers are configured in your team
- [Large Language Models](../../concepts/llm.md) — a conceptual overview of how LLMs work
