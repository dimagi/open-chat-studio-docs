# Custom Action Testing

Saving a Custom Action validates its OpenAPI schema, but doesn't show that your chatbot can use it.
Test the action to confirm that the chatbot calls the external service and returns the expected response.

## Prerequisite

Before testing, make sure the Custom Action is enabled for your chatbot — see [enabling actions for a chatbot](./index.md#enabling-actions-for-a-chatbot).

## How to test

To test the Custom Action, open a chat with your chatbot and type a message that triggers the action.
The chatbot will make a request to the external service and return the response to you.

To see more detail about the request and response, open the [trace](./tracing.md) for the chatbot's reply.

## See also

- [Custom Actions](./index.md)
- [Custom Action Tracing](./tracing.md)
