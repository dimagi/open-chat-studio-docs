#!/usr/bin/env python3
"""Merge the bot's API docs pull request when it changes nothing but `docs/api/`, or report what would merge.

Driven by `.github/workflows/auto-merge-api-docs.yml`. Reports only unless
``--execute`` is passed. Merging to `main` publishes the site, so every
condition here refuses by default. A check that has not reported, an unknown
mergeability, or a commit the bot did not make all block the merge.

`update-api-docs.yml` opens these pull requests as the `ocs-agent` app from the
fixed `update-api-docs` branch. Neither the branch name, the `automated` label
nor the pull request author proves that the content came from the generator:
anyone with write access can push to that branch or apply that label. So the
script also requires:

- every changed path, including the source of a rename, to sit under `docs/api/`,
  read from the pull request's live file list
- every commit to be authored by `ocs-agent[bot]` and verified. The workflow
  creates its commits through the API (`sign-commits: true`), so GitHub signs
  them. A person pushing to the branch adds a commit that fails this check
- the `Build docs` check to have passed on the exact head commit

The merge is pinned to the commit that was judged, so a push that lands during
the run makes GitHub refuse the merge.

    python3 scripts/auto_merge_api_docs.py --repo dimagi/open-chat-studio-docs
    python3 scripts/auto_merge_api_docs.py --repo dimagi/open-chat-studio-docs --execute
"""

import argparse
import json
import os
import subprocess
import sys
from dataclasses import dataclass
from typing import Any

BOT_LOGIN = "ocs-agent[bot]"
HEAD_BRANCH = "update-api-docs"
BASE_BRANCH = "main"
REQUIRED_LABEL = "automated"
BLOCKING_LABELS = frozenset({"wip", "do not merge"})
ALLOWED_PREFIX = "docs/api/"

# GitHub records the committer of an API-created commit as either the app or `web-flow`.
# Neither is an account a person can push as.
ALLOWED_COMMITTERS = frozenset({BOT_LOGIN, "web-flow"})

# `build.yml`. The only check that proves the generated pages build under `strict: true`.
REQUIRED_CHECKS = ("Build docs",)

# A check that deliberately did not apply to this diff is not a failure.
ACCEPTABLE_CONCLUSIONS = frozenset({"success", "skipped", "neutral"})

# A review that only comments leaves the reviewer's standing position unchanged.
IGNORED_REVIEW_STATES = ("COMMENTED", "PENDING")

# `clean`, or `blocked` while only a review is missing (see below). Not `unstable`,
# which also covers a red or pending legacy commit status.
MERGEABLE_STATES = frozenset({"clean"})

# `main` requires an approving review, which GitHub reports as `blocked` until one is
# given. The merging app bypasses that rule, so a pull request waiting on a review and
# nothing else is mergeable. `blocked` is reported ahead of `unstable`, so the combined
# commit status is checked separately before `blocked` is accepted.
REVIEW_REQUIRED = "REVIEW_REQUIRED"


@dataclass(frozen=True)
class Signals:
    """Facts the pull request payload omits: the review decision and the combined commit status."""

    decision: str | None = None
    status_state: str | None = None


def latest_check_runs(check_runs: list[dict]) -> dict[str, dict]:
    """The most recent run per check name, since a re-run leaves the old one in place."""
    latest: dict[str, dict] = {}
    # `id` breaks ties between runs that started in the same second.
    for run in sorted(check_runs, key=lambda run: (run.get("started_at") or "", run.get("id") or 0)):
        latest[run["name"]] = run
    return latest


def latest_review_states(reviews: list[dict]) -> dict[str, str]:
    """Each reviewer's standing position. A plain comment leaves their position unchanged."""
    states: dict[str, str] = {}
    for review in reviews:
        state = review.get("state")
        if not state or state in IGNORED_REVIEW_STATES:
            continue
        login = (review.get("user") or {}).get("login")
        if login:
            states[login] = state
    return states


def mergeability_blockers(pull: dict, signals: Signals) -> list[str]:
    blockers = []
    if pull.get("mergeable") is not True:
        blockers.append(f"GitHub reports mergeable={pull.get('mergeable')}")
    state = pull.get("mergeable_state")
    waiting_on_review = state == "blocked" and signals.decision == REVIEW_REQUIRED
    if waiting_on_review and signals.status_state != "success":
        blockers.append(f"the combined commit status is {signals.status_state}")
    elif state not in MERGEABLE_STATES and not waiting_on_review:
        blockers.append(f"its mergeable_state is {state}")
    return blockers


