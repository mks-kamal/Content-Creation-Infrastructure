#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كتابة نص عربي على صورة، باتجاه حروف صحيح.

المشكلة: Pillow بيكتب العربي من غير وصل الحروف ومن غير اتجاه من اليمين للشمال.
الحل: arabic_reshaper (MIT) + python-bidi (LGPL-2.1) قبل الرسم.

أمثلة:
    python add_arabic_text.py --input photo.jpg --text "أسرار المونتاج" --out thumb.png
    python add_arabic_text.py --input photo.jpg --text "الحلقة ١" --bottom --out thumb.png

المتطلبات:
    pip install pillow arabic-reshaper python-bidi
    + ملف خط عربي (TTF) على جهازك
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def shape_arabic(text: str) -> str:
    import arabic_reshaper
    from bidi.algorithm import get_display

    return get_display(arabic_reshaper.reshape(text))


def main() -> None:
    parser = argparse.ArgumentParser(description="كتابة نص عربي على صورة.")
    parser.add_argument("--input", required=True, help="الصورة الأصلية")
    parser.add_argument("--text", required=True, help="النص العربي")
    parser.add_argument("--out", default="thumbnail.png", help="ملف الناتج")
    parser.add_argument(
        "--font",
        default="Cairo-Bold.ttf",
        help="مسار ملف الخط العربي (TTF/OTF). نزّل Cairo أو Amiri من Google Fonts",
    )
    parser.add_argument(
        "--position",
        default="bottom",
        choices=["top", "center", "bottom"],
        help="مكان النص",
    )
    parser.add_argument(
        "--color",
        default="#FFFFFF",
        help="لون النص بصيغة HEX (افتراضي: أبيض)",
    )
    args = parser.parse_args()

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        sys.exit("محتاج تثبيت Pillow:\n    pip install pillow")

    try:
        text = shape_arabic(args.text)
    except ImportError:
        sys.exit(
            "محتاج مكتبات العربي:\n"
            "    pip install arabic-reshaper python-bidi"
        )

    source = Path(args.input)
    if not source.exists():
        sys.exit(f"مش لاقي الصورة: {source}")

    font_path = Path(args.font)
    if not font_path.exists():
        sys.exit(
            f"مش لاقي الخط: {font_path}\n"
            "نزّل خط عربي مجاني زي Cairo من Google Fonts وحطه جنب السكريبت،\n"
            "أو استخدم --font وحدد المسار الكامل."
        )

    with Image.open(source) as image:
        image = image.convert("RGBA")
        width, height = image.size
        font_size = max(24, int(width * 0.07))
        font = ImageFont.truetype(str(font_path), font_size)

        draw = ImageDraw.Draw(image)
        box = draw.textbbox((0, 0), text, font=font)
        text_width = box[2] - box[0]
        text_height = box[3] - box[1]
        x = (width - text_width) // 2 - box[0]

        margin = int(height * 0.06)
        if args.position == "top":
            y = margin
        elif args.position == "center":
            y = (height - text_height) // 2 - box[1]
        else:
            y = height - text_height - margin - box[1]

        # ظل خفيف عشان النص يبان على أي خلفية
        shadow = int(font_size * 0.06) + 1
        draw.text((x + shadow, y + shadow), text, font=font, fill="#000000")
        draw.text((x, y), text, font=font, fill=args.color)

        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        image.convert("RGB").save(out_path, quality=95)

    print(f"تم: {out_path}")


if __name__ == "__main__":
    main()
