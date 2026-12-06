"""Spoken script natural timing and anti-AI-slop checker (no external deps)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RATES = {
    "wechat": 3.8,       # 视频号：自然聊天算账语速（含轻语气词约 3.8 字/秒）
    "xiaohongshu": 4.1,  # 小红书：朋友交流语速
    "douyin": 4.5,       # 抖音：干脆聊天语速
}
COMMA_PAUSE = 0.18
PERIOD_PAUSE = 0.32
MAX_CLAUSE_CHARS = 20  # 允许带自然口语垫词（呢/啊/嘛/一下试试），仅拦截真正断气的书面超长句

AI_SLOP_PATTERNS = (
    # 书面公文黑话
    "赋能", "闭环", "抓手", "颗粒度", "底层逻辑", "组合拳", "生态位",
    "你是否还在为", "在当今", "总而言之", "综上所述", "值得注意的是",
    "话不多说", "今天给大家分享", "接下来让我们", "不仅仅是", "更是通往", "进行优化", "加以调整",
    # AI 伪口语 / 老派小品编剧词（现代人日常说话极少用的假接地气词）
    "糟心", "肉疼", "闹心", "熬半宿", "掏心窝子", "拍大腿", "喂不明白", "喂准",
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
            warnings.append(f"第{idx}行存在超过{MAX_CLAUSE_CHARS}字的书面长分句（上嘴拗口）：{long_clauses[0]}")
        if comma_count >= 4 and len(PERIODS.findall(line)) <= 1:
            warnings.append(f"第{idx}行连续4个以上逗号未断句，建议自然换气断句")
        for slop in AI_SLOP_PATTERNS:
            if slop in line:
                warnings.append(f"第{idx}行命中AI腔/套话词「{slop}」，请改成真人唠嗑大白话")

        rows.append({
            "index": idx,
            "start": round(start, 1),
            "end": round(end, 1),
            "duration": round(duration, 1),
            "units": units,
            "text": line,
        })

    if target_seconds is not None and abs(cursor - target_seconds) > 5.0:
        diff = cursor - target_seconds
        warnings.append(
            f"实算总时长 {cursor:.1f}s 与参考时长 {target_seconds:.1f}s 相差 {abs(diff):.1f}s（请调整信息点数量或直接更新预设秒数，严禁为了凑秒数抠掉活人语气词变成电报腔！）"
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
    parser = argparse.ArgumentParser(description="按真人自然聊天语速实算秒数，拦截书面长难句与AI套话（不抠除自然口语词）")
    parser.add_argument("lines", nargs="*", help="逐段口播台词")
    parser.add_argument("--file", type=Path, help="按行读取纯文本台词文件（UTF-8）")
    parser.add_argument("--platform", choices=tuple(RATES), default="wechat")
    parser.add_argument("--rate", type=float, help="自定义每秒字数")
    parser.add_argument("--target", type=float, help="可选参考秒数（原则：先顺嘴说人话再算实长，不削足适履抠语气词）")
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

    print(f"平台语速：{result['platform']} ({result['rate']} 字/秒)｜实算总长：{result['total_seconds']}s / {result['total_units']} 字\n")
    print("| 秒数区间 | 字数 | 单段秒 | 口播台词 |")
    print("| --- | --- | --- | --- |")
    for row in result["rows"]:
        print(f"| {row['start']:.1f}–{row['end']:.1f}s | {row['units']} | {row['duration']:.1f}s | {row['text']} |")
    if result["warnings"]:
        print("\n[审稿拦截告警]")
        for w in result["warnings"]:
            print(f"- {w}")
        return 1
    print("\nPASS：自然气口、去AI套话与物理时长核算通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