def pull_blockers(pull: dict, repo: str, signals: Signals) -> list[str]:
    """Blockers that follow from the pull request itself."""
    blockers = []
    labels = {label["name"] for label in pull.get("labels", [])}

    if pull.get("state") != "open":
        blockers.append(f"it is {pull.get('state')}")
    if pull.get("draft"):
        blockers.append("it is a draft")
    if (pull.get("user") or {}).get("login") != BOT_LOGIN:
        blockers.append(f"it was opened by {(pull.get('user') or {}).get('login')}, not {BOT_LOGIN}")
    if REQUIRED_LABEL not in labels:
        blockers.append(f"it is not labelled {REQUIRED_LABEL}")
    blockers.extend(f"it carries the {label} label" for label in sorted(BLOCKING_LABELS & labels))
    if pull["base"]["ref"] != BASE_BRANCH:
        blockers.append(f"it targets {pull['base']['ref']}, not {BASE_BRANCH}")
    if pull["head"]["ref"] != HEAD_BRANCH:
        blockers.append(f"its head branch is {pull['head']['ref']}, not {HEAD_BRANCH}")
    if ((pull["head"].get("repo") or {}).get("full_name")) != repo:
        blockers.append("the head branch is on a fork")
    blockers.extend(mergeability_blockers(pull, signals))
    return blockers


def file_blockers(files: list[dict]) -> list[str]:
    """Every path outside `docs/api/`. A rename counts at both ends."""
    if not files:
        return ["GitHub reports no changed files"]
    blockers = []
    for entry in files:
        for path in (entry["filename"], entry.get("previous_filename")):
            if path and not path.startswith(ALLOWED_PREFIX):
                blockers.append(f"{path} is outside {ALLOWED_PREFIX}")
    return blockers


def commit_blockers(commits: list[dict]) -> list[str]:
    """Every commit the generator did not make through the API."""
    if not commits:
        return ["GitHub reports no commits"]
    blockers = []
    for commit in commits:
        sha = commit["sha"][:8]
        author = (commit.get("author") or {}).get("login")
        committer = (commit.get("committer") or {}).get("login")
        verified = ((commit.get("commit") or {}).get("verification") or {}).get("verified")
        if author != BOT_LOGIN:
            blockers.append(f"commit {sha} is authored by {author}, not {BOT_LOGIN}")
        if committer not in ALLOWED_COMMITTERS:
            blockers.append(f"commit {sha} is committed by {committer}")
        if verified is not True:
            blockers.append(f"commit {sha} is not verified")
    return blockers


def check_blockers(check_runs: list[dict]) -> list[str]:
    blockers = []
    latest = latest_check_runs(check_runs)
    for name in REQUIRED_CHECKS:
        run = latest.get(name)
        if run is None:
            blockers.append(f"the required check {name!r} has not reported on this commit")
        elif run.get("conclusion") != "success":
            blockers.append(f"the required check {name!r} is {run.get('conclusion') or run.get('status')}")
    for name, run in sorted(latest.items()):
        if name in REQUIRED_CHECKS:
            continue
        if run.get("status") != "completed":
            blockers.append(f"the check {name!r} is still {run.get('status')}")
        elif run.get("conclusion") not in ACCEPTABLE_CONCLUSIONS:
            blockers.append(f"the check {name!r} concluded {run.get('conclusion')}")
    return blockers


def review_blockers(reviews: list[dict]) -> list[str]:
    return [
        f"{login} requested changes"
        for login, state in sorted(latest_review_states(reviews).items())
        if state == "CHANGES_REQUESTED"
    ]


def find_blockers(
    pull: dict,
    files: list[dict],
    commits: list[dict],
    check_runs: list[dict],
    reviews: list[dict],
    repo: str,
    signals: Signals,
) -> list[str]:
    """Every reason this pull request may not be merged unattended."""
    return [
        *pull_blockers(pull, repo, signals),
        *file_blockers(files),
        *commit_blockers(commits),
        *check_blockers(check_runs),
        *review_blockers(reviews),
    ]


def gh(*args: str) -> str:
    result = subprocess.run(["gh", *args], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"`gh {' '.join(args)}` exited {result.returncode}: {result.stderr.strip()}")
    return result.stdout


def gh_api(*args: str) -> Any:
    return json.loads(gh("api", *args))


def gh_paginated(path: str) -> list[dict]:
    pages: list[list[dict]] = gh_api(path, "--paginate", "--slurp")
    return [entry for page in pages for entry in page]


def check_runs_for(repo: str, sha: str) -> list[dict]:
    pages: list[dict] = gh_api(f"repos/{repo}/commits/{sha}/check-runs?per_page=100", "--paginate", "--slurp")
    return [run for page in pages for run in page["check_runs"]]


