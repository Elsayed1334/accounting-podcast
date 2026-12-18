#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""مولّد صفحات بودكاست «محاسبة على القهوة» من episodes.json.
الاستخدام: python3 build.py
"""
import json, html, datetime, io, os

SITE = "https://podcast.itqan-ifrs.com/"
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "episodes.json"), encoding="utf-8"))
POD = DATA["podcast"]
EPS = DATA["episodes"]

HEAD = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{site}cover-1400-v2.png">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png?v=2">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=2">
<link rel="alternate" type="application/rss+xml" title="محاسبة على القهوة — RSS" href="feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;700;800&family=Noto+Kufi+Arabic:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=14">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-1QWMDDZC1F"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-1QWMDDZC1F');</script>
<style id="tap44">@media (max-width:640px){{button,[role=button],.btn,.chip,.tab,.icon-btn,.iconbtn,.fav,.fav-btn,.qact,.cat-chip,.tag,.l,.q,.mini,.mini-wa,.tool,.tpl,.sw,.ico,.x,.copy,.lang,.lang-btn,.langsw,.cpb,.theme-btn,.prod-store,.link-more,.offer-meta,.btn-sm,.btn.sm,.btn.ghost,.btn.gold,.btn.primary,.btn.s,.on,.rm-b,.rm-x,.pb,.js-copyrss{{min-height:44px;display:inline-flex;align-items:center;justify-content:center}}button,.icon-btn,.iconbtn,.fav,.fav-btn,.x,.ico,.tool,.sw,.copy,.lang,.lang-btn,.theme-btn,.lang-toggle,.mini,.mini-wa,.qact,.rm-b,.rm-x{{min-width:44px}}}}</style>
</head>
<body data-ep="{ep}">

<header class="top">
  <div class="head">
    <img class="site-logo" src="logo-icon-192.png?v=2" alt="محاسبة على القهوة">
    <div class="h-txt">
      <h1><a href="index.html" style="color:inherit">{podtitle}</a></h1>
      <p>بودكاست عربي مبسط لشرح المحاسبة ومعاييرها — تقديم {author}</p>
      <div class="listen">
        <a class="btn sm" href="https://open.spotify.com/show/41HWIZ8Ogdpdv58uLtiSYc" target="_blank" rel="noopener">سبوتيفاي</a>
        <a class="btn sm" href="https://podcasts.apple.com/podcast/id6845849099" target="_blank" rel="noopener">آبل بودكاست</a>
        <button class="btn sm js-copyrss" type="button">رابط RSS</button>
        <details class="rssadd">
          <summary class="btn sm">أضف للـRSS</summary>
          <div class="menu" role="menu">
            <a role="menuitem" href="https://overcast.fm/podcasterinfo?u=https%3A%2F%2Felsayed1334.github.io%2Faccounting-podcast%2Ffeed.xml" target="_blank" rel="noopener">Overcast</a>
            <a role="menuitem" href="https://pca.st/itunes/6845849099" target="_blank" rel="noopener">Pocket Casts</a>
            <a role="menuitem" href="https://podcasts.apple.com/podcast/id6845849099" target="_blank" rel="noopener">Apple Podcasts</a>
            <a role="menuitem" href="https://open.spotify.com/show/41HWIZ8Ogdpdv58uLtiSYc" target="_blank" rel="noopener">Spotify</a>
            <button role="menuitem" type="button" class="js-copyrss">انسخ رابط RSS</button>
          </div>
        </details>
        <span class="fb-wrap">
          <iframe src="https://www.facebook.com/plugins/share_button.php?href=https%3A%2F%2Felsayed1334.github.io%2Faccounting-podcast%2F&amp;layout=button&amp;size=small&amp;width=100&amp;height=28&amp;locale=ar_AR" width="100" height="28" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" title="مشاركة"></iframe>
        </span>
      </div>
      <div class="plays-line">عدد مرات التشغيل: <b id="plays" dir="ltr">—</b></div>
      <div class="badges">
        <span class="badge">مجاني بالكامل</span>
        <span class="badge">بدون اشتراك</span>
        <span class="badge">حلقات مركزة</span>
      </div>
    </div>
  </div>
</header>

<div class="wrap">
"""

