"""DARK 2. RUBISTRELLE, the Count of the Quiet Table.
Power: the ruby heart in its open breast; with every beat red light runs from it through the veins into every finger of the wings, Shared Supper and House Guests.
One idea: a heart that beats for others. The rule of Hollowdeep is that nobody goes to sleep hungry, so this heart feeds not only the count: you can see it give, out to the last wing point.
Impossible body: the heart is a cut ruby that hangs free in its own small niche, and the skin of the wings is night with light running in it.
What cannot be: the splinters that were left over when the heart was cut have never fallen down. They hang in a wide bow over its shoulders.
Element: the outer wing edges and the tail do not end, they burn on as cold violet shadow flames.
Outline: two huge listening ears over a torn collar, and swept wings with hooked fingers and deep pointed bays.
The world answers: behind it the shadow of the wings lies on the ground, wider than the wings themselves.
Habitat: vampire bats live in caves, fly in the dark and share their food with those who found none.
Colour: 60 night violet and black velvet, 25 wine, 15 ruby light."""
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
# ============================================================ wing silk: my own membrane with two faces, folds and a torn hem
class Bat(Beast):
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e
    silks = []
    def silk(s, curves, bones, out, cols=28, rows=14, seed=3, sag=.05, plain=(), skip=(), bay=None, rag=.08):
        """curves: ribs from the arm to the hem. out: for every panel the direction the outside looks. The hem between two ribs is torn into pointed tatters."""
        C = [catmull(np.array(q, float), 60) for q in curves]; r = np.random.default_rng(seed); V_, U_, T_, H_, W_, F_ = [], [], [], [], [], []; PID = []; base = 0; tt = np.linspace(0, 1, 60); t = np.linspace(0, 1, rows) ** .85
        at_ = lambda c, q: np.stack([np.interp(q, tt, c[:, a]) for a in range(3)], -1)
        for i in range(len(C) - 1):
            if i in skip: continue
            PID.append(np.full((cols + 1) * rows, i)); k = np.linspace(0, 1, cols + 1); e = np.ones(cols + 1); cut = [0]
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
        s.silks.append(dict(v=v, n=n, d=d, f=f, u=np.concatenate(U_), t=np.concatenate(T_), h=np.concatenate(H_), w=W_, rows=rows, K=len(C) - 1, pid=np.concatenate(PID), wd=[float(np.linalg.norm(C[i] - C[i + 1], axis=1).max()) for i in range(len(C) - 1)])); s.sheets = s.silks
    def _sheets(s, paint, bn, bi, pair, S):
        S = S * 2 if S > 600 else S; VV, NN, UU, FF, WW, AT, base = [], [], [], [], [], [], 0
        for q in s.silks:
            for side in (1, -1):
                v = q['v'] + q['n'] * q['d'] * side; f = q['f']; fl = (np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]) * q['n'][f].mean(1)).sum() * side < 0; f = f[:, ::-1] if fl else f; w = np.zeros((len(v), len(bn)), np.float32)
                for c, (b0, b1, k) in enumerate(q['w']): z = slice(c * q['rows'], (c + 1) * q['rows']); tz = q['t'][z]; [w.__setitem__((z, bi[n_]), w[z, bi[n_]] + kk * PchipInterpolator(*np.array(prof_, float).T)(tz)) for b_, kk in ((b0, 1 - k), (b1, k)) for n_, prof_ in (b_ if isinstance(b_, list) else [(b_, ((0, 1), (1, 1)))])]
                uv = np.zeros((len(v), 2)); k_ = q['u'] - q['pid']
                for r_, row in enumerate(((2, 3), (4, 5, 6, 0))): x0 = .004; tot = sum(q['wd'][i] for i in row); [(uv.__setitem__(z_ := q['pid'] == i, np.stack([x_ + k_[z_] * w_, r_ * .5 + .006 + q['h'][z_] * .488], 1))) for i, w_, x_ in ((i, q['wd'][i] / tot * (.992 - .006 * len(row)), x0 + sum(q['wd'][j] / tot * (.992 - .006 * len(row)) + .006 for j in row[:row.index(i)])) for i in row)]
                AT.append(np.c_[v, q['u'], q['t'], q['h'], np.full(len(v), side)]); VV.append(v); NN.append(q['n'] * side); UU.append(uv); FF.append(f + base); WW.append(w); base += len(v)
        v, n, uv, f, w, a = np.vstack(VV), np.vstack(NN), np.vstack(UU), np.vstack(FF), np.vstack(WW), np.vstack(AT); O, MK = kit.raster(uv, f.astype(np.int64), a.astype(np.float32), S); m = MK.astype(bool); q = O[m].astype(float); col, hm, ro, em = silk_paint(q[:, :3], q[:, 3], q[:, 4], q[:, 5], q[:, 6]); H_ = np.zeros((S, S)); H_[m] = hm
        def img(a_, lin=False): z = np.zeros((S, S, 3)); z[m] = a_; z = kit.bleed(z, MK); return Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
        L = v * V(-1, 1, 1); wl = np.zeros_like(w)
        for i, b_ in enumerate(bn): wl[:, pair(b_, 'L')] += w[:, i]
        nm = Image.fromarray(((kit.bleed(kit.height_normal(H_, O[..., :3], O[..., :3], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8)); return dict(name='membrane', v=np.vstack([v, L]), n=np.vstack([n, n * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[:, ::-1] + len(v)]), w=np.vstack([w, wl]), color=img(col), orm=img(np.stack([np.ones(len(ro)), ro, np.zeros(len(ro))], 1), True), normal=nm, emit=img(em), double=True)
def silk_paint(P, u, t, h, side):
    """a real bat wing: thin skin between the fingers, soft folds, velvet sheen, dark along the bones. The light of the heart runs through it in veins"""
    k = u % 1; pan = np.floor(u); rib = np.minimum(k, 1 - k); x, y = np.abs(P[:, 0]), P[:, 1]; d = np.linalg.norm(P - OC, axis=1); N3 = lambda a, b_, c_, f=1., o=3: noise3(np.stack([a, b_, c_], 1), f, o) - .5
    thin = np.clip(np.sin(np.pi * k), 0, 1); nz = N3(x * 3, y * 3, 0 * x); soft = np.sin(k * 6.283 * 2.5 + 2.4 * N3(k * 2, t * 1.6, pan) + pan) * thin ** .5 * smooth(.10, .40, t); wrink = np.sin(h * 34 + 4 * N3(u * 3, t * 3, pan) + 5 * np.abs(k - .5)) * smooth(.30, .0, rib) * smooth(.15, .4, t); grain = N3(x * 60, y * 60, pan, 1., 2)
    c = ramp(['#8c1744', '#64174f', '#3f165c', '#271352', '#190f3e', '#100a2a'], np.clip((d - .12) / 1.40 + .20 * nz, 0, 1)); through = thin ** 1.4 * np.exp(-((h - .45) / .38) ** 2) * np.exp(-d / 1.3); c = c * ((.70 + .30 * thin ** .5) * (1 + .26 * soft + .10 * wrink + .22 * grain) * (1 - .55 * smooth(.070, .0, rib)) * (1 - .42 * smooth(.62, 1., h)))[:, None]; c = mix(c, X('#8d6ad0'), np.clip(soft, 0, 1) ** 3 * .16 * smooth(.25, .6, d))
    m, g, fl = VEIN(x, y); b_ = .13 + 1.75 * np.exp(-np.maximum(d - .10, 0) / .44); core = np.clip(m * 1.2, 0, 1); warm = np.clip(.10 + 1.35 * np.exp(-d / .46), 0, 1)
    c = mix(c, X('#b01a4c'), np.clip(g * .60 * b_, 0, .8)); c = mix(c, ramp(['#7a1240', '#e02a50', '#ff8088', '#ffd6cc'], warm * (.45 + .55 * m)), core * .96); em = c * (.13 + .62 * through)[:, None] + X('#ff2450') * np.clip(g * .36 * b_, 0, .9)[:, None] + X('#ff5a70') * (core * np.clip(b_, 0, 1.3) * .62)[:, None]
    rim2 = smooth(.978, .993, h); c = mix(c, X('#7a2060'), rim2 * .55); em = em + X('#c03070') * (rim2 * .10)[:, None]; return c, .0016 * soft + .0010 * wrink + .0003 * grain + .0016 * m, .58 - .10 * np.clip(soft, 0, 1), em

_ep = hero.eye_paint
from eyes import alive
def eye_paint(x, y, shape, **k):
    """big dark ruby eyes; deep in each pupil glows a splinter of the stone. Thin old gold only along the lower lid"""
    a_ = _ep(x, y, shape, **{**k, 'spark': 0., 'edge': k.get('edge', .055)})[0][..., 3]; n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = k['iris']; u, v = (x - ix) / ir, (y - iy) / ir; r = np.hypot(u, v); inn = smooth(.012, -.012, d + .02); hx = lambda q: np.broadcast_to(X(q), n + (3,))
    well = np.exp(-((np.hypot(u, v + .10) - .60) / .20) ** 2); c = ramp(['#10020a', '#2c0414', '#6a0c26', '#b81e3c', '#f2465a'], np.clip(.26 - .30 * v + .42 * well - .40 * smooth(.70, 1.02, r) - .22 * smooth(.05, .75, v), 0, 1).ravel()).reshape(n + (3,)); c = mix(c, hx('#24081a'), smooth(.86, 1.06, r)); pm = smooth(1.10, .84, np.hypot(u / k['slit'], v / k['tall'])); c = mix(c, hx('#0a0208'), pm); e = c * (.40 * (1 - pm) * smooth(1., .8, r))[..., None]; c = mix(hx('#160a18'), c, inn); e = e * inn[..., None]
    c, e = alive(np.dstack([c, a_]), e, x, y, iris=k['iris'], pupil=(k['slit'], k['tall']), fibre=1.2, glow=.9, shadow=.50, glint=0., edge=k.get('edge', .055)); q = c[..., :3]
    ca, sa = np.cos(.24), np.sin(.24); su, sv_ = u * ca - (v + .16) * sa, u * sa + (v + .16) * ca; sd = np.abs(su) / .088 + np.abs(sv_ - .02) / .33; f = smooth(1.12, .86, sd) * inn; g = np.exp(-(np.hypot(u * 1.25, v + .14) / .34) ** 2) * .55 * inn; fc = np.where((su < 0)[..., None], np.where((sv_ > .06)[..., None], X('#ffb0a8'), X('#f0405c')), np.where((sv_ > .06)[..., None], X('#e8304c'), X('#9a1030')))
    q = mix(q, hx('#8a0e2c'), g); e = mix(e, hx('#8a0e2c') * .55, g); q = mix(q, fc, f); e = mix(e, fc * .75, f)
    an_ = np.arctan2(v, u); w_ = np.exp(-(np.hypot(u + .04, v - .37) / .072) ** 2) * inn; q = mix(q, hx('#ffe2e4'), w_ * .8); e = mix(e, hx('#ffd6dc') * .55, w_ * .8)  # one small light
    gd = np.exp(-((d + .040) / .014) ** 2) * smooth(-.12, -.42, y) * (.72 + .28 * np.sin(x * 7 + 1)); pass  # no drawn line under the eye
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
h0, h1, h2, h3 = V(.080, .870, .020), V(.168, .822, .138), V(.142, .712, .128), V(.146, .694, .186); K.pair('ba', 'hips', h0); K.pair('bb', 'ba', h1); K.pair('bc', 'bb', h2)
b.cap('baR', h0, h1, .056, .036, .04); b.cap('bbR', h1, h2, .028, .015, .03); b.ell('bcR', h2, [.021, .024, .024], .02); b.cap('bcR', h2, h3, .019, .022, .02)
for i, a in enumerate(np.radians([-30, -14, 2, 17, 33])): a = a * 1.35; d = V(np.sin(a + .15) , -.10 - .25 * abs(np.sin(a)), np.cos(a + .15)); d = unit(d); p = h3 + V(np.sin(a) * .026, -.004, .004); L_ = (.062, .076, .080, .076, .062)[i]; q = p + d * L_ * .55 + V(0, .012, 0); e = p + d * L_ + V(0, -.016, 0); b.cap('bcR', p, q, .0115, .0095, .010); b.cap('bcR', q, e, .0095, .0078, .006); K.claws.append(('bcR', e, unit(d + V(0, -1.1, -.1)), .80))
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
EYES['host'] = [(-1.00, .00), (-.84, .36), (-.32, .62), (.32, .66), (.88, .36), (1.06, -.12), (.70, -.64), (-.02, -.82), (-.70, -.54)]
K.look('host', at=(.102, .012, .165), look=(.48, .04, .87), size=.110, top='#4a0a20', low='#c42a48', tilt=-1, slit=.46, tall=.58, iris=(.03, -.06, .84), glow=.30, white='#1c1020', lid=.013, lash='#1a0a1c', pupil='#14040c')
h = K.h; K.freeze(); BODY = K.base; b.cut('chest', OC + V(0, .002, .020), V(.074, .092, .064), .012); b.cut('chest', OC + V(0, .085, .016), V(.024, .045, .045), .02); b.cut('chest', OC + V(0, -.075, .016), V(.024, .045, .045), .02); K.freeze()
# ============================================================ colours of the added parts
K.pal('claw', ['#2a1a24', '#7b6570', '#d9ccd0'], rough=.4); K.pal('fang', ['#d8c6c0', '#fff6ee'], rough=.3); K.pal('leafnose', ['#3c2438', '#62405a', '#86607a'], rim='#ab8aa0', rib='#4c2c46', rimw=.10); K.pal('shoe', ['#74506a', '#92708a'])
K.pal('rib', ['#1c1226', '#2c1840', '#46225a', '#6a3070'], rough=.45); K.pal('earin', ['#2c0a18', '#7a2a44', '#b0586c', '#8a3450', '#471a30'], rings=11, rim='#24141f', rib='#4e162e', rimw=.07); K.pal('earout', ['#1a121d', '#21152a', '#2c1a36'], rim='#5c2040', rimw=.08)
rg = np.random.default_rng(7); K.pal('tails', ['#1a1024', '#2e1640', '#5a2460'], rim='#8a3a78', barbs=.35, rimw=.05, glow=(0, .06)); K.pal('coat', ['#140e18', '#221629', '#3a2540'], rim='#54365a', barbs=.5, rimw=.05); K.pal('breast', ['#1a111d', '#332036', '#5a3a58'], rim='#7a5074', barbs=.5, rimw=.05); K.pal('ruby', ['#4a0818', '#c01238', '#ff4a66'], glow=(.25, .80), rough=.4)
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
FI = [catmull([W, V(.890, 1.850, .000), V(1.190, 1.900, .040), V(1.470, 1.770, .090), V(1.665, 1.500, .135)], 9), catmull([W, V(.910, 1.560, .010), V(1.180, 1.360, .070), V(1.400, 1.060, .125), V(1.525, .700, .165)], 9), catmull([W, V(.795, 1.260, -.030), V(.965, .880, .050), V(1.075, .500, .125), V(1.100, .130, .175)], 9), catmull([W, V(.640, 1.160, -.075), V(.670, .740, -.030), V(.675, .370, .040), V(.635, .070, .095)], 9)]
BAY = [0, 0, .36, .34, .27, .24, .20, .10]  # how deep the hem swings in between two fingers: long pointed bays
for i, q in enumerate(FI):
    K.hard2(list(q), np.array([.0265, .0180, .0150, .0205, .0135, .0175, .0105, .0075]) * (1.08, 1., .95, .88)[i], 'rib', 'wcR', n=44, seg=10); d = unit(q[-1] - q[-2]); c_ = unit(V(-.55, -.55, .25) if i < 2 else V(-.6, .1, .75)); p = q[-1]
    K.hard2([p - d * .030, p + d * .012, p + d * .046 + c_ * .010, p + d * .066 + c_ * .036], [.0085, .0128, .0085, .0008], 'claw', 'wcR', n=14, seg=9)
MID = [E, V(.385, .98, -.145), V(.365, .66, -.125), V(.345, .40, -.085), V(.320, .185, -.050)]; RT = [A + V(-.02, -.02, -.02), V(.135, 1.00, -.10), V(.125, .84, -.13), V(.110, .50, -.18), V(.100, .20, -.24)]
for i, y, z in ((0, 1.17, -.02), (1, 1.00, -.04), (2, .90, -.05)): p, n = K.hit(V(0, y, z), V(1, .10, -.35), .5); RT[i] = p - n * .015
S0 = V(.108, 1.300, .010); LEAD = [S0, lerp(S0, W, .33) + V(.015, -.040, -.050), lerp(S0, W, .67) + V(.020, -.045, -.045), W + V(-.012, .004, .006)]; ARM = [A, lerp(A, E, .5), E, lerp(E, W, .33), lerp(E, W, .66), W]
RIBS = [LEAD, ARM] + FI + [MID, RT]
K.silk(RIBS, [[('chest', ((0, 1), (.5, .4), (1, 0))), ('wbR', ((0, 0), (.5, .6), (1, 1)))], [('waR', ((0, 1), (.36, 1), (.44, 0), (1, 0))), ('wbR', ((0, 0), (.36, 0), (.44, 1), (1, 1)))], 'wcR', 'wcR', 'wcR', 'wcR', [('waR', ((0, 1), (.2, .5), (1, .2))), ('wbR', ((0, 0), (.2, .5), (1, .8)))], [('chest', ((0, 1), (.3, 1), (.6, .2), (1, 0))), ('hips', ((0, 0), (.3, 0), (.6, .8), (1, 1)))]], [(0, .3, -1), (0, 0, -1), (.5, .1, -1), (.4, .1, -1), (.2, .1, -1), (0, .1, -1), (0, .1, -1)], cols=26, rows=20, sag=.055, plain=(0,), skip=(1,), bay=BAY, rag=.020)
def veins():
    """the way of the heartbeat, drawn once in the plane of the open right wing: a trunk in the arm, one vessel along every finger, one long bow through every field, and fine twigs only near the hem. Every fork is thinner than what it came from"""
    from PIL import ImageDraw
    from scipy.ndimage import gaussian_filter, map_coordinates
    Q = 1600; im = Image.new('L', (int(1.80 * Q), int(2.05 * Q)), 0); dr = ImageDraw.Draw(im); r = np.random.default_rng(12); CC = [catmull(np.array(q, float), 60)[:, :2] for q in RIBS]; tt = np.linspace(0, 1, 60)
    def line(C, w0, w1, a0, a1):
        C = np.asarray(C); L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; q = np.linspace(0, L_[-1], max(6, int(L_[-1] / .0016))); C = np.stack([np.interp(q, L_, C[:, i]) for i in (0, 1)], 1) * Q; u = q / L_[-1]
        for i in np.argsort(-u): e = lerp(w0, w1, u[i] ** .8) * Q / 2; dr.ellipse([C[i, 0] - e, C[i, 1] - e, C[i, 0] + e, C[i, 1] + e], fill=int(lerp(a0, a1, u[i])))
    def way(i, ts, ks, wob=0.):  # a line inside the field between finger i and i + 1: ks = how far across, at the places ts along the fingers; past 1 it is cut off by the hem
        t = np.linspace(ts[0], ts[-1], 60); k = PchipInterpolator(ts, ks)(t) + wob * np.sin(t * 9 + i * 2) * np.sin(np.pi * (t - ts[0]) / (ts[-1] - ts[0])); f = lambda c: np.stack([np.interp(t, tt, c[:, a]) for a in (0, 1)], 1); return f(CC[i]) * (1 - k)[:, None] + f(CC[i + 1]) * k[:, None]
    def twigs(C, n, L_, w, a0):  # small forks in the last part of a vessel, all of them leaning towards the hem
        for j in range(n): i = int(lerp(.60, .95, (j + .5) / n) * (len(C) - 1)); T = C[min(i + 1, len(C) - 1)] - C[i - 1]; a = np.arctan2(T[1], T[0]); sg = (-1) ** j; q = np.linspace(0, 1, 14); an = a + sg * (.62 - .35 * q); l_ = L_ * r.uniform(.75, 1.25) * (1.15 - .35 * j / n); D = C[i] + np.c_[np.zeros(2), np.cumsum(np.stack([np.cos(an), np.sin(an)])[:, :-1], 1)].T * l_ / 13; line(D, w, w * .30, a0, a0 * .55); T2 = D[8] - D[6]; a2 = np.arctan2(T2[1], T2[0]) - sg * .55; line(np.stack([D[7] + np.array([np.cos(a2), np.sin(a2)]) * l_ * .42 * z for z in np.linspace(0, 1, 6)]), w * .55, w * .22, a0 * .75, a0 * .45)
    c2 = lambda P_, m=80: catmull(np.array([V(*q) for q in P_]), m)[:, :2]; hem_ = lambda i, k: 1 - BAY[i] * np.sin(np.pi * k) ** .72
    for i in (2, 3, 4, 5):  # the fields of the hand: finger vessel, long bow with two forks, one answer from the next finger
        s_ = (1., 1., .86, .72)[i - 2]; k0 = (.060, .075, .11, .13)[i - 2]; C = way(i, [.0, .10, .5, .97], [.0, k0, k0 * 1.05, .035], .006); line(C, .0092 * s_, .0026, 245, 120); twigs(C, 5, .070 * s_, .0021, 120)
        e = hem_(i, .44); C = way(i, [.17, .34, .60, e * 1.0], [k0, .24, .40, .45], .010); line(C, .0062 * s_, .0021, 215, 115); twigs(C, 4, .075 * s_, .0020, 115)
        e = hem_(i, .22); C = way(i, [.42, .58, e * 1.0], [np.interp(.42, [.17, .34, .60], [k0, .24, .40]) - .005, .25, .21], .006); line(C, .0040 * s_, .0018, 170, 105); twigs(C, 3, .060 * s_, .0018, 105)
        e = hem_(i, .72); C = way(i, [.36, .56, e * 1.0], [.985, .80, .71], .008); line(C, .0044 * s_, .0018, 170, 105); twigs(C, 4, .065 * s_, .0018, 105)
    trunk = c2([V(.075, 1.075, 0), V(.17, 1.085, 0), V(.290, 1.112, 0), V(.425, 1.235, 0), V(.530, 1.440, 0), W + V(-.012, -.030, 0), W + V(.004, -.004, 0)]); line(trunk, .0130, .0115, 255, 245)
    C = c2([V(*trunk[34], 0), V(.376, .99, 0), V(.354, .78, 0), V(.338, .56, 0), V(.325, .35, 0)]); line(C, .0078, .0024, 235, 120); twigs(C, 4, .060, .0018, 115)
    C = c2([V(.075, 1.060, 0), V(.155, .985, 0), V(.205, .840, 0), V(.215, .650, 0), V(.235, .420, 0)]); line(C, .0105, .0024, 250, 120); twigs(C, 4, .055, .0018, 115); D = c2([V(*C[34], 0), V(.262, .72, 0), V(.300, .57, 0), V(.300, .44, 0)]); line(D, .0040, .0018, 170, 105); D = c2([V(*C[22], 0), V(.150, .74, 0), V(.135, .58, 0), V(.130, .42, 0)]); line(D, .0044, .0018, 170, 105)
    A_ = np.asarray(im, float) / 255; core = gaussian_filter(A_, 1.3); g = np.clip(gaussian_filter(A_, 11) * 1.6, 0, 1) * .75 + np.clip(gaussian_filter(A_, 45) * 2.4, 0, 1) * .50
    return lambda x, y: [map_coordinates(q, [np.clip(y * Q, 0, im.height - 1.01), np.clip(x * Q, 0, im.width - 1.01)], order=1) for q in (core, g, A_)]
VEIN = veins()
# ============================================================ fur: every lock is a curved blade that follows the skin, then lets go
PX, PY = [0, .12, .28, .50, .76, 1], [.60, .92, 1., .80, .40, .0]; prof = PchipInterpolator(PX, PY); XF = np.array([-1, -.62, 0, .62, 1.]); CF = np.array([0, .62, 1., .62, 0]); LK = []
def lk(p, n, d, L_, w, pal, bone, lift=.10, d2=None, free=.55, sink=.010, thick=.42, mid=None):
    p = np.asarray(p, float); mid = (abs(p[0]) < .004 and bone[-1] != 'R') if mid is None else mid
    if mid: p = p * V(0, 1, 1); n = unit(np.asarray(n) * V(0, 1, 1)); d = V(*d) * V(0, 1, 1); d2 = None if d2 is None else V(*d2) * V(0, 1, 1)
    LK.append((p, np.asarray(n, float), unit(V(*d)), unit(V(*(d if d2 is None else d2))), L_, w, pal, bone, lift, free, sink, thick, mid))
EDGE = []
def hem(per=10):
    """short hair along both edges of the collar's blades, combed towards the tip"""
    r_ = np.random.default_rng(5); out = {}
    for c_, B_, n, T, w, q, fo in EDGE:
        m = len(c_); u = np.linspace(0, m - 1, m)
        for sd in (-1, 1):
            for t in np.linspace(.22, .93, per) + r_.uniform(-.03, .03, per):
                g = lambda a: np.array([np.interp(t * (m - 1), u, a[:, k]) for k in range(3)]); wi = np.interp(t * (m - 1), u, w); B1, n1, T1 = g(B_), g(n), g(T); o = g(c_) + B1 * sd * wi * .84 + n1 * wi * (-.18 + fo * .80 + .06); d = unit(B1 * sd * r_.uniform(.22, .42) + T1 * 1.2 + n1 * r_.uniform(-.06, .10)); L_ = r_.uniform(.050, .085) * (1.1 - .5 * t); s_ = unit(np.cross(d, n1)) * .0030
                v = np.array([o - s_, o + s_, o + d * L_ * .55 - s_ * .7 + n1 * .001, o + d * L_ * .55 + s_ * .7 + n1 * .001, o + d * L_]); f = np.array([[0, 1, 2], [1, 3, 2], [2, 3, 4]]); f = np.vstack([f, f[:, ::-1]]); a = out.setdefault((q[7], q[12]), []); a.append((v, f))
    for (bone, mid), a in out.items(): K.parts.append(((np.vstack([z[0] for z in a]), np.vstack([z[1] + 5 * i for i, z in enumerate(a)]), np.c_[np.tile([.05, .05, .6, .6, .999], len(a)) + 2 * K.T('hem'), np.tile([1, 1, .6, .6, 0.], len(a))]), 8, bone if not mid else bone.replace('R', ''), not mid))
def grow(m=8):
    """Trace all locks over the skin at once and turn them into clean two-sided blades."""
    n_ = len(LK); P = np.array([q[0] for q in LK]); N = np.array([q[1] for q in LK]); D1, D2 = np.array([q[2] for q in LK]), np.array([q[3] for q in LK]); Le, W_, LF, FR, SI, TH = [np.array([q[i] for q in LK]) for i in (4, 5, 8, 9, 10, 11)]; md = np.array([q[12] for q in LK]); FO = np.array([-.62 if q[6] == 'colI' else -.50 if q[6] == 'colO' else 0. for q in LK]); C = np.zeros((m, n_, 3)); Q = np.zeros((m, n_, 3)); pos = P.copy(); hist = N.copy(); nx, kx = len(XF), np.array([-1, 1.])
    for k in range(m):
        t = k / (m - 1); C[k] = pos + hist * (-SI * max(0., 1 - t * 5) + LF * Le * t ** 1.15 + .003)[:, None]; Q[k] = hist; g = grads(K.base, pos); hug = smooth(FR + .25, FR, t); d = unit3(D1 + (D2 - D1) * smooth(0, 1, t)); dn = (d * g).sum(1); d = unit3(d - g * (dn * np.where(dn < 0, 1., hug))[:, None]); pos = pos + d * (Le / (m - 1))[:, None]; f = field(K.base, pos); g = grads(K.base, pos); pos = pos - g * (np.where(f < 0, f, f * hug))[:, None]; hist = unit3(hist + (g - hist) * (.55 * hug)[:, None]); hist[md] *= V(0, 1, 1); pos[md] *= V(0, 1, 1)
    for i, q in enumerate(LK):
        c_ = C[:, i]; T = unit3(np.gradient(c_, axis=0)); n = Q[:, i]; n = unit3(n - T * (n * T).sum(1, keepdims=True)); B_ = np.cross(T, n); t = np.linspace(0, 1, m); w = prof(t) * W_[i]
        F = (c_[:, None] + B_[:, None] * (w[:, None] * XF)[..., None] + n[:, None] * (w[:, None] * (TH[i] * CF - .22 * XF ** 2 + FO[i] * np.abs(XF) ** 1.4))[..., None]).reshape(-1, 3); G = (c_[:, None] + B_[:, None] * (w[:, None] * kx)[..., None] + n[:, None] * (w[:, None] * (-.10 - .12 * kx ** 2 + FO[i] * np.abs(kx) ** 1.4 - .10 * (FO[i] != 0)))[..., None]).reshape(-1, 3); fc = []
        if FO[i]: EDGE.append((c_, B_, n, T, w, q, FO[i]))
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
    d = V(np.sin(a), np.cos(a), 0); q = OC + V(d[0] * .092, .004 + d[1] * .128, .10); p, n = K.hit(q - V(0, 0, .20), V(0, 0, 1), .4); lk(p, n, V(d[0] * 1., d[1] * .6 - .5, .30), .085, .0185, 'breast', 'chest', .12, V(d[0] * .6, -.8 + .3 * d[1], .5), .7, .007, .5, mid=abs(d[0]) < .02)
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
for i, (y, L_, w) in enumerate(((.93, .17, .030), (.87, .21, .032), (.80, .25, .033), (.73, .28, .032), (.66, .30, .030), (.58, .30, .027), (.50, .28, .023), (.42, .26, .019), (.34, .24, .016), (.27, .22, .013))):
    n_ = (9, 9, 8, 7, 6, 6, 5, 5, 4, 4)[i]; zc = float(np.interp(-y, -TL[:, 1], TL[:, 2])); sl = V(0, -1, -(.25 + .10 * i) * (y < .75))
    for j in range(n_ + 1):
        a = np.pi * (j + .5 * (i % 2)) / n_
        if a > np.pi + .01: continue
        p, n = K.hit(V(0, y, zc), V(np.sin(a), 0, np.cos(a)), .4); lk(p, n, sl + V(np.sin(a) * .14, 0, .10 * np.cos(a)), L_ * rg.uniform(.85, 1.15), w * rg.uniform(.85, 1.1), 'tails' if i > 2 else 'coat', 'hips' if y > .75 else 'tail0' if y > .56 else 'tail1' if y > .37 else 'tail2', .045, sl + V(np.sin(a) * .10, 0, .10 * np.cos(a) - .10), .35)
# ---- the shoulder cap and the sleeves
for i, (yy, L_) in enumerate(((1.6, .12), (.75, .125), (.10, .12), (-.55, .11))):
    for z in np.linspace(-1.1, 1.3, 6) + .2 * (i % 2): p, n = K.hit(V(.085, 1.18, -.01), V(1, yy, z), .4); lk(p, n, V(.75, -.25, -.35 * abs(z) - .1), L_, .023, 'coat', 'chest', .07, V(.7, -.5, -.3), .6)
for u in (.08, .26, .44):
    for a in np.arange(6) / 6 * 6.283 + u * 3: Q = align(E - A); d = Q[:, 0] * np.cos(a) + Q[:, 2] * np.sin(a); p, n = K.hit(lerp(A, E, u), d, .3); lk(p, n, unit(E - A) + V(0, -.25, 0), .105 - .05 * u, .021, 'coat', 'waR', .05, None, .8)
for u in (.10, .40, .68):
    for a in np.arange(6) / 6 * 6.283 + u * 3: Q = align(h1 - h0); d = Q[:, 0] * np.cos(a) + Q[:, 2] * np.sin(a); p, n = K.hit(lerp(h0, h1, u), d, .3); lk(p, n, unit(h1 - h0) + V(0, -.5, 0), .085, .020, 'coat', 'baR', .06, None, .8)
K.pal('hem', ['#23112a', '#4c2748', '#77466a']); K.pal('velvet', ['#241430', '#4a2e66', '#8460a8'])
# ---- cheeks and brow: a small ruff that frames the face, a widow's peak
for i in range(6): u = i / 5; p, n = K.hit(h(.05, lerp(.02, -.10, u), -.01), V(1, 0, -.02), .3); lk(p, n, V(.55, lerp(.30, -.8, u), -.75), .085, .017, 'coat', 'head', .10, V(.25, lerp(.35, -.8, u), -1), .4, .006)
grow(); hem()
from fairykit import pelt
NOSE_ = h(0, -.020, .30)
def _face(P, N):
    q = K.hp(P); neck = (q[:, 1] < -.10) & (P[:, 1] > 1.285) & (P[:, 2] > .02); ok = (np.linalg.norm(q * V(1, 1, .9) - V(0, .01, .0), axis=1) < .40) & (q[:, 1] > -.20) & (q[:, 2] > -.20) | neck
    ok &= np.linalg.norm((q - V(0, -.018, .285)) * V(1, 1, .8), axis=1) > .058; ok &= ~((np.abs(q[:, 0]) < .034) & (q[:, 1] > .0) & (q[:, 1] < .105) & (q[:, 2] > .2))      # the nose and its leaf stay bare
    ok &= (np.abs(P[:, 1] - K.my(P)) > .010 * H) | (q[:, 2] < .10)
    for e in K.dec: d = P - e['o']; ok &= ~((poly(d @ e['u'] / e['z'], d @ e['v'] / e['z'], e['shape']) < .075) & (np.abs(d @ e['d']) < .09))
    return ok
_far = lambda P: smooth(.02, .20, np.linalg.norm(P - NOSE_, axis=1))
def _comb(P, N): q = K.hp(P); up = q[:, 1] > .02; return unit3(P - NOSE_) + V(0, .55, -.70) * up[:, None] + V(0, -.45, -.45) * (~up)[:, None] + np.c_[np.sign(P[:, 0]) * .35, np.zeros((len(P), 2))] * (np.abs(q[:, 1]) < .08)[:, None]
_n0 = len(K.parts); pelt(K, h(0, -.36, -.20), h(.42, .34, .36), _face, _comb, lambda P, N: lerp(.015, .040, _far(P)), lambda P, N: lerp(.0060, .0092, _far(P)), lambda P, N: np.where(K.hp(P)[:, 1] < -.20, 'neck', np.where((P[:, 1] < K.my(P)) & (K.hp(P)[:, 2] > .02), 'jaw', 'head')), lambda P, N: np.full(len(P), 'velvet'), lift=.05, width=.105, sag=.01, m=2, sway=.10, name='velvet')
BV, BR = [], []       # every blade takes the colour of the skin it grows from
for (v_, f_, _s), _k, _b, _m in K.parts[_n0:]: q_ = v_.reshape(-1, 2, 3, 3); g_ = np.concatenate([lerp(q_[:, 0], q_[:, 1], k) for k in (.0, .2, .4, .6, .8)] + [q_[:, 1]], 1); BV.append(g_.reshape(-1, 3)); BR.append(np.repeat(q_[:, 0].mean(1), g_.shape[1], 0))
BV, BR = cKDTree(np.vstack(BV)), np.vstack(BR)
# ============================================================ painting
def lit(P, N, c0=OC, k=.0060): d = c0 - P; r = np.linalg.norm(d, axis=1); return np.clip((N * d).sum(1) / (r + 1e-9) * .75 + .35, 0, 1) * np.clip(k / (r * r), 0, 1.) * (r < .40)
FLOW = [catmull([V(.052, 1.120, .150), V(.085, 1.170, .165), V(.128, 1.205, .118), V(.176, 1.232, .040), V(.262, 1.245, -.040), E + V(-.02, .012, .030)], 60), catmull([V(.060, 1.085, .150), V(.112, 1.092, .160), V(.164, 1.110, .105), V(.188, 1.120, .020), V(.200, 1.110, -.060)], 50), catmull([V(.054, 1.045, .150), V(.100, 1.015, .150), V(.146, .985, .090), V(.160, .960, .0), V(.150, .930, -.070)], 50)]
rad_ = lambda P: np.hypot(P[:, 0] / .92, (P[:, 1] - OC[1]) / 1.22); ZS = V(1, 1, .22); FLT = cKDTree(np.vstack(FLOW) * ZS); FLW = np.concatenate([np.linspace(1., .72, 60), np.linspace(.95, .60, 50), np.linspace(.9, .5, 50)])
def vein3(P):
    """how much of the pulse shines here, on skin and fur"""
    d, i = FLT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]] * ZS); w = FLW[i] * np.where(P[:, 2] > -.075, 1., 0.); br = smooth(.30, .62, noise3(P * V(1, .22, 1), 120., 2)); return np.exp(-(d / (.0066 * w + .0022)) ** 2) * w * (.50 + .55 * br), np.exp(-(d / .017) ** 1.6) * w * (.4 + .6 * br)