def review_decision(repo: str, number: int) -> str | None:
    """GitHub's overall review verdict (`APPROVED`, `REVIEW_REQUIRED`, ...); the REST API does not expose it."""
    owner, name = repo.split("/")
    query = (
        "query($owner: String!, $name: String!, $number: Int!) {"
        " repository(owner: $owner, name: $name) { pullRequest(number: $number) { reviewDecision } } }"
    )
    data = gh_api(
        "graphql", "-f", f"query={query}", "-f", f"owner={owner}", "-f", f"name={name}", "-F", f"number={number}"
    )
    try:
        return data["data"]["repository"]["pullRequest"]["reviewDecision"]
    except (KeyError, TypeError) as exc:
        raise RuntimeError(f"unexpected GraphQL response: {data}") from exc


def commit_status_state(repo: str, sha: str) -> str:
    """The combined legacy commit status. A commit with no statuses reports `pending`; read that as `success`."""
    combined = gh_api(f"repos/{repo}/commits/{sha}/status")
    return "success" if combined["total_count"] == 0 else combined["state"]


def judge(repo: str, number: int) -> tuple[dict, list[str]]:
    """Read everything this pull request is judged on, and return it with its blockers."""
    # The list payload omits mergeable/mergeable_state; only the single-PR read has them.
    pull: dict = gh_api(f"repos/{repo}/pulls/{number}")
    sha = pull["head"]["sha"]
    files = gh_paginated(f"repos/{repo}/pulls/{number}/files?per_page=100")
    commits = gh_paginated(f"repos/{repo}/pulls/{number}/commits?per_page=100")
    check_runs = check_runs_for(repo, sha)
    reviews = gh_paginated(f"repos/{repo}/pulls/{number}/reviews?per_page=100")
    signals = Signals(review_decision(repo, number), commit_status_state(repo, sha))
    blockers = find_blockers(pull, files, commits, check_runs, reviews, repo, signals)
    # The file and commit lists were read after the pull request. If the head moved in
    # between, they may describe a different commit from the one the merge is pinned to.
    if commits and commits[-1]["sha"] != sha:
        blockers.append("the head commit changed while it was being read")
    return pull, blockers


def candidate_pulls(repo: str) -> list[dict]:
    owner = repo.split("/")[0]
    return gh_paginated(f"repos/{repo}/pulls?state=open&base={BASE_BRANCH}&head={owner}:{HEAD_BRANCH}&per_page=100")


def merge(repo: str, number: int, method: str, head_sha: str) -> None:
    """Merge, refusing if the head moved since it was judged. GitHub returns 409 on a stale `sha`."""
    gh(
        "api",
        "-X",
        "PUT",
        f"repos/{repo}/pulls/{number}/merge",
        "-f",
        f"merge_method={method}",
        "-f",
        f"sha={head_sha}",
    )


def report(lines: list[str]) -> None:
    text = "\n".join(lines)
    print(text)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as fh:
            fh.write(text + "\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY"), help="owner/name")
    parser.add_argument("--execute", action="store_true", help="Actually merge. Without it, only report.")
    parser.add_argument("--merge-method", default="merge", choices=["merge", "squash", "rebase"])
    args = parser.parse_args(argv)
    if not args.repo:
        parser.error("--repo is required when GITHUB_REPOSITORY is unset")

    mode = "Merging" if args.execute else "Dry run — reporting only"
    lines = [f"## Auto-merge API docs: {mode}", ""]

    candidates = candidate_pulls(args.repo)
    if not candidates:
        lines.append(f"No open pull request from `{HEAD_BRANCH}` into `{BASE_BRANCH}`.")
        report(lines)
        return 0

    failed = 0
    for candidate in candidates:
        number = candidate["number"]
        lines.append(f"### #{number} {candidate['title']}")
        try:
            pull, blockers = judge(args.repo, number)
        except RuntimeError as exc:
            lines.extend([f"Held back, could not be read: {exc}", ""])
            continue

        if blockers:
            lines.append("Held back because:")
            lines.extend([*(f"- {blocker}" for blocker in blockers), ""])
            continue
        if not args.execute:
            lines.extend(["**Would merge.**", ""])
            continue

        try:
            merge(args.repo, number, args.merge_method, pull["head"]["sha"])
        except RuntimeError as exc:
            failed += 1
            lines.extend([f"Merge failed: {exc}", ""])
            continue
        lines.extend(["Merged.", ""])

    report(lines)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
