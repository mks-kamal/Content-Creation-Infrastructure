#!/usr/bin/env bash
# أوامر FFmpeg جاهزة لشغل المونتاج اليومي.
# FFmpeg مجاني ومفتوح المصدر (LGPL-2.1+).
#
# الاستخدام: bash ffmpeg_recipes.sh <الأمر> [المدخلات...]

set -euo pipefail

usage() {
  cat <<'USAGE'
الاستخدام: bash ffmpeg_recipes.sh <الأمر> [المدخلات...]

الأوامر:
  vertical   <in> <out>              قص لوسط الفيديو بمقاس 1080x1920
  square     <in> <out>              قص لمربع 1080x1080
  compress   <in> <out>              ضغط بحجم أقل مع جودة معقولة
  concat     <list.txt> <out>        دمج مقاطع (كل سطر في الملف: file 'clip.mp4')
  burn-subs  <in> <srt> <out> [font] حرق سبتايتل عربي على الفيديو
  extract-audio <in> <out>           سحب الصوت من الفيديو
  thumbnail  <in> <out.jpg> [ثانية]  صورة غلاف من الفيديو
  speed      <in> <سرعة> <out>       تسريع أو تبطيء (مثال: 1.25 أو 0.8)
  gif        <in> <out.gif> [ثانية]  تحويل مقطع قصير لصورة متحركة
  info       <in>                    معلومات الملف
USAGE
}

if [ "$#" -lt 2 ]; then
  usage
  exit 1
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "مش لاقي FFmpeg. ثبّته الأول (شوف _shared/SETUP-AR.md)." >&2
  exit 1
fi

CMD="$1"; shift

case "$CMD" in
  vertical)
    IN="$1"; OUT="$2"
    ffmpeg -y -hide_banner -i "$IN" \
      -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" \
      -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 192k "$OUT"
    ;;
  square)
    IN="$1"; OUT="$2"
    ffmpeg -y -hide_banner -i "$IN" \
      -vf "scale=1080:1080:force_original_aspect_ratio=increase,crop=1080:1080" \
      -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 192k "$OUT"
    ;;
  compress)
    IN="$1"; OUT="$2"
    ffmpeg -y -hide_banner -i "$IN" \
      -c:v libx264 -preset slow -crf 24 -c:a aac -b:a 128k \
      -movflags +faststart "$OUT"
    ;;
  concat)
    LIST="$1"; OUT="$2"
    if [ ! -f "$LIST" ]; then
      echo "مش لاقي ملف القائمة: $LIST" >&2
      exit 1
    fi
    ffmpeg -y -hide_banner -f concat -safe 0 -i "$LIST" -c copy "$OUT"
    ;;
  burn-subs)
    IN="$1"; SRT="$2"; OUT="$3"; FONT="${4:-Noto Naskh Arabic}"
    ffmpeg -y -hide_banner -i "$IN" \
      -vf "subtitles='$SRT':force_style='FontName=$FONT,FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=60'" \
      -c:v libx264 -preset medium -crf 20 -c:a copy "$OUT"
    ;;
  extract-audio)
    IN="$1"; OUT="$2"
    ffmpeg -y -hide_banner -i "$IN" -vn -c:a pcm_s16le -ar 48000 "$OUT"
    ;;
  thumbnail)
    IN="$1"; OUT="$2"; AT="${3:-2}"
    ffmpeg -y -hide_banner -ss "$AT" -i "$IN" -frames:v 1 -q:v 2 "$OUT"
    ;;
  speed)
    IN="$1"; RATE="$2"; OUT="$3"
    ffmpeg -y -hide_banner -i "$IN" \
      -filter_complex "[0:v]setpts=PTS/${RATE}[v];[0:a]atempo=${RATE}[a]" \
      -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 20 -c:a aac "$OUT"
    ;;
  gif)
    IN="$1"; OUT="$2"; START="${3:-0}"
    ffmpeg -y -hide_banner -ss "$START" -t 3 -i "$IN" \
      -vf "fps=15,scale=640:-1:flags=lanczos" "$OUT"
    ;;
  info)
    ffprobe -hide_banner "$1"
    ;;
  *)
    echo "أمر مش معروف: $CMD" >&2
    usage
    exit 1
    ;;
esac

if [ "$CMD" != "info" ]; then
  echo "تم: ${OUT:-}"
fi
