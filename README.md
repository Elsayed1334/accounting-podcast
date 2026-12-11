# محاسبة على القهوة — موقع البودكاست

بودكاست عربي مبسط لشرح المحاسبة ومعاييرها. إعداد وتقديم: السيد إبراهيم.

- الموقع: https://elsayed1334.github.io/accounting-podcast/
- RSS: https://elsayed1334.github.io/accounting-podcast/feed.xml

## إضافة حلقة جديدة

1. حط ملف الصوت في `audio/` باسم زي `ep002-xxx.mp3` (mp3، مونو، 96k كافي، متساوي على -16 LUFS).
2. ضيف الحلقة في `episodes.json` جوه `episodes` (انسخ كائن الحلقة الأولى وغيّر: `id`, `num`, `title`, `short`, `date`, `dateLabel`, `duration` (ثواني), `durationLabel`, `audio`, `size` (بايت), `page`, `tags`, `description`).
3. ضيف كارت الحلقة في `index.html` جوه قسم «الحلقات» (نفس الشكل، غيّر `data-ep-row` و`data-play` لـ`id` الجديد).
4. اعمل صفحة `episode-00N.html` بالنسخ من `episode-001.html`.
5. ضيف `<item>` جديد في `feed.xml` (انسخ الحلقة الأولى وغيّر العنوان والوصف و`guid` و`pubDate` و`enclosure url/length` و`itunes:duration`).

مهم: `length` في `enclosure` لازم يساوي حجم الملف بالبايت بالظبط (`stat -c%s audio/file.mp3`)، و`guid` ما يتكررش أبدًا.

## الملفات

| ملف | وظيفته |
| --- | --- |
| `index.html` | الصفحة الرئيسية: أحدث حلقة + قائمة الحلقات + اشتراك + دعم |
| `episode-001.html` | صفحة الحلقة الأولى بوصفها الكامل |
| `player.js` | المشغل الثابت أسفل الصفحة (تشغيل/إيقاف، شريط تقدم، ±١٥ ثانية، سرعة ١x/١.٥x، وحفظ الموضع) |
| `style.css` | التنسيق (أخضر وذهبي، RTL) |
| `episodes.json` | بيانات الحلقات |
| `feed.xml` | RSS كامل بمعايير iTunes — نفس الرابط بيتقدم بيه على Spotify وApple Podcasts |
| `cover-1400.png` / `cover-600.jpg` | الغلاف (1400×1400 مطلوب من Apple، 600 للصفحة) |
| `audio/` | ملفات الحلقات |

## ملاحظات

- المشغل بيحفظ مكان الوقوف لكل حلقة في المتصفح، وأول ما ترجع للصفحة بيكمل من نفس المكان.
- البودكاست مجاني بالكامل، بلا إعلانات. قسم الدعم تطوعي.
- الغلاف والتصميم من إعداد صاحب البودكاست.
