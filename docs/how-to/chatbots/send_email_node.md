# Send an Email from a Pipeline

The [Send an Email node](../../concepts/pipelines/nodes.md#send-an-email-node) lets your chatbot trigger an email at any point in a [pipeline](../../concepts/pipelines/index.md) — without stopping or altering the conversation.
Use it to notify an administrator, send a summary to a participant, or alert your team when something important happens.

This node is a **passthrough**: its output is identical to its input.
The email is sent, and the pipeline continues as normal.

## Prerequisites

- A pipeline with at least one node before the Send an Email node to provide input.
- If you plan to address emails dynamically (e.g. to the participant's own address), first store the email address in [participant data](../../concepts/conversations/participant_data.md) or [session data](../../concepts/conversations/sessions.md#session-scope).

## Steps

1. Open your pipeline in the pipeline editor.
2. Add a **Send an Email** node at the point in the flow where the email should be triggered.
3. Connect it to the upstream node that provides the content you want to send.
4. Fill in the **Subject**, **Recipient**, and optionally the **Body** fields (see below).
5. Connect the node's output to the next step in your pipeline.

## Expected outcome

When the pipeline reaches the node, it sends the email and passes its input on unchanged, so the conversation continues as normal.

## Field reference

### Subject

Accepts a plain string, which can include [template variables](../../tech-hub/template_and_email_nodes.md#shared-template-variable-context) to personalize the subject line.

**Examples:**

| Goal | Value |
|------|-------|
| Fixed subject | `Weekly check-in summary` |
| Include participant identifier | `Update for {{ participant_details.identifier }}` |
| Include a value from participant data | `Report for {{ participant_data.name }}` |

### Recipient

Accepts a comma-separated list of email addresses.
See the [Recipient Field Syntax](../../tech-hub/template_and_email_nodes.md#recipient-field-syntax) reference for advanced usage.

### Body

Optional.
Accepts a plain string or a Jinja2 template.
See the [Body Field Behavior](../../tech-hub/template_and_email_nodes.md#body-field-behavior) reference for details and an example.

When left blank, the node's input is used as the email body.
This is useful when the previous node in the pipeline has already produced the text you want to send.

## Template variables

See the [shared template variables](../../tech-hub/template_and_email_nodes.md#shared-template-variable-context) for the values available in the Subject, Recipient, and Body fields.

## Example use cases

### Notify your team of an emergency

Use an [LLM Router](../routers/llm_router.md) to detect whether the participant needs urgent assistance.
In the router's emergency branch, add the **Send an Email** node with your team address as the recipient.
Describe the situation in the body.
This lets you escalate extraordinary circumstances — such as a participant in crisis — without waiting for the session to end.

### Route a completed intake form to the right team member

After a chatbot collects structured information, such as a support request or referral, use an LLM node to extract the key details.
Then add the **Send an Email** node to forward them to the appropriate contact.
Set the recipient using a participant data field (e.g. `{{ participant_data.assigned_caseworker_email }}`) and use the LLM output as the body.

### Alert your team when a threshold is reached

After an [Increment counter](../../tech-hub/tools.md#increment-counter) tool updates a counter in participant data, use a router to check the value.
When the threshold is met, route to the Send an Email node to trigger an alert.

## See also

- [Template and Email Nodes](../../tech-hub/template_and_email_nodes.md)
- [Node Types](../../concepts/pipelines/nodes.md)
- [LLM Router Configuration](../routers/llm_router.md)
