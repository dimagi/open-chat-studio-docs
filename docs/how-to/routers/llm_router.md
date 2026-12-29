# LLM Router Configuration

Use an [LLM Router](../../concepts/pipelines/router_nodes.md#llm-router-node) when the path depends on what the participant means, such as which health topic they ask about.
An AI model reads the message and chooses one of your **output keywords**.
The conversation then follows that path to the next node.
This guide shows you how to set up the outputs and the router's prompt.

## Prerequisites

- A pipeline with an [LLM Router node](../../concepts/pipelines/router_nodes.md#llm-router-node) and the nodes it routes to, which can be of any type.

## Steps

These steps use the **Standard** prompt mode, where OCS generates the router's prompt for you.
To write the whole prompt yourself, see [Choose a prompt mode](#choose-a-prompt-mode).

1. On the router node, select **Advanced**, and choose the **LLM Model** as you would for an LLM node.
   See [Choose a model](#choose-a-model).
2. Keep **History** set to **Node**, the default.
   See [Choose the history type](#choose-the-history-type).
3. Check that **Prompt Mode** is **Standard**.
   New routers already use it, but existing routers open in **Custom (Advanced)**.
   Before you change an existing router, see [Switch an existing router to Standard](../faq.md#how-do-i-switch-an-existing-llm-router-to-the-standard-prompt-mode).
4. Add the outputs:
   1. Under **Outputs**, enter an **output keyword** for each downstream path, such as `HIV`, `TB` and `GENERAL`.
      Keywords are stored in uppercase and must be unique within the node.
   2. Under each keyword, describe when the router should choose it, for example "The participant asks about tuberculosis symptoms or treatment".
      The model relies on these descriptions, so make each one clearly different from the others.
5. Select the star next to the [Default Output](index.md#the-default-output), such as `GENERAL`.
   The router uses it when it cannot decide, or when the model returns no valid route.
6. Optional: add instructions in **Additional Context**, such as "A cough that lasts more than two weeks counts as `TB`".
   Then select **Preview generated prompt** and check that the prompt says what you expect.
7. Connect each output to its downstream node, then test each path with sample messages.
8. Optional: to record which route each message took, turn on [**Tag Output Message**](tag_router_routes.md).

## Expected outcome

Each test message follows the route whose description fits it.
A message that fits no route, or fits several, follows the Default Output.

## Choose a model

If your routes are easy to tell apart, a cheaper model with low [model parameters](../chatbots/adjust_llm_node_model_parameters.md) is often enough.
For example, lower the reasoning effort, verbosity or temperature, where the model offers them.

## Choose the history type

We strongly recommend [Node history](../../concepts/pipelines/history.md#node) for an LLM Router.
With full conversation history, the router can be biased by its earlier decisions.
For example, it may choose `HIV` again because it chose it before.

## Choose a prompt mode

For a new router, start with **Standard**, and read the generated prompt to see how a router prompt is written.
Move to **Custom (Advanced)** only when **Additional Context** cannot meet your requirements, for example to change the routing rules.

!!! note "Existing routers"

    Existing routers open in **Custom (Advanced)** with their current prompt, and keep working unchanged.
    **Standard** ignores the rules in **Prompt**, so move them before you switch.

In **Standard** mode, you cannot edit the generated prompt.
To change how the router decides, add instructions in **Additional Context**.
If no route clearly fits, or the message could fit several, the model chooses the Default Output.
When OCS improves the Standard prompt, the node shows **Switch to latest**.
See [Will an OCS update change how my LLM Router routes?](../faq.md#will-an-ocs-update-change-how-my-llm-router-routes).

In **Custom (Advanced)** mode, you write the whole prompt in **Prompt**.
See [LLM Router Custom Prompts](../../tech-hub/llm_router_custom_prompt.md).

## Variables you can use in the prompt

**Additional Context** and a custom **Prompt** accept variables such as `{routes}` and `{participant_data}`.
See the [list of router variables](../../tech-hub/llm_router_custom_prompt.md#variables).

## Common issues

- **The router always takes the Default Output.**
  In Standard mode, make the route descriptions more specific, or add **Additional Context**.
  In **Custom (Advanced)** mode, describe each route in your prompt, or include `{routes}`.
- **A route description disappeared.**
  Deleting a keyword also deletes its description.
  To keep the description, rename the keyword instead of deleting it and adding a new one.

## See also

- [LLM Router Node](../../concepts/pipelines/router_nodes.md#llm-router-node)
- [Configuration for Router Nodes](index.md)
- [Tag a Router's Route](tag_router_routes.md)
- [LLM Router Custom Prompts](../../tech-hub/llm_router_custom_prompt.md)
