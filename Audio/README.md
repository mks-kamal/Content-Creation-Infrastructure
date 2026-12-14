<div dir="rtl" align="right">

# Audio — الصوت

كل حاجة صوت في مكان واحد: تعليق صوتي من نص، تنظيف تسجيل، وتحويل كلام لنص.

## الأدوات

| الأداة | بتعمل إيه | الرخصة |
|---|---|---|
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | تحويل نص لصوت أوفلاين، فيه صوت عربي `ar_JO-kareem` | GPL-3.0 |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | تحويل الكلام لنص عربي مع توقيتات | MIT |
| [Demucs](https://github.com/facebookresearch/demucs) | فصل الكلام عن الموسيقى | MIT |
| FFmpeg | تنظيف، تسوية صوت، تحويل صيغ | LGPL-2.1+ |

## التعليق الصوتي من نص

```bash
cd Audio/workflows
python tts_piper.py --text "أهلاً بيكم في فيديو جديد" --out voice.wav
```

أو من ملف:

```bash
python tts_piper.py --file script.txt --out voice.wav --voice kareem-medium
```

أول مرة السكريبت بينزّل الموديل العربي (حوالي ٦٠ ميجا) في مجلد `models/` جوّه `Audio`.

### حقيقة لازم تعرفها عن الصوت العربي

Piper مجاني وشغال أوفلاين، بس صوته **روبوتي** ومش زي ElevenLabs. الأصوات العربية الطبيعية في السوق إما مدفوعة، أو موديلات رخصتها بتمنع الاستخدام التجاري (زي XTTS-v2). احنا اخترنا المجاني والآمن.

لو عايز جودة أعلى من غير فلوس:

1. سجّل صوتك إنت، ونضّفه بالأوامر اللي تحت. أحسن نتيجة على الإطلاق.
2. استخدم Piper للنسخة الأولى (draft) وانت بتظبط السكريبت، وسجّل النسخة النهائية بصوتك.
3. زوّد سرعة Piper شوية وحط موسيقى خفيفة تحت الصوت، بيخفي النبرة الروبوتية.

## تنظيف الصوت

```bash
cd Audio/workflows
bash clean_audio.sh normalize recording.wav clean.wav   # تسوية مستوى الصوت
bash clean_audio.sh denoise recording.wav clean.wav     # تقليل ضوضاء الخلفية
bash clean_audio.sh voice recording.wav clean.wav       # عزل الكلام من الموسيقى
```

`voice` بيستخدم Demucs، ولو مش مثبّت هتلاقي رسالة بتقولك تحطه إزاي.

## تحويل الكلام لنص

```bash
cd Audio/workflows
python transcribe.py --input voice.wav --srt subtitles.srt
```

- `--model small` أسرع وأخف، `medium` أدق في العربي (افتراضي)، `large-v3` الأدق ويحتاج جهاز قوي.
- السكريبت بيحفظ ملف `.srt` جاهز للحرق على الفيديو.

## متى تستخدم إيه

| الحالة | الأداة |
|---|---|
| عايز تعليق صوتي سريع لمسودة | Piper |
| عندك تسجيل وفيه ضوضاء | `clean_audio.sh denoise` |
| عندك فيديو وفيه موسيقى وعايز الكلام بس | `clean_audio.sh voice` |
| عايز سبتايتل من صوتك | `transcribe.py --srt` |

</div>
