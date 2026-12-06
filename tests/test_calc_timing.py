"""Unit tests for spoken script timing, clause-length, and anti-AI-slop checks."""

import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "calc_timing", Path(__file__).resolve().parents[1] / "scripts/calc_timing.py"
)
timing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(timing)


class SpokenTimingChecks(unittest.TestCase):
    def test_clean_human_spoken_lines_pass_without_warnings(self):
        lines = [
            "一天交30条视频，最怕啥？",
            "不是剪不动，是逐条改返工。",
            "招个人一天好几百，照样熬半宿。",
            "把模板和文案放进去，直接出一批草稿。",
        ]
        res = timing.analyze_lines(lines, platform="wechat", target_seconds=16.5)
        self.assertEqual([], res["warnings"])
        self.assertGreater(res["total_seconds"], 14.5)
        self.assertLess(res["total_seconds"], 18.5)

    def test_catches_long_ramblin_clause_and_comma_run_on(self):
        bad_line = ["如果你每天需要制作大量同款信息流视频的话，传统手工逐条替换镜头不仅效率极其低下，而且遇到返工时更是让人崩溃，根本交不出活。"]
        res = timing.analyze_lines(bad_line, platform="wechat")
        joined = "\n".join(res["warnings"])
        self.assertIn("长分句", joined)
        self.assertIn("一逗到底", joined)

    def test_catches_ai_jargon_and_duration_mismatch(self):
        slop = ["话不多说，这套工具全方位赋能团队打造闭环。"]
        res = timing.analyze_lines(slop, platform="wechat", target_seconds=30.0)
        joined = "\n".join(res["warnings"])
        self.assertIn("话不多说", joined)
        self.assertIn("赋能", joined)
        self.assertIn("闭环", joined)
        self.assertIn("相差", joined)


if __name__ == "__main__":
    unittest.main()
