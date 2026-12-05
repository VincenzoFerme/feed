#!/usr/bin/env python3
"""Sposta in feed.xml gli elementi di coda.json arrivati all'orario, solo negli slot 08/12/16/20 Europe/Rome.
Uso: python3 publish.py [--forza]  (--forza ignora lo slot, per prove manuali)"""
import json, sys, html, email.utils, datetime as dt
from zoneinfo import ZoneInfo
ROME = ZoneInfo("Europe/Rome"); SLOTS = {8, 12, 16, 20}
now = dt.datetime.now(ROME)
if "--forza" not in sys.argv and now.hour not in SLOTS:
    print(f"{now:%H:%M} fuori slot: nessuna modifica"); sys.exit(0)
coda = json.load(open("coda.json", encoding="utf-8"))
pubblicati = json.load(open("pubblicati.json", encoding="utf-8"))
dovuti = [p for p in coda if dt.datetime.fromisoformat(p["plannedAt"]) <= now]
if not dovuti:
    print("nessun elemento dovuto"); sys.exit(0)
ids = {p["id"] for p in pubblicati}
pubblicati += [dict(p, publishedAt=now.isoformat()) for p in dovuti if p["id"] not in ids]
coda = [p for p in coda if p not in dovuti]
x = lambda s: html.escape(s or "", quote=False)
items = []
for p in sorted(pubblicati, key=lambda p: p["plannedAt"], reverse=True):
    link = next((u for u in (p.get("linkedin", ""), p.get("source", "")) if u.startswith("https://")), "")
    cats = "".join(f"<category>{x(c)}</category>" for c in [p.get("type", "")] + p.get("tags", []) if c)
    items.append(f'<item><title>{x(p["title"])}</title>{f"<link>{x(link)}</link>" if link else ""}<guid isPermaLink="false">{x(p["id"])}</guid>'
                 f'<pubDate>{email.utils.format_datetime(dt.datetime.fromisoformat(p["publishedAt"]))}</pubDate>{cats}<description>{x(p["text"][:2900])}</description></item>')
feed = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        '<title>Letture e riflessioni · Vincenzo Ferme</title><link>https://www.vincentferme.com/</link>'
        '<atom:link href="https://vincenzoferme.github.io/feed/feed.xml" rel="self" type="application/rss+xml"/>'
        '<description>Articoli letti, idee e riflessioni su cloud native, piattaforme, AI e tecnologia per le organizzazioni.</description>'
        f'<language>it-it</language><lastBuildDate>{email.utils.format_datetime(now)}</lastBuildDate>\n' + "\n".join(items) + "\n</channel></rss>\n")
import xml.dom.minidom; xml.dom.minidom.parseString(feed.encode())
open("feed.xml", "w", encoding="utf-8").write(feed)
json.dump(coda, open("coda.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(pubblicati, open("pubblicati.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"pubblicati {len(dovuti)} elementi")
