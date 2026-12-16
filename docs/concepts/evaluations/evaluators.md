# Evaluators

A dataset is useful only once its dataset items have been scored, and an **evaluator** does the scoring.
An evaluator looks at each dataset item and, optionally, your chatbot's generated response to it.
It outputs a score for whatever matters for your use case, such as whether the response was accurate, on-topic or polite.

You can run several evaluators over the same [dataset](dataset.md) at once.
A single evaluation run can then check multiple things, such as accuracy, tone and safety, without re-running your chatbot for each one.

Each evaluator has an **Evaluation mode**: **Message** (judging a single response) or **Session** (judging a whole conversation).
It must match the [**Evaluation level** of the dataset](dataset.md#evaluation-levels) it is used with.
Evaluators with the wrong mode for a dataset are hidden when you set up an evaluation.

## Evaluator types

### LLM evaluator
The LLM evaluator uses a language model to evaluate responses against criteria you write in a prompt.
This technique is known as LLM-as-a-judge.
It can also assess the properties of both the participant's and the chatbot's messages.

For the how-to guide, see [Set up a real-time LLM-as-a-judge](../../how-to/evaluations/realtime_llm_judge.md).

**Example prompt:**

```text
Rate the helpfulness and accuracy of this response on a scale of 1-5:

User question: {input.content}
Reference answer: {output.content}
Generated answer: {generated_response}

Consider the conversation context: {context.topic}
```

!!! note "Evaluation cost and usage"
    An evaluation run can make two kinds of LLM calls.
    One is the evaluator's own judging call.
    The other, if generation is enabled, generates the response being judged.
    Both count towards your team's total cost and usage.
    Neither is attributed to a specific chatbot, participant, or session.
    Filtering your team's cost and usage reporting by chatbot or participant therefore excludes evaluation spend.
    That spend is still included in the team's total.
    For the same reason, a generated response's cost is not counted as chat usage.
    The cost does not appear on the session the response was generated for.

    If your team runs evaluations with generation enabled, your team's total cost may be higher than you remember, since this spend is now captured.
    No chatbot, participant, or session became more expensive.
    The cost was not being recorded before.

### Template variables

A prompt can include variables that are filled in for each dataset item.
Examples are the participant's message, the chatbot's response, or the conversation so far.
Which variables are available depends on the evaluator's evaluation mode.
A session-level evaluator works from the whole conversation, not a single message.

See [Template variables](../../tech-hub/evaluations/evaluator-reference.md#template-variables) for the full list.

### Output schema

The output schema defines the fields the LLM outputs.
Each field becomes a column in the results table.
You can specify the data type for each field to ensure structured, validated output.

**Available Types:**

- **string**: Text output (default behavior)
- **integer**: Whole numbers (e.g., counts, ratings)
- **float**: Decimal numbers (e.g., confidence scores, percentages)
- **choice (enum)**: Predefined options from a list
- **binary**: A yes/no result, stored as 1 or 0.
  You can set the label shown for each value, such as **Correct** and **Incorrect**.
  The defaults are **True** and **False**.
  Run results show the share of dataset items that scored 1.

OCS checks the LLM's output against these types and asks again if it doesn't match.
See [Output validation](../../tech-hub/evaluations/evaluator-reference.md#output-validation) for the retry rules and what happens when the model gives no structured output.

**Example Output Schema:**

| Column Name | Type | Description |
|-------------|------|-------------|
| stored_helpfulness | integer | The helpfulness, on a scale of 1-5, of the stored AI message |
| generated_helpfulness | integer | The helpfulness, on a scale of 1-5, of the generated response |
| participant_sentiment | choice | The sentiment of the participant's message (options: positive, neutral, negative) |
| confidence_score | float | Confidence in the score, from 0.0 to 1.0 |
| answered_question | binary | Whether the AI message answered the participant's question (labels: Answered, Not answered) |

See [Tag Rules](./tag_rules.md) to automatically tag sessions or messages based on these output values.

To compare the evaluator's scores with human annotations, see [Use the same criteria for both](./concordance.md#use-the-same-criteria-for-both).
Only choice and binary fields can be compared.

### Python evaluator

Use the Python Evaluator when you need deterministic rules, custom string matching, or logic that an LLM prompt cannot reliably express.
It runs custom code against each dataset item instead of an LLM prompt.

See [Python Evaluator](../../tech-hub/evaluations/python_evaluator.md) for the function signature, arguments, and a worked example.

## Evaluating part of a generation

By default, an evaluator judges the chatbot's whole reply.
An evaluator can instead target one part of what the chatbot did during generation.
This is useful when you want to check a single node's output, a tool's return value, or the messages sent to a model.

These settings are in the collapsed **Advanced: evaluate a specific step** section of the evaluator form.
The section opens automatically when the evaluator already selects a step, and its header shows a badge such as "A tool call: file-search".
The settings are not available in session mode.
Each part of a generation that you can target is called a span.

- **What to evaluate**: the part to target.
  The options are **The whole bot reply** (the default), **A pipeline node**, **A tool call** and **An LLM call**.
- **Node name**, **Tool name** or **LLM node name**: which node, tool or LLM node to pick.
  This field appears once you select a step, and it is required.
- **Evaluate this step's output instead of the bot's reply**: when on, the evaluator judges the step's output instead of the chatbot's reply.
  This toggle appears once you select a step.

Switching back to **The whole bot reply** clears the name and the toggle.
The whole pipeline still runs.
The evaluator judges the output of one part of that run.
Existing evaluators keep working unchanged, because the default means the whole reply.

For the settings, matching rules, prompt variables and errors, see [Spans](../../tech-hub/evaluations/evaluator-reference.md#spans).
For Python evaluators, see [Python Evaluator](../../tech-hub/evaluations/python_evaluator.md).

## Copying an evaluator

Copy an evaluator to reuse its configuration as a starting point for a new one.

1. Go to **Evaluations** > **Evaluators**.
2. Click the copy icon on the evaluator's row, between the edit and delete icons.
3. Edit the copy on the page that opens, then click **Update**.

The copy is named `<name> (copy)`.
It has the same type, prompt, output schema, evaluation mode, provider, model, and [tag rules](./tag_rules.md) as the original.

The copy starts active and is not used in any evaluation.
Results and aggregates are not copied.

You can also copy an archived evaluator.
This restores a retired configuration without changing the archived evaluator's history.

!!! note
    Copying requires both the add evaluator and change evaluator permissions.
    The copy icon is hidden from users who lack either permission.
    The default groups are not affected by this requirement.

## Archiving Evaluators

Deleting an evaluator that has produced results or aggregates archives it instead of deleting it, so that data is not lost.
An evaluator with no run history is still deleted outright.

The delete confirmation dialog tells you which will happen before you confirm.

Archived evaluators keep their results, aggregates, and applied tags.
They still show up on the past runs and exports that used them, and you can still open and edit an archived evaluator.
An **Archived** badge marks them in the evaluator list and in the evaluations table.

Archived evaluators are excluded from new work:

- They don't appear in the evaluator picker when you create a new evaluation.
- They are skipped by every new run, including automatic delta runs triggered when new dataset items are added.

The one exception is editing an evaluation that already uses an archived evaluator.
In that case, the picker still shows the evaluation's own archived evaluators, with an *(archived)* suffix on the name.
You can untick one to remove it and still edit the rest of the evaluation.
Archived evaluators that aren't already on the evaluation are not offered.

Running an evaluation whose evaluators are all archived is refused with an error, since it would produce no results.

An archived evaluator cannot be deleted while its results exist, so the **Delete** action is not shown for it.
Use **Unarchive** to restore it instead.
Once unarchived, it becomes available in the picker again and can be used in new runs.
The **Unarchive** action is only shown to users who have delete permission for evaluators.

!!! note
    Neither archiving nor deleting an evaluator is allowed while a run that uses it is in progress.

## See also

- [Evaluator Reference](../../tech-hub/evaluations/evaluator-reference.md): template variables, output validation and tag reconciliation.
- [Tag Rules](tag_rules.md): tag results that meet a condition.
- [Evaluation Datasets](dataset.md): the dataset items that evaluators score.
- [Run an evaluation](../../how-to/evaluations/run-an-evaluation.md): pair evaluators with a dataset and run them.
