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

Builtin [tracing](../../concepts/tracing.md#builtin-tracing) records every turn with no setup.

1. Open the [trace](../../concepts/tracing.md#traces-list) for the chatbot's reply to see what each node did, including each HTTP request the Custom Action made.
2. For details, see [Custom Action Tracing](./tracing.md).

## See also

- [Custom Actions](./index.md)
