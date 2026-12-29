# Find Sessions by Tag

This guide shows you how to find the [sessions](../../concepts/conversations/sessions.md) that carry a [tag](../../concepts/conversations/tags.md), and which message carries it.

For example, your billing [LLM node](../../concepts/pipelines/nodes.md#llm-node) tags its replies `billing`.
Filtering by `billing` lists every session that included a billing reply, so you can review them together.

## Prerequisites

- A chatbot with tagged sessions or messages.

## Steps

### Filter the sessions by tag

1. Select **All Sessions** in the left menu.
2. Use the **Tags** filter to select the tag, for example `billing`.

### Find the tagged message

1. Click the **Session Details** button in the session's row.
2. Find the tag beside the message's timestamp.
   Session tags appear in the **Tags** tile at the top instead.

## Expected outcome

The list shows sessions that carry the tag on the session itself or on any of its messages.
The **Tags** column shows session tags only, so a session found through a message tag can show no tag.

## See also

- [Find and Review Sessions](find_and_review_sessions.md)
- [Tags](../../concepts/conversations/tags.md)
- [Tag Rules](../../concepts/evaluations/tag_rules.md)
- [Create and Manage Tags](../manage_tags.md)
- [Filter Tables with Natural Language](../nl_filter.md)
