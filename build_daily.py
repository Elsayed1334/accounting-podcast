#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""مولّد فيد «إتقان اليومي — الشهادات»: صفحات + RSS من daily_episodes.json"""
import json, html, os, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://podcast.itqan-ifrs.com/daily/"
DATA = json.load(open(os.path.join(HERE, "daily_episodes.json"), encoding="utf-8"))
EPS = DATA["episodes"]
CERTS = DATA["certs"]

def esc(s): return html.escape(s, quote=True)

def rel(e):
    a = e["audio"]
    return a[len("daily/"):] if a.startswith("daily/") else a

def page(e):
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(e['title'])} | إتقان اليومي</title>
<meta name="description" content="{esc(e['description'])}">
<link rel="canonical" href="{SITE}{e['page']}">
<link rel="alternate" type="application/rss+xml" title="إتقان اليومي — الشهادات" href="feed.xml">
<link rel="stylesheet" href="../style.css?v=14">
</head><body>
<main style="max-width:760px;margin:0 auto;padding:24px 16px;font-family:Tajawal,system-ui,sans-serif;line-height:1.9">
<p><a href="index.html">إتقان اليومي — الشهادات</a> · <a href="{CERTS[e['cert']]['site']}">موقع {esc(CERTS[e['cert']]['label'])}</a></p>
<h1 style="font-size:1.5rem">{esc(e['title'])}</h1>
<p style="color:#666">{esc(e['dateLabel'])} · {esc(e['durationLabel'])} دقيقة</p>
<audio controls preload="metadata" style="width:100%" src="{rel(e)}"></audio>
<p>{esc(e['description'])}</p>
<p style="color:#666;font-size:.9rem">كلمات مفتاحية: {esc(e['keywords'])}</p>
</main></body></html>
"""

def feed(cert=None):
    src = [e for e in EPS if cert is None or e["cert"] == cert]
    if not src:
        return None
    items = []
    for e in sorted(src, key=lambda x: x["pubDate"], reverse=True):
        items.append(f"""    <item>
      <title>{esc(e['title'])}</title>
      <description>{esc(e['description'])}</description>
      <link>{SITE}{e['page']}</link>
      <guid isPermaLink="false">itqan-daily-{e['id']}</guid>
      <pubDate>{e['pubDate']}</pubDate>
      <enclosure url="{SITE}{e['audio']}" length="{e['size']}" type="audio/mpeg"/>
      <itunes:duration>{e['durationHMS']}</itunes:duration>
      <category>{esc(CERTS[e['cert']]['label'])}</category>
    </item>""")
    last = max((e["pubDate"] for e in src), default="Thu, 01 Jan 2026 08:00:00 +0300")
    if cert:
        ch_title = CERTS[cert]["label"] + " — الحلقة اليومية"
        ch_desc = ("حلقة كل يوم في " + CERTS[cert]["label"] + ": شرح كامل لموضوع واحد من مواضيع الموقع، "
                   "بالعربي وبصوت واحد. السلسلة دي مستقلة عن باقي الشهادات.")
        self_href = SITE + "feed-" + cert + ".xml"
    else:
        ch_title = "إتقان اليومي — الشهادات"
        ch_desc = "حلقة قصيرة كل يوم لكل شهادة: IFRS و SOCPA و CMA و CIA و CPA و CFA و FMVA و ESAA. فكرة واحدة في الحلقة، من محتوى مواقع إتقان."
        self_href = SITE + "feed.xml"
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{ch_title}</title>
    <link>{SITE}</link>
    <atom:link href="{self_href}" rel="self" type="application/rss+xml"/>
    <description>{ch_desc}</description>
    <language>ar</language>
    <itunes:author>السيد إبراهيم</itunes:author>
    <itunes:owner><itunes:name>إتقان</itunes:name><itunes:email>info@itqan-ifrs.com</itunes:email></itunes:owner>
    <itunes:image href="https://podcast.itqan-ifrs.com/cover-1400-v2.png"/>
    <itunes:category text="Education"/>
    <itunes:explicit>false</itunes:explicit>
    <lastBuildDate>{last}</lastBuildDate>
{chr(10).join(items)}
  </channel>
</rss>
"""

def index():
    rows = []
    for e in sorted(EPS, key=lambda x: x["pubDate"], reverse=True):
        rows.append(f"""    <li style="margin:14px 0">
      <a href="{e['page']}" style="font-weight:700">{esc(e['title'])}</a>
      <div style="color:#666;font-size:.9rem">{esc(e['dateLabel'])} · {esc(e['durationLabel'])} دقيقة · {esc(CERTS[e['cert']]['label'])}</div>
      <audio controls preload="none" style="width:100%;margin-top:6px" src="{rel(e)}"></audio>
    </li>""")
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>إتقان اليومي — الشهادات</title>
<meta name="description" content="حلقة قصيرة كل يوم لكل شهادة: IFRS و SOCPA و CMA و CIA و CPA و CFA و FMVA و ESAA.">
<link rel="canonical" href="{SITE}">
<link rel="alternate" type="application/rss+xml" title="إتقان اليومي — الشهادات" href="feed.xml">
<link rel="stylesheet" href="../style.css?v=14">
</head><body>
<main style="max-width:760px;margin:0 auto;padding:24px 16px;font-family:Tajawal,system-ui,sans-serif;line-height:1.9">
<h1 style="font-size:1.6rem">إتقان اليومي — الشهادات</h1>
<p>حلقة قصيرة كل يوم لكل شهادة. فكرة واحدة في الحلقة، من محتوى مواقع إتقان.</p>
<p>{' · '.join(f'<a href="{c["site"]}">{esc(c["label"])}</a>' for c in CERTS.values())}</p>
<p><a href="feed.xml">فيد RSS لكل الشهادات</a> · <a href="https://podcast.itqan-ifrs.com/">محاسبة على القهوة</a></p>
<p style="color:#666;font-size:.9rem">فيد مستقل لكل شهادة: {chr(32).join('<a href="feed-'+c+'.xml">'+esc(CERTS[c]["label"])+'</a>' for c in CERTS)}</p>
<ul style="list-style:none;padding:0">
{chr(10).join(rows)}
</ul>
</main></body></html>
"""

def main():
    os.makedirs(os.path.join(HERE, "daily"), exist_ok=True)
    open(os.path.join(HERE, "daily", "feed.xml"), "w", encoding="utf-8").write(feed())
    for cert in CERTS:
        f = feed(cert)
        if f:
            open(os.path.join(HERE, "daily", "feed-" + cert + ".xml"), "w", encoding="utf-8").write(f)
    open(os.path.join(HERE, "daily", "index.html"), "w", encoding="utf-8").write(index())
    for e in EPS:
        open(os.path.join(HERE, "daily", e["page"]), "w", encoding="utf-8").write(page(e))
    print("daily built:", len(EPS), "episodes")

if __name__ == "__main__":
    main()
