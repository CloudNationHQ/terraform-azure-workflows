#!/usr/bin/env python3
"""Synchronize the central WAM instructions through pull requests."""

import base64
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

OWNER = "CloudNationHQ"
SOURCE = "cn-storm-troopers"
SOURCE_PATH = "standards/wam/CLAUDE.md"
PATH = "CLAUDE.md"
BRANCH = "wam/sync-claude-md"
BOT = "wam-claude-sync-cn-bot[bot]"
MARKER = b"<!-- Managed by wam-claude-sync-cn-bot; edit CloudNationHQ/cn-storm-troopers/standards/wam/CLAUDE.md instead. -->\n\n"
LEGACY_MARKER = b"<!-- Managed by wam-claude-sync-cn-bot; edit CloudNationHQ/wam-support/CLAUDE.md instead. -->\n\n"
API = "https://api.github.com"


class SyncError(Exception):
    pass


def api(method, path, data=None, missing_ok=False):
    token = os.environ["GH_TOKEN"]
    body = None if data is None else json.dumps(data).encode()
    request = urllib.request.Request(
        API + path,
        data=body,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": "Bearer " + token,
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "wam-instructions-sync",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if missing_ok and error.code == 404:
            return None
        message = error.read().decode("utf-8", errors="replace")
        raise SyncError(f"GitHub API {method} {path}: HTTP {error.code}: {message}") from error
    except urllib.error.URLError as error:
        raise SyncError(f"GitHub API {method} {path}: {error.reason}") from error


def pages(path):
    separator = "&" if "?" in path else "?"
    for page in range(1, 101):
        items = api("GET", f"{path}{separator}per_page=100&page={page}")
        if not isinstance(items, list):
            raise SyncError(f"Expected a list from {path}")
        yield from items
        if len(items) < 100:
            return
    raise SyncError(f"Pagination limit exceeded for {path}")


def repo_path(repo):
    return f"/repos/{OWNER}/{repo}"


def file_at(repo, commit, path=PATH):
    tree = root_tree(repo, commit)
    parts = path.split("/")
    for index, part in enumerate(parts):
        entry = next((e for e in tree if e["path"] == part), None)
        if entry is None:
            return None, None
        if index < len(parts) - 1:
            if entry["type"] != "tree":
                raise SyncError(f"{part} in {path} is not a directory")
            tree = get_tree(repo, entry["sha"])
    if entry["type"] != "blob" or entry["mode"] != "100644":
        raise SyncError(f"{path} is not a regular non-executable file")
    blob = api("GET", f"{repo_path(repo)}/git/blobs/{entry['sha']}")
    if blob.get("encoding") != "base64":
        raise SyncError("Unexpected Git blob encoding")
    try:
        content = base64.b64decode("".join(blob["content"].split()), validate=True)
    except (ValueError, TypeError) as error:
        raise SyncError("Invalid Git blob content") from error
    return entry["sha"], content


def root_tree(repo, commit):
    root = api("GET", f"{repo_path(repo)}/git/commits/{commit}")["tree"]["sha"]
    return get_tree(repo, root)


def get_tree(repo, sha):
    tree = api("GET", f"{repo_path(repo)}/git/trees/{sha}")
    if tree.get("truncated"):
        raise SyncError("Tree is truncated; cannot safely inspect repository")
    return tree["tree"]


def default_commit(repo, info):
    branch = urllib.parse.quote(info["default_branch"], safe="")
    return api("GET", f"{repo_path(repo)}/commits/{branch}")["sha"]


def branch_ref(repo):
    return api("GET", f"{repo_path(repo)}/git/ref/heads/{BRANCH}", missing_ok=True)


def open_prs(repo):
    head = urllib.parse.quote(f"{OWNER}:{BRANCH}", safe="")
    return list(pages(f"{repo_path(repo)}/pulls?state=open&head={head}"))


def validate_owned_pr(repo, pr, base_branch):
    if pr["user"]["login"].lower() != BOT.lower():
        raise SyncError("Existing sync PR was not opened by the sync App")
    if pr["base"]["ref"] != base_branch:
        raise SyncError("Existing sync PR targets a different base branch")
    files = list(pages(f"{repo_path(repo)}/pulls/{pr['number']}/files"))
    if len(files) != pr["changed_files"] or len(files) != 1 or files[0]["filename"] != PATH:
        raise SyncError("Existing sync PR contains unexpected file changes")
    commits = list(pages(f"{repo_path(repo)}/pulls/{pr['number']}/commits"))
    if not commits or len(commits) != pr["commits"]:
        raise SyncError("Could not verify all sync PR commits")
    for commit in commits:
        author = commit.get("author") or {}
        if author.get("login", "").lower() != BOT.lower():
            raise SyncError("Existing sync PR contains commits not authored by the sync App")


def is_allowed(repo):
    return repo in {"wam-internal", "wam-support"} or bool(
        re.fullmatch(r"terraform-(?:azure|azuread|databricks)-[a-zA-Z0-9._-]+", repo)
    )


def discover_modules(include_all=False):
    repos = []
    for info in pages(f"/orgs/{OWNER}/repos?type=all"):
        repo = info["name"]
        if not is_allowed(repo) or info["archived"] or info["fork"]:
            continue
        if include_all:
            repos.append(repo)
        elif repo.startswith("terraform-azure-") and repo != "terraform-azure-workflows":
            commit = default_commit(repo, info)
            if any(entry["path"] == "main.tf" and entry["type"] == "blob" for entry in root_tree(repo, commit)):
                repos.append(repo)
    if not repos:
        raise SyncError("No matching repositories found; check the App's repository access")
    return sorted(repos)


def sync(repo, desired, source, source_sha, dry_run):
    if not is_allowed(repo):
        raise SyncError("Target is outside the approved WAM repository scope")
    info = api("GET", repo_path(repo))
    if info["archived"] or info["fork"]:
        raise SyncError("Target is archived or a fork")
    base = default_commit(repo, info)
    base_file_sha, current = file_at(repo, base)
    if current == desired or current == source:
        return "Already in sync"
    if current is not None and not current.startswith((MARKER, LEGACY_MARKER)):
        raise SyncError("Existing CLAUDE.md is not managed by the sync App; manual review required")

    prs = open_prs(repo)
    if len(prs) > 1:
        raise SyncError("Multiple open sync PRs found; manual review required")
    ref = branch_ref(repo)
    if prs:
        pr = api("GET", f"{repo_path(repo)}/pulls/{prs[0]['number']}")
        if ref is None:
            raise SyncError("Sync PR exists but its branch is missing")
        validate_owned_pr(repo, pr, info["default_branch"])
        head = ref["object"]["sha"]
        if pr["head"]["sha"] != head:
            raise SyncError("Sync branch changed while being inspected; retry")
        branch_file_sha, branch_content = file_at(repo, head)
        if branch_content is None or not branch_content.startswith((MARKER, LEGACY_MARKER)):
            raise SyncError("Existing sync branch has an unmanaged CLAUDE.md")
        if branch_content == desired:
            return f"PR #{pr['number']} already up to date"
        if dry_run:
            return f"Would update PR #{pr['number']}"
    else:
        if ref is not None:
            raise SyncError("Sync branch already exists without an open sync PR; manual review required")
        if dry_run:
            return "Would open a sync PR"
        api("POST", f"{repo_path(repo)}/git/refs", {"ref": f"refs/heads/{BRANCH}", "sha": base})
        branch_file_sha = base_file_sha

    payload = {
        "message": f"chore: sync {PATH} from {SOURCE}",
        "content": base64.b64encode(desired).decode("ascii"),
        "branch": BRANCH,
    }
    if branch_file_sha:
        payload["sha"] = branch_file_sha
    try:
        api("PUT", f"{repo_path(repo)}/contents/{PATH}", payload)
        if prs:
            return f"Updated PR #{pr['number']}"
        body = (
            f"Syncs `{PATH}` from [{OWNER}/{SOURCE}@{source_sha[:7]}]"
            f"(https://github.com/{OWNER}/{SOURCE}/blob/{source_sha}/{SOURCE_PATH}).\n\n"
            f"Make changes in `{SOURCE}` rather than editing this copy."
        )
        created = api("POST", f"{repo_path(repo)}/pulls", {
            "title": f"chore: sync {PATH} from {SOURCE}",
            "head": BRANCH,
            "base": info["default_branch"],
            "body": body,
        })
    except SyncError as error:
        if not prs:
            raise SyncError(
                f"{error}. Branch {BRANCH} was created; inspect it before removing or recovering it."
            ) from error
        raise
    return f"Opened PR #{created['number']}"


def main():
    dry_run = os.environ.get("DRY_RUN", "true").lower()
    if dry_run not in ("true", "false"):
        raise SyncError("DRY_RUN must be true or false")
    raw_repos = os.environ.get("TARGET_REPOSITORIES", "")
    repos = [name.strip() for name in raw_repos.split(",") if name.strip()]
    if not repos:
        raise SyncError("Specify at least one target repository")
    if len(set(repos)) != len(repos):
        raise SyncError("Target repositories must not contain duplicates")
    if "@modules" in repos or "@wam" in repos:
        if len(repos) != 1:
            raise SyncError("@modules and @wam cannot be combined with other targets")
        repos = discover_modules(include_all=repos[0] == "@wam")
    source_info = api("GET", repo_path(SOURCE))
    source_sha = default_commit(SOURCE, source_info)
    _, source = file_at(SOURCE, source_sha, SOURCE_PATH)
    if source is None or not source:
        raise SyncError("Source CLAUDE.md is missing or empty")
    desired = MARKER + source
    results = []
    for repo in repos:
        try:
            result = sync(repo, desired, source, source_sha, dry_run == "true")
            results.append((repo, result, False))
        except (SyncError, KeyError) as error:
            results.append((repo, str(error), True))
    lines = [f"### WAM instructions sync (dry run: {dry_run})", "", f"Source commit: `{source_sha}`", ""]
    for repo, result, failed in results:
        status = "ERROR" if failed else "OK"
        lines.append(f"- **{status}** `{repo}`: {result}")
    summary = "\n".join(lines) + "\n"
    print(summary)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as file:
            file.write(summary)
    return 1 if any(failed for _, _, failed in results) else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (SyncError, KeyError) as error:
        print(f"::error::{error}", file=sys.stderr)
        sys.exit(1)
