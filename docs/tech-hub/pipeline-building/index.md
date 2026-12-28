# Pipeline Building

This section is the technical reference for building [pipelines](../../concepts/pipelines/index.md): prompt variables, node settings, tools and Python code.
For what pipelines and nodes are, see [Pipelines](../../concepts/pipelines/index.md).
For worked examples, see the [Workflow Cookbook](../../how-to/chatbots/workflow_cookbook.md).

## Prompts and variables

- **[Prompt Variables Reference](../prompt_variables.md)** — Read single values from prompt variables and use remote context sent from your website or app.
- **[LLM Router Custom Prompts](../llm_router_custom_prompt.md)** — Write the whole routing prompt of an LLM Router in Custom (Advanced) mode.

## Nodes and tools

- **[Render a Template and Send an Email Nodes](../template_and_email_nodes.md)** — Jinja2 variable reference and recipient field syntax for these two nodes.
- **[Tools Reference](../tools.md)** — Arguments for every built-in tool and the LLM provider tools OCS supports.
- **[Ending Sessions from a Chatbot](ending_sessions.md)** — The ways a chatbot can end a chat session programmatically.

## Python code

- **[Python Node](../python_node.md)** — The `main` function and the utility functions available in Python node code.
- **[Python Node State and Attachments](python_node_state_and_attachments.md)** — Read and write pipeline state, and read uploaded attachments.
- **[Working with Session State](session_state.md)** — The ways to set and clear session state, and where to look when it is empty.
- **[Merging Parallel Branches](../merging_parallel_branches.md)** — Use a Python node to merge branches that run an uneven number of times or run conditionally.
- **[HTTP Client](../external-api-calls/http_client.md)** — Call external APIs from Python node code.
