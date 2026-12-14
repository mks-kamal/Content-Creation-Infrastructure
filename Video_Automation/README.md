<div dir="rtl" align="right">

# Video_Automation — الفيديو والمونتاج

المونتاج البرمجي، السبتايتل العربي، والتصدير لكل منصة.

## الأدوات

| الأداة | بتعمل إيه | الرخصة |
|---|---|---|
| [FFmpeg](https://ffmpeg.org) | قص، دمج، ضغط، تحويل، حرق سبتايتل، تصدير | LGPL-2.1+ (وبعض الأجزاء GPL-2+) |
| [MoviePy](https://github.com/Zulko/moviepy) | مونتاج ببايثون: تركيب مشاهد، مقاسات، صوت | MIT |

## أوامر FFmpeg الجاهزة

```bash
cd Video_Automation/workflows
bash ffmpeg_recipes.sh            # يعرض كل الأوامر المتاحة
bash ffmpeg_recipes.sh vertical input.mp4 out.mp4        # مقاس ٩:١٦ للريلز
bash ffmpeg_recipes.sh compress input.mp4 out.mp4        # تصغير الحجم
bash ffmpeg_recipes.sh concat list.txt out.mp4           # دمج مقاطع
bash ffmpeg_recipes.sh burn-subs input.mp4 subs.srt out.mp4   # حرق سبتايتل
bash ffmpeg_recipes.sh thumbnail input.mp4 thumb.jpg     # صورة غلاف
bash ffmpeg_recipes.sh speed input.mp4 1.25 out.mp4      # تسريع
```

## السبتايتل العربي

```bash
cd Video_Automation/workflows
python subtitles_ar.py --srt subs.srt --clean --out subs_clean.srt
python subtitles_ar.py --srt subs_clean.srt --burn input.mp4 out.mp4 --font "Noto Naskh Arabic"
```

السكريبت بيعمل حاجتين:

1. **تنظيف**: يقصّر السطر الطويل، ويشيل الفراغات الزايدة، ويحافظ على اتجاه العربي.
2. **حرق**: يستخدم FFmpeg مع محرك libass اللي بيعالج وصل الحروف العربية صح. **مهم:** تحرق السبتايتل بـ FFmpeg، مش بـ MoviePy، لأن MoviePy بيرسم النص بـ Pillow وبيطلع حروف مقطعة.

نزّل خط عربي مجاني زي **Noto Naskh Arabic** أو **Cairo** (رخصة OFL) وثبّته على النظام، وبعدها اكتب اسمه في `--font`.

## المونتاج ببايثون

```bash
cd Video_Automation/workflows
python moviepy_edit.py --clips shot1.mp4 shot2.mp4 --audio voice.wav --out final.mp4
python moviepy_edit.py --clips shot1.mp4 --audio voice.wav --vertical --out reel.mp4
```

## مقاسات التصدير

| المنصة | المقاس | الإعدادات |
|---|---|---|
| يوتيوب | 1920×1080 | H.264، 30fps، صوت AAC 192k |
| ريلز / تيك توك | 1080×1920 | H.264، 30fps، صوت AAC 192k |
| يوتيوب شورتس | 1080×1920 | زي الريلز، أقصى مدة ٦٠ ثانية |

## إزاي تربط ده مع CapCut أو Premiere

مش لازم تسيب برنامجك. الاستخدام العملي:

1. استخدم FFmpeg في القص السريع والتحويل والضغط (أسرع من أي برنامج).
2. استخدم `subtitles_ar.py` تعمل سبتايتل من الصوت، وتستورد ملف `.srt` في CapCut أو Premiere وتظبط الشكل بإيدك.
3. استخدم MoviePy لما تحتاج تعمل نفس الشغل على ٢٠ فيديو بضغطة واحدة.
4. المونتاج الإبداعي والتشطيبات النهائية: CapCut أو Premiere زي ما إنت متعوّد.

</div>
