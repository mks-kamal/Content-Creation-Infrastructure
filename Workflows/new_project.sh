#!/usr/bin/env bash
# ينشئ مجلد مشروع جديد بالمقاس اللي كل السكريبتات بتتوقعه.
#
# الاستخدام:
#   bash Workflows/new_project.sh "اسم المشروع"

set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo 'الاستخدام: bash Workflows/new_project.sh "اسم المشروع"' >&2
  exit 1
fi

NAME="$1"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PROJECT="$ROOT/projects/$NAME"

if [ -d "$PROJECT" ]; then
  echo "المشروع موجود بالفعل: $PROJECT" >&2
  exit 1
fi

mkdir -p "$PROJECT"/{01_script,02_audio,03_visuals,04_edit,05_export}

cat > "$PROJECT/01_script/script.txt" <<'EOF'
# اكتب السكريبت هنا. سطر واحد لكل جملة.
# السطر القصير أسهل في التعليق الصوتي والسبتايتل.
EOF

cat > "$PROJECT/README.md" <<EOF
# $NAME

- [ ] السكريبت في \`01_script/script.txt\`
- [ ] الصوت في \`02_audio/\`
- [ ] الصور واللقطات في \`03_visuals/\`
- [ ] المونتاج والسبتايتل في \`04_edit/\`
- [ ] النسخة النهائية في \`05_export/\`
EOF

echo "تم إنشاء المشروع: $PROJECT"
echo "ابدأ بـ: $PROJECT/01_script/script.txt"
