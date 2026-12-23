# Puts the portraits of the people on one sheet for the People page. python faces.py <folder with f-<name>.png> <out.webp>
import sys, re, os
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); names = re.findall(r"'(\w+)'", re.search(r"FACES = \[(.*?)\]", open(os.path.join(here, '../js/pics.js')).read()).group(1))
N = 224; out = Image.new('RGB', (N * 5, N * 4), (42, 29, 20))
for i, k in enumerate(names):
    p = os.path.join(sys.argv[1], 'f-' + k + '.png')
    if not os.path.exists(p): print('no picture of', k); continue
    im = Image.open(p).convert('RGB'); w, h = im.size; q = int(w * .8); x, y = (w - q) // 2, int(h * .08); out.paste(im.crop((x, y, x + q, y + q)).resize((N, N), Image.LANCZOS), (i % 5 * N, i // 5 * N))
out.save(sys.argv[2], quality=84, method=6); print(os.path.getsize(sys.argv[2]) // 1000, 'KB')
