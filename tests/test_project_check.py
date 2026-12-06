"""Regression checks for publication/privacy boundaries, not marketing reasoning."""

import importlib.util
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


spec = importlib.util.spec_from_file_location("project_check", Path(__file__).resolve().parents[1] / "scripts/check_project.py")
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class PublicationChecks(unittest.TestCase):
    def test_links_work_after_moving_to_unicode_directory(self):
        with tempfile.TemporaryDirectory(prefix="gofind-") as temp:
            root = Path(temp) / "另一台电脑 项目"
            root.mkdir()
            (root / "方法.md").write_text('<a id="sample"></a>\n# 搜索与测量\n', encoding="utf-8")
            self.assertEqual([], checker.link_errors(root, Path("README.md"), "[方法](方法.md#sample)"))
            self.assertTrue(checker.link_errors(root, Path("README.md"), "[缺失](missing.md)"))
            self.assertTrue(checker.link_errors(root, Path("README.md"), "[缺失](方法.md#wrong)"))
            self.assertTrue(checker.link_errors(root, Path("README.md"), "[越界](../outside.md)"))

    def test_ignoring_private_directory_does_not_hide_tracked_leak(self):
        if not shutil.which("git"):
            self.skipTest("Git not available")
        with tempfile.TemporaryDirectory(prefix="gofind-") as temp:
            root = Path(temp)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / ".gitignore").write_text("/workspaces/\n", encoding="utf-8")
            (root / "workspaces").mkdir()
            private = root / "workspaces" / "客户.md"
            private.write_text("private test fixture", encoding="utf-8")
            self.assertNotIn(Path("workspaces/客户.md"), checker.public_files(root))
            subprocess.run(["git", "-C", str(root), "add", "-f", "workspaces/客户.md"], check=True)
            errors, _ = checker.check(root)
            self.assertTrue(any("private file in publication set" in e for e in errors))

    def test_credential_scan_does_not_echo_credential(self):
        with tempfile.TemporaryDirectory(prefix="gofind-") as temp:
            root = Path(temp)
            fake = "sk-" + "x" * 30
            (root / "accidental.txt").write_text(fake, encoding="utf-8")
            errors, _ = checker.check(root)
            self.assertTrue(any("possible credential" in e for e in errors))
            self.assertNotIn(fake, "\n".join(errors))

    def test_business_attachments_cannot_be_linked_from_public_docs(self):
        with tempfile.TemporaryDirectory(prefix="gofind-") as temp:
            root = Path(temp)
            (root / "workspaces").mkdir()
            (root / "workspaces/client.md").write_text("private fixture", encoding="utf-8")
            self.assertTrue(checker.link_errors(root, Path("README.md"), "[客户](workspaces/client.md)"))

    def test_web_sources_are_not_misread_as_windows_drive_paths(self):
        self.assertIsNone(checker.ABSOLUTE.search("[来源](https://example.org/source)"))
        self.assertIsNotNone(checker.ABSOLUTE.search("`" + "Z" + ":/private/file.md`"))

    def test_current_repository_passes_integrity_and_decision_architecture_checks(self):
        repo_root = Path(__file__).resolve().parents[1]
        errors, count = checker.check(repo_root)
        self.assertEqual([], errors)
        self.assertGreater(count, 30)
        expected_decision_assets = [
            "sops/01-账号定位与起号基建.md",
            "sops/02-选题矩阵与SEO排期.md",
            "sops/03-出脚本与获客钩子.md",
            "sops/04-审成品视频把关.md",
            "sops/05-数据诊断与迭代决策.md",
            "sops/06-项目管理与进度看板.md",
            "templates/content-brief.md",
            "templates/menu-widget.html",
            "knowledge/methods/account-matrix-playbook.md",
            "knowledge/methods/spoken-script-craft.md",
            "scripts/calc_timing.py",
            "knowledge/platforms/wechat.md",
            "knowledge/platforms/xiaohongshu.md",
            "knowledge/platforms/douyin.md",
        ]
        for rel in expected_decision_assets:
            self.assertTrue((repo_root / rel).is_file(), f"missing decision asset: {rel}")
        removed_legacy_assets = [
            "docs/image-engine.md",
            "docs/v2-review.md",
            "docs/verification.md",
            "scripts/image_engine.py",
            "scripts/handoff_check.py",
            "scripts/handoff_to_job.py",
            "scripts/archive_verify.py",
            "templates/handoff.md",
            "templates/delivery-evidence.md",
            "examples",
            "tests/fixtures",
            "CONTRIBUTING.md",
        ]
        for rel in removed_legacy_assets:
            self.assertFalse((repo_root / rel).exists(), f"legacy asset still present: {rel}")
        agents_text = (repo_root / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("快捷唤醒指令：「菜单」", agents_text)
        self.assertIn("menu-widget.html", agents_text)
        self.assertIn("agent-embed", agents_text)


if __name__ == "__main__":
    unittest.main()
