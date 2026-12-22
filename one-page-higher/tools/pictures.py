# Skies, ground and sea surface. python3 tools/pictures.py RAW : skies are kept as  v / (v + 1)  so bright clouds survive in a small file.
import sys, os, numpy as np
from PIL import Image
RAW = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__)) + '/../assets/'; what = sys.argv[2] if len(sys.argv) > 2 else 'all'
def hdr(p):
    f = open(p, 'rb').read(); i = f.index(b'\n\n') + 2; j = f.index(b'\n', i); dims = f[i:j].split(); H, W = int(dims[1]), int(dims[3]); b = np.frombuffer(f, np.uint8, offset=j + 1); out = np.zeros((H, W, 4), np.uint8); k = 0; raw = b.tobytes()
    for y in range(H):
        k += 4
        for c in range(4):
            x = 0; row = out[y, :, c]
            while x < W:
                n = raw[k]; k += 1
                if n > 128: n -= 128; row[x:x + n] = raw[k]; k += 1
                else: row[x:x + n] = b[k:k + n]; k += n
                x += n
    e = np.ldexp(1.0, out[..., 3].astype(int) - 136); return out[..., :3] * e[..., None]
def sky(name, out, gain, warm=(1, 1, 1)):
    a = hdr(f'{RAW}/hdri/{name}_4k.hdr') * gain * np.array(warm); H, W, _ = a.shape; l = a @ [.2126, .7152, .0722]; w = l[:H // 2 + 30]; y, x = np.unravel_index(np.argmax(np.where(w > np.percentile(w, 99.995), w, 0)), w.shape); s = w > w.max() * .3; yy, xx = np.nonzero(s); x = int(np.median(xx)); y = int(np.median(yy)); a = np.roll(a, W // 2 - x, axis=1); el = 90 - y / H * 180
    a = a[:int(H * .53)]; col = a[:H // 2].reshape(-1, 3).mean(0); v = a / (a + 1); v = np.clip(v, 0, 1) ** (1 / 2.2); im = (v * 255 + np.random.default_rng(1).random(v.shape) - .5).clip(0, 255).astype(np.uint8); Image.fromarray(im).save(OUT + out, quality=88, method=6); print(out, 'sun', round(el, 1), 'deg, mean light', col.round(2), os.path.getsize(OUT + out) // 1000, 'KB', flush=True)
def tex(name, out, px, k='Diffuse', q=80, kind='jpg'): im = Image.open(f'{RAW}/tex/{name}_{k}.jpg').convert('RGB').resize((px, px), Image.LANCZOS); im.save(OUT + out, quality=q, method=6); return os.path.getsize(OUT + out) // 1000
def sea():      # one tile of real wave spectrum: x, z slope and height
    n = 512; L = 64.0; r = np.random.default_rng(5); k = np.fft.fftfreq(n, L / n) * 2 * np.pi; KX, KY = np.meshgrid(k, k); K = np.hypot(KX, KY); K[0, 0] = 1; V = 7.5; g = 9.81; Lw = V * V / g; d = (KX * .92 + KY * .39) / K; P = np.exp(-1 / (K * Lw) ** 2) / K ** 4 * (.25 + .75 * d * d) * np.exp(-(K * .035) ** 2); P[0, 0] = 0; F = np.sqrt(P) * (r.normal(size=(n, n)) + 1j * r.normal(size=(n, n))); h = np.real(np.fft.ifft2(F)); f = np.fft.fft2(h); sx = np.real(np.fft.ifft2(1j * KX * f)); sy = np.real(np.fft.ifft2(1j * KY * f)); m = max(np.abs(sx).max(), np.abs(sy).max()) * .75; hh = (h - h.min()) / (h.max() - h.min()); im = np.dstack([(sx / m * .5 + .5), (sy / m * .5 + .5), hh]); Image.fromarray((im.clip(0, 1) * 255).astype(np.uint8)).save(OUT + 'sea.webp', quality=90, method=6); print('sea', os.path.getsize(OUT + 'sea.webp') // 1000, 'KB')
if what in ('all', 's1'): sky('kloppenheim_06_puresky', 'sky1.webp', 1.0)
if what in ('all', 's2'): sky('belfast_sunset_puresky', 'sky2.webp', 1.0)
if what in ('all', 's3'): sky('qwantani_dusk_2_puresky', 'sky3.webp', 1.0)
if what in ('all', 'g'):
    print('ground', [tex(n, o + '.webp', p) for n, o, p in (('rock_face_03', 'rock', 2048), ('snow_02', 'snow', 1024), ('forrest_ground_01', 'forest', 1024), ('coast_sand_rocks_02', 'shore', 1024), ('aerial_rocks_02', 'crag', 2048))], [tex(n, o + '_n.webp', p, 'nor_gl', 84) for n, o, p in (('rock_face_03', 'rock', 2048), ('snow_02', 'snow', 1024), ('forrest_ground_01', 'forest', 1024), ('aerial_rocks_02', 'crag', 1024))]); sea()
