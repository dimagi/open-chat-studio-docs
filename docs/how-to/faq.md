# Frequently Asked Questions

## How can I control feature rollouts for my team?
Team Admins can turn experimental features on or off for the whole team from the **Feature Flags** page in Team Settings.
See [Feature Flags](../concepts/team/feature_flags.md) for what the page shows and how flags work.

## Will an OCS update change how my LLM Router routes?

No.
OCS may improve the wording of the [**Standard** prompt](routers/llm_router.md#choose-a-prompt-mode) in a later release, but your router keeps its current wording.

When newer wording is available, the router node shows **Switch to latest**.
To move to it:

1. Select **Preview generated prompt** and compare the current and new prompts.
2. Select **Switch to latest**.
3. Test each path with sample messages.
4. [Publish a new chatbot version](../tutorials/versioning_steps.md).

## How do I switch an existing LLM Router to the Standard prompt mode?

Switching to **Standard** changes how the router decides.
It uses the generated prompt, and ignores any rules you wrote in **Prompt**.
OCS keeps that text, but only uses it in **Custom (Advanced)**.

Before you publish the change:

1. Copy each category's description from **Prompt** into the box under its output keyword.
2. Set **Prompt Mode** to **Standard**.
3. Add your other rules, such as tie-breaks and example messages, to **Additional Context**.
4. Select **Preview generated prompt** and check that no rule is missing.
   If your rules conflict with the generated ones, set **Prompt Mode** back to **Custom (Advanced)**.
5. Test each path with sample messages.
6. [Publish a new chatbot version](../tutorials/versioning_steps.md).
