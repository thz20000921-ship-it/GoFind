"""Unit tests for natural spoken script timing and anti-AI-slop checks."""

import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "calc_timing", Path(__file__).resolve().parents[1] / "scripts/calc_timing.py"
)
timing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(timing)


class SpokenTimingChecks(unittest.TestCase):
    def test_natural_colloquial_particles_pass_smoothly(self):
        lines = [
            "最怕呢知识库配不准，AI乱答复呢，赔付还得你掏钱。",
            "这套AI客服软件啊，免费白送，直接呢装到你的电脑上。",
            "我呢只收一次手工费，把你商品跟售后的知识库呢调准。",
            "店多呢想省客服钱，点我的头像嘛，发消息，拿商品表先测一下试试。",
        ]
        res = timing.analyze_lines(lines, platform="wechat")
        self.assertEqual([], res["warnings"])
        self.assertGreater(res["total_seconds"], 20.0)

    def test_catches_written_long_clause_and_excessive_commas(self):
        bad_line = ["如果你每天在电商运营过程中需要处理大量同款重复售后咨询消息的话，传统人工逐条回复不仅效率极其低下，而且夜班客服招聘成本居高不下，遇到大促更是让人崩溃，根本忙不过来。"]
        res = timing.analyze_lines(bad_line, platform="wechat")
        joined = "\n".join(res["warnings"])
        self.assertIn("长分句", joined)
        self.assertIn("连续4个以上逗号", joined)

    def test_catches_ai_jargon_and_large_duration_mismatch(self):
        slop = ["话不多说，这套工具全方位赋能团队打造闭环。"]
        res = timing.analyze_lines(slop, platform="wechat", target_seconds=30.0)
        joined = "\n".join(res["warnings"])
        self.assertIn("话不多说", joined)
        self.assertIn("赋能", joined)
        self.assertIn("闭环", joined)
        self.assertIn("相差", joined)


if __name__ == "__main__":
    unittest.main()
