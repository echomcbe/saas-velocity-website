"""DARK 2. RUBISTRELLE, the vampire bat who receives you like a countess at the opera.
One idea: a small, proud bat of the caves who wears her own wings as an opera cloak: black outside, wine-red silk inside, closed at the throat by a ruby that beats like a heart.
Real vampire bat: the only bat that walks. She crouches on the wrists and long thumbs of her folded wings and on her hind feet, knees out, body high in front; short face, leaf nose, two small razor teeth.
Famous feature, exaggerated: the wings, long enough to trail on the floor like a cloak; second, the listening ears with their fine ridges.
Ring: the tall collar of standing fur closes in a ring round her neck, and the ruby fur patch at the throat is its clasp.
Habitat: caves and night (black coat, dark-adapted eyes with a ruby ring, ears that see by sound); drinks blood politely (ruby, wine).
Motif: the pointed arch (finger ribs, torn hem, collar points, ears, leaf nose).
Colour: 60 black plum, 30 wine red, 10 ruby light (eyes and throat)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
GLOW = '#8a2038'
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
# ============================================================ wing silk: my own membrane with two faces (black outside, wine inside), folds and a torn hem
class Bat(Beast):
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e  # the highlight is painted; a glossy shell would lay a grey patch over the dark part of the eye
    silks = []
    def silk(s, curves, bones, out, cols=28, rows=14, seed=3, sag=.05, plain=(), skip=()):
        """curves: ribs from the arm to the hem. out: for every panel the direction the outside looks. The hem between two ribs is torn into pointed tatters."""
        C = [catmull(np.array(q, float), 60) for q in curves]; r = np.random.default_rng(seed); V_, U_, T_, H_, W_, F_ = [], [], [], [], [], []; base = 0; tt = np.linspace(0, 1, 60); t = np.linspace(0, 1, rows) ** .85
        at_ = lambda c, q: np.stack([np.interp(q, tt, c[:, a]) for a in range(3)], -1)
        for i in range(len(C) - 1):
            if i in skip: continue
            k = np.linspace(0, 1, cols + 1); e = np.ones(cols + 1); cut = [0]
            while cut[-1] < cols: cut.append(cut[-1] + int(r.integers(4, 7)))
            cut = np.round(np.array(cut) * cols / cut[-1]).astype(int); tip = 1 - .10 * np.sin(np.pi * k[cut]) ** .7 + r.uniform(-.035, .045, len(cut)) * (np.arange(len(cut)) % len(cut) > 0); tip[0] = tip[-1] = 1.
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
    """Outside: black plum silk with a soft sheen, darker at the arm, a frayed wine edge. Inside: wine red, lit between the ribs, with the fine veins of a real wing."""
    n = len(P); k = u % 1; rib = np.minimum(k, 1 - k); out = side > 0; thread = noise3(np.stack([u * 34, t * 2.2, side], 1), 1., 2) - .5; cloud = noise3(np.stack([u * 2.4, t * 3., side * 3], 1), 1., 3) - .5
    a = np.abs(noise3(np.stack([u * 3.2 + .35 * np.sin(t * 7), t * 3.4, side * 5 + 2], 1), 1., 3) - .5) * 2; a2 = np.abs(noise3(np.stack([u * 7., t * 7.5, side * 9], 1), 1., 2) - .5) * 2; vein = np.maximum(smooth(.075, .02, a), .55 * smooth(.07, .02, a2)) * smooth(1., .75, h) * smooth(.0, .14, t)
    edge = smooth(.965, .985, h); c1 = ramp(['#17101c', '#1d1324', '#2a1430', '#3b1230'], t); c1 = c1 * (1 + .55 * thread + .5 * cloud)[:, None] * (1 - .35 * smooth(.10, .0, rib))[:, None]; c1 = mix(c1, X('#4d1f4a'), .30 * smooth(.25, .5, rib) * smooth(.15, .6, t)); c1 = mix(c1, X('#0f0a13'), vein * .5); c1 = mix(c1, X('#8c1c3e'), edge * .85)
    c2 = ramp(['#3a0818', '#6a0e28', '#8f1535', '#640e28', '#33081a'], t); c2 = c2 * (1 + .40 * thread + .45 * cloud)[:, None] * (1 - .55 * smooth(.16, .0, rib))[:, None]; c2 = mix(c2, X('#3a0616'), vein * .75); c2 = mix(c2, X('#b82c50'), edge * .8)
    c = np.where(out[:, None], c1, c2); em = np.where(out[:, None], 0., c2 * .10); hm = np.where(out, 1., -1.) * 0 + .0009 * thread + .0016 * vein; return c, hm, np.full(n, .50), em
K = Bat('dark_02'); b = K.b; K.alive = .08; K.shade = (.50, .42, .56)
# ============================================================ skeleton and body: chest high, hips low, slender
H = .62; K.H = H; K.S = .9; K.L = .3; hc = V(0, .985, .37); K.hc = hc; B = b.bone
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .40, -.28]); B('spine', 'hips', [0, .48, -.12]); B('chest', 'spine', [0, .60, .02]); B('neck', 'chest', [0, .77, .17]); B('head', 'neck', hc + V(0, -.10, -.10) * H); B('jaw', 'head', hc + V(0, -.08, .02) * H)
K.nk = [V(0, .74, .14), V(0, .86, .25)]; K.nb = K.nk[0]
b.ell('chest', [0, .635, .06], [.172, .175, .190], .08, rot(-20)); b.ell('chest', [.070, .600, .165], [.082, .115, .066], .05, rot(-20, 12)); b.ell('chest', [.112, .715, .02], [.080, .080, .120], .06)
b.cap('spine', [0, .575, -.02], [0, .440, -.26], .142, .110, .10); b.ell('hips', [0, .415, -.300], [.122, .108, .125], .08); b.chain(['neck', 'neck'], [V(0, .73, .11), V(0, .85, .23), V(0, .93, .30)], [.130, .112, .105], .08)
# hind legs: thigh out to the side, knee high, thin shin, long hooked toes
h0, h1, h2, h3 = V(.080, .405, -.30), V(.275, .400, -.185), V(.235, .092, -.355), V(.243, .034, -.275); K.pair('ba', 'hips', h0); K.pair('bb', 'ba', h1); K.pair('bc', 'bb', h2)
b.cap('baR', h0, h1, .060, .034, .05); b.ell('baR', lerp(h0, h1, .45) + V(0, .012, -.012), [.046, .046, .110], .045, align(h1 - h0) @ rot(90)); b.ell('bbR', h1, [.034, .036, .034], .03); b.cap('bbR', h1, h2, .029, .015, .03); b.ell('bbR', lerp(h1, h2, .28) + V(0, 0, -.012), [.032, .100, .036], .03, align(h2 - h1)); b.ell('bcR', h2, [.021, .024, .024], .02); b.cap('bcR', h2, h3, .019, .024, .02)
for i, a in enumerate(np.radians([-24, -11, 1, 13, 27])): d = V(np.sin(a + .20), 0, np.cos(a + .20)); p = h3 + V(np.sin(a) * .030, -.010, .006); L_ = (.080, .098, .104, .098, .080)[i]; q = p + d * L_ * .5 + V(0, .012, 0); e = p + d * L_ - V(0, .004, 0); b.cap('bcR', p, q, .0125, .0105, .010); b.cap('bcR', q, e, .0105, .0085, .006); K.claws.append(('bcR', e, unit(d + V(0, -.10, 0)), .74))
# wing arm: strong shoulder, long clean forearm, wrist on the floor, the long thumb of a walking bat
A, E, W = V(.160, .715, .055), V(.420, .800, -.225), V(.425, .085, .345); K.pair('wa', 'chest', A); K.pair('wb', 'wa', E); K.pair('wc', 'wb', W)
b.cap('waR', A, E, .058, .036, .06); b.ell('waR', lerp(A, E, .30) + V(0, .006, 0), [.060, .125, .066], .05, align(E - A)); b.ell('wbR', E, [.034, .036, .036], .025); b.cap('wbR', E, W, .033, .0195, .03); b.ell('wbR', lerp(E, W, .20) + V(0, 0, .006), [.036, .155, .046], .035, align(W - E)); b.ell('wcR', W, [.026, .030, .028], .02)
b.ell('wcR', W + V(.003, -.050, .012), [.028, .024, .036], .025); t1, t2 = W + V(.010, -.052, .075), W + V(.022, -.061, .135); b.cap('wcR', W + V(0, -.02, .01), t1, .021, .0145, .02); b.ell('wcR', t1 + V(0, -.008, 0), [.018, .014, .022], .012); b.cap('wcR', t1 + V(0, .004, 0), t2, .0140, .0100, .010); K.claws.append(('wcR', t2, unit(V(.12, -.06, 1)), 1.15))
# ============================================================ head: short, pretty, clear planes
c, e = K._c, K._e; h = K.h
e('head', (0, .038, -.045), (.178, .178, .195), .06); e('head', (0, .110, .062), (.124, .090, .105), .06); e('head', (.112, -.048, .055), (.072, .088, .108), .06); e('head', (0, -.040, .170), (.074, .066, .100), .055); e('head', (.030, -.060, .236), (.036, .036, .044), .022); e('head', (0, -.018, .266), (.031, .030, .028), .018)
e('head', (.092, .124, .118), (.060, .024, .046), .06, rot(0, 0, 10)); e('jaw', (0, -.112, .060), (.088, .050, .110), .05); e('jaw', (0, -.112, .190), (.040, .030, .058), .035)
b.cut('head', h(.112, .034, .215), V(.058, .052, .040) * H, .024 * H); b.cut('head', h(.0165, -.024, .290), V(.0085, .0115, .020) * H, .004 * H, rot(0, 20, 24)); b.cut('head', h(0, -.062, .285), V(.0030, .030, .030) * H, .006 * H)
b.cut('jaw', h(0, -.094, .190), V(.060, .0036, .100) * H, .006 * H, rot(-12)); K.my = lambda P: K.hc[1] - .094 * H - np.tan(np.radians(-12)) * (P[:, 2] - K.hc[2] - .190 * H)
EYES['doe'] = [(-1.04, -.16), (-.72, .32), (-.12, .58), (.52, .54), (1.14, .50), (.98, .06), (.54, -.34), (-.10, -.52), (-.72, -.44)]
K.look('doe', at=(.103, .034, .165), look=(.50, .05, .86), size=.094, top='#8a0f2e', low='#ff4a68', tilt=5, slit=.72, tall=.76, iris=(.08, .0, .57), glow=.75, white='#1c0c16', lid=.009, lash='#08040a', pupil='#0b0408')
h = K.h; K.freeze()
# ============================================================ colours of the added parts
K.pal('claw', ['#2a1a24', '#7b6570', '#d9ccd0'], rough=.4); K.pal('fang', ['#d8c6c0', '#fff6ee'], rough=.3); K.pal('leafnose', ['#5a2238', '#8c3c52', '#b0606e'], rim='#c97e88', rib='#7a2f45', rimw=.10); K.pal('shoe', ['#a34a60', '#c06a78'])
K.pal('rib', ['#2a1828', '#2e1426', '#541a34', '#8a2444'], rough=.45); K.pal('earin', ['#2c0a18', '#7a2a44', '#b0586c', '#8a3450', '#471a30'], rings=11, rim='#24141f', rib='#4e162e', rimw=.07); K.pal('earout', ['#1a121d', '#21152a', '#2c1a36'], rim='#5c2040', rimw=.08)
K.pal('coat', ['#140e18', '#221629', '#3a2540'], rim='#54365a', barbs=.5, rimw=.05); K.pal('breast', ['#1a111d', '#332036', '#5a3a58'], rim='#7a5074', barbs=.5, rimw=.05); K.pal('ruby', ['#4a0818', '#c01238', '#ff4a66'], glow=(.25, .80), rough=.4)
K.pal('colO', ['#0f0a13', '#1d1324', '#3a2440'], rim='#6a4468', rib='#171019', barbs=.45, rimw=.06); K.pal('colI', ['#26070f', '#560d26', '#8c1c3c'], rim='#b8405c', rib='#6a1230', barbs=.45, rimw=.05)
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
bigear([(.105, .105, -.020), (.195, .310, -.010), (.320, .580, -.040), (.440, .850, -.140)], ([0, .10, .36, .62, .86, 1], [.075, .130, .210, .180, .078, .002]), ([0, .25, .6, 1], [2.3, 1.55, 1.2, .8]), (.42, .05, 1), 'earin', 'earout')
K.leaf(h(.118, .150, .040), (.15, 1, .10), (.3, 0, 1), .085, .017, 'leafnose', 'earR', 'leaf', -.10, .10, .25, m=9)
# ============================================================ nose leaf and horseshoe, fangs
def nleaf():
    m, kx = 16, 9; t = np.linspace(0, 1, m); C = catmull([h(0, .004, .284), h(0, .028, .281), h(0, .056, .262), h(0, .090, .238)], m); T = unit3(np.gradient(C, axis=0)); N = unit3(np.cross(V(1, 0, 0), T)); N = N * np.sign(N[4, 2]); w = PchipInterpolator([0, .15, .38, .62, .82, 1], [.015, .028, .034, .021, .010, .001])(t) * H; x = np.linspace(-1, 1, kx); vv = []
    for lay in (1, -1): p = C[:, None] + V(1, 0, 0) * (w[:, None] * x)[..., None] + N[:, None] * ((w[:, None] * (.30 * x ** 2 + .16 * np.exp(-(x / .16) ** 2)) + .0022) if lay > 0 else (w[:, None] * .30 * x ** 2 - .0030 * (1 - x ** 4)))[..., None]; vv.append(p.reshape(-1, 3))
    for lay, p in enumerate(vv): f = np.array([z for i in range(m - 1) for j in range(kx - 1) for z in ([i * kx + j, i * kx + j + 1, (i + 1) * kx + j], [i * kx + j + 1, (i + 1) * kx + j + 1, (i + 1) * kx + j])]); a0 = p[f[20]]; g = np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), N[3]) * (1 if lay == 0 else -1); f = f if g > 0 else f[:, ::-1]; K.parts.append(((p, f, np.c_[np.repeat(t, kx) + 2 * K.T('leafnose'), np.tile(np.abs(x), m)]), 8, 'head', False))
nleaf(); K.hard2([h(.010, .008, .284), h(.027, .002, .279), h(.034, -.018, .274), h(.024, -.036, .280), h(.005, -.042, .288)], np.array([.003, .0058, .0066, .0056, .003]) * H * 1.2, 'shoe', 'head', n=20, seg=8, up=(0, 0, 1))
p, n = K.hit(h(.023, -.076, .10), V(.05, 0, 1), .4); K.hard2([p + V(0, .008, -.008), p + V(0, -.007, -.001), p + V(-.001, -.021, -.004)], [.0052, .0044, .0004], 'fang', 'head', n=10, seg=9); K.claw(1.0)
# ============================================================ the wing: ribs like long pointed arches, silk between them
def finger(ang, L_, rise, curl):
    s_ = np.array([0, .10, .24, .42, .58, .74, .88, 1.]); a = np.radians(ang) - np.radians(curl) * s_ ** 2; d = np.stack([np.sin(a), 0 * a, -np.cos(a)], 1); y = W[1] + rise * np.interp(s_, [0, .10, .24, .42, .58, .74, .88, 1.], [0, .30, .68, 1., .98, .72, .38, 0]) + (.028 - W[1]) * s_; P = W * V(1, 0, 1) + d * (s_ * L_)[:, None]; P[:, 1] = y; P[0] = W; return P
FI = [finger(60, 1.10, .34, 20), finger(35, 1.22, .50, 14), finger(10, 1.10, .60, 8)]
for q in FI: K.hard2(list(q), [.0190, .0125, .0100, .0140, .0090, .0112, .0062, .0010], 'rib', 'wcR', n=44, seg=9)
hem = V(.40, .028, -.70); MID = [E, V(.450, .66, -.42), V(.45, .34, -.60), hem]; RT = [A + V(-.02, 0, -.02), V(.150, .60, -.13), V(.150, .43, -.31), V(.215, .27, -.37), V(.215, .10, -.385)]
for i, y, z in ((0, .74, .02), (1, .62, -.13), (2, .48, -.27)): p, n = K.hit(V(0, y, z), V(1, .15, -.15), .5); RT[i] = p - n * .015  # the silk grows out of the flank
S0 = V(.120, .775, .110); le = np.linalg.norm(E - A) / (np.linalg.norm(E - A) + np.linalg.norm(W - E)); LEAD = [S0, lerp(lerp(S0, W, .30), E, .34), lerp(lerp(S0, W, .62), E, .36), W + V(0, .01, .018)]; ARM = [A, lerp(A, E, .5), E, lerp(E, W, .33), lerp(E, W, .66), W]  # the skin in front of the elbow makes a wing out of an arm
K.silk([LEAD, ARM] + FI + [MID, RT], [[('chest', ((0, 1), (.5, .4), (1, 0))), ('wbR', ((0, 0), (.5, .6), (1, 1)))], [('waR', ((0, 1), (.36, 1), (.44, 0), (1, 0))), ('wbR', ((0, 0), (.36, 0), (.44, 1), (1, 1)))], 'wcR', 'wcR', 'wcR', 'wbR', 'chest'], [(.7, .5, .6), (0, 1, 0), (.35, 1, -.1), (.25, 1, -.1), (1, .5, -.2), (.6, .1, -1)], plain=(0,), skip=(1,))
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
NL = catmull([V(0, .69, .09), V(0, .78, .17), V(0, .86, .24), V(0, .94, .31)], 60)
# ---- the collar: two standing rows, wine inside, black outside; two high points beside the head, low at the throat
CA = [0, .5, 1.0, 1.35, 1.8, 2.3, 2.75]; CL = PchipInterpolator(CA, [.30, .33, .40, .37, .24, .15, .10]); OUT = PchipInterpolator(CA, [.0, .25, .62, .80, .75, .55, .35]); BK = PchipInterpolator(CA, [-.55, -.50, -.30, -.12, .10, .40, .60])
for r, (pal, t, k, n_) in enumerate((('colI', .62, .90, 12), ('colO', .50, 1.0, 13))):
    for a in np.linspace(0, 2.72, n_): p, T, n = K.aim(NL, t, a, .4); o = OUT(a); s_ = np.sin(a) / max(.35, abs(np.sin(a))) if a > .02 else 0; lk(p, n, V(s_ * o * .9, .85, BK(a) * .9), CL(a) * k, .046 if a < 2 else .032, pal, 'neck' if a > .02 else 'neck', .02, V(s_ * o * (.75 if a < 1.6 else .5), 1., BK(a) * .55), -1., .014, .30)
# ---- the ruby at the throat: a heart of short glowing fur
for y, xs, L_ in ((.655, (0,), .070), (.682, (.021,), .068), (.709, (0, .042), .066), (.736, (.021, .062), .062), (.763, (0, .042), .060), (.788, (.021,), .056)):
    for x in xs: p, n = K.hit(V(x, y, .12), V(x * 1.2, 0, 1), .5); lk(p, n, V(-x * 1.5, -1, .1), L_, .0185, 'ruby', 'chest', .15, V(-x * 4, -1, .2), .7, .007, .55)
for i, (y, z) in enumerate(((.835, .10), (.872, .15), (.905, .19))):  # the throat under the chin
    for a in np.linspace(0 if i % 2 else .16, 1.25, 5): p, n = K.hit(V(0, y, z), V(np.sin(a), 0, np.cos(a)), .4); lk(p, n, V(np.sin(a) * .1, -1, -.1), .075, .0165, 'breast', 'neck', .07, V(0, -1, .1), .6, .007)
# ---- chest and back: short combed rows, longest on the breast
for i, y in enumerate(np.linspace(.45, .74, 9)):
    for a in np.linspace(.0 if i % 2 else .17, 1.45, 6):
        p, n = K.hit(V(0, y, -.02 + .016 * i), V(np.sin(a), 0, np.cos(a)), .5)
        if y > .60 and p[0] < .085: continue
        lk(p, n, V(np.sin(a) * .25, -1, .10), .115 + .006 * i, .0195, 'breast', 'chest' if y > .55 else 'spine', .09, V(np.sin(a) * .1, -1, .35), .55)
BL = catmull([V(0, .80, .08), V(0, .73, -.06), V(0, .60, -.20), V(0, .47, -.34), V(0, .38, -.42)], 60)
for i in range(12):
    t = .04 + i * .083
    for a in (np.linspace(0, 1.9, 6) if i % 2 == 0 else np.linspace(.18, 1.7, 5)): p, T, n = K.aim(BL, t, a, .4); lk(p, n, T + V(0, -.2 * a, 0), .135, .026, 'coat', 'chest' if t < .4 else 'spine' if t < .7 else 'hips', .08, T + V(0, -.1 - .3 * a, 0), .6)
# ---- the shoulder cap: fur runs from under the collar down over the sleeve
for i, (yy, L_) in enumerate(((1.6, .13), (.75, .135), (.10, .13), (-.55, .12))):
    for z in np.linspace(-1.1, 1.3, 6) + .2 * (i % 2): p, n = K.hit(V(.085, .69, .02), V(1, yy, z), .4); lk(p, n, V(.75, -.45, -.35 * abs(z) - .1), L_, .023, 'coat', 'chest', .07, V(.7, -.7, -.5), .6)
# ---- shoulders and thighs wear fur trousers and sleeves that end in points on the bare arm
for u in (.10, .32, .54, .74):
    for a in np.arange(6) / 6 * 6.283 + u * 3: Q = align(E - A); d = Q[:, 0] * np.cos(a) + Q[:, 2] * np.sin(a); p, n = K.hit(lerp(A, E, u), d, .3); lk(p, n, unit(E - A), .125 - .04 * u, .024, 'coat', 'waR', .06, None, .8)
for u in (.15, .42, .70):
    for a in np.arange(6) / 6 * 6.283 + u * 3: Q = align(h1 - h0); d = Q[:, 0] * np.cos(a) + Q[:, 2] * np.sin(a); p, n = K.hit(lerp(h0, h1, u), d, .3); lk(p, n, unit(h1 - h0) + V(0, -.5, 0), .10, .022, 'coat', 'baR', .06, None, .8)
# ---- cheeks and brow: a small ruff that frames the face, a widow's peak
for i in range(6): u = i / 5; p, n = K.hit(h(.05, lerp(.02, -.10, u), -.01), V(1, 0, -.02), .3); lk(p, n, V(.55, lerp(.30, -.8, u), -.75), .085, .017, 'coat', 'head', .10, V(.25, lerp(.35, -.8, u), -1), .4, .006)
for x, z, L_ in ((0, .10, .085), (.030, .075, .085), (.060, .045, .080), (0, .035, .095), (.034, .005, .095), (0, -.04, .10), (.045, -.07, .10)): p, n = K.hit(h(x, .03, z), V(x, 1, .1), .3); lk(p, n, V(x * 2, .1, -1), L_, .019, 'coat', 'head', .10, V(x * 2, .25, -1), .5, .006)
grow()
# ============================================================ the coat
bare = lambda A_, N, q, P: (smooth(.36, .44, A_[:, 0]) * smooth(.80, .70, A_[:, 1]) * 1., '#2a1828', 0.)
def poly_(pts, col, e=.010, zmin=.02, glow=0.): pts = catmull(np.c_[pts + pts[:1], np.zeros(len(pts) + 1)], 90)[:-1, :2]; return lambda A_, N, q, P: (smooth(e, -e, poly(np.abs(q[:, 0]), q[:, 1], pts)) * (q[:, 2] > zmin) * (N[:, 2] > -.2) * .8, col, glow)
mask = K.m_head('#664460', (.090, -.050, .14), (.110, .085, .14), .6); muz = K.m_head('#96647a', (0, -.060, .235), (.078, .056, .080), .5); shadow = poly_([(.050, .078), (.088, .112), (.140, .124), (.224, .142), (.188, .094), (.148, .090), (.100, .088)], '#7a2042'); nosep = K.m_head('#a34a60', (0, -.018, .285), (.030, .030, .034), .25)
LP = [K.hp(K.hit(h(0, y, .10), V(x, 0, 1 - 2.6 * x), .4)[0][None])[0] for x, y in zip(np.linspace(0, .50, 26), np.interp(np.linspace(0, .50, 26), [0, .06, .18, .30, .40, .50], [-.084, -.092, -.095, -.090, -.090, -.098]))]
LP = []
for x in np.linspace(0, .62, 30):  # the painted lip follows the real cut
    y = -.09
    for _ in range(5): w_ = K.hit(h(0, y, .10), V(x, 0, 1 - 1.3 * x), .4)[0]; y = (K.my(w_[None])[0] - hc[1]) / H
    LP.append(K.hp(w_[None])[0])
LP = [q for q in LP if q[2] > .125]; lips = K.m_line('#14060d', LP, .0070, head=True)
lipf = lambda A_, N, q, P: (smooth(.0125, .0060, np.abs(P[:, 1] - K.my(P)) / H) * smooth(.060, .045, np.abs(q[:, 0])) * smooth(.15, .18, q[:, 2]), '#14060d', 0.)
toes = lambda A_, N, q, P: (smooth(.13, .03, P[:, 1]) * .75, '#4a2c40', 0.)
K.coat('#17101c', '#241729', '#3a2438', 'fur', .030, .8, tone=.18, gap=.35, nose=None, mouthc='#1a0610', rough=.7, marks=[bare, toes, mask, shadow, muz, nosep, lips, lipf], sizef=lambda q: np.where(np.linalg.norm((q - K.hc) / H, axis=1) < .36, .012, .026))
# ============================================================ pose: right wrist planted, left wing opened and half swept around her
def Rm(p, y, r): cx, sx, cy, sy, cz, sz = np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def eul(R): y = np.arcsin(np.clip(-R[2, 0], -1, 1)); return [float(np.arctan2(R[2, 1], R[2, 2])), float(y), float(np.arctan2(R[1, 0], R[0, 0]))]
par = {q[0]: q[1] for q in b.bones}; at = {q[0]: q[2] for q in b.bones}
def world(n):
    ch = []
    while n: ch.append(n); n = par[n]
    R, p, pm = np.eye(3), None, None
    for m in ch[::-1]: p = at[m] if p is None else p + R @ (at[m] - at[pm]); R = Rm(*K.pose.get(m, [0, 0, 0])) @ R; pm = m
    return R, p
def frame_(u, t): u = unit(V(*u)); t = V(*t); t = unit(t - u * (t @ u)); return np.stack([u, t, np.cross(u, t)], 1)
def aimbone(n, u0, t0, u1, t1): Rp, _ = world(par[n]); K.pose[n] = eul(frame_(u1, t1) @ frame_(u0, t0).T @ Rp.T)
K.pose = dict(hips=[0, 0, 0], spine=[0, 0, 0], chest=[0, .06, 0], neck=[.02, .12, 0], head=[.04, .26, .06], earR=[.04, 0, -.03], earL=[-.05, .15, .06])
M_ = V(-1, 1, 1); f4 = V(np.sin(np.radians(35)), 0, -np.cos(np.radians(35)))
aimbone('waL', (E - A) * M_, (0, -1, -.1), (-.62, .10, -.78), (0, -1, -.1)); aimbone('wbL', (W - E) * M_, (0, -.6, -.8), (-.55, .42, .72), (0, -1, -.55)); aimbone('wcL', f4 * M_, (0, 1, 0), (.20, -.95, -.10), (-.93, -.1, -.36))
if __name__ == '__main__': K.save(tris=44000)
