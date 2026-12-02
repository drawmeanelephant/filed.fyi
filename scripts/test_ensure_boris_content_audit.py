#!/usr/bin/env python3
"""Focused local-resolution tests for the boris-content-audit provisioner."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ENSURE_SCRIPT = PROJECT_ROOT / "scripts" / "ensure-boris-content-audit.sh"
VERSION_CONFIG = PROJECT_ROOT / "metadata" / "boris-content-audit-version.json"
PINNED_COMMIT = json.loads(VERSION_CONFIG.read_text(encoding="utf-8"))["commit"]


def make_executable(path: Path, content="#!/bin/sh\nexit 0\n"):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    path.chmod(0o755)


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class EnsureBorisContentAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="test_boris_content_audit_")
        self.addCleanup(self.temp.cleanup)
        self.repo_root = Path(self.temp.name) / "filed.fyi"
        (self.repo_root / "bin").mkdir(parents=True)
        (self.repo_root / "metadata").mkdir(parents=True)
        (self.repo_root / "scripts").mkdir(parents=True)
        shutil.copy(ENSURE_SCRIPT, self.repo_root / "scripts" / "ensure-boris-content-audit.sh")
        shutil.copy(VERSION_CONFIG, self.repo_root / "metadata" / "boris-content-audit-version.json")
        os.chmod(self.repo_root / "scripts" / "ensure-boris-content-audit.sh", 0o755)
        self.script = self.repo_root / "scripts" / "ensure-boris-content-audit.sh"

    def run_script(self, env_override=None, args=None):
        env = os.environ.copy()
        for key in (
            "BORIS_CONTENT_AUDIT_BIN",
            "BORIS_CONTENT_AUDIT_AUTO_PROVISION",
            "BORIS_CONTENT_AUDIT_COMMIT",
            "BORIS_CONTENT_AUDIT_COMMIT_OVERRIDE",
        ):
            env.pop(key, None)
        if env_override:
            env.update(env_override)
        return subprocess.run(
            [str(self.script)] + (args or []),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd=self.repo_root,
            env=env,
            check=False,
        )

    def test_explicit_binary_resolves_to_absolute_single_stdout_line(self):
        external = Path(self.temp.name) / "external-boris-content-audit"
        make_executable(external)
        result = self.run_script({"BORIS_CONTENT_AUDIT_BIN": str(external)})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip().splitlines(), [str(external)])

    def test_existing_binary_with_matching_manifest_is_reused(self):
        target = self.repo_root / "bin" / "boris-content-audit"
        make_executable(target)
        manifest = {
            "binary": str(target),
            "source": "test",
            "repository": "test-repo",
            "ref": "v0.8.2",
            "commit": PINNED_COMMIT,
            "zig_version": "0.16.0",
            "checksum": file_sha256(target),
            "built_at": "2026-01-01T00:00:00Z",
        }
        (self.repo_root / "bin" / "boris-content-audit.json").write_text(
            json.dumps(manifest), encoding="utf-8"
        )
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip().splitlines(), [str(target)])

    def test_mismatched_manifest_fails_closed_without_provision_permission(self):
        target = self.repo_root / "bin" / "boris-content-audit"
        make_executable(target)
        (self.repo_root / "bin" / "boris-content-audit.json").write_text(
            json.dumps({"commit": PINNED_COMMIT, "checksum": "wrong"}), encoding="utf-8"
        )
        result = self.run_script()
        self.assertEqual(result.returncode, 1)
        self.assertIn("--provision", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_missing_binary_fails_closed_without_provision_permission(self):
        result = self.run_script()
        self.assertEqual(result.returncode, 1)
        self.assertIn("boris-content-audit binary is not available", result.stderr)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
