# Open Chat Studio Documentation

User documentation site for [Open Chat Studio (OCS)](https://github.com/dimagi/open-chat-studio).
Built with [Zensical](https://zensical.org/) (MkDocs-compatible), Python 3.13+, managed with `uv`.

## Commands

```bash
uv sync --locked                                # Install / sync deps; fails if uv.lock is stale
uv run zensical serve                           # Local dev server (auto-reload)
uv run zensical build --clean                   # Same build CI runs — fails on broken refs
uv run pytest scripts/tests                     # Run the (small) test suite for scripts/
uv run prek run markdownlint-cli2 --all-files   # Run the pre-commit checks for markdown
```

Do **not** invoke `mkdocs` directly — the project uses Zensical, which reads `mkdocs.yml` for compatibility but ships its own CLI.

## Architecture

- `docs/` — All site content (markdown). Navigation declared in `mkdocs.yml`.
- `mkdocs.yml` — Site config (theme, plugins, nav). Zensical-compatible MkDocs format.
- `overrides/` — Theme template overrides (Material for MkDocs).
- `src/ocs_docs/openapi_to_docs.py` — Converts the OCS OpenAPI schema into markdown under `docs/api/`. Run by the `update-api-docs` workflow; `docs/api/<version>/` is generated — do not hand-edit.
- `src/python_node/` — Source for Python-node API reference (rendered via `mkdocstrings`).
- `scripts/update_confluence_release.py` — Publishes release rows to a Confluence page (used by the `update-confluence` workflow).
- `.github/workflows/` — For CI/CD and AI assisted development.

## Page-Type Conventions Summary

Each top-level docs folder has a content contract. Include what is relevant to the topic, and keep excluded content out of the folder:

| Folder           | Audience                               | Contains                                |
|------------------|----------------------------------------|-----------------------------------------|
| `tutorials/`     | End users (first-time)                 | Guided, end-to-end walkthroughs         |
| `how-to/`        | End users, advanced users, developers  | Task-focused step-by-steps, UI settings |
| `concepts/`      | End users, advanced users, developers  | "What" and "why" explanations           |
| `tech-hub/`      | Advanced users, developers             | API, reference lists, code/API config   |
| `chat_widget/`   | Developers                             | Widget-only reference and integration   |
| `api/`           | Developers                             | Generated reference, a few guides       |

See full guidelines: `.claude/checklists/page-type-contract.md`.

## Writing Style

This applies to everything written here — docs pages, changelog entries, commit messages, PR descriptions, and agent output.

Mannered prose substitutes metaphor and flourish for direct statement.
Instead of "a parameter worth varying," the mannered writer produces "a dial worth turning."
Instead of "this point still matters," they write "this point earns its keep."
These phrases call attention to the writer instead of stating the idea, and readers notice.
That is why mannered prose irritates: the reader has to do extra work to recover the plain meaning.
It is also imprecise.
A metaphor carries connotations the writer did not intend and cannot control.
The fix is to say what you mean.
When a literal phrase is available, use it.

Remove all mannered prose before committing.

## Branch Workflow

- **Default base = `main`.** Most doc changes target `main`.
- **Widget docs base = `widget-develop`.** Anything under `docs/chat_widget/` (and its assets) ships on the widget release cadence. Branch from and PR into `widget-develop`; release managers merge it back to `main` during the widget release.
- Don't mix widget and non-widget changes in one PR — they go to different bases.

## Claude Tooling

- `/create-release <tag> <title>` — Drafts a GitHub release.
- `/write-docs` — Launches `zensical-technical-writer` agent with proper context.
- `/review-pr` — Launches the `documentation-pr-reviewer` agent with PR context.
- `documentation-pr-reviewer` agent — Specialised reviewer for docs PRs.
- `zensical-technical-writer` agent — For creating and updating non-trivial doc work.
- `/docs-pre-review` — Finds scope creep, page-type violations and inaccurate claims on a branch before the PR is opened, and drafts the PR title and description.

## Changelog

`docs/changelog.md` (main) and `docs/chat_widget/changelog.md` (chat widget) use date-grouped entries with category prefixes: `**NEW**`, `**CHANGE**`, `**BUG**`, `**MIGRATION**`.

Changelog updates are largely automated — the `.github/workflows/update-changelog.yml` listens for `repository_dispatch` from the OCS repo and opens a PR updating `docs/changelog.md` (or `docs/chat_widget/changelog.md` for widget PRs) using `.github/templates/changelog-instructions.md`.
Manual edits are fine but should match the existing style.

## Releases

Use `/create-release <tag> <title>` to draft a GitHub release from the diff of `docs/changelog.md` since the last release. Releases are human reviewed.

## Gotchas

- `strict: true` in `mkdocs.yml` makes `zensical build` fail on broken internal links without needing `--strict`, so a plain local build matches CI. `serve` still only *warns* (it keeps serving so the dev loop isn't broken) — watch its console output, or run a build before pushing if you've added cross-references.
- `docs/api/<version>/` and the versions list in `docs/api/index.md` are regenerated from OpenAPI by the `update-api-docs` workflow. Don't hand-edit them.
- The generated `update-api-docs` PR can merge without a review: `auto-merge-api-docs.yml` merges it when it only changes `docs/api/` and `Build docs` passes. It is a dry run until the `AUTO_MERGE_API_DOCS` repository variable is `enabled`. Pushing to that branch by hand takes the PR out of auto-merge.
- `uv` self-ignores `.venv/` and `.cache/` by dropping `.gitignore` files inside them, so the repo `.gitignore` doesn't need entries for those.
- Markdown linting runs on `markdownlint-cli2`, not classic `markdownlint-cli`. Rules live in `.markdownlint.yaml`, cli2 settings (including `ignores`) in `.markdownlint-cli2.yaml`.
  cli2 does **not** read `.markdownlintignore`.
- cli2 auto-discovers a `.markdownlint.yaml` per directory and applies it to that directory's files. A subdirectory config replaces rather than merges, so always `extends` the parent to keep the root rules.
