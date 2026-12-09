import base64
import importlib.util
import pathlib
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("wam_sync", pathlib.Path(__file__).with_name("wam-sync.py"))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)
FILE_AT = sync.file_at

REPO = "terraform-azure-sa"
SOURCE = b"# WAM instructions\n"
DESIRED = sync.MARKER + SOURCE
INFO = {"default_branch": "main", "archived": False, "fork": False}


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.api = patch.object(sync, "api").start()
        self.commit = patch.object(sync, "default_commit", return_value="base").start()
        self.file = patch.object(sync, "file_at", return_value=(None, None)).start()
        self.prs = patch.object(sync, "open_prs", return_value=[]).start()
        self.ref = patch.object(sync, "branch_ref", return_value=None).start()
        self.pages = patch.object(sync, "pages").start()
        self.addCleanup(patch.stopall)

        def fake_api(method, path, data=None, missing_ok=False):
            if method == "GET" and path == sync.repo_path(REPO):
                return INFO
            if method == "POST" and path.endswith("/pulls"):
                return {"number": 42}
            return {}

        self.api.side_effect = fake_api

    def run_sync(self, dry_run=True):
        return sync.sync(REPO, DESIRED, SOURCE, "a" * 40, dry_run)

    def test_dry_run_never_writes(self):
        self.assertEqual(self.run_sync(), "Would open a sync PR")
        self.assertTrue(all(call.args[0] == "GET" for call in self.api.call_args_list))

    def test_creates_branch_file_and_pull_request(self):
        self.assertEqual(self.run_sync(False), "Opened PR #42")
        writes = [call for call in self.api.call_args_list if call.args[0] != "GET"]
        self.assertEqual([call.args[0] for call in writes], ["POST", "PUT", "POST"])
        self.assertEqual(writes[0].args[2], {"ref": "refs/heads/" + sync.BRANCH, "sha": "base"})
        self.assertNotIn("sha", writes[1].args[2])

    def test_rejects_unmanaged_existing_file(self):
        self.file.return_value = ("sha", b"repository-specific rules")
        with self.assertRaisesRegex(sync.SyncError, "not managed"):
            self.run_sync(False)
        self.assertTrue(all(call.args[0] == "GET" for call in self.api.call_args_list))

    def test_existing_identical_source_needs_no_write(self):
        self.file.return_value = ("sha", SOURCE)
        self.assertEqual(self.run_sync(False), "Already in sync")
        self.prs.assert_not_called()

    def test_existing_legacy_copy_can_be_migrated(self):
        self.file.return_value = ("old-sha", sync.LEGACY_MARKER + SOURCE)
        self.assertEqual(self.run_sync(False), "Opened PR #42")
        writes = [call for call in self.api.call_args_list if call.args[0] == "PUT"]
        self.assertEqual(writes[0].args[2]["sha"], "old-sha")
        self.assertEqual(base64.b64decode(writes[0].args[2]["content"]), DESIRED)

    def test_reads_nested_source_file(self):
        responses = {
            f"{sync.repo_path(sync.SOURCE)}/git/commits/commit": {"tree": {"sha": "root"}},
            f"{sync.repo_path(sync.SOURCE)}/git/trees/root": {
                "tree": [{"path": "standards", "type": "tree", "sha": "standards"}]
            },
            f"{sync.repo_path(sync.SOURCE)}/git/trees/standards": {
                "tree": [{"path": "wam", "type": "tree", "sha": "wam"}]
            },
            f"{sync.repo_path(sync.SOURCE)}/git/trees/wam": {
                "tree": [{"path": "CLAUDE.md", "type": "blob", "mode": "100644", "sha": "file"}]
            },
            f"{sync.repo_path(sync.SOURCE)}/git/blobs/file": {
                "encoding": "base64", "content": base64.b64encode(SOURCE).decode()
            },
        }
        self.api.side_effect = lambda method, path: responses[path]
        self.assertEqual(FILE_AT(sync.SOURCE, "commit", sync.SOURCE_PATH), ("file", SOURCE))

    def test_orphan_branch_is_not_overwritten(self):
        self.ref.return_value = {"object": {"sha": "other"}}
        with self.assertRaisesRegex(sync.SyncError, "without an open sync PR"):
            self.run_sync(False)
        self.assertTrue(all(call.args[0] == "GET" for call in self.api.call_args_list))

    def existing_pr(self, author=sync.BOT):
        self.prs.return_value = [{"number": 5}]
        self.ref.return_value = {"object": {"sha": "head"}}
        pr = {
            "number": 5,
            "user": {"login": sync.BOT},
            "base": {"ref": "main"},
            "head": {"sha": "head"},
            "changed_files": 1,
            "commits": 1,
        }
        self.file.side_effect = [("base-sha", sync.MARKER + b"old base"), ("head-sha", sync.MARKER + b"old")]
        self.pages.side_effect = lambda path: iter(
            [{"filename": "CLAUDE.md"}] if path.endswith("/files") else [{"author": {"login": author}}]
        )
        previous = self.api.side_effect

        def fake_api(method, path, data=None, missing_ok=False):
            if method == "GET" and path.endswith("/pulls/5"):
                return pr
            return previous(method, path, data, missing_ok)

        self.api.side_effect = fake_api

    def test_updates_owned_pr_without_resetting_branch(self):
        self.existing_pr()
        self.assertEqual(self.run_sync(False), "Updated PR #5")
        writes = [call for call in self.api.call_args_list if call.args[0] != "GET"]
        self.assertEqual(len(writes), 1)
        self.assertEqual(writes[0].args[0], "PUT")
        self.assertEqual(writes[0].args[2]["sha"], "head-sha")

    def test_rejects_human_commit(self):
        self.existing_pr(author="human")
        with self.assertRaisesRegex(sync.SyncError, "not authored"):
            self.run_sync(False)
        self.assertTrue(all(call.args[0] == "GET" for call in self.api.call_args_list))

    def test_partial_creation_reports_branch_left_behind(self):
        previous = self.api.side_effect

        def fake_api(method, path, data=None, missing_ok=False):
            if method == "PUT":
                raise sync.SyncError("write denied")
            return previous(method, path, data, missing_ok)

        self.api.side_effect = fake_api
        with self.assertRaisesRegex(sync.SyncError, "Branch wam/sync-claude-md was created"):
            self.run_sync(False)

    def test_rejects_existing_pr_with_other_files(self):
        self.existing_pr()
        self.pages.side_effect = lambda path: iter(
            [{"filename": "other.tf"}] if path.endswith("/files") else [{"author": {"login": sync.BOT}}]
        )
        with self.assertRaisesRegex(sync.SyncError, "unexpected file changes"):
            self.run_sync(False)
        self.assertTrue(all(call.args[0] == "GET" for call in self.api.call_args_list))

    def test_rejects_disallowed_target(self):
        with self.assertRaisesRegex(sync.SyncError, "outside"):
            sync.sync("unrelated-repository", DESIRED, SOURCE, "a" * 40, False)
        self.api.assert_not_called()

    def test_discovers_only_unarchived_azure_modules(self):
        self.pages.return_value = iter([
            dict(INFO, name=REPO),
            dict(INFO, name="terraform-azure-workflows"),
            dict(INFO, name="terraform-azuread-example"),
            dict(INFO, name="terraform-azure-old", archived=True),
            dict(INFO, name="terraform-azure-empty"),
        ])
        with patch.object(sync, "root_tree", side_effect=lambda repo, commit: (
            [{"path": "main.tf", "type": "blob"}] if repo == REPO else []
        )):
            self.assertEqual(sync.discover_modules(), [REPO])

    def test_discovers_all_wam_patterns_without_source_or_archived_repos(self):
        names = [
            REPO, "terraform-azure-workflows", "terraform-azuread-example",
            "terraform-databricks-example", "wam-internal", "wam-support",
            "cn-storm-troopers", "unrelated",
        ]
        self.pages.return_value = iter(
            [dict(INFO, name=name) for name in names]
            + [dict(INFO, name="terraform-azure-old", archived=True)]
            + [dict(INFO, name="terraform-azure-fork", fork=True)]
        )
        self.assertEqual(sync.discover_modules(include_all=True), sorted(names[:6]))
        self.commit.assert_not_called()


if __name__ == "__main__":
    unittest.main()
