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
WING = os.environ.get('WING', 'A')  # three designs for the wings: A ruby heartbeat, B red moon, C night call
# ============================================================ wing silk: my own membrane with two faces, folds and a torn hem
class Bat(Beast):
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e
    silks = []
    def silk(s, curves, bones, out, cols=28, rows=14, seed=3, sag=.05, plain=(), skip=(), bay=None, rag=.08):
        """curves: ribs from the arm to the hem. out: for every panel the direction the outside looks. The hem between two ribs is torn into pointed tatters."""
        C = [catmull(np.array(q, float), 60) for q in curves]; r = np.random.default_rng(seed); V_, U_, T_, H_, W_, F_ = [], [], [], [], [], []; base = 0; tt = np.linspace(0, 1, 60); t = np.linspace(0, 1, rows) ** .85
        at_ = lambda c, q: np.stack([np.interp(q, tt, c[:, a]) for a in range(3)], -1)
        for i in range(len(C) - 1):
            if i in skip: continue
            k = np.linspace(0, 1, cols + 1); e = np.ones(cols + 1); cut = [0]
            while cut[-1] < cols: cut.append(cut[-1] + int(r.integers(4, 7)))
            cut = np.round(np.array(cut) * cols / cut[-1]).astype(int); tip = 1 - (.10 if bay is None else bay[i]) * np.sin(np.pi * k[cut]) ** .72 + rag / .08 * r.uniform(-.035, .045, len(cut)) * (np.arange(len(cut)) % len(cut) > 0); tip[0] = tip[-1] = 1.
            for u0, u1, y0, y1 in zip(cut[:-1], cut[1:], tip[:-1], tip[1:]):  # an arch between two points; its top sits off the middle, some tear deep
                dp = rag / .08 * (r.uniform(.055, .10) if r.random() > .34 else r.uniform(.11, .16)); c0 = r.uniform(.35, .65)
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
    """a real bat wing: thin skin between the fingers, fine folds, dark along the bones. The light that shines through it is the power"""
    n = len(P); k = u % 1; pan = np.floor(u).astype(int); rib = np.minimum(k, 1 - k); out = side > 0; x, y = np.abs(P[:, 0]), P[:, 1]; d = np.linalg.norm(P - OC, axis=1); N3 = lambda a, b_, c_, f=1., o=3: noise3(np.stack([a, b_, c_], 1), f, o) - .5
    thin = np.clip(np.sin(np.pi * k), 0, 1) ** .55; nz = N3(x * 3, y * 3, side * 2.); fold = np.sin(h * 62 + 5 * N3(u * 2.2, t * 2, side) + 3 * np.sin(k * 3.14)) * smooth(.12, .45, h) * thin; hair = N3(u * 40, t * 2.4, side * 2., 1., 2); hem = smooth(.955, .985, h); hm = .0011 * fold + .0008 * hair; dark = 1 - .62 * smooth(.085, .0, rib)
    if WING == 'A':
        c = ramp(['#8a1440', '#6a1450', '#421664', '#271458', '#1a1146', '#150e38'], np.clip((d - .10) / 1.45 + .16 * nz, 0, 1)); c = c * ((.74 + .34 * thin) * dark * (1 + .16 * fold + .30 * hair))[:, None]; m, g = VEIN(x, y); beat = .50 + .95 * np.exp(-((d - .52) / .13) ** 2) + .85 * np.exp(-((d - 1.18) / .15) ** 2); on = np.clip(m * 1.15, 0, 1); gl = np.clip(g, 0, 1); f_ = np.where(out, .55, 1.)
        c = mix(c, X('#c01c4c'), gl * .55 * f_); c = mix(c, mix(X('#ff3458'), X('#ffb0b4'), np.clip(beat - .7, 0, 1) * m), on * f_); em = c * (.20 + .30 * thin * np.exp(-d / .8))[:, None] + X('#ff2a54') * (np.clip(g * .34 * beat, 0, 1) * f_)[:, None] + X('#ff6a7c') * (on * beat * .62 * f_)[:, None]; rim2 = smooth(.976, .992, h); c = mix(c, X('#a82452'), rim2 * .6); em = em + X('#ff3a60') * (rim2 * .12)[:, None]
    elif WING == 'B':
        cx, cy, Rm = .0, 1.02, .98; q = np.hypot(x - cx, y - cy) / Rm; ins = smooth(1.006, .992, q); X3 = P[:, 0]; c = ramp(['#0c0820', '#150d30', '#1f1444', '#33195a', '#5a1c5c'], np.clip(np.exp(-np.maximum(q - 1, 0) / .16) * .95 + .10 * nz, 0, 1)); lim = np.sqrt(np.clip(1 - q ** 2, 0, 1)); mar = N3(X3 * 1.5 + 4, y * 1.5, 0 * x, 1., 4); fine = N3(X3 * 9, y * 9, 0 * x, 1., 3); mc = ramp(['#2c0a30', '#5c1238', '#961f3c', '#cc3e44', '#ee7a5e'], np.clip(.20 + .34 * lim ** .7 + 1.55 * mar + .45 * fine + .22 * smooth(.2, 1.8, y), 0, 1))
        for a, b_, r_ in MOONS: ex, ey = (X3 - a) / r_, (y - b_) / r_; e_ = np.hypot(ex, ey) + .25 * fine; lt = np.clip((ex * -.45 + ey * -.9), -1, 1); mc = mc * (1 - .20 * smooth(1.05, .5, e_) + .22 * smooth(.5, .95, e_) * smooth(1.12, .98, e_) * lt)[:, None]; mc = mix(mc, X('#ff9c7c'), smooth(.88, 1.0, e_) * smooth(1.30, 1.04, e_) * np.clip(-lt, 0, 1) * .16)
        c = mix(c, mc, ins); cl = N3(X3 * 1.1 + .6 * N3(X3 * 2, y * 5, 0 * x), y * 6.5, 0 * x + 7, 1., 4); band = smooth(.02, .17, cl + .10 * np.exp(-((y - .52) / .22) ** 2) + .06 * np.exp(-((y - 1.42) / .10) ** 2) - .04); c = mix(c, mix(X('#1a1038'), X('#6a2658'), np.clip(np.exp(-((cl - .06) / .05) ** 2), 0, 1) * ins), band * .80); c = c * ((.84 + .20 * thin) * (1 - .5 * smooth(.05, .0, rib)) * (1 + .10 * fold + .14 * hair))[:, None]; em = c * (ins * (1 - band * .75) * .40 + .14 + .30 * np.exp(-np.maximum(q - 1, 0) / .10) * (1 - ins))[:, None]
        for a, b_, r_ in STARS: e_ = np.hypot(x - a, y - b_); s_ = np.exp(-(e_ / r_) ** 2) * (1 - ins); c = mix(c, X('#ffe6ee'), np.clip(s_ * 1.4, 0, 1)); em = em + X('#f0c8ff') * s_[:, None]
        c = mix(c, X('#8a2a58'), hem * .6); em = em * np.where(out, .5, 1.)[:, None]
    else:
        c = ramp(['#4a1350', '#331458', '#22124e', '#170f3e', '#120c32'], np.clip((d - .10) / 1.4 + .14 * nz, 0, 1)); st = (k * 9) % 1; string = smooth(.30, .0, np.abs(st - .5)) * smooth(.03, .10, rib); hm = hm + .0022 * string; dd = d + .010 * np.cos(st * 6.283) + .012 * N3(x * 4, y * 4, 0 * x); L_ = np.zeros(n); tr = np.zeros(n); hue = np.zeros((n, 3))
        for i, r_ in enumerate((.27, .43, .62, .84, 1.09, 1.37, 1.68)):
            a_ = 1 - .085 * i; w_ = .0072 + .0013 * i; l_ = np.exp(-((dd - r_) / w_) ** 2) + .55 * np.exp(-((dd - r_ + .030 + .004 * i) / (w_ * .8)) ** 2) + .28 * np.exp(-((dd - r_ + .056 + .008 * i) / (w_ * .7)) ** 2); t_ = np.where(dd < r_, np.exp(-(r_ - dd) / (.050 + .012 * i)), np.exp(-((dd - r_) / .012) ** 2)); L_ += l_ * a_; tr += t_ * a_; hue += (X('#ff2f5a') if i % 2 == 0 else X('#9a5aff'))[None] * ((l_ + t_) * a_)[:, None]
        hue = hue / np.maximum(hue.max(1, keepdims=True), 1e-6); c = c * ((.76 + .32 * thin) * dark * (1 + .16 * fold + .20 * hair) * (1 + .55 * string))[:, None]; f_ = np.where(out, .5, 1.); gl = np.clip(tr * (.36 + .60 * string), 0, 1) * f_; on = np.clip(L_, 0, 1) * f_; c = mix(c, hue * .75, gl * .75); c = mix(c, mix(hue, V(1, .9, .95), .35), on * .92); em = c * .20 + hue * (gl * .40 + on * .60)[:, None]; c = mix(c, X('#8a3a8a'), hem * .6)
    return c, hm, np.where(out, .62, .55), em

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
K.pal('rib', ['#1c1226', '#2c1840', '#46225a', '#6a3070'], rough=.45); K.pal('earin', ['#2c0a18', '#7a2a44', '#b0586c', '#8a3450', '#471a30'], rings=11, rim='#24141f', rib='#4e162e', rimw=.07); K.pal('earout', ['#1a121d', '#21152a', '#2c1a36'], rim='#5c2040', rimw=.08)
rg = np.random.default_rng(7); K.pal('tails', ['#1d1124', '#4a1438', '#a02a5c'], rim='#e0608a', barbs=.5, rimw=.05, glow=(0, .18)); K.pal('coat', ['#140e18', '#221629', '#3a2540'], rim='#54365a', barbs=.5, rimw=.05); K.pal('breast', ['#1a111d', '#332036', '#5a3a58'], rim='#7a5074', barbs=.5, rimw=.05); K.pal('ruby', ['#4a0818', '#c01238', '#ff4a66'], glow=(.25, .80), rough=.4)
K.pal('colO', ['#0f0a13', '#1d1324', '#3a2440'], rim='#6a4468', rib='#171019', barbs=.45, rimw=.06); K.pal('colI', ['#2e0612', '#560c20', '#84203a'], rim='#c04a62', rib='#3a0818', barbs=.45, rimw=.05)
if WING == 'B': K.pal('earin', ['#1c0a24', '#5a2048', '#a0405a', '#7a2a48', '#401a34'], rings=11, rim='#ff6a5c', rib='#4e162e', rimw=.09); K.pal('colO', ['#0f0a13', '#1d1324', '#3a2440'], rim='#d84a50', rib='#171019', barbs=.45, rimw=.06)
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
FI = [catmull([W, V(.890, 1.850, .000), V(1.190, 1.900, .040), V(1.470, 1.770, .090), V(1.665, 1.500, .135)], 9), catmull([W, V(.910, 1.560, .010), V(1.180, 1.360, .070), V(1.400, 1.060, .125), V(1.525, .700, .165)], 9), catmull([W, V(.795, 1.260, -.030), V(.965, .880, .050), V(1.075, .500, .125), V(1.100, .130, .175)], 9), catmull([W, V(.640, 1.160, -.075), V(.670, .740, -.030), V(.675, .370, .040), V(.635, .070, .095)], 9)]
BAY = [0, 0, .36, .34, .27, .24, .20, .10]  # how deep the hem swings in between two fingers: long pointed bays
for i, q in enumerate(FI):
    K.hard2(list(q), np.array([.0265, .0180, .0150, .0205, .0135, .0175, .0105, .0075]) * (1.08, 1., .95, .88)[i], 'rib', 'wcR', n=44, seg=10); d = unit(q[-1] - q[-2]); c_ = unit(V(-.55, -.55, .25) if i < 2 else V(-.6, .1, .75)); p = q[-1]
    K.hard2([p - d * .030, p + d * .012, p + d * .046 + c_ * .010, p + d * .066 + c_ * .036], [.0085, .0128, .0085, .0008], 'claw', 'wcR', n=14, seg=9)
