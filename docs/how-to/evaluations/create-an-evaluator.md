# Create an LLM Evaluator

Create an LLM evaluator that scores each dataset item against criteria you write in a prompt.
Use the evaluator in an evaluation to score a [dataset](../../concepts/evaluations/dataset.md).

This page covers the **LLM Evaluator** type only.
To score with your own code, see [Python Evaluator](../../tech-hub/evaluations/python_evaluator.md).

## Prerequisites

- An LLM provider configured for your team.

## Steps

1. Go to **Evaluations** > **Evaluators**.
2. Click **Add new**.
3. Enter a **Name**.
4. Under **Evaluation mode**, select **Message** to judge individual message pairs, or **Session** to judge whole conversations.
   The mode must match the **Evaluation level** of the dataset you will use the evaluator with.
5. Select **LLM Evaluator** as the **Evaluator Type**.
6. Select an **LLM Provider** and an **LLM Model**.
7. Write the prompt in the **Prompt** field.
   Insert [template variables](../../tech-hub/evaluations/evaluator-reference.md#template-variables) in curly braces.
   For example:

    ```text
    Rate the helpfulness and accuracy of this response on a scale of 1-5:

    User question: {input.content}
    Reference answer: {output.content}
    Generated answer: {generated_response}

    Consider the conversation context: {context.topic}
    ```

8. Define the [output schema](../../concepts/evaluations/evaluators.md#output-schema) under **Output Schema**.
   Click **Add Field**, enter a **Field Name** such as `helpfulness`, select a [**Type**](#output-field-types) such as **Integer**, and enter a **Description** that tells the LLM how to fill in the field.
   Set **Minimum** to 1 and **Maximum** to 5.
9. Click **Create**.

## Result

The evaluator appears in the **Evaluators** list.
You can select it when you create an evaluation.

## Output field types

Each field in the output schema has one of these types:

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

### Example output schema

| Column Name | Type | Description |
|-------------|------|-------------|
| stored_helpfulness | integer | The helpfulness, on a scale of 1-5, of the stored AI message |
| generated_helpfulness | integer | The helpfulness, on a scale of 1-5, of the generated response |
| participant_sentiment | choice | The sentiment of the participant's message (options: positive, neutral, negative) |
| confidence_score | float | Confidence in the score, from 0.0 to 1.0 |
| answered_question | binary | Whether the AI message answered the participant's question (labels: Answered, Not answered) |

## See also

- [Evaluators](../../concepts/evaluations/evaluators.md): evaluator types, output schema and evaluation mode.
- [Python Evaluator](../../tech-hub/evaluations/python_evaluator.md): create an evaluator that runs your own code.
- [Evaluator Reference](../../tech-hub/evaluations/evaluator-reference.md#template-variables): the full list of template variables.
- [Run an Evaluation](run-an-evaluation.md): use the evaluator to score a dataset.
- [Copy an Evaluator](copy-an-evaluator.md): start from an existing evaluator.
