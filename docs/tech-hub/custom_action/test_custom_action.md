# Custom Action Testing

Saving a Custom Action validates its OpenAPI schema, but doesn't show that your chatbot can use it.
Test the action to confirm that the chatbot calls the external service and returns the expected response.

## Prerequisite

Before testing, make sure the Custom Action is enabled for your chatbot — see [enabling actions for a chatbot](./index.md#enabling-actions-for-a-chatbot).

## How to test

1. Open your chatbot in the pipeline editor.
2. Select the play button at the top left of the editor.
   The **Send test message** window opens.
3. Type a message that triggers the action and select **Send**.
4. Check that the response is what you expect.

The chatbot sends a request to the external service and returns the response.

## See the request and response

The **Send test message** window shows only the chatbot's final reply.
To check the request the Custom Action sent to the external service, open the trace for that turn.
Open Chat Studio records a trace for every turn, so you don't need to set anything up.

1. Select **Traces** under **Chatbots** in the navigation menu.
2. Find the trace for your test message and open it.
3. Open the **Custom Action Requests** section.

This section lists each HTTP request the Custom Action made, with its status, URL and response.
See [Custom Action Tracing](./tracing.md) for what each field shows and how credentials are redacted.
For other ways to reach a trace, see [Traces List](../../concepts/tracing.md#traces-list).

## See also

- [Custom Actions](./index.md)
- [Custom Action Tracing](./tracing.md)
