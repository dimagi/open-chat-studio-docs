# Evaluations

Building a chatbot is the easy part.
Knowing whether it works well is harder.

**Evaluations** let you check this systematically.
You start with a set of sample conversations.
You then score them against criteria you define, such as accuracy, tone, or whether it stayed on topic.
You can score individual responses, or whole conversations, such as whether the participant got a booking (see [evaluation levels](./dataset.md#evaluation-levels)).
For individual responses, you can score the ones already stored with the conversations or fresh ones your chatbot generates.
Whole conversations are scored as stored.

Running evaluations regularly warns you early when a change to a prompt, model or pipeline makes responses worse.
It also gives you proof when a change makes them better.
You no longer need to spot-check conversations by hand.

```mermaid
flowchart LR
    sessions([Past conversations]) --> dataset[Dataset]
    manual([Hand-written or CSV test cases]) --> dataset
    dataset --> evaluators["Evaluators (LLM-as-a-judge or Python)"]
    evaluators --> results[Results table]
    results --> tags[Tag rules tag matching sessions or messages]
    results --> compare[Compare runs over time]
```

- **[Dataset](./dataset.md)**: the sample conversations or test cases to score, each stored as a dataset item.
- **[Evaluators](./evaluators.md)**: score each dataset item, using an LLM prompt or Python code.
  Several evaluators can run on the same dataset.
- **[Tag rules](./tag_rules.md)**: tag the sessions or messages whose scores meet a condition, such as a low rating, so you can find them quickly.
- **[Concordance](./concordance.md)**: compare an LLM evaluator's scores with human annotations from an [annotation queue](../annotations/queues.md), to check how often they agree.

## Example

Suppose you run a health clinic's appointment chatbot and want to switch it to a cheaper model.
You are not sure the answers will stay as good.
You build a **dataset** from 50 real past conversations, including some that went badly.
You create an **evaluator** that rates each response for helpfulness from 1 to 5.

You run the evaluation with the current model and note the average score, then change the model and run it again.
If the average drops, you know the change has a cost before any participant sees it.
A **tag rule** can tag every response that scored 2 or lower, so you can open those conversations and see what went wrong.

## Next steps

- [Create a dataset](../../how-to/evaluations/create-a-dataset.md) — build your first dataset by cloning sessions, importing from an [annotation queue](../annotations/queues.md), or uploading a CSV.
- [Create an LLM Evaluator](../../how-to/evaluations/create-an-evaluator.md) — write a prompt and an output schema that score each dataset item.
- [Run an evaluation](../../how-to/evaluations/run-an-evaluation.md) — create an evaluation, preview and run it, and read the results.
- [Set up a real-time LLM-as-a-judge](../../how-to/evaluations/realtime_llm_judge.md) — score new sessions from a live chatbot automatically.
- [Compare an LLM judge to human annotations](../../how-to/evaluations/compare-judge-to-human.md) — check how often an LLM judge agrees with a human annotation queue.
- [Evaluations Reference](../../tech-hub/evaluations/index.md) — how evaluation runs execute, Python evaluators and auto-population.
