---
title: Configure an LLM Node
description: Set up the LLM node of your first chatbot so it replies as a support assistant
---

# Configure an LLM Node

The [LLM node](../concepts/pipelines/nodes.md#llm-node) is the main component of most chatbots in Open Chat Studio.
It sends the conversation to an AI model and returns the model's reply.

In this tutorial you set up the LLM node of your chatbot as a support assistant for a company called Acme Co.
By the end, your chatbot answers questions in the role and tone you describe.

Before you start, you need:

- A chatbot with an LLM node. A chatbot created by following [Create your first chatbot](first_chatbot.md) has one.
- An [LLM provider](configure_llm_providers.md) configured for your team, so that models are available to choose from.

## Step 1: Open the LLM node

1. Open your chatbot and view the **Pipeline** workflow.
   This is the canvas where you build the chatbot's conversation flow.
2. Find the LLM node, between the input and the output.
3. Click the **Advanced** link on the LLM node to open its settings.

![The pipeline with the LLM node, showing its Advanced link.](images/edit_llm_node_settings.png)

## Step 2: Choose a model

The model is the AI that generates the replies.

1. In the settings, find the **LLM Model** dropdown.
2. Pick any model in the list.

## Step 3: Write a prompt

The [prompt](../concepts/llm.md#prompt) tells the model who it is and how to respond.
It is the most important setting on the node.

1. In the settings, find the **Prompt** field.
2. Replace the text in the field with this prompt:

    ```text
    You are a friendly support assistant for Acme Co.
    Answer questions about our products clearly and concisely.
    If you don't know an answer, say so and suggest contacting support@acme.co.
    ```

The prompt states the role, the tone and what to do when the model is unsure.

## Step 4: Save and test

1. Click the **x** on the node settings to close the dialog and save your changes.
2. Click the purple play button at the top left of the pipeline to open a chat window, and send the message "What can you help me with?".
3. Check that the reply describes a support assistant for Acme Co.

![The chat window showing a reply from a support assistant for Acme Co.](images/test_llm_node.png)

Your chatbot now replies in the role and tone from your prompt.

## Next steps

You have a working LLM node.

Create a version so participants keep a stable experience while you continue editing.
See [Creating and Publishing Chatbot Versions](versioning_steps.md).

To change how the node behaves, see:

- [Choose an LLM Model](../how-to/chatbots/choose_llm_model.md)
- [Adjust LLM Node Model Parameters](../how-to/chatbots/adjust_llm_node_model_parameters.md)
- [Prompt Variables](../concepts/prompt_variables.md), to add information about the participant to the prompt
- [Conversation History](../concepts/pipelines/history.md), to control what the model remembers
- [Tag a Node's Output Messages](../how-to/chatbots/tag_node_output.md), to label the node's replies
