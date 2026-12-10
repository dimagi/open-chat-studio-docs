# Evaluation Datasets

An evaluation needs example conversations to test against.

A **dataset** is a collection of test cases that the [evaluators](./evaluators.md) score.
Each test case is a **dataset item**: a message pair or a whole session, depending on the dataset's [evaluation level](#evaluation-levels).
In OCS, a [session](../conversations/sessions.md) is a conversation thread between a participant and your chatbot on a specific channel.

A small set of realistic examples tells you more about your chatbot than scoring everything that exists.
You can build a dataset from real conversations your chatbot has already had.
You can also write your own test cases to check specific behaviors, including edge cases that have not come up yet.

## Example

A participant has this conversation with a clinic's appointment chatbot:

> **Participant:** Can I book a check-up for Tuesday?
>
> **Chatbot:** Yes, there is a slot at 10:00 or 14:30. Which would you like?
>
> **Participant:** 14:30 please.
>
> **Chatbot:** Booked. You'll get a reminder the day before.

A dataset can store this conversation in two ways, depending on its [evaluation level](#evaluation-levels).

In a **message-level** dataset, the conversation becomes two dataset items.
Each dataset item holds one Human/AI message pair, the participant's message and the chatbot's response, with the earlier messages as history:

| Dataset item | Human Message | AI Message | History |
|---|---|---|---|
| 1 | Can I book a check-up for Tuesday? | Yes, there is a slot at 10:00 or 14:30. Which would you like? | (none) |
| 2 | 14:30 please. | Booked. You'll get a reminder the day before. | The two messages from item 1 |

An evaluator scores each reply separately, using the history for context.
For example: "Did the chatbot offer times that were actually available?"

In a **session-level** dataset, the conversation becomes one dataset item that holds all four messages.
An evaluator scores the conversation as a whole.
For example: "Did the participant end up with a booking?"

## Evaluation levels

When you create a dataset, you choose its **Evaluation level**.

| Level | Each dataset item is | Use it to judge |
|---|---|---|
| **Message level** | A single Human/AI message pair | Individual responses, for accuracy, tone or correctness |
| **Session level** | An entire conversation | Overall quality, goal completion, or coherence across messages |

Choose **message level** if you want to:

- Test a new chatbot version by having it generate fresh replies to score.
- Write test cases by hand or upload them from a CSV file.

Choose **session level** if you want to:

- Judge whether whole conversations went well.
- Add new sessions from a live chatbot automatically.

You cannot change the level after the dataset is created.
Each evaluator is also set to message or session level, and you can only use evaluators set to the same level as the dataset.
See [Evaluators](./evaluators.md).

## How datasets are created

Which methods are available depends on the evaluation level.

| Method | Message level | Session level | Use it when |
|---|---|---|---|
| [Clone from sessions](../../how-to/evaluations/create-a-dataset.md#clone-from-sessions) | Yes | Yes | You want to test against real past conversations. Cloned dataset items keep a link to their original session. |
| [Import from an annotation queue](../../how-to/evaluations/create-a-dataset.md#import-from-annotation-queue) | When creating the dataset only | Yes | Your team has already curated sessions for [human review](../annotations/queues.md) and you want to score the same set automatically. |
| [Create dataset items manually](../../how-to/evaluations/create-a-dataset.md#create-manually) | Yes | No | You want to write targeted test cases or edge cases that have not happened yet. |
| [Upload a CSV](../../how-to/evaluations/create-a-dataset.md#upload-csv-file) | Yes | No | You have an existing test suite or data from another tool. |
| [Auto-population rules](../../tech-hub/evaluations/auto_population.md) | No | Yes | You want new sessions from a live chatbot added continuously. See [Set Up a Real-Time LLM-as-a-Judge](../../how-to/evaluations/realtime_llm_judge.md). |

## Sharing a dataset item

Each row in the dataset table has a link button that copies a direct link to that dataset item.
Anyone who opens the link is taken to the item, which is highlighted.
Use it to refer to a specific test case in a discussion.

## Next steps

- [Create a Dataset](../../how-to/evaluations/create-a-dataset.md) — step-by-step instructions for each method.
- [Run an Evaluation](../../how-to/evaluations/run-an-evaluation.md) — score the dataset once you have evaluators.
- [Dataset Structure](../../tech-hub/evaluations/dataset-structure.md) — field reference and CSV format.
