# Open Chat Studio Documentation

[![OCS Logo](docs/assets/logo.png)](https://github.com/dimagi/open-chat-studio)

This repository contains the **user documentation** for [Open Chat Studio](https://github.com/dimagi/open-chat-studio) (OCS), published at [docs.openchatstudio.com](https://docs.openchatstudio.com/).

OCS is a platform for building, deploying, and evaluating AI-powered chat applications. It provides tools for working with various LLMs (Large Language Models), creating chatbots, managing conversations, and integrating with different messaging platforms.

## How the docs stay up to date

Much of this repo is updated by automation: changelog entries, the API reference, and docs updates that follow code changes. OCS uses a Docs-as-Code + LLM Augmentation approach: the docs are markdown in git and go through pull requests like code.

- When a code PR merges in the [OCS repo](https://github.com/dimagi/open-chat-studio), a workflow here has Claude draft a changelog entry and any needed docs updates. It opens a PR assigned to the code PR's author for review.
- Each week, another workflow drafts a [GitHub release](https://github.com/dimagi/open-chat-studio-docs/releases) from the new changelog entries. A person reviews and publishes it.

For the reasoning and the developer's part, see the [user documentation and changelog process](https://developers.openchatstudio.com/developer_guides/user_docs/), [changelog automation](https://developers.openchatstudio.com/developer_guides/user_docs/changelog_automation/) and [weekly release notes](https://developers.openchatstudio.com/developer_guides/user_docs/release_notes/).

## Where to start

### Contributing documentation by hand

Manual edits are for changes the automation does not cover: corrections, restructuring, new tutorials or concepts, and changes when the automation did not fire or cannot run (for example, on a fork).

#### Guidelines to read first

- [Contributing to user docs](https://developers.openchatstudio.com/contributing/user_docs/) covers page types, writing guidance, and how to rename pages safely. If OCS links to a page or heading you rename or move, also update `DOCUMENTATION_LINKS` in `config/settings.py` in the OCS repo.
- [AGENTS.md](AGENTS.md) covers the page type conventions, writing style, commands and [branch workflow](AGENTS.md#branch-workflow), including which base branch to use for chat widget docs and why widget and non-widget changes go in separate PRs.
- The [Zensical documentation](https://zensical.org/docs/authoring/markdown/) covers markdown features.

#### Changelog and automation

- Manual changelog edits are fine. Match the existing style in `docs/changelog.md`; the entry format is in [AGENTS.md](AGENTS.md#changelog).
- If the automation missed an OCS PR, re-run it from GitHub Actions. Steps are in the [changelog automation guide](https://developers.openchatstudio.com/developer_guides/user_docs/changelog_automation/).

#### Generated content

- Don't edit `docs/api/`. It is generated from the OCS OpenAPI schema (see the [REST API docs](https://www.openchatstudio.com/api/docs/)) by `src/ocs_docs/openapi_to_docs.py`, run by the `update-api-docs` workflow.
- To change the API content, fix it in the OCS code that generates the schema, as described in the [API documentation guide](https://developers.openchatstudio.com/developer_guides/user_docs/api_documentation/).

### Improving the repo's processes, security, and tooling

Start with these, and follow their links from there:

- [AGENTS.md](AGENTS.md) for the architecture, commands, and tooling in this repo.
- [.github/workflows/AGENTS.md](.github/workflows/AGENTS.md) for the security rules for writing or changing a workflow.
- [README-changelog-automation.md](.github/workflows/README-changelog-automation.md) for the changelog and docs pipeline.
- [README-claude-workflows.md](.github/workflows/README-claude-workflows.md) for every Claude workflow, command, and agent.

Each workflow also documents its triggers, secrets, and caveats in its own header comment. Keep those comments current when you change a workflow.

## Quickstart

Assuming you've already cloned this repository:

1. Install [uv, the Python package and project manager](https://docs.astral.sh/uv/getting-started/installation/)

    ```shell
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

2. Set up the project

    ```shell
    uv sync --locked
    ```

3. Install the pre-commit hooks

    ```shell
    uv run prek install --install-hooks
    ```

4. Start the project

    ```shell
    uv run zensical serve
    ```

5. Before pushing, run the build. It fails on broken internal links, as CI does, while `zensical serve` only warns about them:

    ```shell
    uv run zensical build --clean
    ```
