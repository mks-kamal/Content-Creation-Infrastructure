#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تجميع فيديو من مقاطع + تعليق صوتي باستخدام MoviePy 2.x (MIT).

أمثلة:
    python moviepy_edit.py --clips shot1.mp4 shot2.mp4 --audio voice.wav --out final.mp4
    python moviepy_edit.py --clips shot1.mp4 --audio voice.wav --vertical --out reel.mp4

ملاحظة مهمة: MoviePy بيرسم النص العربي بحروف مقطعة، فمتحطش نص عربي هنا.
حرق السبتايتل العربي بيتم بـ FFmpeg (شوف subtitles_ar.py).

المتطلبات:
    pip install "moviepy>=2.0"
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="تجميع مقاطع فيديو مع تعليق صوتي وتصدير ملف نهائي."
    )
    parser.add_argument("--clips", nargs="+", required=True, help="ملفات الفيديو بالترتيب")
    parser.add_argument("--audio", help="ملف التعليق الصوتي (اختياري)")
    parser.add_argument("--out", default="final.mp4", help="ملف الفيديو الناتج")
    parser.add_argument("--vertical", action="store_true", help="تصدير 1080×1920")
    parser.add_argument("--fps", type=int, default=30, help="عدد الإطارات في الثانية")
    args = parser.parse_args()

    try:
        from moviepy import AudioFileClip, VideoFileClip, concatenate_videoclips
    except ImportError:
        sys.exit('محتاج تثبيت MoviePy:\n    pip install "moviepy>=2.0"')

    paths = [Path(p) for p in args.clips]
    missing = [str(p) for p in paths if not p.exists()]
    if missing:
        sys.exit("مش لاقي المقاطع دي:\n  " + "\n  ".join(missing))

    clips = []
    for path in paths:
        clip = VideoFileClip(str(path))
        if args.vertical:
            # نكبّر لأطول بعد مطلوب وبعدين نقص المنتصف بمقاس ٩:١٦
            scale = 1920 / clip.h
            clip = clip.resized(scale)
            target_width = 1080
            if clip.w > target_width:
                clip = clip.cropped(
                    x_center=clip.w / 2,
                    width=target_width,
                )
        clips.append(clip)

    final = concatenate_videoclips(clips, method="compose")

    audio_clip = None
    if args.audio:
        audio_path = Path(args.audio)
        if not audio_path.exists():
            sys.exit(f"مش لاقي ملف الصوت: {audio_path}")
        audio_clip = AudioFileClip(str(audio_path))
        # لو الصوت أطول من الفيديو، نقصّر على مدة الفيديو
        if audio_clip.duration > final.duration:
            audio_clip = audio_clip.subclipped(0, final.duration)
        final = final.with_audio(audio_clip)

    print(f"بنصدّر: {args.out} (المدة {final.duration:.1f} ثانية)")
    final.write_videofile(
        args.out,
        fps=args.fps,
        codec="libx264",
        audio_codec="aac",
        preset="medium",
        threads=4,
    )

    final.close()
    if audio_clip is not None:
        audio_clip.close()
    for clip in clips:
        clip.close()
    print(f"تم: {args.out}")


if __name__ == "__main__":
    main()
