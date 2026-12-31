"""Build opinglobal.com/art from art/collections/*.json. Run: python art/build.py
To add a collection: make its pictures with images.py, add one JSON file, run this, commit."""
import html, json, pathlib, re
from datetime import datetime, timezone
from email.utils import format_datetime
HERE = pathlib.Path(__file__).parent; SITE = HERE.parent / 'site'; OUT = SITE / 'art'; URL = 'https://opinglobal.com/art/'
e = html.escape
cols = sorted((json.loads(p.read_text()) for p in (HERE / 'collections').glob('*.json')), key=lambda c: (c['added'], -c['order']), reverse=True)
PAINT = [('Chalk', '#F4F5F2'), ('Mist', '#C3D0D0'), ('Oat', '#C9B79A'), ('Sage', '#5F6F57'), ('Rust', '#A9502F'), ('Deep sea', '#1F4E5F'), ('Charcoal', '#2F3437')]
def dark(h): r, g, b = (int(h[i:i+2], 16) for i in (1, 3, 5)); return .299*r + .587*g + .114*b < 150
def head(title, desc, path, image, extra=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{URL}{path}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}{path}"><meta property="og:image" content="{URL}{image}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/art/logo.png"><link rel="alternate" type="application/rss+xml" title="New from OPIN Art" href="/art/feed.xml">
<link rel="preload" href="/art/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/art/art.css">{extra}
</head>
<body>
<header class="top"><a class="mark" href="/art/"><img src="/art/logo.png" alt="" width="40" height="40">OPIN Art</a><nav aria-label="OPIN Art"><a href="/art/#collections">Collections</a><a href="/art/guides/gallery-wall-above-couch/">Hanging guide</a><a href="/art/#how">How it works</a></nav></header>
'''
FOOT = f'''<footer><div><p>OPIN Art is part of OPIN Global. Questions about an order? <a href="mailto:support@opinglobal.com">support@opinglobal.com</a></p>
<p><a href="https://www.pinterest.com/opinapp/">Pinterest</a> <a href="/art/feed.xml">New art feed</a> <a href="/privacy.html">Privacy policy</a> <a href="/terms.html">Terms of service</a></p></div></footer>
<script src="/art/art.js" defer></script>
</body></html>
'''
def chips(c):
    paints = PAINT if any(p[1] == c['wall'] for p in PAINT) else [('First color', c['wall'])] + PAINT
    s = ''.join(f'<label style="--chip:{h}"><input type="radio" name="wall-{c["slug"]}" value="{h}"{" checked" if h == c["wall"] else ""}><span></span><b>{n}</b></label>' for n, h in paints)
    return f'<fieldset class="paint"><legend>Paint the wall</legend>{s}</fieldset>'
def frame(c, i, size='(max-width:700px) 45vw, 260px', link=True, lazy=True):
    p = c['prints'][i]; img = f'<img src="/art/img/{c["slug"]}/{i+1}.webp" alt="{e(p["title"])}: {e(p["alt"].lower())}" width="800" height="1000" sizes="{size}"{" loading=lazy" if lazy else ""}>'
    return f'<a class="frame f{i+1}" href="/art/{c["slug"]}/#{i+1}">{img}</a>' if link else f'<div class="frame">{img}</div>'
def poster_ld(c):
    """one product per poster, so search engines can show the real price"""
    out = [{'@context': 'https://schema.org', '@type': 'Product', 'name': f'{p["title"]} poster, {c["name"]}', 'description': f'{p["alt"]}. A matte poster from the {c["name"]} set, printed to order and shipped within the United States. Frame not included. Made with AI and code, picked by a person.', 'image': f'{URL}img/{c["slug"]}/{i}.webp', 'brand': {'@type': 'Brand', 'name': 'OPIN Art'}, 'offers': {'@type': 'AggregateOffer', 'lowPrice': '24', 'highPrice': '39', 'offerCount': 4, 'priceCurrency': 'USD', 'availability': 'https://schema.org/InStock', 'url': p['poster']}} for i, p in enumerate(c['prints'], 1) if p.get('poster')]
    return '\n<script type="application/ld+json">' + json.dumps(out) + '</script>' if out else ''
def ld(c):
    return poster_ld(c) + '\n<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'Product', 'name': c['name'] + ': 5 printable wall art prints', 'description': c['about'], 'image': [f'{URL}img/{c["slug"]}/{i}.webp' for i in range(1, 6)], 'brand': {'@type': 'Brand', 'name': 'OPIN Art'}, 'offers': {'@type': 'Offer', 'price': str(c['price']), 'priceCurrency': 'USD', 'availability': 'https://schema.org/InStock', 'url': c['gumroad']}}) + '</script>'
def wall(c, n):
    cls = 'on-dark' if dark(c['wall']) else 'on-light'; frames = ''.join(frame(c, i, lazy=n > 0) for i in range(5))
    return f'''<section class="wall {cls} hang{n % 3}" style="--wall:{c["wall"]}" aria-labelledby="{c["slug"]}">
