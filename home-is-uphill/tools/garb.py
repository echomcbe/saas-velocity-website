# Patterns, cloaks, skirts and aprons for the people. Used by folk.py. Everything is painted by where it is on the body, so stripes go round and patches do not stretch.
import numpy as np
from PIL import Image, ImageDraw
def h3(i): # one steady random number per whole-number point
    i = i.astype(np.int64); n = (i[..., 0] * 374761393 + i[..., 1] * 668265263 + i[..., 2] * 2147483647) & 0xffffffff; n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff; return ((n ^ (n >> 16)) & 0xffff) / 65535.
def vn(p):
    i = np.floor(p); f = p - i; f = f * f * (3 - 2 * f); o = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): o = o + h3(i + np.array([a, b, c])) * (f[..., 0] if a else 1 - f[..., 0]) * (f[..., 1] if b else 1 - f[..., 1]) * (f[..., 2] if c else 1 - f[..., 2])
    return o
def fbm(p, n=4): return sum(vn(p * 2 ** k + k * 7.7) / 2 ** (k + 1) for k in range(n)) / (1 - .5 ** n)
sm = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
A = lambda *c: np.array(c, np.float32)
def mix(a, b, k): k = np.asarray(k)[..., None]; return a * (1 - k) + b * k
NOW = dict(neck=1.42, skirt=False) # set by folk.py for each piece: how high the neck is, and whether this is a skirt
def lay(p): # flat cloth coordinates: how far round the body, how high, and how far along a sleeve
    x, y, z = p[:, 0], p[:, 1], p[:, 2]; arm = (np.abs(x) > .235) & (z > .7) & (not NOW['skirt']); a = np.arctan2(x, -y); r = .165
    if not NOW['skirt'] and np.median(z) < .8: # trousers: round each leg by itself
        low = z < .80; a = a.copy(); r = np.where(low, .085, .165); b = np.floor(z / .04).astype(int)
        for s in (-1, 1):
            w = low & (np.sign(x) == s); zs, cx, cy = [], [], []
            for k in np.unique(b[w]): q = w & (b == k); zs.append((k + .5) * .04); cx.append((x[q].min() + x[q].max()) / 2); cy.append((y[q].min() + y[q].max()) / 2)
            if zs: a[w] = np.arctan2(x[w] - np.interp(z[w], zs, cx), -(y[w] - np.interp(z[w], zs, cy)))
    u = np.where(arm, np.arctan2(y, z - 1.2) * .06, a * r); v = np.where(arm, np.abs(x) * 1.15, z); return np.stack([u, v, np.where(arm, 3. * np.sign(x), 0)], 1), arm, a
STITCH = A(.92, .86, .7)
def small(kind, q, a, b): # little patterns inside a patch
    if kind == 1: return mix(a, b, sm(.35, .45, np.abs(((q[:, 0] * 62) % 1) - .5) * 2))
    if kind == 2: c = np.stack([(q[:, 0] * 48) % 1 - .5, (q[:, 1] * 48 + .5 * np.floor(q[:, 0] * 48)) % 1 - .5], 1); return mix(a, b, 1 - sm(.2, .28, np.hypot(c[:, 0], c[:, 1])))
    if kind == 3: return mix(a, b, .5 * (((q[:, 0] * 34) % 1) < .4) + .5 * (((q[:, 1] * 34) % 1) < .4))
    if kind == 4: return mix(a, b, sm(.3, .4, np.abs((((q[:, 1] * 40 + np.abs(((q[:, 0] * 40) % 1) - .5))) % 1) - .5) * 2))
    return np.repeat(a[None], len(q), 0)
def patchwork(cols, n=46, seed=3, stitch=STITCH, size=1.):
    def f(p, lum, c0):
        q, arm, _ = lay(p); r = np.random.RandomState(seed); s = q[r.choice(len(q), n)]; d = np.stack([np.hypot((q[:, 0] - s[i, 0]) * 1.0, q[:, 1] - s[i, 1]) + np.abs(q[:, 2] - s[i, 2]) for i in range(n)], 1); o = np.argsort(d, 1)[:, :2]; k = o[:, 0]; d1, d2 = np.take_along_axis(d, o, 1).T; e = (d2 - d1) * .5; out = np.zeros((len(p), 3), np.float32)
        for i in range(n):
            w = k == i
            if w.any(): a, b = A(*cols[r.randint(len(cols))]), A(*cols[r.randint(len(cols))]); out[w] = small(r.randint(6), q[w] * size, a, a * .45 + b * .55)
        line = 1 - sm(.0016, .003, e); st = (1 - sm(.0012, .002, np.abs(e - .0062))) * (((q[:, 0] + q[:, 1] * 1.3) * 110 % 1) < .55); out = mix(out, out * .35, line); return mix(out, stitch, st)
    return f
