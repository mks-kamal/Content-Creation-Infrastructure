<div dir="rtl" align="right">

# التثبيت مرة واحدة

الخطوات دي بتتعمل مرة واحدة على جهازك، وبعدها كل الملفات في المستودع بتشتغل.

## 1. بايثون

1. افتح [python.org/downloads](https://www.python.org/downloads/) وحمّل Python 3.11 أو أحدث.
2. في أول شاشة في التثبيت، علّم على **Add python.exe to PATH** قبل ما تدوس Install.
3. بعد التثبيت افتح Terminal (ويندوز: اكتب `cmd` في قائمة ابدأ) واكتب:

```bash
python --version
```

لو ظهر رقم إصدار، تمام. لو ظهر خطأ، أعد التثبيت وعلّم على الخيار تاني.

## 2. FFmpeg

FFmpeg هو المحرك اللي بيقص ويدمج ويحوّل أي صوت أو فيديو.

**ويندوز (أسهل طريقة):**

```bash
winget install Gyan.FFmpeg
```

بعد كده اقفل الـ Terminal وافتحه من جديد واكتب:

```bash
ffmpeg -version
```

**ماك:**

```bash
brew install ffmpeg
```

لو ظهر `ffmpeg not found`، معناها إن مسار FFmpeg مش متسجل. أضف مجلد `bin` بتاع FFmpeg لمتغير `PATH`، أو حط مساره في ملف `.env` في المتغير `FFMPEG_BIN`.

## 3. مكتبات بايثون

من داخل مجلد المستودع:

```bash
python -m venv .venv
```

**ويندوز:**

```bash
.venv\Scripts\activate
```

**ماك ولينكس:**

```bash
source .venv/bin/activate
```

بعد كده:

```bash
pip install -r _shared/requirements.txt
```

## 4. محرر أكواد (اختياري بس مفيد)

[VS Code](https://code.visualstudio.com/) مجاني وسهل، وبيفتح مجلد المشروع ويوريك الملفات زي المستكشف في ويندوز.

## 5. تحميل الموديلات

الموديلات مش موجودة في المستودع (حجمها كبير). أول مرة تشغّل أي سكريبت هو اللي بينزّلها لوحده:

- **صوت Piper العربي**: موديل `ar_JO-kareem-medium` بينزل أول مرة من Hugging Face (حوالي 60 ميجا).
- **إزالة الخلفية**: موديل `u2net` بينزل أول مرة (حوالي 176 ميجا).
- **تحويل الكلام لنص**: موديل `medium` من faster-whisper بينزل أول مرة (حوالي 1.5 جيجا). لو النت بطيء استخدم `small`.

## 6. أول تجربة

```bash
cd Audio/workflows
python transcribe.py --help
```

لو ظهرت رسالة المساعدة، يبقى كل حاجة متظبطة.

## مشاكل شائعة

| المشكلة | الحل |
|---|---|
| `python is not recognized` | أعد تثبيت بايثون وعلّم على Add to PATH |
| `ffmpeg is not found` | ثبّت FFmpeg أو حط مساره في `FFMPEG_BIN` |
| `pip is not recognized` | استخدم `python -m pip` بدل `pip` |
| السكريبت بيقف عند تحميل موديل | النت بطيء، استنى أو استخدم موديل أصغر |
| الصوت العربي بيطلع متقطع | جرّب `ar_JO-kareem-medium` بدل `low` |

</div>
