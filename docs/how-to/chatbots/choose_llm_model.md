---
title: Choose an LLM Model
---

# Choose an LLM Model

Open Chat Studio supports a range of [large language models (LLMs)](../../concepts/llm.md) from providers such as OpenAI, Anthropic, Google, and others.
Each model has different strengths.
The model affects the quality, speed and cost of your chatbot's replies.
This guide helps you pick the right one without needing a deep technical background.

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

If you are unsure, start with a general-purpose model and the default settings.
You can always switch later — your chatbot configuration is easy to update.

## Provider choice

The model you choose determines which AI provider is used.
For the full list of supported providers, see [LLM Providers](../../concepts/team/integrations/llm_providers.md).

Your team must have credentials configured for a provider before you can use its models.
If the model you want is not listed, check with your team administrator or see the guide for [configuring LLM providers](../../tutorials/configure_llm_providers.md).

Different providers may offer the same underlying model type but with different pricing, speed, and availability.
To compare prices and [context sizes](../../concepts/llm.md#max-token-limit), see [Review Models and Manage Pricing](../team/review_models_and_manage_pricing.md).
If your preferred model is unavailable or too slow, try the equivalent model from another provider.

## Next steps

- [Adjust LLM Node Model Parameters](adjust_llm_node_model_parameters.md) — once you have chosen a model, learn how to fine-tune its settings

## See also

- [Configure an LLM Node](../../tutorials/configure_llm_node.md) — if you haven't set up an LLM node yet, start with this tutorial
- [LLM Providers](../../concepts/team/integrations/llm_providers.md) — understand how providers are configured in your team
- [Large Language Models](../../concepts/llm.md) — a conceptual overview of how LLMs work