def stripes(cols, w=.04, up=True, soft_=.0025, wob=0):
    def f(p, lum, c0): q, arm, a = lay(p); t = (q[:, 1] if up else q[:, 0]) + wob * np.sin(q[:, 0] * 50); i = np.floor(t / w); e = np.abs(t / w - np.round(t / w)) * w; o = A(*cols[0])[None] * 0 + np.array([cols[int(k) % len(cols)] for k in np.unique(i)], np.float32)[np.searchsorted(np.unique(i), i)]; return o * (.86 + .14 * sm(0, soft_, e))[:, None]
    return f
def check(a, b, c, w=.055):
    def f(p, lum, c0): q, *_ = lay(p); x, y = (q[:, 0] / w) % 1, (q[:, 1] / w) % 1; o = mix(np.repeat(A(*a)[None], len(p), 0), A(*b), .5 * (x < .42) + .5 * (y < .42)); return mix(o, A(*c), .75 * ((np.abs(x - .72) < .035) | (np.abs(y - .72) < .035)))
    return f
def drops(cols, n=150, seed=5, r0=.003, r1=.02, low=9.):
    def f(p, lum, c0):
        q, *_ = lay(p); r = np.random.RandomState(seed); out = c0.copy(); wob = .75 + .5 * vn(np.c_[q * 90, ][:, :3])
        for i in range(n):
            c = q[r.randint(len(q))]; rad = r0 + (r1 - r0) * r.rand() ** 4; run = r.rand() < .25; dx, dy = q[:, 0] - c[0], q[:, 1] - c[1]; dy = np.where(run & (dy < 0), dy * .22, dy) if run else dy; k = 1 - sm(rad * .85, rad, np.hypot(dx, dy) * wob + np.abs(q[:, 2] - c[2])); out = mix(out, A(*cols[r.randint(len(cols))]), k * .95)
        return out
    return f
def flowers(cols, n=70, seed=9, r0=.012, r1=.03, leaf=(.2, .33, .16), where=None):
    def f(p, lum, c0):
        q, *_ = lay(p); r = np.random.RandomState(seed); out = c0.copy(); pool = q[where(p)] if where else q
        for i in range(n if len(pool) else 0):
            c = pool[r.randint(len(pool))]; R = r0 + (r1 - r0) * r.rand(); dx, dy = q[:, 0] - c[0], q[:, 1] - c[1]; d = np.hypot(dx, dy) + np.abs(q[:, 2] - c[2]); w = d < R * 2.2
            if not w.any(): continue
            a = np.arctan2(dy[w], dx[w]) + r.rand() * 6; dd = d[w]; o = out[w]; o = mix(o, A(*leaf), (1 - sm(.0, .25, np.abs(np.sin(a * 1.5)) - .15)) * (1 - sm(R * 1.5, R * 1.7, dd))); pet = R * (.62 + .38 * np.abs(np.cos(a * 2.5))); col = A(*cols[r.randint(len(cols))]); o = mix(o, col * (.75 + .35 * (dd / R).clip(0, 1))[:, None], 1 - sm(pet * .92, pet, dd)); o = mix(o, A(.95, .72, .2), 1 - sm(R * .2, R * .26, dd)); out[w] = o
        return out
    return f
def yoke(cols, base=None, neck=0., step=.016, n=9, seed=2): # a knitted pattern round the neck and the cuffs
    def f(p, lum, c0):
        c = c0.copy() if base is None else np.repeat(A(*base)[None], len(p), 0); d = np.sqrt((p[:, 0] * .8) ** 2 + (p[:, 1] - .02) ** 2 * .7 + (p[:, 2] - NOW['neck'] - neck) ** 2 * 1.35) - .085; a = np.arctan2(p[:, 0], -p[:, 1]); r = np.random.RandomState(seed); arm = np.abs(p[:, 0])
        for t, per in ((d, a * 11), (arm.max() - arm, np.arctan2(p[:, 1], p[:, 2] - np.median(p[arm > arm.max() - .05][:, 2])) * 4)):
            m = n if t is d else 4
            for i in range(m): w = (t >= i * step) & (t < (i + 1) * step); g = (t[w] / step - i); k = r.randint(4); x = (per[w] * (1 + i * .22)) % 1; hit = [np.abs(x - .5) * 2 < g, np.abs(x - .5) + np.abs(g - .5) < .42, (x < .5) ^ (g < .5), np.ones(len(x), bool)][k]; c[w] = np.where(hit[:, None], A(*cols[r.randint(len(cols))]), A(*cols[(i + 1) % len(cols)]))
        return c
    return f
