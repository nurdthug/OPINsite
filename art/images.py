"""Make the web pictures for one collection: python images.py <slug> <folder with the five print PNGs>"""
import glob, pathlib, sys
from PIL import Image
slug, src = sys.argv[1:3]; out = pathlib.Path(__file__).parent.parent / 'site/art/img' / slug; out.mkdir(parents=True, exist_ok=True)
files = sorted(glob.glob(src + '/[1-5]-*.png')); assert len(files) == 5, 'Need five prints'
for i, f in enumerate(files, 1): Image.open(f).convert('RGB').resize((800, 1000), Image.LANCZOS).save(out / f'{i}.webp', quality=86, method=6)
