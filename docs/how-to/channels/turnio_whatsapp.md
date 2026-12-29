# Set up WhatsApp with Turn.io

Connect a WhatsApp number to Open Chat Studio (OCS) with **Turn.io**, and optionally secure the webhook with a signing secret.
Turn.io is an alternative to Twilio or [Meta Cloud API](whatsapp_meta_cloud_api.md) as your WhatsApp provider.
A webhook is the URL where Turn.io sends participants' messages to OCS.

## Prerequisites

- A Turn.io account with an approved WhatsApp number.
- Your Turn.io **Auth Token**.

## Steps

### 1. Add your provider to OCS

1. Navigate to your **Team Settings → [Integrations](../../concepts/team/integrations/index.md)** in OCS.
2. Click **Add integration**, then choose **Turn.io** from the **Messaging** group.
3. Fill in the form:
    - **Name** — a label to identify this provider (e.g., `My Turn.io Account`).
    - **Auth Token** — from your Turn.io account.
4. Leave **Webhook HMAC Secret** blank for now.
   You can add it later, as described in [step 4](#4-optional-secure-the-webhook-with-a-signing-secret).
5. Click **Save**.

The provider is now available to use when creating channels.

### 2. Create a WhatsApp channel

Follow the [channel deployment steps](deploy_to_different_channels.md) to link a WhatsApp channel to your chatbot.
Select the Turn.io provider you just created.

### 3. Configure the webhook in Turn.io

Turn.io does not configure webhooks automatically, so do this step by hand.

1. In OCS, save the WhatsApp channel.
   OCS displays a message beginning "Use the following URL when setting up the webhook".
   Copy that URL.
2. In your Turn.io account, go to **Settings → API & Webhooks**.
3. Select **Add a webhook** and paste the URL from step 1.

!!! warning "Each chatbot has its own Turn.io webhook URL"
    A Turn.io webhook URL contains the chatbot's ID, so it works for one chatbot only.
    Copy it from that chatbot's channel in OCS.
    Do not type it out or reuse one from another chatbot.

The next step is optional and adds signature verification.

### 4. Optional: Secure the webhook with a signing secret

By default, OCS accepts any request sent to a Turn.io webhook URL without checking its source.
A signing secret lets OCS verify that inbound requests came from Turn.io.

1. In Turn.io, copy the webhook's **HMAC secret** from the same **Settings → API & Webhooks**
   screen where you added the webhook.
   If it does not have one yet, generate it there first.
2. In OCS, open **Team Settings → [Integrations](../../concepts/team/integrations/index.md)**, filter by **Messaging**, and edit your Turn.io provider.
3. Paste the same value into the **Webhook HMAC Secret** field.
4. Click **Save**.

After you save, OCS masks the secret in the form, as it does the **Auth Token**.
To change the secret, enter a new value and save again.

Once a secret is set, OCS checks the `X-Turn-Hook-Signature` header on every inbound webhook request from that provider.
OCS rejects requests with a missing or mismatched signature with a `401` and does not pass them to your chatbot.

To turn verification off, clear the **Webhook HMAC Secret** field and save.

!!! warning "Turn.io stops retrying after a 401"
    Turn.io stops retrying a message after any `4xx` response.
    If the secret in OCS does not match the one in Turn.io, affected messages are dropped.
    Check that both match before you rely on this in production.

!!! warning "One secret per OCS provider"
    The **Webhook HMAC Secret** belongs to the OCS provider, not to a webhook.
    If one provider backs several Turn.io webhooks with different secrets, only the webhook whose secret matches the one in OCS passes verification.
    For webhooks with different secrets, create a separate Turn.io provider in OCS for each.

!!! info "Status callbacks are unaffected"
    Turn.io also sends status callbacks (delivery and read receipts) to the same webhook.
    OCS filters these out before signature verification, so they always return `200`.

## Expected outcome

Your WhatsApp channel works: participants' messages reach the chatbot and it replies.
If you set a signing secret, OCS rejects requests with a missing or mismatched signature.

## Common issues

### Turn.io shows failed deliveries or has stopped retrying

- Confirm the **Webhook HMAC Secret** in OCS exactly matches the signing secret for that webhook in Turn.io.
- The field is masked after saving.
  If you are unsure of the value, set a new one on both sides.
- If you do not need signature verification, clear the **Webhook HMAC Secret** field in OCS and save.

### Messages are not reaching the chatbot

- Confirm the webhook URL in Turn.io matches the URL generated for your channel in OCS.
- Confirm the Turn.io **Auth Token** in your OCS provider settings is still valid.
- Check whether OCS has a **Webhook HMAC Secret** that Turn.io lacks or has set to a different value.
  Signature checks then fail and OCS rejects the requests.

### The webhook endpoint returns 405 or 400 responses

These are safeguards unrelated to the signing secret:

- A `405 Method Not Allowed` means a non-`POST` request reached the webhook URL, such as a browser visit.
- A `400 Bad Request` means the request body was not a valid JSON object.
  Check that you have not changed the webhook configuration in Turn.io in a way that alters the payload.

## See also

- [Messaging providers](../../concepts/team/integrations/messaging_providers.md)
- [Deploy your chatbot to different channels](deploy_to_different_channels.md)
- [Set up WhatsApp with Meta Cloud API](whatsapp_meta_cloud_api.md)
- [Channels concept](../../concepts/channels.md)