def chart(p, lum, c0): # old sea charts sewn into cloth
    q, arm, a = lay(p); s = np.c_[q[:, 0] * 7, q[:, 1] * 7, q[:, 2]]; n = fbm(s + 3.1, 5); paper = A(.86, .77, .58) * (.9 + .16 * fbm(s * 6))[:, None]; sea = mix(paper, A(.45, .62, .64), .55 * sm(.52, .5, n)); o = sea; land = sm(.515, .525, n); o = mix(o, A(.80, .66, .40), land * .8); lev = np.abs(((n - .52) * 26) % 1 - .5); o = mix(o, A(.42, .25, .12), (1 - sm(.03, .09, .5 - lev)) * land * .7); o = mix(o, A(.13, .1, .09), 1 - sm(.0015, .005, np.abs(n - .52)))
    for i in range(16): t = i * np.pi / 16; e = np.abs((q[:, 0] - .02) * np.sin(t) + (q[:, 1] - 1.16) * np.cos(t)); o = mix(o, A(.62, .2, .12), (1 - sm(.0004, .0011, e)) * .5 * (1 - land))
    dx, dy = q[:, 0] - .055, q[:, 1] - 1.2; r = np.hypot(dx, dy); an = np.arctan2(dx, dy); star = .034 * (.32 + .68 * np.abs(np.cos(an * 2)) ** 7); o = mix(o, A(.62, .12, .08), 1 - sm(star - .001, star, r)); o = mix(o, A(.15, .1, .08), 1 - sm(.0007, .0016, np.abs(r - .037))); fold = np.minimum(np.abs((q[:, 0] + .4) % .105 - .052), np.abs(q[:, 1] % .13 - .065)); return o * (.78 + .22 * sm(0, .003, fold))[:, None]
def stamps(p, lum, c0):
    q, *_ = lay(p); w, hh = .05, .06; r = np.floor(q[:, 1] / hh); x = q[:, 0] / w + .5 * (r % 2); i = np.floor(x); f, g = (x - i) * w, (q[:, 1] / hh - r) * hh; key = np.stack([i, r, q[:, 2]], 1); a, b, c = h3(key + 11), h3(key + 27), h3(key + 53); on = a > .22; tilt = (b - .5) * .2; fx, gy = f - w / 2, g - hh / 2; fx, gy = fx + gy * tilt, gy - fx * tilt; per = .0012 * np.sign(np.sin((fx + gy) * 1900)); box = np.maximum(np.abs(fx) - .0195, np.abs(gy) - .0245) + per; o = c0.copy(); o = mix(o, A(.93, .89, .8), (box < 0) & on); inner = np.maximum(np.abs(fx) - .0155, np.abs(gy) - .0205); P = np.array([(.72, .16, .12), (.12, .32, .5), (.85, .58, .14), (.16, .42, .28), (.5, .2, .42), (.88, .42, .2), (.2, .5, .55)], np.float32); col = P[(c * 6.99).astype(int)]; mot = np.where(b < .33, np.hypot(fx, gy) - .009, np.where(b < .66, np.abs(fx) * 1.4 + gy - .006, np.abs(np.hypot(fx, gy) - .009) - .002)); col = mix(col, A(.96, .9, .75), mot < 0); return mix(o, col, (inner < 0) & on)
def tally(p, lum, c0): # five bars, over and over
    q, arm, a = lay(p); x = (q[:, 0] + 1) / .074; y = q[:, 1] / .07; i, j = np.floor(x), np.floor(y); f, g = x - i, y - j; r = h3(np.stack([i, j, q[:, 2]], 1)); w = np.zeros(len(p))
    for k in range(4): w = np.maximum(w, (1 - sm(.018, .035, np.abs(f - .2 - k * .17 + (g - .5) * .06 * (r - .5)))) * (np.abs(g - .5) < .33))
    w = np.maximum(w, (1 - sm(.02, .04, np.abs((g - .5) - (f - .46) * .75))) * (np.abs(f - .46) < .4) * (r > .2)); return mix(c0, A(.10, .07, .09), w * .95 * (r < .93))
