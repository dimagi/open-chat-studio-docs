# Source Material

Source Material lets you give your chatbot specific content, information, or data to use as a reference or knowledge base.
This is particularly useful for [LLM](llm.md)-based chatbots, because it helps tailor their responses to your needs or the chatbot's theme.

To add source material to a chatbot, see [Add a knowledge base](../how-to/chatbots/add_a_knowledge_base.md).

## How to use source material

- **Add your own content.**
  For example, add health information in FAQ format, program-specific data, or other content you want your chatbot to reference.
- **Give focused context.**
  The chatbot bases its responses on the material you provide, so they are more accurate and specific to your program.
- **Keep it up to date.**
  When program materials change, such as guidelines for counselling or home visits, update your Source Material so the chatbot's answers stay correct.

## Best Practices

- **Keep it relevant.**
  Include only material that relates to the conversations your chatbot will have.
- **Organize it.**
  Structure your content clearly and concisely, with labels for different sections.
  Well-organized material is easier for the chatbot to find and use.

## Deleting source material

You can't delete a Source Material while a chatbot still references it, in either a [published version](versioning.md) or the working draft.
Attempting to delete it shows a list of every chatbot that still references it, so you know what to update first.
[Collections](./collections/index.md) are protected in the same way.

To delete it, first clear the Source Material from each referencing [node](./pipelines/nodes.md), or delete the referencing chatbots, then try again.

## See also

- [Prompt variables](./prompt_variables.md)
- [Add a knowledge base](../how-to/chatbots/add_a_knowledge_base.md)
- [Collections](./collections/index.md)
- [Versioning](versioning.md)
