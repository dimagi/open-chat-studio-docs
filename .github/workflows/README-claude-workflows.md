# GitHub Automation with Claude

For engineers responsible for extending, debugging, or operating the GitHub workflows.
These workflows use [`anthropics/claude-code-action`](https://github.com/anthropics/claude-code-action) to run [Claude Code inside GitHub Actions](https://code.claude.com/docs/en/github-actions).

The main OCS project has similar workflows, see [the developer guide on GitHub automation with Claude](https://developers.openchatstudio.com/developer_guides/claude_github_automation/).

If you're writing or reviewing one of these workflows, start from [AGENTS.md](AGENTS.md) in this directory.

## GitHub workflows

Triggers, required secrets, and concurrency behavior are documented in each workflow's own header comment — this table is an index and a pointer to what each one delegates to, not the source of truth for how it runs.

Commands live in `.claude/commands/`, agents in `.claude/agents/` ([background](https://code.claude.com/docs/en/sub-agents)).

| File | Actions UI name | Purpose | Command / Instruction Spec | Subagent |
|---|---|---|---|---|
| `claude.yml` | Claude Code | Freeform `@claude` assistant for issue/PR conversations (comment or review mentions only) | none — freeform prompt taken from the mention itself | none |
| `claude-dependabot.yml` | Claude Dependabot PR Review | Flags breaking changes / build impact in Dependabot PRs | [`dependabot-review-prompt.md`](../templates/dependabot-review-prompt.md) rendered into the workflow's `prompt:` | none |
| `claude-review.yml` | PR Review | Automated documentation review on PRs (skips Dependabot PRs and PRs labelled `automated`) | [`/review-pr`](../../.claude/commands/review-pr.md) | [`documentation-pr-reviewer`](../../.claude/agents/documentation-pr-reviewer.md) |
| `claude-changelog-review.yml` | Changelog PR Review | **Comment-only** (enforced by the workflow's tools) review of the "Changelog + Docs" and "Changelog" PRs (and their `[Widget]` variants) that `update-changelog.yml` opens as `ocs-agent` | [`/review-changelog-pr REPO PR_NUMBER BASE_REF`](../../.claude/commands/review-changelog-pr.md) | none — the command does the work itself |
| `release.yml` | Weekly Release Summary | Drafts a GitHub release from the changelog | [`/create-release <tag> <title>`](../../.claude/commands/create-release.md) | none — the command does the work itself |
| `update-changelog.yml` | Update Changelog and Docs from OCS PR | Syncs changelog/docs from merged OCS PRs — see [README-changelog-automation.md](README-changelog-automation.md) | [`changelog-instructions.md`](../templates/changelog-instructions.md) rendered into the workflow's `prompt:` | [`zensical-technical-writer`](../../.claude/agents/zensical-technical-writer.md) |
| *(manual only, no workflow)* | — | Ad-hoc docs writing outside any workflow | [`/write-docs`](../../.claude/commands/write-docs.md) | [`zensical-technical-writer`](../../.claude/agents/zensical-technical-writer.md) |

## Design: workflow, command, subagent

Each automation has up to three layers. Each has one job and only the access that job needs.

- **Workflow:** decides whether to run and what the job may touch. It does deterministic checks in code, then sets permissions and tool limits, and optionally a turn limit.
- **Command:** the main Claude agent's prompt. It fetches the input, calls the subagent if there is one, and posts or commits the result, or hands the result to a later job that does.
- **Subagent:** optional. It does the focused work with fewer tools than the command. Add one only to keep verbose reading out of the main context, to enforce a tool limit, or to get an independent review in a fresh context. See [Tool access in commands and subagents](#tool-access-in-commands-and-subagents) for how to restrict its tools.

## Security

Every workflow restricts the `GITHUB_TOKEN` with a `permissions:` block, and Claude workflows set `--allowedTools`. The rule is `permissions: {}` at workflow level, with permissions granted per job.

### Authentication tokens

Workflows pass one of three tokens to `claude-code-action`: an installation token for the `ocs-agent` GitHub App, the default `GITHUB_TOKEN` `(github_token: ${{ github.token }})`, or none, in which case the action exchanges the job's OIDC token (`id-token: write`) for a Claude GitHub App token.
The header comment of each workflow names the one it uses. See best practices in [AGENTS.md](AGENTS.md) in this directory, including keeping write tokens out of Claude jobs that read untrusted content.

### Allowed tools in claude_args

The `--allowedTools` and `--disallowedTools` values in each workflow's `claude_args` set which tools Claude can run in CI.
The workflow's allowed tools, not the command, are the security boundary.
Run outside its workflow, a command has whatever tools that session allows, so the limits and untrusted-input handling described in the command do not hold.

Which GitHub tools Claude gets from the action depends on the workflow.
`claude.yml` passes no `prompt:`, so the action adds its own base set of tools to `--allowedTools`.
The other Claude workflows pass a `prompt:` and get no base set, so each must list every GitHub MCP tool it needs in `--allowedTools`.

For formatting rules, such as one line per flag and one `WebFetch` entry per domain, see [AGENTS.md](AGENTS.md).

### Tool access in commands and subagents

The commands and subagents in the table carry their own tool frontmatter in their `.md` files, and the two kinds behave differently.

#### Skipping prompts for a command's tools

A Claude command's `allowed-tools:` ([reference](https://code.claude.com/docs/en/skills#frontmatter-reference)) lists tools that run without a permission prompt.
It does not restrict which tools are available.
Keep it no wider than the workflow's [allowed tools in `claude_args`](#allowed-tools-in-claude_args).

#### Restricting a subagent's tools

A Claude subagent's `tools:` ([reference](https://code.claude.com/docs/en/sub-agents)) is the field that **restricts which tools are available**.
Omitting `tools:` inherits every tool available to subagents, so a subagent meant to be narrow has to list them explicitly.

List `WebFetch` in a subagent's `tools:` as a bare name, without a domain.
In the workflow's `--allowedTools`, allow only the domains the agent needs as permission rules ([reference](https://code.claude.com/docs/en/permissions)), with one `WebFetch(domain:...)` entry per domain, as described in [AGENTS.md](AGENTS.md).
Run locally, a subagent with a bare `WebFetch` prompts for each domain unless a permission rule already allows it.

#### Checking claude_args allows what the frontmatter needs

When adding or changing a command or agent, check that the workflow's [allowed tools in `claude_args`](#allowed-tools-in-claude_args) still cover what it needs.
A tool an agent's `tools:` names that `claude_args` does not cover is not available to the agent.
It shows up as a silently truncated result rather than an error — see [Troubleshooting](#troubleshooting).

## GitHub labels used by these workflows

The `automated` label exists so bot-authored docs PRs don't loop back into the AI review in `claude-review.yml`. It's applied by both `update-changelog.yml` and the unrelated, non-Claude `update-api-docs.yml` — removing the label from a PR created by either one makes it eligible for the AI review. The `Changelog` and `Changelog + Docs` PRs (including `[Widget]` ones) get `claude-changelog-review.yml` instead.

The label does not make a PR eligible for auto-merge. `auto-merge-api-docs.yml` (not a Claude workflow) merges the `update-api-docs` PR through the `ocs-automerge` app, and it checks the changed paths, commit authors and the `Build docs` check itself. See that workflow's header comment.

## Fork limitations

Engineers contributing from a fork may trigger these workflows by opening a pull request (or commenting on one) against this repo.

GitHub gives a `pull_request` run from a fork no secrets and a read-only `permissions` block, whatever the workflow declares. So `ANTHROPIC_API_KEY` is empty and `id-token: write` is never granted — don't design a workflow around either being present on a fork PR. In practice a fork PR fails at the `claude-code-action` step. The exceptions are `claude-changelog-review.yml`, which its `if:` skips, and `claude.yml`, which skips or fails earlier (see below).

In `claude.yml`, the `gate` job skips Claude unless the user who triggered the run has write access. A review or review-comment mention from a fork PR by a user with write access passes the gate but fails at the "Generate app token" step, because those runs get no secrets.

`claude-dependabot.yml`, `release.yml`, and `update-changelog.yml` aren't meant to be reused on a forked repo — they're wired to this repo's own release process and to the OCS repo's changelog dispatch.

## Troubleshooting

Issues that can show up on any of these workflows. For workflow-specific troubleshooting, see that workflow's own doc (e.g. [README-changelog-automation.md](README-changelog-automation.md#troubleshooting) for `update-changelog.yml`).

- **`@claude` gets no response and the run shows as successful:** The `gate` job in `claude.yml` skipped the `claude` job. Check the `gate` job log for the permission found, or the API error if the lookup failed.
- **Run fails immediately in the `claude-code-action` step for forked repos:** See [Fork limitations](#fork-limitations) above.
- **Output looks incomplete, or a step Claude should have taken didn't happen:** A denied tool call doesn't fail the run — it's silently skipped and Claude continues without it. Check the run transcript for denied calls; that's the usual cause of a truncated-looking result.
- **Authentication or permission failures:** Verify `ANTHROPIC_API_KEY` is valid. If the workflow uses the `ocs-agent` GitHub App (check its header comment), also verify the GitHub app's private key matches `OCS_AGENT_PRIVATE_KEY` and the app is still installed on every repo the workflow's token requests — token minting fails if any of them is missing from the installation.
- **Two `claude-code-action` warnings on every `claude-changelog-review.yml` run:** Expected. `ocs-agent[bot]` counts as an author without write access, so the action denies commands that run code from the checkout. The workflow's `gh pr` rules still run. See the workflow's header comment.
- **Output quality needs improvement:** Comment on the generated PR with `@claude` and specify what to revise.
- **For systemic quality issues:** Update the relevant command or agent in `.claude/commands/` / `.claude/agents/` rather than correcting each PR manually.