def bib(text, col=(.93, .9, .82), ink=(.6, .1, .08), z=1.2, w=.27, h=.25):
    im = Image.new('L', (270, 250), 0); d = ImageDraw.Draw(im)
    try:
        from PIL import ImageFont; d.text((135, 120), text, 255, font=ImageFont.load_default(size=190), anchor='mm')
    except Exception: d.text((60, 60), text, 255)
    T = np.asarray(im, np.float32) / 255
    def f(p, lum, c0):
        x, zz = p[:, 0], p[:, 2] - z; front = np.where(p[:, 1] < .02, 1, -1); on = (np.abs(x) < w / 2) & (np.abs(zz) < h / 2); o = c0.copy(); u = np.clip(((x * front) / w + .5) * 270, 0, 269).astype(int); v = np.clip((.5 - zz / h) * 250, 0, 249).astype(int); c = mix(np.repeat(A(*col)[None], len(p), 0), A(*ink), T[v, u]); e = np.minimum(w / 2 - np.abs(x), h / 2 - np.abs(zz)); c = mix(c, A(*ink), (e > .008) & (e < .013)); return np.where(on[:, None], c, o)
    return f
def both(*fs):
    def f(p, lum, c0):
        for g in fs: c0 = g(p, lum, c0)
        return c0
    return f
def plain(c): return lambda p, lum, c0: np.repeat(A(*c)[None], len(p), 0)
def hem(cols, z0, w=.02, wave=0): # bands along a bottom edge
    def f(p, lum, c0):
        t = (p[:, 2] - z0) / w + (wave * np.abs(((np.arctan2(p[:, 0], -p[:, 1]) * 7) % 1) - .5) if wave else 0); o = c0.copy()
        for i, c in enumerate(cols): o = np.where(((t >= i) & (t < i + 1))[:, None], A(*c), o)
        return o
    return f
def curls(p): # how near is each dot to the middle of its curl of wool
    i = np.floor(p); best = np.full(len(p), 9.); sec = np.full(len(p), 9.)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            for c in (-1, 0, 1): k = i + np.array([a, b, c]); d = np.sqrt((((k + .5 + .8 * (np.stack([h3(k), h3(k + 31), h3(k + 67)], -1) - .5)) - p) ** 2).sum(-1)); sec = np.minimum(sec, np.maximum(best, d)); best = np.minimum(best, d)
    return best, sec
def fleece(c, d, s=48, deep=.5): # curls of wool
    def f(p, lum, c0): a, b = curls(p * s); p1 = p + .010 * np.stack([vn(p * 60), vn(p * 60 + 9), vn(p * 60 + 21)], 1); a, b = curls(p1 * s); k = sm(-.05, .50, b - a); w = .5 + .5 * np.sin(a * 17 + 5 * vn(p * s * .6)); return mix(np.repeat(A(*d)[None], len(p), 0), A(*c), k * (.62 + .38 * w)) * (.84 + .26 * fbm(p * 11))[:, None]
    return f
def pelt(c, d, tip, s=130): # long hair lying downwards, in tufts
    def f(p, lum, c0): q, *_ = lay(p); u = q[:, 0] + .0022 * np.sin(q[:, 1] * 90 + 9 * vn(p * 24)); n = .5 * vn(np.c_[u * 430, q[:, 1] * 26, q[:, 2]]) + .5 * vn(np.c_[u * 900, q[:, 1] * 42, q[:, 2] + 5]); m = fbm(p * 9, 3); t = (q[:, 1] * 19 + 1.6 * vn(np.c_[u * 60, q[:, 1] * 3, q[:, 2]])) % 1; o = mix(np.repeat(A(*c)[None], len(p), 0), A(*d), sm(.38, .60, m)); return mix(o * (.40 + .85 * n)[:, None] * (.62 + .5 * t)[:, None], A(*tip), .5 * sm(.60, .80, n) * (1 - t))
    return f
