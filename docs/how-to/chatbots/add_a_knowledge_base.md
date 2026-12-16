# Add a Knowledge Base

Provide content for your chatbot to use as a reference, such as FAQs or program guidelines.
This makes its answers more accurate and specific to your program.
This guide shows you how to add that content as [source material][source_material_concept] and include it in your prompt.

## Add your source material

1. Select **Source Material** in the left-hand menu.
2. Click **Add new**.

## Select the source material for your chatbot

1. On your chatbot's LLM node, select **Advanced** to open its settings.
2. In **Source Material Id**, select the source material you created.

## Reference the source material in your prompt

1. In the [LLM node](../../concepts/pipelines/nodes.md#llm-node) prompt, include the `{source_material}` [prompt variable][prompt_variables_concept].
2. Place it in a separate section rather than within a sentence.

Example prompt:

```text
You are a friendly chatbot. Be sure to reference the source material before answering the user's query:

### Source material
{source_material}
```

## See also
- [Source Material][source_material_concept]
- [Prompt Variables][prompt_variables_concept]
- [Collections](../../concepts/collections/index.md)

[source_material_concept]: ../../concepts/source_material.md
[prompt_variables_concept]: ../../concepts/prompt_variables.md
