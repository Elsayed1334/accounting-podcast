#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""مولّد صفحات بودكاست «محاسبة على القهوة» من episodes.json.
الاستخدام: python3 build.py
"""
import json, html, datetime, io, os

SITE = "https://podcast.itqan-ifrs.com/"
INLINE_CSS = '<style id="inline-css-base">\n/* شبكة إتقان — أساس الاستجابة للموبايل (ملف واحد لكل المواقع)\n   سطر واحد في كل موقع. لو حصلت مشكلة في موقع: امسح السطر من عنده بس.\n   لا يغيّر ألوان ولا خطوط الهوية — بس أحجام القراءة، أهداف اللمس، ومنع التمرير الأفقي. */\n\nhtml { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }\n\n@media (max-width: 640px) {\n  /* 1) منع التمرير الأفقي */\n  html, body { max-width: 100%; overflow-x: hidden; }\n  body * { min-width: 0; }\n  img, video, iframe, embed, object, svg, canvas { max-width: 100% !important; height: auto; }\n  pre, code { max-width: 100%; overflow-x: auto; }\n\n  /* 2) الجداول: سكرول داخلي بدل ما تفيض الصفحة */\n  table { display: block; max-width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch; }\n  .tbl, .table-wrap, .table-responsive { max-width: 100%; overflow-x: auto; }\n\n  /* 3) حد أدنى للخط: 12px للتفاصيل والشرائح، 15px للمتن */\n  p, li, dd, dt, td, th, blockquote, label, figcaption { font-size: max(15px, 1em) !important; }\n  small, time, cite, figcaption,\n  .small, .meta, .sub, .subtitle, .note, .hint, .date, .time, .tag, .tags, .chip, .chips,\n  .badge, .badges, .pill, .pills, .lvl, .label, .eyebrow, .crumb, .breadcrumb, .foot, footer,\n  .muted, .src, .source, .count, .stat, .stats,\n  [class*="badge"], [class*="tag"], [class*="chip"], [class*="pill"], [class*="meta"], [class*="sub-"],\n  [class*="author"], [class*="freq"], [class*="sat"], [class*="cover"], [class*="mark"], [class*="bcard"],\n  [class*="card-"], .b, .b * {\n    font-size: max(12px, 1em) !important;\n  }\n\n  /* 4) أهداف اللمس 44px */\n  a, button, [role="button"], input, select, textarea,\n  .btn, .btn-sm, .btn-mini, .mini, .icon-btn, .iconbtn, .tab, .chip, .pill, .toggle, .lang, .lang-btn {\n    min-height: 44px !important;\n    min-width: 44px !important;\n  }\n  /* روابط النص جوه الفقرات والقوائم مش أزرار: الارتفاع بس */\n  a:not([class]):not([role]), p a, li a, td a, .txt a, .desc a, .card p a { min-width: 0 !important; }\n\n  /* 5) الهيدرات والأشرطة: تلفّ ولا تفيض */\n  header, .header, .topbar, .top-bar, .site-header, .mihna-top, .hero, .toolbar, nav {\n    max-width: 100%;\n    overflow-x: auto;\n    flex-wrap: wrap;\n  }\n  header > *, .header > *, .topbar > *, .site-header > * { max-width: 100%; }\n\n  /* 6) جولة ٢: حملة النص الصغير المتبقي (عناصر inline بدون كلاس + كلاسات المواقع) */\n  span, b, i, em, strong, small, cite, time, sup, sub, mark, abbr, code, kbd, s, u, q, dfn {\n    font-size: max(12px, 1em) !important;\n  }\n  .tsub, .nen, .lbl, .tpl, .tgroup, .plat, .cur, .brand-sub, .en, .ar, .origlbl,\n  .cnum, .lb, .empty, .themebtn, .langbtn, .no, .offi, .freq, .satname {\n    font-size: max(12px, 1em) !important;\n  }\n\n  /* 7) جولة ٢: أهداف اللمس — الحشو مش تكبير الخط */\n  a, button, [role="button"] { display: inline-flex; align-items: center; justify-content: center; }\n  a:not([class]), a.open, button.langbtn, button.tpl, button.btn, .themebtn {\n    min-height: 44px !important;\n    min-width: 44px !important;\n    padding-block: 8px;\n    padding-inline: 6px;\n  }\n  /* روابط النص جوه المتن: مساحة اللمس من السطر نفسه، مش بلوك ٤٤px */\n  p a, li a, td a, dd a, .prose a, .desc a, .txt a, .card p a, .hero p a {\n    min-height: 0 !important;\n    min-width: 0 !important;\n    padding-block: 0;\n    display: inline;\n  }\n}\n\n/* ===== إعلانات (نسخة نهائية 18 ديسمبر): مقاس الشبكة زي ما هو، متمركز، بدون قص ===== */\nhtml body .adsx,html body .adsx-slot,html body [data-adsx-slot],html body [class*="ad-slot"],html body [class*="adslot"]{\n  display:block!important;width:auto!important;max-width:100%!important;\n  height:auto!important;min-height:0!important;max-height:none!important;\n  margin:14px auto!important;padding:0!important;overflow:visible!important;\n  border-radius:14px;box-shadow:0 6px 18px rgba(15,42,29,.10);background:transparent;text-align:center;\n}\nhtml body .adsx iframe,html body .adsx-slot iframe,html body [data-adsx-slot] iframe,html body [class*="ad-slot"] iframe,html body [class*="adslot"] iframe{\n  max-width:100%!important;border:0!important;border-radius:12px!important;display:block!important;margin:0 auto!important;\n}\nhtml body .adsx img,html body .adsx-slot img,html body [data-adsx-slot] img{max-width:100%!important;height:auto!important;display:block!important;margin:0 auto!important;border-radius:12px!important}\nhtml body .adsx:empty,html body .adsx-slot:empty,html body [data-adsx-slot]:empty{display:none!important}\nbody:has([data-adsx-slot="end-of-main"]) > .adsx[data-adsx-slot="before-main"],\nbody:has([data-adsx-slot="end-of-main"]) > .adsx-top{display:none!important}\n#app:has(> .adsx-top),.app:has(> .adsx-top){display:flex!important;flex-direction:column!important}\n#app > .adsx-top,.app > .adsx-top,#app > .adsx[data-adsx-slot="before-main"],.app > .adsx[data-adsx-slot="before-main"]{order:9!important}\n</style>'
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "episodes.json"), encoding="utf-8"))
POD = DATA["podcast"]
EPS = DATA["episodes"]

# ---------- أقسام الشهادات المهنية ----------
# الترتيب المعتمد: IFRS · SOCPA · CIA · CMA · CPA
CERTS = [
    ("ifrs", "IFRS", "إتقان IFRS", "https://itqan-ifrs.com/"),
    ("socpa", "SOCPA", "إتقان SOCPA", "https://zomala.itqan-ifrs.com/"),
    ("cma", "CMA", "إتقان CMA", "https://cma.itqan-ifrs.com/"),
    ("cia", "CIA", "إتقان CIA", "https://cia.itqan-ifrs.com/"),
    ("cpa", "CPA", "إتقان CPA", "https://cpa.itqan-ifrs.com/"),
    ("cfa", "CFA", "إتقان CFA", "https://cfa.itqan-ifrs.com/"),
    ("fmva", "FMVA", "إتقان FMVA", "https://cfa.itqan-ifrs.com/"),
    ("esaa", "ESAA", "إتقان ESAA", "https://esaa.itqan-ifrs.com/"),
]


def certs_of(e):
    hay = (e["title"] + " " + " ".join(e["tags"])).lower()
    out = []
    if "ias " in hay or "ifrs" in hay or "ifric" in hay:
        out.append("ifrs")
    if "socpa" in hay:
        out.append("socpa")
    if "cia" in hay or "التدقيق الداخلي" in hay or "المراجعة الداخلية" in hay:
        out.append("cia")
    if "cma" in hay or "محاسبة إدارية" in hay or "موازنة" in hay or "الموازنات" in hay or "التكاليف" in hay:
        out.append("cma")
    if "cpa" in hay:
        out.append("cpa")
    if "cfa" in hay or "المحلل المالي" in hay:
        out.append("cfa")
    if "fmva" in hay or "النمذجة المالية" in hay or "نمذجة" in hay:
        out.append("fmva")
    if "esaa" in hay or "الجمعية المصرية" in hay:
        out.append("esaa")
    if not out:
        # السلسلة الرئيسية هي سلسلة المعايير: أي حلقة ما اتطابقتش على شهادة تنتمي لـIFRS
        out.append("ifrs")
    return out


def cert_counts():
    c = {k: 0 for k, _, _, _ in CERTS}
    for e in EPS:
        for k in certs_of(e):
            c[k] += 1
    return c


def daily_list_by_cert():
    """كل حلقات السلسلة اليومية لكل شهادة، الأحدث الأول."""
    p = os.path.join(HERE, "daily_episodes.json")
    out = {}
    try:
        d = json.load(open(p, encoding="utf-8"))
    except Exception:
        return out
    eps = sorted(d.get("episodes", []), key=lambda e: str(e.get("pubDate", "")))
    for e in eps:
        out.setdefault(e["cert"], []).append(e)
    for k in out:
        out[k].reverse()
    return out


def daily_by_cert():
    return {k: v[0] for k, v in daily_list_by_cert().items() if v}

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
            <a role="menuitem" href="https://overcast.fm/podcasterinfo?u=https%3A%2F%2Fpodcast.itqan-ifrs.com%2Ffeed.xml" target="_blank" rel="noopener">Overcast</a>
            <a role="menuitem" href="https://pca.st/itunes/6845849099" target="_blank" rel="noopener">Pocket Casts</a>
            <a role="menuitem" href="https://podcasts.apple.com/podcast/id6845849099" target="_blank" rel="noopener">Apple Podcasts</a>
            <a role="menuitem" href="https://open.spotify.com/show/41HWIZ8Ogdpdv58uLtiSYc" target="_blank" rel="noopener">Spotify</a>
            <button role="menuitem" type="button" class="js-copyrss">انسخ رابط RSS</button>
          </div>
        </details>
        <button class="btn sm js-share" type="button" aria-label="مشاركة البودكاست">مشاركة</button>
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
</div>
<script src="player.js?v=22"></script>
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
<!--itqan-net-footer--><nav class="itqan-net" aria-label="مواقع شبكة إتقان" style="margin:28px 0 0;padding:16px 12px;border-top:1px solid rgba(128,128,128,.35);display:flex;flex-wrap:wrap;gap:10px 22px;justify-content:center;align-items:center;font-size:13px;line-height:1.9;text-align:center"><a href="https://sites.itqan-ifrs.com/" style="display:inline-block;width:50%;box-sizing:border-box;padding:10px 12px;border:1px solid rgba(128,128,128,.35);border-radius:10px;color:inherit;text-decoration:none;font-weight:700;text-align:center">مواقع شبكة إتقان</a></nav>
<script src="https://elsayed1334.github.io/ads/ads.js" defer></script>
</body>
</html>
"""

