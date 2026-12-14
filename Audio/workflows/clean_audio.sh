#!/usr/bin/env bash
# تنظيف الصوت بأوامر FFmpeg جاهزة (FFmpeg مجاني ومفتوح المصدر).
#
# الاستخدام:
#   bash clean_audio.sh normalize in.wav out.wav
#   bash clean_audio.sh denoise   in.wav out.wav
#   bash clean_audio.sh voice     in.wav out.wav
#   bash clean_audio.sh mono      in.wav out.wav
#   bash clean_audio.sh silence   in.wav out.wav
#
# المتطلبات: FFmpeg في الـ PATH (شوف _shared/SETUP-AR.md)

set -euo pipefail

usage() {
  cat <<'USAGE'
الاستخدام: bash clean_audio.sh <الأمر> <ملف الإدخال> <ملف الإخراج>

الأوامر:
  normalize  تسوية مستوى الصوت لمعيار البودكاست (-16 LUFS)
  denoise    تقليل ضوضاء الخلفية والهسهسة
  voice      عزل الكلام من الموسيقى (يحتاج Demucs)
  mono       تحويل الصوت لقناة واحدة 44.1kHz
  silence    قص الصمت من أول وآخر الملف
USAGE
}

if [ "$#" -lt 3 ]; then
  usage
  exit 1
fi

MODE="$1"
IN="$2"
OUT="$3"

if [ ! -f "$IN" ]; then
  echo "مش لاقي الملف: $IN" >&2
  exit 1
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "مش لاقي FFmpeg. ثبّته الأول (شوف _shared/SETUP-AR.md)." >&2
  exit 1
fi

mkdir -p "$(dirname "$OUT")"

case "$MODE" in
  normalize)
    ffmpeg -y -hide_banner -loglevel warning -i "$IN" \
      -af "loudnorm=I=-16:TP=-1.5:LRA=11" \
      -ar 48000 "$OUT"
    ;;
  denoise)
    # highpass بيشيل الهدير، afftdn بيقلل الضوضاء، dynaudnorm بيوازن المستوى
    ffmpeg -y -hide_banner -loglevel warning -i "$IN" \
      -af "highpass=f=90,afftdn=nf=-25,dynaudnorm=p=0.9" \
      -ar 48000 "$OUT"
    ;;
  voice)
    if ! command -v demucs >/dev/null 2>&1; then
      echo "الأمر voice محتاج Demucs. ثبّته بالأمر:" >&2
      echo "    pip install demucs" >&2
      exit 1
    fi
    TMPDIR="$(mktemp -d)"
    demucs --two-stems=vocals -o "$TMPDIR" "$IN" >/dev/null
    FOUND="$(find "$TMPDIR" -name 'vocals.wav' -print -quit)"
    if [ -z "$FOUND" ]; then
      echo "Demucs خلص بس مش لاقي ملف الكلام." >&2
      exit 1
    fi
    cp "$FOUND" "$OUT"
    rm -rf "$TMPDIR"
    ;;
  mono)
    ffmpeg -y -hide_banner -loglevel warning -i "$IN" \
      -ac 1 -ar 44100 "$OUT"
    ;;
  silence)
    ffmpeg -y -hide_banner -loglevel warning -i "$IN" \
      -af "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=1:stop_threshold=-45dB" \
      "$OUT"
    ;;
  *)
    echo "أمر مش معروف: $MODE" >&2
    usage
    exit 1
    ;;
esac

echo "تم: $OUT"
