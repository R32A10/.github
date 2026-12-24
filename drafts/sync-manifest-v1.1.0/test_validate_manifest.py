import copy
import json
import unittest
from pathlib import Path

from validate_manifest import validate_manifest_data


ROOT = Path(__file__).parent
SCHEMA = json.loads((ROOT / "schema.json").read_text(encoding="utf-8"))


def draft_target():
    return {
        "repository": "R32A10/BaziSazi",
        "enrollment_state": "draft",
        "approval": {
            "status": "pending",
            "approved_by": None,
            "approved_at": None,
            "approval_reference": None
        },
        "managed_paths": [{
            "source_path": "GLOBAL_RULES.md",
            "target_path": ".github/GLOBAL_RULES.md",
            "mode": "copy"
        }],
        "exclusions": [],
        "conflict_policy": "stop_and_require_review",
        "deletion_policy": "never_automatic",
        "last_applied": None
    }


def manifest(*targets):
    return {
        "schema_version": "1.1.0",
        "central_standards_version": "0.3.0",
        "targets": list(targets)
    }


class ManifestValidationTests(unittest.TestCase):
    def assert_valid(self, value):
        self.assertEqual(validate_manifest_data(value, SCHEMA), [])

    def assert_invalid(self, value):
        self.assertNotEqual(validate_manifest_data(value, SCHEMA), [])

    def test_empty_manifest_is_valid(self):
        self.assert_valid(manifest())

    def test_valid_draft_target(self):
        self.assert_valid(manifest(draft_target()))

    def test_valid_approved_target(self):
        target = draft_target()
        target["enrollment_state"] = "approved"
        target["approval"] = {
            "status": "approved",
            "approved_by": "R32A10",
            "approved_at": "2026-12-23T12:00:00Z",
            "approval_reference": "owner-approval-1"
        }
        self.assert_valid(manifest(target))

    def test_enrolled_pending_approval_is_rejected(self):
        target = draft_target()
        target["enrollment_state"] = "enrolled"
        self.assert_invalid(manifest(target))

    def test_approved_state_requires_complete_evidence(self):
        target = draft_target()
        target["enrollment_state"] = "approved"
        target["approval"]["status"] = "approved"
        self.assert_invalid(manifest(target))

    def test_path_traversal_is_rejected(self):
        target = draft_target()
        target["managed_paths"][0]["source_path"] = "../secret"
        self.assert_invalid(manifest(target))

    def test_absolute_and_windows_paths_are_rejected(self):
        target = draft_target()
        target["managed_paths"][0]["target_path"] = "/tmp/out"
        self.assert_invalid(manifest(target))
        target["managed_paths"][0]["target_path"] = "C:/temp/out"
        self.assert_invalid(manifest(target))

    def test_duplicate_repository_is_rejected_case_insensitively(self):
        first = draft_target()
        second = copy.deepcopy(first)
        second["repository"] = "r32a10/bazisazi"
        self.assert_invalid(manifest(first, second))

    def test_malformed_repository_segments_are_rejected(self):
        for unsafe in ("../repo", "owner/..", "owner/."):
            with self.subTest(repository=unsafe):
                target = draft_target()
                target["repository"] = unsafe
                self.assert_invalid(manifest(target))

    def test_unsafe_exclusion_patterns_are_rejected(self):
        target = draft_target()
        target["exclusions"] = ["../private/**"]
        self.assert_invalid(manifest(target))

    def test_managed_paths_must_be_literal_not_globs(self):
        for field in ("source_path", "target_path"):
            for unsafe in ("docs/*.md", "docs/file?.md", "docs/[ab].md"):
                with self.subTest(field=field, path=unsafe):
                    target = draft_target()
                    target["managed_paths"][0][field] = unsafe
                    self.assert_invalid(manifest(target))

    def test_exclusions_must_be_literal_relative_paths(self):
        target = draft_target()
        target["exclusions"] = ["docs/private", "notes/private.txt"]
        self.assert_valid(manifest(target))
        for unsafe in ("docs/private/**", "*.secret", "docs/file?.md", "docs/[ab].md"):
            with self.subTest(exclusion=unsafe):
                target = draft_target()
                target["exclusions"] = [unsafe]
                self.assert_invalid(manifest(target))

    def test_ascii_control_characters_are_rejected_in_all_path_fields(self):
        for field in ("source_path", "target_path"):
            for unsafe in ("docs/line\nbreak.md", "docs/delete\x7f.md"):
                with self.subTest(field=field, path=unsafe):
                    target = draft_target()
                    target["managed_paths"][0][field] = unsafe
                    self.assert_invalid(manifest(target))

        for unsafe in ("docs/line\nbreak.md", "docs/delete\x7f.md"):
            with self.subTest(exclusion=unsafe):
                target = draft_target()
                target["exclusions"] = [unsafe]
                self.assert_invalid(manifest(target))

    def test_exclusions_may_not_overlap_managed_target_paths(self):
        for exclusion in (
            ".github/GLOBAL_RULES.md",
            ".github",
            ".github/GLOBAL_RULES.md/child",
        ):
            with self.subTest(exclusion=exclusion):
                target = draft_target()
                target["exclusions"] = [exclusion]
                self.assert_invalid(manifest(target))

    def test_duplicate_and_overlapping_target_paths_are_rejected(self):
        duplicate = draft_target()
        duplicate["managed_paths"].append({
            "source_path": "other.md",
            "target_path": ".github/GLOBAL_RULES.md",
            "mode": "copy"
        })
        self.assert_invalid(manifest(duplicate))

        overlapping = draft_target()
        overlapping["managed_paths"].append({
            "source_path": "other.md",
            "target_path": ".github/GLOBAL_RULES.md/child.md",
            "mode": "copy"
        })
        self.assert_invalid(manifest(overlapping))

    def test_same_path_in_different_repositories_is_allowed(self):
        first = draft_target()
        second = copy.deepcopy(first)
        second["repository"] = "R32A10/AnotherRepo"
        self.assert_valid(manifest(first, second))

    def test_last_applied_version_cannot_exceed_current_central_version(self):
        target = draft_target()
        target["last_applied"] = {
            "central_version": "0.4.0",
            "target_commit": "a" * 40,
            "applied_at": "2026-12-23T12:00:00Z"
        }
        self.assert_invalid(manifest(target))

    def test_last_applied_version_equal_to_or_older_than_current_is_valid(self):
        for applied in ("0.3.0", "0.2.9"):
            with self.subTest(applied_version=applied):
                target = draft_target()
                target["last_applied"] = {
                    "central_version": applied,
                    "target_commit": "a" * 40,
                    "applied_at": "2026-12-23T12:00:00Z"
                }
                self.assert_valid(manifest(target))

    def test_malformed_datetime_is_rejected(self):
        target = draft_target()
        target["enrollment_state"] = "approved"
        target["approval"] = {
            "status": "approved",
            "approved_by": "R32A10",
            "approved_at": "yesterday",
            "approval_reference": "owner-approval-1"
        }
        self.assert_invalid(manifest(target))

    def test_every_path_segment_rejects_trailing_dot_or_space(self):
        for unsafe in ("folder./file.md", "folder /file.md", "folder/file."):
            with self.subTest(path=unsafe):
                target = draft_target()
                target["managed_paths"][0]["target_path"] = unsafe
                self.assert_invalid(manifest(target))

    def test_windows_reserved_device_names_are_rejected(self):
        for unsafe in ("CON/file.txt", "folder/NUL", "folder/COM1.log", "LPT9"):
            with self.subTest(path=unsafe):
                target = draft_target()
                target["managed_paths"][0]["target_path"] = unsafe
                self.assert_invalid(manifest(target))

    def test_git_metadata_directory_is_rejected(self):
        target = draft_target()
        target["managed_paths"][0]["target_path"] = "folder/.GIT/config"
        self.assert_invalid(manifest(target))

    def test_repeated_and_trailing_separators_are_rejected(self):
        for unsafe in ("folder//file.md", "folder/file.md/", "folder/./file.md"):
            with self.subTest(path=unsafe):
                target = draft_target()
                target["managed_paths"][0]["target_path"] = unsafe
                self.assert_invalid(manifest(target))


if __name__ == "__main__":
    unittest.main()
