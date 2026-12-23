"""EARTH 3. PANGODA, the Rolling Roof. Pangolin: a small travelling monk who once was the roof of a shrine for nine nights and would like to be one again.
Shy and polite: up on the hind legs, claws clasped before the chest (real pangolins walk exactly like that), head a little bowed, looking at the ground
beside you. Every part serves that: the scales are roof tiles of old bronze-brown wood and clay, in clean rows that begin small at the brow and grow down the
back; four rows are eaves, longer, with corners that turn up like a temple roof, so the body steps down in tiers: brow, shoulders, hips, tail. What the
roof shelters is soft: pale belly, long gentle face, dark bright eyes. The claws are the picks that open termite mounds.
Famous feature, twice life size: the overlapping scales and the tail, broad as a door. Motif: the pointed tile (scale, eave, claw, ear).
Ring: the tail closes round its feet like the lowest roof, tile points outward: the spiked wheel it becomes when it rolls up, half closed.
60 bronze-brown / 30 cream skin / 10 copper on the eaves. Matt everywhere, never metal."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
GLOW = '#d98f4e'; DR = bool(os.environ.get('DRAFT')); QK = float(os.environ.get('QK', 0)); X = hexc
def abx(P): return np.c_[np.abs(P[:, 0]), P[:, 1:]]
class Monk(Beast):
    def drop(s, A, q, d):
        """Same as the library one, but all rays in one go."""
        t = np.linspace(.16, -.16, 220) * s.H; q = np.asarray(q, float); f = field(A, (q[:, None] + d * t[None, :, None]).reshape(-1, 3)).reshape(len(q), -1) < 0; i = np.argmax(f, 1); return q + d * np.where(f.any(1), t[i], 0.)[:, None]
    def _pal(s, p, t, x, P, N, wob=0.):
        """Roof tile: dark where it lies under its neighbour, straight grain like old wood, growth lines that follow the outline, a worn pale edge."""
        if not p.get('tile'): return super()._pal(p, t, x, P, N, wob)
        e = np.maximum(t, .55 * t + .52 * x ** 2.2); w = noise3(P, 9., 3) - .5; g = noise3(np.c_[x * 5.5 + w * .5, t * .55, P[:, 1] * 1.5], 5., 3) - .5; c = ramp(p['c'], np.clip(e * .95 + .30 * w, 0, 1)); c = c * (1 + .75 * g * smooth(1., .5, e) + .30 * w)[:, None]
        r = np.abs(((e * 7.) % 1) - .5) * 2; r = smooth(.72, 1., r) * smooth(.30, .5, e) * smooth(1.02, .93, e); c = c * (1 - .26 * r)[:, None]; rb = np.exp(-(x / .10) ** 2) * smooth(1., .8, t); c = mix(c, hexc(p['c'][-1]), rb * .22); ed = smooth(.90, .985, e); c = mix(c, hexc(p['rim']), ed * (.55 + .6 * w)); c = c * (1 - .55 * smooth(.42, .16, t))[:, None]
        return c, .0030 * g - .0016 * r, np.full(len(t), p['rough']), c * 0
    def _skin(s, P, N):
        """Soft skin: fine folds across belly and throat, tiny pores, a few hairs, little scales on the soles and under the tail."""
        c, h, r, e = super()._skin(P, N); A = abx(P); q = hq(P); tail = A[:, 2] < -.42; n1 = noise3(A, 60., 2) - .5; c = c * (1 + .16 * n1)[:, None]; h = h + .0008 * n1
        k = smooth(.80, .99, np.abs(np.sin((A[:, 1] - A[:, 0] * lerp(.45, 1.15, smooth(.62, .84, A[:, 1]))) * 27 + 1.6 * (noise3(A, 4., 2) - .5)))) * smooth(.15, .55, N[:, 2]) * (A[:, 1] < 1.0) * (A[:, 0] < .20) * (A[:, 1] > .30); D = s.dec[0]; v = A - D['o']; x, y = (v @ D['u']) / D['z'], (v @ D['v']) / D['z']; rr = np.hypot(x * .95, y * 1.05)
        k2 = sum(smooth(.10, .02, np.abs(rr - r0)) for r0 in (1.18, 1.46)) * smooth(-.15, -.55, y) * (np.abs(v @ D['d']) < .08); sn = smooth(.80, .98, np.abs(np.sin(q[:, 2] * 46 + 6 * q[:, 1]))) * smooth(.34, .44, q[:, 2]) * smooth(.62, .56, q[:, 2]) * smooth(-.10, -.02, q[:, 1]) * .5
        k = np.clip(k * .9 + k2 * .8 + sn, 0, 1); c = c * (1 - V(.13, .17, .21) * k[:, None]); h = h - .0050 * k; l, i, d_ = cracks(A, .050, 4, .25, .14); m = tail * smooth(.1, -.2, N[:, 1]); c = mix(c, c * (1 - .35 * l + .25 * (i - .5))[:, None], m); h = h + .004 * smooth(0, .5, d_) * m
        return c, h, r, e
K = Monk('earth_03'); b = K.b; B = b.bone; K.shade = (.62, .50, .42)
EYES['kind'] = [(-.94, -.08), (-.66, .38), (-.10, .62), (.48, .54), (.92, .14), (.82, -.26), (.42, -.54), (-.12, -.64), (-.68, -.44)]
# ================================================================ body: a small barrel leaning forward over short sturdy legs, back round as a hill, tail longer than the rest
H = K.H = .56; K.S, K.L, K.G, K.leg = .9, .3, .2, .4; K.hc = V(0, 1.20, .40); h = K.h; hq = lambda P: (abx(P) - K.hc) / H; N = [V(0, 1.02, .20), V(0, 1.12, .30)]; K.nk = N; K.nb = N[0]; NT = 9
TP = catmull([V(0, .42, -.30), V(0, .27, -.48), V(0, .185, -.72), V(0, .142, -1.05), V(0, .118, -1.45), V(0, .088, -1.85), V(0, .060, -2.20), V(0, .042, -2.48)], NT * 3 + 1); TW = np.interp(np.linspace(0, 1, len(TP)), [0, .10, .30, .60, .85, 1], [.215, .235, .235, .185, .105, .030]); TF = np.interp(np.linspace(0, 1, len(TP)), [0, .15, .35, 1], [.95, .60, .42, .45]); T = K.tail = [TP[i * 3] for i in range(NT)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .48, -.12]); B('spine', 'hips', [0, .66, -.05]); B('chest', 'spine', [0, .84, .06]); B('neck', 'chest', N[0]); B('head', 'neck', h(0, -.06, -.16)); B('jaw', 'head', h(0, -.12, .02)); p = 'hips'
for i in range(NT): p = B(f'tail{i}', p, T[i])
F_ = [V(.185, .90, .15), V(.268, .715, .185), V(.105, .700, .365), V(.050, .735, .430)]; R_ = [V(.150, .44, -.08), V(.235, .285, .07), V(.205, .110, -.035), V(.205, .045, .01)]; K.fr, K.bk = F_, R_
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
b.ell('hips', [0, .47, -.12], [.245, .225, .235], .08); b.ell('spine', [0, .63, -.02], [.262, .240, .245], .10); b.ell('chest', [0, .84, .06], [.225, .210, .205], .10); b.ell('spine', [0, .76, -.07], [.205, .270, .190], .10, rot(16)); b.ell('chest', [0, .97, .12], [.170, .150, .165], .08)
b.chain(['neck', 'neck', 'neck'], [V(0, .98, .14), N[0] + V(0, .02, .02), N[1], h(0, -.02, -.10)], [.175, .150, .122, .105], .06)
for i in range(len(TP) - 1): d = unit(TP[i + 1] - TP[i]); u = V(0, -d[2], d[1]); b.slab(f'tail{min(NT - 1, i // 3)}', TP[i], TP[i + 1], TW[i], TW[i + 1], u, float(TF[i]), .05 if i > 2 else .09)
# ================================================================ head: a long gentle cone with full cheeks
c_, e_ = K._c, K._e
e_('head', (0, .035, -.04), (.205, .190, .230), .06); e_('head', (.095, -.050, .070), (.105, .105, .150), .07); c_('head', (0, .005, .12), (0, -.070, .600), .135, .050, .09); e_('head', (0, -.072, .625), (.054, .046, .050), .025); c_('head', (.060, .090, .190), (.165, .080, .080), .026, .034, .05); c_('jaw', (0, -.115, .04), (0, -.122, .550), .078, .034, .05)
e_('head', (.122, .020, .172), (.062, .070, .088), .018); K.nz = .64; K.freeze(); b.cut('head', h(.030, -.066, .672), V(.013, .012, .020) * H, .008 * H, rot(0, 24, 20)); K.mouth(-.112, .50, .70, .0072, .10, -6.)
K.look('kind', at=(.152, .022, .170), look=(.80, .10, .60), size=.082, top='#0e0705', low='#54301a', tilt=-11, lid=.015, slit=.60, tall=.64, iris=(.02, .0, .80), glow=.16, lash='#2c1a12', pupil='#070303'); K.dec[-1]['paint']['edge'] = .085
b.ell('head', h(.190, -.058, -.050), V(.022, .056, .030) * H, .018 * H, rot(18, 0, -12)); b.cut('head', h(.214, -.060, -.038), V(.014, .036, .014) * H, .010 * H, rot(18, 0, -12))   # the little ear ridge
K.freeze(); TRUNK0 = K.base
b.ell('hips', [.135, .43, -.06], [.130, .160, .175], .07, rot(-24)); b.ell('baR', lerp(R_[0], R_[1], .50) + V(.010, .005, .0), [.112, .140, .135], .05, rot(-36, 0, 14)); b.cap('baR', R_[0], R_[1], .120, .092, .05); b.cap('bbR', R_[1], R_[2], .092, .070, .04); b.ell('bbR', lerp(R_[1], R_[2], .30) + V(0, 0, -.02), [.078, .090, .085], .03, rot(36)); b.cap('bcR', R_[2], R_[3], .072, .084, .03); b.ell('bcR', V(.207, .040, .050), [.090, .046, .110], .03)
FT = []
for a in np.linspace(-.85, .85, 4): d = V(np.sin(a), 0, np.cos(a)); q = V(.207, .034, .062) + d * V(.074, 0, .086); b.ell('bcR', q, [.026, .030, .032], .010, rot(0, np.degrees(a))); FT.append((q, d))
K.freeze(); TRUNK = K.base
# ---- limbs: short pillars behind, folded arms in front
b.ell('chest', [.150, .90, .13], [.095, .105, .110], .06); b.ell('faR', lerp(F_[0], F_[1], .45) + V(.008, 0, 0), [.066, .112, .076], .04, align(F_[1] - F_[0])); b.cap('faR', F_[0], F_[1], .072, .056, .04); b.cap('fbR', F_[1], F_[2], .058, .040, .03); b.ell('fbR', lerp(F_[1], F_[2], .32), [.058, .085, .060], .03, align(F_[2] - F_[1]))
b.ell('fcR', lerp(F_[2], F_[3], .55), [.040, .058, .044], .025, align(F_[3] - F_[2]))
K.freeze(); FULL = K.base
def hitA(A, o, d, far=.7): d = unit(V(*d)); t = np.linspace(0, far, 260); f = field(A, V(*o) + d * t[:, None]); i = np.nonzero(f > 0)[0]; p = V(*o) + d * t[i[0] if len(i) else -1]; return p, grads(A, p[None])[0]
# ================================================================ roof tiles
for nm, c in (('t0', ['#301c10', '#64402a', '#8a5a34', '#a67245']), ('t1', ['#301c10', '#6e4626', '#976336', '#b27c48']), ('t2', ['#2a1910', '#593a26', '#7c5132', '#966740'])): K.pal(nm, c, rim='#d8b078', rough=.82); K.pals[nm]['tile'] = 1
for nm, c in (('e0', ['#35200f', '#7a4424', '#ad6636', '#c98048']), ('e1', ['#35200f', '#874a26', '#b8703c', '#d08a50'])): K.pal(nm, c, rim='#ecc48c', rough=.80); K.pals[nm]['tile'] = 1
K.pal('under', ['#241509', '#3f2714', '#5a3a1f'], rough=.85); K.pal('lamp', ['#ffb655', '#e8913f', '#7a4a22'], glow=(1.0, .10), rough=.85); rng = np.random.default_rng(3); NTILE = [0]
VT, VW = [0, .22, .50, .72, .88, .96, 1.], [.80, .96, 1., .82, .46, .20, .015]
def rooftile(p, f, n, L_, w, bone, eave=False, lift=.13, arch=.30, mirror=True):
    """One curved tile with real thickness: rooted under the skin, arched across, its pointed tip turned up."""
    f = unit(f); n = unit(n - f * np.dot(n, f)); s_ = np.cross(f, n); nv, nx = (7, 7) if L_ > .165 and not QK else (6, 5); hb = 0 if eave else nv // 2 - 1; v = np.linspace(0, 1, nv) ** .85; x = np.linspace(-1, 1, nx); W_ = PchipInterpolator(VT, VW)(v) * w; th = .11 * w + .0035; up = (lift * v ** 2.1 + (.16 if eave else .05) * v ** 5) * L_ + .010 * L_ - .10 * L_ * (1 - v) ** 3
    top = p + f * (v * L_ - .10 * L_)[:, None, None] + s_ * (W_[:, None] * x[None])[..., None] + n * (up[:, None] + arch * W_[:, None] * (1 - x[None] ** 2) + .10 * W_[:, None] * np.exp(-(x[None] / .16) ** 2) * smooth(1., .8, v)[:, None])[..., None]; bot = top - n * (th * (1 - .55 * v))[:, None, None]
    G = lambda a, fl: [q for i in range(hb if fl else 0, nv - 1) for j in range(nx - 1) for q in (([a + i * nx + j, a + (i + 1) * nx + j, a + i * nx + j + 1], [a + i * nx + j + 1, a + (i + 1) * nx + j, a + (i + 1) * nx + j + 1]) if not fl else ([a + i * nx + j, a + i * nx + j + 1, a + (i + 1) * nx + j], [a + i * nx + j + 1, a + (i + 1) * nx + j + 1, a + (i + 1) * nx + j]))]
    m = nv * nx; pal = f"{'e' if eave else 't'}{rng.integers(2 if eave else 3)}"; ring = [i * nx for i in range(nv)] + [(nv - 1) * nx + j for j in range(1, nx)] + [i * nx + nx - 1 for i in range(nv - 2, -1, -1)]; tv, xv = np.repeat(v, nx), np.tile(np.abs(x), nv); fT = np.array(G(0, False)); vt = top.reshape(-1, 3); nn = np.cross(vt[fT[:, 1]] - vt[fT[:, 0]], vt[fT[:, 2]] - vt[fT[:, 0]]); fl = (nn @ n).sum() < 0; fT = fT[:, ::-1] if fl else fT
    K.parts.append(((vt, fT, np.c_[tv + 2 * K.T(pal), xv]), 8, bone, mirror)); vb = bot.reshape(-1, 3); fB = np.array(G(0, True)); fB = fB[:, ::-1] if fl else fB; e = [[ring[i], ring[i + 1]] for i in range(len(ring) - 1)]; vr = np.vstack([vt[ring], vb[ring]]); k = len(ring); fR = np.array([q for i in range(k - 1) for q in ([i, i + 1, k + i], [i + 1, k + i + 1, k + i])]); c = vt.mean(0); nr = np.cross(vr[fR[:, 1]] - vr[fR[:, 0]], vr[fR[:, 2]] - vr[fR[:, 0]]); fR = fR if (nr * (vr[fR].mean(1) - c)).sum() > 0 else fR[:, ::-1]
    K.parts.append(((vb, fB, np.c_[tv * (.95 if eave else .6) + 2 * K.T('lamp' if eave else 'under'), xv]), 8, bone, mirror)); K.parts.append(((vr, fR, np.c_[np.tile(np.clip(tv[ring] * 0 + .98, 0, 1), 2) + 2 * K.T(pal), np.tile(xv[ring], 2)]), 8, bone, mirror)); NTILE[0] += len(fT) + len(fB) + len(fR)
# ---- the ridge line of the roof: brow, neck, back, tail. Rows run round it, dense at the face, wide on the back, fine again at the tail tip
RL = catmull([h(0, .00, .26), h(0, .02, .10), h(0, .0, -.10), V(0, 1.08, .26), V(0, .96, .13), V(0, .82, .02), V(0, .66, -.06), V(0, .52, -.14), V(0, .40, -.30), V(0, .27, -.48), V(0, .185, -.72)] + [TP[i] for i in range(int(len(TP) * .42), len(TP), 3)] + [TP[-1]], 500); SL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(RL, axis=0), axis=1))]
bones_ = [('head', K.hc), ('neck', N[1]), ('neck', N[0] + V(0, .02, .03)), ('chest', V(0, .90, .08)), ('spine', V(0, .70, -.04)), ('hips', V(0, .50, -.14)), ('hips', V(0, .43, -.24))] + [(f'tail{i}', lerp(TP[i * 3], TP[min(len(TP) - 1, i * 3 + 3)], .5)) for i in range(NT)]
def bone_at(c): return min(bones_, key=lambda q: np.linalg.norm(q[1] - c))[0]
sD = np.linspace(0, SL[-1], 160); Ox = np.stack([np.interp(sD, SL, RL[:, k]) for k in range(3)], 1); Tx = np.gradient(Ox, axis=0); TOP = np.array([hitA(TRUNK, o, (0, -t[2], t[1]))[0] for o, t in zip(Ox, Tx)]); DD = np.r_[0, np.cumsum(np.maximum(np.linalg.norm(np.diff(Ox, axis=0), axis=1), .92 * np.linalg.norm(np.diff(TOP, axis=0), axis=1)))]
def rows():
    """Row positions: the steps are measured on the back itself, so no gap opens where the head rises or the back bends."""
    d, out = 0., []
    while d < DD[-1] - .02: s = np.interp(d, DD, sD); st_ = np.interp(s / SL[-1], [0, .05, .11, .20, .34, .50, .72, .90, 1], [.030, .038, .054, .080, .098, .100, .086, .060, .040]); out.append((s, st_)); d += st_
    return out
RW = rows(); LZ = SL[np.argmin(np.linalg.norm(RL - h(0, .0, -.10), axis=1))]; LT = SL[np.argmin(np.linalg.norm(RL - TP[0], axis=1))]
eav = lambda s: min(range(len(RW)), key=lambda i: abs(RW[i][0] - s)); EV = [eav(q) for q in (LZ + .17, LZ + .45, LT + .04)]
for i, (s, gap) in enumerate(RW):
    if os.environ.get('HEAD') and s > LZ + .35: break
    o = V(*[np.interp(s, SL, RL[:, k]) for k in range(3)]); T_ = unit(V(*[np.interp(s + .01, SL, RL[:, k]) - np.interp(s - .01, SL, RL[:, k]) for k in range(3)])); u = V(0, -T_[2], T_[1]); W_ = np.linalg.norm(hitA(TRUNK, o, (1, 0, 0))[0] - o); Hh = np.linalg.norm(hitA(TRUNK, o, u)[0] - o); am = np.interp(s, [0, LZ, LZ + .12, LZ + .30, LT - .05, LT + .12, LT + .35, SL[-1]], [1.00, 1.42, 1.65, 1.95, 1.90, 2.30, 2.78, 2.78]); ev = i in EV
    tg = gap * 1.12; arc = np.linspace(0, am, 60); ds = np.sqrt((W_ * np.cos(arc)) ** 2 + (Hh * np.sin(arc)) ** 2) * (arc[1]); S_ = np.r_[0, np.cumsum(ds)[:-1]]; nc = max(1, int(round(S_[-1] / tg))); cs = (np.arange(nc + 1) if i % 2 == 0 else np.arange(nc) + .5) / nc * S_[-1]; w = S_[-1] / nc * np.interp(s, [0, LZ, LZ + .1], [.76, .72, .63])
    for j, cc in enumerate(cs):
        a = np.interp(cc, S_, arc); d = u * np.cos(a) * Hh + V(1, 0, 0) * np.sin(a) * W_; p, n = hitA(TRUNK, o, d); leg_ = p[0] > .17 and .20 < p[1] < .56 and p[2] > -.30; mid = cc < 1e-6
        if mid: p = p * V(0, 1, 1); n = unit(n * V(0, 1, 1))
        if (n[2] > .30 and p[1] < .98 and p[2] > -.28) or abs(np.dot(n, T_)) > .55: continue   # the belly stays free
        low_ = smooth(1.75, 2.2, a)
        if s < LZ + .05: D = K.dec[0]; tip = (p + T_ * gap * 1.7 - D['o']); r_ = min(np.hypot((q_ @ D['u']) / D['z'] / 1.30, (q_ @ D['v']) / D['z'] / 1.02) for q_ in (tip, p - D['o'], (tip + p - D['o']) / 2))
        if s < LZ + .05 and r_ < 1.0 and p[0] > .06: continue
        side = a / am; f = unit(T_ + V(.22 * np.sin(a), 0, 0)); L_ = gap * (np.interp(s, [LT, LT + .15], [2.05, 2.4]) if not ev else 2.45); rooftile(p, f, n, L_, w * (1.10 if ev else 1.), 'baR' if leg_ else bone_at(o), ev, ((.16 + .05 * side) * (1 - .8 * low_) * np.interp(s, [0, LZ], [.55, 1]) if not ev else .28 + .24 * side ** 2), mirror=not mid)
if not os.environ.get('HEAD'):
    e_d = unit(TP[-1] - TP[-3])
    for sg, L_ in ((1, .15), (-1, .13)): rooftile(TP[-1] - e_d * .035 + V(0, .020 * sg, 0), e_d, V(0, sg, 0), L_, .042, f'tail{NT - 1}', False, .05, mirror=False)
# ---- tiles on the outside of the limbs
def limbrow(A_, E_, bone, ts, r, angs, gap, out, wk=1., fz=2.):
    T_ = unit(E_ - A_); u = unit(V(*out) - T_ * np.dot(V(*out), T_)); s_ = np.cross(T_, u)
    for i, t in enumerate(ts):
        o = lerp(A_, E_, t)
        for a in angs if i % 2 == 0 else (np.array(angs[:-1]) + np.array(angs[1:])) / 2: p, n = hitA(FULL, o, u * np.cos(a) + s_ * np.sin(a), .3); (n[2] < fz and (t >= 0 or abs(a) < .8)) and rooftile(p, T_, n, gap * 2.0, max(r, np.linalg.norm(p - o)) * (angs[1] - angs[0]) * .64 * wk, bone, False, .14)
if not os.environ.get('HEAD'):
    limbrow(R_[0], R_[1], 'baR', (.05, .38, .71, 1.04), .125, (-1.3, -.65, 0, .65, 1.3), .062, (1, .25, .1), 1., .45); limbrow(R_[1], R_[2], 'bbR', (.22, .48, .74), .080, (-1.2, -.6, 0, .6, 1.2), .044, (1, .1, .1), 1., .5)
limbrow(F_[0], F_[1], 'faR', (-.24, .0, .24, .48, .71, .94), .070, (-1.4, -.7, 0, .7, 1.4), .046, (1, .2, -.2)); limbrow(F_[1], F_[2], 'fbR', (.10, .33, .56, .79), .052, (-1.3, -.65, 0, .65, 1.3), .038, (.7, .4, .3))
# ================================================================ claws: picks in front, blunt spades behind; small ears
K.pal('claw', ['#5a4028', '#a8875a', '#e2cda0', '#f4e7c8'], rough=.55, rings=0); K.pal('toe', ['#4a3522', '#8a6c48', '#c4a878'], rough=.6)
hd = unit(F_[3] - F_[2]); o = F_[3] + hd * .012
for k, (dx, dy, L_, r) in enumerate(((.012, .022, .150, .0165), (.004, -.008, .185, .0195), (-.004, -.036, .140, .0155))):
    p = o + V(dx, dy, 0); K.hard2([p - hd * .030, p + V(-.010, .012, .040), p + V(-.022, -.012, .040 + L_ * .40), p + V(-.026, -.075, .040 + L_ * .60)], [r * .95, r, r * .72, r * .06], 'claw', 'fcR', flat=.80, n=20, seg=12)
for q, d in FT: K.hard2([q - d * .012 + V(0, .008, 0), q + d * .030 + V(0, .008, 0), q + d * .062 - V(0, .018, 0)], [.018, .019, .004], 'toe', 'bcR', flat=1.2, n=10, seg=10)
K.pal('ear', ['#9a7450', '#c79c72'], rim='#d8b48a', rough=.8); K.ear(h(.178, .010, -.095), h(.262, .075, -.170), .034, 'head', depth=.5, face=(.75, -.05, .6), inner=K.T('ear') if False else 2, outer=3) if False else None
# ================================================================ skin: cream belly and face, warmer at nose, lips and hands
K.coat('#6a4a30', '#b48a5e', '#d6b686', 'plain', .050, 1., tone=.16, rough=.80, mouthc='#3c1c15', nose=None, under=lambda A, N: smooth(-.25, .35, N[:, 2] - .4 * N[:, 1] * (A[:, 1] > .75)) * (A[:, 2] > -.35) , marks=[
    K.m_head('#dcbc8c', (0, -.08, .30), (.26, .15, .42), .35), K.m_head('#b98a68', (0, -.045, .50), (.075, .055, .22), .6), (lambda A, N, q, P: (np.maximum(smooth(.075, .10, q[:, 1]) * smooth(.285, .25, q[:, 2]), smooth(.25, .5, N[:, 1]) * (A[:, 2] < .30) * (q[:, 2] < -.1) * np.maximum(smooth(.70, .82, A[:, 1]), smooth(-.02, -.12, A[:, 2]))) * .9, '#563a24', 0.)), (lambda A, N, q, P: (np.maximum(smooth(-.12, -.26, A[:, 2]), smooth(1.25, .95, np.minimum(np.linalg.norm((A - lerp(F_[1], F_[2], .28)) / V(.085, .080, .105), axis=1), np.linalg.norm((A - lerp(F_[0], F_[1], .70)) / V(.075, .11, .085), axis=1))) * smooth(-.35, .0, N[:, 0] + .3 * N[:, 1])) * .92, '#5a3d26', 0.)), K.m_head('#5a382c', (0, -.070, .660), (.062, .052, .050), .35), (lambda A, N, q, P: (smooth(.50, .92, np.abs(N[:, 0])) * smooth(-.30, -.22, A[:, 2]) * smooth(1.12, 1.0, A[:, 1]) * .75, '#8f6844', 0.)), (lambda A, N, q, P: (smooth(.09, .15, np.abs(q[:, 0])) * smooth(.16, .02, q[:, 2]) * smooth(-.34, -.14, q[:, 1]) * .6, '#a47a52', 0.)), K.m_head('#a9805a', (.16, .02, .17), (.10, .085, .10), .5), K.m_below('#a9835a', .10, .06, .0)])
# ================================================================ pose: bowed a little, looks up at you from the side; the tail lies round its feet like the lowest roof
ry = lambda a: rot(0, np.degrees(a)); rz = lambda a: rot(0, 0, np.degrees(a))
def eul(R): y = np.arcsin(-R[2, 0]); return [float(np.arctan2(R[2, 1], R[2, 2])), float(y), float(np.arctan2(R[1, 0], R[0, 0]))]
SG = float(os.environ.get('CURL', 1)); TILT = .34
P_ = dict(spine=[.02, .03, 0], chest=[.04, .03, 0], neck=[.10, -.04, 0], head=[.23, -.06, -.07]); YW = np.array([.45, .55, .55, .50, .50, .50, .45, .40, .40]); RO = np.array([.06, .20, .32, .36, .34, .28, .20, .12, .05])   # the tail: turn of every bone, and how far its roof leans to the outside
G_ = np.eye(3)
for i in range(NT): Gi = ry(YW[:i + 1].sum()) @ rz(RO[i]); P_[f'tail{i}'] = eul(Gi @ G_.T); G_ = Gi
K.pose = P_; print('tile tris', NTILE[0])
K.save(tris=48000)
