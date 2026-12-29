# Add a Knowledge Base

Provide content for your chatbot to use as a reference, such as FAQs or program guidelines.
This makes its answers more accurate and specific to your program.
This guide shows you how to add that content as [source material][source_material_concept] and include it in your prompt.

## Prerequisites

- A chatbot with an [LLM node](../../concepts/pipelines/nodes.md#llm-node).

## Steps

### Add your source material

!!! note
    An LLM node can use only one source material item.
    Put all the content the chatbot needs into a single item.
    Keep it short enough to fit the model's [context size](../../concepts/llm.md#max-token-limit), because the whole item is added to the prompt.

1. Select **Source Material** in the left-hand menu.
2. Click **Add new**.
3. Enter a **Topic**.
4. Enter a longer description in **A longer description of the source material**.
5. Paste your content into **Material**.
6. Click **Create**.

### Select the source material for your chatbot

1. On your chatbot's LLM node, select **Advanced** to open its settings.
2. In **Source Material Id**, select the source material you created.

### Reference the source material in your prompt

1. In the LLM node prompt, include the `{source_material}` [prompt variable][prompt_variables_concept].
2. Place it in a separate section rather than within a sentence.

Example prompt:

```text
You are a friendly chatbot. Be sure to reference the source material before answering the user's query.
Before answering, briefly cite or quote the relevant part(s) of the source material you used.

### Source material
{source_material}
```

## Expected outcome

The chatbot reads the source material when it answers, so its replies draw on your content.

To test it, ask the chatbot a question that your source material answers.
With the example prompt, the reply quotes or cites the part of the source material it used.

## See also

- [Source Material][source_material_concept]
- [Prompt Variables][prompt_variables_concept]
- [Collections](../../concepts/collections/index.md)

[source_material_concept]: ../../concepts/source_material.md
[prompt_variables_concept]: ../../concepts/prompt_variables.md
