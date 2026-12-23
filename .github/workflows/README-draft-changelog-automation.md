# Draft: Changelog and User Doc Automation with Claude

This page documents the draft replacement for the current changelog automation described in [README-changelog-automation.md](README-changelog-automation.md). The draft is not yet wired to production, and `update-changelog.yml` is still live. When the draft goes live, this page replaces that one.

The current `update-changelog.yml` does everything in one workflow: classify the PR, build the prompt, run Claude, and open the PR. The draft splits that into separate pieces, so that the prompt is built in a read-only job that has no Claude step and no write token.

Each entry workflow (main and widget) passes its own settings, including a complete prompt template, to shared workflows that contain no widget or main logic. Each template is complete because the two changelogs have different audiences (non-technical staff for main, engineers for widget) and their prompts will keep diverging.

## Design: old to new

| Stage | Current (`update-changelog.yml`) | Draft |
|---|---|---|
| Trigger | `repository_dispatch` from the OCS repo, or manual | Not started. Entry workflows will call `changelog-build-prompt.yml`. |
| Widget or main | Detected in the workflow from the PR's changed paths | The caller passes the differences as inputs: `changelog_file`, `prompt_template`, `docs_agent`. `changelog-build-prompt.yml` does not know about widget versus main. |
| Fetch the PR | Fields arrive in the dispatch payload | Fetched from the OCS repo in `changelog-build-prompt.yml` with a read-only `ocs-agent` token. The PR must be merged. |
| Build the prompt | One job, with the Claude step | `changelog-build-prompt.yml`, with no Claude step. Returns the prompt as the `prompt` output. |
| Run Claude | Same job, with `Bash(git add:*)` and `Bash(git commit:*)` | Not started. Claude edits files only and has no git access. |
| Open the PR | Same job | Not started. A separate job with its own token. |

## Build prompt workflow

[`changelog-build-prompt.yml`](changelog-build-prompt.yml) is a reusable workflow (`workflow_call`) with one job, `prepare`. It reads one merged OCS PR and renders the prompt that Claude will follow.

| Input | Meaning |
|---|---|
| `pr_number` | OCS PR number. Digits only. |
| `changelog_file` | Changelog Claude updates, for example `docs/changelog.md` or `docs/chat_widget/changelog.md`. |
| `prompt_template` | File name under `.github/templates/` of the complete prompt for this entry. A plain `.md` file name only. |
| `docs_agent` | Agent Claude hands documentation work to. |

The secret `OCS_AGENT_PRIVATE_KEY` is passed by name, and the variable `OCS_AGENT_APP_ID` must exist. The only output is `prompt`.

Steps:

1. Mint a `pull-requests: read` token for the OCS repo only.
2. Sparse checkout of `.github/templates`, with no persisted credentials.
3. Fetch the PR with `gh api` and fail if it is not merged.
4. Check that `prompt_template` is a plain `.md` file name, then render that template in one `envsubst` pass, substituting only the named variables: the PR fields, `CHANGELOG_FILE` and `DOCS_AGENT`.
5. Return the prompt through `$GITHUB_OUTPUT` with a random delimiter.

The PR title and body are untrusted. The workflow's header comment lists each risk and how the file handles it, including what the caller must do: pass `prompt` only as the Claude step's `prompt:` input, never through `${{ }}` in a `run:` script.

### Test harness

[`changelog-core-test.yml`](changelog-core-test.yml) calls `changelog-build-prompt.yml` manually. It passes `main-changelog-prompt.md` or `widget-changelog-prompt.md` according to `is_widget`. Open GitHub Actions, select `Changelog Core Test`, and enter the OCS PR number and whether it is a widget change. The harness does not check that `is_widget` matches the PR. The rendered prompt appears in the run summary.

Until phase 2, `changelog-build-prompt.yml` prints the prompt, including the PR text, to the run summary. Remove that print before the workflow goes live.

## Templates

All templates are under `.github/templates/`. Each is a complete prompt for one entry: the PR block, the changelog task, the documentation task and the constraints. There is no shared fragment.

| File | Used by | Purpose |
|---|---|---|
| [`main-changelog-prompt.md`](../templates/main-changelog-prompt.md) | Main entry | Updates `docs/changelog.md` (type prefixes, date sections) and the main user docs. Does not edit `docs/chat_widget/` or `docs/api/`. |
| [`widget-changelog-prompt.md`](../templates/widget-changelog-prompt.md) | Widget entry | Updates `docs/chat_widget/changelog.md` (version sections, no type prefixes) and edits only `docs/chat_widget/`. |

When the entry workflows are added, their `allowed_paths` must match the path limits in each prompt.

The current templates, `changelog-instructions.md`, `main-changelog-section.md` and `widget-changelog-section.md`, stay in use by `update-changelog.yml` until it is replaced.

## Troubleshooting

See [README-claude-workflows.md#troubleshooting](README-claude-workflows.md#troubleshooting) for issues common to all Claude workflows.

Specific to the draft:

- **`pr_number must be an integer`:** The input has characters other than digits.
- **`OCS PR #N is not merged`:** Only merged PRs are accepted. A manual run reads the PR body as it is now, which can differ from the body at merge time.
- **`prompt_template must be a plain .md file name`:** The name has a path or a character outside letters, digits, `.`, `_` and `-`.
- **Token step fails:** Check the `OCS_AGENT_PRIVATE_KEY` secret and the `OCS_AGENT_APP_ID` variable.
- **A placeholder such as `${PR_BODY}` appears in the rendered prompt:** The variable is missing from the `envsubst` list in the render step.
