# Send a broadcast message

A broadcast is a one-off message you send to every participant of a chatbot, on one or more of its channels.
Participants do not need to message the chatbot first.
Use it to share an announcement, a service update, or a reminder.

## Prerequisites

- The chatbot has at least one participant-facing channel connected, such as Telegram, WhatsApp, Slack, or Email.

## Steps

1. Open the chatbot.
2. Click **Broadcast message**.
3. In the dialog, tick each channel you want to send on.
4. Type your message in the text box.
   The counter below it shows how many characters you have left.
5. Click **Send**.

## Expected outcome

OCS delivers the broadcast in the background, so it may take a short while to reach everyone.

## Which channels you can choose

The dialog lists only the chatbot's messaging channels, such as Telegram, WhatsApp, or Email.

- The API, Web, and Evaluations platforms do not support broadcast messages.
- Disabled channels are not listed.

!!! note "A broadcast only reaches participants who have messaged the chatbot before"
    On each channel you select, OCS delivers to the address from the participant's most recent conversation on that channel.
    If a participant has never messaged the chatbot on that channel, OCS has no address for them there.
    This applies even if they have messaged the chatbot on a different channel.

## Message length and formatting

The message box has a character limit, the same one WhatsApp message templates use.
The counter in the dialog shows what remains.

If one of your channels is WhatsApp, OCS collapses line breaks and repeated spaces to single spaces.
The broadcast then arrives as a single paragraph on every channel, because WhatsApp templates reject line breaks.
The dialog warns you about this before you send.

## Sending to WhatsApp

If you tick a WhatsApp channel, the dialog warns that your WhatsApp provider needs a `new_bot_message` message template configured in Meta.
A broadcast is not a reply, so it can go out outside WhatsApp's 24-hour customer-service window.
WhatsApp allows messages outside that window only if they use an approved template.

See [Out-of-service-window template messages][whatsapp-template] to create and approve the template in Meta Business Manager.
Without it, broadcasts to participants outside the service window fail to deliver.

## See also

- [Channels][channels-concept] — what channels are and how disabling one works
- [Disable a channel][disable]
- [Deploy your chatbot to different channels][deploy]
- [Set up WhatsApp with Meta Cloud API][whatsapp-meta]

[deploy]: ./deploy_to_different_channels.md
[disable]: ./disable_a_channel.md
[channels-concept]: ../../concepts/channels.md
[whatsapp-meta]: ./whatsapp_meta_cloud_api.md
[whatsapp-template]: ./whatsapp_meta_cloud_api.md#out-of-service-window-template-messages
