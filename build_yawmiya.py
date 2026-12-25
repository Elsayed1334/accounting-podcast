#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""مولّد «يومية المحاسب»: yawmiya.json + yawmiya-feed.xml + صفحات yawmiya-NNN.html
البيانات في yawmiya.json بجذر المستودع، والوكيل التاني بيسحب منه القسم."""
import json, html, os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://podcast.itqan-ifrs.com/"
FEED = SITE + "yawmiya-feed.xml"
DATA_PATH = os.path.join(HERE, "yawmiya.json")
D = json.load(open(DATA_PATH, encoding="utf-8"))
EPS = D["episodes"]

def esc(s): return html.escape(s, quote=True)

def page(e):
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(e['title'])} | يومية المحاسب</title>
<meta name="description" content="{esc(e['description'])}">
<link rel="canonical" href="{SITE}{e['page']}">
<link rel="alternate" type="application/rss+xml" title="يومية المحاسب" href="yawmiya-feed.xml">
<link rel="stylesheet" href="style.css?v=14">
</head><body>
<main style="max-width:760px;margin:0 auto;padding:24px 16px;font-family:Tajawal,system-ui,sans-serif;line-height:1.9">
<p><a href="yawmiya.html">يومية المحاسب</a> · <a href="https://podcast.itqan-ifrs.com/">محاسبة على القهوة</a></p>
<h1 style="font-size:1.5rem">{esc(e['title'])}</h1>
<p style="color:#666">{esc(e['dateLabel'])} · {esc(e['durationLabel'])} دقيقة</p>
<audio controls preload="metadata" style="width:100%" src="{e['audio']}"></audio>
<div style="white-space:pre-line">{esc(e['description'])}</div>
</main></body></html>
"""

def feed():
    items = []
    for e in sorted(EPS, key=lambda x: x["pubDate"], reverse=True):
        items.append(f"""    <item>
      <title>{esc(e['title'])}</title>
      <description>{esc(e['description'])}</description>
      <link>{SITE}{e['page']}</link>
      <guid isPermaLink="false">{e['id']}</guid>
      <pubDate>{e['pubDate']}</pubDate>
      <enclosure url="{SITE}{e['audio']}" length="{e['size']}" type="audio/mpeg"/>
      <itunes:duration>{e['durationHMS']}</itunes:duration>
    </item>""")
    last = max((e["pubDate"] for e in EPS), default="Thu, 01 Jan 2026 08:00:00 +0300")
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>يومية المحاسب</title>
    <link>{SITE}yawmiya.html</link>
    <atom:link href="{FEED}" rel="self" type="application/rss+xml"/>
    <description>مشكلة محاسبية واقعية كل يوم، وحلها خطوة بخطوة: فواتير، ضريبة، مخزون، رواتب، تسويات، وأخطاء قيود.</description>
    <language>ar</language>
    <itunes:author>السيد إبراهيم</itunes:author>
    <itunes:image href="{SITE}cover-1400-v2.png"/>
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
      <div style="color:#666;font-size:.9rem">{esc(e['dateLabel'])} · {esc(e['durationLabel'])} دقيقة</div>
      <audio controls preload="none" style="width:100%;margin-top:6px" src="{e['audio']}"></audio>
    </li>""")
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>يومية المحاسب</title>
<meta name="description" content="مشكلة محاسبية واقعية كل يوم، وحلها خطوة بخطوة.">
<link rel="canonical" href="{SITE}yawmiya.html">
<link rel="alternate" type="application/rss+xml" title="يومية المحاسب" href="yawmiya-feed.xml">
<link rel="stylesheet" href="style.css?v=14">
</head><body>
<main style="max-width:760px;margin:0 auto;padding:24px 16px;font-family:Tajawal,system-ui,sans-serif;line-height:1.9">
<h1 style="font-size:1.6rem">يومية المحاسب</h1>
<p>مشكلة محاسبية واقعية كل يوم، وحلها خطوة بخطوة.</p>
<p><a href="yawmiya-feed.xml">فيد RSS</a> · <a href="https://podcast.itqan-ifrs.com/">محاسبة على القهوة</a> · <a href="https://podcast.itqan-ifrs.com/daily/">إتقان اليومي</a></p>
<ul style="list-style:none;padding:0">
{chr(10).join(rows)}
</ul>
</main></body></html>
"""

def main():
    open(os.path.join(HERE, "yawmiya-feed.xml"), "w", encoding="utf-8").write(feed())
    open(os.path.join(HERE, "yawmiya.html"), "w", encoding="utf-8").write(index())
    for e in EPS:
        open(os.path.join(HERE, e["page"]), "w", encoding="utf-8").write(page(e))
    print("yawmiya built:", len(EPS), "episodes")

if __name__ == "__main__":
    main()
