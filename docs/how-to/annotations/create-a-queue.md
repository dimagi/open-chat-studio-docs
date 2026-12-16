# Create an annotation queue and add sessions

Set up an annotation queue and fill it with the sessions you want reviewed.
For what queues, schema fields and reviews are, see the [Annotations overview](../../concepts/annotations/index.md) and [Annotation Queues](../../concepts/annotations/queues.md).

## Prerequisites

- Chatbot sessions to review, or a finished [dataset](../evaluations/create-a-dataset.md) with [dataset items](../../concepts/evaluations/dataset.md) linked to sessions.

## Create the queue

1. In the left sidebar, open **Annotations** and click **Add new**.
2. Enter a **Name** and a **Description**, then set **Num reviews required** (1 to 10), the number of reviews each session needs.
   See [Queue Settings](../../concepts/annotations/queues.md#queue-settings) for when to require more than one.
3. In the **Schema Fields** section, add the fields reviewers will fill in.
   For each field, enter a name, choose a type and set any options.
   Add a description to guide reviewers.
   See [Field Types](../../concepts/annotations/queues.md#field-types) for the available types and options.
4. Arrange the fields in the order you want reviewers to see them.
5. Save the queue.
6. On the queue detail page, click **Manage Assignees**, select the team members who will review the sessions, and click **Save**.
   See [Managing Assignees](../../concepts/annotations/queues.md#managing-assignees) for what happens when a queue has no assignees.

!!! note
    Once a reviewer has submitted an annotation, you can no longer add or remove fields or change their settings.
    You can still change their order and whether they are **Required**.
    See [Field Order](../../concepts/annotations/queues.md#field-order).

## Add sessions to the queue

You can add sessions in three ways.
Sessions that are already in the queue are skipped each time.

### Add sessions from chatbots

Use this method to pick sessions by filter.

1. On the queue detail page, click **Add Sessions**, then **Import from Chatbots**.
2. Use the filters to narrow the table to the sessions you want.
   To skip sessions already in a queue, set **Annotation Queue** to **Not in any queue**.
   See [Filter by annotation queue](../sessions/find_and_review_sessions.md#filter-by-annotation-queue).
3. Choose how many sessions to add:
    - **Selected only** (default): add only the sessions whose checkboxes you ticked.
    - **All matching filters**: add every session that matches the current filters.
    - **Sample**: add a random percentage of the sessions that match the current filters.
      Set the percentage with the slider.
4. Click **Add to Queue**.

### Import sessions from a dataset

Use this method to review the same sessions you used in an [evaluation dataset](../../concepts/evaluations/dataset.md).

1. On the queue detail page, click **Add Sessions**, then **Import from Dataset**.
2. Select a **Dataset** and click **Import**.

Each session linked to a dataset item becomes a queue item.
Dataset items without a session link, such as items entered by hand or uploaded from CSV, are ignored.

### Add a session from its detail page

Use this method to add a single session while you are reading it.

1. Open the session's detail page to view the **Session Transcript** and its details.
2. Click **Add to Queue**.
3. Select one or more queues to add the session to.
   Only queues with the status **Active** are listed.

## Expected outcome

- The queue appears in the **Annotation Queues** list for you and for each assignee you selected.
- The queue detail page shows the items you added, all with the status **Pending**.
- Assignees can click **Start Annotating**.
  See [Annotate queue items](annotate-items.md).
- To change the queue later, remove sessions or delete it, see [Manage an annotation queue](manage-a-queue.md).

## See also

- [Annotation Queues](../../concepts/annotations/queues.md): settings, field types and assignees.
- [Compare an LLM judge to human annotations](../evaluations/compare-judge-to-human.md): use a queue to check an evaluator.
- [Find and Review Sessions](../sessions/find_and_review_sessions.md): filter the sessions to add.
