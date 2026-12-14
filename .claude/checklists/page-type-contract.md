# Page-Type Contract

| Folder | Page type | Audience | Include where relevant | Must not include | Example |
|---|---|---|---|---|---|
| `concepts/` | Concepts | End users, advanced users, developers | High-level "why"/"what" explanation, simple language, explain usefulness of features | Jargon, API instructions, code examples — link to Tech Hub for code and API, How-To for UI steps | `concepts/pipelines/state.md` |
| `how-to/` | How-To Guide | End users, advanced users, developers | Prerequisites, numbered steps (imperative verbs), prose example use cases, UI details, expected outcomes, brief common-issues list (see note 5) | Code snippets, in-depth troubleshooting/diagnostics, exhaustive edge cases — link to Tech Hub instead | `how-to/routers/llm_router.md` |
| `tech-hub/` | Tech Hub | Advanced users, developers | Code examples with expected output, API details and references, reference lists (such as supported file types, limits and channel support), in-depth troubleshooting, architecture/implementation detail, brief common-issues list (see note 5) | Repeating Concepts/How-To content — link to it instead | `tech-hub/annotations/export-format.md` |
| `tutorials/` | Tutorial | End users (first-time) | Numbered steps (imperative verbs), simple real-world application, a single successful path | Advanced features, complex config, code, API references, common pitfalls — write a How-To Guide instead | `tutorials/configure_llm_node.md` |
| `chat_widget/` | Chat Widget | Developers | Prerequisites, widget configuration, code examples, API references, troubleshooting | OCS end-user content that is not relevant to the widget | `chat_widget/reference.md` |
| `api/` | API Reference | Developers | Generated output, and a few written pages | Hand edits to generated content in `api/<version>/` | `api/getting_started_with_oauth.md` |

## Notes

1. Configuration done in the UI goes in `how-to/`; configuration that needs code or API calls goes in `tech-hub/`. Widget configuration goes in `chat_widget/`.
2. A short list needed to complete a task can stay in `how-to/`; link to the full list in `tech-hub/`.
3. Example prompts are not code. Include them where they help the reader.
4. A `concepts/` page helps the reader understand or decide: what happens and why it matters to the chatbot builder. How it works internally goes in `tech-hub/`.
5. A brief common-issues list is optional in `how-to/` and `tech-hub/` pages. In `how-to/`, keep it to a few symptom → fix bullets without diagnostics.
6. Leave OCS roles and permissions out of `how-to/` pages entirely. Access to external services (e.g. Slack workspace admin) can be included.
7. Diagrams and flowcharts (e.g. mermaid) are useful on any page type to illustrate concepts or steps.