MID = [E, V(.385, .98, -.145), V(.365, .66, -.125), V(.345, .40, -.085), V(.320, .185, -.050)]; RT = [A + V(-.02, -.02, -.02), V(.135, 1.00, -.10), V(.125, .84, -.13), V(.110, .50, -.18), V(.100, .20, -.24)]
for i, y, z in ((0, 1.17, -.02), (1, 1.00, -.04), (2, .90, -.05)): p, n = K.hit(V(0, y, z), V(1, .10, -.35), .5); RT[i] = p - n * .015
S0 = V(.108, 1.300, .010); LEAD = [S0, lerp(S0, W, .33) + V(.015, -.040, -.050), lerp(S0, W, .67) + V(.020, -.045, -.045), W + V(-.012, .004, .006)]; ARM = [A, lerp(A, E, .5), E, lerp(E, W, .33), lerp(E, W, .66), W]
K.silk([LEAD, ARM] + FI + [MID, RT], [[('chest', ((0, 1), (.5, .4), (1, 0))), ('wbR', ((0, 0), (.5, .6), (1, 1)))], [('waR', ((0, 1), (.36, 1), (.44, 0), (1, 0))), ('wbR', ((0, 0), (.36, 0), (.44, 1), (1, 1)))], 'wcR', 'wcR', 'wcR', 'wcR', [('waR', ((0, 1), (.2, .5), (1, .2))), ('wbR', ((0, 0), (.2, .5), (1, .8)))], [('chest', ((0, 1), (.3, 1), (.6, .2), (1, 0))), ('hips', ((0, 0), (.3, 0), (.6, .8), (1, 1)))]], [(0, .3, -1), (0, 0, -1), (.5, .1, -1), (.4, .1, -1), (.2, .1, -1), (0, .1, -1), (0, .1, -1)], cols=26, rows=20, sag=.045, plain=(0,), skip=(1,), bay=BAY, rag=.020)
def veins():
    """the way of the heartbeat: from the heart along the arm into every finger, with branches into the skin. Drawn once in the plane of the open right wing"""
    from PIL import ImageDraw
    from scipy.ndimage import gaussian_filter, map_coordinates
    Q = 1500; im = Image.new('L', (int(1.80 * Q), int(2.10 * Q)), 0); dr = ImageDraw.Draw(im); r = np.random.default_rng(12)
    def line(C, w0, w1, a0=255, a1=150):
        for i in range(len(C) - 1): u = i / max(1, len(C) - 2); w = lerp(w0, w1, u) * Q; dr.line([tuple(C[i][:2] * Q), tuple(C[i + 1][:2] * Q)], fill=int(max(im.getpixel(tuple(np.clip((C[i][:2] * Q).astype(int), 0, [im.width - 1, im.height - 1]).tolist())), lerp(a0, a1, u))), width=max(1, int(round(w)))); e = w / 2; dr.ellipse([C[i][0] * Q - e, C[i][1] * Q - e, C[i][0] * Q + e, C[i][1] * Q + e], fill=int(lerp(a0, a1, u)))
    def twig_(p, d, L_, w, dep, sg):
        m = max(5, int(L_ / .012)); C = [np.asarray(p, float)]; a = np.arctan2(d[1], d[0]); be = r.uniform(-.5, .5)
        for i in range(m): a += r.normal(0, .055) + be / m; C.append(C[-1] + np.array([np.cos(a), np.sin(a)]) * L_ / m)
        line(C, w, w * .38, 255 if dep < 1 else 215, 110)
        if dep < 2 + (L_ > .20):
            nx_ = r.uniform(.22, .36); 
            while nx_ < .92: i = int(nx_ * m); t = C[min(i + 1, m)] - C[i]; b_ = np.arctan2(t[1], t[0]) + sg * r.uniform(.55, .95); twig_(C[i], (np.cos(b_), np.sin(b_)), L_ * r.uniform(.34, .58) * (1.1 - .5 * nx_), max(w * .62 * (1 - .4 * nx_), .0018), dep + 1, -sg); sg = -sg; nx_ += r.uniform(.22, .34)
    c2 = lambda P_, m=60: catmull(np.array([V(*q) for q in P_]), m)[:, :2]; trunk = c2([V(.090, 1.075, 0), V(.20, 1.085, 0), V(.33, 1.150, 0), V(.425, 1.250, 0), V(.530, 1.450, 0), W + V(-.010, -.045, 0)]); line(trunk, .0135, .0105)
    for i, q in enumerate(FI):  # one vessel along every finger, on its inner side
        C = catmull(np.array(q), 70)[:, :2]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N_ = np.stack([T[:, 1], -T[:, 0]], 1); tt = np.linspace(0, 1, len(C)); C = C + N_ * ((.027 + .010 * np.sin(tt * 11 + i)) * smooth(0, .10, tt) * smooth(1.02, .9, tt))[:, None]; C[0] = trunk[-1]; line(C, .0100, .0034, 255, 220); sg = 1
        for u in np.linspace(.13, .90, 9): j = int(u * (len(C) - 1)); a = np.arctan2(T[j][1], T[j][0]) + (-sg) * r.uniform(.50, .80); twig_(C[j], (np.cos(a), np.sin(a)), (.36 if sg > 0 else .29) * (1.12 - .55 * u) * r.uniform(.85, 1.15) * (1, 1, .85, .7)[i], .0052 * (1.1 - .5 * u), 1, sg); sg = -sg
    for i0, tgt in ((14, MID), (6, RT)): C = c2([V(*trunk[i0], 0)] + [V(*q) + V(-.018, 0, 0) for q in tgt[1:4]]); line(C, .0080, .0026, 255, 200); [twig_(C[j], (np.cos(-1.57 + s_ * .7), np.sin(-1.57 + s_ * .7)), .15, .0040, 2, s_) for j, s_ in ((14, 1), (22, -1), (30, 1), (38, -1), (46, 1))]
    A_ = np.asarray(im, float) / 255; core = gaussian_filter(A_, 1.1); g = np.clip(gaussian_filter(A_, 11) * 1.7, 0, 1) * .75 + np.clip(gaussian_filter(A_, 42) * 2.2, 0, 1) * .45
    return lambda x, y: [map_coordinates(q, [np.clip(y * Q, 0, im.height - 1.01), np.clip(x * Q, 0, im.width - 1.01)], order=1) for q in (core, g)]
