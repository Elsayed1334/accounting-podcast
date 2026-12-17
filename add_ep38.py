#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add episode 38 (IFRS 15) to episodes.json, reading duration/size from the mp3 itself.
Usage: python3 add_ep37.py /path/to/ep037-ifrs6.mp3
"""
import json, os, subprocess, sys

AR = '٠١٢٣٤٥٦٧٨٩'
def ar(n):
    return ''.join(AR[int(c)] if c.isdigit() else c for c in str(n))

src = sys.argv[1]
dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1', src]).decode().strip())
size = os.path.getsize(src)
secs = int(round(dur))
h, m, s = secs//3600, (secs%3600)//60, secs%60
label = ar(f'{m}:{s:02d}') if h == 0 else ar(f'{h}:{m:02d}:{s:02d}')
hms = f'{h:02d}:{m:02d}:{s:02d}'

d = json.load(open('episodes.json', encoding='utf-8'))
assert d['episodes'][-1]['num'] == 37, d['episodes'][-1]['num']

ep = {
    "id": "ep038-ifrs15",
    "num": 38,
    "numAr": ar(38),
    "title": "IFRS 15 — الإيراد من العقود مع العملاء",
    "short": "المعيار اللي غيّر طريقة الاعتراف بالإيراد: خمس خطوات واضحة، والسيطرة هي المعيار مش نقل المخاطر. الإيراد بقى رقم يقدر أي حد يتابعه.",
    "date": "2026-12-17",
    "dateLabel": "١٧ ديسمبر ٢٠٢٦",
    "pubDate": "Thu, 17 Dec 2026 11:05:00 +0300",
    "duration": round(dur, 2),
    "durationLabel": label,
    "durationHMS": hms,
    "audio": "audio/ep038-ifrs15.mp3",
    "size": size,
    "page": "episode-038.html",
    "tags": ["IFRS 15", "الإيرادات", "العقود"],
    "description": "شرح معيار IFRS 15 — الإيراد من العقود مع العملاء: نطاق المعيار ونموذج الخطوات الخمس (تحديد العقد، تحديد التزامات الأداء، تحديد سعر المعاملة، توزيع السعر، الاعتراف بالإيراد)، الاعتراف على مرور الوقت مقابل نقطة زمنية، السعر المتغير والقيود، التمويل الجوهري، تكاليف الحصول على العقد، الإفصاحات، وأخطاء شائعة.",
    "points": [
        "IFRS 15 بيحل محل معيارين قديمين ويوحّد الاعتراف بالإيراد في نموذج واحد من خمس خطوات لكل العقود مع العملاء.",
        "الخطوة الأولى تحديد العقد: لازم أطراف متفقين، وحقوق والتزامات واضحة، وشروط دفع، وجوهر تجاري، واحتمال تحصيل.",
        "الخطوة التانية تحديد التزامات الأداء: كل وعد بنقل سلعة أو خدمة متميزة للعميل هو التزام مستقل بذاته.",
        "سعر المعاملة بيتحدد بعد خصم السعر المتغير المقيد، ولو فيه فرق زمني كبير بين التسليم والدفع لازم تفصل التمويل الجوهري.",
        "الإيراد بيتعرف عند نقل السيطرة: إما على مرور الوقت لو العميل بيستلم المنفعة أثناء التنفيذ، أو في نقطة زمنية محددة.",
        "أخطاء شائعة: الاعتراف بالإيراد عند الفاتورة أو التحصيل بدل نقل السيطرة، وتجاهل الالتزامات المتميزة المنفصلة، وتوزيع الخصومات بشكل غير منطقي، وإغفال تكاليف الحصول على العقد."
    ]
}
d['episodes'].append(ep)
json.dump(d, open('episodes.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('added ep037:', label, hms, size, 'bytes, duration', round(dur,2))
