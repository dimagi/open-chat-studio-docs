# Export Annotations

Export a queue's submitted annotations as a CSV or JSONL file.
Use the export to analyse reviewers' scores outside Open Chat Studio.
The queue detail page shows only [aggregate scores](../../concepts/annotations/queues.md#aggregate-scores).
An export gives you every individual score.
Use it to compare how closely reviewers agree, to run your own statistics in a spreadsheet, or to prepare annotated sessions for model training.

For the columns and fields in each file, see [Annotation Export Format](../../tech-hub/annotations/export-format.md).
For how exports fit into the review process, see [Exporting Results](../../concepts/annotations/queues.md#exporting-results).

## Prerequisites

- A queue with at least one submitted annotation.
  See [Annotate Queue Items](annotate-items.md).

## Export a Queue

1. In the left sidebar, open **Annotations** and click the queue you want to export.
2. On the queue detail page, click **Export CSV** or **Export JSONL**.
   - Use **CSV** to open the results in a spreadsheet.
   - Use **JSONL** to process the results programmatically.

## Expected Outcome

Your browser downloads a file named after the queue, ending in `_annotations.csv` or `_annotations.jsonl`.
It contains every submitted annotation, with each reviewer's scores side by side.
Items in any status are included, even if they are still waiting for more reviews.
Items with no annotations are left out, unless they are [flagged](annotate-items.md#flag-an-item).

## See also

- [Annotation Export Format](../../tech-hub/annotations/export-format.md)
- [Annotate Queue Items](annotate-items.md)
- [Manage an Annotation Queue](manage-a-queue.md)
