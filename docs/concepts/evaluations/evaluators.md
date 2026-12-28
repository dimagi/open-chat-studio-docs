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
Use it for subjective criteria, such as helpfulness or tone.
It can score the participant's messages as well as the chatbot's, such as the sentiment of a participant's message.
The prompt can use [template variables](../../tech-hub/evaluations/evaluator-reference.md#template-variables) filled in for each dataset item.
An [output schema](../../how-to/evaluations/create-an-evaluator.md#output-schema-field-types) defines the fields the model returns, and each field becomes a column in the results table.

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

### Python evaluator

Use the Python Evaluator when you need deterministic rules, custom string matching, or logic that an LLM prompt cannot reliably express.
It runs custom Python code against each dataset item.

See [Python Evaluator](../../tech-hub/evaluations/python_evaluator.md) for the function signature, arguments, and a worked example.

## Get started with an evaluator

You can start in one of two ways:

- [Create an LLM evaluator](../../how-to/evaluations/create-an-evaluator.md) from scratch.
- [Copy an evaluator](../../how-to/evaluations/copy-an-evaluator.md) to reuse the configuration of an existing one.

For a Python evaluator, see [Python Evaluator](../../tech-hub/evaluations/python_evaluator.md).
Then pair the evaluator with a dataset in an [evaluation](../../how-to/evaluations/run-an-evaluation.md).

## Evaluating part of a generation

By default, an evaluator judges the chatbot's whole reply.
It can instead judge one part of the generation, such as a node's output or a tool's result.
See [Evaluator Spans](../../tech-hub/evaluations/spans.md).

## See also

- [Evaluator Reference](../../tech-hub/evaluations/evaluator-reference.md): template variables, output validation and tag reconciliation.
- [Tag Rules](tag_rules.md): tag results that meet a condition.
- [Concordance](concordance.md): compare an LLM evaluator's scores with human annotations.
- [Evaluation Datasets](dataset.md): the dataset items that evaluators score.
- [Archive and unarchive an evaluator](../../how-to/evaluations/archive-an-evaluator.md): keep an evaluator's results while leaving it out of new evaluations.
