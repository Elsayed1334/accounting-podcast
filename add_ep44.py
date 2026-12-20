#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add episode 44 (IFRS 2) to episodes.json, reading duration/size from the mp3 itself."""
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
assert d['episodes'][-1]['num'] == 43, d['episodes'][-1]['num']

ep = {
    "id": "ep044-ifrs2",
    "num": 44,
    "numAr": ar(44),
    "title": "IFRS 2 — المدفوعات على أساس الأسهم: من المنحة لآخر قيد",
    "short": "إصدار أسهم للموظفين مش «من غير فلوس» — دي تكلفة بتتحمل على المساهمين. الحلقة بتمشي من تاريخ المنحة لآخر قيد: القيمة العادلة، شروط السوق وغير السوقية، التسوية النقدية، والتعديل والإلغاء.",
    "date": "2026-12-20",
    "dateLabel": "٢٠ ديسمبر ٢٠٢٦",
    "pubDate": "Sun, 20 Dec 2026 10:48:00 +0300",
    "duration": round(dur, 2),
    "durationLabel": label,
    "durationHMS": hms,
    "audio": "audio/ep044-ifrs2.mp3",
    "size": size,
    "page": "episode-044.html",
    "tags": ["IFRS 2", "المدفوعات على أساس الأسهم", "خيارات الأسهم"],
    "description": "شرح معيار IFRS 2 — المدفوعات على أساس الأسهم: ليه إصدار الأسهم للموظفين تكلفة حقيقية على المساهمين، نطاق المعيار وأنواع التسوية التلاتة (أدوات ملكية، نقد، خيار تسوية)، القياس بالقيمة العادلة في تاريخ المنح وعدم إعادة القياس في التسوية بأدوات الملكية، شروط السوق مقابل الشروط غير السوقية وإزاي كل نوع بيتعامل، تقييم الخيارات ومدخلاته، التسوية النقدية وإعادة قياس الالتزام كل فترة، التعديلات والإلغاء والتسويات، المنح الجماعية في المجموعات، الإفصاحات، والمعالجة الضريبية والزكوية في السعودية ومصر — مع تلات أمثلة رقمية بقيود يومية.",
    "points": [
        "المدفوعات على أساس الأسهم تكلفة حقيقية بتتحمل في قائمة الدخل، حتى لو مفيش أي تدفق نقدي خارج من الشركة.",
        "التسوية بأدوات الملكية بتتقاس بالقيمة العادلة في تاريخ المنح، ومش بتعاد قياسها بعد كده مهما تحرك سعر السهم.",
        "شروط السوق بتدخل في نموذج التقييم، والشروط غير السوقية بتدخل في تقدير عدد الأدوات اللي هتستحق.",
        "التسوية النقدية بتبقى التزام بيتعاد قياسه في كل تاريخ تقرير، فالمصروف الإجمالي بيتحرك مع سعر السهم.",
        "التعديل اللي بيزود القيمة بيعمل مصروف إضافي، والإلغاء بيعمل مصروف فوري للمتبقي."
    ]
}
d['episodes'].append(ep)
json.dump(d, open('episodes.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('added ep044:', label, hms, size, 'bytes, duration', round(dur,2))
