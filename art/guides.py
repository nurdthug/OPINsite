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
    price = a['price']; made = f'It is a digital download, ${price} for five, that you print and frame yourself. Made with AI and code, picked by a person.'
    also = lambda *g: '<h2>More help</h2><ul>' + ''.join(f'<li><a href="/art/guides/{k}/">{t}</a></li>' for k, t in g) + '</ul>'
    HANG, PRINT, BATH = ('gallery-wall-above-couch', 'How to hang a gallery wall above the couch'), ('print-wall-art-at-home', 'How to print wall art at home or at a shop'), ('bathroom-wall-art', 'Bathroom wall art: what to hang and where')
    LARGE = ('large-wall-art-size-guide', 'Large wall art: what size to hang where')
    pair = lambda *c: '<div class="pair">' + ''.join(f'<a href="/art/{k["slug"]}/"><img src="/art/img/{k["slug"]}/2.webp" alt="" width="800" height="1000" loading="lazy"><span>{k["name"]}</span></a>' for k in c) + '</div>'
    def write(g, desc, image, body):
        d = out / 'guides' / g[0]; d.mkdir(parents=True, exist_ok=True)
        d.joinpath('index.html').write_text(head(g[1], desc, f'guides/{g[0]}/', image) + f'<main class="guide">\n<h1>{g[1]}</h1>\n{body}\n</main>\n' + foot)
    q = cols['quiet-grove']; e = cols['evening-tide']
    write(PRINT, 'Printer settings, paper, trimming and what to ask a print shop for, so an 8 x 10 download comes out the right size.', 'img/quiet-grove/share.jpg', f"""<p class="lead">The two settings that matter most: actual size, and matte paper.</p>
<h2>Print at home</h2>
<ol><li>Open the PDF. It has one print on each page.</li><li>Pick the best or high quality setting.</li><li>Load heavy matte paper or matte photo paper.</li><li>Set the scale to actual size or 100 percent. Do not use fit to page, because it changes the size.</li><li>Print one page first and look at the color in daylight.</li><li>Let the ink dry, then trim with a ruler and a craft knife, or a paper trimmer.</li></ol>
<p>Letter paper is 8.5 x 11 inches, so an 8 x 10 print leaves a quarter inch to trim on each side and half an inch at the top and bottom.</p>
<h2>Print at a shop</h2>
<p>Upload the PDF or a picture file, or bring it on a drive. Ask for this:</p>
<ul><li>8 x 10 inches, printed at actual size</li><li>Matte finish, on heavy paper or photo paper</li><li>No cropping and no borders added</li></ul>
<p>If they ask about rights, tell them it is a file you bought for your own home.</p>
<h2>Which frame fits</h2>
<p>An 8 x 10 print fits an 8 x 10 frame with no mat. For a wider look, use an 11 x 14 frame with a mat cut for 8 x 10.</p>
<h2>If the color looks different</h2>
<p>Screens glow and paper does not, so prints look a little darker. Printers differ too. If a page comes out dull, check that the paper setting matches the paper you loaded.</p>
<h2>Something to print</h2>
<p>Every OPIN Art set is five prints made to hang together, at 8 x 10 inches and 300 dpi. {made}</p>
{pair(q, a)}
{also(HANG, BATH)}""")
    write(BATH, 'Where to hang art in a bathroom, what size works, and how to keep paper prints safe from steam.', 'img/guides/bathroom-share.jpg', f"""<p class="lead">Small prints suit bathrooms, because the walls are broken up by mirrors, tile and towels.</p>
<img class="room" src="/art/img/guides/bathroom-1.webp" alt="Three framed prints in a row above a white bathtub" width="900" height="1350">
<h2>Above the tub: three in a row</h2>
<p>Three slim 8 x 10 frames, each about {F} inches wide, with {GAP} inches between them come to {3*F+2*GAP} inches. That sits well over a standard 60 inch tub. Hang them high enough that splashes do not reach.</p>
<img class="room" src="/art/img/guides/bathroom-2.webp" alt="Two framed prints stacked beside a round mirror and a sink" width="900" height="1350" loading="lazy">
<h2>Beside the mirror: two, one over the other</h2>
<p>Stacked with a {GAP} inch gap, two frames are {2*H+GAP} inches tall and only {F} inches wide. Line the middle of the pair up with the middle of the mirror.</p>
<h2>On a shelf: two, leaning</h2>
<p>No holes needed. Put the frames at the back, and towels or a candle to one side. Keep any flame well away from paper and towels.</p>
<h2>Steam and paper</h2>
<ul><li>Frame behind glass or clear plastic, never bare paper.</li><li>Keep prints out of the shower and away from direct splashes.</li><li>Run the fan or open a window after a shower.</li><li>Do not hang something you cannot replace. A print you can print again is a good choice here.</li></ul>
<h2>Prints that suit a bathroom</h2>
<p>Evening Tide is layered waves in teal, rust and sand. Quiet Grove is simple sage branches. {made}</p>
{pair(e, q)}
<p>The rooms on this page are 3D pictures. The prints in them are the real artwork.</p>
{also(PRINT, HANG)}""")
    # a slim frame adds about one inch on each side of a poster; 3 inches between frames
    P = lambda n, w: n * (w + 2) + (n - 1) * 3
    big = [(0, 0, 26, 38), (29, 0, 26, 38)]; one = [(0, 0, 26, 38)]; three = [(i * 21, 0, 18, 26) for i in range(3)]
    line = lambda what, wide, n, w, h: f'<tr><td>{what}, {wide} in</td><td>{round(wide * .67)} in</td><td>{["", "One", "Two", "Three"][n]} {w} x {h}, {P(n, w)} in across</td></tr>'
    table = ''.join(line(*x) for x in (('Small console', 40, 1, 24, 36), ('Loveseat', 54, 2, 16, 24), ('Queen bed', 60, 2, 16, 24), ('Couch', 72, 2, 20, 30), ('King bed', 76, 2, 24, 36), ('Couch', 80, 2, 24, 36), ('Long couch', 90, 3, 16, 24)))
    write(LARGE, 'Poster sizes for above a couch, a bed or a console, drawn to scale, with the widths worked out for you.', 'img/guides/large-share.jpg', f"""<p class="lead">It is easy to buy art too small for the wall. Here is how to pick a size that fills the wall, with the sums already done.</p>
<h2>The two thirds rule</h2>
<p>Art looks right when it is about two thirds as wide as the furniture under it. Measure the furniture, multiply by 0.67, and get close to that number. A few inches either way is fine.</p>
<div class="table"><table><thead><tr><th>Furniture</th><th>Aim for</th><th>What gets you there</th></tr></thead><tbody>{table}</tbody></table></div>
<p>The widths across count slim frames, about an inch on each side, with 3 inches between them.</p>
<h2>Above a couch</h2>
<div class="layouts">{fig(big, 'Two 24 x 36 posters.', f'{P(2, 24)} inches across, right for an 80 inch couch.')}{fig(one, 'One 24 x 36 poster.', '26 inches across. Good over a loveseat if you like space around it, but lost over a long couch.', 54)}{fig(three, 'Three 16 x 24 posters.', f'{P(3, 16)} inches across, for a long couch.', 90)}</div>
<img class="room" src="/art/img/guides/large-2.webp" alt="A 20 x 30 inch arch poster in an oak frame above a rust couch" width="900" height="1350" loading="lazy">
<h2>Above a bed</h2>
<p>Go by the bed, not the wall. Two 16 x 24 posters side by side suit a queen. Two 24 x 36 suit a king. One tall poster in the middle also works when the bed has a low headboard. Keep the bottom of the frame 6 to 10 inches above the headboard.</p>
<img class="room" src="/art/img/guides/large-1.webp" alt="A 20 x 30 inch poster of coastal waves above a bed with teal and rust pillows" width="900" height="1350" loading="lazy">
<h2>On a bare wall</h2>
<p>With no furniture under it, hang the art so its middle is about 57 inches from the floor. That is a common gallery height, close to eye level for most people.</p>
<h2>Check before you buy</h2>
<ol><li>Cut the poster size out of paper, or mark it on the wall with painter's tape.</li><li>Leave it up for a day and look from where you sit.</li><li>If you are stuck between two sizes, the bigger one is usually right.</li><li>Pick a standard size, so a ready made frame will fit. 16 x 24, 20 x 30 and 24 x 36 are all easy to find.</li></ol>
<h2>Posters in these sizes</h2>
<p>Every OPIN Art print comes as a matte poster in 12 x 18, 16 x 24, 20 x 30 and 24 x 36 inches, from $24 plus shipping. We print it when you order and ship it within the United States. Frames not included. Made with AI and code, picked by a person.</p>
{pair(a, e, b, q)}
<p>The rooms on this page are 3D pictures. The posters in them are the real artwork, shown at 20 x 30 inches.</p>
{also(HANG, BATH)}""")
    p = out / slug / 'index.html'; p.write_text(p.read_text().replace('</main>', also(LARGE, PRINT, BATH) + '\n</main>'))
    return [slug, f'guides/{PRINT[0]}/', f'guides/{BATH[0]}/', f'guides/{LARGE[0]}/']
