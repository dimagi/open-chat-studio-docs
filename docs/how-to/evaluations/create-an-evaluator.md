# Create an LLM Evaluator

Create an LLM evaluator that scores each dataset item against criteria you write in a prompt.
Use the evaluator in an evaluation to score a [dataset](../../concepts/evaluations/dataset.md).

This page covers the **LLM Evaluator** type with the **Message** evaluation mode.
The example prompt uses template variables that are available only in **Message** mode.

To score with your own code, see [Python Evaluator](../../tech-hub/evaluations/python_evaluator.md).

## Prerequisites

- An [LLM service provider](../../concepts/team/integrations/llm_providers.md) configured for your team.
- A message-level [dataset](../../concepts/evaluations/dataset.md#evaluation-levels) to use with the evaluator.

## Steps

1. Go to **Evaluations** > **Evaluators**.
2. Click **Add new**.
3. Enter a **Name**.
4. Under **Evaluation mode**, select **Message** to judge individual message pairs.
   The mode must match the **Evaluation level** of the dataset you will use the evaluator with.
5. Select **LLM Evaluator** as the **Evaluator Type**.
6. Select an **LLM Provider** and an **LLM Model**.
7. Optional: set the **Temperature** from 0 to 2.
   The default is 0.7, and lower values make the output less random.
8. Write the prompt in the **Prompt** field.
   Insert [template variables](../../tech-hub/evaluations/evaluator-reference.md#template-variables) in curly braces.
   The prompt must include at least one variable.
   For example:

    ```text
    Rate the helpfulness of this response on a scale of 1-5:

    User question: {input.content}
    Chatbot response: {output.content}

    Respond with the fields defined in the output schema.
    ```

9. Define the output schema under **Output Schema**:
    1. Click **Add Field**.
    2. Enter a **Field Name**, such as `helpfulness`.
    3. Select a [**Type**](#output-schema-field-types), such as **Integer**.
    4. Enter a **Description** that tells the LLM how to fill in the field.
    5. Under **Constraints**, set **Minimum** to 1 and **Maximum** to 5.
    6. Optional: select **Use in aggregations** to include the field in the run's aggregate results.
10. Click **Create**.

## Expected outcome

The evaluator appears in the **Evaluators** list.
You can select it when you create an evaluation.

## Output schema field types

Each field in the output schema becomes a column in the results table.
Expand **Example output schema** for a sample.

???+ info "Field types"
    Each field has one of these types:

    - **Text**: free-form text. **Constraints** set **Min length**, **Max length** and an optional **Pattern (regex)**.
    - **Integer**: whole numbers, such as counts or ratings. **Constraints** set a minimum and maximum.
    - **Float**: decimal numbers, such as confidence scores. **Constraints** set a minimum and maximum.
    - **Choice**: one value from a list. Add the allowed values under **Choices**.
    - **Binary**: a yes/no result, stored as 1 or 0.
      Under **Labels**, set the **True label** and **False label**, such as **Correct** and **Incorrect**.
      The defaults are **True** and **False**.
      Run results show the share of dataset items that scored 1.

    **Use in aggregations** is selected by default for every type except **Text**.

    For how OCS validates the output against these types, see [Output validation](../../tech-hub/evaluations/evaluator-reference.md#output-validation).

??? info "Example output schema"
    | Field Name | Type | Description |
    |-------------|------|-------------|
    | stored_helpfulness | Integer | The helpfulness, on a scale of 1-5, of the stored AI message |
    | generated_helpfulness | Integer | The helpfulness, on a scale of 1-5, of the generated response |
    | participant_sentiment | Choice | The sentiment of the participant's message (options: positive, neutral, negative) |
    | confidence_score | Float | Confidence in the score, from 0.0 to 1.0 |
    | answered_question | Binary | Whether the AI message answered the participant's question (labels: Answered, Not answered) |

## See also

- [Evaluators](../../concepts/evaluations/evaluators.md): evaluator types and evaluation mode.
- [Python Evaluator](../../tech-hub/evaluations/python_evaluator.md): create an evaluator that runs your own code.
- [Evaluator Reference](../../tech-hub/evaluations/evaluator-reference.md#template-variables): the full list of template variables.
- [Run an Evaluation](run-an-evaluation.md): use the evaluator to score a dataset.
- [Copy an Evaluator](copy-an-evaluator.md): start from an existing evaluator.
- [Add Tag Rules](add-tag-rules.md): tag results based on the evaluator's output fields.
- [Evaluator Spans](../../tech-hub/evaluations/spans.md): judge one node, tool call or LLM call instead of the whole reply.
