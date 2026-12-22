# Shrinks the free building and trail textures. python3 -I surfaces.py RAW/tex OUT
import sys, os
from PIL import Image
R, O = sys.argv[1], sys.argv[2]; tot = 0
for name, out, px in (('rustic_stone_wall', 'b_stone', 1024), ('weathered_plank_siding', 'b_plank', 1024), ('roof_slates_02', 'b_roof', 1024), ('rocky_trail', 'b_path', 1024), ('rock_boulder_cracked', 'b_crack', 1024)):
    for kind, tail, q in (('Diffuse', '', 80), ('nor_gl', '_n', 84)):
        p = f'{R}/{name}_{kind}.jpg'
        if not os.path.exists(p): print('missing', p); continue
        f = f'{O}/{out}{tail}.webp'; Image.open(p).convert('RGB').resize((px, px), Image.LANCZOS).save(f, quality=q, method=6); tot += os.path.getsize(f); print(out + tail, os.path.getsize(f) // 1000, 'KB')
print('total', tot // 1000, 'KB')
