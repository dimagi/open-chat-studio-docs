# Deploy your chatbot to different channels

A channel is the platform where participants chat with your chatbot, such as Telegram, WhatsApp or Slack.
Link a channel so participants can reach the chatbot where they already are.
See [Channels](../../concepts/channels.md) for what each channel offers.

## Steps

1. Navigate to the **Chatbot** you want to link to a channel.
2. Click the :material-plus: (plus) icon and select the [channel][2] from the dropdown.
   If the channel is not listed, see [Common issues](#common-issues).
3. Complete the form and click **Create**.
4. Follow the guide below to get the required information for your selected channel.

## Expected outcome

The channel is linked to your chatbot and appears in its channel list.

## Supported channels

- [Web Embedded Widget](#web) — built-in chat interface, no setup required
- [Public Link](#public-link) — hosted chat page, no embedding required
- [Telegram](#telegram)
- [WhatsApp](#whatsapp) — Twilio, Turn.io, or [Meta Cloud API](#meta-cloud-api)
- [Facebook Messenger](#facebook-messenger)
- [Slack](#slack)
- [Email](#email)
- [SureAdhere Mobile App](#sureadhere-for-secure-in-app-messaging)
- [API](#api) — programmatic access, no setup required

Once a channel is linked, you can [temporarily disable it][disable] without deleting its configuration.

## Web

The web channel is OCS's built-in chat interface.
It is enabled by default for every chatbot, so there is no provider to configure and nothing to link.
To embed it on your own website, use the [chat widget][chat-widget].

## Public link

A public link gives your chatbot its own hosted chat page.
Share the link and anyone can chat, with no embedding required.

See the [public link setup guide][public-link] for how to add one, share and regenerate the link, and troubleshoot common issues.

## Telegram

1. Follow [this guide][1] to create a Telegram chatbot.
2. Copy the chatbot token and paste it into the form on OCS.
   It looks something like this: `4839574812:AAFD39kkdpWt3ywyRZergyOLMaJhac60qc`.

!!! info "Note"

    Consider disabling group joins for your chatbot.
    A Telegram chatbot is public, so anyone can add it to a group, which could result in significant costs.
    To disable group joins, use the [setjoingroups][5] setting in BotFather.

## WhatsApp

Open Chat Studio supports multiple WhatsApp providers.
Choose the section that matches the provider you have configured.

### Twilio

When you create or edit a WhatsApp channel with a Twilio provider, Open Chat Studio configures the webhook in your Twilio messaging service automatically.
Deleting the channel clears the webhook.
You do not need to copy or paste a webhook URL.

!!! info "Sandbox numbers and other exceptions"

    Automatic webhook configuration does not work for Twilio sandbox numbers or when OCS cannot reach the Twilio API.
    If it fails, OCS displays manual setup instructions.
    Follow the [Twilio webhook configuration guide][3] and enter this webhook URL in your messaging service settings:

    `https://openchatstudio.com/channels/whatsapp/incoming_message`

### Turn.io

Turn.io does not configure webhooks automatically.
Set up the webhook by hand and paste the signing secret back into Open Chat Studio.

1. In Open Chat Studio, save the WhatsApp channel.
   OCS displays a message beginning "Use the following URL when setting up the webhook".
   Copy that URL.
2. In your Turn.io account, go to **Settings → API & Webhooks**.
3. Select **Add a webhook** and paste the URL from step 1.
4. Copy the webhook's **HMAC secret** from the same Turn.io screen.
   If it does not have one yet, generate it there first.
5. Back in Open Chat Studio, go to **Team Settings → [Integrations](../../concepts/team/integrations/index.md)** and filter by **Messaging**.
   Edit the Turn.io provider, paste the value into **Webhook HMAC Secret**, and save.
6. Send a test message on WhatsApp and confirm the chatbot replies.

!!! warning "Each chatbot has its own Turn.io webhook URL"

    A Turn.io webhook URL contains the chatbot's ID, so it works for one chatbot only.
    Copy it from that chatbot's channel in OCS.
    Do not type it out or reuse one from another chatbot.

!!! info "The HMAC secret is optional, but leaving it blank leaves the webhook unauthenticated"

    When the secret is set, OCS verifies the signature on every incoming webhook and rejects a mismatch with a `401`.
    When it is blank, the signature is not checked, so anyone who knows the URL can send messages to your chatbot.
    Set it as soon as Turn.io is configured to sign.

    Verification applies from the next request, so do step 6 straight away.
    Turn.io stops retrying after a `4xx`, so a mismatched secret loses messages.
    If messages stop arriving, clear the **Webhook HMAC Secret** field and save.
    Delivery resumes while you re-check the value in Turn.io.

See the [Turn.io setup guide][turnio] for provider setup and troubleshooting.

### Meta Cloud API

Meta Cloud API connects your chatbot directly to the WhatsApp Business Platform, with no third-party intermediary.
Setup requires a Meta for Developers account and a WhatsApp Business Account.
See the [Meta Cloud API setup guide][meta] for the steps.

## Facebook Messenger

!!! info "Note"
    This section assumes you have a Facebook page and a Twilio account with that page linked.
    If not, follow [this guide][4] first.

1. Add the ID of your Facebook page.
2. After you submit the form, OCS shows a webhook URL.
   Copy it.
3. In your provider's settings, configure the webhook with this URL.
   For Twilio, edit your Facebook page settings and paste the URL into the **Webhook URL for incoming messages** field.

## Slack

The Slack channel lets participants interact with your chatbot from Slack, either in specific channels, via keyword matching, or by mentioning the chatbot workspace-wide.

See the [Slack channel guide](deploy_slack_channel.md) for prerequisites, configuration options, and how chatbot mentions work.

## Email

The email channel lets participants interact with your chatbot by sending and receiving emails, including routing, thread continuity, and file attachments.

See the [Email channel guide](deploy_email_channel.md) for full setup and configuration details.

## SureAdhere for secure in-app messaging

1. Enter the **Tenant ID** you received when you set up your SureAdhere account.
2. After you submit the form, OCS shows a webhook URL.
   Copy it.
3. In your provider's settings, configure the webhook with this URL.

## API

Every chatbot is also reachable through the OCS [APIs][api].
Use them to integrate with third-party systems or build custom front ends.

## Common issues

- **The channel you want is not shown in the dropdown.**
  You may need to [configure a messaging provider][6] for the platform before you can select it from the dropdown.
  Not all channels require a messaging provider.

## See also

- [Disable a channel][disable]
- [Send a broadcast message](broadcast_message.md)
- [Messaging providers](../../concepts/team/integrations/messaging_providers.md)
- [Channels concept](../../concepts/channels.md)

[1]: https://core.telegram.org/bots#how-do-i-create-a-bot
[2]: ../../concepts/team/integrations/messaging_providers.md
[3]: https://www.twilio.com/docs/WhatsApp/api#configuring-inbound-message-webhooks
[4]: https://www.twilio.com/docs/conversations/Facebook-messenger#setting-up-the-Facebook-messenger-channel
[5]: https://core.Telegram.org/bots/features#:~:text=/setjoingroups%20%E2%80%93%20toggle%20whether%20your%20bot%20can%20be%20added%20to%20groups%20or%20not.%20All%20bots%20must%20be%20able%20to%20process%20direct%20messages%2C%20but%20if%20your%20bot%20was%20not%20designed%20to%20work%20in%20groups%2C%20you%20can%20disable%20this.
[6]: ../../tutorials/configure_msg_providers.md
[api]: ../../tech-hub/api_access.md
[disable]: ./disable_a_channel.md
[meta]: ./whatsapp_meta_cloud_api.md
[turnio]: ./turnio_whatsapp.md
[chat-widget]: ../../chat_widget/index.md
[public-link]: ./deploy_public_link_channel.md
