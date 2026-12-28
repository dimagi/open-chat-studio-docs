---
title: Tech Hub
description: Technical guides for developers and administrators configuring Open Chat Studio
---

# Tech Hub

The Tech Hub contains in-depth technical documentation for advanced users and developers.
Topics here cover configuration, code examples, and API references that go beyond standard chatbot setup.

You need the Super Admin, Chatbot Admin, or Team Admin role to access most of these features.

## Build pipelines

- **[Pipeline Building overview](pipeline-building/index.md)** — The pages for building pipelines, grouped by prompts, nodes and tools, and Python code.
- **[Prompt Variables Reference](prompt_variables.md)** — Read single values from prompt variables and use remote context sent from your website or app.
  Also covers how prompt variables differ from Jinja2 template variables.
- **[Ending Sessions from a Chatbot](pipeline-building/ending_sessions.md)** — The ways a chatbot can end a chat session programmatically.
- **[LLM Router Custom Prompts](llm_router_custom_prompt.md)** — Write the whole routing prompt of an LLM Router in Custom (Advanced) mode.
- **[Render a Template and Send an Email Nodes](template_and_email_nodes.md)** — Full Jinja2 variable reference, recipient field syntax, and examples for these two pipeline nodes.
- **[Tools Reference](tools.md)** — Full argument reference for all built-in tools and the LLM provider tools supported.
  For a conceptual overview, see [Tools Concepts](../concepts/tools.md).
- **[Python Node](python_node.md)** — Write custom Python code inside a Pipeline to perform logic, process data and make HTTP requests.
- **[Python Node State and Attachments](pipeline-building/python_node_state_and_attachments.md)** — Read and write pipeline state and read uploaded attachments from Python node code.
- **[Working with Session State](pipeline-building/session_state.md)** — The ways to set and clear session state, and where to look when it is empty.
- **[Merging Parallel Branches](merging_parallel_branches.md)** — Python node patterns for merging pipeline branches predictably, including branches that run an uneven number of times or run conditionally.

## Connect external services

- **[Integrations overview](integrations/index.md)** — The two ways a chatbot can call an external service, and where to read about each.
- **[Custom Actions](custom_action/index.md)** — Integrate external services into chatbots via OpenAPI schemas.
  Covers configuration, health monitoring, testing, and tracing of Custom Actions.
- **[Calling External APIs](external-api-calls/index.md)** — Use the built-in HTTP client inside Python nodes to securely call third-party APIs from a Pipeline workflow.
  - **[HTTP Client](external-api-calls/http_client.md)** — Reference for the `http` client: methods, response structure, security features, exceptions, authentication, and examples including file uploads and downloads.

## Manage knowledge and test quality

- **[Collections](collections/index.md)** — Reference for advanced [indexed collection](../concepts/collections/indexed_collections/index.md) features: embedding model and chunking settings, and syncing from GitHub or Confluence with document sources.
- **[Evaluations](evaluations/index.md)** — Reference for advanced features of Evaluations — a testing system for measuring chatbot performance against different criteria.
- **[Annotations](annotations/export-format.md)** — Reference for the CSV and JSONL files exported from an annotation queue.

## Use the API

- **[OCS API Access](api_access.md)** — Interact with OCS chatbots programmatically using the REST API.
  Useful for third-party integrations and automated evaluation.

## Operate an instance

- **[Migrate a Team to Another Instance](migrate_team.md)** — Move a team's chatbots, configuration, and chat history from one OCS instance to another.
- **[Legacy Web Chat Retirement](legacy_web_chat_retirement.md)** — Operator reference for retiring the legacy web chat: the deprecation headers, the enforcement flag, and the notification task.
