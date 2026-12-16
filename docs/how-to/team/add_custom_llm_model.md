# Add a Custom LLM Model

This guide shows how to add a model that isn't pre-configured for your provider.
Once added, your chatbots can use it.

## Prerequisites

- A [configured LLM provider](../../tutorials/configure_llm_providers.md) in your team.
- The exact model name, in the format required by the provider's API (see [Model naming conventions](#model-naming-conventions)).

## Steps

1. Go to your team's **LLM and Embedding Model Service Providers** settings.
2. Click the pencil icon on the provider you want to add the model to.
3. On the **Models** tab, click **Add custom model**.
4. Enter the model **Name**, using the exact format from the provider's API.
5. Enter the **Max token limit**, which is the model's context size.
6. Optionally, enter the **Input price ($ / 1M tokens)** and **Output price ($ / 1M tokens)**.
   This form has no cached input price.
   Leave the prices blank, or add a cached input price later, to [set pricing afterwards](review_models_and_manage_pricing.md#set-or-override-pricing).
7. Click **Save**.

The new model is now available to chatbots and [pipelines](../../concepts/pipelines/index.md) that use this provider.
It appears alongside the provider's built-in models on the [Models tab](../../concepts/team/integrations/llm_providers.md#llm-models), with a **custom** badge.

## Model naming conventions

Model names must match the exact format used by the provider's API.
Copy the capitalization and punctuation exactly, including any hyphens, dots and slashes.

### OpenAI models

For OpenAI models, use the exact model name from their API documentation — for example, `gpt-4o` (not `GPT-4o` or `gpt4o`), and `gpt-5-nano-2025-08-07` (for specific snapshots).

Find current model names in [OpenAI's model documentation](https://platform.openai.com/docs/models).

### Anthropic models

For Anthropic (Claude) models, use the exact name from the "Claude API" column in their documentation — for example, `claude-sonnet-4-6`, `claude-3-5-sonnet-20241022`.

Find current model names in [Anthropic's model documentation](https://docs.anthropic.com/en/docs/about-claude/models).

### Google models

For Google (Gemini) models, use the name from the "Model Variant" column — for example, `gemini-3.5-flash-lite`.

Find current model names in [Google's Gemini model documentation](https://ai.google.dev/gemini-api/docs/models).

### OpenRouter models

An [OpenRouter](../../concepts/team/integrations/llm_providers.md) provider ships with no pre-configured models, so you must add every model you want to use.
Use the namespaced `vendor/model` name OpenRouter assigns, for example `openai/gpt-4.1-mini` or `anthropic/claude-sonnet-4.6`.
This format differs from the plain names most other providers use, so copy the name exactly as OpenRouter lists it.

Find current model names in [OpenRouter's model list](https://openrouter.ai/models).

### LiteLLM models

A [LiteLLM](../../concepts/team/integrations/llm_providers.md) provider ships with no pre-configured models, so you must add every model it should offer.
Use the exact name your proxy serves the model under, for example `gpt-4o` or `claude-sonnet-4-6`.
Check your proxy's configuration to confirm the exact names.

## See also

- [LLM Service Providers](../../concepts/team/integrations/llm_providers.md) — what LLM providers are and how models work in OCS
