"""ICE 3. Emperor penguin. ANTARCHON, the Knight of the Long Night.
ONE IDEA: the bird that stands on the windward side all winter, until the storm has made him a knight. Silent, upright, courteous.
Why he is ice: emperors are the only animals that breed in the Antarctic winter. Every part comes from there:
  * the true emperor line: a tall drop, proud breast, small head, short legs, feet flat on the ice.
  * the CAPE: rime. Wind-blown fog really freezes into feathers, on the windward side, layer over layer. It starts as his own shoulder plumage and turns into ice on its way to the ground.
  * the flippers, half as long again as in life: stiff, curved, ground to a clear edge by the wind.
  * the gold at the throat every emperor carries: the only warm light in the long night.
  * HIS RING: the halo that ice crystals draw round the low polar sun, with its two bright side suns. It grows out of the frost on his nape and stands behind his head.
  * a brow of swept-back feathers, like a visor that has been raised to greet somebody.
SHAPE MOTIF: the long curved blade (flipper, cape feather, brow, bill), set against one perfect circle.
FLOW: from the bill over the brow and down the neck, over the shoulders, down the cape to the floor. COLOUR: night black / snow white / ice, and a little gold, the only thing that glows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_
GLOW = '#ffc85a'
X_ = hexc
NIGHT, INK, SLATE, BLUE, SNOW, SHADOW, GOLD, LEMON, CORAL = [X_(q) for q in ('#141a28', '#0a0d15', '#2b3950', '#5d7a9e', '#fafcff', '#b9cbe2', '#f7a91e', '#ffe08a', '#e8784a')]
def dense_unwrap(groups):
    """Texture density by region. groups: (scale, test of the triangle centre), first hit counts. The library enlarges the head with one hard cut, which smears every triangle that crosses it; here each region is cut free and enlarged as a whole, so nothing is stretched. Lives in this file only."""
    base = kit_.unwrap
    def f_(v, f, n, size):
        c = v[f].mean(1); g = np.full(len(f), len(groups)); sc = [k for k, _ in groups] + [1.]
        for i, (_, t) in list(enumerate(groups))[::-1]: g[t(c)] = i
        m = len(v); mi, f2, uv = base(np.concatenate([v * k for k in sc]), f + (g * m)[:, None], np.concatenate([n] * len(sc)), size); return mi % m, f2, uv
    kit_.unwrap = f_
def shingle(r, c):
    """Rows of little feathers in the coordinates of a part (r counts rows towards the tip, c counts across): height, one random number per feather, bright tip edge."""
    i = np.floor(r); fr = r - i; fx = lambda i_: (c + .5 * (i_ % 2)) - np.floor(c + .5 * (i_ % 2)) - .5; b_ = 1 - 1.7 * fx(i) ** 2; nxt = fr > b_; i = i + nxt; q = np.where(nxt, fr - 1, fr); b_ = 1 - 1.7 * fx(i) ** 2; d = b_ - q; col = np.floor(c + .5 * (i % 2)); return .0012 * smooth(1.4, .1, d), np.modf(np.abs(np.sin(i * 12.9898 + col * 78.233) * 43758.5453))[0], smooth(.20, .02, d)
class Knight(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        k = p.get('kind'); n = len(t)
        if k == 'frost':     # a cape feather. t: root to tip, x: across (0..1, .5 is the quill); 'a' says how far the ice has got
            u = x * 2 - 1; a = p['a']; f = N @ unit(V(.45, .60, .66)); bar = .5 + .5 * np.cos((t * 1.0 + np.abs(u) * -.16) * 6.283 * 15); q = np.exp(-(u / .085) ** 2) * smooth(1., .8, t); root = mix(mix(NIGHT, X_('#1f4166'), a), mix(SLATE, X_('#3f7fb4'), a), smooth(0, .5, t)); ice = ramp(['#24466f', '#4f93c9', '#9fd6f2', '#e9f8ff'], np.clip(t * .75 + a * .28 + .10 * f, 0, 1))
            c = mix(root * np.ones((n, 3)), ice, smooth(.62 - a * .75, 1.05 - a * .75, t + .05 * bar)); c = c * (1 + .30 * f)[:, None] * (.88 + .16 * bar)[:, None]; rim = np.maximum(smooth(.70, .96, np.abs(u)) * smooth(.12, .40, t), smooth(.88, 1., t)); c = mix(c, X_('#d9f2fd'), rim * (.42 + .22 * a)); c = mix(c, X_('#6fb4dd'), .7 * smooth(.55, .95, N[:, 1]) * smooth(.12, .03, P[:, 1])); c = mix(c, X_('#e6f7ff'), q * (.30 + .30 * a) * smooth(.05, .3, t)); return c, .0022 * bar + .003 * q, .62 - .34 * a * smooth(.2, .8, t), c * (.05 * a * smooth(.3, 1., t))[:, None]
        if k == 'ice': f = N @ unit(V(.45, .65, .60)); c = ramp(p['c'], np.clip(t + .12 * f, 0, 1)) * (1 + .34 * f)[:, None]; c = mix(c, X_('#f0fbff'), .8 * smooth(.70, .98, np.abs(x * 2 - 1) if p.get('two') else x)); return c, 0 * t, np.full(n, .16), c * (p['glow'])[:, None] if np.ndim(p['glow']) else c * p['glow']
        if k == 'halo':      # t runs once round the ring, 0 and 1 at the bottom; the side suns sit at a quarter and three quarters
            f = N @ unit(V(.45, .65, .60)); sun = np.exp(-((np.abs(t - .5) - .235) / .017) ** 2); lo = smooth(.16, .0, np.minimum(t, 1 - t)); c = mix(X_('#5db4e6') * np.ones((n, 3)), X_('#d6f1fd'), smooth(-.5, .8, f)); c = mix(c, X_('#f6fdff'), .75 * smooth(.75, 1., x)); c = mix(c, X_('#ffcf73'), sun * .9); c = mix(c, X_('#dcebf7'), lo * .7); return c, 0 * t, np.full(n, .18), c * (.16 + 1.1 * sun)[:, None] * (1 - lo)[:, None]
        if k == 'lining': fo = .5 + .5 * np.cos(x * 6.283 * 7); c = mix(mix(NIGHT, X_('#1c3f66'), .5) * np.ones((n, 3)), X_('#3b7fb8'), smooth(.2, 1., t) * (.35 + .65 * fo)); return c, 0 * t, np.full(n, .55), 0 * c
        if k == 'flip':
            g = np.sign(P[:, 0:1]) * V(1, 0, 0) + V(0, 1, 1); out = smooth(-.05, .20, (N * g) @ FN); T_ = lerp(p['t0'], p['t1'], t); st = noise3(P * V(1, .30, 1), 120., 2) - .5; sc = noise3(P, 16., 2) - .5; hp, rp, ep = shingle(T_ * 30, x * 8); e = np.abs(x * 2 - 1); back = x < .5
            c = mix(mix(SHADOW, SNOW, .6) * np.ones((n, 3)), mix(NIGHT * np.ones((n, 3)), SLATE, .20 + .50 * T_), out) * (1 + .35 * st * out + .10 * st + .55 * (rp - .5) * out)[:, None]; c = mix(c, BLUE, ep * out * .30); w = np.where(back, lerp(.62, .34, T_), lerp(.88, .58, T_)); ic = np.maximum(smooth(w, w + .16, e + .16 * sc) * smooth(.24, .42, T_), smooth(.86, .97, T_ + .05 * sc)); ice = ramp(['#4d9ad0', '#a5dcf5', '#eefaff'], np.clip(e * .8 + .25 * T_ - .15 + .25 * st, 0, 1)); c = mix(c, ice, ic * .92); return c, (.0010 * st + hp) * out * (1 - ic), lerp(.62, .22, ic), c * (.05 * ic)[:, None]
        if k == 'bill':
            c = mix(X_('#0f1219') * np.ones((n, 3)), X_('#3d4756'), smooth(.25, 1., N[:, 1]) * .8); st = noise3(P * V(1, 1, .25), 90., 2) - .5; c = c * (1 + .25 * st)[:, None]
            if p['low']: w = .20 * np.sin(np.pi * np.clip((t + .04) / .86, 0, 1)) ** .8; s_ = smooth(w + .02, w - .03, np.abs(x - .60)) * (t < .82); o_ = mix(X_('#ff9a3a') * np.ones((n, 3)), CORAL, smooth(.2, .8, t)); c = mix(c, o_ * (1 + .15 * st)[:, None], s_)
            else: nl = np.exp(-(((t - .22) / .06) ** 2 + ((x - .30) / .05) ** 2)); c = c * (1 - .7 * nl)[:, None]
            return c, .0008 * st, np.full(n, .30), 0 * c
        if k == 'visor': u = x * 2 - 1; q = np.exp(-(u / .10) ** 2); bar = .5 + .5 * np.cos((t - np.abs(u) * .2) * 6.283 * 13); c = mix(INK * np.ones((n, 3)), SLATE, smooth(.1, .8, t) * .9) * (.84 + .24 * bar)[:, None]; rim = np.maximum(smooth(.62, .95, np.abs(u)) * smooth(.10, .4, t), smooth(.80, 1., t)); c = mix(c, X_('#bfe6f8'), rim * .85); c = mix(c, BLUE, q * .5); return c, .0012 * bar, np.full(n, .5), 0 * c
        return super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(s, P, N)
K = Knight('ice_03'); b = K.b; B = b.bone
def pal(n, kind, c=('#ffffff',), glow=0., **k): K.pal(n, list(c), glow=glow); K.pals[n].update(kind=kind, **k)
CP = [f'cape{i}' for i in range(6)]
for i, q in enumerate(CP): pal(q, 'frost', a=i / 5.)
pal('lining', 'lining'); pal('flipb', 'flip'); pal('flipc', 'flip'); pal('billu', 'bill', low=0); pal('billl', 'bill', low=1); pal('ice', 'ice', ['#cfe9f8', '#6fbfe8', '#3f97d4', '#bfeafb', '#f4fdff'], .06); pal('edge', 'ice', ['#5f86ad', '#7fc4e8', '#c9effc', '#ffffff'], .06, two=1); pal('halo', 'halo'); pal('visor', 'visor'); K.pal('claw', ['#0d0f16', '#3b4252', '#8d98a8'])
rj = lambda a: K.r.uniform(-a, a)
# ================= body: one tall drop. The line of the breast runs unbroken from the throat to the feet
H = K.H = .66; HC = K.hc = V(0, 1.545, .045); K.S, K.L, K.G, K.leg = 1.1, .3, .2, .3
ST = np.array([(.150, -.020, .135, .130), (.26, -.012, .186, .172), (.42, .002, .232, .210), (.62, .028, .262, .240), (.80, .066, .272, .260), (.97, .096, .258, .252), (1.10, .084, .222, .214), (1.215, .056, .164, .164), (1.33, .034, .117, .124), (1.44, .034, .104, .114)])      # height, middle, half width, half depth
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .34, 0]); B('spine', 'hips', [0, .62, .02]); B('chest', 'spine', [0, .92, .03]); NK = [V(0, 1.20, .03), V(0, 1.34, .03)]; K.nk = NK; K.nb = NK[0]; B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, -.12, -.06) * H); B('jaw', 'head', HC + V(0, -.05, .10) * H); B('halo', 'neck', [0, 1.36, -.12])
yy = np.linspace(ST[0, 0], ST[-1, 0], 26); SI = np.array([[PchipInterpolator(ST[:, 0], ST[:, j])(y) for j in (1, 2, 3)] for y in yy])
for i in range(25): bn = 'hips' if yy[i] < .47 else 'spine' if yy[i] < .78 else 'chest' if yy[i] < 1.20 else 'neck'; b.slab(bn, V(0, yy[i], SI[i, 0]), V(0, yy[i + 1], SI[i + 1, 0]), SI[i, 1], SI[i + 1, 1], V(0, 0, 1), (SI[i, 2] + SI[i + 1, 2]) / (SI[i, 1] + SI[i + 1, 1]), .06)
b.ell('chest', [0, .965, .185], [.175, .165, .160], .10); b.ell('hips', [.095, .235, .060], [.105, .130, .120], .07); b.cap('neck', V(0, 1.38, .035), HC + V(0, -.02, -.01), .108, .098, .05)
b.ell('chest', [.175, 1.085, .010], [.085, .100, .105], .07)                                                                                      # shoulder
# feet: short feathered shank, three strong toes with webs, heel down
FT = [V(.105, .30, .02), V(.118, .135, .035), V(.120, .055, .020)]; p_ = 'hips'
for q, j in zip('abc', FT): K.pair('b' + q, p_, j); p_ = 'b' + q
b.cap('baR', FT[0], FT[1], .105, .070, .05); b.cap('bbR', FT[1], FT[2], .066, .050, .04); b.ell('bcR', V(.120, .046, .040), [.056, .044, .070], .03); K.claws = []
TOE = [(-24, .140), (3, .172), (30, .146)]
for a, l in TOE: d = V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))); o = V(.120, .036, .050); m_ = o + d * l * .55 + V(0, .010, 0); e_ = o + d * l + V(0, -.010, 0); b.cap('bcR', o, m_, .037, .034, .02); b.cap('bcR', m_, e_, .034, .026, .014); K.claws.append(('bcR', e_ + d * .012, unit(d + V(0, -.25, 0)), 1.35))
for a0, a1, l in ((-24, 3, .142), (3, 30, .146)):
    d0, d1 = [V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))) for a in (a0, a1)]
    for t in (.3, .5, .7, .88): b.slab('bcR', V(.120, .026, .050) + d0 * l * t, V(.120, .026, .050) + d1 * l * t, .030, .030, V(0, 1, 0), .50, .016)
b.cap('bcR', V(.120, .034, .02), V(.118, .026, -.050), .030, .020, .02)
# flippers: sabres. Upper arm, wrist, one long curve back to the point
A0, A1, A2 = V(.222, 1.105, .005), V(.335, .900, .000), V(.398, .690, -.020); FL = catmull([A0, A1, A2, V(.432, .480, -.060), V(.432, .310, -.140), V(.408, .165, -.262)], 21); FW = np.interp(np.linspace(0, 1, 21), [0, .16, .40, .65, .85, 1.], [.070, .088, .092, .072, .040, .003]); FN = unit(V(.92, .38, .10))
K.pair('wa', 'chest', A0); K.pair('wb', 'wa', A1); K.pair('wc', 'wb', A2)
for i in range(7): T = unit(FL[i + 1] - FL[i]); n = unit(FN - T * np.dot(FN, T)); bn = ('wa' if i < 6 else 'wb' if i < 11 else 'wc') + 'R'; b.slab(bn, FL[i], FL[i + 1], FW[i] * (1 - .25 * smooth(4, 7, i)), FW[i + 1] * (1 - .25 * smooth(4, 7, i + 1)), n, .22 if i > 3 else .24 + .5 * (1 - i / 4), .05 if i < 2 else .004)
# ================= head: small and fine, a long bill with a slight curve, cheeks smooth like a helmet
c, e = K._c, K._e; h = K.h; K.nz = .60
e('head', (0, .015, -.020), (.158, .150, .205), .05); e('head', (0, -.030, .085), (.112, .100, .125), .06); e('head', (.070, -.035, .030), (.080, .090, .120), .05)
ML = lambda z: np.interp(z, [.10, .24, .34, .43, .52, .60], [-.018, -.020, -.026, -.040, -.062, -.090]); BZ = [.140, .235, .335, .430, .515, .590]; RU = [.056, .045, .036, .028, .020, .011]; RL = [.044, .035, .028, .021, .014, .007]
for i in range(2): b.slab('head', h(0, ML(BZ[i]) + RU[i] * .74 + .001, BZ[i]), h(0, ML(BZ[i + 1]) + RU[i + 1] * .74 + .001, BZ[i + 1] - .03 * i), RU[i] * H, RU[i + 1] * H * (1 - .45 * i), V(0, 1, .05), .76, (.050 if i == 0 else .004) * H)
b.slab('jaw', h(0, ML(BZ[0]) - RL[0] * .62 - .002, BZ[0] - .012), h(0, ML(BZ[1]) - RL[1] * .62 - .002, BZ[1] - .022), RL[0] * H, RL[1] * H * .8, V(0, 1, .05), .64, .040 * H)
AT, LK = (.128, .040, .098), unit(V(.80, .02, .60)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .040)), V(.075, .042, .040) * H, .035 * H, rot(0, 53, 8)); b.ell('head', h(*(a_ - LK * .040)), V(.062, .050, .050) * H, .012 * H, rot(0, 53, 0))
EYES['knight'] = [(-1.14, -.20), (-.62, .10), (.0, .17), (.62, .10), (1.14, -.14), (.74, -.40), (.10, -.54), (-.56, -.46)]
K.look('knight', at=AT, look=tuple(LK), size=.056, top='#331806', low='#a96a20', tilt=0, lid=0, pupil='#080a10', lash='#05070c', slit=.50, tall=.50, iris=(.0, -.16, .74), glow=.10, white='#141a26')
def lid(rng, off, r, d_, k):
    q = K.dec[0]; p = catmull([(*EYES['knight'][i], 0) for i in rng], 9)[:, :2]; o = q['o'] + (q['u'] * p[:, :1] * 1.06 + q['v'] * (p[:, 1:] + off)) * q['z'] + q['d'] * d_ * H
    for i in range(8): b.cap('head', o[i], o[i + 1], r * H * (1 - .4 * abs(i - 4) / 4), r * H * (1 - .4 * abs(i - 3) / 4), k * H)
lid((0, 1, 2, 3, 4), .36, .017, .000, .014); lid((0, 7, 6, 5, 4), -.34, .010, -.006, .016)
K.my = lambda P: K.hc[1] + H * ML((P[:, 2] - K.hc[2]) / H); K.mz = (.12, .60)
K.nline = catmull([V(0, 1.10, .03), NK[0], NK[1], HC], 40); K.bline = catmull([NK[0], V(0, .8, -.05), V(0, .3, -.08)], 40)
K.freeze()
# ================= tools
def add(v, f, tt, xx, pal_, bone, mirror=False): K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.asarray(tt, float) + 2 * K.T(pal_), np.asarray(xx, float)]), 8, bone, mirror))
def plume(C, W, n, pal_, bone, th=.16, fold=.10, saw=0., teeth=0, mirror=True, two=True):
    """A blade or feather along the points C, half widths W, broad face towards n (one vector or one per point): keel in the middle, thin edges, on request a sawn edge like hoarfrost."""
    C, W = np.asarray(C, float), np.asarray(W, float); m = len(C); T = unit3(np.gradient(C, axis=0)); n = np.broadcast_to(np.asarray(n, float), (m, 3)); n = unit3(n - T * (n * T).sum(1)[:, None]); q = np.cross(T, n); t = np.linspace(0, 1, m); X = np.array([-1, -.5, 0, .5, 1.]); Y = np.array([0, .60, 1., .60, 0]); v, tt, xx = [], [], []
    sw = 1 - saw * (np.arange(m) % 2) * (t > .15) if saw else np.ones(m)
    for sg in (1, -1):
        for i in range(m):
            for x_, y_ in zip(X, Y): w_ = W[i] * (sw[i] if abs(x_) == 1 else 1.); back = -T[i] * W[i] * saw * 1.1 * (abs(x_) == 1) * (sw[i] < 1); v.append(C[i] + q[i] * x_ * w_ + n[i] * (y_ * W[i] * th * sg * (1. if sg > 0 else .5) - abs(x_) * W[i] * fold + sg * 2e-5) + back); tt.append(t[i]); xx.append(x_ * .5 + .5)
    f = []
    for g in range(2):
        for i in range(m - 1):
            for j in range(4): a = g * m * 5 + i * 5 + j; f += [[a, a + 1, a + 5], [a + 1, a + 6, a + 5]] if g == 0 else [[a, a + 5, a + 1], [a + 1, a + 5, a + 6]]
    v, f = np.array(v), np.array(f); k = f[len(f) // 4]; f = f if np.dot(np.cross(v[k[1]] - v[k[0]], v[k[2]] - v[k[0]]), n[m // 2]) > 0 else f[:, ::-1]; add(v, f, tt, xx, pal_, bone, mirror)
def spike(p, d, L_, w, bone, pal_='ice', mirror=False, th=.5, n=None):
    """A flat crystal: four faces, sharp edges."""
    d = unit(V(*d)); n = V(0, 0, 1) if n is None else V(*n); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); p = np.asarray(p, float); ring = lambda t, k: [p + d * L_ * t + q * w * k, p + d * L_ * t + n * w * k * th, p + d * L_ * t - q * w * k, p + d * L_ * t - n * w * k * th]; R = [ring(-.12, .6), ring(.28, 1.)]; tip = p + d * L_; v, tt, xx = [], [], []
    for j in range(4): k = (j + 1) % 4; x0, x1 = (1., 0.) if j % 2 == 0 else (0., 1.); v += [R[0][j], R[0][k], R[1][k], R[0][j], R[1][k], R[1][j], R[1][j], R[1][k], tip]; tt += [0, 0, .3, 0, .3, .3, .3, .3, 1.]; xx += [x0, x1, x1, x0, x1, x0, x0, x1, .5]
    v = np.array(v); f = np.arange(len(v)).reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = (nn * (v[f].mean(1) - (p + d * L_ * .3))).sum(1) < 0; f[fl] = f[fl][:, ::-1]; add(v, f, tt, xx, pal_, bone, mirror)
FEA = lambda m: np.interp(np.linspace(0, 1, m), [0, .12, .36, .62, .84, 1.], [.50, .84, 1., .84, .42, .01])
# ================= the cape
NC, S_END = 5, 1.13
TAIL = [V(0, 1.16, -.17), V(0, .92, -.27), V(0, .66, -.33), V(0, .40, -.39), V(0, .16, -.47)]; K.tail = TAIL
for i in range(4): B(f'tail{i}', 'chest' if i == 0 else f'tail{i-1}', TAIL[i])
SE = lambda phi: 1.0 + .045 * smooth(1.7, 3.1, phi) ** 1.5
def cape(phi, s_):
    """The surface the cape lies on. phi: 0 in front, pi at the back; s_: 0 at the neck, 1 where it meets the floor, a little more: it trails behind him."""
    y = 1.255 - 1.243 * min(s_, 1.); d = V(np.sin(phi), 0, np.cos(phi)); yb = max(y, .34); z0, w_, d_ = [float(np.interp(yb, yy, SI[:, j])) for j in range(3)]; r = 1. / np.sqrt((d[0] / w_) ** 2 + (d[2] / d_) ** 2); sh = .060 * np.exp(-((y - 1.10) / .10) ** 2) * np.exp(-((phi - 1.6) / .55) ** 2)
    k = smooth(1.2, 3.1, phi); s1 = min(s_, 1.); fl = s1 ** 2.2 * (.150 + .170 * k) + .045 * s1 * smooth(.0, .3, s1); fold = .044 * s1 ** 1.6 * np.cos(phi * 8. + .4); r += sh + .010 + fl + fold; tr = max(0., s_ - 1.) * 1.25; return V(0, max(y, .026), z0) + d * (r + tr)
LAY = [  # first row at the neck ... last row on the floor: start, length, half width, first angle, how many, how much of it is ice
    (.020, .115, .024, .74, 14, 0), (.070, .145, .029, .84, 13, 0), (.130, .190, .035, 1.00, 12, 1), (.205, .260, .042, 1.66, 8, 1), (.290, .320, .048, 1.68, 8, 2), (.385, .380, .054, 1.68, 8, 3), (.490, .430, .060, 1.66, 8, 4), (.600, .480, .064, 1.64, 8, 4), (.700, .520, .066, 1.62, 8, 5)]
ph = np.linspace(1.66, 2 * np.pi - 1.66, 49)                                                                                                    # lining: deep blue ice, so that the cape is one closed fall
for k_ in range(4):
    a0, a1 = max(.16, .10 + .22 * k_ - .02), (.32 + .22 * k_ + .02) if k_ < 3 else .925; rows = np.linspace(a0, a1, 7); G = np.array([[cape(min(p, 2 * np.pi - p), q) * V(1 if p <= np.pi else -1, 1, 1) - V(np.sin(p), 0, np.cos(p)) * .014 for p in ph] for q in rows]); v = G.reshape(-1, 3); f = np.array([t for i in range(6) for j in range(48) for t in ([i * 49 + j, i * 49 + j + 1, i * 49 + 49 + j], [i * 49 + j + 1, i * 49 + 50 + j, i * 49 + 49 + j])]); tt = np.repeat(rows, 49); xx = np.tile(np.linspace(0, 1, 49), 7)
    for sg in (1, -1): g = v[f[len(f) // 2]]; o = np.dot(np.cross(g[1] - g[0], g[2] - g[0]), g.mean(0) * V(1, 0, 1)) * sg > 0; add(v - V(0, 0, 0) + (0 if sg > 0 else 1) * -.002 * unit3(v * V(1, 0, 1)), f if o else f[:, ::-1], tt, xx, 'lining', f'tail{k_}')
for r_, (s0, L_, w, p0, m_, q) in enumerate(LAY):
    for i in range(m_):
        phi = min(p0 + (np.pi - p0) * (i + (0. if r_ % 2 else .5)) / (m_ - (1. if r_ % 2 else .5)), np.pi); mid_ = phi > np.pi - .02; e_ = SE(phi) + rj(.012); L = min(L_ * K.r.uniform(.90, 1.10) * (1 + .07 * np.cos(phi * 8. + .4) * (r_ > 3)), e_ - s0); g = K.r.uniform(.90, 1.16); M = 15 if r_ > 3 else 10; ts = np.linspace(0, 1, M); dp = 0 if mid_ else rj(.035) * (r_ > 2)
        at_ = lambda t, a=0., o=0.: cape(phi + dp * t + a, s0 + L * t + o); C = np.array([at_(t) for t in ts]); d = V(np.sin(phi), .2, np.cos(phi)); tn = np.array([unit(np.cross(at_(t, .02) - at_(t, -.02), at_(t, 0, .01) - at_(t, 0, -.01))) for t in ts]); tn = np.array([a if np.dot(a, d) > -.2 else -a for a in tn]); C = C + tn * (.004 + .0035 * (len(LAY) - r_) + .022 * ts ** 1.5 * (1. if r_ > 1 else .6))[:, None]
        if mid_: C[:, 0] = 0; tn[:, 0] = 0
        bn = 'chest' if r_ < 3 else f'tail{int(np.clip((s0 - .10) / .22, 0, 3))}'; plume(C, FEA(M) * w * g, tn, CP[q], bn, .14, .18, .13, 0, not mid_)
# tail: a short stiff wedge under the cape, as every penguin has, to lean on
for i, a in enumerate((0., .28, .56)): d = V(np.sin(a) * .8, -.62, -1); p = V(.05 * i, .215, -.165); plume([p, p + unit(d) * .09, p + unit(d) * .18, p + unit(d) * .235], np.array([.030, .034, .026, .002]), V(0, 1, -.5), CP[0], 'hips', mirror=i > 0)
# ================= flippers: one stiff blade, dark outside, pale inside, its edge ground to clear ice by the wind
for bn, i0, i1 in (('wbR', 4, 12), ('wcR', 11, 20)): m = (i1 - i0) * 2 + 1; j = np.linspace(i0, i1, m); L_ = lambda q: np.interp(j, np.arange(21), q); C = np.stack([L_(FL[:, k]) for k in range(3)], 1); W = L_(FW) * 1.04; W[0] *= .6; K.pals['flip' + bn[1]].update(t0=i0 / 20., t1=i1 / 20.); plume(C, W, FN, 'flip' + bn[1], bn, .25, .0)
# ================= bill: two slim halves that close exactly, the upper one a touch longer
def loft(zz, rx, up_, dn_, pal_, bone, seg=20):
    m = 26; q = np.linspace(0, 1, m); I = lambda a: PchipInterpolator(np.linspace(0, 1, len(a)), a)(q); Z, R, U, D_ = I(zz), I(rx), I(up_), I(dn_); v, tt, xx = [], [], []
    for i in range(m):
        for k in range(seg + 1): a = k / seg * 6.283 + np.pi / 2; y_ = np.sin(a); v.append(h(R[i] * np.sign(np.cos(a)) * abs(np.cos(a)) ** .85, ML(Z[i]) + (U[i] if y_ > 0 else D_[i]) * np.sign(y_) * abs(y_) ** .92, Z[i])); tt.append(q[i]); xx.append(1 - abs(k / seg * 2 - 1))
    v = np.array(v); f = np.array([t for i in range(m - 1) for k in range(seg) for t in ([i * (seg + 1) + k, i * (seg + 1) + k + 1, (i + 1) * (seg + 1) + k], [i * (seg + 1) + k + 1, (i + 1) * (seg + 1) + k + 1, (i + 1) * (seg + 1) + k])]); g = v[f[seg]]; c_ = v[:seg].mean(0); f = f if np.dot(np.cross(g[1] - g[0], g[2] - g[0]), g.mean(0) - c_) > 0 else f[:, ::-1]; add(v, f, tt, xx, pal_, bone)
loft([.155, .235, .330, .425, .515, .600], [.054, .040, .030, .0235, .0165, .0015], [.088, .070, .053, .041, .029, .002], [.012, .004, .002, .002, .004, .006], 'billu', 'head')
loft([.150, .235, .325, .410, .490, .570], [.050, .037, .028, .0215, .0145, .0015], [.004, .000, .000, .000, .000, .000], [.060, .046, .035, .027, .018, .003], 'billl', 'jaw')
# ================= brow: the raised visor, three swept blades on each side and one on the crown
def visor(pts, W, lift, mirror=True):
    C, Nn = [], []; m = 13; W = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(W)), W) * H; lift = np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(lift)), lift) * H
    for q, l in zip(catmull(pts, m), lift):
        c_ = V(0, .005, np.clip(q[2], -.10, .10)); d = unit(q - c_); p, n = K.hit(h(*c_), d, .3) if q[2] > -.15 else (None, None)
        if p is None or np.linalg.norm(p - h(*c_)) < .02: p, n = h(*q), d
        C.append(p + n * l); Nn.append(n)
    C = np.array(C); C[1:-1] = (C[:-2] + C[1:-1] * 2 + C[2:]) / 4; plume(C, W, np.array(Nn), 'visor', 'head', .20, .10, mirror=mirror)
visor(((0, .075, .190), (0, .150, .100), (0, .172, -.030), (0, .176, -.170), (0, .166, -.330)), (.016, .052, .068, .052, .001), (.004, .012, .016, .010, .0), mirror=False)
visor(((.026, .082, .190), (.074, .126, .110), (.108, .140, -.020), (.112, .150, -.160), (.096, .146, -.345)), (.012, .036, .046, .038, .001), (.003, .009, .012, .006, .0))
visor(((.058, .076, .178), (.110, .096, .130), (.150, .094, .010), (.158, .104, -.130), (.142, .110, -.310)), (.010, .030, .040, .034, .001), (.004, .014, .012, .006, .0))
# ================= HIS RING: the halo of the winter sun, grown out of the frost on his nape
RC, RR = V(0, 1.560, -.135), .300; RA = unit(V(0, .16, 1)); RU = unit(np.cross(RA, V(1, 0, 0))); RU = RU if RU[1] > 0 else -RU; at = lambda t, r: RC + V(1, 0, 0) * np.sin(t * 6.283) * r * -1 + RU * -np.cos(t * 6.283) * r
n_ = 72; tt, xx, v = [], [], []
def rim_(t):
    o = unit(at(t, 1.) - RC); w = .0100 + .017 * smooth(.24, .0, min(t, 1 - t)) ** 1.5 + .0070 * np.exp(-((abs(t - .5) - .235) / .016) ** 2); c_ = at(t, RR); return [c_ + o * w * 1.7, c_ + RA * w * .62, c_ - o * w * 1.0, c_ - RA * w * .62]
for i in range(n_):
    A_, B_ = rim_(i / n_), rim_((i + 1) / n_)
    for j in range(4):
        k = (j + 1) % 4; tri = [A_[j], A_[k], B_[k], A_[j], B_[k], B_[j]]; cn = at((i + .5) / n_, RR); fl_ = np.dot(np.cross(tri[1] - tri[0], tri[2] - tri[0]), (A_[j] + B_[k]) / 2 - cn) < 0; T_ = [i / n_, i / n_, (i + 1) / n_ - 1e-4, i / n_, (i + 1) / n_ - 1e-4, (i + 1) / n_ - 1e-4]; X__ = [1. if a % 2 == 0 else 0. for a in (j, k, k, j, k, j)]
        if fl_: tri = [tri[a] for a in (0, 2, 1, 3, 5, 4)]; T_ = [T_[a] for a in (0, 2, 1, 3, 5, 4)]; X__ = [X__[a] for a in (0, 2, 1, 3, 5, 4)]
        v += tri; tt += T_; xx += X__
add(np.array(v), np.arange(len(v)).reshape(-1, 3), np.clip(tt, 0, .9999), xx, 'halo', 'halo')
for i in range(52):                                                                                                                             # rime on the ring, pointing away from him: three tall rays, the rest small and uneven
    t = (i + .5 + rj(.25)) / 52; o = unit(at(t, 1.) - RC); L_ = .016 + .026 * K.r.random() ** 2 * smooth(.12, .4, min(t, 1 - t))
    if min(t, 1 - t) > .12 and min(abs(t - .5), abs(abs(t - .5) - .235)) > .012: spike(at(t, RR + .012), unit(o + V(1, 0, 0) * rj(.2)), L_, .0050 + .06 * L_, 'halo', n=RA)
for t, L_ in ((.5, .105), (.265, .070), (.735, .070), (.478, .056), (.522, .056)): o = unit(at(t, 1.) - RC); spike(at(t, RR + .008), o, L_, .0085, 'halo', n=RA)
for i, a in enumerate(np.linspace(1.75, np.pi, 6)):                                                                                              # the collar it grows from
    o = V(np.sin(a) * .135, 1.235, .02 + np.cos(a) * .150); d = V(np.sin(a) * .62, 1.0 - .1 * i / 5, np.cos(a) * .62); L_ = lerp(.13, .20, i / 5); C = np.array([o + unit(d) * L_ * t + V(0, 0, -.02) * t * t for t in np.linspace(-.1, 1, 9)]); plume(C, FEA(9) * lerp(.024, .032, i / 5), V(-np.sin(a), .5, -np.cos(a)), CP[4], 'neck', .16, .10, .26, 0, a < 3.13)
K.claw(.62)
# ================= paint
def ang(P):
    y = P[:, 1]; z0, w_, d_ = [np.interp(y, yy, SI[:, j]) for j in range(3)]; return np.degrees(np.arctan2(np.abs(P[:, 0]) / w_, (P[:, 2] - z0) / d_))
FT_ = cKDTree(FL)
def paint(s, P, N):
    n = len(P); q = s.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; Y = P[:, 1]; a = ang(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; em, ro = np.zeros((n, 3)), np.full(n, .66); hd = Y > 1.40
    D, J = FT_.query(A, workers=-1); fl = (D < FW[J] * 1.08 + .004) & (A[:, 0] > .245) & (J > 1); foot = (Y < .115) | ((Y < .16) & (a < 60) & False)
    # feathers: tiny, dense, every one with a lighter tip, in rows that run down the body
    hh, rr, ed = plates(s, P, N, lambda p: np.where(p[:, 1] > 1.40, .012, .020), lambda p, n_: np.ones(len(p)), lambda p, n_: unit3(np.where((p[:, 1] > 1.42)[:, None], V(0, -.25, -1.), V(0, -1., -.10))), .045, 1.75, .22, 3)
    dark = mix(NIGHT * np.ones((n, 3)), SLATE, smooth(.1, .9, N[:, 1] * .4 + .5 + .5 * (noise3(P, 3., 2) - .5))); dark = dark * (1 + .55 * (rr - .5))[:, None]; dark = mix(dark, BLUE, ed * .30)
    white = mix(SHADOW * np.ones((n, 3)), SNOW, smooth(-.75, .10, N[:, 1] + .2 * smooth(.2, .7, Y))); white = mix(white, X_('#c3d4e8'), .55 * smooth(38, 84, a) + .30 * smooth(.62, .20, Y)); white = white * (1 + .05 * (rr - .5))[:, None] * (1 - .10 * ed)[:, None]
    h2, r2_, e2_ = plates(s, P, N, lambda p: np.full(len(p), .062), lambda p, n_: np.ones(len(p)), lambda p, n_: unit3(np.c_[np.sign(p[:, 0]) * .10 * smooth(0, .06, np.abs(p[:, 0])), -np.ones(len(p)), 0 * p[:, 0]]), .05, 1.9, .16, 3); mail = smooth(1.16, 1.02, Y) * smooth(.16, .26, Y); white = mix(white, X_('#9db6d4'), .50 * e2_ * mail) * (1 + .07 * (r2_ - .5) * mail)[:, None]
    b_ = np.interp(Y, [.12, .30, .60, .85, 1.00, 1.10, 1.18, 1.26, 1.34, 1.40], [82, 84, 86, 80, 70, 60, 62, 84, 98, 100]); front = smooth(b_ + 3, b_ - 3, a); band = smooth(9, 3, np.abs(a - b_ - 5)) * (Y < 1.30); c = mix(dark, white, front); c = mix(c, INK, band * .9)
    # gold: from behind the ear down to the throat, fading into the breast
    nz = noise3(P, 40., 2) - .5; chin = np.interp(a, [0, 25, 50, 74, 92, 104, 120, 180], [1.250, 1.272, 1.325, 1.395, 1.440, 1.400, 1.300, 1.240]); dn = chin - Y + .012 * nz; side = smooth(122, 112, a - 60 * smooth(1.30, 1.16, Y) * 0 + 34 * smooth(1.34, 1.16, Y)); ln = np.interp(a, [0, 40, 80, 120], [.17, .20, .25, .25]); fade = np.clip(1 - dn / ln + .34 * (noise3(P * V(1, .14, 1), 44., 2) - .5) * smooth(.0, .05, dn), 0, 1) * (dn > -.004) * side
    ear = smooth(0, .22, fade); hot = smooth(.22, .85, fade) * (.72 + .28 * smooth(20, 70, a)); c = mix(c, mix(mix(LEMON, SNOW, .45), X_('#ffd05a'), smooth(.1, .45, fade)), ear * .95); c = mix(c, mix(GOLD, X_('#f07c08'), .75 * smooth(.55, 1., hot)), hot * .95); em += GOLD * (hot * .15)[:, None]
    # head: black, a hint of blue on top, the ear patch cut out of it
    top = smooth(.004, -.004, dn) * (1 - .0 * ear); top = np.maximum(top, smooth(108, 124, a) * smooth(1.10, 1.28, Y)); c = mix(c, mix(INK * np.ones((n, 3)), NIGHT, smooth(.2, 1., N[:, 1])) * (1 + .9 * (rr - .5))[:, None], top); c = mix(c, BLUE, ed * top * .13); em *= (1 - top)[:, None]
    bill = (z > .165) * 1. * hd * (x < .075) * smooth(.165, .185, z); up = P[:, 1] > s.my(P); c = mix(c, mix(X_('#10131b'), X_('#39414f'), smooth(.2, .9, N[:, 1])), bill * up); st = 0. * bill; c = mix(c, INK, bill * (~up) * (Y > 1.44)); tz = 0; c = mix(c, mix(mix(CORAL, GOLD, .45), INK, smooth(.45, .56, z)), st); hh = hh * (1 - bill); ro = lerp(ro, .34, bill); lip = smooth(.0052, .002, np.abs(P[:, 1] - s.my(P))) * bill; c = mix(c, INK * .6, lip)
    for e_ in s.dec: d = A - e_['o']; u, v = d @ e_['u'] / e_['z'], d @ e_['v'] / e_['z']; near = np.linalg.norm(d, axis=1) < e_['z'] * 2.2; c = mix(c, INK * .7, smooth(2.0, 1.1, np.hypot(u * .8, v)) * near)
    # flippers: night outside, snow inside, frost creeping in from the edge
    out = smooth(-.10, .25, N @ FN * np.sign(P[:, 0]) * 0 + (np.c_[np.abs(P[:, 0]) * 0 + N[:, 0] * np.sign(P[:, 0]), N[:, 1:]] @ FN)); st = noise3(P * V(1, .30, 1), 120., 2) - .5; fd = mix(NIGHT * np.ones((n, 3)), SLATE, .20 + .50 * J / 20.) * (1 + .30 * st + .55 * (rr - .5))[:, None]; fd = mix(fd, BLUE, ed * .30); fw = mix(SHADOW, SNOW, .7) * np.ones((n, 3)); w = D / np.maximum(FW[J], .01); fc = mix(fw, fd, out); fr = smooth(.84, .98, w + .10 * (noise3(P, 26., 2) - .5) + .10 * smooth(13, 20, J)) * smooth(3, 8, J); fc = mix(fc, X_('#9fd0ea'), fr * .7); c = np.where(fl[:, None], fc, c); em = np.where(fl[:, None], 0, em)
    # feet: black leather with fine scales
    ft = smooth(.128, .104, Y); l, r2, e2 = cracks(P, .016, 2, .3, .10); fcol = mix(X_('#12151d'), X_('#2e3543'), smooth(.0, .9, N[:, 1])) * (1 + .5 * (r2 - .5))[:, None] * (1 - .5 * l)[:, None]; c = mix(c, fcol, ft); hm = .0026 * 0 + (hh * .55 + h2 * .22 * mail * front) * (1 - ft) - .0016 * l * ft; ro = lerp(ro, .5, ft)
    return c, hm, ro, em
K.coat('#14181f', '#f6fafc', '#ffffff')
# ================= pose: he stands. Chest out, weight on both feet, head turned to the one who comes; the flippers rest like swords
K.pose = dict(chest=[-.03, .04, 0], tail0=[.05, 0, 0], neck=[.0, .14, 0], head=[.06, .26, .03], halo=[0, -.10, 0], waR=[-.10, 0, .27], waL=[-.02, 0, -.22], tail1=[0, .03, 0], tail2=[0, .04, 0], tail3=[0, .05, 0], baR=[-.10, 0, 0], bbR=[.10, 0, 0])
dense_unwrap([(2.4, lambda c: (c[:, 1] > 1.38) & (np.abs(c[:, 0]) < .15) & (c[:, 2] > -.10)), (1.6, lambda c: (c[:, 1] > 1.05) & (np.abs(c[:, 0]) < .24) & (c[:, 2] > -.02)), (1.15, lambda c: c[:, 2] > .05)])
K.save(tris=52000, head_tex=1.)
