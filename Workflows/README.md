<div dir="rtl" align="right">

# Workflows — خط الإنتاج الكامل

الفولدر ده بيربط مراحل الشغل ببعضها، عشان المشروع الجديد يمشي بترتيب واضح من غير ما تعيد البحث أو تبني من الصفر.

## الخط الكامل لفيديو واحد

```text
١. فكرة وسكريبت        Scripts/          Ollama + القوالب
٢. صوت                 Audio/            Piper (تعليق صوتي) أو تسجيلك + تنظيف
٣. صور ومواد           Visuals/          FLUX.1-schnell + rembg
٤. مونتاج              Video_Automation/ MoviePy أو FFmpeg
٥. سبتايتل             Audio/ + Video_Automation/  faster-whisper ثم حرق بـ FFmpeg
٦. تصدير              Video_Automation/ ffmpeg_recipes.sh
```

## مشروع جديد في ٣ ثواني

```bash
bash Workflows/new_project.sh "اسم المشروع"
```

بيعمل مجلد بالمقاس ده:

```text
projects/اسم المشروع/
  01_script/     السكريبت والملاحظات
  02_audio/      التعليق الصوتي والتسجيلات
  03_visuals/    الصور واللقطات
  04_edit/       ملفات المشروع والسبتايتل
  05_export/     النسخ النهائية
```

## خطوات التنفيذ بالتفصيل

### ١. السكريبت

```bash
cd Scripts
ollama run qwen2.5:7b "$(cat templates/script-structure.md)"
```

اكتب السكريبت في `01_script/script.txt`، سطر لكل جملة. السطر القصير أسهل في التعليق الصوتي والسبتايتل.

### ٢. التعليق الصوتي

```bash
cd Audio/workflows
python tts_piper.py --file ../../projects/اسم\ المشروع/01_script/script.txt \
  --out ../../projects/اسم\ المشروع/02_audio/voice.wav
```

عايز صوتك إنت؟ سجّل، وبعدها:

```bash
bash clean_audio.sh denoise recording.wav voice_clean.wav
```

### ٣. الصور

```bash
cd Visuals/workflows
python remove_bg.py --input ../../projects/اسم\ المشروع/03_visuals/ --out ../../projects/اسم\ المشروع/03_visuals/cutouts/
```

### ٤. المونتاج

```bash
cd Video_Automation/workflows
python moviepy_edit.py --clips ../../projects/اسم\ المشروع/03_visuals/shot1.mp4 shot2.mp4 \
  --audio ../../projects/اسم\ المشروع/02_audio/voice.wav \
  --out ../../projects/اسم\ المشروع/04_edit/rough.mp4
```

### ٥. السبتايتل

```bash
python ../../Audio/workflows/transcribe.py --input ../../projects/اسم\ المشروع/02_audio/voice.wav \
  --srt ../../projects/اسم\ المشروع/04_edit/subs.srt
python subtitles_ar.py --srt ../../projects/اسم\ المشروع/04_edit/subs.srt --clean \
  --out ../../projects/اسم\ المشروع/04_edit/subs_clean.srt
python subtitles_ar.py --srt ../../projects/اسم\ المشروع/04_edit/subs_clean.srt \
  --burn ../../projects/اسم\ المشروع/04_edit/rough.mp4 \
  ../../projects/اسم\ المشروع/05_export/final.mp4
```

### ٦. التصدير

```bash
bash ffmpeg_recipes.sh vertical final.mp4 reel.mp4
bash ffmpeg_recipes.sh compress final.mp4 final_web.mp4
```

## قواعد بتوفر عليك وقت

1. **متعملش حاجة مرتين.** السكريبت اللي كتبته مرة، احفظه في `01_script` كمرجع للمشاريع الجاية.
2. **الموديلات محتاجة مساحة.** سيب ٥ جيجا على الأقل فاضية قبل أول تشغيل.
3. **النت مرة واحدة.** بعد تحميل الموديلات كل حاجة بتشتغل أوفلاين.
4. **راجع العربي بإيدك.** أي نص من موديل أو من تحويل صوت لنص، راجعه قبل النشر.

</div>
