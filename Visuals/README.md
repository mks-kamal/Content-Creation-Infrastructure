<div dir="rtl" align="right">

# Visuals — الصور

توليد صور، إزالة خلفية، وكتابة عربي على الصور (ثامبنيل مثلاً).

## الأدوات

| الأداة | بتعمل إيه | الرخصة |
|---|---|---|
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | واجهة تشغيل موديلات توليد الصور على جهازك | GPL-3.0 |
| [FLUX.1-schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell) | موديل توليد صور سريع، مسموح تجارياً | Apache-2.0 |
| [rembg](https://github.com/danielgatis/rembg) | إزالة خلفية الصور | MIT |
| [U-2-Net](https://github.com/xuebinqin/U-2-Net) | الموديل اللي rembg بيستخدمه | Apache-2.0 |
| [Pillow](https://python-pillow.org) | قص، تكبير، كتابة، تحويل صيغ | HPND (شبه MIT) |
| ImageMagick (اختياري) | أوامر سريعة لدفعة صور | ImageMagick License |

## توليد الصور محلياً (ComfyUI + FLUX.1-schnell)

1. نزّل ComfyUI Portable لويندوز من صفحة الإصدارات في مستودعه على GitHub.
2. نزّل موديل FLUX.1-schnell من Hugging Face وحطه في `ComfyUI/models/checkpoints/`.
3. شغّل `run_nvidia_gpu.bat` وافتح العنوان اللي بيظهر في المتصفح.
4. اكتب البرومبت بالإنجليزي. موديلات الصور بتفهم الإنجليزي أفضل بكتير من العربي، والعربي فيها بيطلع حروف مقطعة.

**قبل ما تبدأ، اعرف حدود جهازك:**

| الذاكرة في الكارت | التوقع |
|---|---|
| 6 جيجا أو أقل | FLUX صعب. جرّب SD1.5 أو اشتغل على CPU ببطء |
| 8–12 جيجا | FLUX.1-schnell بنسخة fp8 شغال، الصورة بتاخد ثواني |
| 16 جيجا أو أكثر | مريح، وتقدر تجرب موديلات أكبر |

مفيش كارت قوي؟ التوليد المحلي مش هيبقى عملي. استخدم الصور اللي بتصمّمها بنفسك، أو صور مجانية من [Pexels](https://www.pexels.com) و[Unsplash](https://unsplash.com) (رخصتهم بتسمح بالاستخدام التجاري).

## إزالة الخلفية

```bash
cd Visuals/workflows
python remove_bg.py --input photo.jpg --out cutout.png
python remove_bg.py --input folder_of_images --out output_folder
```

أول مرة بينزّل موديل `u2net` (حوالي ١٧٦ ميجا). النتيجة PNG بخلفية شفافة.

## كتابة عربي على صورة (ثامبنيل)

```bash
cd Visuals/workflows
python add_arabic_text.py --input photo.jpg --text "أسرار المونتاج" --out thumb.png
```

السكريبت بيظبط اتجاه الحروف العربية صح، وبيكبّر الخط تلقائياً على حسب عرض الصورة.

## نصائح عملية

- الثامبنيل بياخد ثانية في المتصفح و٥ ثواني في إيدك: استخدم `add_arabic_text.py` عشان تعمل ١٠ نسخ بسرعة وتختار أحسنهم.
- إزالة الخلفية بتشتغل أحسن مع خلفية بسيطة أو إضاءة واضحة.
- خلي الصور في مجلد `projects/<اسم المشروع>/images` عشان تعرف ترجع لها.

</div>
