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

For the real-time version, see [Set up a real-time LLM-as-a-judge](../../how-to/evaluations/realtime_llm_judge.md).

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

#### Template variables

A prompt can include variables that are filled in for each dataset item, such as the participant's message or the chatbot's response.
See [Template variables](../../tech-hub/evaluations/evaluator-reference.md#template-variables) for the full list.

#### Output schema

The output schema defines the fields the LLM outputs.
Each field becomes a column in the results table, so you can compare scores across dataset items and runs.
OCS checks the LLM's output against the field types, so results are structured and validated.

For the field types and an example schema, see [Output field types](../../how-to/evaluations/create-an-evaluator.md#output-field-types).
See [Tag Rules](./tag_rules.md) to automatically tag sessions or messages based on these output values.

To compare the evaluator's scores with human annotations, see [Use the same criteria for both](./concordance.md#use-the-same-criteria-for-both).
Only choice and binary fields can be compared.

### Python evaluator

Use the Python Evaluator when you need deterministic rules, custom string matching, or logic that an LLM prompt cannot reliably express.
It runs custom code against each dataset item instead of an LLM prompt.

See [Python Evaluator](../../tech-hub/evaluations/python_evaluator.md) for the function signature, arguments, and a worked example.

## Get started with an evaluator

You can start in one of two ways:

- [Create an LLM Evaluator](../../how-to/evaluations/create-an-evaluator.md) from scratch.
- [Copy an evaluator](../../how-to/evaluations/copy-an-evaluator.md) to reuse the configuration of an existing one.

Then pair the evaluator with a dataset in an [evaluation](../../how-to/evaluations/run-an-evaluation.md).

## Evaluating part of a generation

By default, an evaluator judges the chatbot's whole reply.
It can instead judge one part of the generation, such as a node's output or a tool's result.
See [Evaluator Spans](../../tech-hub/evaluations/spans.md).

## See also

- [Evaluator Reference](../../tech-hub/evaluations/evaluator-reference.md): template variables, output validation and tag reconciliation.
- [Tag Rules](tag_rules.md): tag results that meet a condition.
- [Evaluation Datasets](dataset.md): the dataset items that evaluators score.
- [Run an evaluation](../../how-to/evaluations/run-an-evaluation.md): pair evaluators with a dataset and run them.
- [Archive and unarchive an evaluator](../../how-to/evaluations/archive-an-evaluator.md)