TAIL = """
  <footer class="site">
    <div>محاسبة على القهوة — إعداد وتقديم {author}</div>
    <div style="margin-top:6px"><a href="https://elsayed1334.github.io/meamar/">معمار MEAMAR — خدمات المواقع والتطبيقات</a> · <a href="feed.xml">ملف الفيد (RSS)</a></div>
    <div class="foot-links">{footlinks}</div>
    <div style="margin-top:6px">عدد الزيارات: <b id="visits" dir="ltr">—</b></div>
  </footer>
</div>
<script src="player.js?v=19"></script>
<script>
document.querySelectorAll('.copy').forEach(function(b){{
  b.onclick=function(){{
    navigator.clipboard.writeText(b.getAttribute('data-v')).then(function(){{var t=b.textContent;b.textContent='تم ✓';setTimeout(function(){{b.textContent=t;}},1200);}});
  }};
}});
Array.prototype.forEach.call(document.querySelectorAll('.js-copyrss'),function(b){{
  b.addEventListener('click',function(){{
    var u=location.origin+location.pathname.replace(/index\\.html$/,'').replace(/episode-[0-9]+\\.html$/,'')+'feed.xml';
    var old=b.textContent, back;
    function toast(){{b.textContent='تم نسخ الرابط ✓';clearTimeout(back);back=setTimeout(function(){{b.textContent=old;}},1800);}}
    function manual(){{
      var h=document.querySelector('.feed-hint');
      if(h)h.innerHTML='انسخ الرابط يدويًا: <span dir="ltr" style="color:var(--gold);word-break:break-all">'+u+'</span>';
    }}
    toast();
    function legacy(){{
      try{{
        var ta=document.createElement('textarea');ta.value=u;ta.setAttribute('readonly','');
        ta.style.position='fixed';ta.style.top='-1000px';document.body.appendChild(ta);
        ta.select();ta.setSelectionRange(0,99999);
        var done=document.execCommand('copy');document.body.removeChild(ta);
        if(!done)manual();
      }}catch(e){{manual();}}
    }}
    if(navigator.clipboard&&navigator.clipboard.writeText){{navigator.clipboard.writeText(u).catch(legacy);}}else{{legacy();}}
  }});
}});
var sh=document.getElementById('shareBtn');
if(sh)sh.onclick=function(){{
  var d={{title:document.title,text:'بودكاست محاسبة على القهوة — {author}',url:location.href}};
  if(navigator.share)navigator.share(d).catch(function(){{}});else navigator.clipboard.writeText(location.href);
}};
fetch('https://abacus.jasoncameron.dev/hit/elsayed1334/accounting-podcast').then(function(r){{return r.json();}}).then(function(d){{
  var v=(d&&(d.value||d.count))||null; var el=document.getElementById('visits'); if(v&&el)el.textContent=v.toLocaleString('en-US');
}}).catch(function(){{}});
</script>
<!--itqan-net-footer--><nav class="itqan-net" aria-label="مواقع شبكة إتقان" style="margin:28px 0 0;padding:16px 12px;border-top:1px solid rgba(128,128,128,.35);display:flex;flex-wrap:wrap;gap:10px 22px;justify-content:center;align-items:center;font-size:13px;line-height:1.9;text-align:center"><b style="font-weight:700">شبكة إتقان:</b> <a href="https://itqan-ifrs.com/" style="color:inherit;text-decoration:none;border-bottom:1px dotted rgba(128,128,128,.6)">إتقان IFRS</a> <a href="https://zomala.itqan-ifrs.com/" style="color:inherit;text-decoration:none;border-bottom:1px dotted rgba(128,128,128,.6)">إتقان SOCPA</a> <a href="https://eqtbas.itqan-ifrs.com/" style="color:inherit;text-decoration:none;border-bottom:1px dotted rgba(128,128,128,.6)">اقتباس</a> <a href="https://dafatir.itqan-ifrs.com/" style="color:inherit;text-decoration:none;border-bottom:1px dotted rgba(128,128,128,.6)">دفاتر — قيود ومحاسبة</a> <a href="https://athkar.itqan-ifrs.com/" style="color:inherit;text-decoration:none;border-bottom:1px dotted rgba(128,128,128,.6)">أذكار</a> <a href="https://network.itqan-ifrs.com/" style="color:inherit;text-decoration:none;border-bottom:1px dotted rgba(128,128,128,.6)">كل مواقع الشبكة</a></nav>
<script src="https://elsayed1334.github.io/ads/ads.js" defer></script>
</body>
</html>
"""

