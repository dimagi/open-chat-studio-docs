"""Tests for the API docs auto-merge rules."""

import pytest

from scripts.auto_merge_api_docs import (
    BOT_LOGIN,
    REVIEW_REQUIRED,
    Signals,
    check_blockers,
    commit_blockers,
    file_blockers,
    find_blockers,
    pull_blockers,
    review_blockers,
)

REPO = "dimagi/open-chat-studio-docs"
CLEAN = Signals(decision=None, status_state="success")


def make_pull(**overrides) -> dict:
    pull = {
        "state": "open",
        "draft": False,
        "user": {"login": BOT_LOGIN},
        "labels": [{"name": "automated"}],
        "base": {"ref": "main"},
        "head": {"ref": "update-api-docs", "sha": "abc123", "repo": {"full_name": REPO}},
        "mergeable": True,
        "mergeable_state": "clean",
    }
    pull.update(overrides)
    return pull


def make_commit(sha="abc12345", author=BOT_LOGIN, committer="web-flow", verified=True) -> dict:
    return {
        "sha": sha,
        "author": {"login": author} if author else None,
        "committer": {"login": committer} if committer else None,
        "commit": {"verification": {"verified": verified}},
    }


def make_run(name, conclusion="success", status="completed", started_at="2026-12-11T10:00:00Z", run_id=1) -> dict:
    return {"name": name, "status": status, "conclusion": conclusion, "started_at": started_at, "id": run_id}


GOOD_FILES = [
    {"filename": "docs/api/v1/index.md", "status": "modified"},
    {"filename": "docs/api/v2/team.txt", "status": "added"},
]
GOOD_RUNS = [make_run("Build docs"), make_run("CodeRabbit", conclusion="skipped", run_id=2)]


def test_generated_pull_request_has_no_blockers():
    blockers = find_blockers(make_pull(), GOOD_FILES, [make_commit()], GOOD_RUNS, [], REPO, CLEAN)
    assert blockers == []


@pytest.mark.parametrize(
    "overrides",
    [
        {"state": "closed"},
        {"draft": True},
        {"user": {"login": "someone"}},
        {"labels": []},
        {"labels": [{"name": "automated"}, {"name": "wip"}]},
        {"base": {"ref": "widget-develop"}},
        {"head": {"ref": "my-branch", "sha": "abc123", "repo": {"full_name": REPO}}},
        {"head": {"ref": "update-api-docs", "sha": "abc123", "repo": {"full_name": "someone/fork"}}},
        {"head": {"ref": "update-api-docs", "sha": "abc123", "repo": None}},
        {"mergeable": None},
        {"mergeable_state": "dirty"},
        {"mergeable_state": "unstable"},
    ],
)
def test_pull_request_shape_blocks(overrides):
    assert pull_blockers(make_pull(**overrides), REPO, CLEAN)


def test_blocked_only_on_review_is_mergeable():
    pull = make_pull(mergeable_state="blocked")
    assert pull_blockers(pull, REPO, Signals(decision=REVIEW_REQUIRED, status_state="success")) == []


def test_blocked_on_review_with_pending_status_blocks():
    pull = make_pull(mergeable_state="blocked")
    assert pull_blockers(pull, REPO, Signals(decision=REVIEW_REQUIRED, status_state="pending"))


def test_blocked_for_another_reason_blocks():
    pull = make_pull(mergeable_state="blocked")
    assert pull_blockers(pull, REPO, Signals(decision="APPROVED", status_state="success"))


@pytest.mark.parametrize(
    "files",
    [
        [],
        [{"filename": "docs/index.md", "status": "modified"}],
        [{"filename": "mkdocs.yml", "status": "modified"}],
        [{"filename": "docs/api-extra/x.md", "status": "added"}],
        [{"filename": "docs/api/x.md", "previous_filename": "docs/concepts/x.md", "status": "renamed"}],
        [*GOOD_FILES, {"filename": ".github/workflows/ci.yml", "status": "modified"}],
    ],
)
def test_files_outside_docs_api_block(files):
    assert file_blockers(files)


def test_removed_and_renamed_inside_docs_api_are_allowed():
    files = [
        {"filename": "docs/api/v1/old.md", "status": "removed"},
        {"filename": "docs/api/v2/new.md", "previous_filename": "docs/api/v1/new.md", "status": "renamed"},
    ]
    assert file_blockers(files) == []


@pytest.mark.parametrize(
    "commits",
    [
        [],
        [make_commit(author="a-person")],
        [make_commit(author=None)],
        [make_commit(committer="a-person")],
        [make_commit(verified=False)],
        [make_commit(), make_commit(sha="def45678", author="a-person", committer="a-person")],
    ],
)
def test_commits_not_made_by_the_generator_block(commits):
    assert commit_blockers(commits)


def test_bot_as_committer_is_allowed():
    assert commit_blockers([make_commit(committer=BOT_LOGIN)]) == []


def test_missing_build_check_blocks():
    assert check_blockers([make_run("CodeRabbit", conclusion="skipped")])


@pytest.mark.parametrize("conclusion", ["failure", "skipped", "cancelled", None])
def test_build_check_must_succeed(conclusion):
    assert check_blockers([make_run("Build docs", conclusion=conclusion)])


def test_latest_rerun_of_build_check_wins():
    runs = [
        make_run("Build docs", conclusion="failure", started_at="2026-12-11T10:00:00Z", run_id=1),
        make_run("Build docs", conclusion="success", started_at="2026-12-11T11:00:00Z", run_id=2),
    ]
    assert check_blockers(runs) == []


@pytest.mark.parametrize(
    "run",
    [
        make_run("review", status="in_progress", conclusion=None, run_id=3),
        make_run("review", conclusion="failure", run_id=3),
    ],
)
def test_other_checks_must_finish_without_failing(run):
    assert check_blockers([make_run("Build docs"), run])


def test_standing_change_request_blocks():
    reviews = [{"user": {"login": "reviewer"}, "state": "CHANGES_REQUESTED"}]
    assert review_blockers(reviews) == ["reviewer requested changes"]


def test_comment_after_change_request_still_blocks():
    reviews = [
        {"user": {"login": "reviewer"}, "state": "CHANGES_REQUESTED"},
        {"user": {"login": "reviewer"}, "state": "COMMENTED"},
    ]
    assert review_blockers(reviews)


def test_approval_after_change_request_clears_it():
    reviews = [
        {"user": {"login": "reviewer"}, "state": "CHANGES_REQUESTED"},
        {"user": {"login": "reviewer"}, "state": "APPROVED"},
    ]
    assert review_blockers(reviews) == []
