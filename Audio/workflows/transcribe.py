#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تحويل الكلام إلى نص عربي مع توقيتات، باستخدام faster-whisper.

faster-whisper مجاني ومفتوح المصدر (MIT)، وشغال على جهازك بدون إنترنت
بعد تحميل الموديل، وبدون أي كريدت أو مفتاح.

أمثلة:
    python transcribe.py --input voice.wav
    python transcribe.py --input voice.wav --srt subtitles.srt
    python transcribe.py --input video.mp4 --model small --txt transcript.txt

المتطلبات:
    pip install faster-whisper
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def format_timestamp(seconds: float) -> str:
    if seconds < 0:
        seconds = 0.0
    millis = int(round(seconds * 1000))
    hours, millis = divmod(millis, 3_600_000)
    minutes, millis = divmod(millis, 60_000)
    secs, millis = divmod(millis, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def write_srt(segments, path: Path) -> None:
    lines = []
    for index, segment in enumerate(segments, start=1):
        text = segment.text.strip()
        if not text:
            continue
        lines.append(str(index))
        lines.append(
            f"{format_timestamp(segment.start)} --> {format_timestamp(segment.end)}"
        )
        lines.append(text)
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="تحويل الصوت أو الفيديو إلى نص عربي بتوقيتات (faster-whisper)."
    )
    parser.add_argument("--input", required=True, help="ملف الصوت أو الفيديو")
    parser.add_argument(
        "--model",
        default="medium",
        help="حجم الموديل: tiny / base / small / medium / large-v3 (افتراضي: medium)",
    )
    parser.add_argument("--language", default="ar", help="لغة الكلام (افتراضي: ar)")
    parser.add_argument("--srt", help="مسار ملف السبتايتل الناتج (.srt)")
    parser.add_argument("--txt", help="مسار ملف النص العادي الناتج (.txt)")
    parser.add_argument(
        "--device",
        default="cpu",
        help="cpu أو cuda لو عندك كارت Nvidia",
    )
    args = parser.parse_args()

    audio_path = Path(args.input)
    if not audio_path.exists():
        sys.exit(f"مش لاقي الملف: {audio_path}")

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("محتاج تثبيت faster-whisper:\n    pip install faster-whisper")

    compute_type = "float16" if args.device == "cuda" else "int8"
    print(f"بنحمّل موديل {args.model} (أول مرة بس بينزل من النت) ...")
    model = WhisperModel(args.model, device=args.device, compute_type=compute_type)

    print("بنحوّل الكلام لنص ...")
    segments, info = model.transcribe(
        str(audio_path),
        language=args.language,
        vad_filter=True,
        beam_size=5,
    )
    segments = list(segments)  # الموديل بيرجع مولد، لازم نقراه كامل

    print(f"اللغة: {info.language} — المدة: {info.duration:.1f} ثانية")

    full_text = " ".join(segment.text.strip() for segment in segments).strip()
    print("\n--- النص ---")
    print(full_text)

    if args.srt:
        srt_path = Path(args.srt)
        srt_path.parent.mkdir(parents=True, exist_ok=True)
        write_srt(segments, srt_path)
        print(f"\nملف السبتايتل: {srt_path}")

    if args.txt:
        txt_path = Path(args.txt)
        txt_path.parent.mkdir(parents=True, exist_ok=True)
        txt_path.write_text(full_text + "\n", encoding="utf-8")
        print(f"ملف النص: {txt_path}")


if __name__ == "__main__":
    main()
