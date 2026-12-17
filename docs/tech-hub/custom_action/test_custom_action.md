# Custom Action Testing

Saving a Custom Action validates its OpenAPI schema, but doesn't show that your chatbot can use it.
Test the action to confirm that the chatbot calls the external service and returns the expected response.

## Prerequisite

Before testing, make sure the Custom Action is enabled for your chatbot — see [enabling actions for a chatbot](./index.md#enabling-actions-for-a-chatbot).

## How to test

1. Open your chatbot in the pipeline editor.
2. Open the chat and type a message that triggers the action.
3. Check that the response is what you expect.

The chatbot sends a request to the external service and returns the response.
The pipeline editor labels each connection with the output of the node before it, so you can see what each node passed on.

## See the request and response

Builtin [tracing](../../concepts/tracing.md#builtin-tracing) records every turn with no setup.
Open the [trace](../../concepts/tracing.md#traces-list) for the chatbot's reply to see what each node did, including each HTTP request the Custom Action made.
For details, see [Custom Action Tracing](./tracing.md).

## See also

- [Custom Actions](./index.md)
- [Custom Action Tracing](./tracing.md)
