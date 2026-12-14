#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""إزالة خلفية الصور باستخدام rembg (MIT).

rembg بيستخدم موديل U-2-Net (Apache-2.0) وشغال أوفلاين على جهازك.
أول تشغيل بينزّل الموديل (حوالي ١٧٦ ميجا).

أمثلة:
    python remove_bg.py --input photo.jpg --out cutout.png
    python remove_bg.py --input images/ --out images_no_bg/

المتطلبات:
    pip install "rembg[cli]" pillow
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def main() -> None:
    parser = argparse.ArgumentParser(
        description="إزالة خلفية صورة واحدة أو مجلد صور كامل."
    )
    parser.add_argument("--input", required=True, help="صورة أو مجلد صور")
    parser.add_argument("--out", help="ملف PNG للناتج، أو مجلد لو الإدخال مجلد")
    parser.add_argument(
        "--model",
        default="u2net",
        help="الموديل: u2net (افتراضي) / isnet-general-use (أدق، أبطأ)",
    )
    args = parser.parse_args()

    try:
        from rembg import new_session, remove
        from PIL import Image
    except ImportError:
        sys.exit(
            "محتاج تثبيت المكتبات:\n"
            '    pip install "rembg[cli]" pillow'
        )

    source = Path(args.input)
    if not source.exists():
        sys.exit(f"مش لاقي: {source}")

    print(f"بنحمّل الموديل {args.model} (أول مرة بس) ...")
    session = new_session(args.model)

    if source.is_dir():
        out_dir = Path(args.out or (str(source) + "_no_bg"))
        out_dir.mkdir(parents=True, exist_ok=True)
        files = sorted(p for p in source.iterdir() if p.suffix.lower() in SUPPORTED)
        if not files:
            sys.exit("مفيش صور في المجلد.")
        for index, path in enumerate(files, start=1):
            target = out_dir / (path.stem + ".png")
            with Image.open(path) as image:
                result = remove(image, session=session)
                result.save(target)
            print(f"[{index}/{len(files)}] {target.name}")
        print(f"تم. النتايج في: {out_dir}")
        return

    out_path = Path(args.out or (source.stem + "_no_bg.png"))
    with Image.open(source) as image:
        result = remove(image, session=session)
        result.save(out_path)
    print(f"تم: {out_path}")


if __name__ == "__main__":
    main()
