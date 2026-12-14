#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تحويل نص عربي إلى صوت باستخدام Piper.

Piper أداة مجانية مفتوحة المصدر (GPL-3.0) بتشتغل أوفلاين على جهازك.
مفيش API ولا اشتراك ولا كريدت.

أمثلة:
    python tts_piper.py --text "أهلاً بيكم" --out voice.wav
    python tts_piper.py --file script.txt --out voice.wav --voice kareem-medium

المتطلبات:
    pip install piper-tts
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

BASE_URL = (
    "https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/"
    "ar/ar_JO/kareem/{quality}/ar_JO-kareem-{quality}.onnx"
)

# الأصوات العربية المتاحة في Piper
VOICES = {
    "kareem-medium": "medium",
    "kareem-low": "low",
}

MODELS_DIR = Path(__file__).resolve().parent / "models"


def download(url: str, dest: Path) -> None:
    if dest.exists() and dest.stat().st_size > 0:
        print(f"موجود بالفعل: {dest.name}")
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"بنزّل {dest.name} ...")
    tmp = dest.with_suffix(dest.suffix + ".part")
    with urllib.request.urlopen(url, timeout=120) as response, tmp.open("wb") as fh:
        shutil.copyfileobj(response, fh)
    tmp.rename(dest)
    print(f"خلص التحميل: {dest}")


def ensure_voice(voice: str) -> Path:
    quality = VOICES[voice]
    model_url = BASE_URL.format(quality=quality)
    model_path = MODELS_DIR / f"ar_JO-kareem-{quality}.onnx"
    config_path = Path(str(model_path) + ".json")
    download(model_url, model_path)
    download(model_url + ".json", config_path)
    return model_path


def piper_command() -> list[str]:
    """يرجع أمر تشغيل Piper سواء كان مثبت كأمر أو كموديول."""
    if shutil.which("piper"):
        return ["piper"]
    try:
        subprocess.run(
            [sys.executable, "-m", "piper", "--help"],
            check=True,
            capture_output=True,
        )
        return [sys.executable, "-m", "piper"]
    except Exception:
        sys.exit(
            "مش لاقي Piper. ثبّته بالأمر:\n"
            "    pip install piper-tts\n"
            "وبعدها جرّب تاني."
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="تحويل نص عربي إلى ملف WAV باستخدام Piper (مجاني وأوفلاين)."
    )
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--text", help="النص المطلوب تحويله")
    source.add_argument("--file", help="مسار ملف نصي (UTF-8)")
    parser.add_argument("--out", default="voice.wav", help="ملف الصوت الناتج")
    parser.add_argument(
        "--voice",
        default="kareem-medium",
        choices=sorted(VOICES),
        help="الصوت العربي (افتراضي: kareem-medium)",
    )
    args = parser.parse_args()

    text = args.text if args.text else Path(args.file).read_text(encoding="utf-8")
    text = text.strip()
    if not text:
        sys.exit("النص فاضي. اكتب حاجة الأول.")

    model_path = ensure_voice(args.voice)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    command = piper_command() + [
        "--model", str(model_path),
        "--output_file", str(out_path),
    ]
    print("بنولّد الصوت ...")
    result = subprocess.run(command, input=text.encode("utf-8"))
    if result.returncode != 0:
        sys.exit(
            "Piper وقف بمشكلة. جرّب تحديثه:\n"
            "    pip install -U piper-tts"
        )
    print(f"تم: {out_path}")


if __name__ == "__main__":
    main()
