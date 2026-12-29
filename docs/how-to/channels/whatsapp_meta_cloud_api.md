# Set up WhatsApp with Meta Cloud API

Connect a WhatsApp number to Open Chat Studio (OCS) with the **Meta Cloud API**.
This is an alternative to Twilio or [Turn.io](turnio_whatsapp.md) as your WhatsApp provider.
Choose it to connect directly to the WhatsApp Business Platform, with no third-party intermediary.
A webhook is the URL where WhatsApp sends participants' messages to OCS.

Setting up a WhatsApp channel via Meta Cloud API involves four main stages:

1. [Create a Meta Business Portfolio and add your phone number](#1-create-a-meta-business-portfolio-and-add-your-phone-number)
2. [Create a Meta App with the WhatsApp use case](#2-create-a-meta-app-with-the-whatsapp-use-case)
3. [Add your provider to OCS](#3-add-your-provider-to-ocs)
4. [Configure the webhook in your Meta App](#4-configure-the-webhook-in-your-meta-app)

## Prerequisites

- A Meta Business Portfolio (formerly Meta Business Manager)
- A phone number to register with WhatsApp (must not already be active on WhatsApp)
- A tool for making API calls, such as cURL or Postman

## Steps

### 1. Create a Meta Business Portfolio and add your phone number

#### Enable two-factor authentication

Log in to [Meta Business Manager](https://business.facebook.com) and enable two-factor authentication (2FA) in the **Security Center**.

!!! warning "Required step"
    Two-factor authentication must be enabled before you can register a phone number or generate system user access tokens.

#### Create a system user and generate an access token

Follow the [Meta documentation on admin system users](https://developers.facebook.com/documentation/business-messaging/whatsapp/access-tokens#admin-system-users) to create a system user and generate an access token.

When generating the token, grant at minimum these permissions:

- `whatsapp_business_messaging`
- `whatsapp_business_management`

Copy and securely store the generated token — this is your **System User Access Token**.

!!! warning "Token expiry"
    A token can expire after a fixed duration or never.
    Use a non-expiring token in production to avoid service interruptions.

#### Add and register your phone number

1. Open **WhatsApp Manager** in your Business Portfolio.
2. Click **Add Phone Number** and follow the prompts to add your number.
3. Note the **Phone Number ID** displayed for your number — you will need this later.
4. Verify ownership of the number using the one-time code sent by Meta.
5. Wait for your **display name** to be verified by Meta before proceeding.

    !!! info "Display name verification"
        Display name verification typically takes 2–3 hours.
        You cannot complete the registration step until this is approved.

6. While you wait, go to your [system user page](https://business.facebook.com/settings/system-users).
   Click **Add Assets**, select **WhatsApp Accounts**, choose the new WhatsApp Business Account, and enable the **Phone numbers view and manage** permission.
   The system user's access token needs this permission to register the phone number in the next step.

    !!! tip "Permission can be removed after registration"
        Once registration is complete, you can remove this permission from the system user.

7. Once your display name is verified, register your number with a `POST` request to the `/register` endpoint.
   Replace `<PHONE_NUMBER_ID>` and `<SYSTEM_USER_ACCESS_TOKEN>` with your values:

```bash
curl -X POST \
  "https://graph.facebook.com/v18.0/<PHONE_NUMBER_ID>/register" \
  -H "Authorization: Bearer <SYSTEM_USER_ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"messaging_product": "whatsapp", "pin": "<YOUR_2FA_PIN>"}'
```

!!! tip "Using Postman"
    You can make this call in [Postman](https://www.postman.com/) instead of cURL.
    Import the request above and set your credentials as environment variables.

!!! info "Reference"
    See the [Meta documentation on registering a business phone number](https://developers.facebook.com/documentation/business-messaging/whatsapp/business-phone-numbers/registration) for full details.

### 2. Create a Meta App with the WhatsApp use case

1. Follow the [Meta WhatsApp get-started guide](https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started) to create a new Meta App.
2. When prompted to select a use case, choose **WhatsApp**.
3. Link the app to your Business Portfolio.
4. Once the app is created, navigate to **App Settings** > **Basic** and note the following values:
    - **App ID**
    - **App Secret** — click **Show** to reveal it and store it securely.

### 3. Add your provider to OCS

Before connecting OCS to Meta, configure a messaging provider in OCS.
Gather these values:

| Value | Where to find it |
|---|---|
| `WhatsApp Business Account ID` | In **Business Settings** > **Accounts** > **WhatsApp Accounts**, select your account and copy the **Account ID** |
| `App Secret` | **Meta App** > **App Settings** > **Basic** > **App Secret** |
| `Webhook Verify Token` | A random string you generate yourself (see note below) |
| `System User Access Token` | Generated in [Step 1](#create-a-system-user-and-generate-an-access-token) |

!!! tip "Generating a webhook verify token"
    The `Webhook Verify Token` is a secret string you create, such as a UUID.
    Keep a copy for configuring the webhook in Step 4.

To add the provider in OCS:

1. Navigate to your **Team Settings → [Integrations](../../concepts/team/integrations/index.md)** in OCS.
2. Click **Add integration**, then choose **Meta Cloud API** from the **Messaging** group.
3. Fill in the form with the values gathered above:
    - **Name** — a label to identify this provider (e.g., `My WhatsApp Business`)
    - **WhatsApp Business Account ID**
    - **System User Access Token**
    - **App Secret**
    - **Webhook Verify Token**
    - **Template Language Code** — the language code for the out-of-service-window template (defaults to `en`; see [Out-of-service-window template messages](#out-of-service-window-template-messages) below)
4. Click **Save**.

The provider is now available to use when creating channels.

#### Create a WhatsApp channel on your chatbot

1. Navigate to the **Chatbot** you want to deploy to WhatsApp.
2. Click the :material-plus: (plus) icon and select **WhatsApp**.
3. In the **Messaging Provider** field, select the Meta Cloud API provider you just created.
4. Enter the **WhatsApp phone number** for your WhatsApp Business Account, with the country code, for example `+12025550123`.
5. Click **Create**.

OCS validates the phone number against your WhatsApp Business Account and stores the phone number ID.
If validation fails, check that:

- The phone number is registered under the **WhatsApp Business Account ID** you provided.
- The **System User Access Token** has the required permissions.

### 4. Configure the webhook in your Meta App

!!! warning "Order matters"
    Configure the webhook in Meta only after you save the messaging provider in OCS.
    Meta verifies the webhook immediately, and OCS needs the provider to exist to respond.

OCS uses a **single global webhook endpoint** for all Meta Cloud API channels:

```uri
https://openchatstudio.com/api/channels/meta/incoming_message
```

!!! info "Global endpoint"
    Twilio and Turn.io give each channel its own webhook URL, but all Meta Cloud API channels share this endpoint.
    OCS routes incoming messages to the right chatbot by the receiving phone number.

To configure the webhook:

1. Open your Meta App in the [Meta Developer Portal](https://developers.facebook.com/).
2. In the left sidebar, navigate to **WhatsApp** > **Configuration**.
3. Under **Webhook**, click **Edit**.
4. Enter the following values:

    | Field | Value |
    |---|---|
    | Callback URL | `https://openchatstudio.com/api/channels/meta/incoming_message` |
    | Verify Token | The `Webhook Verify Token` you created in Step 3 |

5. Click **Verify and Save**.
   Meta sends OCS a verification request to confirm the token matches.
6. Once verified, subscribe to the **`messages`** webhook field so Meta forwards incoming messages to OCS.

!!! info "Reference"
    See the [Meta documentation on configuring webhooks](https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/create-webhook-endpoint#configure-webhooks) for detailed instructions.

!!! warning "Webhook verification"
    If verification fails, check that the `Webhook Verify Token` in the Meta portal exactly matches the value in your OCS provider.

!!! warning "Self-hosted instances"
    On a self-hosted instance, replace `https://openchatstudio.com` with your own domain.
    The path `/api/channels/meta/incoming_message` stays the same.

#### Test the channel

Once the webhook is verified and subscribed, the provider is ready.

1. Send a WhatsApp message from a personal account to the business number.
2. The chatbot should respond within a few seconds.
3. If it does not, see [Common issues](#common-issues).

## Expected outcome

The chatbot replies to WhatsApp messages sent to the business number.

## Supported media types

The Meta Cloud API integration sends and receives media messages as well as text.
When a participant sends an image or document, OCS downloads it, links it to the conversation, and passes it to the LLM.
No extra configuration is required.

The following media types are accepted:

| Media type | Accepted formats | Maximum file size |
|---|---|---|
| Image | JPG, PNG, WEBP | 5 MB |
| Video | MP4, 3GP | 16 MB |
| Audio | AAC, MP4, MPEG, AMR, OGG | 16 MB |
| Document | PDF, DOC, DOCX, XLS, XLSX, PPT, PPTX, TXT | 100 MB |

!!! warning "Size limits are enforced before sending"
    OCS rejects files over the size limit for their type before sending.
    Keep media attached to chatbot responses within these limits to avoid delivery failures.

## Out-of-service-window template messages

### What is the 24-hour service window?

When a participant messages your business number, a **24-hour service window** opens.
During that window, your chatbot can reply freely.
After 24 hours without a participant message, the window closes and the WhatsApp API rejects outbound messages.

Without a fallback, OCS silently drops a reply sent outside the window.
The out-of-service-window template feature sends a pre-approved WhatsApp message template instead.

!!! info "Automatic fallback"
    The fallback needs no toggle.
    When the window has expired, OCS tries to send the template in place of the original message.
    If the template does not exist in Meta, the attempt fails without interrupting service.

### Voice message fallback chain

If a voice message fails because the window has expired, OCS first sends the content as text.
If the text also fails, the template fallback applies.
The template therefore covers both text and voice replies.

### Create the required template in Meta Business Manager

The fallback works only after you create a WhatsApp message template in your Meta Business account.
Meta must review and approve the template before OCS can send it.

1. Go to [business.facebook.com](https://business.facebook.com) and find where to manage your WhatsApp message templates.
2. Create a new template with the following required settings:

    | Setting | Required value |
    |---|---|
    | Category | **Utility** (recommended) or **Marketing** |
    | Template name | `new_bot_message` |
    | Language | Select the language that matches your **Template Language Code** in OCS |

3. In the **Body** section, add a single text variable named `bot_message`.
   OCS replaces it with the chatbot's message when sending.

4. Submit the template and wait for Meta to approve it.

!!! warning "Template name and variable must match exactly"
    The template name must be exactly `new_bot_message`, with a single text variable named `bot_message`.
    OCS finds the template by name and passes the message through this variable.
    If either differs, the fallback does not work.

!!! warning "Template approval required"
    OCS cannot use the template until Meta approves it.
    Approval usually takes a few minutes to a few hours, but can take longer.
    Until then, the fallback fails silently.

### Message formatting

Meta rejects template sends when `bot_message` contains line breaks, tabs, or long runs of spaces.
OCS therefore collapses each run of whitespace in the chatbot's message to a single space.
A multi-paragraph reply arrives as one paragraph when sent as a fallback template message.

Only the `bot_message` text is flattened.
The approved template's static text keeps its line breaks.

### Character limits

| Element | Limit |
|---|---|
| Template static text | 100 characters |
| Dynamic message content (`bot_message`) | 974 characters |

OCS flattens whitespace before it checks the limit, so the limit applies to the text Meta receives.
If the message exceeds 974 characters, OCS splits it at word boundaries and sends several template messages.

### Set the template language code in OCS

The **Template Language Code** field in the provider form sets which language variant of `new_bot_message` OCS uses.

- The default is `en` (English).
- Set it to the language you chose when creating the template in Meta Business Manager.
- Common codes include `en_US`, `es`, `fr` and `pt_BR`.
  For the full list, see the [Meta locale codes reference](https://developers.facebook.com/docs/whatsapp/api/messages/message-templates#supported-languages).

To update the language code:

1. Navigate to **Team Settings → [Integrations](../../concepts/team/integrations/index.md)** in OCS and filter by **Messaging**.
2. Click **Edit** on your Meta Cloud API provider.
3. Update the **Template Language Code** field.
4. Click **Save**.

## Common issues

### The webhook verification failed

- Confirm that the **Webhook Verify Token** in Open Chat Studio and in the Meta App dashboard are identical (exact case match).
- Confirm that the webhook URL is reachable from the internet.
  On a self-hosted instance, ensure your server is publicly accessible and TLS is configured.

### Messages are not reaching the chatbot

- In your Meta App dashboard, go to **WhatsApp** > **Configuration** and confirm the `messages` webhook field is subscribed.
- Check that the phone number entered during channel creation matches exactly the number registered in your WhatsApp Business Account, including the country code.
- Confirm the **System User Access Token** has not expired.

### The `/register` API call returned an authorization error

This is almost always caused by the system user's access token not having permission to manage the WhatsApp Business Account's phone numbers.

- In [Meta Business Settings](https://business.facebook.com/settings), go to **Users** > **System Users** and select your system user.
- Confirm that your WhatsApp Business Account appears under the system user's assigned assets.
- Confirm that the **Phone numbers view and manage** permission is enabled for that asset.
- If the asset is missing, click **Add Assets**, select **WhatsApp Accounts**, choose the correct account, enable the permission, and save.
- Generate a new access token for the system user after updating permissions.

### Phone number validation failed during channel creation

- Verify that the phone number is registered under the **WhatsApp Business Account ID** you provided.
- Verify that the **System User Access Token** has the `whatsapp_business_management` permission.
- Confirm there are no typos in the **WhatsApp Business Account ID** or **System User Access Token** fields.

### Messages are delivered but the chatbot does not respond

- Confirm the chatbot is active and has a working LLM provider configured.
- Check that the channel is linked to the correct chatbot.
- Check the **Webhook Logs** in your Meta App dashboard to see whether delivery attempts are succeeding or returning errors.

### The out-of-service-window template message is not being sent

If the chatbot is not reaching participants after the 24-hour service window expires:

- Confirm that the template named `ocs_out_of_service_window` exists in your Meta Business account under **WhatsApp Manager** > **Account tools** > **Message templates**.
- Confirm the template status is **Approved**. Templates that are pending review or that have been rejected cannot be sent.
- Confirm that the **Template Language Code** in your OCS provider settings matches the language of the approved template exactly (for example, `en` vs `en_US`).
- Confirm that the template body variable is named `{{1}}` and that the static text surrounding it does not exceed 100 characters.
- If the template was recently approved, wait a few minutes and try again — there may be a short propagation delay.

## See also

- [Messaging providers](../../concepts/team/integrations/messaging_providers.md)
- [Deploy your chatbot to different channels](deploy_to_different_channels.md)
- [Broadcast messages](broadcast_message.md)
- [Meta WhatsApp Business Platform documentation](https://developers.facebook.com/docs/whatsapp/cloud-api)
