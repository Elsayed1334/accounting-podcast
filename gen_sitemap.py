#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يعيد بناء sitemap.xml من episodes.json + daily_episodes.json + yawmiya.json."""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
SITE="https://podcast.itqan-ifrs.com/"
def load(p):
    try: return json.load(open(os.path.join(HERE,p),encoding='utf-8'))
    except Exception: return None
eps=(load('episodes.json') or {}).get('episodes',[])
daily=(load('daily_episodes.json') or {}).get('episodes',[])
y=load('yawmiya.json') or {}
yeps=y.get('episodes',[]) if isinstance(y,dict) else y
urls=[(SITE,'2026-12-27'),(SITE+'services.html','2026-12-21'),(SITE+'daily/','2026-12-27'),(SITE+'yawmiya/','2026-12-27')]
for e in eps: urls.append((SITE+e['page'], e.get('date','2026-12-21')))
for e in daily: urls.append((SITE+'daily/'+e['page'], e.get('date','2026-12-25')))
for e in yeps: urls.append((SITE+(e.get('page') or 'yawmiya/%s.html'%e['id']), e.get('date','2026-12-25')))
seen=set(); out=[]
for u,d in urls:
    if u in seen: continue
    seen.add(u); out.append((u,d))
body="\n".join("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n  </url>"%(u,d) for u,d in out)
open(os.path.join(HERE,'sitemap.xml'),'w',encoding='utf-8').write(
 '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n'%body)
print('sitemap:',len(out),'urls')
