#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تنظيف وحرق السبتايتل العربي.

المشكلة الشائعة: السطر الطويل بيتقطع في نص الكلمة، والنص العربي بيتقلب اتجاهه.
السكريبت ده بيقصّر السطور، وبينضّف التوقيتات، وبيحرق السبتايتل بـ FFmpeg
اللي بيعالج وصل الحروف العربية عن طريق libass.

أمثلة:
    python subtitles_ar.py --srt subs.srt --clean --out subs_clean.srt
    python subtitles_ar.py --srt subs_clean.srt --burn video.mp4 final.mp4
    python subtitles_ar.py --srt subs.srt --burn video.mp4 final.mp4 --font "Cairo"

المتطلبات: FFmpeg في الـ PATH (للحرق فقط)
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

TIMESTAMP = re.compile(
    r"(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2},\d{3})"
)


def parse_srt(text: str) -> list[dict]:
    blocks = []
    for raw in re.split(r"\n\s*\n", text.strip()):
        lines = [line.strip() for line in raw.splitlines() if line.strip()]
        if not lines:
            continue
        index = None
        if lines[0].isdigit():
            index = lines[0]
            lines = lines[1:]
        if not lines:
            continue
        match = TIMESTAMP.search(lines[0])
        if not match:
            continue
        body = " ".join(lines[1:])
        blocks.append(
            {"index": index, "start": match.group(1), "end": match.group(2), "text": body}
        )
    return blocks


def wrap(text: str, max_chars: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) <= max_chars or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines[:2] if len(lines) > 2 else lines


def clean_blocks(blocks: list[dict], max_chars: int) -> list[dict]:
    cleaned = []
    for block in blocks:
        text = re.sub(r"\s+", " ", block["text"]).strip()
        text = re.sub(r"\s+([،.!؟:])", r"\1", text)
        if not text:
            continue
        lines = wrap(text, max_chars)
        cleaned.append({**block, "text": "\n".join(lines)})
    return cleaned


def write_srt(blocks: list[dict], path: Path) -> None:
    parts = []
    for number, block in enumerate(blocks, start=1):
        parts.append(str(number))
        parts.append(f"{block['start']} --> {block['end']}")
        parts.append(block["text"])
        parts.append("")
    path.write_text("\n".join(parts), encoding="utf-8")


def burn(video: Path, srt: Path, out: Path, font: str, size: int) -> None:
    if not shutil.which("ffmpeg"):
        sys.exit("حرق السبتايتل محتاج FFmpeg في الـ PATH (شوف _shared/SETUP-AR.md).")
    style = (
        f"FontName={font},FontSize={size},PrimaryColour=&H00FFFFFF,"
        "OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,"
        "Alignment=2,MarginV=60"
    )
    filter_value = f"subtitles='{srt.as_posix()}':force_style='{style}'"
    command = [
        "ffmpeg", "-y", "-hide_banner",
        "-i", str(video),
        "-vf", filter_value,
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-c:a", "copy",
        str(out),
    ]
    print("بنحرق السبتايتل ...")
    result = subprocess.run(command)
    if result.returncode != 0:
        sys.exit("FFmpeg وقف بمشكلة. اتأكد من مسار ملف السبتايتل ومن اسم الخط.")


def main() -> None:
    parser = argparse.ArgumentParser(description="تنظيف وحرق السبتايتل العربي.")
    parser.add_argument("--srt", required=True, help="ملف السبتايتل (.srt)")
    parser.add_argument("--clean", action="store_true", help="قصّر السطور ونضّف النص")
    parser.add_argument("--out", help="ملف السبتايتل النظيف الناتج")
    parser.add_argument("--max-chars", type=int, default=42, help="أقصى طول للسطر")
    parser.add_argument("--burn", help="ملف الفيديو اللي هيتحرق عليه السبتايتل")
    parser.add_argument("--font", default="Noto Naskh Arabic", help="اسم الخط العربي")
    parser.add_argument("--size", type=int, default=22, help="حجم الخط")
    args = parser.parse_args()

    srt_path = Path(args.srt)
    if not srt_path.exists():
        sys.exit(f"مش لاقي: {srt_path}")

    blocks = parse_srt(srt_path.read_text(encoding="utf-8"))
    if not blocks:
        sys.exit("ملف السبتايتل فاضي أو مش بصيغة SRT صحيحة.")
    print(f"عدد المقاطع: {len(blocks)}")

    working = srt_path
    if args.clean:
        blocks = clean_blocks(blocks, args.max_chars)
        working = Path(args.out or (srt_path.stem + "_clean.srt"))
        working.parent.mkdir(parents=True, exist_ok=True)
        write_srt(blocks, working)
        print(f"ملف السبتايتل النظيف: {working}")

    if args.burn:
        out_video = Path(args.out or "video_with_subs.mp4")
        burn(Path(args.burn), working, out_video, args.font, args.size)
        print(f"تم: {out_video}")


if __name__ == "__main__":
    main()