def head(title, desc, ep="", ogtitle=None, canon=None):
    return HEAD.format(title=title, desc=desc, ogtitle=ogtitle or title, site=SITE,
                       canon=canon or SITE, ep=ep, podtitle=POD["title"], author=POD["author"])

EXTRA_JS = """<script>
/* مشاركة + أقسام الشهادات + يومية المحاسب */
(function(){
  Array.prototype.forEach.call(document.querySelectorAll('.js-share'),function(b){
    b.addEventListener('click',function(){
      var d={title:document.title,text:'بودكاست محاسبة على القهوة — @@AUTHOR@@',url:location.href};
      if(navigator.share){navigator.share(d).catch(function(){});return;}
      if(navigator.clipboard&&navigator.clipboard.writeText){
        navigator.clipboard.writeText(location.href).then(function(){
          var o=b.textContent;b.textContent='تم نسخ الرابط ✓';setTimeout(function(){b.textContent=o;},1600);
        }).catch(function(){});
      }
    });
  });
  var rows=[].slice.call(document.querySelectorAll('.ep[data-ep-row]'));
  var titleEl=document.getElementById('epsTitle');
  var baseTitle=titleEl?titleEl.textContent:'';
  var note=document.getElementById('certNote');
  var btns=[].slice.call(document.querySelectorAll('.cert-btn'));
  var INFO=window.CERT_INFO||{};
  function apply(k){
    var n=0;
    rows.forEach(function(r){
      var list=(r.getAttribute('data-cert')||'').split(/\\s+/);
      var ok=(k==='all')||list.indexOf(k)>-1;
      r.style.display=ok?'':'none';
      if(ok)n++;
    });
    btns.forEach(function(b){
      var on=b.getAttribute('data-cert')===k;
      b.setAttribute('aria-pressed',on?'true':'false');
      if(on){b.classList.add('on');}else{b.classList.remove('on');}
    });
    if(titleEl){titleEl.textContent=(k==='all')?baseTitle:('حلقات '+k.toUpperCase()+' ('+n+')');}
    if(note){
      var info=INFO[k];
      if(k!=='all'&&info&&info.episodes&&info.episodes.length){
        var head=(n===0)
          ? '<b>'+info.label+':</b> حلقات السلسلة اليومية — «'+info.siteLabel+'»<br>'
          : '<b>'+info.label+':</b> حلقات السلسلة اليومية — «'+info.siteLabel+'»<br>';
        var body=info.episodes.map(function(e){
          return '<div class="cert-ep"><a href="'+e.page+'">'+e.title+'</a>'+
            '<div class="cert-meta">'+(e.date?e.date+' · ':'')+(e.duration||'')+'</div>'+
            '<div class="cert-audio"><audio controls preload="none" src="'+e.audio+'"></audio></div></div>';
        }).join('');
        note.innerHTML='<div class="cert-note">'+head+body+
          '<a class="btn sm" href="'+info.url+'" target="_blank" rel="noopener">موقع '+info.siteLabel+'</a></div>';
        note.hidden=false;
      } else if(k!=='all'&&info){
        note.innerHTML='<div class="cert-note"><b>'+info.label+':</b> أول حلقة من «'+info.siteLabel+'» هتنزل قريب على البودكاست، وحلقة كل يوم بعد كده.<br>'+
          '<a class="btn sm" href="'+info.url+'" target="_blank" rel="noopener">موقع '+info.siteLabel+'</a></div>';
        note.hidden=false;
      } else { note.innerHTML=''; note.hidden=true; }
    }
    var card=document.getElementById('epsCard');
    if(card){
      var empty=(k!=='all'&&n===0);
      card.style.display=empty?'none':'';
      var target=empty?document.getElementById('certsCard'):card;
      if(k!=='all'&&target&&target.scrollIntoView){target.scrollIntoView({behavior:'smooth',block:'start'});}
    }
  }
  btns.forEach(function(b){b.addEventListener('click',function(){apply(b.getAttribute('data-cert'));});});

  var box=document.getElementById('yawmiyaList');
  if(box){
    function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c];});}
    function fix(u){u=String(u||'');if(!u){return '';}if(/^https?:/i.test(u)){return u;}return '/'+u.replace(/^\\.?\\//,'');}
    fetch('yawmiya.json',{cache:'no-store'}).then(function(r){return r.ok?r.json():null;}).then(function(d){
      var eps=d&&(Array.isArray(d)?d:(d.episodes||[]));
      if(!eps||!eps.length){return;}
      eps=eps.slice().sort(function(a,b){return String(b.date||'').localeCompare(String(a.date||''));});
      box.innerHTML=eps.slice(0,6).map(function(e){
        return '<div class="y-ep"><div class="y-h"><b>'+esc(e.title)+'</b><span class="y-m">'+esc(e.dateLabel||e.date||'')+((e.durationLabel||e.duration)?' · '+esc(e.durationLabel||e.duration):'')+'</span></div>'+
          '<audio controls preload="none" src="'+esc(fix(e.audio))+'"></audio>'+
          (e.page?'<a class="y-l" href="'+esc(fix(e.page))+'">تفاصيل الحلقة</a>':'')+'</div>';
      }).join('');
    }).catch(function(){});
  }
})();
</script>"""