VEIN = veins() if WING == 'A' else None
_r = np.random.default_rng(21); MOONS = [(-.62, 1.30, .115), (.58, 1.12, .150), (-.46, .74, .090), (.74, 1.46, .075), (-.80, 1.02, .070), (.42, .58, .110), (-.30, 1.52, .080), (.50, 1.62, .055), (.84, .92, .060), (-.62, .50, .065), (-.24, .42, .050), (.30, 1.36, .050), (-.52, 1.02, .040), (.68, .72, .038), (.36, .92, .085), (.22, .70, .045), (.52, 1.32, .036), (.80, 1.18, .042), (.60, .42, .040), (.44, .78, .030), (.28, 1.12, .034)]; STARS = [(1.26, 1.72, .0060), (1.40, 1.44, .0085), (1.10, 1.80, .0045), (1.34, 1.18, .0050), (1.46, 1.02, .0065), (1.24, .60, .0055), (1.52, 1.60, .0045), (1.08, .36, .0060)]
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
GEM = []
def gem(c, d, L_, r_, bone, seed=0, k=6):
    """a small cut ruby: a long crystal with a girdle, every facet flat"""
    c, d = V(*c), unit(V(*d)); Q = align(d); a = np.arange(k) / k * 6.283 + seed; ring_ = lambda y, q: [c + Q @ V(np.cos(w) * r_ * q, y * L_, np.sin(w) * r_ * q) for w in a]; A_, B_ = ring_(-.14, 1.), ring_(.12, .92); lo, hi = c - d * L_ * .5, c + d * L_ * .5
    for i in range(k):
        j = (i + 1) % k
        for t in ((lo, A_[i], A_[j]), (A_[i], B_[i], B_[j]), (A_[i], B_[j], A_[j]), (B_[i], hi, B_[j])): t = np.array(t); n = unit(np.cross(t[1] - t[0], t[2] - t[0])); f_ = n @ (t.mean(0) - c) > 0; GEM.append((t if f_ else t[::-1], n if f_ else -n, bone, ((i * 37 + int(seed * 10) * 17) % 11) / 10.))
