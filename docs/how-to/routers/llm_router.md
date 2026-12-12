# LLM Router Configuration

Use an [LLM Router](../../concepts/pipelines/router_nodes.md#llm-router-node) when the path depends on what the participant means, such as which health topic they ask about.
An AI model reads the message and chooses one of your **output keywords**.
The conversation then follows that path to the next node.
This guide shows you how to set up the outputs and the router's prompt.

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

## Configure the router

These steps use the **Standard** prompt mode, where OCS generates the router's prompt for you.
To write the whole prompt yourself, see [Choose a prompt mode](#choose-a-prompt-mode).

1. On the router node, select **Advanced**, and choose the **LLM Model** as you would for an LLM node.
   See [Choose a model](#choose-a-model).
2. Keep **History** set to **Node**, the default.
   See [Choose the history type](#choose-the-history-type).
3. Check that **Prompt Mode** is **Standard**.
   New routers already use it, but existing routers open in **Custom (Advanced)**.
4. Under **Outputs**, enter an **output keyword** for each downstream path, such as `HIV`, `TB` and `GENERAL`.
   Under each keyword, describe when the router should choose it, for example "The participant asks about tuberculosis symptoms or treatment".
   - Keywords are stored in uppercase and must be unique within the node.
   - The description box is disabled while the keyword is empty or matches another keyword.
   - The model relies on these descriptions, so make each one clearly different from the others.
5. Select the star next to the [Default Output](index.md#the-default-output), such as `GENERAL`.
   The router uses it when it cannot decide, or when the model returns no valid route.
6. Optionally, add instructions in **Additional Context**, such as "A cough that lasts more than two weeks counts as `TB`".
   Then select **Preview generated prompt** and check that the prompt says what you expect.
7. Connect each output to its downstream node, then test each path with sample messages.
   To record which route each message took, turn on [**Tag Output Message**](tag_router_routes.md).

## Choose a model

If your routes are easy to tell apart, a cheaper model with low [model parameters](../adjust_llm_node_model_parameters.md) is often enough.
For example, lower the reasoning effort, verbosity or temperature, where the model offers them.

## Choose the history type

We strongly recommend [Node history](../../concepts/pipelines/history.md#node) for an LLM Router.
With full conversation history, the router can be biased by its earlier decisions.
For example, it may choose `HIV` again because it chose it before.

## Choose a prompt mode

For a new router, start with **Standard**, and read the generated prompt to see how a router prompt is written.
Move to **Custom (Advanced)** only when **Additional Context** cannot meet your requirements, for example to change the routing rules.

Existing routers open in **Custom (Advanced)** with their current prompt, and keep working unchanged.
Switching modes keeps the text you entered in each mode.

=== "Standard"

    You cannot edit the generated prompt.
    To change how the router decides, add instructions in **Additional Context**.

    If no route clearly fits, or the message could fit several, the model chooses the Default Output.

    A router keeps the version of the standard prompt it was created with, so a newer version never changes how it routes.
    When a newer version is available, the node shows **Switch to latest**, and the preview shows both prompts.
    After switching, [publish a new chatbot version](../../tutorials/versioning_steps.md) to use the change in the published chatbot.

=== "Custom (Advanced)"

    You write the whole prompt in **Prompt**, and OCS adds the name of the Default Output after it.
    Your prompt does not receive later improvements to the standard prompt.

    The **Prompt** field does not start with the generated prompt.
    To start from it:

    1. With **Prompt Mode** set to **Standard**, select **Preview generated prompt**.
    2. Copy the whole text, then close the preview.
    3. Set **Prompt Mode** to **Custom (Advanced)**.
    4. Replace the text in **Prompt** with the text you copied.
    5. Under `Available routes:`, replace every line that starts with a keyword, such as `- HIV:`, with `{routes}`.
    6. In the last line, replace the Default Output's name with `the default routing destination`.

    For example, these lines from the copied prompt:

    ```text
    Available routes:
    - HIV: The participant asks about HIV testing or treatment
    - TB: The participant asks about tuberculosis symptoms or treatment
    - GENERAL: Any other question
    ...
    - If no route clearly fits, or the message could fit several, choose GENERAL.
    ```

    become:

    ```text
    Available routes:
    {routes}
    ...
    - If no route clearly fits, or the message could fit several, choose the default routing destination.
    ```

    OCS adds this line after your prompt, so you don't need to name the Default Output yourself:

    ```text
    The default routing destination is: GENERAL
    ```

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

## Variables you can use in the prompt

You can use variables, in single braces, in **Additional Context** or in a Custom **Prompt**.
Two are only for routers:

- `{routes}`: Each output keyword with its description.
- `{routes_list}`: The output keywords only, separated by commas.

You can also use `{participant_data}`, [`{temp_state}`](../../concepts/pipelines/state.md#temporary-state) and [`{session_state}`](../../concepts/pipelines/state.md#session-state).
Other [prompt variables](../../concepts/prompt_variables.md) are not available.
To read a single value, see [nested data access](../../tech-hub/prompt_variables.md#nested-data-access).

## Common issues

- **The router always takes the Default Output.**
  In Standard mode, make the route descriptions more specific, or add **Additional Context**.
  In Custom mode, describe each route in your prompt, or include `{routes}`.
- **A route description is missing (both prompt modes).** Deleting a keyword also deletes its description.
  To keep the description, rename the keyword instead of deleting it and adding a new one.
