# Open Chat Studio Widget

The Open Chat Studio Widget is a customizable chat component that you embed directly into any website. It gives your users a conversational interface powered by your OCS chatbot, without requiring them to visit a separate page.

## Features

- **Easy Integration**: Add to any website with just a few lines of code
- **Flexible Embedding**: Choose between widget component or iframe methods
- **Custom Styling**: Match your brand with CSS variables, and choose a light or dark theme
- **Welcome Messages**: Greet users with personalized messages
- **Starter Questions**: Guide users with pre-defined clickable questions
- **File Uploads**: Allow users to attach files to their messages
- **Read-Only Mode**: Pause conversations without removing the widget from the page
- **Banner Notices**: Show an always-visible notice for outages, hours, or announcements
- **Responsive Design**: Works seamlessly across desktop and mobile devices

<div class="grid cards" markdown>

-   :octicons-gear-16:{ .lg .middle } [View the reference docs](reference.md)
-   :octicons-list-unordered-16:{ .lg .middle } [Changelog and upgrade info](changelog.md)

</div>

## Getting Started

Before embedding, you must [create a chatbot in Open Chat Studio](../tutorials/first_chatbot.md).

1. Add the widget script to your site's `<head>` section:

      ```html
      <script type='module' src='https://unpkg.com/open-chat-studio-widget@{LATEST_VERSION_NUMBER}/dist/open-chat-studio-widget/open-chat-studio-widget.esm.js' async></script>
      ```

      Go to https://www.npmjs.com/package/open-chat-studio-widget to get the latest version number.

2. Getting the Embed Code

      1. **Log in** to Open Chat Studio.
      2. Navigate to the **Chatbot** you wish to embed.
      3. Click on the :material-plus: (plus) icon and select **Chat Widget & API** from the dropdown.
      4. Enter a name and the domains where the widget may be embedded, then click **Create**.

         Add each domain as a chip: type it and press **Enter**, click **Add**, or paste a comma-separated list.
         Select **Allow all domains** to disable the domain input and allow embedding on any site.

      After you create the channel, the dialog opens on the **Embed & API** tab.
      This tab shows the chatbot ID, the embed token, and the embed script tag as code.
      Copy the chatbot ID and embed token for manual setup, or use the copy button on the script tag to copy a configured HTML snippet.

      To change the channel later, open it again.
      The dialog opens on the **Settings** tab, which has every editable field.
      The **Embed & API** tab shows the minimum widget version and the last version your site reported.
      If your site runs an out-of-date widget, a pill on the tab row says so and opens **Embed & API**.

      !!! note
          The embed code is built from the saved credential.
          If you change the credential on **Settings**, the code and copy button are hidden, and the dialog shows "Save to update the embed code", until you save.

3. Insert the widget where you want the chat button.

      The embed code snippet should look something like this:

      ```html
      <open-chat-studio-widget
        visible="false"
        chatbot-id="{CHATBOT_ID}"
        embed-key="{EMBED_KEY}"
        button-text="Let's Chat"
        position="right"
        expanded="false">
      </open-chat-studio-widget>
      ```

!!! note "Embed Key Required"
    The `embed-key` parameter is required for all embedded widget channels. If you are upgrading from a previous version, you must create a new Embedded Widget channel (following the steps above) to obtain your embed key.

## Test the Chatbot

1. Open your website in a web browser.
2. Ensure the chatbot appears and functions as expected.
3. Try sending a message to confirm it responds correctly.

## Troubleshooting

If the chatbot does not appear:

- Ensure you copied and pasted the embed code correctly.
- Clear your browser cache and refresh the page.
- Check that your website allows embedding external scripts.