def head(title, desc, ep="", ogtitle=None, canon=None):
    return HEAD.format(title=title, desc=desc, ogtitle=ogtitle or title, site=SITE,
                       canon=canon or SITE, ep=ep, podtitle=POD["title"], author=POD["author"])

def tail():
    import works
    return TAIL.format(author=POD["author"], footlinks=works.footer_links())

def ep_row(e):
    tags = "".join('<span class="tag">%s</span>' % html.escape(t) for t in e["tags"])
    return f"""
    <div class="ep" data-ep-row="{e['id']}">
      <div class="num">{e['numAr']}</div>
      <div class="ep-body">
        <h3>{html.escape(e['title'])}</h3>
        <div class="sub">{e['durationLabel']} دقيقة · {e['dateLabel']}</div>
        <p class="desc">{html.escape(e['short'])}</p>
        <div class="tags">{tags}</div>
      </div>
      <div class="ep-play"><button class="btn sm" data-play="{e['id']}">▶ تشغيل</button></div>
    </div>"""

# ---------- index ----------
def build_index():
    latest = EPS[-1]
    rows = "".join(ep_row(e) for e in reversed(EPS))
    body = head("محاسبة على القهوة — بودكاست محاسبة بالعربي",
                POD["description"], ep=latest["id"])
    body = body.replace("<head>\n", '<head>\n<link rel="stylesheet" href="https://elsayed1334.github.io/base.css?v=5">\n', 1)
    body += f"""
  <div class="card">
    <div class="card-title">أحدث حلقة</div>
    <div class="hero">
      <img src="cover-600-v2.jpg" alt="">
      <div>
        <h2>{html.escape(latest['title'])}</h2>
        <div class="meta">الحلقة {latest['numAr']} · {latest['durationLabel']} دقيقة · {latest['dateLabel']}</div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:10px">
          <button class="btn solid" data-play="{latest['id']}">▶ تشغيل الحلقة</button>
          <a class="btn" href="{latest['page']}">تفاصيل الحلقة</a>
        </div>
      </div>
    </div>
    <p class="lead" style="margin-top:14px">{html.escape(latest['short'])}</p>
  </div>

  <div class="card">
    <div class="card-title">الحلقات ({len(EPS)})</div>
    {rows}
  </div>

  <div class="card">
    <div class="card-title">عن البودكاست</div>
    <p class="lead">فنجان قهوة وحلقة قصيرة في المحاسبة: مفاهيم أساسية، معايير IFRS، قيود وإقفال، زكاة وضرائب، وتطبيقات عملية بأمثلة من الشغل اليومي. الحلقات من إعداد وتقديم {POD['author']}.</p>
    <ul class="list-plain">
      <li>معايير التقارير المالية الدولية (IFRS) بشرح مبسط.</li>
      <li>القيود اليومية والإقفال الشهري خطوة بخطوة.</li>
      <li>الزكاة والضرائب والمعالجات المحاسبية المرتبطة بيها.</li>
    </ul>
  </div>

  <div class="card">
    <div class="card-title">اشترك وتابع</div>
    <p class="lead">تقدر تتابع الحلقات من خلال أي تطبيق بودكاست عبر رابط RSS، أو تسمعها من هنا مباشرة.</p>
    <div style="display:flex;gap:8px;flex-wrap:wrap">
      <button class="btn js-copyrss" id="copyRss" type="button">نسخ رابط RSS</button>
      <button class="btn" id="shareBtn">مشاركة البودكاست</button>
    </div>
    <div class="feed-hint">ده ملف الفيد — تطبيقات البودكاست هي اللي بتقراه. <a href="feed.xml" target="_blank" rel="noopener">عرض الملف</a></div>
    <div class="note">للتقديم على Spotify وApple Podcasts يتم استخدام نفس رابط RSS. أول ما تنزل حلقة جديدة بتظهر تلقائيًا في تطبيقات البودكاست.</div>
  </div>

  <div class="card">
    <div class="card-title">دعم البودكاست</div>
    <p class="lead">البودكاست <b>مجاني</b> بالكامل وسيفضل مجاني، بدون اشتراكات ولا رسوم. الصفحة فيها إعلان بسيط، ولو حابب تدعم استمراره أكتر:</p>
    <ul class="list-plain">
      <li>شارك الحلقات مع زملائك وأصحابك المهتمين بالمحاسبة.</li>
      <li>ابعت اقتراحاتك لمواضيع الحلقات الجاية.</li>
      <li>للقادرين: دعم مالي <b>تطوعي</b> على الحساب التالي.</li>
    </ul>
    <div style="margin-top:10px">
      <div class="bank-row"><div><div class="bank-lbl">اسم المستفيد</div><div class="bank-val">السيد ابراهيم السيد اسماعيل</div></div></div>
      <div class="bank-row"><div><div class="bank-lbl">البنك</div><div class="bank-val">مصرف الراجحي</div></div></div>
      <div class="bank-row"><div><div class="bank-lbl">رقم الحساب</div><div class="bank-val" dir="ltr">077010010006080450838</div></div><button class="copy" data-v="077010010006080450838">نسخ</button></div>
      <div class="bank-row"><div><div class="bank-lbl">الآيبان</div><div class="bank-val" dir="ltr">SA62 8000 0856 6080 1045 0838</div></div><button class="copy" data-v="SA62 8000 0856 6080 1045 0838">نسخ</button></div>
    </div>
  </div>

  <div class="card">
    <div class="card-title">محتاج موقع أو تطبيق لمشروعك؟</div>
    <p class="lead">بنعمل مواقع وتطبيقات أندرويد للمحلات والمشاريع — من صفحة بسيطة لحد متجر بحجز ومتابعة. تفاصيل الباقات على صفحة الخدمات.</p>
    <a class="btn" href="https://elsayed1334.github.io/meamar/">شوف الخدمات والباقات</a>
  </div>
"""
    body += tail()
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(body)

