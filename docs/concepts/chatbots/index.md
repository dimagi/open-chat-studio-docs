# Chatbots

A chatbot in Open Chat Studio is the chatbot configuration that participants interact with.
It defines the conversational experience, while the underlying [pipeline](../pipelines/index.md) controls how messages are processed and responses are generated.

Chatbots can connect to one or more [channels](../channels.md) and use [LLMs](../llm.md) to generate responses.
They can also include supporting logic such as [routing](../pipelines/router_nodes.md), [participant data](../conversations/participant_data.md), or [custom actions](../llm_custom_action.md).

## Creating a Chatbot
Every chatbot in Open Chat Studio is configured using a visual workflow called a [**Pipeline**](../pipelines/index.md).

Use the resources below to learn how to create a chatbot and how its pipeline works:

- :material-clock-fast:{ .lg .middle } [__Quickstart Guide__](../../tutorials/first_chatbot.md)
- :material-chat-question:{ .lg .middle } [__What is a Pipeline?__](../pipelines/index.md#what-is-a-pipeline)
- :material-whatsapp:{ .lg .middle } [__Deploying your chatbot__](../../how-to/channels/deploy_to_different_channels.md)

## Explore by topic

[Behavior & Content](behavior_and_content/index.md)
:   Go here to give your chatbot information to draw on, let it take actions, or make things happen automatically.

[Management & Monitoring](management_and_monitoring/index.md)
:   Go here before you publish your chatbot, or when you need to investigate a problem.

[Participants & Conversations](../conversations/index.md)
:   Go here to understand what OCS records about the people who chat with your chatbot and how you organize it.

## Chatbot settings

Settings on the chatbot's **Settings** tab apply to the whole chatbot, not to a single [pipeline node](../pipelines/nodes.md).
Use them to:

- [Reply with voice messages](../../how-to/configure_chatbot_settings.md#set-up-voice-replies), for participants who prefer listening to reading.
- [Tell participants what to do](../../how-to/configure_chatbot_settings.md#set-an-unavailable-message) when the chatbot can't reply.
- [Ask for consent](../conversations/consent.md) before participants chat.
- [Accept files](../../how-to/workflow_cookbook.md#reading-participant-uploaded-files) from web chat participants.
- [Send traces](../tracing.md) to an external service to investigate problems.
- [Archive the chatbot](../../how-to/configure_chatbot_settings.md#archive-and-un-archive-a-chatbot) when you no longer need it.

## See also

- [Configure Chatbot Settings](../../how-to/configure_chatbot_settings.md)
- [LLMs](../llm.md)
- [Channels](../channels.md)
