# LLM Router Custom Prompts

With **Prompt Mode** set to **Custom (Advanced)**, you write the whole prompt that an [LLM Router](../how-to/routers/llm_router.md) uses to choose a route.
Use it when **Additional Context** in **Standard** mode cannot meet your requirements, for example to change the routing rules.

## Write a custom prompt

Write your prompt as a classifier that chooses exactly one keyword, with a clear category and example messages for each route.
Select **Help** in the prompt editor to have an AI assistant [review it](../how-to/chatbots/pipeline_editor_search_and_prompt_help.md#ask-for-prompt-help).

OCS adds the name of the Default Output after your prompt, so you don't need to name it yourself.
For example, if the Default Output is `GENERAL`, the model receives this line at the end:

```text
The default routing destination is: GENERAL
```

## Variables

You can use these variables, in single braces, in a custom **Prompt** and in **Additional Context**.
Two are only for routers:

- `{routes}`: Each output keyword with its description.
- `{routes_list}`: The output keywords only, separated by commas.

You can also use `{participant_data}`, [`{temp_state}`](../concepts/pipelines/state.md#temporary-state) and [`{session_state}`](../concepts/pipelines/state.md#session-state).
Other [prompt variables](../concepts/prompt_variables.md), such as `{source_material}` and `{current_datetime}`, are not available.
To read a single value, see [nested data access](prompt_variables.md#nested-data-access).

For a router with the outputs `HIV`, `TB` and `GENERAL`, `{routes}` becomes:

```text
- HIV: The participant asks about HIV testing or treatment
- TB: The participant asks about tuberculosis symptoms or treatment
- GENERAL: Any other question
```

`{routes_list}` becomes:

```text
HIV, TB, GENERAL
```

If your prompt uses neither `{routes}` nor `{routes_list}`, the editor suggests adding `{routes}`.
This gives the model each keyword and its description.

## Start from the generated prompt

The **Prompt** field does not start with the generated prompt.
To start from it:

1. With **Prompt Mode** set to **Standard**, select **Preview generated prompt**.
2. Copy the whole text, then close the preview.
3. Set **Prompt Mode** to **Custom (Advanced)**.
4. Replace the text in **Prompt** with the text you copied.
   This overwrites your current prompt, so save a copy first if you want to keep its rules.
5. Under `Available routes:`, replace the whole group of keyword lines with one `{routes}`.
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

## See also

- [LLM Router Configuration](../how-to/routers/llm_router.md) — set up an LLM Router in the pipeline editor
- [Prompt Variables Reference](prompt_variables.md) — read single values from prompt variables
- [Router Nodes in Pipelines](../concepts/pipelines/router_nodes.md) — how router nodes choose a route
