"""Guides on opinglobal.com/art/guides. Measurements here are arithmetic from the real print size, 8 x 10 inches."""
F, GAP = 9, 2  # outside width of a slim 8 x 10 frame, and the space between frames, in inches
H = 11
def drawing(boxes, couch, label):
    """Front view in inches, couch included, so the picture is to scale."""
    w = couch + 16; right = max(x + a for x, y, a, b in boxes); shift = (w - right) / 2; top = max(y + b for x, y, a, b in boxes); ground = top + 8 + 42
    f = ''.join(f'<rect x="{x+shift}" y="{top-y-b+10}" width="{a}" height="{b}" fill="#fff" stroke="#d8b487" stroke-width="1"/><circle cx="{x+shift+a/2}" cy="{top-y-b+10+b/2}" r="{a*.22}" fill="{c}"/>' for (x, y, a, b), c in zip(boxes, ['#C4623A', '#6F8A6A', '#E0A458', '#3F4A3C', '#1F4E5F']))
    y = top + 18
    return f'<svg viewBox="0 0 {w} {ground+2}" role="img" aria-label="{label}"><rect width="{w}" height="{ground+2}" fill="#C3D0D0"/>{f}<g fill="#2F3437"><rect x="12" y="{y}" width="{couch-8}" height="20" rx="4"/><rect x="8" y="{y+9}" width="9" height="18" rx="3"/><rect x="{couch-1}" y="{y+9}" width="9" height="18" rx="3"/><rect x="13" y="{y+17}" width="{couch-10}" height="11" rx="2" fill="#485056"/><rect x="15" y="{y+28}" width="2" height="4"/><rect x="{couch-1}" y="{y+28}" width="2" height="4"/></g></svg>'
def build(out, head, foot, cols):
    row = [(i * (F + GAP), 0, F, H) for i in range(5)]
    two = [(0, H + GAP, F, H), (F + GAP, H + GAP, F, H), (2 * (F + GAP), H + GAP, F, H), ((F + GAP) / 2, 0, F, H), ((F + GAP) * 1.5, 0, F, H)]
    step = [(i * (F + GAP), y, F, H) for i, y in enumerate([0, 5, 1, 6, 2])]
    wide = lambda b: max(x + a for x, y, a, h in b)
    fig = lambda b, t, d, couch=80: f'<figure>{drawing(b, couch, t + " above an " + str(couch) + " inch couch, to scale")}<figcaption><b>{t}</b> {d}</figcaption></figure>'
    a, b = cols['desert-arches'], cols['terra-cotta-stones']
    slug = 'guides/gallery-wall-above-couch/'; d = out / slug; d.mkdir(parents=True, exist_ok=True)
    d.joinpath('index.html').write_text(head('How to hang a gallery wall above the couch', 'Three layouts for five 8 x 10 prints above a couch, drawn to scale, with the exact widths, heights and spacing.', slug, 'img/desert-arches/share.jpg') + f"""<main class="guide">
<h1>How to hang a gallery wall above the couch</h1>
<p class="lead">For five 8 x 10 prints and an ordinary couch. Every drawing here is to scale.</p>
<h2>Start with the couch</h2>
<p>A common rule is to fill about two thirds of the couch width. Measure your couch, multiply by 0.67, and aim close to that number. An 80 inch couch wants about {round(80*.67)} inches of art. Leave 6 to 10 inches between the top of the couch and the lowest frame, so heads do not knock it.</p>
<h2>Pick a layout</h2>
<p>These use slim 8 x 10 frames, about {F} x {H} inches on the outside, with {GAP} inches between them. Check your own frames, since a wide frame or a mat adds up quickly over five.</p>
<div class="layouts">{fig(row, 'One row.', f'{wide(row)} inches wide. The easiest to get straight and the right width for an 80 inch couch.')}{fig(two, 'Three over two.', f'{wide(two)} inches wide and {2*H+GAP} inches tall. Best above a loveseat or in a narrow spot.', 54)}{fig(step, 'Up and down.', f'{wide(step)} inches wide. Looser, and small mistakes do not show.')}</div>
<h2>If your couch is longer than 80 inches</h2>
<p>Use 11 x 14 frames with a mat cut for an 8 x 10 print. At about 12 inches wide outside, five in a row with {GAP} inch gaps come to {5*12+4*GAP} inches, which suits a couch around {round(68/.67/5)*5} inches long.</p>
<h2>Hang it once</h2>
<ol><li>Trace each frame on paper and cut the shapes out.</li><li>Tape the paper to the wall. Start with the middle piece, centered on the couch.</li><li>Work outward and keep every gap the same. A strip of cardboard cut to {GAP} inches is faster than a ruler.</li><li>Step back and sit down. Look from the seat across the room before you make a hole.</li><li>Mark the hook spot through the paper, then take the paper down and hang the frames.</li></ol>
<h2>Prints that already match</h2>
<p>Each set has five 8 x 10 prints in one palette, for ${a["price"]}. It is a digital download that you print and frame yourself. Made with AI and code, picked by a person.</p>
<div class="pair">{"".join(f'<a href="/art/{c["slug"]}/"><img src="/art/img/{c["slug"]}/2.webp" alt="" width="800" height="1000" loading="lazy"><span>{c["name"]}</span></a>' for c in (a, b))}</div>
</main>
""" + foot)
    return [slug]
