# Archive and Un-archive a Chatbot

Archive a chatbot to retire it without losing it.
You can bring it back later.

## Archive a chatbot

!!! warning
    Archiving deletes the chatbot's scheduled messages.
    Un-archiving does not restore them.

1. Open the chatbot and select the **Settings** tab.
2. Click **Archive** and confirm.

Archiving does the following:

- It releases the chatbot's [channel](../../concepts/channels.md) identifiers, such as a Telegram bot token, so another chatbot can use them.
- It archives the chatbot's [pipeline](../../concepts/pipelines/index.md), unless another live chatbot uses it or a [static trigger](../../concepts/events.md#static-events) starts it.
- The pipeline builder of an archived chatbot opens read-only.

## Un-archive a chatbot

To bring the chatbot back:

1. On the chatbots list page, turn on **Show Archived**, then open the chatbot.
   The **Archived** badge appears on its page.
2. Select the **Settings** tab and click **Un-archive**.
3. Optionally, select **Also reconnect this chatbot's channels**.
   The checkbox is off by default.
4. Confirm.

The chatbot, all its [versions](../../concepts/versioning.md) and its pipeline are restored.
Scheduled messages deleted at archive time are not restored.

When you reconnect channels, OCS skips any channel whose identifier another chatbot now uses, and names each skipped channel in a warning.
It always skips Slack channels.
To reconnect a skipped channel, free its identifier on the other chatbot if needed, then [add the channel again](../channels/deploy_to_different_channels.md).

## Common issues

- **A channel is still disconnected after un-archiving.** [Add the channel again](../channels/deploy_to_different_channels.md).
  If another chatbot uses its identifier, free it on that chatbot first.

## See also

- [Configure Chatbot Settings](configure_chatbot_settings.md)
- [Deploy your chatbot to different channels](../channels/deploy_to_different_channels.md)
- [Channels](../../concepts/channels.md)
- [Events](../../concepts/events.md)
