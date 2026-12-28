# Router Nodes

A router node sends a conversation down one of several paths in your pipeline, so different messages or participants get different handling.

## Router Types

There are two ways to route a conversation in OCS.
The choice depends on whether you are routing based on what the participant means or what the system knows.

### LLM Router Node

The LLM Router uses an AI model to read the incoming message and choose the path.
For example, a health chatbot can:

- Send HIV and TB questions to separate nodes, each with a short, focused prompt.
  Anything else goes to a general node.
- Send a request for a quiz or a role-play to a node built for that activity, as in the pipeline [Workflow Cookbook](../../how-to/chatbots/workflow_cookbook.md#split-a-chatbot-into-multiple-smaller-chatbots).

If a participant writes "I have a bad cough", the router chooses `TB`, so the message goes to the TB node.

```mermaid
flowchart LR
    m([I have a bad cough]) --> r{LLM Router}
    r -.HIV.-> hiv[HIV node]
    r -.TB.-> tb[TB node]
    r -.GENERAL.-> gen[General node]
```

!!! tip "For how-to steps"

    See [LLM Router Configuration](../../how-to/routers/llm_router.md).

### Static Router Node

The Static Router follows a value that is already stored, without using AI or interpreting the message.
For example, you can:

- Reply in the participant's preferred language, saved in [participant data](../conversations/participant_data.md).
- Send new participants to onboarding and returning participants to the main menu.
- Handle replies according to why the conversation started, such as an appointment reminder or a follow-up survey.
  Your system passes the reason into [session state](state.md#session-state) when it [triggers the message through the API](../../tech-hub/pipeline-building/session_state.md#ways-to-set-or-change-session-state).

If participant data shows `language = fr`, the router follows the `FR` path, whatever the message says.

```mermaid
flowchart LR
    m([Any message]) --> r{Static Router}
    d[(language = fr)] -.-> r
    r -.EN.-> en[English node]
    r -.FR.-> fr[French node]
```

!!! tip "For how-to steps"

    See [Static Router Configuration](../../how-to/routers/static_router.md).

## See also

- [Node Types](nodes.md)
- [Conversation History](history.md)
- [Router Nodes how-to guides](../../how-to/routers/index.md)
- [Workflow Cookbook](../../how-to/chatbots/workflow_cookbook.md)
