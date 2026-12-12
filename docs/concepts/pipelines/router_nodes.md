# Router Nodes

Router nodes are decision points in your pipeline.
Instead of following one fixed path, a router chooses a path.
It bases the choice on the participant's message or on data your system already holds.

A router evaluates a condition, chooses one of its configured paths, and passes the input unchanged to the node on that path.
This allows your chatbot to adapt in real time.
What the router evaluates depends on its type — see [Router Types](#router-types) below.

For example:

1. **Participant Status (Data-Based)**: You can route new participants to a specialized onboarding flow while returning participants are sent straight to the main menu.

2. **Topic Expertise (Intent-Based)**: You can detect a complex technical question and route it to a specialist node instead of a general FAQ node.

## Useful Terms

1. **Linked Downstream Node**: Any node that appears after the current node in the pipeline flow.

2. **Conversation Context**: The information a router evaluates to make its decision.
   For an [LLM Router](#llm-router-node), this is the node's input (usually the participant's current message).
   It also includes conversation history when the [History setting](history.md) enables it.
   A [Static Router](#static-router-node) does not interpret the message or read the history.
   It looks up a value already stored as data (see [Router Types](#router-types)).

3. **Default Output**: The fallback route (marked with a star).
   The router follows it when it cannot choose another route, so the conversation can continue.
   [Read more about the default output](../../how-to/routers/index.md#the-default-output).

## Router Types

There are two distinct ways to route a conversation in OCS.
The choice depends on whether you are routing based on what the participant means or what the system knows.

### LLM Router Node

The LLM Router uses an AI model, specifically a [large language model (LLM)](../llm.md), to read the incoming message and classify its intent.

- **How it works**: It acts as a classifier.
  You give each output keyword a short description, and OCS builds the routing prompt from them (the **Standard** prompt mode).
  You can add extra instructions, or write the whole prompt yourself (the **Custom (Advanced)** prompt mode).
- **Best for**: Handling unpredictable participant text.
- You define output keywords for your downstream paths.
  If the LLM outputs `TB`, the conversation follows the path labeled `TB` to the next downstream node.
- If the model returns no classification at all, the router follows the [Default Output](../../how-to/routers/index.md#the-default-output).
  This can happen if the model declines to answer, the provider blocks the reply, or it never calls the classification tool.
  It is rare in practice.
- Prompts can include participant data, session state, and the list of output keywords.
  See [Choose a prompt mode](../../how-to/routers/llm_router.md#choose-a-prompt-mode) and [Variables you can use in the prompt](../../how-to/routers/llm_router.md#variables-you-can-use-in-the-prompt).

!!! tip "For configuration steps"

    See [LLM Router Configuration](../../how-to/routers/llm_router.md).

See a working example in the [Chatbot Workflow Cookbook](../../how-to/workflow_cookbook.md#split-a-chatbot-into-multiple-smaller-chatbots), where an LLM Router classifies input into `GENERAL`, `ROLEPLAY`, and `QUIZ` paths.

### Static Router Node

The Static Router does not use an AI model and does not interpret the participant's message.
Instead, it looks up a specific value stored in your [data source](../../how-to/routers/static_router.md#supported-data-sources).

- **How it works**: It reads the value of a key in participant data, session state or temporary state, and follows the matching path.
- **Best for**: Routing based on known attributes like preferred language, subscription tier, or VIP status.
- Example: If participant data shows `language = fr`, the Static Router sends the participant to the French-speaking path.

!!! tip "For configuration steps"

    See [Static Router Configuration](../../how-to/routers/static_router.md).

## See also

- [Node Types](nodes.md)
- [Conversation History](history.md)
- [Router Nodes how-to guides](../../how-to/routers/index.md)
- [Workflow Cookbook](../../how-to/workflow_cookbook.md)
