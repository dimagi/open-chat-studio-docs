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

## Hard Rules

- Use `uv run zensical`, never `mkdocs`.
- Never hand-edit `docs/api/<version>/` or the version list in `docs/api/index.md`; the `update-api-docs` workflow generates them.
- Keep widget changes in their own PR based on `widget-develop`.
- Add a redirect in `mkdocs.yml` when you move or rename a page.
- Never push, open a PR or post to a PR unless asked.
- Releases you create are always drafts.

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

Applies to all writing here: docs, changelog entries, commit messages, PR descriptions and agent output.

No mannered prose. Use literal language, not metaphor or flourish: write "a parameter worth varying", not "a dial worth turning", and "this point still matters", not "this point earns its keep". Figurative phrases are less precise and make readers work out the meaning. Check for them before committing.

## Accuracy

Check UI labels, feature behavior and terminology against the [OCS source](https://github.com/dimagi/open-chat-studio) and its [`CONTEXT.md`](https://github.com/dimagi/open-chat-studio/blob/main/CONTEXT.md) before writing them. If you cannot access the source, say so in your output or PR instead of guessing.

## Branch Workflow

- **Default base = `main`.** Most doc changes target `main`.
- **Widget docs base = `widget-develop`.** Anything under `docs/chat_widget/` (and its assets) ships on the widget release cadence. Branch from and PR into `widget-develop`; release managers merge it back to `main` during the widget release.

## Changelog

`docs/changelog.md` (main) and `docs/chat_widget/changelog.md` (chat widget) use date-grouped entries with category prefixes: `**NEW**`, `**CHANGE**`, `**BUG**`, `**MIGRATION**`.

Most entries are added by automation. Manual edits should match the existing style; see `.claude/checklists/changelog-entry.md`.

## Gotchas

- Redirects cover pages only, not heading anchors. If OCS links to a page or heading you move or rename, update `DOCUMENTATION_LINKS` in `config/settings.py` in a separate PR to the OCS repo.
- `strict: true` in `mkdocs.yml` makes `zensical build` fail on broken internal links without needing `--strict`, so a plain local build matches CI. `serve` still only *warns* (it keeps serving so the dev loop isn't broken) — watch its console output, or run a build before pushing if you've added cross-references.
- The generated `update-api-docs` PR can merge without a review: `auto-merge-api-docs.yml` merges it when it only changes `docs/api/` and `Build docs` passes. It is a dry run until the `AUTO_MERGE_API_DOCS` repository variable is `enabled`. Pushing to that branch by hand takes the PR out of auto-merge.
- `uv` self-ignores `.venv/` and `.cache/` by dropping `.gitignore` files inside them, so the repo `.gitignore` doesn't need entries for those.
- Markdown linting uses `markdownlint-cli2`: put ignores in `.markdownlint-cli2.yaml` (`.markdownlintignore` is not read), and note that a subdirectory `.markdownlint.yaml` replaces the root rules, so it must `extends` its parent.
