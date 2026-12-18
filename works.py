# -*- coding: utf-8 -*-
"""قائمة الأعمال المنشورة — مستخدمة في صفحة الخدمات وفوتر البودكاست."""
BASE = "https://elsayed1334.github.io/"
WORKS = [
    ("محاسبة ومالية", [
        ("إتقان IFRS", "https://itqan-ifrs.com/", "تطبيق دراسة معايير IFRS بالعربي والإنجليزي"),
        ("إتقان SOCPA", "https://zomala.itqan-ifrs.com/", "دليل مذاكرة اختبار زمالة الهيئة بالعربي"),
        ("ميزان", "https://elsayed1334.github.io/mizan/", "اختبارات محاسبية ببنك أسئلة وتصحيح فوري"),
        ("رفيق المحاسب", "https://rafiq.itqan-ifrs.com/", "أدلة وحاسبات مالية وقوائم من ميزان المراجعة"),
        ("داشبورد المحاسب", "https://dashboard.itqan-ifrs.com/", "ارفع ميزان مراجعة أو قيود وطلع داشبورد فوري"),
        ("حسابات", "https://sanad.itqan-ifrs.com/", "برنامج محاسبي عربي (PWA)"),
        ("جيبي", "https://jibi.itqan-ifrs.com/", "متتبع المصروف اليومي والميزانية الشهرية"),
        ("محاسبة على القهوة", "https://podcast.itqan-ifrs.com/", "بودكاست محاسبة بالعربي"),
    ]),
    ("قرآن وأذكار", [
        ("نور الله", "https://nour.itqan-ifrs.com/", "قرآن بالتفسير الميسر ومواقيت الصلاة والأذكار"),
        ("زاد الذاكرين", "https://elsayed1334.github.io/athkar/", "أذكار وأدعية يومية بالصوت"),
        ("حكاية نبي", "https://anbiya.itqan-ifrs.com/", "قصص الأنبياء للأطفال"),
    ]),
    ("أطفال وألعاب", [
        ("أبجديات", "https://elsayed1334.github.io/abjadiyat/", "تعليم الحروف والأرقام بالصوت واللعب"),
        ("جاوب لو تقدر", "https://jawab.itqan-ifrs.com/", "لعبة ألغاز عربية"),
        ("هتستغرب", "https://elsayed1334.github.io/htstgrb/", "معلومات مفاجئة وألغاز"),
        ("تحدي الحروف", "https://kalima.itqan-ifrs.com/", "لعبة وصل الكلمة"),
        ("تاج الأناقة", "https://taj.itqan-ifrs.com/", "مصمم فساتين السهرة قطعة قطعة"),
        ("ليالي أم كلثوم", "https://elsayed1334.github.io/umm-kulthum/", "أغانيها وحفلاتها وراديو ٢٤ ساعة"),
    ]),
    ("مواقع وتطبيقات", [
        ("المشعان للأقمشة", "https://almashaan.itqan-ifrs.com/", "موقع محل أقمشة"),
        ("بيوتي سنتر", "https://beauty.itqan-ifrs.com/", "موقع وحجز مواعيد"),
        ("منبه دواء", "https://elsayed1334.github.io/dawa/", "تنبيه مواعيد الدواء"),
        ("Nova TV", "https://elsayed1334.github.io/nova-tv/", "قنوات مباشرة مجانية ورسمية"),
        ("3D Office", "https://office3d.itqan-ifrs.com/", "مشهد مكتب ثلاثي الأبعاد توضيحي"),
    ]),
]

def section():
    out = ['<div class="works">']
    total = 0
    for title, items in WORKS:
        out.append('<div class="works-grp">%s</div><div class="works-list">' % title)
        for name, url, desc in items:
            total += 1
            out.append(
                '<a class="work-item" href="%s" target="_blank" rel="noopener">'
                '<b>%s</b><span>%s</span></a>' % (url, name, desc))
        out.append('</div>')
    out.append('</div>')
    return "".join(out), total

def footer_links():
    parts = []
    for title, items in WORKS:
        for name, url, desc in items:
            parts.append('<a href="%s">%s</a>' % (url, name))
    return '<div class="foot-links">%s</div>' % " · ".join(parts)

if __name__ == "__main__":
    s, n = section()
    print("items:", n)