def velvet(c, hm, r, e_, z, P, t):
    if not z.any(): return
    Pz, T, x1 = P[z], t[z], np.clip(K.sidev, 0, 1)[z] * 2 - 1; Rt = BR[BV.query(np.c_[np.abs(Pz[:, 0]), Pz[:, 1:]])[1]] * np.c_[np.where(Pz[:, 0] < 0, -1., 1.), np.ones((len(Pz), 2))]; cs, _, _, es = K._skin(Pz, grads(K.base, Rt)); id_ = (np.sin(np.round(np.abs(Rt), 5) @ V(1291., 783., 377.)) * 43758.5453) % 1; st_ = .5 + .5 * np.cos(x1 * 9. + id_ * 6); q = mix(cs, ramp(['#22122e', '#452a60', '#7a58a0'], T), .34 + .40 * T); c[z] = q * ((.78 + .32 * smooth(0, .9, T)) * (.92 + .16 * id_) * (1 - .12 * (1 - st_)))[:, None]; e_[z] = es * .6; hm[z] = .0010 * st_; r[z] = .84
def hard(k, P, sv, N, ed):
    c, hm, r, e_ = Beast._hard(K, k, P, sv, N, ed); i = np.floor(sv / 2 + 1e-4).astype(int); z = np.isin(i, [K.pi[q] for q in ('breast', 'coat', 'ruby', 'tails', 'colO', 'colI')]); l = lit(P[z], N[z]); e_[z] += (X('#ff2a48') * .10 + c[z] * X('#ff5a60') * 2.2) * l[:, None]; z = np.isin(i, [K.pi[q] for q in ('breast', 'coat')]); a_, g_ = vein3(P[z]); q0 = i == K.pi['colI']; t_ = np.clip(sv[q0] - 2 * K.pi['colI'], 0, 1); Pc = P[q0]; an = np.arctan2(Pc[:, 0], Pc[:, 2]) * .16; th_ = noise3(np.stack([an * 150, Pc[:, 1] * 9, 0 * an], 1), 1., 3) - .5; th2 = noise3(np.stack([an * 420, Pc[:, 1] * 22, 0 * an + 3], 1), 1., 2) - .5; rg_ = .5 + .5 * np.sin(t_ * 6.283 * 12 + 2.5 * th_); cc = ramp(['#1e0712', '#4a1428', '#8a3a4e', '#702a40', '#2e0e1e'], np.clip(t_ + .10 * th_, 0, 1)) * (1 + .95 * th_ + .60 * th2)[:, None] * (.80 + .28 * rg_)[:, None]; c[q0] = mix(cc, X('#c0586c'), smooth(.16, .30, th_) * .35 * smooth(.15, .4, t_) * smooth(1., .75, t_)); hm[q0] = .0011 * rg_ + .0012 * th_; r[q0] = .62; e_[q0] = c[q0] * (.10 + .9 * lit(Pc, N[q0]))[:, None]; c[z] = mix(c[z], X('#ff6a80'), np.clip(a_, 0, 1) * .95); c[z] = mix(c[z], X('#8a1a5a'), np.clip(g_ * (1 - a_), 0, 1) * .30); e_[z] += X('#ff3a5c') * (a_ * .95)[:, None] + X('#b01a60') * (g_ * .12)[:, None]; velvet(c, hm, r, e_, i == K.pi['velvet'], P, np.clip(sv - 2 * i, 0, 1)); hr = np.exp(-np.clip(rad_(P[z]) - .062, 0, 1) / .020) * (P[z][:, 2] > .08); c[z] = mix(c[z], X('#8a1a34'), hr * .72); e_[z] += X('#c01c3c') * (hr * .16)[:, None]; return c, hm, r, e_
