# Page-Type Contract

| Folder | Page type | Audience | Example |
|---|---|---|---|
| `concepts/` | Concepts | End users, advanced users, developers | `concepts/pipelines/state.md` |
| `how-to/` | How-To Guide | End users, advanced users, developers | `how-to/routers/llm_router.md` |
| `tech-hub/` | Tech Hub | Advanced users, developers | `tech-hub/annotations/export-format.md` |
| `tutorials/` | Tutorial | End users (first-time) | `tutorials/configure_llm_node.md` |
| `chat_widget/` | Chat Widget | Developers | `chat_widget/reference.md` |
| `api/` | API Reference | Developers | `api/getting_started_with_oauth.md` |

## Concepts (`concepts/`)

Include where relevant:

- High-level "why"/"what" explanation
- Simple language
- Explanation of why a feature is useful
- Use cases: when to use the feature, with a short example scenario

Must not include:

- Technical terms that the page neither explains nor links to
- API instructions — link to Tech Hub
- Code examples — link to Tech Hub
- UI steps — link to How-To

Notes:

- A page helps the reader understand or decide: what happens, when to use it and why it matters to the chatbot builder. How it works internally goes in `tech-hub/`.
- A page names a field or option only to say why it matters, with one sentence and a link. Lists of options or settings, such as template variables, field types or schemas, go in `how-to/` or `tech-hub/`.

## How-To Guide (`how-to/`)

Include where relevant:

- Prerequisites
- Numbered steps (imperative verbs)
- One or two sentences on when to use the task, linking to the Concepts page for use cases
- UI details
- Expected outcomes
- Brief common-issues list

Must not include:

- Code snippets
- In-depth troubleshooting/diagnostics, such as more than one fix per symptom — link to Tech Hub instead
- Edge cases that affect a minority of readers — link to Tech Hub instead

Notes:

- New and rewritten pages use the headings `Prerequisites`, `Steps` and `Expected outcome`, then any topic sections, then `Common issues` and `See also` last. Leave out a heading that has no content. Other existing pages need no heading change.
- A short list needed to complete a task can stay in `how-to/`; link to the full list in `tech-hub/`.
- Put short reference lists a step needs under their own heading, collapsed with `???`, and link to the Tech Hub page for the full rules.
- Split a step into numbered sub-steps when it names more than about three UI controls, and mark optional steps "Optional:".
- The common-issues list is optional. Keep it to a few symptom → fix bullets without diagnostics.
- Leave OCS roles and permissions out entirely. Access to external services (e.g. Slack workspace admin) can be included.

## Tech Hub (`tech-hub/`)

Include where relevant:

- Code examples with expected output
- API details and references
- Reference lists, such as supported file types, limits and channel support
- In-depth troubleshooting
- Architecture/implementation detail
- Brief common-issues list

Must not include:

- Time-relative wording that goes stale when the code changes, such as "currently", "not yet" and "new in". State the behavior as a fact instead.
- Repeating Concepts/How-To content — link to it instead

## Tutorial (`tutorials/`)

Include where relevant:

- Numbered steps (imperative verbs)
- Simple real-world application
- A screenshot where the reader must find a control for the first time, and one of the expected result. Keep them few.
- A single successful path. Steps marked "Optional:" and one skip-ahead for a step the reader may already have done are allowed.

Must not include:

- Advanced features or complex config. Optional steps are allowed if each is a single simple UI setting.
- Code. Fenced example prompts are allowed.
- API references
- Common pitfalls

Write a How-To Guide instead of including these.

## Chat Widget (`chat_widget/`)

Include where relevant:

- Prerequisites
- Widget configuration
- Code examples
- API references
- Troubleshooting

Must not include:

- OCS end-user content that is not relevant to the widget

## API Reference (`api/`)

Include where relevant:

- Generated reference
- A few written guides

Must not include:

- Hand edits to `docs/api/<version>/` or the version list in `docs/api/index.md`; the `update-api-docs` workflow generates them

## Tutorial or How-To?

- Tutorial: the reader is new, follows one fixed scenario and ends with something they built. The page is named for the thing built, such as "Create your first chatbot".
- How-To: the reader knows what they want and makes choices to reach their goal. The page is named for the task, such as "Configure an LLM Router".
- If the steps of a page have options, branches or links to other pages for choices, it is a How-To. Optional steps and one skip-ahead in a tutorial do not count as branches. Links to How-To pages under "Next steps" are fine.

## All page types

- Configuration done in the UI goes in `how-to/`; configuration that needs code or API calls goes in `tech-hub/`. Widget configuration goes in `chat_widget/`.
- Example prompts are not code. Include them where they help the reader.
- Diagrams and flowcharts (e.g. mermaid) are useful to illustrate concepts or steps.
