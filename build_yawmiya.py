#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني فيد «يومية المحاسب» من yawmiya.json.

الاستخدام: python3 build_yawmiya.py

yawmiya.json في جذر المستودع (نفس مسار episodes.json)، وشكله:
[{"id":"y-001","title":"...","description":"...","series":"يومية المحاسب",
  "audio":"yawmiya/audio/y-001.mp3","page":"yawmiya/y-001.html",
  "date":"2026-12-27","duration":"5:12"}, ...]
أو {"episodes":[...]} بنفس الحقول.

لو الملف لسه مش موجود أو فاضي: السكربت بيقول كده وبس، ومبيكتبش فيد فاضي.
"""
import json, os, html, datetime, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://podcast.itqan-ifrs.com/"
FEED_LINK = SITE + "yawmiya/"
DATA_PATH = os.path.join(HERE, "yawmiya.json")
OUT = os.path.join(HERE, "yawmiya", "feed.xml")
TITLE = "يومية المحاسب"
DESC = "كل يوم مشكلة محاسبية من الشغل الحقيقي وحلها في دقايق — قيد، تسوية، أو معالجة معيارية."
AUTHOR = "السيد إبراهيم"


def load():
    if not os.path.exists(DATA_PATH):
        return []
    try:
        d = json.load(open(DATA_PATH, encoding="utf-8"))
    except Exception as e:
        print("yawmiya.json مش مقروء:", e)
        return []
    eps = d if isinstance(d, list) else d.get("episodes", [])
    return [e for e in eps if e.get("audio") and e.get("title")]


def pub_date(e):
    raw = (e.get("date") or "").strip()
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S"):
        try:
            dt = datetime.datetime.strptime(raw[:len("2026-12-27T00:00:00")], fmt)
            return dt.strftime("%a, %d %b %Y 06:00:00 +0300")
        except Exception:
            pass
    return datetime.datetime.now().strftime("%a, %d %b %Y 06:00:00 +0300")


def size_of(audio):
    p = os.path.join(HERE, audio.lstrip("/"))
    try:
        return os.path.getsize(p)
    except Exception:
        return 0


def build():
    eps = load()
    if not eps:
        print("لا حلقات في yawmiya.json — مفيش فيد اتكتب.")
        return 1
    eps = sorted(eps, key=lambda e: str(e.get("date", "")))
    items = []
    for e in reversed(eps):
        audio = e["audio"] if e["audio"].startswith("http") else SITE + e["audio"].lstrip("/")
        page = e.get("page") or ""
        link = SITE + page.lstrip("/") if page else FEED_LINK
        dur = (e.get("duration") or "").strip()
        dur_tag = ""
        if dur.count(":") == 1:
            m, s = dur.split(":")
            dur_tag = "<itunes:duration>%d:%02d</itunes:duration>" % (int(m), int(s))
        items.append("""    <item>
      <title>{title}</title>
      <description>{desc}</description>
      <link>{link}</link>
      <guid isPermaLink="false">{gid}</guid>
      <pubDate>{pub}</pubDate>
      {dur}
      <enclosure url="{audio}" length="{size}" type="audio/mpeg"/>
      <itunes:author>{author}</itunes:author>
    </item>""".format(
            title=html.escape(e["title"]),
            desc=html.escape(e.get("description") or e["title"]),
            link=link, gid=html.escape(str(e.get("id") or e["title"])),
            pub=pub_date(e), dur=dur_tag, audio=audio, size=size_of(e["audio"]),
            author=html.escape(AUTHOR)))

    feed = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{title}</title>
    <link>{link}</link>
    <language>ar</language>
    <description>{desc}</description>
    <atom:link href="{feedurl}" rel="self" type="application/rss+xml"/>
    <itunes:author>{author}</itunes:author>
    <itunes:owner><itunes:name>{author}</itunes:name></itunes:owner>
    <itunes:explicit>no</itunes:explicit>
    <itunes:image href="{site}cover-3000-v2.jpg"/>
    <image>
      <url>{site}cover-3000-v2.jpg</url>
      <title>{title}</title>
      <link>{link}</link>
    </image>
{items}
  </channel>
</rss>
""".format(title=html.escape(TITLE), link=FEED_LINK, desc=html.escape(DESC),
           feedurl=SITE + "yawmiya/feed.xml", author=html.escape(AUTHOR),
           site=SITE, items="".join(items))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(feed)
    print("اتكتب:", OUT, "-", len(eps), "حلقة")
    return 0


if __name__ == "__main__":
    sys.exit(build())
