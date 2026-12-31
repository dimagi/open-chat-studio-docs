# Deploy your chatbot to Slack

Participants can interact with your chatbot from Slack, either in specific Slack channels or by mentioning the chatbot.

## Prerequisites

Before you configure a Slack channel, set up a Slack [messaging provider](../../concepts/team/integrations/messaging_providers.md).
You need:

- Admin access to your Slack workspace
- To complete the Slack OAuth and app installation flow
- To configure the messaging provider in Open Chat Studio (see [Configure a messaging provider][6])

## Steps

1. Navigate to the **Chatbot** you want to link to Slack.
2. Click the :material-plus: (plus) icon and select **Slack** from the dropdown.
3. In **Messaging Provider**, select the Slack provider you set up in the prerequisites.
4. Under **Where should this bot operate?**, choose how the chatbot responds to Slack messages, as described in [Configuration options](#configuration-options) (**Specific channel** is option 1, **Respond to specific keywords** is option 2, **Default fallback** is option 3):
    - **Specific channel**: enter the **Channel Name**.
    - **All channels**: then, under **How should this bot receive messages?**, choose **Respond to specific keywords** and enter the **Keywords**, or choose **Default fallback (no matched keywords)**.
5. Click **Create**.

## Expected outcome

The Slack channel appears in the chatbot's channel list.
Participants then mention the chatbot in Slack messages.
Your Slack app configuration sets the mention name.
For example, on the Dimagi hosted instance, participants use `@Dimagi Bots`.

## Configuration options

You can configure three ways for your chatbot to respond to Slack messages.
OCS checks them in this order of priority:

### 1. Respond to messages from a single channel (highest priority)
- Specify the channel name (with or without the '#' prefix) in the channel configuration form.
- Only this chatbot responds to messages on this channel.
- Only one chatbot can be configured per Slack channel.

### 2. Respond to messages from any channel using keyword matching
- Enter keywords separated by commas in the keyword field (e.g., `support, help, assistance`).
- A keyword matches only if it equals the first word of the participant's message (case-insensitive).
- You can enter several keywords.
- Keywords must be unique to this chatbot and Slack workspace combination.

### 3. Respond to messages from all channels (lowest priority)
- The chatbot responds to any message on any channel that matches neither of the previous two options.
- Only one chatbot per Slack workspace can be configured with this option.

## See also

- [Deploy your chatbot to different channels](deploy_to_different_channels.md)
- [Configure a messaging provider][6]
- [Channels concept](../../concepts/channels.md)

[6]: ../../tutorials/configure_msg_providers.md
