# Prompt Variables

Prompt variables insert data into your chatbot's [prompt](llm.md#prompt), so its responses can use information about the [participant](./participant_data.md) and your content.
You write a variable in curly braces, and OCS replaces it with its current value when the chatbot responds:

```text
{variable}
```

OCS supports these variables:

- `{participant_data}` - Information stored about this participant, chatbot and channel.
  See [participant data](./participant_data.md).
- `{current_datetime}` - The date and time when the response is generated.
- `{collection_index_summaries}` - The name and summary of each [indexed collection](./collections/indexed_collections/index.md) linked to your chatbot.
- `{source_material}` - The [source material](../how-to/add_a_knowledge_base.md) linked to your chatbot.
- `{participant_data}` - Information specific to this participant, chatbot and channel.
  See [participant data][participant_data] for details.
- `{current_datetime}` - This refers to the date and time at which the response is generated.
- `{media}` - (pipelines only) This refers to the linked [media collection](./collections/media_collections.md).
- `{collection_index_summaries}` - This refers to the [indexed collections](./collections/indexed_collections/index.md).
- `{session_state}` - (pipelines only) Access to the pipeline session state.
  See [Session State](pipelines/state.md#session-state)
- `{temp_state}` - (pipelines only) Access to the pipeline temporary state.
  See [Temporary State](pipelines/state.md#temporary-state).
- `{session_state}` - (pipelines only) Access to the pipeline session state.
  See [Session State](pipelines/state.md#session-state)

!!! info "Localizing injected datetime"

    The injected datetime is localized to the participant's timezone if it exists in their participant data.
    When a participant uses the web UI, their browser's timezone is automatically saved to their participant data.

!!! tip "Lower cost with prompt caching"

    Some [LLM providers](team/llm_providers.md), like OpenAI, use a technique called [prompt caching][prompt_caching] to reduce latency and costs.
    This happens automatically.
    However, caching is only effective for static data, which is data that does not change.
    To benefit from caching, place prompt variables near the end of your prompt whenever possible.

[participant_data]: ../concepts/participant_data.md
[prompt_caching]: https://platform.openai.com/docs/guides/prompt-caching

## Nested data access

The following prompt variables allow referencing specific parts of the data:

* `{participant_data}`
* `{temp_state}`
* `{session_state}`

Subsets of the data can be accessed using dot notation, which separates each level of nesting with a period.
For example, if you have a participant data object that looks like this:

```json
{
  "name": "John Doe",
  "address": {
    "street": "123 Main St"
  },
  "tasks": [
    {
      "name": "Fix the roof"
    }
  ]
}
```

You can access specific parts of the data using the following prompt variables:

```text
{participant_data.name}
{participant_data.address.street}
{participant_data.tasks[0].name}  # lists are zero-indexed
```

## Accessing Remote Context

When using API integrations that pass context with messages, you can access this contextual information in your prompts using the session state variable:

```text
{session_state.remote_context}
```

For example, if an API client sends a message with context like this:

```json
{
  "page_url": "https://example.com/products/widget-x",
  "product_id": "widget-x",
  "category": "gadgets",
  "user_segment": "premium"
}
```

You can access specific values in your prompts:

```text
Current page: {session_state.remote_context.page_url}
Product ID: {session_state.remote_context.product_id}
User segment: {session_state.remote_context.user_segment}
```

!!! note "Remote Context Availability"

    The `remote_context` key in session state is only populated when explicitly provided via the API when sending messages.
    If no context is passed, this key is not present in the session state.
    See the [Chat API documentation](../api/v1/chat.txt) for details on passing context with messages.

## See also

- [Prompt Variables Reference](../tech-hub/prompt_variables.md)
- [Participant Data](participant_data.md)
- [Node Types](pipelines/nodes.md#llm-node)