<div class="hang">{frames}</div>
<div class="label"><h2 id="{c["slug"]}"><a href="/art/{c["slug"]}/">{e(c["name"])}</a></h2><p>{e(c["about"])}</p>
<p class="buy"><a class="button" href="{c["gumroad"]}">Download all five, ${c["price"]}</a> <a href="/art/{c["slug"]}/#prints">Order printed posters, from ${POSTER_FROM}</a></p>{chips(c)}</div>
</section>
'''
POSTER_FROM = 24  # lowest poster price in the OPIN ART Printify shop
def poster(p): return f' <a class="poster" href="{p["poster"]}">Order the poster, from ${POSTER_FROM}</a>' if p.get('poster') else ''
count = len(cols) * 5
page = head('OPIN Art: printable wall art sets', f'{count} printable wall art prints in matching sets of five. Download, print at 8 x 10 inches and frame. New sets are added here first.', '', f'img/{cols[0]["slug"]}/share.jpg')
page += f'''<main>
<div class="intro"><h1>Wall art you can print tonight</h1><p>Each set is five prints made to hang together. Download the files and print them yourself at 8 x 10 inches, or order any print as a poster and we ship it. Pick a paint color under any set to see it on a wall like yours.</p></div>
<div id="collections">
{''.join(wall(c, n) for n, c in enumerate(cols))}</div>
<section class="how" id="how"><h2>How it works</h2><dl>
<div><dt>If you download</dt><dd>You get five picture files and one PDF with all five, sized 8 x 10 inches at 300 dpi. Nothing is shipped and frames are not included.</dd></div>
<div><dt>If you order a poster</dt><dd>We print it on matte paper and ship it to you in the United States. Pick 12 x 18, 16 x 24, 20 x 30 or 24 x 36 inches. Posters are sold one at a time, without a frame. <a href="https://opin-art.printify.me/">See all the posters</a>.</dd></div>
<div><dt>Where to print</dt><dd>At home on heavy matte paper, or send the PDF to a print shop. <a href="/art/guides/print-wall-art-at-home/">See the printing guide</a>. Colors look a little different on every screen and printer.</dd></div>
<div><dt>How the art is made</dt><dd>We design it with AI and computer code. A person picks and approves every print before it goes up.</dd></div>
<div><dt>What you can do with it</dt><dd>Print it for your own home as many times as you like. Please do not resell the files or prints.</dd></div>
</dl></section>
</main>
''' + FOOT
OUT.mkdir(exist_ok=True); (OUT / 'index.html').write_text(page)
for c in cols:
    d = OUT / c['slug']; d.mkdir(exist_ok=True); others = [o for o in cols if o is not c][:3]; cls = 'on-dark' if dark(c['wall']) else 'on-light'
    prints = ''.join(f'<figure id="{i+1}">{frame(c, i, "(max-width:700px) 85vw, 420px", False, i > 0)}<figcaption>{e(p["title"])}{poster(p)}</figcaption></figure>' for i, p in enumerate(c['prints']))
    more = ''.join(f'<a href="/art/{o["slug"]}/"><img src="/art/img/{o["slug"]}/2.webp" alt="" width="800" height="1000" loading="lazy"><span>{e(o["name"])}</span></a>' for o in others)
    d.joinpath('index.html').write_text(head(c.get('title') or f'{c["name"]}: 5 printable wall art prints', c['about'], c['slug'] + '/', f'img/{c["slug"]}/share.jpg', ld(c)) + f'''<main>
<section class="wall set {cls}" style="--wall:{c["wall"]}" aria-labelledby="name"><div class="label"><h1 id="name">{e(c["name"])}</h1><p>{e(c["about"])}</p>
<p class="buy"><a class="button" href="{c["gumroad"]}">Download all five, ${c["price"]}</a> <a href="#prints">Or order a printed poster, from ${POSTER_FROM}</a></p><p class="note">The download is five picture files and one PDF, 8 x 10 inches. Posters are 12 x 18 to 24 x 36 inches, sold one at a time and shipped within the United States. Shipping is added at checkout. Frames not included. Made with AI and code, picked by a person.</p>{chips(c)}</div>
<div class="prints" id="prints">{prints}</div></section>
<section class="more"><h2>More sets</h2><div>{more}</div></section>
</main>
''' + FOOT)
def when(c): return format_datetime(datetime.fromisoformat(c['added'] + 'T20:00:00').replace(tzinfo=timezone.utc))
items = ''.join(f'<item><title>{e(c["name"])}: 5 printable wall art prints</title><link>{URL}{c["slug"]}/</link><guid>{URL}{c["slug"]}/</guid><pubDate>{when(c)}</pubDate><description>{e(c["about"])} Made with AI and code.</description><enclosure url="{URL}img/{c["slug"]}/pin.jpg" type="image/jpeg" length="{(OUT/"img"/c["slug"]/"pin.jpg").stat().st_size}"/></item>' for c in cols)
(OUT / 'feed.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>OPIN Art</title><link>{URL}</link><description>New printable wall art sets from OPIN Art.</description>{items}</channel></rss>\n')
from guides import build as guides
def build_guides(): return guides(OUT, head, FOOT, {c['slug']: c for c in cols})
sm = SITE / 'sitemap.xml'; s = re.sub(r'  <url><loc>https://opinglobal\.com/art/.*?</url>\n', '', sm.read_text())
new = f'  <url><loc>{URL}</loc><lastmod>{cols[0]["added"]}</lastmod></url>\n' + ''.join(f'  <url><loc>{URL}{c["slug"]}/</loc><lastmod>{c["added"]}</lastmod></url>\n' for c in cols)
new += ''.join(f'  <url><loc>{URL}{g}</loc></url>\n' for g in build_guides())
sm.write_text(s.replace('</urlset>', new + '</urlset>')); print(len(cols), 'collections built')
