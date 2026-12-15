# Archive and Un-archive a Chatbot

Archive a chatbot to retire it without losing it.
You can bring it back later.

## Archive a chatbot

1. Open the chatbot and select the **Settings** tab.
2. Click **Archive** and confirm.

Archiving does the following:

- It releases the chatbot's channel identifiers, such as a Telegram bot token, so another chatbot can use them.
- It deletes the chatbot's scheduled messages.
- It archives the chatbot's pipeline, unless another live chatbot uses it or a static trigger starts it.
  The pipeline builder of an archived chatbot opens read-only.

## Un-archive a chatbot

To bring the chatbot back:

1. Open the archived chatbot.
   The **Archived** badge appears on its page.
2. Select the **Settings** tab and click **Un-archive**.
3. Optionally, select **Also reconnect this chatbot's channels**.
   The checkbox is off by default.
4. Confirm.

The chatbot, all its versions and its pipeline are restored.
Scheduled messages deleted at archive time are not restored.

When you reconnect channels, OCS skips any channel whose identifier another chatbot now uses, and names each skipped channel in a warning.
It always skips Slack channels.
To reconnect a skipped channel, free its identifier on the other chatbot if needed, then [add the channel again](channels/deploy_to_different_channels.md).

## Common issues

- **A channel is still disconnected after un-archiving.** You did not select the checkbox, another chatbot uses the identifier, or it is a Slack channel.

## See also

- [Archiving a chatbot](../concepts/channels.md#archiving-a-chatbot)
- [Configure Chatbot Settings](configure_chatbot_settings.md)
- [Deploy your chatbot to different channels](channels/deploy_to_different_channels.md)