def gems(bn, bi, one, S):
    v = np.vstack([q[0] for q in GEM]); n = np.repeat(np.array([q[1] for q in GEM]), 3, 0); fi = np.array([q[1] for q in GEM]); q = np.clip(.40 + .34 * fi[:, 1] + .20 * fi[:, 2] + .34 * (np.array([q[3] for q in GEM]) - .5), .02, .98); im = np.tile(ramp(['#4a0a30', '#a8103c', '#f02a50', '#ff7a86', '#ffe0dc'], np.linspace(0, 1, 128))[None], (8, 1, 1)); f_ = lambda a: Image.fromarray((srgb(a.clip(0, 1)) * 255 + .5).astype(np.uint8))
    return dict(name='gems', v=v, n=n, uv=np.c_[np.repeat(q, 3), np.full(len(v), .5)], f=np.arange(len(v)).reshape(-1, 3), w=np.vstack([one(3, q[2]) for q in GEM]), color=f_(im), emit=f_(im * .60), rough=.25)
def rings(bn, bi, one, S):
    """the call stands in the air: three waves, each larger and paler. They leave the face free"""
    vv, nn, uv, ff, ww, gr, o = [], [], [], [], [], [], 0; m = 97; HL = 512; W_ = 64
    for i, (r0, z, wd, tl) in enumerate(((.40, .36, .050, .10), (.74, .52, .062, .06), (1.16, .64, .074, .02))):
        a = np.linspace(0, 2 * np.pi, m); c = OC + V(0, .02 * i, z); wob = 1 + .012 * np.sin(a * 14 + i)
        for q in range(m):
            for e_ in (-1, 1): r_ = r0 * wob[q] + e_ * wd * .5; vv.append(c + V(np.sin(a[q]) * r_, np.cos(a[q]) * r_ * .94, -np.cos(a[q]) * r_ * tl - .10 * (abs(np.sin(a[q])) * r_) ** 2)); nn.append(V(0, 0, 1)); uv.append(((e_ * .47 + .5 + i) / 3, a[q] / 6.2832 * .998 + .001))
        f = np.array([z_ for q in range(m - 1) for z_ in ([q * 2, q * 2 + 2, q * 2 + 1], [q * 2 + 1, q * 2 + 2, q * 2 + 3])]); gr.append((sum(map(len, ff)), sum(map(len, ff)) + len(f))); ff.append(f + o); ww.append(one(2 * m, f'veil{i}')); o += 2 * m
    y, x = np.mgrid[0:HL, 0:W_ * 3]; j = x // W_; u = (x % W_ + .5) / W_; a = (y + .5) / HL * 6.2832; L_ = np.exp(-((u - .80) / .055) ** 2) + .55 * np.exp(-((u - .55) / .045) ** 2) + .28 * np.exp(-((u - .32) / .04) ** 2); hz = np.exp(-np.abs(u - .72) / .16) * .28 * (u < .95); up = np.abs((a + np.pi) % 6.2832 - np.pi); free = np.where(j == 0, smooth(.35, .8, up), np.where(j == 1, smooth(.30, .62, up), smooth(.22, .5, up))); n1 = noise3(np.stack([np.cos(a) * 1.6 + j * 5, np.sin(a) * 1.6, j * 2. + 0 * a], -1).reshape(-1, 3), 1., 3).reshape(HL, W_ * 3); al = np.clip(L_ + hz, 0, 1) * free * np.array([.95, .74, .52])[j] * (.55 + .8 * smooth(.35, .6, n1)); c = np.stack([X('#ff4a6e'), X('#b07aff'), X('#ffc0dc')])[j]; c = mix(c, V(1, .94, 1.), (L_ > .75) * .35)
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='rings', v=np.array(vv), n=np.array(nn), uv=np.array(uv), f=np.vstack(ff), w=np.vstack(ww), color=Image.fromarray(np.dstack([np.asarray(im(c)), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(c * .8), rough=.9, double=True, blend=True, groups=gr)
K.extra = [heart]
if WING == 'A':
    for i, q in enumerate(FI): d = unit(q[-1] - q[-2]); [gem((q[-1] + d * .080) * V(s_, 1, 1), d * V(s_, 1, 1) + V(0, -.15, 0), (.105, .098, .088, .076)[i], (.0190, .0175, .0160, .0140)[i], 'wcR' if s_ > 0 else 'wcL', i) for s_ in (1, -1)]
    rs = np.random.default_rng(5); AN = np.radians([34, 45, 56, 67.5, 79, 90.5, 102, 113, 124, 135, 146])
    for i in range(3): B(f'veil{i}', 'chest', V((.75, 0, -.75)[i], (2.0, 2.3, 2.0)[i], -.12))
    for i, a in enumerate(AN): p = V(1.12 * np.cos(a), 1.36 + 1.02 * np.sin(a) + rs.uniform(-.02, .02), -.13 + rs.uniform(-.05, .05)); L_ = (.075, .115, .090, .150, .105, .135, .100, .155, .085, .120, .070)[i]; gem(p, V(np.cos(a) + rs.uniform(-.15, .15), np.sin(a), rs.uniform(-.2, .2)), L_, L_ * .185, f'veil{0 if i < 4 else 1 if i < 7 else 2}', i + .3)
    K.extra.append(gems)
if WING == 'C':
    for i in range(3): B(f'veil{i}', 'chest', OC + V(0, 0, (.36, .52, .64)[i]))
    K.extra.append(rings)
_wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one, 512) for g in K.extra], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] == 'rings': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ============================================================ pose: a small bow, and one wing opened a little further than the other: this way, please
K.pose = dict(hips=[0, 0, 0], spine=[.02, 0, 0], chest=[.04, .05, .02], neck=[.05, .10, 0], head=[.05, .16, .07], waR=[0, -.10, .04], wbR=[0, -.06, .02], wcR=[0, -.10, .0], waL=[0, .06, .05], wbL=[0, .02, -.04], wcL=[0, .04, -.05], earR=[.04, 0, -.03], earL=[-.05, .15, .06], tail0=[.05, 0, .02], tail1=[.05, .10, .05], tail2=[0, .15, .08], baR=[-.05, 0, 0], baL=[.10, 0, 0])
# ============================================================ magic for the game: smoke and hem flow, small wisps let go of the coat, the steps leave embers of candlelight
from wonder import wonder
wonder(K, flow=['tails'], trace='light', colors=['#140e38', '#7a2a9a', '#ff6a86'], power='orb', reach=.22)
if __name__ == '__main__': K.save(tris=34000)
