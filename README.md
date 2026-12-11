# محاسبة على القهوة — موقع البودكاست

بودكاست عربي مبسط لشرح المحاسبة ومعاييرها. إعداد وتقديم: السيد إبراهيم.

- الموقع: https://elsayed1334.github.io/accounting-podcast/
- RSS: https://elsayed1334.github.io/accounting-podcast/feed.xml
- صفحة الخدمات: https://elsayed1334.github.io/accounting-podcast/services.html

## إضافة حلقة جديدة

1. حط ملف الصوت في `audio/` باسم زي `ep005-xxx.mp3` (mp3، مونو 96k، متساوي على -16 LUFS).
2. ضيف كائن الحلقة في `episodes.json` جوه `episodes` (انسخ أي حلقة وغيّر: `id`, `num`, `numAr`, `title`, `short`, `date`, `dateLabel`, `pubDate`, `duration` بالثواني, `durationLabel`, `durationHMS`, `audio`, `size` (بايت), `page`, `tags`, `description`, `points`).
3. شغّل `python3 build.py` — بيولّد `index.html` وصفحات الحلقات `episode-00N.html` و`feed.xml` من نفس الملف.
4. ارفع التغييرات.

مهم:
- `size` لازم يساوي حجم الملف بالبايت بالظبط (`stat -c%s audio/file.mp3`)، و`guid` في الـfeed ثابت لكل حلقة وما يتكررش.
- الغلاف 1400×1400 مطلوب من Apple، ونسخة 600×600 للصفحة.

## الملفات

| ملف | وظيفته |
| --- | --- |
| `build.py` | مولّد الصفحات والـfeed من `episodes.json` |
| `episodes.json` | بيانات الحلقات (المصدر الوحيد) |
| `index.html` | الرئيسية: أحدث حلقة + قائمة الحلقات + اشتراك + دعم |
| `episode-00N.html` | صفحة كل حلقة بوصفها الكامل |
| `services.html` | صفحة الخدمات (مواقع/تطبيقات) ونموذج واتساب — بدون أسعار |
| `player.js` | المشغل الثابت (تشغيل/إيقاف، شريط تقدم، ±١٥ ثانية، ١x/١.٥x، حفظ الموضع) |
| `style.css` | التنسيق (أخضر وذهبي، RTL) |
| `feed.xml` | RSS كامل بمعايير iTunes — نفس الرابط لـSpotify وApple Podcasts |
| `cover-1400.png` / `cover-600.jpg` | الغلاف |
| `audio/` | ملفات الحلقات |

## ملاحظات

- المشغل بيحفظ مكان الوقوف لكل حلقة في المتصفح.
- البودكاست مجاني بالكامل، بلا إعلانات. قسم الدعم تطوعي.
- صفحة الخدمات: الأسعار مش مكتوبة على الموقع — بتتحدد بعد معرفة التفاصيل، والزرار بيفتح واتساب برسالة جاهزة.
