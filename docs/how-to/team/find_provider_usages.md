# Find Where a Provider Is Used

Find everywhere in your team that references a provider.
Check this before you rotate an API key, deprecate a provider, or respond to a leaked credential.
The provider's edit page lists these references, so you don't have to search for them one by one.

## Prerequisites

- An existing [integration](../../concepts/team/integrations/index.md) to look up: an LLM, Speech, Messaging, Authentication, or Tracing provider.

## Steps

1. Go to **Team Settings → [Integrations](../../concepts/team/integrations/index.md)**.
2. Click the pencil icon on the provider you want to check.
3. Select the **Usages** tab.
4. Review the categories listed.
   What you see depends on what references the provider:
    - **Chatbots** — every chatbot that uses the provider, directly or through its [pipelines](../../concepts/pipelines/index.md) or [channels](../../concepts/channels.md).
      Links go to the working version's edit page.
      References from a published version have a version badge.
    - **Unlinked Pipelines** / **Unlinked Channels** — pipelines or channels that reference the provider but aren't attached to any chatbot, including archived pipelines.
    - **Collections** — [collections](../../concepts/collections/index.md) whose [document sources](../../concepts/collections/indexed_collections/document_sources.md) reference the provider.
    - **Evaluators** — LLM [evaluators](../../concepts/evaluations/evaluators.md) that use the provider (LLM service providers only).

    Other object types that reference a provider can also appear, each as its own category named after that object type.

The list can take a few seconds to load on a busy team.

## Example: rotating a leaked API key

Say a teammate accidentally commits an OpenAI API key to a public repository.
To rotate it:

1. Open the OpenAI provider's edit page and select **Usages**.
2. Note every chatbot, pipeline, and evaluator listed.
   These are what you need to test after the key changes.
3. Rotate the key in OpenAI's dashboard.
   Then update the provider's **API Key** field in OCS and save.
4. Open **Usages** again to confirm the same references are still there.
   Chatbots and pipelines reference the provider, not the key, so they use the new key automatically.

## Common issues

- **A pipeline or channel I expect to see isn't listed under a chatbot.**
  Check the **Unlinked Pipelines** and **Unlinked Channels** categories.
  It's likely not attached to any chatbot, or its chatbot has been deleted.
- **The Usages tab is empty.**
  Nothing in your team references this provider, so deleting it affects nothing.

## See also

- [Team Settings](../../concepts/team/index.md)
- [Integrations](../../concepts/team/integrations/index.md)