K._hard = hard
niche = lambda A_, N, q, P: (lambda z: (z * smooth(.100, .050, rad_(P)) , '#64081e', .40))(smooth(-.006, -.020, field(BODY, P)) * (P[:, 1] > .9) * (P[:, 1] < 1.3))
nicheo = lambda A_, N, q, P: (smooth(-.002, -.010, field(BODY, P)) * (P[:, 1] > .9) * (P[:, 1] < 1.3) * (P[:, 2] > .05), '#1a0a18', 0.)
glowf = lambda A_, N, q, P: (np.clip(lit(P, N), 0, .7) * smooth(.090, .034, rad_(P)), '#b01836', .32)
veinf = lambda A_, N, q, P: (lambda z: (np.clip(z[0] + .12 * z[1], 0, 1), '#ff4a68', .8))(vein3(P))
bare = lambda A_, N, q, P: (smooth(.32, .40, A_[:, 0]) * 1., '#3a1a30', 0.)
smk = lambda A_, N, q, P: (smooth(.70, .25, P[:, 1]) * smooth(.3, .2, A_[:, 0]), '#3a1850', .04)
def poly_(pts, col, e=.010, zmin=.02, glow=0.): pts = catmull(np.c_[pts + pts[:1], np.zeros(len(pts) + 1)], 90)[:-1, :2]; return lambda A_, N, q, P: (smooth(e, -e, poly(np.abs(q[:, 0]), q[:, 1], pts)) * (q[:, 2] > zmin) * (N[:, 2] > -.2) * .8, col, glow)
mask = K.m_head('#664460', (.090, -.050, .14), (.110, .085, .14), .6); bridge = K.m_head('#4d3260', (0, .050, .215), (.075, .100, .085), .7); over = K.m_head('#38224a', (.105, .070, .150), (.120, .070, .10), .7); muz = K.m_head('#80647c', (0, -.060, .235), (.078, .056, .080), .5); shadow = poly_([(.046, .150), (.082, .182), (.134, .172), (.190, .128), (.216, .066), (.186, .100), (.138, .136), (.088, .150)], '#33203a'); nosep = K.m_head('#7a566e', (0, -.018, .285), (.030, .030, .034), .25)
LP = [K.hp(K.hit(h(0, y, .10), V(x, 0, 1 - 2.6 * x), .4)[0][None])[0] for x, y in zip(np.linspace(0, .50, 26), np.interp(np.linspace(0, .50, 26), [0, .06, .18, .30, .40, .50], [-.084, -.092, -.095, -.090, -.090, -.098]))]
LP = []
for x in np.linspace(0, .62, 30):  # the painted lip follows the real cut
    y = -.09
    for _ in range(5): w_ = K.hit(h(0, y, .10), V(x, 0, 1 - 1.3 * x), .4)[0]; y = (K.my(w_[None])[0] - hc[1]) / H
    LP.append(K.hp(w_[None])[0])
