# Evaluator Spans

A span is one part of the chatbot's generation: a node, a tool call or an LLM call.
An evaluator can target a span instead of the whole reply.
The settings are in the collapsed **Advanced: evaluate a specific step** section of the evaluator form.
The section opens automatically when the evaluator already selects a step, and its header shows a badge such as "A tool call: file-search".
Use a span to check one node's output, a tool's return value or the messages sent to a model, without judging the whole reply.
The whole pipeline still runs, and evaluators that select no span keep judging the whole reply.

For an overview, see [Evaluating part of a generation](../../concepts/evaluations/evaluators.md#evaluating-part-of-a-generation).
For the other evaluator prompt variables, see [Evaluator Reference](evaluator-reference.md).
For how a Python evaluator receives a span, see [Python Evaluator](python_evaluator.md#span).

## Settings

| Setting | Description |
|---|---|
| **What to evaluate** | What to target: **The whole bot reply** (default), **A pipeline node**, **A tool call** or **An LLM call**. |
| **Node name**, **Tool name** or **LLM node name** | The node, tool or LLM node to pick. The label follows the selected type. Shown and required only once a step is selected. |
| **Evaluate this step's output instead of the bot's reply** | When on, the step's output replaces the chatbot's reply as the response being judged, so `{generated_response}` holds the step's output. Shown only once a step is selected. |

The help text for the name field is:

- **Node name**: the name of the pipeline node, as shown in the pipeline editor.
- **Tool name**: the name of the tool the bot called.
- **LLM node name**: the name of the LLM node whose model call to judge.

Switching back to **The whole bot reply** clears the name and the toggle.
The form also shows how the step reaches the evaluator: `{span.input}`, `{span.output}` and `{span.error}` for LLM evaluators, and the `span` argument for Python evaluators.

## Matching rules

| Span | Matches |
|---|---|
| Tool call | Tool calls by tool name, across every node of the pipeline. |
| LLM call | LLM calls by the name of the node the call ran in. |
| Node | Pipeline nodes by name. If a node ran more than once, each run is a span. |

The span's input and output depend on the type:

- **Tool**: the input is the arguments of the call.
  The output is the tool's return value.
- **Node**: the output is the node's output.
  The input is the output of the node run that fed it.
  For a merge node, this is the output of the last branch to arrive.
  The first node has no input.
  Use `{input.content}` for the dataset input.
- **LLM**: the input is the message list the model saw.
  The output is the model's reply.

## Prompt variables

LLM evaluator prompts can use these variables:

| Variable | Description |
|---|---|
| `{span.input}` | The span's input. |
| `{span.output}` | The span's output. |
| `{span.error}` | The span's error text, if any. |

Only these three exact names are accepted.
Sub-keys, indexes and format specs, such as `{span.output[0]}`, are rejected.
If the name matches more than once, such as a node that ran twice or a tool called twice, the variables render as lists.
Each of these variables is capped at 10,000 characters.

## Evaluate this step's output instead of the bot's reply

With this setting on, `{generated_response}` contains the span's output instead of the chatbot's reply.
When several spans match, the last match is used.
The output is passed in full, with no character cap.

The stored result keeps the chatbot's reply in `generated_response`.
The results table and exports therefore still show what the chatbot said.
The judged text is stored under `judged_response`.
The per-result detail panel shows it as a **Judged response** block under the generated response, labelled with the evaluator's name.

## Validation

- An LLM evaluator prompt that references `{span.*}` while **What to evaluate** is **The whole bot reply** is rejected.
- Session-level evaluators cannot select a step, because no generation runs.
- An evaluation config with generation turned off refuses evaluators that select a step.

## Errors

- If the name matches nothing, that dataset item gets an error result that lists the available spans.
  A typo therefore shows up on the first run.
- If the matched span errored, the span is not judged and the result shows the span's error text.

## Known limits

- The available span names in the error come from the one generation that ran.
  A tool the chatbot did not call that time is reported as unavailable.
- Selecting an LLM call on an agent node also lists the tool-request turns, which have an empty output, beside the final turn.

## See also

- [Evaluator Reference](evaluator-reference.md): template variables, output validation and tag reconciliation.
- [Python Evaluator](python_evaluator.md#span): the `span` argument for Python evaluators.
- [Evaluators](../../concepts/evaluations/evaluators.md): evaluator types and output schemas.
