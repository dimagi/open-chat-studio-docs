---
title: Concepts
description: Conceptual Guide for Open Chat Studio and AI-powered chatbots
hide:
    - toc
---

# Conceptual Guide

This guide explains the key concepts behind Open Chat Studio (OCS) and AI-powered chatbots.
Use it to understand what each feature is and why it exists.

For step-by-step instructions on completing specific tasks, see the [How-to guides](../how-to/index.md).
If you are new to OCS, start with the [Tutorials](../tutorials/index.md).

## Terms
[Annotations](annotations/index.md)
: A human review system for labeling and scoring sessions and messages against a schema.
Use it for quality assurance, moderation, and evaluation datasets.

[Assistant](assistants.md)
: A retired chatbot type powered by the OpenAI Assistants API.
OpenAI retired this API and Open Chat Studio removed the assistant pipeline node.
See the [migration guide](../how-to/assistants_migration.md) if a pipeline still has an assistant node.

[Authentication Provider](team/integrations/authentication_providers.md)
: Credentials, such as API keys, bearer tokens, or username/password pairs.
    Your chatbot uses them to connect to external services via Custom Actions or Python nodes.

[Channel](channels.md)
: How a participant interacts with your chatbot — for example, WhatsApp, Telegram, the web, or Slack.

[Chatbot](chatbots/index.md)
: In OCS, this is the top-level configuration for your conversational experience.
It defines the chatbot's behavior, connects it to one or more channels, and is published to participants.

[Citations](collections/indexed_collections/citations.md)
: Links shown with a chatbot's answer to the files it came from.
    They let participants check an answer against its source.

[Collections](collections/index.md)
: A group of files you attach to a chatbot.
A media collection lets the chatbot send files to participants.
An indexed collection lets the chatbot search your documents and base answers on them, not only on what the AI model already knows.
This technique is called retrieval-augmented generation (RAG), and it can reduce made-up answers.

[Concordance](evaluations/concordance.md)
: A comparison of an LLM evaluator's scores with human annotations from an annotation queue.
It shows how often the two agree, so you can check whether to trust the evaluator.

[Consent Forms](conversations/consent.md)
: An agreement screen shown before a conversation begins, where participants read how their data is used and confirm they agree.

[Custom Actions](llm_custom_action.md)
: Reusable connections to external services.
They let your chatbot look up information or complete tasks, such as checking an order status or creating a ticket.

[Document Sources](collections/indexed_collections/document_sources.md)
: A connection between an indexed collection and an external system, such as a Confluence space or GitHub repository.
OCS fetches the content and keeps it in sync.
The chatbot then answers from current documentation without you re-uploading files.

[Evaluation Dataset](evaluations/dataset.md)
: A collection of test cases that evaluators score.
Each dataset item is a message pair or a session, depending on the dataset's evaluation level.

[Evaluations](evaluations/index.md)
: A built-in testing system that scores your chatbot's individual responses or whole conversations.
It checks them against criteria you define, such as accuracy, tone, or staying on topic.

[Evaluator](evaluations/evaluators.md)
: Scores each dataset item against criteria you define, using an LLM prompt or Python code.

[Events](events.md)
: Automated actions that fire when something happens in a chatbot session, after a period of inactivity, or at a scheduled date and time.

[History](pipelines/history.md)
: A per-node setting on nodes that call an LLM.
It controls which messages the model receives: the node's own history, the full conversation, a shared named history, or none.

[History Mode](pipelines/history.md#history-mode)
: A per-node setting that controls how a node's conversation history is trimmed once it passes a token or message limit.
Options are summarizing, truncating, or capping the message count.

[Large Language Models (LLMs)](llm.md)
: The AI model that understands messages and generates your chatbot's responses.
OCS lets you choose from a range of models and configure how they behave.

[LLM Service Provider](team/integrations/llm_providers.md)
: The account you configure with an LLM service — such as OpenAI, Anthropic, or Google — so your chatbots can use its models.

[Message](conversations/sessions.md#messages)
: One piece of content sent in a conversation, either a human message from the participant or an AI message from the chatbot.
A Human/AI message pair is a human message together with the AI message that answers it.
A conversation is built from these messages, one after another.

[Messaging Provider](team/integrations/messaging_providers.md)
: A provider account you configure for a messaging service, such as Twilio, Turn.io, or Slack.
Some channels require it to send and receive messages for your chatbot.

[Node](./pipelines/nodes.md)
: A single processing step in a pipeline.
Each node performs one task, such as calling an LLM, running custom code, or routing the conversation based on its content.

[Notifications](notifications.md)
: Alerts about problems with your chatbots, such as failed integrations or delivery errors.
They appear in the app and optionally by email, across every team you belong to.

[Participant](conversations/participant_data.md)
: The person chatting with a deployed chatbot through any channel.
This is distinct from an OCS user, who builds and manages chatbots.

[Participant Data](conversations/participant_data.md)
: Custom information stored against each participant — the person chatting with a deployed chatbot — that persists across chatbot sessions.
Use it to remember preferences, track progress, or personalize chatbot responses.

[Pipelines](pipelines/index.md)
: The drag-and-drop canvas where you build your chatbot's conversation logic by connecting nodes.
Every chatbot in OCS is powered by a pipeline.

[Prompt](prompt_variables.md)
: The instructions you write to guide your chatbot's responses.
OCS supports prompt variables — placeholders like `{participant_data}` or `{source_material}` — that inject dynamic values into your prompt at runtime.

[Session](conversations/sessions.md)
: A conversation thread between a participant and your chatbot on a specific channel.
Each session has its own history and is independent of other sessions.

[Session Status](conversations/session_status.md)
: A label that shows where a conversation is in its lifecycle, from first contact to completion.
It determines how OCS handles transitions between states.

[Source Material](source_material.md)
: A knowledge base you attach to your chatbot — such as product documentation or FAQs — that it can reference when generating responses.

[Speech Service Provider](team/integrations/speech_providers.md)
: The account you configure with a voice service, such as ElevenLabs.
    It lets your chatbot convert speech to text and text to speech.

[Tags](conversations/tags.md)
: Labels applied to sessions or messages to categorize and organize interactions.
    For example, flag conversations that need follow-up or segment sessions by content.

[Team](team/index.md)
: The organizational unit in OCS.
Each team has its own chatbots, data, and settings.

[Tools](tools.md)
: Built-in capabilities you enable per chatbot so it can do more than generate text.
Examples include scheduling reminders, performing calculations, and remembering information about a participant across sessions.

[Tracing](tracing.md)
: A record of each time the chatbot responds to a message, showing what it received, what it returned, and how long it took.
Use it to understand and debug unexpected chatbot behavior.

[Versions](versioning.md)
: Snapshots of your chatbot's configuration.
    They let you publish a stable version to participants while you keep developing and testing changes.