LP = [q for q in LP if q[2] > .125]; LP = LP + [LP[-1] + V(.014, .014, -.012), LP[-1] + V(.024, .036, -.026)]; lips = K.m_line('#14060d', LP, .0070, head=True)
lipf = lambda A_, N, q, P: (smooth(.0125, .0060, np.abs(P[:, 1] - K.my(P)) / H) * smooth(.060, .045, np.abs(q[:, 0])) * smooth(.15, .18, q[:, 2]), '#14060d', 0.)
toes = lambda A_, N, q, P: (smooth(.76, .72, P[:, 1]) * (P[:, 2] > .10) * smooth(.05, .07, A_[:, 0]) * .75, '#6a3a56', 0.)
mouth_ = K.m_line('#14060d', LP, .0042, head=True)      # only the split of the mouth, no lips, no eye shadow
K.coat('#17101c', '#241729', '#3a2438', 'fur', .030, .8, tone=.18, gap=.35, nose=None, mouthc='#1a0610', rough=.7, marks=[smk, bare, toes, mask, bridge, muz, nosep, mouth_, nicheo, niche, glowf, veinf], sizef=lambda q: np.where(np.linalg.norm((q - K.hc) / H, axis=1) < .36, .012, .026))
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
GL = []
def glow_(c, r_, bone, a=1.): GL.append((V(*c), r_, bone, a))
def glows(bn, bi, one, S):
    """a small soft light round every splinter"""
    y, x = np.mgrid[0:64, 0:64] / 31.5 - 1; d = np.hypot(x, y); a = np.clip(np.exp(-(d / .34) ** 1.4) * .85 * smooth(1., .7, d), 0, 1); c = np.ones((64, 64, 3)) * X('#ff4468'); im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); q = np.array([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], float); n = len(GL); ax = align((0, 1, 0))
    return dict(name='glows', v=np.vstack([g[0] + q * g[1] for g in GL]), n=np.tile(V(0, 0, 1), (n * 4, 1)), uv=np.tile((q[:, :2] + 1) / 2, (n, 1)), f=np.vstack([np.array([[0, 1, 2], [0, 2, 3]]) + 4 * i for i in range(n)]), w=np.vstack([one(4, g[2]) for g in GL]), color=Image.fromarray(np.dstack([np.asarray(im(c)), (a * 255 * .62 + .5).astype(np.uint8)]), 'RGBA'), emit=im(c * .9), rough=1., double=True, blend=True, groups=[(2 * i, 2 * i + 2) for i in range(n)])