# ---------- painting: where is each dot of the picture on the body
def places(co, tris, uv, x, y, size, N):
    pos = np.zeros((size, size, 3), np.float32); hit = np.zeros((size, size), bool); T = uv * N - np.array([x, y])
    for k in range(len(tris)):
        a, b, c = T[k]; x0, x1 = int(max(0, np.floor(min(a[0], b[0], c[0]) - 1.5))), int(min(size, np.ceil(max(a[0], b[0], c[0]) + 1.5))); y0, y1 = int(max(0, np.floor(min(a[1], b[1], c[1]) - 1.5))), int(min(size, np.ceil(max(a[1], b[1], c[1]) + 1.5)))
        if x1 <= x0 or y1 <= y0: continue
        gx, gy = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); D = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(D) < 1e-6: continue
        w1 = ((gx - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (gy - a[1])) / D; w2 = ((b[0] - a[0]) * (gy - a[1]) - (gx - a[0]) * (b[1] - a[1])) / D; e = 1.6 / max(1.6, np.sqrt(abs(D))); ok = (w1 > -e) & (w2 > -e) & (w1 + w2 < 1 + e); inn = (w1 >= 0) & (w2 >= 0) & (w1 + w2 <= 1); ok &= inn | ~hit[y0:y1, x0:x1]
        P = co[tris[k][0]] + w1[..., None] * (co[tris[k][1]] - co[tris[k][0]]) + w2[..., None] * (co[tris[k][2]] - co[tris[k][0]]); s = pos[y0:y1, x0:x1]; s[ok] = P[ok]; hit[y0:y1, x0:x1] |= ok
    return pos, hit

def crooked(z0, amp, turn=1.4, dent=.0): # bends a tall hat so it leans one way, then the other
    def f(v): t = np.clip(v[:, 2] - z0, 0, 1); k = t / max(1e-6, t.max()); v = v.copy(); v[:, 0] += amp * np.sin(k * np.pi * turn) * k ** .6; v[:, 1] += amp * .6 * np.sin(k * np.pi * 1.1 + .8) * k; v[:, 2] -= dent * k * (1 + np.sin(np.arctan2(v[:, 0], v[:, 1]) * 2 + 1)); return v
    return f
def droop(side=.02, back=.0, wob=.01, seed=0, r0=.115): # a brim that hangs and waves
    def f(v): r = np.hypot(v[:, 0], v[:, 1]); a = np.arctan2(v[:, 0], -v[:, 1]); k = np.clip((r - r0) / .1, 0, 2) * (v[:, 2] < .035); v = v.copy(); v[:, 2] += k * (-side * np.abs(np.sin(a)) - back * np.clip(-np.cos(a), 0, 1) + wob * np.sin(a * 3 + seed) + wob * .6 * np.sin(a * 5 + seed * 2)); return v
    return f
def pinned(at=1.35, up=.12, wide=.75, r0=.105): # a big brim with one side fastened up against the crown
    def f(v): r = np.hypot(v[:, 0], v[:, 1]); a = np.arctan2(v[:, 0], -v[:, 1]); k = np.clip((r - r0) / .12, 0, 1.3) * (v[:, 2] < .012); d = np.arctan2(np.sin(a - at), np.cos(a - at)); g = np.exp(-(d / wide) ** 2); q = 1 - .52 * k * g; v = v.copy(); v[:, 0] *= q; v[:, 1] *= q; v[:, 2] += k * (up * g - .030 * (1 - g) * np.abs(np.sin(a)) + .012 * np.sin(a * 3 + 1)); return v
    return f
def band(cols, z, h, r=.122): # a ribbon round the hat; z is above the eyes
    def f(p, lum, c0): c = c0.copy(); t = (p[:, 2] - z) / h; w = (t > 0) & (t < 1) & (np.hypot(p[:, 0], p[:, 1] + .02) < r); i = np.clip((t * len(cols)).astype(int), 0, len(cols) - 1); c[w] = np.array(cols, np.float32)[i[w]]; return c
    return f
def spots(col, n=26, seed=1, r0=.008, r1=.022): # the white spots of a toadstool
    def f(p, lum, c0):
        r = np.random.RandomState(seed); c = c0.copy()
        for i in range(n): q = p[r.randint(len(p))]; R = r0 + (r1 - r0) * r.rand(); d = np.sqrt(((p - q) ** 2).sum(1)) * (.8 + .4 * vn(p * 120)); c = mix(c, A(*col), 1 - sm(R * .85, R, d))
        return c
    return f

def glove(left, right, bare=.068, long=.150): # gloves, painted on the hands. bare: how much of the fingers sticks out
    def f(p, lum, c0, E): x = np.abs(p[:, 0]); t = x.max() - x; w = (t < long) & (t > bare); q = np.where((p[:, 0] > 0)[:, None], A(*left), A(*right)) * (.72 + .30 * (np.sin(p[:, 2] * 1500) * np.sin(t * 1500) > -.2))[:, None]; q = np.where(((t < bare + .010) | (t > long - .012))[:, None], q * .6, q); return np.where(w[:, None], q, c0)
    return f
