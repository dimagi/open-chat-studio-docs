# Chatbots

A chatbot in Open Chat Studio (OCS) is the configuration that participants interact with.
It defines the conversational experience, while the underlying [pipeline](../pipelines/index.md) controls how messages are processed and responses are generated.

Chatbots can connect to one or more [channels](../channels.md) and use [LLMs](../llm.md) to generate responses.

```mermaid
flowchart LR
    participant(["Participant"]) <--> channel["Channel<br/>Web, Telegram, WhatsApp, Slack and more"]
    channel <--> pipeline
    subgraph chatbot["Chatbot"]
        pipeline["Pipeline"]
    end
```

A chatbot is built from a pipeline, a chain of nodes that each do one job, such as calling an LLM or running code.
A participant sends a message on a channel, the message passes through the pipeline, and the reply goes back through the same channel.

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

## See also

- [Configure Chatbot Settings](../../how-to/configure_chatbot_settings.md)
- [LLMs](../llm.md)
- [Channels](../channels.md)
