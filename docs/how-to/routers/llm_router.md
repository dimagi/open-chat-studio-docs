# LLM Router Configuration

The [LLM Router node](../../concepts/pipelines/router_nodes.md#llm-router-node) uses an AI model to read an incoming message and choose one of your **output keywords**.
The conversation then follows the path for that keyword to the [linked downstream node](../../concepts/pipelines/router_nodes.md#useful-terms).
This guide shows you how to set up the router's outputs and prompt.

```mermaid
flowchart LR
    start([Input]) --> LLM-Router
    LLM-Router -.HIV.-> HIV-Node
    LLM-Router -.TB.-> TB-Node
    LLM-Router -.GENERAL.-> General-Node
    HIV-Node --> out([Output])
    TB-Node --> out([Output])
    General-Node --> out([Output])
```

## Prerequisites

- A pipeline with an [LLM Router node](../../concepts/pipelines/router_nodes.md#llm-router-node) and the nodes it routes to, which can be of any type.
- An [LLM provider](../../concepts/team/integrations/llm_providers.md) and model selected on the router node.

## Configure the router

These steps use the **Standard** prompt mode, where OCS generates the router's prompt for you.
To write the whole prompt yourself, see [Choose a prompt mode](#choose-a-prompt-mode).

1. On the router node, select **Advanced** to open its settings.
2. Choose the **LLM Model** and its parameters.
   See [Choose a model](#choose-a-model).
3. Set **History**.
   See [Choose the history type](#choose-the-history-type).
4. Set **Prompt Mode** to **Standard**.
   New routers already use it.
5. Under **Outputs**, enter one **output keyword** for each downstream path, such as `HIV`, `TB` and `GENERAL`.
   Keywords are stored in uppercase and must be unique within the node.
6. Under each keyword, describe when the router should choose it, for example "The participant asks about tuberculosis symptoms or treatment".
   The description box is available once the keyword has a unique name.
   The model relies on these descriptions, because OCS builds the prompt from them.
   Make each one clearly different from the others.
7. Select the star next to the output the router uses when it cannot decide, such as `GENERAL`.
   This is the [Default Output](index.md#the-default-output).
   OCS also uses it if the model returns no valid route.
8. Optionally, add instructions in **Additional Context** to adjust how the router decides.
   For example, "A cough that lasts more than two weeks counts as `TB`".
9. Select **Preview generated prompt** and check that the prompt says what you expect.
10. Optionally, turn on **Tag Output Message**.
    See [Tag a Router's Route](tag_router_routes.md).
11. Connect each output to its downstream node.
12. Test the chatbot with messages for each path, and check that each message follows the path you expect.

## Choose a model

If your routes are easy to tell apart, a cheaper model with low [model parameters](../adjust_llm_node_model_parameters.md) is often enough.
For example, lower the reasoning effort, verbosity or temperature, where the model offers them.

## Choose the history type

**History** controls which past messages are part of the router's [conversation context](../../concepts/pipelines/router_nodes.md#useful-terms).
We strongly recommend [Node history](../../concepts/pipelines/history.md#node) for an LLM Router.

With full conversation history, earlier routing decisions can bias the router.
For example, it may choose `HIV` again because it chose it before.
Node history helps the model focus on the participant's latest message.

## Choose a prompt mode

For a new router, start with **Standard**, and read the generated prompt to see how a router prompt is written.
Move to **Custom (Advanced)** only when **Additional Context** cannot meet your requirements, for example to change the routing rules.

Existing routers open in **Custom (Advanced)** with their current prompt, and keep working unchanged.
Switching modes keeps the text you entered in each mode.

=== "Standard"

    OCS generates the prompt from your output keywords, their descriptions and the Default Output.
    You cannot edit the generated prompt, and you don't need to write one.

    To adjust how the router decides, add instructions in **Additional Context**.
    OCS adds this text to the generated prompt.
    Leave it blank to use the generated prompt as it is.

    The generated prompt tells the model to choose exactly one route.
    If no route clearly fits, or the message could fit several, the model chooses the Default Output.

    **Preview generated prompt** shows the prompt with your routes, descriptions, context and Default Output.

    A router keeps the version of the standard prompt it was created with, so a newer version never changes how it routes.
    When a newer version is available, the node shows **Switch to latest**, and the preview shows both prompts.
    After switching, publish a new chatbot version to use the change in the published chatbot.

=== "Custom (Advanced)"

    You write the whole prompt in **Prompt**, and OCS adds the name of the Default Output after it.
    Your prompt does not receive later improvements to the standard prompt.

    The **Prompt** field does not start with the generated prompt.
    To start from it, first copy the text from **Preview generated prompt** in Standard mode.
    Then paste it into **Prompt** and replace the list of routes with `{routes}`.
    In the last rule, replace the Default Output's name with "the default routing destination".
    OCS adds the name after your prompt, so it stays correct if you change the Default Output.

    Write your prompt as a classifier that chooses exactly one keyword:

    - **Clear categories:** Describe each category and what makes it different from the others.
    - **Enough detail:** Help the model distinguish between overlapping topics.
      For example, "If the participant asks about HIV testing, choose `HIV`. If they ask about a persistent cough, choose `TB`."
    - **Example messages:** Give 2-3 for each path to improve accuracy on edge cases.
      For example, "'Where can I get antiretroviral treatment?' belongs to `HIV`."

    If your prompt uses neither `{routes}` nor `{routes_list}`, the editor suggests adding `{routes}`.
    This gives the model each keyword and its description.

    To have an AI assistant review your prompt, select **Help** in the prompt editor.
    See [Ask for prompt help](../pipeline_editor_search_and_prompt_help.md#ask-for-prompt-help).

### Variables you can use in the prompt

You can use variables, in single braces, in **Additional Context** or in a Custom **Prompt**.
Two are only for routers:

- `{routes}`: Each output keyword with its description.
- `{routes_list}`: The output keywords only, separated by commas.

You can also use `{participant_data}`, [`{temp_state}`](../../concepts/pipelines/state.md#temporary-state) and [`{session_state}`](../../concepts/pipelines/state.md#session-state).
Other [prompt variables](../../concepts/prompt_variables.md) are not available.
To read a single value, see [nested data access](../../tech-hub/prompt_variables.md#nested-data-access).

## Common issues

- **The router always takes the Default Output.** Add route descriptions or make them more specific.
  In Standard mode, you can also add **Additional Context** for borderline cases.
- **A route description is missing.** Deleting a keyword also deletes its description.
  To keep the description, rename the keyword instead of deleting it and adding a new one.
