# OPIN Art, the gallery at opinglobal.com/art

Everything under `site/art` except `art.css`, `art.js`, the font and the logo is built. Do not edit the HTML by hand.

Add a collection:
1. `python art/images.py <slug> <folder with 1-name.png to 5-name.png>`
2. Put `share.jpg` (1200 x 630) and `pin.jpg` (1000 x 1500) in `site/art/img/<slug>/`
3. Add `art/collections/<slug>.json`. Copy an existing one. `added` is the date it goes up.
4. `python art/build.py`, look at it, commit. Pushing to `main` publishes the site.

The gallery, a page for each set, the feed and the sitemap update themselves. RowLow approves every set before it goes up.
