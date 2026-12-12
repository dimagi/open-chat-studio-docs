# Router Nodes

A router node sends a conversation down one of several paths in your pipeline.
Use one when different messages or participants need different handling, such as a separate node for each health topic.

The router chooses a path based on the message or on data your system already holds, and passes its input on unchanged.

## Router Types

There are two ways to route a conversation in OCS.
The choice depends on whether you are routing based on what the participant means or what the system knows.

Both types have a [Default Output](../../how-to/routers/index.md#the-default-output).
The router follows it when it cannot choose another path, so the conversation can continue.

### LLM Router Node

The LLM Router uses an AI model to read the incoming message and classify its intent.

- **How it works**: It acts as a classifier.
  You define an output keyword for each path, and describe when to choose it.
  If the model chooses `TB`, the conversation follows the path labeled `TB`.
- **History**: It can also take earlier messages into account, depending on the [History setting](history.md).
- **Best for**: Handling unpredictable participant text.

For example, a participant writes "I have a bad cough".
The router chooses `TB`, so the message goes to the TB node.

```mermaid
flowchart LR
    m([I have a bad cough]) --> r{LLM Router}
    r -.HIV.-> hiv[HIV node]
    r -.TB.-> tb[TB node]
    r -.GENERAL.-> gen[General node]
```

!!! tip "For configuration steps"

    See [LLM Router Configuration](../../how-to/routers/llm_router.md).

If one large prompt is not performing well, see [how to split a chatbot into smaller chatbots](../../how-to/workflow_cookbook.md#split-a-chatbot-into-multiple-smaller-chatbots).
In that example, a router sends each message to a node with a short, focused prompt.

### Static Router Node

The Static Router does not use an AI model and does not interpret the participant's message.
Instead, it looks up a value that is already stored, and follows the path that matches it.

- **How it works**: It reads a value from [participant data](../conversations/participant_data.md), [session state](state.md#session-state) or [temporary state](state.md#temporary-state).
- **Best for**: Routing based on known attributes like preferred language, subscription tier, or VIP status.

For example, participant data shows `language = fr`.
The router follows the `FR` path, whatever the message says.

```mermaid
flowchart LR
    m([Any message]) --> r{Static Router}
    d[(language = fr)] -.-> r
    r -.EN.-> en[English node]
    r -.FR.-> fr[French node]
```

!!! tip "For configuration steps"

    See [Static Router Configuration](../../how-to/routers/static_router.md).

## See also

- [Node Types](nodes.md)
- [Conversation History](history.md)
- [Router Nodes how-to guides](../../how-to/routers/index.md)
- [Workflow Cookbook](../../how-to/workflow_cookbook.md)