def tail():
    import works
    out = TAIL.format(author=POD["author"], footlinks=works.footer_links())
    extra = EXTRA_JS.replace("@@AUTHOR@@", POD["author"])
    return out.replace("<!--itqan-net-footer-->", extra + "\n<!--itqan-net-footer-->", 1)

def ep_row(e):
    tags = "".join('<span class="tag">%s</span>' % html.escape(t) for t in e["tags"])
    certs = " ".join(certs_of(e))
    return f"""
    <div class="ep" data-ep-row="{e['id']}" data-cert="{certs}">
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
    cc = cert_counts()
    dd = daily_by_cert()
    dls = daily_list_by_cert()
    def total(k):
        return cc[k] + len(dls.get(k, []))
    cert_btns = "".join(
        f'<button class="cert-btn" type="button" data-cert="{k}" aria-pressed="false">{lbl} <span class="cnt">{total(k)}</span></button>'
        for k, lbl, _s, _u in CERTS)
    info = {}
    for k, lbl, site_label, url in CERTS:
        d = dd.get(k)
        lst = []
        for e in dls.get(k, []):
            lst.append({"title": e["title"], "audio": "/" + e["audio"].lstrip("/"),
                        "page": "daily/" + e["page"], "duration": e["durationLabel"],
                        "date": e.get("dateLabel", "")})
        info[k] = {"label": lbl, "siteLabel": site_label, "url": url, "count": total(k),
                   "daily": lst[0] if lst else None, "episodes": lst}
    cert_info = json.dumps(info, ensure_ascii=False)
    body = head("محاسبة على القهوة — بودكاست محاسبة بالعربي",
                POD["description"], ep=latest["id"])
    body = body.replace("<head>\n", "<head>\n" + INLINE_CSS + "\n", 1)
    body += f"""
  <div class="card" id="yawmiyaCard">
    <div class="card-title">يومية المحاسب — حلقة كل يوم</div>
    <p class="lead">كل يوم مشكلة محاسبية من الشغل الحقيقي وحلها في دقايق: قيد غلط، تسوية، أو معالجة معيارية. حلقة جديدة كل يوم.</p>
    <div id="yawmiyaList" class="y-list">
      <div class="y-soon">أول حلقة تنزل قريبًا — هتظهر هنا وتشتغل من غير ما تسيب الصفحة.</div>
    </div>
    <div style="margin-top:12px"><a class="btn sm" href="yawmiya/">صفحة يومية المحاسب</a></div>
  </div>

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

  <div class="card" id="certsCard">
    <div class="card-title">أقسام الشهادات المهنية</div>
    <p class="lead">اختار الشهادة تشوف حلقاتها على البودكاست، والقايمة اللي تحت بتتفلتر على طول.</p>
    <div class="cert-row">{cert_btns}<button class="cert-btn on" type="button" data-cert="all" aria-pressed="true">الكل</button></div>
    <div id="certNote" hidden></div>
    <div class="cert-sites">مواقع الشهادات: <a href="https://itqan-ifrs.com/" target="_blank" rel="noopener">IFRS</a> · <a href="https://zomala.itqan-ifrs.com/" target="_blank" rel="noopener">SOCPA</a> · <a href="https://cia.itqan-ifrs.com/" target="_blank" rel="noopener">CIA</a> · <a href="https://cma.itqan-ifrs.com/" target="_blank" rel="noopener">CMA</a> · <a href="https://cpa.itqan-ifrs.com/" target="_blank" rel="noopener">CPA</a></div>
  </div>

  <div class="card" id="epsCard">
    <div class="card-title"><span id="epsTitle">الحلقات ({len(EPS)})</span></div>
    {rows}
  </div>
<script>window.CERT_INFO={cert_info};</script>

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
    <a class="btn" href="https://meamar.itqan-ifrs.com/">شوف الخدمات والباقات</a>
  </div>
"""
    body += tail()
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(body)

# ---------- episode pages ----------
def build_episode(e, prev, nxt):
    body = head(f"الحلقة {e['numAr']}: {e['title']} | {POD['title']}", e["short"], ep=e["id"], canon=SITE + e["page"])
    body = body.replace("<head>\n", "<head>\n" + INLINE_CSS + "\n", 1)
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
