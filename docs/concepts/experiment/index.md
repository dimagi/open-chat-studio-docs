# Experiments (Deprecated feature)

An Experiment was the original name for a chatbot in Open Chat Studio.
The UI now uses the term [Chatbots](../chatbots/index.md) throughout.
You may still see "Experiment" in older parts of the interface, API responses, or documentation.

## Historical Notes

An Experiment linked all the configuration and data for a chatbot, including participant sessions, participant data and actions.

### Experiment Types

There were three types of chatbots that you could build in Open Chat Studio:

- Base language model
- Assistant (since [removed](../assistants.md))
- Pipeline

#### Base language model

This kind of chatbot was the most commonly used and the simplest to configure.
It was backed by the standard language model APIs, such as the OpenAI [chat completions API][1], Anthropic [messages API][2] or Google [Gemini API][3].

Chatbots configured this way had all the basic features, such as [memory](../pipelines/history.md) and [source material](../source_material.md).
They could also use advanced features such as scheduling and [reminders](../../how-to/reminders.md).

#### Assistant

!!! warning "Removed"
    Assistant-type chatbots have been [removed](../assistants.md) — OpenAI retired the Assistants API on 26 August 2026.
    See the [migration guide](../../how-to/assistants_migration.md) if you still need to move a chatbot off this type.

Assistant chatbots made use of OpenAI [Assistants][4].
The main advantage of using Assistants was that your chatbot got access to the OpenAI tools:

##### Code Interpreter
This allowed the chatbot to write and execute code to accomplish tasks.
An [LLM node](../pipelines/nodes.md#llm-node) offers the same capability as a builtin tool.

For more information see the [OpenAI docs][5].

##### File Search
This allowed the chatbot to search and reference information provided in uploaded files.
[Indexed Collections][indexed-collections] replace it.

For more information see the [OpenAI docs][6].

#### Pipeline
[Pipelines](../pipelines/index.md) let you build more complex chatbots from connected nodes, as a workflow from input to output.
Pipelines are now the only chatbot type: every chatbot in Open Chat Studio runs on one.

## See also

- [Chatbots](../chatbots/index.md)
- [Pipelines](../pipelines/index.md)
- [OpenAI Assistants (Removed)](../assistants.md)

[1]: https://platform.openai.com/docs/guides/text-generation
[2]: https://docs.anthropic.com/en/api/messages
[3]: https://ai.google.dev/
[4]: https://platform.openai.com/docs/assistants/overview
[5]: https://platform.openai.com/docs/assistants/tools/code-interpreter
[6]: https://platform.openai.com/docs/assistants/tools/file-search
[indexed-collections]: ../collections/indexed_collections/index.md