# ============================================================ the element: cold flames of shadow. The outer wing edges and the tail burn on in them
FLM = []; NC = 4
def flame(p, d, n, L_, w, bone, turn=.6, seed=0., mirror=True, tilt=0., m=16):
    """one tongue: dark in the middle, violet along the edge, thin at the end. Two sheets cross in it, so that it has a body"""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(n, d); t = np.linspace(0, 1, m); an = turn * t ** 1.6 + .30 * np.sin(t * 5.2 + seed) * t; T = d * np.cos(an)[:, None] + s_ * np.sin(an)[:, None]; C = V(*p) + np.r_[np.zeros((1, 3)), np.cumsum(T[:-1], 0)] * L_ / (m - 1) + n * (.07 * L_ * np.sin(4. * t + seed * 1.7) * t)[:, None]; w_ = w * np.interp(t, [0, .22, .55, .82, 1], [.70, 1., .84, .46, .10])
    for q, k in ((tilt, 1.), (tilt + 1.25, .62)):
        S_ = np.cross(n, T) * np.cos(q) + n * np.sin(q); M_ = np.cross(T, S_); W_ = w_ * k; v = np.stack([C - S_ * W_[:, None], C + M_ * (W_ * .22)[:, None], C + S_ * W_[:, None]], 1).reshape(-1, 3); nn = unit3(np.stack([M_ - S_ * .5, M_, M_ + S_ * .5], 1).reshape(-1, 3)); j = len(FLM) % NC; uv = np.stack([np.tile((j + np.array([.02, .5, .98])) / NC, m), np.repeat(t * .996 + .002, 3)], 1); f = np.array([z for r in range(m - 1) for i in range(2) for a in [r * 3 + i] for z in ([a, a + 1, a + 3], [a + 1, a + 4, a + 3])]); FLM.append((v, nn, uv, f, bone, mirror))