# ---------- episode pages ----------
def build_episode(e, prev, nxt):
    body = head(f"الحلقة {e['numAr']}: {e['title']} | {POD['title']}", e["short"], ep=e["id"], canon=SITE + e["page"])
    points = "".join("<li>%s</li>" % p for p in e["points"])
    nav = ""
    if prev:
        nav += f'<a class="btn" href="{prev["page"]}">→ الحلقة السابقة</a>'
    if nxt:
        nav += f'<a class="btn" href="{nxt["page"]}">الحلقة التالية ←</a>'
    body += f"""
  <div class="card">
    <div class="card-title">الحلقة {e['numAr']}</div>
    <div class="hero">
      <img src="cover-600-v2.jpg" alt="">
      <div>
        <h2>{html.escape(e['title'])}</h2>
        <div class="meta">{e['durationLabel']} دقيقة · {e['dateLabel']}</div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:10px">
          <button class="btn solid" data-play="{e['id']}">▶ تشغيل</button>
          <button class="btn" id="shareBtn">مشاركة</button>
          <a class="btn" href="{e['audio']}" download>تحميل MP3</a>
        </div>
      </div>
    </div>
  </div>

  <div class="card">
    <div class="card-title">وصف الحلقة</div>
    <p class="lead">{html.escape(e['description'])}</p>
    <ul class="list-plain">{points}</ul>
    <div class="tags" style="margin-top:12px">{''.join('<span class="tag">%s</span>' % html.escape(t) for t in e['tags'])}</div>
  </div>

  <div class="card">
    <div class="card-title">تنقل</div>
    <div style="display:flex;gap:8px;flex-wrap:wrap">
      <a class="btn" href="index.html">كل الحلقات</a>
      {nav}
    </div>
  </div>
"""
    body += tail()
    open(os.path.join(HERE, e["page"]), "w", encoding="utf-8").write(body)

