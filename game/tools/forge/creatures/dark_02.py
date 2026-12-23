"""DARK 2. RUBISTRELLE, the Count of the Quiet Table.
Power: the candle hall in its open wings, lit by the ruby heart; a dozen small bats made of living shadow stream out of it and grow as they come, House Guests.
One idea: nobody in Hollowdeep goes to sleep hungry. When the count opens the cloak there is no lining in it but a room: a deep red hall, far larger than the bat, with one table that never ends, a chair for everybody, and a candle for every guest.
Impossible body: the wings are the two halves of a doorway; the coat has no legs under it, it runs out into red-violet smoke.
In the breast: a real ruby heart, cut like a stone, that hangs in its own small niche and lights the fur around it.
What cannot be: some of the candles have left the picture and stand in the air before the host, to show the way to the chair.
Outline: two huge listening ears over a torn collar, and a cloak that sweeps out wide and ends in long pointed bays of ragged silk.
Outside of the cloak: about eleven thousand small stitched lights in rows, one for every favour that was written down.
The world answers: the hall is a real room. Golden candlelight falls out of it onto the floor in the shape of an open door, with the long-eared shadow of the host in the middle.
Habitat: vampire bats live in caves, fly in the dark and share their food with those who found none.
Colour: 50 black plum, 30 wine red, 15 candle rose, 5 ruby light."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
import struct, json, hero
GLOW = '#c03050'
X = hexc
def clean_unwrap(v, f, n, size, _lib=kit.unwrap):
    """The library atlas, plus an honest overlap check by position: a triangle whose own middle texel was painted from more than 2 cm away gets its own clean spot."""
    m, i, uv = _lib(v, f, n, size)
    if os.environ.get('DRAFT'): return m, i, uv
    P = v[m]; O, _ = kit.raster(uv[i].reshape(-1, 2), np.arange(len(i) * 3).reshape(-1, 3), P[i].reshape(-1, 3).astype(np.float32), size)
    c = np.clip((uv[i].mean(1) * size).astype(int), 0, size - 1); far = np.linalg.norm(O[c[:, 1], c[:, 0]] - P[i].mean(1), axis=1); ar = np.linalg.norm(np.cross(P[i[:, 1]] - P[i[:, 0]], P[i[:, 2]] - P[i[:, 0]]), axis=1) / 2; bad = (far > .02) & (ar > 1e-7)
    k = int(bad.sum()); print('overlap', k, 'tris', round(ar[bad].sum() / ar.sum() * 100, 4), '%, moved to clean texels'); CE, ST = 11, 77  # cell and strip in texels
    if not k or k > (ST // CE) * (size // CE): return m, i, uv
    uv = uv * (1 - ST / size); T = P[i[bad]]; X_ = unit3(T[:, 1] - T[:, 0]); Y = unit3(np.cross(np.cross(X_, T[:, 2] - T[:, 0]), X_)); q = np.stack([np.stack([((T[:, j] - T[:, 0]) * A).sum(1) for A in (X_, Y)], 1) for j in range(3)], 1)
    q -= q.min(1, keepdims=True); e1, e2 = uv[i[:, 1]] - uv[i[:, 0]], uv[i[:, 2]] - uv[i[:, 0]]; den = np.sqrt((np.abs(e1[:, 0] * e2[:, 1] - e2[:, 0] * e1[:, 1]).sum() / 2) / ar.sum()) * size; q *= np.minimum(den, (CE - 5) / np.maximum(q.max((1, 2)), 1e-9))[:, None, None]
    o = np.stack([np.arange(k) % (size // CE) * CE + 2.5, size - ST + np.arange(k) // (size // CE) * CE + 2.5], 1); nu = ((q + o[:, None]) / size).reshape(-1, 2).astype(uv.dtype)
    i = i.copy(); mb = m[i[bad]].reshape(-1); i[bad] = (len(m) + np.arange(k * 3)).reshape(-1, 3).astype(i.dtype); return np.r_[m, mb], i, np.r_[uv, nu]
kit.unwrap = clean_unwrap
HW, HH, HS, VPY = 1.52, 1.80, 600, 1.14  # the painted piece of the hall: width, height (metres on the open wing), pixels per metre, height of the vanishing point
def hall():
    """The red hall seen through the open cloak, one point perspective, right half (the left is its mirror). A long table runs away from the host to a warm light; candles stand on it in rows, one for every guest."""
    w, h = int(HW * HS), int(HH * HS); y, x = np.mgrid[0:h, 0:w]; px, py = (x + .5) / HS, (y + .5) / HS - VPY; WD, CE, FL, TW, TT = 1.75, 1.75, -1.15, .66, -.50
    zw = WD / np.maximum(px, 1e-4); zc = np.where(py > 0, CE / np.maximum(py, 1e-4), 1e9); zf = np.where(py < 0, FL / np.minimum(py, -1e-4), 1e9); zt = np.where(py < 0, TT / np.minimum(py, -1e-4), 1e9); ta = (px * zt < TW); z = np.minimum(np.minimum(zw, zc), zf); kind = np.where(ta, 3, np.where(z == zw, 0, np.where(z == zc, 1, 2))); z = np.where(ta, zt, z); X_, Y_ = px * z, py * z
    far = X('#ff7468'); fog = 1 - np.exp(-(np.maximum(z - 1.6, 0) / 11.) ** 1.25); c = np.zeros((h, w, 3)); e = np.zeros((h, w, 3)); n1 = noise3(np.stack([X_ * 1.2, Y_ * 1.2, z * 1.2], -1).reshape(-1, 3), 1.6, 3).reshape(h, w)
    # walls: tall pointed niches between slim pillars
    P = 1.30; k = (z / P) % 1; q = np.abs(k - .5) * 2; yy = (Y_ - FL) / (CE - FL); arch = np.where(yy < .52, q < .70, (q / .70) ** 1.6 + (np.maximum(yy - .52, 0) / .30) ** 1.25 < 1) & (yy > .10); rim_ = np.where(yy < .52, np.abs(q - .74) < .05, np.abs(((np.maximum(q, 1e-3) / .74) ** 1.6 + (np.maximum(yy - .52, 0) / .33) ** 1.25) ** .7 - 1) < .06) & (yy > .10); pil = smooth(.86, .93, q); wc = mix(np.broadcast_to(X('#6a0a22'), c.shape), X('#a01a38'), yy * .6 + .5 * (n1 - .5)); wc = mix(wc, X('#2e0414'), arch * (.80 - .35 * yy)); wc = mix(wc, X('#d0566a'), rim_ * .65); wc = mix(wc, X('#a83048'), pil * .75); wc = mix(wc, X('#e0808a'), smooth(.985, 1., q) * .5); wc = wc * (.72 + .5 * smooth(.0, .5, yy))[..., None]
    # vault: ribs that meet over the table
    rib = np.maximum(smooth(.86, .95, q), smooth(.10, .0, np.abs(np.abs(((z / P + .5) % 1) - .5) * 2 - X_ / WD))); cc = mix(np.broadcast_to(X('#3a0714'), c.shape), X('#a83a50'), rib * .8); cc = cc * (.7 + .6 * n1)[..., None]
    # floor: polished dark tiles with the candle light in them
    ch = ((np.floor(X_ / .32) + np.floor(z / .32)) % 2); fc = mix(np.broadcast_to(X('#22040e'), c.shape), X('#4a0a1c'), ch * .8); fc = mix(fc, X('#c04a50'), smooth(1.0, .62, X_) * .35)
    # the cloth on the table
    fold = .5 + .5 * np.sin(X_ * 40 + 3 * n1); tc = mix(np.broadcast_to(X('#9c2440'), c.shape), X('#e88a86'), smooth(.55, .05, X_) * .8); run = smooth(.17, .155, X_); tc = mix(tc, X('#7a0f28'), run * .85); tc = mix(tc, X('#e6a86a'), smooth(.012, .004, np.abs(X_ - .165)) * .9); tc = mix(tc, X('#5a0c20'), smooth(TW - .05, TW, X_) * .7)
    pz = (z / .56) % 1 - .5; pr = np.hypot((X_ - .43), pz * .56); tc = mix(tc, X('#ffe3d2'), smooth(.150, .143, pr) * .85); tc = mix(tc, X('#c98a86'), smooth(.012, .003, np.abs(pr - .100)) * .8)
    c = np.where((kind == 0)[..., None], wc, np.where((kind == 1)[..., None], cc, np.where((kind == 2)[..., None], fc, tc))); lit = np.exp(-((np.abs(Y_ - TT) / 1.3) ** 2)) * .5 + .62; c = c * lit[..., None]; fc_ = ramp(['#a01c3a', '#f0525a', '#ffb088'], fog.ravel()).reshape(h, w, 3); c = mix(c, fc_, fog * .92); e = fc_ * (fog ** 1.6 * .42)[..., None]
    halo = np.exp(-(np.hypot(px, py * .9) / .20) ** 1.3); c = mix(c, X('#ffe2c4'), halo * .75); e = e + X('#ffc79a') * (halo * .55)[..., None]
    def box(x0, x1, y0, y1): a, b_, c_, d = [int(np.floor(q * HS)) for q in (x0, x1, y0 + VPY, y1 + VPY)]; a, c_ = max(a, 0), max(c_, 0); b_, d = min(b_ + 2, w), min(d + 2, h); return (slice(c_, d), slice(a, b_)) if a < b_ and c_ < d else None
    def put(s_, col, a, glow=0.): c[s_] = mix(c[s_], col, a); e[s_] = e[s_] * (1 - a)[..., None] + np.asarray(col) * (a * glow)[..., None]
    def flame(xx, y0, s, z_):  # a drop of light with a soft glow
        f_ = np.exp(-z_ / 16.); b_ = box(xx - s * 5, xx + s * 5, y0 - s * 4, y0 + s * 6)
        if b_ is None: return
        u, v = (px[b_] - xx) / s, (py[b_] - y0) / s; g = np.exp(-(np.hypot(u, v - .8) / 1.9) ** 1.3); c[b_] = c[b_] + X('#ff7a3c') * (g * .34 * f_)[..., None]; e[b_] = e[b_] + X('#ff6a34') * (g * .22 * f_)[..., None]
        wd = np.interp(v, [-.1, .0, .5, 1.1, 2.1, 2.3], [0, .30, .52, .40, .04, 0]); a = smooth(1.15, .75, np.abs(u) / np.maximum(wd, 1e-3)) * (wd > .01); put(b_, X('#ffd98a'), a, .9); a2 = smooth(1.1, .6, np.abs(u) / np.maximum(wd * .55, 1e-3)) * (v < 1.3) * (wd > .01); put(b_, X('#fff8e0'), a2, 1.)
    def candle(X0, Y0, z_, hh, r=.016, hold=True):
        s = 1 / z_; xx, y0 = X0 * s, Y0 * s; b_ = box(xx - r * 4 * s, xx + r * 4 * s, y0, y0 + hh * s)
        if b_ is not None:
            u, v = (px[b_] - xx) / (r * s), (py[b_] - y0) / (hh * s); f_ = np.exp(-z_ / 12.); cw = mix(np.broadcast_to(X('#ffb0a0'), u.shape + (3,)), X('#fff0dc'), smooth(.4, 1., v) * .9); cw = cw * (1 - .35 * smooth(-.2, 1., u))[..., None]; put(b_, mix(np.broadcast_to(far, cw.shape), cw, np.full(u.shape, f_)), smooth(1.15, .85, np.abs(u)) * (v > 0) * (v < 1), .10)
            if hold: hd = np.where(v < .10, 3.0 - 14 * v, np.where(v < .34, .9 + 1.6 * np.exp(-((v - .22) / .05) ** 2), np.where(v < .40, 2.0, 0))); put(b_, mix(X('#e0a050'), far, 1 - f_), smooth(1.1, .9, np.abs(u) / np.maximum(hd, 1e-3)) * (hd > 0) * (v > 0), .06)
        flame(xx, y0 + hh * s, .034 * s, z_)
    def guest(z_, i):  # a high chair, and over its back the ears of somebody who came home hungry
        s = 1 / z_; xx = .98 * s; f_ = np.exp(-(z_ - .8) / 9.); b_ = box((.98 - .30) * s, (.98 + .30) * s, FL * s, .22 * s)
        if b_ is None: return
        u, Yv = (px[b_] - xx) / s, py[b_] / s; vis = kind[b_] != 3; au = np.clip(1 - np.abs(u) / .165, 0, 1) ** .7; back = (np.abs(u) < .165) & (Yv < -.20 + .14 * au); ed = (np.abs(u) > .140) | (Yv > -.232 + .14 * au); knob = np.hypot(u, Yv + .045) < .022
        cx = .03 * np.sin(i * 2.1); hd = ((u - cx) / .105) ** 2 + ((Yv + .115) / .095) ** 2 < 1; er = np.zeros_like(hd); inr = np.zeros_like(hd)
        for sg in (1, -1): bx, by = cx + sg * .070, -.085; tx, ty = cx + sg * (.115 + .02 * np.sin(i)), .150 + .03 * np.sin(i * 1.7); L_ = np.hypot(tx - bx, ty - by); a_ = ((u - bx) * (tx - bx) + (Yv - by) * (ty - by)) / L_ ** 2; d_ = np.abs((u - bx) * (ty - by) - (Yv - by) * (tx - bx)) / L_; sh_ = np.clip(np.sin(np.pi * np.clip(.18 + .82 * a_, 0, 1)), 0, 1) ** .8; er |= (a_ > -.1) & (a_ < 1) & (d_ < .046 * sh_); inr |= (a_ > .1) & (a_ < .9) & (d_ < .026 * sh_)
        g = (hd | er) & vis; fz = (1 - f_) * .8; put(b_, mix(X('#240a1c'), far, fz), g * 1., 0); put(b_, mix(X('#8a2a48'), far, fz), (inr & vis) * .8, 0); rl = np.clip(((u - cx) / .105) ** 2 + ((Yv + .115) / .095) ** 2, 0, 9); put(b_, mix(X('#d0566a'), far, fz), (hd & vis & (rl > .72) & (u < cx + .03)) * .55, 0)
        shade_ = .8 + .5 * smooth(-.165, .165, -u); put(b_, mix(np.broadcast_to(X('#4a0a20'), u.shape + (3,)) * shade_[..., None], np.broadcast_to(far, u.shape + (3,)), np.full(u.shape, fz)), (back & vis) * 1., 0); put(b_, mix(X('#c9564f'), far, fz), ((back & ed) | knob) * vis * .85, 0); dm = np.abs(u) / .055 + np.abs(Yv + .36) / .10; put(b_, mix(X('#a02a44'), far, fz), smooth(1.05, .95, dm) * vis * .7, 0)
    def lamp(z_, X0=.95):  # hanging crowns of candles
        s = 1 / z_; yb = .78
        b_ = box((X0 - .02) * s, (X0 + .02) * s, yb * s, CE * s)
        if b_ is not None: put(b_, mix(X('#8a4a3a'), far, 1 - np.exp(-z_ / 9)), smooth(.008, .004, np.abs(px[b_] / s - X0)), 0)
        b_ = box((X0 - .34) * s, (X0 + .34) * s, (yb - .12) * s, (yb + .1) * s)
        if b_ is not None: u, v = px[b_] / s - X0, py[b_] / s - yb; d = np.abs(np.hypot(u / .27, v / .075) - 1); put(b_, mix(X('#e0a050'), far, 1 - np.exp(-z_ / 9)), smooth(.16, .08, d), .08)
        for i in range(9): a = 6.283 * i / 9 + .2; candle(X0 + .27 * np.cos(a), yb + .075 * np.sin(a), z_ + 0, .10, .013, False)
    def disc(x0, y0, r, col, hi, gl=.05):  # a round fruit with a soft light on its upper inner side
        b_ = box(x0 - r * 1.1, x0 + r * 1.1, y0 - r * 1.1, y0 + r * 1.1)
        if b_ is None: return
        u, v = (px[b_] - x0) / r, (py[b_] - y0) / r; d = np.hypot(u, v); put(b_, mix(np.broadcast_to(X(col), u.shape + (3,)) * (1.1 - .55 * d ** 2)[..., None], X(hi), np.exp(-(np.hypot(u + .35, v - .40) / .42) ** 2) * .8), smooth(1.03, .96, d), gl)
    def bowl(z_, X0):  # blood oranges, one of them cut open
        s = 1 / z_; x0, y0 = X0 * s, TT * s; r = .135 * s
        for dx, dy, q in ((-.52, .98, .40), (.50, 1.0, .41), (.02, 1.30, .43), (-.20, .92, .40)): disc(x0 + dx * r, y0 + dy * r, q * r, '#e0501e', '#ffc07a')
        cx, cy, q = x0 + .36 * r, y0 + 1.12 * r, .44 * r; b_ = box(cx - q * 1.1, cx + q * 1.1, cy - q * 1.1, cy + q * 1.1); u, v = (px[b_] - cx) / q, (py[b_] - cy) / q; d = np.hypot(u, v); an = np.abs((np.arctan2(v, u) / 6.2832 * 9) % 1 - .5) * 2; put(b_, X('#e8642a'), smooth(1.03, .97, d), .05); put(b_, X('#ffd9b0'), smooth(.93, .88, d), .10); put(b_, mix(np.broadcast_to(X('#8a0820'), u.shape + (3,)), X('#e02a40'), smooth(.9, .2, d)), smooth(.82, .78, d) * smooth(.95, .86, an) * smooth(.08, .14, d), .15)
        b_ = box(x0 - r * 1.15, x0 + r * 1.15, y0 - r * .1, y0 + r); u, v = (px[b_] - x0) / r, (py[b_] - y0) / r; wd = np.where(v < .10, .46, np.where(v < .20, .22, np.sqrt(np.clip((v - .16) / .66, 0, 1)) ** .8)); a = smooth(1.02, .97, np.abs(u) / np.maximum(wd, 1e-3)) * (v > .0) * (v < .82 + .05 * u * 0); cb = mix(np.broadcast_to(X('#5a1420'), u.shape + (3,)), X('#e0a050'), np.exp(-((u + .45) / .22) ** 2) * .8 + smooth(.72, .78, v) * .9); put(b_, cb, a, .05)
    def glass(z_, X0):
        s = 1 / z_; x0, y0 = X0 * s, TT * s; q = .19 * s; b_ = box(x0 - q * .45, x0 + q * .45, y0, y0 + q * 1.05); u, v = (px[b_] - x0) / q, (py[b_] - y0) / q; wd = np.where(v < .05, .26, np.where(v < .45, .022, .27 * np.sin(np.clip((v - .43) / .78, 0, 1) * np.pi) ** .55)); a = smooth(1.03, .95, np.abs(u) / np.maximum(wd, 1e-3)) * (v < 1.); put(b_, X('#ffc9b4'), a * .38, .1); put(b_, mix(np.broadcast_to(X('#7a0418'), u.shape + (3,)), X('#ff3a4a'), smooth(.1, -.2, u)), a * (v > .47) * (v < .80) * smooth(1., .9, np.abs(u) / np.maximum(wd * .9, 1e-3)), .2); put(b_, X('#fff0e0'), a * np.exp(-((u + .15) / .025) ** 2) * (v > .5) * .8, .2)
    zs = [('b', .575, .43), ('b', 1.72, .40), ('b', 3.4, .40), ('w', .72, .285), ('w', 1.25, .30), ('w', 1.9, .30), ('w', 2.5, .30)] + [('g', .98 + .56 * i, i) for i in range(34)] + [('c', .82 + .28 * i, i) for i in range(80)] + [('l', 1.55 + 1.30 * i, i) for i in range(12)] + [('s', 1.30 * (i + 1), i) for i in range(14)]
    for t, z_, i in sorted(zs, key=lambda q: -q[1]):
        if t == 'g': guest(z_, i)
        elif t == 'l': lamp(z_)
        elif t == 'b': bowl(z_, i)
        elif t == 'w': glass(z_, i)
        elif t == 's': candle(WD - .10, .10, z_, .16, .018, False)
        else: candle((.10, .245, .60, .245)[i % 4], TT, z_, (.34, .22, .27, .30)[i % 4])
    v = smooth(.25, 1.15, np.hypot(px, py)); c = c * (1 - .55 * v)[..., None]; return c.clip(0, 1), e.clip(0, 1)
HALL, HGLOW = hall()
# ============================================================ wing silk: my own membrane with two faces, folds and a torn hem
class Bat(Beast):
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e
    silks = []
    def silk(s, curves, bones, out, cols=28, rows=14, seed=3, sag=.05, plain=(), skip=(), bay=None):
        """curves: ribs from the arm to the hem. out: for every panel the direction the outside looks. The hem between two ribs is torn into pointed tatters."""
        C = [catmull(np.array(q, float), 60) for q in curves]; r = np.random.default_rng(seed); V_, U_, T_, H_, W_, F_ = [], [], [], [], [], []; base = 0; tt = np.linspace(0, 1, 60); t = np.linspace(0, 1, rows) ** .85
        at_ = lambda c, q: np.stack([np.interp(q, tt, c[:, a]) for a in range(3)], -1)
        for i in range(len(C) - 1):
            if i in skip: continue
            k = np.linspace(0, 1, cols + 1); e = np.ones(cols + 1); cut = [0]
            while cut[-1] < cols: cut.append(cut[-1] + int(r.integers(4, 7)))
            cut = np.round(np.array(cut) * cols / cut[-1]).astype(int); tip = 1 - (.10 if bay is None else bay[i]) * np.sin(np.pi * k[cut]) ** .8 + r.uniform(-.035, .045, len(cut)) * (np.arange(len(cut)) % len(cut) > 0); tip[0] = tip[-1] = 1.
            for u0, u1, y0, y1 in zip(cut[:-1], cut[1:], tip[:-1], tip[1:]):  # an arch between two points; its top sits off the middle, some tear deep
                dp = r.uniform(.055, .10) if r.random() > .34 else r.uniform(.11, .16); c0 = r.uniform(.35, .65)
                for j in range(u0, u1 + 1): x = (j - u0) / max(1, u1 - u0); x = x / c0 * .5 if x < c0 else .5 + (x - c0) / (1 - c0) * .5; e[j] = lerp(y0, y1, x) - dp * (1 - abs(2 * x - 1) ** 2.4)
            if i in plain: e[:] = 1.
            wd = np.linalg.norm(C[i] - C[i + 1], axis=1); o = unit(V(*out[i])); fold = r.uniform(0, 6.28)
            for a in range(cols + 1):
                q = t * e[a]; A0, B0 = at_(C[i], q), at_(C[i + 1], q); p = A0 + (B0 - A0) * k[a]; w0 = np.interp(q, tt, wd); sn = np.sin(np.pi * k[a]); p = p - o * (sag * w0 * sn * smooth(0, .5, q))[:, None] + o * (.016 * np.sin(k[a] * 12.6 + fold + q * 2.) * sn ** .5 * smooth(.25, 1., q) * np.minimum(1, w0 / .25))[:, None]
                V_.append(p); U_.append(np.full(rows, i + k[a])); T_.append(q); H_.append(t * (.93 if i in plain else 1)); m = np.zeros((rows, len(s.b.names) if hasattr(s.b, 'names') else 99), np.float32); W_.append((bones[i], bones[i + 1], k[a]))
            for a in range(cols):
                for g in range(rows - 1): z = base + a * rows + g; F_ += [[z, z + rows, z + 1], [z + rows, z + rows + 1, z + 1]]
            base += (cols + 1) * rows
        v = np.vstack(V_); v[:, 1] = np.maximum(v[:, 1], .012); f = np.array(F_); n = normals(v, f); n = n if np.mean((n * unit(V(*np.mean(out, 0)))).sum(1)) > 0 else -n; d = .0050 * (1 - .45 * np.concatenate(H_) ** 3)[:, None]
        s.silks.append(dict(v=v, n=n, d=d, f=f, u=np.concatenate(U_), t=np.concatenate(T_), h=np.concatenate(H_), w=W_, rows=rows, K=len(C) - 1)); s.sheets = s.silks
    def _sheets(s, paint, bn, bi, pair, S):
        S = S * 2 if S > 600 else S; VV, NN, UU, FF, WW, AT, base = [], [], [], [], [], [], 0
        for q in s.silks:
            for side in (1, -1):
                v = q['v'] + q['n'] * q['d'] * side; f = q['f']; fl = (np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]) * q['n'][f].mean(1)).sum() * side < 0; f = f[:, ::-1] if fl else f; w = np.zeros((len(v), len(bn)), np.float32)
                for c, (b0, b1, k) in enumerate(q['w']): z = slice(c * q['rows'], (c + 1) * q['rows']); tz = q['t'][z]; [w.__setitem__((z, bi[n_]), w[z, bi[n_]] + kk * PchipInterpolator(*np.array(prof_, float).T)(tz)) for b_, kk in ((b0, 1 - k), (b1, k)) for n_, prof_ in (b_ if isinstance(b_, list) else [(b_, ((0, 1), (1, 1)))])]
                uv = np.stack([.005 + q['u'] / q['K'] * .99, (0 if side > 0 else .5) + .01 + q['h'] * .48], 1); AT.append(np.c_[v, q['u'], q['t'], q['h'], np.full(len(v), side)]); VV.append(v); NN.append(q['n'] * side); UU.append(uv); FF.append(f + base); WW.append(w); base += len(v)
        v, n, uv, f, w, a = np.vstack(VV), np.vstack(NN), np.vstack(UU), np.vstack(FF), np.vstack(WW), np.vstack(AT); O, MK = kit.raster(uv, f.astype(np.int64), a.astype(np.float32), S); m = MK.astype(bool); q = O[m].astype(float); col, hm, ro, em = silk_paint(q[:, :3], q[:, 3], q[:, 4], q[:, 5], q[:, 6]); H_ = np.zeros((S, S)); H_[m] = hm
        def img(a_, lin=False): z = np.zeros((S, S, 3)); z[m] = a_; z = kit.bleed(z, MK); return Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
        L = v * V(-1, 1, 1); wl = np.zeros_like(w)
        for i, b_ in enumerate(bn): wl[:, pair(b_, 'L')] += w[:, i]
        nm = Image.fromarray(((kit.bleed(kit.height_normal(H_, O[..., :3], O[..., :3], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8)); return dict(name='membrane', v=np.vstack([v, L]), n=np.vstack([n, n * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[:, ::-1] + len(v)]), w=np.vstack([w, wl]), color=img(col), orm=img(np.stack([np.ones(len(ro)), ro, np.zeros(len(ro))], 1), True), normal=nm, emit=img(em), double=True)
def silk_paint(P, u, t, h, side):
    """Outside: black plum velvet, on it in even rows about eleven thousand tiny stitched lights, one for every favour. Inside: not a lining but a room."""
    from scipy.ndimage import map_coordinates
    n = len(P); k = u % 1; rib = np.minimum(k, 1 - k); out = side > 0; thread = noise3(np.stack([u * 34, t * 2.2, side], 1), 1., 2) - .5; cloud = noise3(np.stack([u * 2.4, t * 3., side * 3], 1), 1., 3) - .5
    edge = smooth(.965, .985, h); c1 = ramp(['#140b1a', '#1d1026', '#2c1236', '#471238', '#6a1638'], t); c1 = c1 * (1 + .55 * thread + .5 * cloud)[:, None] * (1 - .35 * smooth(.10, .0, rib))[:, None]; c1 = mix(c1, X('#5a2358'), .32 * smooth(.25, .5, rib) * smooth(.15, .6, t)); c1 = mix(c1, X('#a01c44'), edge * .85)
    cu, cv = (u * 36) % 1 - .5, (t * 31) % 1 - .5; bead = smooth(.24, .12, np.hypot(cu, cv * 1.15)) * smooth(.04, .12, t) * smooth(.95, .90, h) * (rib > .02); lv = .35 + .65 * noise3(np.stack([np.floor(u * 36) * .37, np.floor(t * 31) * .41, u * 0], 1), 1., 2); c1 = mix(c1, X('#ff6a6e'), bead * .85)
    y_, x_ = np.clip(P[:, 1] * HS - .5, 0, HALL.shape[0] - 1.01), np.clip(np.abs(P[:, 0]) * HS - .5, 0, HALL.shape[1] - 1.01); s_ = lambda A: np.stack([map_coordinates(A[..., i], [y_, x_], order=1) for i in range(3)], 1); c2, e2 = s_(HALL), s_(HGLOW); fr = smooth(.030, .012, rib) * smooth(.0, .06, t); c2 = mix(c2, X('#3a0616'), fr * .7) * (1 + .10 * thread)[:, None]; c2 = mix(c2, X('#d8506a'), edge * .8); e2 = e2 * (1 - fr * .7)[:, None] * (1 - edge)[:, None]
    c = np.where(out[:, None], c1, c2 * .86); em = np.where(out[:, None], X('#ff3a50') * (bead * lv * .55)[:, None], e2 * .85 + c2 * .16); hm = np.where(out, 1., .3) * .0009 * thread + .0016 * bead * out; return c, hm, np.where(out, .62, .80), em

_ep = hero.eye_paint
def eye_paint(x, y, shape, **k):
    """in each dark pupil stands one small candle flame"""
    c, e = _ep(x, y, shape, **{**k, 'spark': 0.}); ix, iy, ir = k['iris']; u, v = (x - ix) / ir, (y - iy) / ir; g = np.exp(-(np.hypot(u * 1.0, (v + .16) * .9) / .30) ** 2) * .42; w = np.interp(v, [-.44, -.38, -.27, -.13, .10, .16], [0, .055, .090, .066, .010, 0]); f = smooth(1.15, .75, np.abs(u) / np.maximum(w, 1e-3)) * (w > .004); f2 = smooth(1.1, .5, np.abs(u) / np.maximum(w * .5, 1e-3)) * (v < -.02) * (w > .004); sp = np.maximum(smooth(1.05, .85, np.hypot((u + .30) / .150, (v - .36) / .135)), .7 * smooth(1.1, .85, np.hypot((u - .34) / .06, (v + .38) / .055))); on = c[..., 3] > .5; q = c[..., :3]
    for col, a, gl in ((X('#d8783a'), g, .5), (X('#ffc070'), f, .8), (X('#fff6d8'), f2, 1.), (V(1, 1, 1), sp, .9)): q = mix(q, col, a * on); e = mix(e, col * gl, a * on)
    return np.dstack([q, c[..., 3]]), e
hero.eye_paint = eye_paint
K = Bat('dark_02'); b = K.b; K.alive = .08; K.shade = (.50, .38, .56)
# ============================================================ body: a small upright host. Chest and shoulders are a bat's, below the belt the coat becomes smoke
H = .74; K.H = H; K.S = .9; K.L = .3; hc = V(0, 1.515, .155); K.hc = hc; B = b.bone; OC = V(0, 1.085, .158)  # OC: the heart
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .88, -.03]); B('spine', 'hips', [0, .97, -.02]); B('chest', 'spine', [0, 1.06, .0]); B('neck', 'chest', [0, 1.26, .045]); B('head', 'neck', hc + V(0, -.10, -.10) * H); B('jaw', 'head', hc + V(0, -.08, .02) * H); B('orb', 'chest', OC)
TL = catmull([V(0, .90, -.03), V(0, .74, -.060), V(0, .56, -.11), V(0, .38, -.20), V(0, .22, -.34)], 40); B('tail0', 'hips', TL[8]); B('tail1', 'tail0', TL[18]); B('tail2', 'tail1', TL[28])
K.nk = [V(0, 1.22, .03), V(0, 1.34, .07)]; K.nb = K.nk[0]
b.ell('chest', [0, 1.110, .015], [.174, .160, .158], .08); b.ell('chest', [.068, 1.085, .100], [.088, .112, .066], .05, rot(-6, 12)); b.ell('chest', [.112, 1.195, -.012], [.080, .068, .098], .06)
b.cap('spine', [0, 1.05, .005], [0, .94, -.01], .152, .142, .10); b.ell('hips', [0, .885, -.025], [.142, .115, .132], .08); b.chain(['neck', 'neck'], [V(0, 1.21, .025), V(0, 1.31, .065), V(0, 1.41, .10)], [.128, .115, .112], .08)
for i in range(39): t = i / 38; b.cap('hips' if i < 8 else 'tail0' if i < 18 else 'tail1' if i < 28 else 'tail2', TL[i], TL[i + 1], lerp(.124, .012, t ** 1.0), lerp(.124, .012, ((i + 1) / 38) ** 1.0) if i < 38 else .012, .03)
# small feet, politely tucked up under the coat
h0, h1, h2, h3 = V(.080, .870, .020), V(.150, .785, .110), V(.112, .665, .070), V(.116, .630, .120); K.pair('ba', 'hips', h0); K.pair('bb', 'ba', h1); K.pair('bc', 'bb', h2)
b.cap('baR', h0, h1, .056, .036, .04); b.cap('bbR', h1, h2, .028, .015, .03); b.ell('bcR', h2, [.021, .024, .024], .02); b.cap('bcR', h2, h3, .019, .022, .02)
for i, a in enumerate(np.radians([-30, -14, 2, 17, 33])): d = V(np.sin(a + .15) , -.35, np.cos(a + .15)); d = unit(d); p = h3 + V(np.sin(a) * .026, -.006, .004); L_ = (.058, .070, .074, .070, .058)[i]; q = p + d * L_ * .55 + V(0, .008, 0); e = p + d * L_ + V(0, -.020, 0); b.cap('bcR', p, q, .0115, .0095, .010); b.cap('bcR', q, e, .0095, .0078, .006); K.claws.append(('bcR', e, unit(d + V(0, -1.4, -.2)), .62))
# the arms go up and out like the frame of a door
A, E, W = V(.150, 1.215, -.020), V(.390, 1.250, -.165), V(.620, 1.640, -.030); K.pair('wa', 'chest', A); K.pair('wb', 'wa', E); K.pair('wc', 'wb', W)
b.cap('waR', A, E, .050, .030, .06); b.ell('waR', lerp(A, E, .30), [.052, .100, .056], .05, align(E - A)); b.ell('wbR', E, [.030, .031, .031], .025); b.cap('wbR', E, W, .027, .019, .03); b.ell('wbR', lerp(E, W, .20), [.030, .120, .036], .035, align(W - E)); b.ell('wcR', W, [.028, .030, .028], .02)
t1, t2 = W + V(-.020, .055, .045), W + V(-.045, .105, .075); b.cap('wcR', W + V(0, .008, .006), t1, .021, .0150, .02); b.ell('wcR', t1, [.0175, .0175, .0175], .012); b.cap('wcR', t1, t2, .0140, .0100, .010); K.claws.append(('wcR', t2, unit(V(-.55, .55, .55)), 1.10))
# ============================================================ head: short, pretty, clear planes
c, e = K._c, K._e; h = K.h
e('head', (0, .038, -.045), (.178, .178, .195), .06); e('head', (0, .110, .062), (.124, .090, .105), .06); e('head', (.112, -.048, .055), (.072, .088, .108), .06); e('head', (0, -.040, .170), (.074, .066, .100), .055); e('head', (.030, -.060, .236), (.036, .036, .044), .022); e('head', (0, -.018, .266), (.031, .030, .028), .018)
e('head', (.104, .128, .104), (.064, .024, .044), .06, rot(0, 0, -24)); e('jaw', (0, -.112, .060), (.088, .050, .110), .05); e('jaw', (0, -.112, .190), (.040, .030, .058), .035)
b.cut('head', h(.112, .034, .215), V(.058, .052, .040) * H, .024 * H); b.cut('head', h(.0165, -.024, .290), V(.0085, .0115, .020) * H, .004 * H, rot(0, 20, 24)); b.cut('head', h(0, -.062, .285), V(.0030, .030, .030) * H, .006 * H)
b.cut('jaw', h(0, -.094, .190), V(.060, .0036, .100) * H, .006 * H, rot(-12)); K.my = lambda P: K.hc[1] - .094 * H - np.tan(np.radians(-12)) * (P[:, 2] - K.hc[2] - .190 * H)
EYES['host'] = [(-1.00, .02), (-.82, .46), (-.30, .82), (.34, .84), (.88, .40), (1.04, -.14), (.68, -.62), (-.02, -.78), (-.68, -.52)]
K.look('host', at=(.102, .012, .165), look=(.48, .04, .87), size=.104, top='#6e2e3c', low='#f2bd84', tilt=-1, slit=.60, tall=.66, iris=(.03, .0, .86), glow=.30, white='#1c1020', lid=.016, lash='#0c050c', pupil='#14040c')
h = K.h; K.freeze(); BODY = K.base; b.cut('chest', OC + V(0, .002, .020), V(.074, .092, .064), .012); b.cut('chest', OC + V(0, .085, .016), V(.024, .045, .045), .02); b.cut('chest', OC + V(0, -.075, .016), V(.024, .045, .045), .02); K.freeze()
# ============================================================ colours of the added parts
K.pal('claw', ['#2a1a24', '#7b6570', '#d9ccd0'], rough=.4); K.pal('fang', ['#d8c6c0', '#fff6ee'], rough=.3); K.pal('leafnose', ['#3c2438', '#62405a', '#86607a'], rim='#ab8aa0', rib='#4c2c46', rimw=.10); K.pal('shoe', ['#74506a', '#92708a'])
K.pal('rib', ['#2a1828', '#4a1430', '#8a2444', '#d0506a'], rough=.45); K.pal('earin', ['#2c0a18', '#7a2a44', '#b0586c', '#8a3450', '#471a30'], rings=11, rim='#24141f', rib='#4e162e', rimw=.07); K.pal('earout', ['#1a121d', '#21152a', '#2c1a36'], rim='#5c2040', rimw=.08)
rg = np.random.default_rng(7); K.pal('tails', ['#1d1124', '#4a1438', '#a02a5c'], rim='#e0608a', barbs=.5, rimw=.05, glow=(0, .18)); K.pal('coat', ['#140e18', '#221629', '#3a2540'], rim='#54365a', barbs=.5, rimw=.05); K.pal('breast', ['#1a111d', '#332036', '#5a3a58'], rim='#7a5074', barbs=.5, rimw=.05); K.pal('ruby', ['#4a0818', '#c01238', '#ff4a66'], glow=(.25, .80), rough=.4)
K.pal('colO', ['#0f0a13', '#1d1324', '#3a2440'], rim='#6a4468', rib='#171019', barbs=.45, rimw=.06); K.pal('colI', ['#2e0612', '#560c20', '#84203a'], rim='#c04a62', rib='#3a0818', barbs=.45, rimw=.05)
K.pal('wax', ['#ffd9c4', '#fff0dc', '#ffe0b8'], glow=(.10, .55), rough=.6); K.pal('flame', ['#ff8a3a', '#ffd98a', '#fff8e0'], glow=1., rough=.9); K.pal('gold', ['#8a4a2a', '#e0a050', '#ffd98a'], rough=.35)
# ============================================================ ears: thin cups with ridges that catch sound
K.pair('ear', 'head', h(.105, .130, -.030))
def bigear(pts, W_, phi, face, pal_in, pal_out, m=30, kx=15):
    C = catmull([h(*p) for p in pts], m); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, m); N = V(*face)[None] - T * (T @ V(*face))[:, None]; N = unit3(N); S_ = np.cross(T, N); S_ = S_ * np.sign(S_[m // 2, 0]); x = np.linspace(-1, 1, kx); w = PchipInterpolator(*W_)(t) * H; ph = PchipInterpolator(*phi)(t); vv = []
    for lay in (1, -1):
        th = np.outer(ph, x); r = (w / ph)[:, None]; p = C[:, None] + S_[:, None] * (r * np.sin(th))[..., None] + N[:, None] * (r * (1 - np.cos(th)) - r * (1 - np.cos(ph))[:, None] * .45)[..., None]; nn = unit3(N[:, None] * np.cos(th)[..., None] - S_[:, None] * np.sin(th)[..., None])
        if lay > 0: win = smooth(.16, .28, t) * smooth(.92, .78, t); p = p - nn * (.0042 * np.outer(win * np.cos(t * 11 * 6.283), smooth(-.75, -.1, x) * smooth(.98, .80, x)))[..., None]; p = p + nn * (.0050 * np.outer(smooth(.1, .3, t) * smooth(.95, .7, t), np.exp(-((x + .72) / .10) ** 2)))[..., None]
        else: p = p - nn * (.0055 * (1 - .75 * x ** 4))[None, :, None]
        vv.append(p.reshape(-1, 3))
    for lay, (p, pal) in enumerate(zip(vv, (pal_in, pal_out))):
        f = np.array([z for i in range(m - 1) for j in range(kx - 1) for z in ([i * kx + j, i * kx + j + 1, (i + 1) * kx + j], [i * kx + j + 1, (i + 1) * kx + j + 1, (i + 1) * kx + j])]); a0 = p[f[len(f) // 2]]; g = np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), N[m // 2]) * (1 if lay == 0 else -1); f = f if g > 0 else f[:, ::-1]; K.parts.append(((p, f, np.c_[np.repeat(t, kx) + 2 * K.T(pal), np.tile(np.abs(x), m)]), 8, 'earR', True))
bigear([(.105, .105, -.020), (.205, .335, -.005), (.355, .640, -.040), (.530, .960, -.150)], ([0, .10, .36, .62, .86, 1], [.075, .135, .225, .190, .082, .002]), ([0, .25, .6, 1], [2.3, 1.55, 1.2, .8]), (.42, .05, 1), 'earin', 'earout')
K.leaf(h(.118, .150, .040), (.15, 1, .10), (.3, 0, 1), .085, .017, 'leafnose', 'earR', 'leaf', -.10, .10, .25, m=9)
# ============================================================ nose leaf and horseshoe, fangs
def nleaf():
    m, kx = 16, 9; t = np.linspace(0, 1, m); C = catmull([h(0, .004, .284), h(0, .028, .281), h(0, .056, .262), h(0, .090, .238)], m); T = unit3(np.gradient(C, axis=0)); N = unit3(np.cross(V(1, 0, 0), T)); N = N * np.sign(N[4, 2]); w = PchipInterpolator([0, .15, .38, .62, .82, 1], [.015, .028, .034, .021, .010, .001])(t) * H; x = np.linspace(-1, 1, kx); vv = []
    for lay in (1, -1): p = C[:, None] + V(1, 0, 0) * (w[:, None] * x)[..., None] + N[:, None] * ((w[:, None] * (.30 * x ** 2 + .16 * np.exp(-(x / .16) ** 2)) + .0022) if lay > 0 else (w[:, None] * .30 * x ** 2 - .0030 * (1 - x ** 4)))[..., None]; vv.append(p.reshape(-1, 3))
    for lay, p in enumerate(vv): f = np.array([z for i in range(m - 1) for j in range(kx - 1) for z in ([i * kx + j, i * kx + j + 1, (i + 1) * kx + j], [i * kx + j + 1, (i + 1) * kx + j + 1, (i + 1) * kx + j])]); a0 = p[f[20]]; g = np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), N[3]) * (1 if lay == 0 else -1); f = f if g > 0 else f[:, ::-1]; K.parts.append(((p, f, np.c_[np.repeat(t, kx) + 2 * K.T('leafnose'), np.tile(np.abs(x), m)]), 8, 'head', False))
nleaf(); K.hard2([h(.010, .008, .284), h(.027, .002, .279), h(.034, -.018, .274), h(.024, -.036, .280), h(.005, -.042, .288)], np.array([.003, .0058, .0066, .0056, .003]) * H * 1.2, 'shoe', 'head', n=20, seg=8, up=(0, 0, 1))
p, n = K.hit(h(.023, -.076, .10), V(.05, 0, 1), .4); K.hard2([p + V(0, .008, -.008), p + V(0, -.007, -.001), p + V(-.001, -.021, -.004)], [.0052, .0044, .0004], 'fang', 'head', n=10, seg=9); K.claw(1.0)
# ============================================================ the wing: ribs like long pointed arches, the silk hangs from them to the floor
FI = [catmull([W, V(.850, 1.700, .010), V(1.090, 1.665, .045), V(1.290, 1.530, .080), V(1.435, 1.310, .110)], 9), catmull([W, V(.845, 1.450, .015), V(1.070, 1.180, .075), V(1.250, .870, .125), V(1.360, .560, .160)], 9), catmull([W, V(.735, 1.230, -.030), V(.880, .790, .050), V(.985, .370, .125), V(1.030, .045, .175)], 9), catmull([W, V(.600, 1.180, -.075), V(.600, .660, -.030), V(.600, .260, .040), V(.585, .030, .095)], 9)]
BAY = [0, 0, .27, .25, .20, .13, .12, .10]  # how deep the hem swings in between two points: the wings end in long pointed bays, not in a straight edge
for q in FI: K.hard2(list(q), [.0190, .0130, .0105, .0145, .0095, .0118, .0070, .0010], 'rib', 'wcR', n=44, seg=9)
MID = [E, V(.365, 1.00, -.145), V(.340, .62, -.125), V(.325, .28, -.085), V(.300, .035, -.050)]; RT = [A + V(-.02, -.02, -.02), V(.135, 1.00, -.10), V(.125, .84, -.13), V(.110, .50, -.18), V(.100, .20, -.24)]
for i, y, z in ((0, 1.17, -.02), (1, 1.00, -.04), (2, .90, -.05)): p, n = K.hit(V(0, y, z), V(1, .10, -.35), .5); RT[i] = p - n * .015
S0 = V(.108, 1.300, .010); LEAD = [S0, lerp(S0, W, .33) + V(.015, -.040, -.050), lerp(S0, W, .67) + V(.020, -.045, -.045), W + V(-.012, .004, .006)]; ARM = [A, lerp(A, E, .5), E, lerp(E, W, .33), lerp(E, W, .66), W]
K.silk([LEAD, ARM] + FI + [MID, RT], [[('chest', ((0, 1), (.5, .4), (1, 0))), ('wbR', ((0, 0), (.5, .6), (1, 1)))], [('waR', ((0, 1), (.36, 1), (.44, 0), (1, 0))), ('wbR', ((0, 0), (.36, 0), (.44, 1), (1, 1)))], 'wcR', 'wcR', 'wcR', 'wcR', [('waR', ((0, 1), (.2, .5), (1, .2))), ('wbR', ((0, 0), (.2, .5), (1, .8)))], [('chest', ((0, 1), (.3, 1), (.6, .2), (1, 0))), ('hips', ((0, 0), (.3, 0), (.6, .8), (1, 1)))]], [(0, .3, -1), (0, 0, -1), (.5, .1, -1), (.4, .1, -1), (.2, .1, -1), (0, .1, -1), (0, .1, -1)], cols=26, rows=20, sag=.045, plain=(0,), skip=(1,), bay=BAY)
# ============================================================ fur: every lock is a curved blade that follows the skin, then lets go
PX, PY = [0, .12, .28, .50, .76, 1], [.60, .92, 1., .80, .40, .0]; prof = PchipInterpolator(PX, PY); XF = np.array([-1, -.62, 0, .62, 1.]); CF = np.array([0, .62, 1., .62, 0]); LK = []
def lk(p, n, d, L_, w, pal, bone, lift=.10, d2=None, free=.55, sink=.010, thick=.42, mid=None):
    p = np.asarray(p, float); mid = (abs(p[0]) < .004 and bone[-1] != 'R') if mid is None else mid
    if mid: p = p * V(0, 1, 1); n = unit(np.asarray(n) * V(0, 1, 1)); d = V(*d) * V(0, 1, 1); d2 = None if d2 is None else V(*d2) * V(0, 1, 1)
    LK.append((p, np.asarray(n, float), unit(V(*d)), unit(V(*(d if d2 is None else d2))), L_, w, pal, bone, lift, free, sink, thick, mid))
def grow(m=8):
    """Trace all locks over the skin at once and turn them into clean two-sided blades."""
    n_ = len(LK); P = np.array([q[0] for q in LK]); N = np.array([q[1] for q in LK]); D1, D2 = np.array([q[2] for q in LK]), np.array([q[3] for q in LK]); Le, W_, LF, FR, SI, TH = [np.array([q[i] for q in LK]) for i in (4, 5, 8, 9, 10, 11)]; md = np.array([q[12] for q in LK]); C = np.zeros((m, n_, 3)); Q = np.zeros((m, n_, 3)); pos = P.copy(); hist = N.copy(); nx, kx = len(XF), np.array([-1, 1.])
    for k in range(m):
        t = k / (m - 1); C[k] = pos + hist * (-SI * max(0., 1 - t * 5) + LF * Le * t ** 1.15 + .003)[:, None]; Q[k] = hist; g = grads(K.base, pos); hug = smooth(FR + .25, FR, t); d = unit3(D1 + (D2 - D1) * smooth(0, 1, t)); dn = (d * g).sum(1); d = unit3(d - g * (dn * np.where(dn < 0, 1., hug))[:, None]); pos = pos + d * (Le / (m - 1))[:, None]; f = field(K.base, pos); g = grads(K.base, pos); pos = pos - g * (np.where(f < 0, f, f * hug))[:, None]; hist = unit3(hist + (g - hist) * (.55 * hug)[:, None]); hist[md] *= V(0, 1, 1); pos[md] *= V(0, 1, 1)
    for i, q in enumerate(LK):
        c_ = C[:, i]; T = unit3(np.gradient(c_, axis=0)); n = Q[:, i]; n = unit3(n - T * (n * T).sum(1, keepdims=True)); B_ = np.cross(T, n); t = np.linspace(0, 1, m); w = prof(t) * W_[i]
        F = (c_[:, None] + B_[:, None] * (w[:, None] * XF)[..., None] + n[:, None] * (w[:, None] * (TH[i] * CF - .22 * XF ** 2))[..., None]).reshape(-1, 3); G = (c_[:, None] + B_[:, None] * (w[:, None] * kx)[..., None] + n[:, None] * (w[:, None] * (-.10 - .12 * kx ** 2))[..., None]).reshape(-1, 3); fc = []
        for k, o, r in ((nx, 0, 1), (2, len(F), 0)):
            for a in range(m - 1):
                for x in range(k - 1): j = o + a * k + x; z = [[j, j + 1, j + k], [j + 1, j + k + 1, j + k]]; fc += [y[::-1] for y in z] if r else z
        v = np.vstack([F, G]); fc = np.array(fc); a0 = v[fc[0]]; nn = np.cross(a0[1] - a0[0], a0[2] - a0[0]); fc = fc if np.dot(nn, n[0]) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.r_[np.repeat(t, nx), np.repeat(t, 2)] + 2 * K.T(q[6]), np.abs(np.r_[np.tile(XF, m), np.tile(kx, m)])]), 8, q[7] if not q[12] else q[7].replace('R', ''), not q[12]))
NL = catmull([V(0, 1.140, .005), V(0, 1.23, .040), V(0, 1.325, .075), V(0, 1.42, .11)], 60)
# ---- the collar: standing rows, wine inside, black outside; two high torn points beside the head, low at the throat
CA = [0, .5, 1.0, 1.35, 1.8, 2.3, 2.75]; CL = PchipInterpolator(CA, [.32, .37, .50, .47, .27, .16, .11]); OUT = PchipInterpolator(CA, [.0, .30, .80, 1.05, .90, .62, .40]); BK = PchipInterpolator(CA, [-.60, -.55, -.32, -.12, .10, .40, .60])
for r, (pal, t, k, n_) in enumerate((('colI', .60, .90, 12), ('colO', .48, 1.0, 13))):
    for a in np.linspace(0, 2.72, n_): p, T, n = K.aim(NL, t, a, .4); o = OUT(a); s_ = np.sin(a) / max(.35, abs(np.sin(a))) if a > .02 else 0; lk(p, n, V(s_ * o * .9, .85, BK(a) * .9), CL(a) * k * rg.uniform(.92, 1.08), .050 if a < 2 else .032, pal, 'neck', .02, V(s_ * o * (.75 if a < 1.6 else .5), 1., BK(a) * .55), -1., .014, .30)
# ---- round the niche of the heart the fur stands like a pointed frame
for i, a in enumerate(np.linspace(0, np.pi, 11)):
    d = V(np.sin(a), np.cos(a), 0); q = OC + V(d[0] * .076, .004 + d[1] * .112, .10); p, n = K.hit(q - V(0, 0, .20), V(0, 0, 1), .4); lk(p, n, V(d[0] * 1., d[1] * .6 - .5, .30), .085, .0185, 'breast', 'chest', .12, V(d[0] * .6, -.8 + .3 * d[1], .5), .7, .007, .5, mid=abs(d[0]) < .02)
for i, (y, z) in enumerate(((1.300, .02), (1.340, .060), (1.375, .09))):  # the throat under the chin
    for a in np.linspace(0 if i % 2 else .16, 1.25, 5): p, n = K.hit(V(0, y, z), V(np.sin(a), 0, np.cos(a)), .4); lk(p, n, V(np.sin(a) * .1, -1, -.1), .080, .0165, 'breast', 'neck', .07, V(0, -1, .1), .6, .007)
# ---- chest and back: short combed rows
free_ = lambda p: (p[0] / .088) ** 2 + ((p[1] - OC[1] - .004) / .125) ** 2 > 1 or p[2] < .05
for i, y in enumerate(np.linspace(.92, 1.25, 10)):
    for a in np.linspace(.0 if i % 2 else .13, 3.14 if i % 2 else 3.0, 13):
        p, n = K.hit(V(0, y, -.01 + .004 * i), V(np.sin(a), 0, np.cos(a)), .5)
        if not free_(p): continue
        lk(p, n, V(np.sin(a) * .20, -1, .10 * np.cos(a)), .120, .0215, 'breast' if a < 1.4 else 'coat', 'chest' if y > 1.0 else 'spine', .08, V(np.sin(a) * .1, -1, .25 * np.cos(a)), .6)
# ---- the coat: long tails of fur that let go of the body and thin out
for i, (y, L_, w) in enumerate(((.93, .18, .030), (.87, .24, .034), (.80, .30, .036), (.72, .32, .036), (.62, .32, .034), (.52, .30, .030), (.42, .26, .024))):
    n_ = 9 if i < 4 else 7; zc = float(np.interp(-y, -TL[:, 1], TL[:, 2]))
    for j in range(n_ + 1):
        a = np.pi * (j + .5 * (i % 2)) / n_
        if a > np.pi + .01: continue
        p, n = K.hit(V(0, y, zc), V(np.sin(a), 0, np.cos(a)), .4); lk(p, n, V(np.sin(a) * .35, -1, .30 * np.cos(a)), L_ * rg.uniform(.8, 1.2), w * rg.uniform(.85, 1.1), 'tails' if i > 1 else 'coat', 'hips' if y > .75 else 'tail0' if y > .56 else 'tail1', .07, V(np.sin(a) * .5, -1, .35 * np.cos(a) - .25), .15)
# ---- the shoulder cap and the sleeves
for i, (yy, L_) in enumerate(((1.6, .12), (.75, .125), (.10, .12), (-.55, .11))):
    for z in np.linspace(-1.1, 1.3, 6) + .2 * (i % 2): p, n = K.hit(V(.085, 1.18, -.01), V(1, yy, z), .4); lk(p, n, V(.75, -.25, -.35 * abs(z) - .1), L_, .023, 'coat', 'chest', .07, V(.7, -.5, -.3), .6)
for u in (.08, .26, .44):
    for a in np.arange(6) / 6 * 6.283 + u * 3: Q = align(E - A); d = Q[:, 0] * np.cos(a) + Q[:, 2] * np.sin(a); p, n = K.hit(lerp(A, E, u), d, .3); lk(p, n, unit(E - A) + V(0, -.25, 0), .105 - .05 * u, .021, 'coat', 'waR', .05, None, .8)
for u in (.10, .40, .68):
    for a in np.arange(6) / 6 * 6.283 + u * 3: Q = align(h1 - h0); d = Q[:, 0] * np.cos(a) + Q[:, 2] * np.sin(a); p, n = K.hit(lerp(h0, h1, u), d, .3); lk(p, n, unit(h1 - h0) + V(0, -.5, 0), .085, .020, 'coat', 'baR', .06, None, .8)
# ---- cheeks and brow: a small ruff that frames the face, a widow's peak
for i in range(6): u = i / 5; p, n = K.hit(h(.05, lerp(.02, -.10, u), -.01), V(1, 0, -.02), .3); lk(p, n, V(.55, lerp(.30, -.8, u), -.75), .085, .017, 'coat', 'head', .10, V(.25, lerp(.35, -.8, u), -1), .4, .006)
for x, z, L_ in ((0, .10, .085), (.030, .075, .085), (.060, .045, .080), (0, .035, .095), (.034, .005, .095), (0, -.04, .10), (.045, -.07, .10)): p, n = K.hit(h(x, .03, z), V(x, 1, .1), .3); lk(p, n, V(x * 2, .1, -1), L_, .019, 'coat', 'head', .10, V(x * 2, .25, -1), .5, .006)
grow()
# ============================================================ smoke: the coat ends in it, and the hem of the silk frays into it
SM = []
NC = 7  # columns of the smoke picture: 0..2 coat, 3..5 hem, 6 living shadow
def wisp(p, d, n, L_, w, bone, turn, seed, mirror=True, m=18, tilt=0., wave=.35, hem=0):
    """a ribbon of shadow that thins out into smoke; `turn`: how far it curls in the plane whose normal is n"""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(n, d); t = np.linspace(0, 1, m); an = turn * t ** 1.8 + wave * np.sin(t * 5.5 + seed) * t; T = d * np.cos(an)[:, None] + s_ * np.sin(an)[:, None]; C = V(*p) + np.r_[np.zeros((1, 3)), np.cumsum(T[:-1], 0)] * L_ / (m - 1) + n * (.05 * L_ * np.sin(4.2 * t + seed * 1.7) * t)[:, None]; S_ = np.cross(n, T); S_ = S_ * np.cos(tilt) + n * np.sin(tilt); w_ = w * np.interp(t, [0, .25, .6, 1], [.55, .95, 1.15, .55]); M_ = np.cross(T, S_); v = np.stack([C - S_ * w_[:, None], C + M_ * (w_ * .28)[:, None], C + S_ * w_[:, None]], 1).reshape(-1, 3); nn = unit3(np.stack([M_ - S_ * .5, M_, M_ + S_ * .5], 1).reshape(-1, 3)); j = len(SM) % 3 + 3 * hem; uv = np.stack([np.tile((j + np.array([.03, .5, .97])) / NC, m), np.repeat(t * .996 + .002, 3)], 1); f = np.array([z for r in range(m - 1) for k in range(2) for a in [r * 3 + k] for z in ([a, a + 1, a + 3], [a + 1, a + 4, a + 3])]); SM.append((v, nn, uv, f, bone, mirror))

for i, u in enumerate((14, 18, 22, 26, 30, 34, 38)):
    for j, a in enumerate((.5, 1.3, 2.1, 2.9)): p = TL[u] + V(np.sin(a), 0, np.cos(a)) * lerp(.10, .015, u / 38.); wisp(p, V(np.sin(a) * .45, -.75, .35 * np.cos(a) - .40), V(np.sin(a) * .4, .2, np.cos(a) * 1.) , .34 + .05 * np.sin(i * 3 + j), .055 - .003 * i, 'tail0' if u < 18 else 'tail1' if u < 28 else 'tail2', (-1.3, 1.1, 1.6, -1.0)[(i + j) % 4], i * 1.7 + j * 2.3, True, tilt=.4 * np.sin(i + j))
for i, u in enumerate((30, 34, 38)): wisp(TL[u], V(.0, -.5, -.8), V(1, .3, 0), .46, .055, 'tail2', (.9, -.8, 1.3)[i], 3 + i * 2, False)
HB = [('wcR', FI[0]), ('wcR', FI[1]), ('wcR', FI[2]), ('wcR', FI[3]), ('wbR', catmull([V(*q) for q in MID], 9)), ('hips', catmull([V(*q) for q in RT], 9))]
for i in range(5):
    for j in range(5): u = (j + .5 + .2 * np.sin(j * 5 + i)) / 5; bn = HB[i][0] if u < .5 else HB[i + 1][0]; a_, b_ = HB[i][1], HB[i + 1][1]; e_ = .94 - BAY[i + 2] * np.sin(np.pi * u) ** .8; on_ = lambda c_: np.array([np.interp(e_, np.linspace(0, 1, len(c_)), np.asarray(c_)[:, z_]) for z_ in range(3)]); p = lerp(on_(a_), on_(b_), u) - V(0, 0, .035); d = unit(lerp(a_[-1] - a_[-3], b_[-1] - b_[-3], u)); wisp(p, d + V(.10, 0, .05), V(-.2, .1, 1), .36 + .10 * np.sin(i * 2 + j * 3), .064, bn, (.8, -.6, 1.2, -1.0, .6)[(i + j) % 5], i * 3.1 + j * 1.9, True, tilt=.2 * np.sin(j * 2 + i), hem=1)
# ============================================================ candles that have stepped out of the hall
def candle_(p, hh, r, bone):
    p = V(*p); K.hard2([p, p + V(0, hh * .5, 0), p + V(0, hh, 0)], [r * 1.02, r, r * .94], 'wax', bone, n=8, seg=12); a0 = p + V(0, hh, 0); K.hard2([a0 - V(0, .001, 0), a0 + V(0, r * .10, 0)], [r * .94, r * .30], 'wax', bone, n=3, seg=12)
    for a, l_ in ((.6, .42), (2.4, .28), (4.3, .55)): d = V(np.sin(a), 0, np.cos(a)); K.hard2([a0 + d * r * .86, a0 + d * r * 1.02 - V(0, hh * l_ * .5, 0), a0 + d * r * 1.04 - V(0, hh * l_, 0)], [r * .20, r * .17, r * .27], 'wax', bone, n=7, seg=7)
    K.hard2([p - V(0, r * 1.2, 0), p - V(0, r * .55, 0), p - V(0, r * .20, 0), p + V(0, r * .35, 0), p + V(0, r * .6, 0)], [r * .10, r * .55, r * 1.75, r * 1.65, r * 1.08], 'gold', bone, n=12, seg=14); f0 = a0 + V(0, r * .35, 0); s = r * 1.9; K.hard2([f0, f0 + V(0, s * .35, 0), f0 + V(.05 * s, s * .85, 0), f0 + V(-.04 * s, s * 1.5, 0), f0 + V(.05 * s, s * 2.1, 0)], [s * .10, s * .42, s * .40, s * .16, s * .008], 'flame', bone, n=16, seg=10)
for i, (p, hh, r) in enumerate((((.395, .840, .330), .105, .0165), ((.285, .470, .420), .125, .0190), ((.600, .560, .430), .145, .0215))): K.pair(f'orb{"abc"[i]}', 'root', V(*p) + V(0, hh * .5, 0)); candle_(p, hh, r, f'orb{"abc"[i]}R')
# ============================================================ the power: the guests. They come out of the depth of the hall, small at first
def stream(pts, wid, b0, b1, t0, t1, col, seed=0., m=46, cen=V(0, .80, -.05)):
    """a long band of living shadow along a curve: two crossed ribbons and two thin strands that wind round them. It leaves bone b0 and hands over to b1 between t0 and t1."""
    C = catmull([V(*q) for q in pts], m); t = np.linspace(0, 1, m); T = unit3(np.gradient(C, axis=0)); N_ = C - cen; N_ = unit3(N_ - T * (N_ * T).sum(1, keepdims=True)); S_ = np.cross(N_, T); w = np.interp(t, np.linspace(0, 1, len(wid)), wid)
    for a, k, c_, off in ((.10, 1.55, col, 0.), (1.15, 1.15, col, .35), (-.95, 1.20, col, -.35), (.4, .62, col, 1.25)):
        q = a + .5 * np.sin(t * 7 + seed); D = S_ * np.cos(q)[:, None] + N_ * np.sin(q)[:, None]; o = (S_ * np.cos(t * 9 + seed + a)[:, None] + N_ * np.sin(t * 9 + seed + a)[:, None]) * (w * .85 * abs(off))[:, None]; M_ = np.cross(D, T); W_ = w * k; v = np.stack([C + o - D * W_[:, None], C + o + M_ * (W_ * .25)[:, None], C + o + D * W_[:, None]], 1).reshape(-1, 3); nn = unit3(np.stack([M_ - D * .6, M_, M_ + D * .6], 1).reshape(-1, 3)); uv = np.stack([np.tile((c_ + np.array([.03, .5, .97])) / NC, m), np.repeat(t * .996 + .002, 3)], 1); f = np.array([z for r in range(m - 1) for j in range(2) for z_ in [r * 3 + j] for z in ([z_, z_ + 1, z_ + 3], [z_ + 1, z_ + 4, z_ + 3])]); SM.append((v, nn, uv, f, (b0, b1, t0, t1), False))
BT = []; BO = [(0, .20), (.030, .19), (.050, .36), (.095, .185), (.150, .110), (.30, .205), (.455, .300), (.70, .235), (1.0, .020), (.86, .015), (.775, -.105), (.64, -.045), (.535, -.170), (.40, -.075), (.29, -.195), (.185, -.085), (.105, -.215), (.045, -.330), (0, -.250)]
def guestbat(p, T, n, s_, flap, bone):
    """a small bat, two folded sheets of shadow. T: where it flies, n: which way its back looks, s_: half its span"""
    p, T = V(*p), unit(V(*T)); n = unit(V(*n) - T * (V(*n) @ T)); S_ = np.cross(T, n)
    for sg in (1, -1):
        v, uv = [], []
        for x in (0., .22, .46, .74, 1.02):
            for y in (.42, .0, -.40): f_ = flap * (x if x < .46 else .46 + (x - .46) * .35); v.append(p + (S_ * sg * x * np.cos(f_) + n * x * np.sin(f_) + T * y) * s_); uv.append((x / 1.04, (.42 - y) / .84))
        f = np.array([z for i in range(4) for k in range(2) for a in [i * 3 + k] for z in ([a, a + 3, a + 1], [a + 1, a + 3, a + 4])]); v = np.array(v); fn = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if fn @ n > 0 else f[:, ::-1]; BT.append((v, np.tile(n, (len(v), 1)), np.array(uv), f, bone))
rb = np.random.default_rng(9); WAYS = [([(.20, 1.06, .02), (.42, 1.00, .17), (.76, .98, .40), (1.10, 1.16, .52), (1.26, 1.52, .44), (1.14, 1.92, .22), (.80, 2.22, .02)], 'a', 7), ([(-.20, 1.06, .02), (-.44, .98, .18), (-.80, .92, .42), (-1.16, 1.02, .52), (-1.36, 1.34, .42), (-1.30, 1.70, .20)], 'b', 6)]
for pts, nm, k_ in WAYS:
    C_ = catmull([V(*q) for q in pts], 60); T_ = unit3(np.gradient(C_, axis=0)); bs = [f'veil{nm}{i}' for i in range(3)]
    for i, u in enumerate((14, 34, 52)): B(bs[i], 'chest' if i == 0 else bs[i - 1], C_[u])
    for lo, hi, b0, b1 in ((0, 1., bs[0], bs[2]),): stream(pts, [.012, .044, .074, .090, .088, .060, .010], b0, b1, .25, .85, 6, 1.3 + 2 * (nm == 'b'), cen=V(0, 1.1, -.4))
    for i in range(k_): u = lerp(.10, .985, (i + .15 * (nm == 'b')) / (k_ - 1 + .15 * (nm == 'b'))) ; j = int(u * 59); q = C_[j]; Td = T_[j]; side_ = unit(np.cross(Td, V(0, .3, 1))) * (.075 * (-1) ** i * (.3 + u)); guestbat(q + side_ + V(0, 0, .03), Td + side_ * 1.5, V(.35 * np.sin(i * 2.1), .45, .8), lerp(.045, .185, u ** .8), (.55, -.35, .30, -.55, .70, .05, -.2)[i], bs[min(2, int(u * 3))])
# ============================================================ painting
def lit(P, N, c0=OC, k=.0060): d = c0 - P; r = np.linalg.norm(d, axis=1); return np.clip((N * d).sum(1) / (r + 1e-9) * .75 + .35, 0, 1) * np.clip(k / (r * r), 0, 1.) * (r < .40)
def hard(k, P, sv, N, ed):
    c, hm, r, e_ = Beast._hard(K, k, P, sv, N, ed); i = np.floor(sv / 2 + 1e-4).astype(int); z = np.isin(i, [K.pi[q] for q in ('breast', 'coat', 'ruby', 'tails', 'colO', 'colI')]); l = lit(P[z], N[z]); e_[z] += (X('#ff2a48') * .10 + c[z] * X('#ff5a60') * 2.2) * l[:, None]; return c, hm, r, e_
K._hard = hard
niche = lambda A_, N, q, P: (smooth(-.006, -.020, field(BODY, P)) * (P[:, 1] > .9) * (P[:, 1] < 1.3), '#7a0a20', .55)
glowf = lambda A_, N, q, P: (np.clip(lit(P, N), 0, .7), '#c01c3a', .35)
bare = lambda A_, N, q, P: (smooth(.32, .40, A_[:, 0]) * 1., '#3a1a30', 0.)
smk = lambda A_, N, q, P: (smooth(.70, .25, P[:, 1]) * smooth(.3, .2, A_[:, 0]), '#6a1848', .12)
def poly_(pts, col, e=.010, zmin=.02, glow=0.): pts = catmull(np.c_[pts + pts[:1], np.zeros(len(pts) + 1)], 90)[:-1, :2]; return lambda A_, N, q, P: (smooth(e, -e, poly(np.abs(q[:, 0]), q[:, 1], pts)) * (q[:, 2] > zmin) * (N[:, 2] > -.2) * .8, col, glow)
mask = K.m_head('#664460', (.090, -.050, .14), (.110, .085, .14), .6); muz = K.m_head('#80647c', (0, -.060, .235), (.078, .056, .080), .5); shadow = poly_([(.046, .150), (.082, .182), (.134, .172), (.190, .128), (.216, .066), (.186, .100), (.138, .136), (.088, .150)], '#33203a'); nosep = K.m_head('#7a566e', (0, -.018, .285), (.030, .030, .034), .25)
LP = [K.hp(K.hit(h(0, y, .10), V(x, 0, 1 - 2.6 * x), .4)[0][None])[0] for x, y in zip(np.linspace(0, .50, 26), np.interp(np.linspace(0, .50, 26), [0, .06, .18, .30, .40, .50], [-.084, -.092, -.095, -.090, -.090, -.098]))]
LP = []
for x in np.linspace(0, .62, 30):  # the painted lip follows the real cut
    y = -.09
    for _ in range(5): w_ = K.hit(h(0, y, .10), V(x, 0, 1 - 1.3 * x), .4)[0]; y = (K.my(w_[None])[0] - hc[1]) / H
    LP.append(K.hp(w_[None])[0])
LP = [q for q in LP if q[2] > .125]; LP = LP + [LP[-1] + V(.014, .014, -.012), LP[-1] + V(.024, .036, -.026)]; lips = K.m_line('#14060d', LP, .0070, head=True)
lipf = lambda A_, N, q, P: (smooth(.0125, .0060, np.abs(P[:, 1] - K.my(P)) / H) * smooth(.060, .045, np.abs(q[:, 0])) * smooth(.15, .18, q[:, 2]), '#14060d', 0.)
toes = lambda A_, N, q, P: (smooth(.72, .64, P[:, 1]) * (P[:, 2] > .04) * smooth(.05, .07, A_[:, 0]) * .75, '#6a3a56', 0.)
K.coat('#17101c', '#241729', '#3a2438', 'fur', .030, .8, tone=.18, gap=.35, nose=None, mouthc='#1a0610', rough=.7, marks=[smk, bare, toes, mask, shadow, muz, nosep, lips, lipf, glowf, niche], sizef=lambda q: np.where(np.linalg.norm((q - K.hc) / H, axis=1) < .36, .012, .026))
# ============================================================ the heart: a cut ruby. Every facet has its own flat colour
def heart(bn, bi, one, S):
    t = np.linspace(0, 2 * np.pi, 13)[:-1] + np.pi / 12; ol = np.array([(.0, .62), (.42, .98), (.86, .86), (1.0, .38), (.82, -.18), (.46, -.72), (.0, -1.30), (-.46, -.72), (-.82, -.18), (-1.0, .38), (-.86, .86), (-.42, .98)]); lay = [(.0, 1.0, .0), (.30, .86, .0), (.56, .52, .0)]; V_, T_ = [], []; sc = V(.056, .056, .046); n = len(ol)
    def ringp(z, k): c0 = np.array([0, .05]); return np.c_[(ol - c0) * k + c0, np.full(n, z)]
    R0, R1, R2, B1, B2 = ringp(0, 1.), ringp(.42, .84), ringp(.74, .46), ringp(-.42, .80), ringp(-.70, .40)
    def strip(a, b_): 
        for i in range(n): j = (i + 1) % n; m = (a[i] + a[j]) / 2; T_.append((a[i], a[j], b_[j])) if i % 2 else T_.append((a[i], a[j], b_[i])); T_.append((a[i], b_[j], b_[i])) if i % 2 else T_.append((a[j], b_[j], b_[i]))
    strip(R0, R1); strip(R1, R2); strip(R0, B1); strip(B1, B2)
    for Rr, z in ((R2, .80), (B2, -.74)): c0 = np.array([0, .05, z]); [T_.append((Rr[i], Rr[(i + 1) % n], c0)) for i in range(n)]
    T_ = np.array(T_); c0 = np.array([0, .05, 0]); nn = np.cross(T_[:, 1] - T_[:, 0], T_[:, 2] - T_[:, 0]); fl = (nn * (T_.mean(1) - c0)).sum(1) < 0; T_[fl] = T_[fl][:, ::-1]; nn[fl] *= -1; nn = unit3(nn / sc); v = T_.reshape(-1, 3) * sc + OC; k = len(T_); r = np.random.default_rng(4); q = np.clip(.42 + .38 * nn[:, 1] + .30 * nn[:, 2] * (np.abs(nn[:, 0]) < .5) + r.uniform(-.24, .24, k), 0, 1); cols = ramp(['#6a0418', '#c40a30', '#ff2a4a', '#ff8a8e', '#ffe0da'], q); G = int(np.ceil(np.sqrt(k))); im = np.zeros((G * 8, G * 8, 3)); em = im.copy()
    for i in range(k): a, d = i // G * 8, i % G * 8; im[a:a + 8, d:d + 8] = cols[i]; em[a:a + 8, d:d + 8] = cols[i] * .62
    cen = np.stack([(np.arange(k) % G + .5) / G, (np.arange(k) // G + .5) / G], 1); uv = (np.repeat(cen, 3, 0) + np.tile(np.array([[-.2, -.2], [.2, -.2], [0, .2]]) / G, (k, 1))); f_ = lambda a: Image.fromarray((srgb(a.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='heart', v=v, n=np.repeat(nn, 3, 0), uv=uv, f=np.arange(k * 3).reshape(-1, 3), w=one(k * 3, 'orb'), color=f_(im), emit=f_(em), rough=.25)
def smoke(bn, bi, one, S):
    pr = lambda q: q[:-1] + 'L' if q[-1] == 'R' and q[:-1] + 'L' in bi else q; v, n, uv, f, w, gr, o = [], [], [], [], [], [], 0
    for a, b_, c_, d, q, m in SM:
        for k in range(2 if m else 1): e_ = V(-1, 1, 1) if k else 1.; gr.append((sum(len(z) for z in f), sum(len(z) for z in f) + len(d))); v.append(a * e_); n.append(b_ * e_); uv.append(c_); f.append((d[:, ::-1] if k else d) + o); w.append(one(len(a), pr(q) if k else q) if isinstance(q, str) else (lambda g: one(len(a), q[0]) * (1 - g) + one(len(a), q[1]) * g)(smooth(q[2], q[3], c_[:, 1])[:, None].astype(np.float32))); o += len(a)
    cw = S // 4; Wd = cw * NC; y, x = np.mgrid[0:S, 0:Wd]; j = x // cw; u = (x % cw + .5) / cw * 2 - 1; t = (y + .5) / S; P3 = np.stack([u * 1.4 + j * 7.1 + .5 * np.sin(t * 6 + j), t * 3.2, j * 3.3 + t * .6], -1).reshape(-1, 3); n1 = noise3(P3, 1.3, 4).reshape(S, Wd); n2 = noise3(np.stack([u * 2.7 + j * 5.3 + .9 * np.sin(t * 5 + j * 2), t * 2.8 + u * .5, j * 1.7 + 0 * t], -1).reshape(-1, 3), 1., 3).reshape(S, Wd)
    ed = smooth(1.0, .45, np.abs(u + .35 * (n1 - .5))); a = ed * smooth(.0, .10, t) * smooth(1.02, .45, t + .30 * (n1 - .5)); a = a * (1 - smooth(.25, .85, t) * smooth(.62, .38, n2) * .95); a = np.clip(a * np.where(j < 3, .90, .78), 0, 1); a[:, :] *= (np.abs(u) < .97); tq = np.clip(t * 1.05 + .5 * (n2 - .5), 0, 1).ravel(); c = np.where((j < 3)[..., None], ramp(['#241026', '#4a1448', '#8a2468', '#d04a86', '#ffa8b4'], tq).reshape(S, Wd, 3), ramp(['#5a0f2a', '#6e1740', '#80286c', '#9c52a4', '#c290d4'], tq).reshape(S, Wd, 3)); em = c * (.06 + .42 * smooth(.3, 1., t))[..., None]
    dk = j >= 6; P4 = np.stack([u * 1.1 + j * 7.1 + .7 * np.sin(t * 13 + j), t * 8., j * 3.3 + 0 * t], -1).reshape(-1, 3); n3_ = noise3(P4, 1., 4).reshape(S, Wd); n4 = noise3(np.stack([u * 4 + j * 5.3 + 1.2 * np.sin(t * 15 + j * 2), t * 7., j * 1.7 + 0 * t], -1).reshape(-1, 3), 1., 3).reshape(S, Wd); e2 = smooth(.98, .22, np.abs(u) + 1.05 * (n3_ - .5)); a2 = e2 * smooth(.0, .05, t) * smooth(1.0, .80, t) * (1 - .80 * smooth(.60, .40, n4) * smooth(.10, .7, np.abs(u) + .3 * t)) * (np.abs(u) < .97); a = np.where(dk, np.clip(a2 * .80, 0, 1), a); lt = np.clip(.60 * smooth(.30, 1.1, np.abs(u) + 1.1 * (n4 - .5)) + .0 * t, 0, 1); c2 = ramp(['#05020a', '#12061a', '#3a0f34', '#a02a58', '#ff8a98'], lt.ravel()).reshape(S, Wd, 3); c = np.where(dk[..., None], c2, c); em = np.where(dk[..., None], c2 * (.45 * smooth(.35, 1., lt))[..., None], em)
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='smoke', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray(np.dstack([np.asarray(im(c)), (a * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(em), rough=.95, double=True, blend=True, groups=gr)
BP = catmull(np.c_[np.array(BO + [(-x, y) for x, y in BO[-2:0:-1]] + BO[:1]), np.zeros(2 * len(BO) - 1)], 400)[:-1, :2]
def batmask(x, y, so): return smooth(so, -so, poly(np.ravel(x), np.ravel(y), BP).reshape(np.shape(x)))
def guests(bn, bi, one, S):
    v, n, uv, f, w, gr, o = [], [], [], [], [], [], 0
    for a, b_, c_, d, q in BT: gr.append((sum(len(z) for z in f), sum(len(z) for z in f) + len(d))); v.append(a); n.append(b_); uv.append(c_); f.append(d + o); w.append(one(len(a), q)); o += len(a)
    Z = 320; gy, gx = np.mgrid[0:Z, 0:Z]; x, y = (gx + .5) / Z * 1.04, .42 - (gy + .5) / Z * .84; m = batmask(x, y, .012); n1 = noise3(np.stack([x * 6, y * 9, 0 * x], -1).reshape(-1, 3), 1., 4).reshape(Z, Z); hem = smooth(-.34, .02, y + .45 * (n1 - .5)) ; fing = np.zeros((Z, Z))
    for tx, ty in ((1.0, .02), (.775, -.105), (.535, -.170), (.29, -.195)): d_ = V(tx - .455, ty - .300, 0); L_ = np.hypot(*d_[:2]); t = np.clip(((x - .455) * d_[0] + (y - .30) * d_[1]) / L_ ** 2, 0, 1); fing = np.maximum(fing, smooth(.014, .004, np.hypot(x - .455 - t * d_[0], y - .30 - t * d_[1])))
    c = ramp(['#05020a', '#170a22', '#451238', '#8a2450'], np.clip(.30 + .8 * (n1 - .5) + .45 * smooth(.1, -.2, y) * smooth(.1, .5, x), 0, 1).ravel()).reshape(Z, Z, 3); c = mix(c, X('#0a0410'), fing * .8); c = mix(c, X('#0b0512'), smooth(.13, .08, np.hypot(x, y * .7))); eye = smooth(.020, .012, np.hypot(x - .032, (y - .150) * 1.2)); c = mix(c, X('#ff5a5a'), eye); al = m * lerp(.35, 1., hem) * .97; em = X('#ff4a50') * (eye * .9)[..., None] + c * .10
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='guests', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray(np.dstack([np.asarray(im(c)), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(em), rough=.95, double=True, blend=True, groups=gr)
def bigshade(bn, bi, one, S):
    """on the floor, for the picture (bone perch): the hall is a real room, so its golden candlelight falls out of it in the shape of the open door, with the shadow of the host in the middle; further out the shadows of the guests"""
    Z = 768; gy, gx = np.mgrid[0:Z, 0:Z]; x, y = (gx + .5) / Z * 3. - 1.5, (gy + .5) / Z * 2. - 1.12; r = np.random.default_rng(8); n1 = noise3(np.stack([x * 3, y * 3, 0 * x], -1).reshape(-1, 3), 1., 3).reshape(Z, Z); a = np.zeros((Z, Z))
    for i in range(22):
        sg = (-1) ** i; cx, cy = sg * lerp(.86, 1.30, r.random()), lerp(-.75, .70, r.random()); k = lerp(.09, .18, r.random()); t = r.uniform(-.8, .8); u, v = (x - cx) / k, (y - cy) / k; near = (np.abs(u) < 1.1) & (np.abs(v) < 1.1)
        if near.any(): a[near] = np.maximum(a[near], batmask((u * np.cos(t) + v * np.sin(t))[near], (v * np.cos(t) - u * np.sin(t))[near], .06) * .92)
    a = np.maximum(a, smooth(.95, .25, np.hypot(x / 1.25, (y - .12) / .42) + .3 * (n1 - .5)) * .62); a *= smooth(1.5, 1.35, np.abs(x)); f_ = np.clip(-y, 0, 1.2)  # f_: how far the light has come out of the door
    D_ = catmull(np.c_[np.array([(-.40, .22), (-.47, -.20), (-.55, -.58), (-.44, -.84), (-.20, -1.00), (0, -1.09), (.20, -1.00), (.44, -.84), (.55, -.58), (.47, -.20), (.40, .22), (-.40, .22)]), np.zeros(12)], 40)[:-1, :2]; dd = poly(x.ravel(), y.ravel(), D_).reshape(Z, Z); so = .012 + .050 * f_; door = smooth(so, -so, dd); frame = smooth(.012 + so * .5, .004, np.abs(dd + .055 + .02 * f_)) * .30
    H_ = catmull(np.c_[np.array([(-.13, .20), (-.15, -.18), (-.10, -.40), (-.115, -.52), (-.20, -.80), (-.17, -.86), (-.05, -.62), (.05, -.62), (.17, -.86), (.20, -.80), (.115, -.52), (.10, -.40), (.15, -.18), (.13, .20), (-.13, .20)]), np.zeros(15)], 30)[:-1, :2]; hd = poly(x.ravel(), y.ravel(), H_).reshape(Z, Z); host = smooth(so * 1.1, -so * 1.1, hd) * .80; g = door * (1 - frame) * (1 - host) * lerp(1., .62, smooth(0, 1.1, f_)) * (.92 + .16 * n1); halo_ = np.exp(-(np.maximum(dd, 0) / .16) ** 1.5) * .22 * (1 - door)
    c = np.ones((Z, Z, 3)) * X('#0c0412'); c = mix(c, X('#5a3220'), host * door); c = mix(c, mix(X('#ffd48c'), X('#f0a048'), smooth(.1, 1.1, f_)), np.clip(g + halo_ * 2, 0, 1)); em = X('#ffb24e') * (g * .62 + halo_ * .30)[..., None]; a = np.maximum(a * (1 - door), np.maximum(door * (.80 - .10 * g), halo_)) / .78 * .86; u_ = unit(V(-.30, 0, -1.)); s_ = V(-u_[2], 0, u_[0]); vv, uv = [], []
    for i in range(5):
        for k in range(5): p, q = k / 4, i / 4; vv.append(V(0, .006, .02) + s_ * (p * 3. - 1.5) * .92 + u_ * (q * 2. - 1.12) * .92); uv.append((p, q))
    f = np.array([z for i in range(4) for k in range(4) for z in ([i * 5 + k, (i + 1) * 5 + k, i * 5 + k + 1], [i * 5 + k + 1, (i + 1) * 5 + k, (i + 1) * 5 + k + 1])]); vv = np.array(vv); f = f if np.cross(vv[f[0, 1]] - vv[f[0, 0]], vv[f[0, 2]] - vv[f[0, 0]])[1] > 0 else f[:, ::-1]
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='bigshade', v=vv, n=np.tile(V(0, 1., 0), (len(vv), 1)), uv=np.array(uv), f=f, w=one(len(vv), 'perch'), color=Image.fromarray(np.dstack([np.asarray(im(c)), (a.clip(0, 1) * .78 * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(em), rough=1., double=True, blend=True, groups=[(0, len(f))])
B('perch', 'root', (0, 0, 0))
K.extra = [bigshade, heart, smoke, guests]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one, 512) for g in K.extra], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('smoke', 'guests', 'bigshade'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ============================================================ pose: a small bow, and one wing opened a little further than the other: this way, please
K.pose = dict(hips=[0, 0, 0], spine=[.02, 0, 0], chest=[.04, .05, .02], neck=[.05, .10, 0], head=[.05, .16, .07], waR=[0, -.10, .04], wbR=[0, -.06, .02], wcR=[0, -.10, .0], waL=[0, .06, .05], wbL=[0, .02, -.04], wcL=[0, .04, -.05], earR=[.04, 0, -.03], earL=[-.05, .15, .06], tail0=[.05, 0, .02], tail1=[.05, .10, .05], tail2=[0, .15, .08], baR=[-.05, 0, 0], baL=[.10, 0, 0])
# ============================================================ magic for the game: smoke and hem flow, small wisps let go of the coat, the steps leave embers of candlelight
from wonder import wonder
_sm = cKDTree(np.abs(np.vstack([q[0] for q in SM])) * V(1, 0, 0) + np.vstack([q[0] for q in SM]) * V(0, 1, 1)); _st = np.concatenate([q[2][:, 1] for q in SM])
def smk_(a, b_, k=1.):
    def f(A_, N, q, P): d, i = _sm.query(A_); return k * (d < .004) * smooth(a, b_, _st[i]), '#000000', 0.
    return f
wonder(K, shed=[smk_(.45, .8)], into='smoke', flow=[smk_(.1, .9, .8)], trace='embers', colors=['#1d0a1c', '#9a2262', '#ffb088'], power='orb', reach=.22)
if __name__ == '__main__': K.save(tris=34000)
