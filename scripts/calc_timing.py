"""Spoken script timing, clause-length, and AI-jargon checker (no external deps)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RATES = {
    "wechat": 3.6,       # 视频号：受众偏成熟，沉稳算账语速（约 3.5~3.8 字/秒）
    "xiaohongshu": 4.0,  # 小红书：自然交流语速（约 3.8~4.2 字/秒）
    "douyin": 4.5,       # 抖音：干脆快节奏语速（约 4.5 字/秒）
}
COMMA_PAUSE = 0.20
PERIOD_PAUSE = 0.35
MAX_CLAUSE_CHARS = 15

AI_SLOP_PATTERNS = (
    "赋能", "闭环", "抓手", "颗粒度", "底层逻辑", "组合拳", "生态位",
    "你是否还在为", "在当今", "随着", "总而言之", "综上所述", "值得注意的是",
    "话不多说", "今天给大家分享", "接下来让我们", "不仅仅是", "更是通往", "进行优化", "加以调整",
)

SPOKEN_CHARS = re.compile(r"[\u4e00-\u9fff]|[A-Za-z0-9]+")
COMMAS = re.compile(r"[，、；：—]+")
PERIODS = re.compile(r"[。！？]+")
CLAUSE_SPLIT = re.compile(r"[，、；：。！？—…]+")


def count_spoken_units(text: str) -> int:
    return len(SPOKEN_CHARS.findall(text))


def analyze_lines(lines: list[str], platform: str = "wechat", rate: float | None = None,
                  target_seconds: float | None = None) -> dict:
    cps = rate if rate and rate > 0 else RATES.get(platform, 3.8)
    cursor = 0.0
    rows = []
    warnings: list[str] = []
    total_units = 0

    for idx, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line:
            continue
        units = count_spoken_units(line)
        comma_count = len(COMMAS.findall(line))
        period_count = max(1, len(PERIODS.findall(line)))
        duration = units / cps + comma_count * COMMA_PAUSE + period_count * PERIOD_PAUSE
        start, end = cursor, cursor + duration
        cursor = end
        total_units += units

        clauses = [c.strip() for c in CLAUSE_SPLIT.split(line) if c.strip()]
        long_clauses = [c for c in clauses if count_spoken_units(c) > MAX_CLAUSE_CHARS]
        if long_clauses:
            warnings.append(f"第{idx}行存在超过{MAX_CLAUSE_CHARS}字的长分句（上嘴易喘不过气）：{long_clauses[0]}")
        if comma_count >= 3 and len(PERIODS.findall(line)) <= 1:
            warnings.append(f"第{idx}行一逗到底（逗号≥3个），请拆成干脆短句")
        for slop in AI_SLOP_PATTERNS:
            if slop in line:
                warnings.append(f"第{idx}行命中AI腔/套话词「{slop}」，请改成真人唠嗑大白话")
        if duration > 6.5:
            warnings.append(f"第{idx}行单段长达 {duration:.1f}s（>6.5s），画面易单调划走，建议切分画面")

        rows.append({
            "index": idx,
            "start": round(start, 1),
            "end": round(end, 1),
            "duration": round(duration, 1),
            "units": units,
            "text": line,
        })

    if target_seconds is not None and abs(cursor - target_seconds) > 2.0:
        diff = cursor - target_seconds
        action = "删减水词" if diff > 0 else "补充实证细节或调准预设秒数"
        warnings.append(
            f"实算总时长 {cursor:.1f}s 与预设 {target_seconds:.1f}s 相差 {abs(diff):.1f}s，请{action}（严禁靠硬赶语速糊弄）"
        )

    return {
        "platform": platform,
        "rate": cps,
        "total_seconds": round(cursor, 1),
        "total_units": total_units,
        "rows": rows,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="核算口播脚本字数、物理秒数，并拦截长难句与AI套话")
    parser.add_argument("lines", nargs="*", help="逐段或逐句口播台词")
    parser.add_argument("--file", type=Path, help="按行读取纯文本台词文件（UTF-8）")
    parser.add_argument("--platform", choices=tuple(RATES), default="wechat")
    parser.add_argument("--rate", type=float, help="自定义每秒字数")
    parser.add_argument("--target", type=float, help="预设目标总秒数，用于校验是否超时或过短")
    parser.add_argument("--json", action="store_true", help="以 JSON 输出结果")
    args = parser.parse_args(argv)

    inputs = list(args.lines)
    if args.file:
        inputs.extend(args.file.read_text(encoding="utf-8").splitlines())
    if not [x for x in inputs if x.strip()]:
        parser.error("请传入台词参数或 --file 台词文件")

    result = analyze_lines(inputs, platform=args.platform, rate=args.rate, target_seconds=args.target)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    print(f"平台语速：{result['platform']} ({result['rate']} 字/秒)｜总计：{result['total_seconds']}s / {result['total_units']} 字\n")
    print("| 秒数区间 | 字数 | 单段秒 | 口播台词 |")
    print("| --- | --- | --- | --- |")
    for row in result["rows"]:
        print(f"| {row['start']:.1f}–{row['end']:.1f}s | {row['units']} | {row['duration']:.1f}s | {row['text']} |")
    if result["warnings"]:
        print("\n[审稿拦截告警]")
        for w in result["warnings"]:
            print(f"- {w}")
        return 1
    print("\nPASS：句长、气口、去AI套话与时长核算通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
