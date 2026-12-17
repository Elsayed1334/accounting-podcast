#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add episode 37 (IFRS 6) to episodes.json, reading duration/size from the mp3 itself.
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
assert d['episodes'][-1]['num'] == 36, d['episodes'][-1]['num']

ep = {
    "id": "ep037-ifrs6",
    "num": 37,
    "numAr": ar(37),
    "title": "IFRS 6 — استكشاف وتقييم الموارد المعدنية",
    "short": "المعيار اللي بيحكم أول مرحلة في صناعة التعدين: مرحلة الاستكشاف. مش بيقولك تقيس إزاي، بيقولك اعترف بأصول الاستكشاف والتقييم واختبر اضمحلالها.",
    "date": "2026-12-17",
    "dateLabel": "١٧ ديسمبر ٢٠٢٦",
    "pubDate": "Thu, 17 Dec 2026 10:20:00 +0300",
    "duration": round(dur, 2),
    "durationLabel": label,
    "durationHMS": hms,
    "audio": "audio/ep037-ifrs6.mp3",
    "size": size,
    "page": "episode-037.html",
    "tags": ["IFRS 6", "الاستكشاف والتقييم", "التعدين"],
    "description": "شرح معيار IFRS 6 — استكشاف وتقييم الموارد المعدنية: نطاق المعيار ومتى ينطبق، الإعفاء من تطبيق بقية المعايير على أصول الاستكشاف والتقييم، سياسة المحاسبة وثباتها، الاعتراف بالأصول والقياس بالتكلفة، إعادة التصنيف عند توفر الأدلة الفنية والجدوى التجارية، اختبار الاضمحلال ومؤشراته، الإفصاحات المطلوبة، وأخطاء شائعة.",
    "points": [
        "IFRS 6 معيار مؤقت ومحدود النطاق: بيتعامل مع أصول الاستكشاف والتقييم فقط، يعني التكاليف اللي بتصرفها قبل ما تقدر تثبت وجود احتياطي قابل للاستخراج تجاريًا.",
        "المعيار بيعفي المنشأة من تطبيق بعض المعايير التانية على أصول الاستكشاف والتقييم، لكن مش بيعفيها من الإفصاح ولا من اختبار الاضمحلال.",
        "لازم تختار سياسة محاسبة للأصول دي وتطبقها بثبات، وتفصح عن التكاليف المعترف بها وتصنيفها.",
        "لما الأدلة الفنية والجدوى التجارية تتوفر وتثبت الجدوى، الأصل بيتحول من أصول استكشاف وتقييم لأصول حسب IAS 16 أو IAS 38، وتختبر الاضمحلال قبل إعادة التصنيف.",
        "اختبار الاضمحلال بيتعمل لما فيه مؤشرات، زي انتهاء حق الاستكشاف أو عدم وجود احتياطي قابل للاستخراج أو توقف الأنشطة.",
        "أخطاء شائعة: رسملة تكاليف إدارية عامة كأنها استكشاف، وإغفال الإفصاح عن المبالغ والسياسات، وتأجيل اختبار الاضمحلال لسنوات بلا سبب."
    ]
}
d['episodes'].append(ep)
json.dump(d, open('episodes.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('added ep037:', label, hms, size, 'bytes, duration', round(dur,2))