def flames(bn, bi, one, S):
    pr = lambda q: q[:-1] + 'L' if q[-1] == 'R' and q[:-1] + 'L' in bi else q; v, n, uv, f, w, gr, o = [], [], [], [], [], [], 0
    for a, b_, c_, d, q, m in FLM:
        for k in range(2 if m else 1): e_ = V(-1, 1, 1) if k else 1.; gr.append((sum(map(len, f)), sum(map(len, f)) + len(d))); v.append(a * e_); n.append(b_ * e_); uv.append(c_); f.append((d[:, ::-1] if k else d) + o); w.append(one(len(a), pr(q) if k else q) if isinstance(q, str) else (lambda g_, q: one(len(a), q[0]) * (1 - g_) + one(len(a), q[1]) * g_)(smooth(.08, .80, c_[:, 1])[:, None].astype(np.float32), [pr(z) if k else z for z in q])); o += len(a)
    cw = S // 4; y, x = np.mgrid[0:S, 0:cw * NC]; j = x // cw; u = (x % cw + .5) / cw * 2 - 1; t = (y + .5) / S; N3 = lambda a, b_, h_, o_=3: noise3(np.stack([a, b_, h_], -1).reshape(-1, 3), 1., o_).reshape(S, cw * NC) - .5; n1 = N3(u * 1.2 + j * 7.1, t * 2.6, j * 3.3 + 0 * t); n2 = N3(u * 4.2 + j * 5.3 + 1.2 * n1, t * 1.7, j * 1.7 + 0 * t); q = np.abs(u + .55 * n1 * smooth(.05, .6, t)); lick = q + 1.5 * n2 * smooth(.12, .8, t); a = smooth(1.0, .80, lick) * smooth(.0, .07, t) * smooth(1.0, .66, t + .30 * n2) * (np.abs(u) < .97); rim = smooth(.38, .84, lick) * smooth(.04, .30, t)
    c = mix(ramp(['#05030c', '#0b0718', '#1a0e36', '#3a1f7a'], np.clip(t * .8 + .7 * n2, 0, 1).ravel()).reshape(S, cw * NC, 3), X('#7a46d8'), rim * .72); c = mix(c, X('#c79aff'), smooth(.72, .95, lick) * .45 * smooth(.1, .4, t)); em = c * (.05 + .55 * rim)[..., None]; im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='flames', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray(np.dstack([np.asarray(im(c)), (a.clip(0, 1) * .93 * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(em), rough=.95, double=True, blend=True, groups=gr)
C6 = [catmull(np.array(q, float), 60) for q in RIBS]
for i, ks, L_, w in ((2, (.03, .12, .21, .31, .41, .51, .61, .71, .81, .91), .44, .084), (3, (.04, .15, .27, .39, .51, .64, .78), .38, .076)):
    pv = lerp(C6[i][50], C6[i + 1][50], .5); B(f'veil{3 + i}R', 'wcR', pv); B(f'veil{3 + i}L', 'wcL', pv * V(-1, 1, 1))
    for z, k in enumerate(ks):
        e = 1 - BAY[i] * np.sin(np.pi * k) ** .72; at_ = lambda t_: lerp(*[np.array([np.interp(t_, np.linspace(0, 1, 60), c_[:, a]) for a in range(3)]) for c_ in (C6[i], C6[i + 1])], k); p = at_(e * .84); d = unit(at_(e) - at_(e * .80)); sd = i * 3 + z * 1.7; flame(p + V(0, 0, (-.018, -.006, .010)[z % 3]), d + V(.06, .22 + .14 * np.sin(sd * 1.9), -.14), V(0, .1, 1), L_ * (1 + .38 * np.sin(sd * 2.3)), w * (1 + .22 * np.sin(sd)), ('wcR', f'veil{3 + i}R'), (.55 + .55 * np.sin(sd * 1.3)), sd, True, .25 * np.sin(sd * 3))
B('veil8', 'tail2', TL[34])
for i, u in enumerate((26, 29, 32, 35, 37, 38)): a = i * 2.4; flame(TL[u] + V(np.sin(a), 0, np.cos(a)) * .010, V(np.sin(a) * .22, -.62, -.70), V(np.cos(a), .2, np.sin(a)), .40 + .08 * np.sin(i * 2.), .064 - .003 * i, ('tail2', 'veil8'), .5 * (-1) ** i, i * 1.9, False)
def ground():
    """the lowest point of the posed creature, so that the shadow really lies on the ground"""
    def Rm(p, y, r): cx, sx, cy, sy, cz, sz = np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    bl = b.bones; par, at = {q[0]: q[1] for q in bl}, {q[0]: V(*q[2]) for q in bl}
    def wm(q):
        if q is None: return np.eye(3), np.zeros(3)
        R_, t_ = wm(par[q]); r_ = Rm(*K.pose.get(q, [0, 0, 0])); o_ = at[q]; M_ = R_ @ r_; return M_, R_ @ (o_ - r_ @ o_) + t_
    y = [(lambda M: (M[0] @ p + M[1])[1])(wm(q)) for q, p in LOW]; return min(y)
LOW = []
def wingshade(bn, bi, one, S):
    """its shadow on the ground, for the picture (bone perch): the open wings once more, wider than they are"""
    from PIL import ImageDraw
    from scipy.ndimage import gaussian_filter
    Z = 640; XR, Y0, Y1 = 2.35, -.35, 1.75; im = Image.new('L', (Z, Z), 0); dr = ImageDraw.Draw(im); q = lambda P_: [((x / XR * .5 + .5) * Z, (y - Y0) / (Y1 - Y0) * Z) for x, y in P_]; k_ = np.linspace(0, 1, 26); O = [(0, 1.20), (.14, 1.24)] + [tuple(p[:2]) for p in C6[1][20:]] + [tuple(p[:2]) for p in C6[2]]
    for i in (2, 3, 4, 5, 6): O += [tuple(lerp(*[np.array([np.interp(1 - BAY[i] * np.sin(np.pi * k) ** .72, np.linspace(0, 1, 60), c_[:, a]) for a in (0, 1)]) for c_ in (C6[i], C6[i + 1])], k)) for k in k_]
    O = np.array(O + [(.0, .10)]) * V(1.22, .82, 0)[:2]; [dr.polygon(q(O * V(s_, 1, 0)[:2]), fill=255) for s_ in (1, -1)]; [dr.polygon(q([(s_ * .02, 1.15), (s_ * .16, 1.30), (s_ * .42, 1.72), (s_ * .30, 1.25), (s_ * .16, 1.02)]), fill=255) for s_ in (1, -1)]; A = np.asarray(im, float) / 255; gy = (np.arange(Z) + .5) / Z; far = smooth(.1, .95, gy)[:, None]; a = gaussian_filter(A, 5) * (1 - far) + gaussian_filter(A, 15) * far; yy, xx = np.mgrid[0:Z, 0:Z] / Z; n1 = noise3(np.stack([xx * 9, yy * 9, 0 * xx], -1).reshape(-1, 3), 1., 3).reshape(Z, Z); a = a * (.80 + .30 * n1) * smooth(0, .05, xx) * smooth(1, .95, xx); rim = np.exp(-((a - .38) / .16) ** 2); c = mix(np.ones((Z, Z, 3)) * X('#080512'), X('#3a2380'), rim * .55)
    YG_ = min(ground(), .0) + .004; print('ground', round(YG_, 3)); u_ = unit(V(-.62, 0, -1.)); s_ = V(-u_[2], 0, u_[0]); vv, uv = [], []
    for i in range(5):
        for k in range(5): p, q_ = k / 4, i / 4; vv.append(V(0, YG_, .22) + s_ * (p - .5) * XR + u_ * (Y0 + (Y1 - Y0) * q_)); uv.append((p, q_))
    f = np.array([z for i in range(4) for k in range(4) for z in ([i * 5 + k, (i + 1) * 5 + k, i * 5 + k + 1], [i * 5 + k + 1, (i + 1) * 5 + k, (i + 1) * 5 + k + 1])]); vv = np.array(vv); f = f if np.cross(vv[f[0, 1]] - vv[f[0, 0]], vv[f[0, 2]] - vv[f[0, 0]])[1] > 0 else f[:, ::-1]; im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='wingshade', v=vv, n=np.tile(V(0, 1., 0), (len(vv), 1)), uv=np.array(uv), f=f, w=one(len(vv), 'perch'), color=Image.fromarray(np.dstack([np.asarray(im(c)), (a.clip(0, 1) * .84 * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(c * rim[..., None] * .10), rough=1., double=True, blend=True, groups=[(0, len(f))])
B('perch', 'root', (0, 0, 0))
for i, q in enumerate(FI):
    d = unit(q[-1] - q[-2]); r_ = (.0190, .0175, .0160, .0140)[i]
    for s_ in (1, -1): m_ = V(s_, 1, 1); bn_ = 'wcR' if s_ > 0 else 'wcL'; LOW.append((bn_, (q[-1] + d * (.080 + r_ * 5.5)) * m_)); gem((q[-1] + d * .080) * m_, d * m_ + V(0, -.15, 0), r_ * 5.5, r_, bn_, i); glow_((q[-1] + d * .080) * m_ + V(0, 0, -.004), r_ * 4.2, bn_)
rs = np.random.default_rng(5); B('bowa', 'chest', V(0, 1.9, -.12)); B('bowb', 'chest', V(0, 1.9, -.26))  # two rows of splinters. Two groups in each row: so they only hover, they do not circle
for row, (n_, RX, RY, Y_, z_, big) in enumerate(((13, 1.16, 1.00, 1.38, -.12, 1.), (18, 1.30, 1.13, 1.38, -.27, .50))):
    bw = 'bowa' if row == 0 else 'bowb'; [B(f'orb{1 + i + 2 * row}', bw, V((.62, -.62)[i], 2.12, z_)) for i in range(2)]
    for i in range(n_): u = (i + .5) / n_; a = np.radians(lerp(33, 147, u)) + rs.uniform(-.02, .02); mid_ = np.sin(np.pi * u) ** 1.2; p = V(RX * np.cos(a), Y_ + RY * np.sin(a) + rs.uniform(-.018, .018), z_ + rs.uniform(-.03, .03)); L_ = big * lerp(.070, .165, mid_) * (1 + .22 * (-1) ** i); gem(p, V(np.cos(a) + rs.uniform(-.15, .15), np.sin(a), rs.uniform(-.2, .2)), L_, L_ * .185, f'orb{1 + int(u > .5) + 2 * row}', i + .3); glow_(p - V(0, 0, .006), L_ * .85, f'orb{1 + int(u > .5) + 2 * row}')
K.extra = [heart, gems, glows, flames]
_wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one, 512) for g in K.extra], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('glows', 'flames', 'wingshade'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
        if m['name'].startswith('eye'): m['pbrMetallicRoughness']['roughnessFactor'] = .85
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ============================================================ pose: just landed out of the night: back curved, one wing swung forward and low, the other still high behind, face to us, tail and shadow blown to one side
K.pose = dict(hips=[-.20, .0, -.05], spine=[.12, .03, -.03], chest=[.15, .03, -.05], neck=[-.02, .18, .02], head=[.0, .34, .07], waR=[.02, -.24, -.16], wbR=[0, -.08, -.03], wcR=[.03, -.14, .0], waL=[-.02, -.10, -.26], wbL=[0, -.05, -.10], wcL=[-.03, -.10, -.10], earR=[.05, -.06, -.05], earL=[-.05, .15, .06], tail0=[.10, .03, -.20], tail1=[.08, .05, -.24], tail2=[.06, .06, -.28], veil8=[.05, 0, -.45], bowa=[0, .04, .09], bowb=[0, .04, .09], veil5R=[0, 0.38, 0.16], veil6R=[0, 0.36, 0.1], veil7R=[0, 0.32, 0.04], veil5L=[0, -0.06, -0.14], veil6L=[0, -0.06, -0.18], veil7L=[0, -0.06, -0.2], baR=[-.40, .06, .06], bbR=[.30, 0, 0], bcR=[-.14, 0, 0], baL=[.02, -.06, -.04], bbL=[.10, 0, 0], bcL=[-.06, 0, 0])
# ============================================================ magic for the game: the pulse runs from the heart outwards, the shadow flames flow and let go of small wisps
from wonder import wonder
_fm = cKDTree(np.abs(np.vstack([q[0] for q in FLM])) * V(1, 0, 0) + np.vstack([q[0] for q in FLM]) * V(0, 1, 1)); _ft = np.concatenate([q[2][:, 1] for q in FLM])
def fl_(a, b_, k=1.):
    def f(A_, N, q, P): d, i = _fm.query(A_); return k * (d < .004) * smooth(a, b_, _ft[i]), '#000000', 0.
    return f
wonder(K, shed=[fl_(.5, .85)], into='smoke', flow=[fl_(.1, .9, .8), ('tails', .4)], trace='shadow', colors=['#140e38', '#7a2a9a', '#ff5a78'], heart=(0, 1.085, .158), pulse=1.6, power='orb', reach=.22)
if __name__ == '__main__': K.save(tris=23000)
