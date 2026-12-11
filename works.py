# -*- coding: utf-8 -*-
"""قائمة الأعمال المنشورة — مستخدمة في صفحة الخدمات وفوتر البودكاست."""
BASE = "https://elsayed1334.github.io/"
WORKS = [
    ("محاسبة ومالية", [
        ("إتقان IFRS", "https://itqan-ifrs.com/", "تطبيق دراسة معايير IFRS بالعربي والإنجليزي"),
        ("إتقان SOCPA", BASE + "zomala/", "دليل مذاكرة اختبار زمالة الهيئة بالعربي"),
        ("ميزان", BASE + "mizan/", "اختبارات محاسبية ببنك أسئلة وتصحيح فوري"),
        ("رفيق المحاسب", BASE + "rafiq/", "أدلة وحاسبات مالية وقوائم من ميزان المراجعة"),
        ("داشبورد المحاسب", BASE + "accountant-dashboard/", "ارفع ميزان مراجعة أو قيود وطلع داشبورد فوري"),
        ("حسابات", BASE + "hesabat/", "برنامج محاسبي عربي (PWA)"),
        ("جيبي", BASE + "jibi/", "متتبع المصروف اليومي والميزانية الشهرية"),
        ("محاسبة على القهوة", BASE + "accounting-podcast/", "بودكاست محاسبة بالعربي — ٤ حلقات"),
    ]),
    ("قرآن وأذكار", [
        ("نور الله", BASE + "nour-allah/", "قرآن بالتفسير الميسر ومواقيت الصلاة والأذكار"),
        ("زاد الذاكرين", BASE + "athkar/", "أذكار وأدعية يومية بالصوت"),
        ("حكاية نبي", BASE + "anbiya-kids/", "قصص الأنبياء للأطفال"),
    ]),
    ("أطفال وألعاب", [
        ("أبجديات", BASE + "abjadiyat/", "تعليم الحروف والأرقام بالصوت واللعب"),
        ("جاوب لو تقدر", BASE + "jawab-game/", "لعبة ألغاز عربية"),
        ("هتستغرب", BASE + "htstgrb/", "معلومات مفاجئة وألغاز"),
        ("تحدي الحروف", BASE + "word-connect/", "لعبة وصل الكلمة"),
        ("تاج الأناقة", BASE + "dress-design/", "مصمم فساتين السهرة قطعة قطعة"),
        ("ليالي أم كلثوم", BASE + "umm-kulthum/", "أغانيها وحفلاتها وراديو ٢٤ ساعة"),
    ]),
    ("مواقع وتطبيقات", [
        ("المشعان للأقمشة", BASE + "almashaan-fabrics/", "موقع محل أقمشة"),
        ("بيوتي سنتر", BASE + "beauty-center/", "موقع وحجز مواعيد"),
        ("منبه دواء", BASE + "dawa/", "تنبيه مواعيد الدواء"),
        ("Nova TV", BASE + "nova-tv/", "قنوات مباشرة مجانية ورسمية"),
        ("3D Office", BASE + "3d-office/", "مشهد مكتب ثلاثي الأبعاد توضيحي"),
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