# ---------- feed ----------
def build_feed():
    items = []
    for e in reversed(EPS):
        pub = e["pubDate"]
        items.append(f"""
    <item>
      <title>{html.escape(e['title'])}</title>
      <link>{SITE}{e['page']}</link>
      <guid isPermaLink="false">macaq-{e['id']}</guid>
      <pubDate>{pub}</pubDate>
      <description><![CDATA[<p>{e['description']}</p><p>المدة: {e['durationLabel']} — تقديم: {POD['author']}.</p>]]></description>
      <enclosure url="{SITE}{e['audio']}" length="{e['size']}" type="audio/mpeg"/>
      <itunes:title>{html.escape(e['title'])}</itunes:title>
      <itunes:author>{POD['author']}</itunes:author>
      <itunes:duration>{e['durationHMS']}</itunes:duration>
      <itunes:explicit>false</itunes:explicit>
      <itunes:episode>{e['num']}</itunes:episode>
      <itunes:season>1</itunes:season>
      <itunes:episodeType>full</itunes:episodeType>
      <itunes:image href="{SITE}cover-3000-v2.jpg"/>
    </item>""")
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"
     xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"
     xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{POD['title']}</title>
    <link>{SITE}</link>
    <atom:link href="{SITE}feed.xml" rel="self" type="application/rss+xml"/>
    <description>{POD['description']}</description>
    <language>ar</language>
    <copyright>© 2026 {POD['author']}</copyright>
    <lastBuildDate>Fri, 11 Dec 2026 05:30:00 +0300</lastBuildDate>
    <generator>{POD['title']}</generator>
    <itunes:author>{POD['author']}</itunes:author>
    <itunes:summary>{POD['description']}</itunes:summary>
    <itunes:type>episodic</itunes:type>
    <itunes:explicit>false</itunes:explicit>
    <itunes:owner>
      <itunes:name>{POD['author']}</itunes:name>
      <itunes:email>{POD['email']}</itunes:email>
    </itunes:owner>
    <itunes:image href="{SITE}cover-3000-v2.jpg"/>
    <itunes:category text="Education"/>
    <itunes:category text="Business">
      <itunes:category text="Investing"/>
    </itunes:category>
    <image>
      <url>{SITE}cover-3000-v2.jpg</url>
      <title>{POD['title']}</title>
      <link>{SITE}</link>
    </image>
{''.join(items)}
  </channel>
</rss>
"""
    open(os.path.join(HERE, "feed.xml"), "w", encoding="utf-8").write(feed)

if __name__ == "__main__":
    build_index()
    for i, e in enumerate(EPS):
        build_episode(e, EPS[i-1] if i else None, EPS[i+1] if i+1 < len(EPS) else None)
    build_feed()
    print("built:", "index.html", len(EPS), "episode pages, feed.xml")
