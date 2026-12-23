"""ICE 3. Penguin of the polar night. ANTARCHON, the Knight of the Long Night.
Power: the low sun at his throat, it lifts the shields of his cape off his back and sets them round him like a wall of blades, Cape Unfurled.
ONE IDEA: it stood on the windward side for a hundred days without sun, until the long night moved into it. It is a knight made of that night, in the shape of an emperor penguin, and it still carries the one low sun at its throat.
WHAT CANNOT BE:
  * its front is a window. Behind it lies the starless noon of a day without sun: petrol blue air, slow green aurora, one rose line where the day should be, and far down on the ice the huddle, small penguins close together and one standing outside, on the cold side. That is its story.
  * the cape: the feathers that froze on its shoulders have become big shields of clear ice. They float a hand's breadth apart, light runs between them, and they run out into a long train that the wind lifts and takes to pieces.
  * the flippers are blades of ice, and aurora hangs from them like cloth: whoever stands behind it stands out of the wind.
HIS RING: the halo the low sun draws in ice-cold air (a real 22 degree halo, red-gold inside, blue outside, a mock sun on either side). It hangs on the sun at the throat and stands up behind the head.
SHAPE MOTIF: the long shield, round above and pointed below (window, cape, flippers, brow, crest). OUTLINE: a wedge: very broad shoulders, one narrow foot, a sail behind it.
FLOW: sun, throat, down the window to a point; and brow, crest, shoulders, cape, train, wind. COLOUR: petrol blue / clear ice / aurora green, and one rose-gold.
WHY ICE: emperors are the only birds that breed in the Antarctic night, standing on the ice in a circle and taking turns in the wind."""
import sys, os, io, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.interpolate import PchipInterpolator as PI
import kit as kit_, hero as hero_
GLOW = '#35e0a8'
X_ = hexc
INK, NIGHT, INDIGO, VIOLET, TEAL, AQUA, ROSE, GOLD, SUN, FROST, ICE = [X_(q) for q in ('#041220', '#092c46', '#115074', '#2c8fc4', '#2fe39a', '#a6ffd6', '#ff8f9c', '#ffb04a', '#fff0b8', '#eefcff', '#8fe0f0')]
def dense_unwrap(groups):
    """Texture density by region, each region cut free as a whole (the library enlarges the head with one hard cut that smears the triangles on it). Lives in this file only."""
    base = kit_.unwrap
    def f_(v, f, n, size):
        c = v[f].mean(1); g = np.full(len(f), len(groups)); sc = [k for k, _ in groups] + [1.]
        for i, (_, t) in list(enumerate(groups))[::-1]: g[t(c)] = i
        m = len(v); mi, f2, uv = base(np.concatenate([v * k for k in sc]), f + (g * m)[:, None], np.concatenate([n] * len(sc)), size); return mi % m, f2, uv
    kit_.unwrap = f_
def aur(t): return mix(mix(TEAL * np.ones((len(t), 3)), X_('#1fc9b4'), smooth(.15, .55, t)), VIOLET, smooth(.55, 1., t))          # the colours of the aurora: t 0 at the hem, 1 at the top
class Night(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        k = p.get('kind'); n = len(t); f = N @ unit(V(.45, .65, .60))
        if k == 'shield':    # clear ice, hewn to a long shield. t: root to point, x: 0 on the keel, 1 on the rim
            sd = p.get('seed', 0.); v1, v2, e = cracks(P + sd, .115, 4, .07); pl = noise3(np.c_[v1 * 9.1 if np.ndim(v1) == 1 else P * 6., x * 0, x * 0 + sd], 1., 1) if False else noise3(P * V(5., 4., 5.) + sd, 1., 2); c = ramp(['#041c38', '#0d4d80', '#3aa6d6', '#aee8fb'], np.clip(.04 + t * .62 + .26 * f + .50 * (pl - .5), 0, 1)) * (1 + .34 * f)[:, None]; hue = aur(np.clip(.05 + t * .95, 0, 1)); inn = smooth(.80, .30, x) * smooth(.0, .25, t) * smooth(1., .6, t); c = mix(c, hue, inn * .24)
            cr = smooth(.010, .002, e) * smooth(1., .7, x); c = mix(c, FROST, cr * .55); rim = smooth(.83, .87, x); c = mix(c, FROST, rim * .62); sn = smooth(.10, .0, t + .10 * (pl - .5)); c = mix(c, X_('#f4fbff'), sn * .9); return c, .0012 * rim - .0008 * cr, .20 + .20 * rim + .4 * sn, hue * (inn * .22)[:, None] + ICE * (rim * .14 + cr * .10)[:, None]
        if k == 'blade':     # t: shoulder to point, x: 0 cutting edge in front, 1 back edge
            c = ramp(['#051a26', '#0a3b50', '#14789a', '#5fd0e2', '#dcfdff'], np.clip(t * 1.05 + .16 * f, 0, 1)) * (1 + .30 * f)[:, None]; cut = smooth(.13, .07, x) * smooth(.10, .30, t); c = mix(c, FROST, cut * .9); ba = smooth(.52, .62, noise3(np.c_[(t * 1.4 + x * .22) * 24, x * .8, x * 0], 1., 2)); c = mix(c, X_('#bfe9ff'), ba * .22 * smooth(.2, .6, t)); gl = np.exp(-((x - .90) / .10) ** 2) * smooth(.12, .4, t); hue = aur(t); c = mix(c, hue, gl * .7)
            return c, .001 * cut, .30 - .14 * smooth(.3, .6, t), hue * (gl * .55)[:, None] + FROST * (cut * .15)[:, None]
        if k == 'halo':      # t: once round, 0 at the sun. x: 0 inside, 1 outside
            c = mix(mix(X_('#ffc26a') * np.ones((n, 3)), FROST, smooth(.10, .50, x)), X_('#79c4ff'), smooth(.55, 1., x)); w_ = np.minimum(t, 1 - t); dog = np.exp(-((w_ - .285) / .030) ** 2) + np.exp(-(w_ / .045) ** 2); c = mix(c, mix(X_('#ffd479'), SUN, .3), np.clip(dog, 0, 1) * .9); return c, 0 * t, np.full(n, .18), c * (.24 + .75 * dog)[:, None]
        if k == 'sun': fr = np.clip(N @ unit(V(.2, .15, 1.)), 0, 1); c = ramp(['#ff6a3a', '#ff9a3a', '#ffd060', '#fff8d8'], fr ** 1.6); return c * .6, 0 * t, np.full(n, .6), c * 1.5
        if k == 'bill2': c = ramp(['#0b3444', '#b0506e', '#ff8f86', '#ffb04a', '#ffe08a'], t * 1.35 - .22) * (1 + .2 * f)[:, None]; tp = smooth(.72, .92, t); c = mix(c, X_('#0b4256'), tp); return c, 0 * t, np.full(n, .32), c * (.30 * smooth(.2, .5, t) * (1 - tp))[:, None]
        if k == 'bill': c = ramp(['#051a26', '#0b4256', '#2a93ab', '#b6f4f8'], np.clip(t * 1.05 + .2 * f - .05, 0, 1)) * (1 + .30 * f)[:, None]; return c, 0 * t, np.full(n, .30), 0 * c
        return super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): return paint(s, P, N)
K = Night('ice_03'); b = K.b; B = b.bone; K.alive = .30; K.shade = (.42, .46, .80)
def pal(n, kind, c=('#ffffff',), glow=0., **k): K.pal(n, list(c), glow=glow); K.pals[n].update(kind=kind, **k)
for q in range(4): pal(f'sh{q}', 'shield', seed=q * 7.3)
pal('deep', 'shield', deep=1.); pal('blade', 'blade'); pal('halo', 'halo'); pal('sun', 'sun'); pal('bill', 'bill'); pal('bill2', 'bill2'); K.pal('claw', ['#0f5f78', '#7fd8e6', '#f0ffff'])
rj = lambda a: K.r.uniform(-a, a)
# ================= body: a wedge that stands on its point. y, z, half width, half depth
ST = np.array([(.105, -.020, .070, .075), (.180, -.020, .108, .112), (.300, -.014, .142, .150), (.460, -.005, .170, .178), (.640, .012, .205, .205), (.840, .036, .262, .243), (1.030, .058, .332, .278), (1.180, .058, .372, .280), (1.290, .038, .338, .248), (1.380, .015, .232, .200), (1.460, .005, .158, .160), (1.545, .015, .124, .136), (1.640, .040, .114, .132)])
q_ = np.linspace(0, len(ST) - 1, 500); SY, SZ, SW, SD = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; aty = lambda y, A_: np.interp(y, SY, A_)
K.H = H = .94; HC = K.hc = V(0, 1.760, .060); K.S, K.L, K.G, K.leg = 1.2, .2, .2, .4; K.nk = [V(0, 1.42, .01), V(0, 1.56, .02)]; K.nb = K.nk[0]; h = K.h
TRP = [(0, .46, -.17), (0, .185, -.46), (0, .090, -.86), (0, .135, -1.25), (0, .36, -1.58), (0, .74, -1.76)]; TP = catmull([V(*q) for q in TRP], 101); K.tail = [TP[0], TP[-1]]; NT = 5
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .44, .0]); B('spine', 'hips', [0, .78, .03]); B('chest', 'spine', [0, 1.06, .04]); B('neck', 'chest', K.nk[0]); B('head', 'neck', V(0, 1.635, .02)); B('jaw', 'head', V(0, 1.70, .10))
for i in range(NT): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', TP[i * 20])
for q, par, y in ((0, 'chest', 1.36), (1, 'chest', 1.32), (2, 'spine', 1.08), (3, 'spine', .82), (4, 'hips', .58)): B(f'veil{q}', par, V(0, y, float(aty(y, SZ) - aty(y, SD))))
FA = [V(.335, 1.250, .020), V(.560, 1.010, .020), V(.705, .730, .060)]
for q, par, j in zip('abc', ('chest', 'wa', 'wb'), FA): K.pair('w' + q, par, j)
LG = [V(.066, .250, -.005), V(.092, .150, .035), V(.098, .058, .000)]
for q, par, j in zip('abc', ('hips', 'ba', 'bb'), LG): K.pair('b' + q, par, j)
g_ = np.linspace(0, 499, 44).astype(int)
for a, c in zip(g_[:-1], g_[1:]): y = (SY[a] + SY[c]) / 2; bn = 'hips' if y < .66 else 'spine' if y < .94 else 'chest' if y < 1.42 else 'neck'; b.slab(bn, V(0, SY[a], SZ[a]), V(0, SY[c], SZ[c]), SW[a], SW[c], V(0, 0, 1), float((SD[a] + SD[c]) / (SW[a] + SW[c])), .035)
b.ell('chest', (.245, 1.240, .000), (.130, .120, .135), .07); b.cap('waR', FA[0], lerp(FA[0], FA[1], .35), .098, .070, .07); b.ell('chest', (.110, 1.140, .150), (.150, .170, .130), .10)                         # shoulders, breast
b.cap('baR', LG[0], LG[1], .060, .050, .05); b.cap('bbR', LG[1], LG[2], .048, .040, .03); b.ell('bcR', LG[2] + V(.004, -.022, .045), (.052, .034, .078), .025)
for a in (-24, 4, 32): d = V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))); o = LG[2] + V(.004, -.036, .050); b.cap('bcR', o, o + d * .125, .024, .019, .016); K.hard2([o + d * .118, o + d * .142 + V(0, .004, 0), o + d * .164 - V(0, .012, 0), o + d * .176 - V(0, .026, 0)], np.array([.0170, .0140, .0080, .0012]), 'claw', 'bcR', n=9, seg=8)
for a0, a1 in ((-24, 4), (4, 32)): d0, d1 = (V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))) for a in (a0, a1)); o = LG[2] + V(.004, -.046, .050); b.slab('bcR', o, o + unit(d0 + d1) * .092, .024, .034, V(0, 1, 0), .30, .012)          # webs
# ================= head: a helm. Smooth skull, a brow that runs out behind like a visor pushed up, a long quiet bill
c_, e_ = K._c, K._e; K.nz = .46
e_('head', (0, .020, -.020), (.150, .148, .185), .05); e_('head', (0, .058, .085), (.112, .098, .120), .06); e_('head', (.078, -.050, .060), (.070, .080, .105), .06); c_('head', (0, .008, .130), (0, -.022, .245), .076, .046, .04); c_('jaw', (0, -.062, .100), (0, -.066, .250), .050, .024, .03)
AT, LK = (.1080, .0180, .1240), unit(V(.72, .02, .69)); a_ = np.array(AT); yw = np.degrees(np.arctan2(LK[0], LK[2]))
c_('head', (.030, .078, .185), (.112, .080, .100), .020, .024, .045); c_('head', (.112, .080, .100), (.132, .050, .000), .024, .020, .05)                                                                    # bone under the visor
b.cut('head', h(*(a_ + LK * .032)), V(.074, .054, .036) * H, .030 * H, rot(0, yw, 0)); b.ell('head', h(*(a_ - LK * .044)), V(.064, .060, .056) * H, .012 * H, rot(0, yw, 0))
EYES['knight'] = [(-1.06, -.30), (-.62, .08), (-.02, .38), (.56, .48), (1.08, .36), (.98, -.08), (.50, -.52), (-.12, -.68), (-.70, -.60)]
K.look('knight', at=AT, look=tuple(LK), size=.0760, top='#ffb53a', low='#fff0b8', tilt=6, lid=0, slit=.36, tall=.40, iris=(.05, -.06, .66), glow=.60)
def lid(rng, off, r, d_, k):
    q = K.dec[0]; p = catmull([(*EYES['knight'][i], 0) for i in rng], 9)[:, :2]; o = q['o'] + (q['u'] * p[:, :1] * 1.07 + q['v'] * (p[:, 1:] * 1.05 + off)) * q['z'] + q['d'] * d_
    for i in range(8): b.cap('head', o[i], o[i + 1], r * (1 - .35 * abs(i - 4) / 4), r * (1 - .35 * abs(i - 3) / 4), k)
lid((0, 1, 2, 3, 4), .16, .0105, .002, .014); lid((0, 8, 7, 6, 5, 4), -.08, .0060, -.004, .012)
K.nline = catmull([V(0, 1.2, .05), *K.nk, HC], 40); K.bline = catmull([K.nk[0], V(0, 1.0, .03), V(0, .4, -.02)], 40)
K.freeze()
from eyes import alive
def eye_paint(x, y, shape, top='', low='', pupil='', lash='', white=None, slit=.4, tall=.4, iris=(0, 0, .6), edge=.13, glow=.6, spark=1.):
    """The iris is the low sun: a white-gold disc with a corona, rose at the rim, standing in a night-blue eye; below it its light lies on the ice in bars."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = iris; r = np.hypot(x - ix, y - iy) / ir; a = np.arctan2(y - iy, x - ix); ray = .5 + .5 * np.cos(a * 16)
    W = mix(np.broadcast_to(X_('#052430'), n + (3,)), X_('#17788c'), smooth(.5, -.6, y)); g = mix(mix(np.broadcast_to(SUN, n + (3,)), GOLD, smooth(.42, .72, r)), X_('#f0607a'), smooth(.74, 1.0, r)); g = mix(g, X_('#fff6cf'), ray * smooth(.98, .70, r) * smooth(.40, .62, r) * .55); im = smooth(1.03, .97, r); c = mix(W, g, im); bar = smooth(-.08, .12, np.sin(y * 34)) * smooth(iy - .30 * ir, iy - .62 * ir, y) * im; c = mix(c, X_('#c8506e'), bar * .55); e = g * (im * glow)[..., None] * (1 - .4 * bar)[..., None]
    pm = smooth(1.10, .90, r / slit); c = mix(c, X_('#04101a'), pm); e = e * (1 - pm)[..., None]; sh = smooth(-.34, .02, d) * smooth(-.05, .30, y); c = c * (1 - .50 * sh)[..., None]; e = e * (1 - .5 * sh)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(INK, c.shape), c, inn); e = e * inn[..., None]; up = edge * (.55 + .75 * smooth(-.25, .25, y)); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=iris, pupil=(slit, slit), calm=1, edge=edge)          # eyes.py: depth, soft pupil, shadow of the lid, wet rim
hero_.eye_paint = eye_paint
# ================= tools
def add(v, f, tt, xx, pal_, bone, mirror=False): K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.asarray(tt, float) + 2 * K.T(pal_), np.asarray(xx, float)]), 8, bone, mirror))
def shield(p, d, n, L_, w, bone, pal_, bend=.10, mirror=True, th=.16, side=0., prof=(.10, .84, 1., .97, .84, .60, .27, .0)):
    """A long shield of clear ice: a keel down the middle, flat faces, a bright bevelled rim, a point. bend: the point turns up along n."""
    p, d = np.asarray(p, float), unit(V(*d)); n = unit(np.asarray(n, float)); n = unit(n - d * (n @ d)); q = np.cross(d, n); tr = np.array([0, .10, .24, .44, .63, .80, .92, 1.]); C = p + d * (tr * L_)[:, None] + n * (bend * L_ * tr ** 2)[:, None] + q * (side * L_ * tr ** 2)[:, None]; W = np.array(prof) * w; X = np.array([-1, -.84, -.42, 0, .42, .84, 1.]); up = np.array([.0, .42, .74, 1., .74, .42, 0.]) * th; lo = -np.array([.0, .20, .30, .34, .30, .20, 0.]) * th
    vv, tt, xx = [], [], []
    for Y, flip in ((up, 0), (lo, 1)):
        G = C[:, None] + q[None, None] * (X[None] * W[:, None])[..., None] + n[None, None] * (Y[None] * np.minimum(W, w * .9)[:, None])[..., None]
        for i in range(7):
            for j in range(6):
                T_ = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j), (i + 1, j + 1), (i, j + 1)]; T_ = T_[::-1] if flip else T_
                for a, c in T_: vv.append(G[a, c]); tt.append(tr[a]); xx.append(abs(X[c]))
    vv = np.array(vv); vv[:, 1] = np.maximum(vv[:, 1], .012); f = np.arange(len(vv)).reshape(-1, 3); nn = np.cross(vv[f[:, 1]] - vv[f[:, 0]], vv[f[:, 2]] - vv[f[:, 0]]); half = len(f) // 2; f[:half] = f[:half] if (nn[:half] @ n).sum() > 0 else f[:half, ::-1]; f[half:] = f[half:] if (nn[half:] @ n).sum() < 0 else f[half:, ::-1]; ok = np.linalg.norm(nn, axis=1) > 1e-10; add(vv, f[ok], tt, xx, pal_, bone, mirror)
# ================= THE CAPE: tiers of shields that float off the back, and the train that the wind lifts
def backpt(y, ps): o = V(0, y, float(aty(y, SZ))); r = np.radians(ps); return K.hit(o, V(np.sin(r), 0, -np.cos(r)), .6)
for (y, psi, L_, w, out, fl, bn, dz) in ((1.360, (26, 72), .50, .150, .34, .050, 'veil1', .60), (1.120, (0, 46, 88), .60, .162, .30, .066, 'veil2', .62), (.830, (24, 68), .64, .166, .24, .078, 'veil3', .74), (.560, (0, 46), .60, .150, .18, .080, 'veil4', .95)):
    for i, ps in enumerate(psi): p, n = backpt(y, ps); s_ = np.sin(np.radians(ps)); n = unit(n * V(1, .35, 1)); d = V(s_ * out * 1.4, -1, -(1 - .55 * s_) * dz * .62); shield(p + n * (fl + .030 * (i % 2)), d, n + V(0, .15, 0), L_ * (1 - .10 * s_), w, bn, f'sh{i % 4}', .10, ps > 0, side=rj(.02))
for i, (p, d, n, L_, w, bd) in enumerate((((.300, 1.415, .070), (1., -1.10, -.04), (.70, .62, .50), .36, .125, .05), ((.135, 1.525, .040), (1., -.52, -.04), (.42, .86, .42), .52, .150, .07), ((.165, 1.450, -.150), (.62, -1., -.46), (.62, .30, -.72), .40, .115, .06))): shield(p, d, n, L_, w, 'veil0', f'sh{i}', bd)          # the shoulders: a roof of ice that overhangs, a plate below it, a point behind
TT = unit3(np.gradient(TP, axis=0))
for i in range(9):
    s_ = i / 8; j = int(lerp(6, 97, s_ ** .92)); o = TP[j]; T = TT[j]; un = unit(np.cross(T, V(1, 0, 0))); un = un if un[1] > 0 or T[1] > .7 and un[2] < 0 else -un; w = lerp(.130, .026, s_); L_ = lerp(.50, .15, s_ ** .8); bn = f'tail{min(NT - 1, j // 20)}'; of = lerp(.105, .035, s_); shield(o + V(of, 0, 0) + un * (.030 + .05 * s_ * (i % 2)), T * 1. + V(.42 - .1 * s_, 0, 0) + un * .06, un + V(.30, 0, 0), L_, w, bn, f'sh{i % 4}', .10 + .06 * s_, True)
    if i % 2 == 0 and i < 8: shield(o + un * .058, T + un * .10, un, L_ * 1.12, w * .95, bn, f'sh{(i + 1) % 4}', .10, False)
for i in range(16):                                                                                                                     # what the wind has already taken
    s_ = K.r.uniform(.45, 1.) ** .7; j = int(s_ * 100); o = TP[j] + V(rj(.26), rj(.10) + .10, rj(.12)) - V(0, 0, .16 * s_); d = unit(TT[j] + V(rj(.5), rj(.4), 0)); shield(o, d, unit(V(rj(1), 1, rj(1))), K.r.uniform(.035, .085), K.r.uniform(.010, .020), 'tail4' if s_ > .7 else 'tail3', f'sh{i % 4}', .05, False)
# ================= HIS POWER: the wall of shields. They stand round him in the air, points down, each one an arm's length from the next; the front stays open, there he looks at you himself
for i, (a, R_, y, L_) in enumerate(((-58, 1.02, 1.36, .58), (-86, 1.06, 1.50, .70), (-116, 1.04, 1.62, .78), (88, 1.04, 1.50, .70), (118, 1.06, 1.62, .78), (150, 1.00, 1.74, .84), (-148, 1.00, 1.74, .84))):
    a = np.radians(a); o = V(np.sin(a), 0, np.cos(a)); c0 = o * R_ + V(0, y, 0); B(f'orb{i}', 'spine', c0 - V(0, L_ * .45, 0)); shield(c0, V(0, -1, 0) - o * .22, o + V(0, .12, 0), L_, L_ * .215, f'orb{i}', f'sh{i % 4}', -.05, False, .13, 0., (.62, .93, 1., .95, .80, .56, .27, .0))
    for q in range(3): shield(c0 + V(0, .05 + .055 * q, 0) + o * .01 * q, V(0, 1, 0) + o * .15, o, .070 - .018 * q, .016 - .004 * q, f'orb{i}', f'sh{(i + q) % 4}', 0., False, .5)                          # a few splinters still on their way
ST_ = catmull([V(.46, .62, -.52), V(.78, .74, -.62), V(1.02, 1.08, -.66), V(1.00, 1.50, -.74), V(.80, 1.86, -.80), V(.86, 2.18, -.74), V(1.10, 2.40, -.62)], 101); SF = unit3(np.gradient(ST_, axis=0)); B('veil5', 'spine', ST_[0]); B('veil6', 'veil5', ST_[45])
for i in range(44):                                                                                                                      # and from the edge of the cape a stream of frost feathers
    s_ = (i + K.r.uniform(0, .8)) / 44; j = int(s_ * 100); sp = lerp(.020, .070, np.sin(np.pi * min(1, s_ * 1.1))); a = i * 2.4; e1 = unit(np.cross(SF[j], V(0, 1, .3))); e2 = np.cross(SF[j], e1); L_ = lerp(.26, .045, s_ ** .75) * K.r.uniform(.75, 1.15); shield(ST_[j] + (e1 * np.cos(a) + e2 * np.sin(a)) * sp, SF[j] + (e1 * -np.sin(a) + e2 * np.cos(a)) * .16, e1 * np.cos(a) + e2 * np.sin(a), L_, L_ * .19, 'veil5' if s_ < .45 else 'veil6', f'sh{i % 4}', .16, False, .30)
def needle(p_, d, L_, w, bone, pal_, m=6):
    """A straight hewn crystal: flat faces, sharp edges, a long point."""
    p_, d = np.asarray(p_, float), unit(np.asarray(d, float)); u1 = unit(np.cross(d, V(.31, .2, 1.))); u2 = np.cross(d, u1); a = (np.arange(m) + K.r.uniform(-.22, .22, m)) / m * 6.283 + rj(1.); cn = K.r.uniform(.30, .48); C = p_ + d * (np.array([0, cn, 1.]) * L_)[:, None]; G = C[:, None] + (u1 * np.cos(a)[:, None] + u2 * np.sin(a)[:, None])[None] * (np.array([.86, 1., .0]) * w)[:, None, None]; v, x = [], []
    for j in range(m): k = (j + 1) % m; v += [G[0, j], G[0, k], G[1, j], G[1, j], G[0, k], G[1, k], G[1, j], G[1, k], G[2, j]]; x += [(.05, .55, .30)[j % 3]] * 6 + [(.40, .05, .60)[j % 3]] * 3
    v = np.array(v).reshape(-1, 3, 3); nn = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]); fl = (nn * (v.mean(1) - (p_ + d * L_ * .4))).sum(1) < 0; v[fl] = v[fl][:, ::-1]; v = v.reshape(-1, 3); t = np.clip((v - p_) @ d / L_, 0, 1)
    K.parts.append(((v, np.arange(len(v)).reshape(-1, 3), np.c_[(.45 + .5 * t if pal_ == 'claw' else .96 - .90 * t) + 2 * K.T(pal_), np.array(x)]), 8, bone, False))
# the ground answers: ice grows out of it round his feet (only for the picture; in the game every step leaves frost)
B('perch', 'root', V(0, 0, 0))
for i in range(46):
    a = i * 2.39996; R_ = .30 + .36 * (i / 46) ** .8 + rj(.03); o = V(np.sin(a), 0, np.cos(a)); q = V(o[0] * R_, 0, o[2] * R_ + .06)
    if abs(q[0]) < .24 and q[2] > .0: continue
    L_ = np.interp(R_, [.30, .42, .66], [.15, .30, .07]) * K.r.uniform(.45, 1.25); needle(q - V(0, .03, 0), V(0, 1, 0) + o * K.r.uniform(.12, .50) + V(rj(.12), 0, rj(.12)), L_ + .03, L_ * .092 + .007, 'perch', f'sh{i % 4}')
BP = catmull([h(*q) for q in ((0, -.040, .500), (-.012, -.070, .590), (-.045, -.130, .680), (-.105, -.200, .745), (-.190, -.250, .770), (-.285, -.255, .760), (-.360, -.200, .740))], 26)
B('prop0', 'head', BP[0])                                                                                                    # the breath belongs to the picture; the game blows its own
for i in range(15): j = 4 + int(21 * (i + .5) / 15); q = BP[j] + V(rj(1), rj(1), rj(1)) * (.012 + .0030 * j); needle(q, unit(BP[min(25, j + 1)] - BP[j - 1]) + V(rj(.6), rj(.6), rj(.6)), K.r.uniform(.016, .036), K.r.uniform(.0026, .0046), 'prop0', 'claw', 5)
# ================= brow, crest, bill
SGN = 1.
shield(h(.004, .054, .262), V(.58, .36, -.76), V(.52, .56, .60), .360, .040, 'head', 'sh1', .10, True, .55, .04, (.40, .80, 1., 1., .80, .50, .22, .0))
p0, n0 = K.hit(h(0, .0, .20), unit(V(0, .55, 1.)), .4); p1, n1 = K.hit(h(0, .0, .02), unit(V(0, 1., .10)), .4); shield(p0 - n0 * .006, p1 - p0, n0 + n1, float(np.linalg.norm(p1 - p0)) * 1.25, .026, 'head', 'sh2', -.16, False, .55, 0., (.05, .50, .84, 1., .95, .74, .40, .0))          # the ridge of the helm: from the bill over the forehead to the crest
for i, (x0, z0, el, L_, w, bd, sp, tw) in enumerate(((0, .110, 60, .56, .054, -.30, 0., 1.), (0, -.030, 26, .58, .052, -.22, 0., 1.), (.022, .075, 50, .51, .036, -.28, .16, .55), (.040, .010, 36, .47, .036, -.26, .24, .45), (.056, -.060, 20, .42, .032, -.22, .32, .40))):                   # the crest of a helm: plumes swept back by the wind
    d = V(sp, np.sin(np.radians(el)), -np.cos(np.radians(el))); p, n = K.hit(h(x0 * .5, .02, z0), unit(V(x0 * 2.2, 1, -.12)), .3); nn = unit(np.cross(d, V(1, 0, 0))); nn = nn if nn[1] > 0 else -nn; q = catmull([V(*(p - n * .02)), V(*(p + unit(d) * L_ * .5 + V(0, .02, 0))), V(*(p + unit(d) * L_ + nn * bd * L_))], 5); shield(p - n * .020, d, nn * (1 - tw) + V(1, 0, 0) * tw, L_, w, 'head', f'sh{i % 4}', bd * (1 - tw), x0 > 0, .30, (-bd if tw == 1. else 0.) * SGN, (.45, .72, .92, 1., .92, .66, .32, .0))
def loft(R_, pal_, bone, tv):
    G = np.array(R_); n_, m = G.shape[:2]; f = np.array([q for i in range(n_ - 1) for j in range(m) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]); v = G.reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - np.repeat(G.mean(1), m, 0)[f[:, 0]])).sum() > 0 else f[:, ::-1]; add(v, f, np.repeat(tv, m), np.zeros(n_ * m), pal_, bone)
an = np.arange(16) / 16 * 6.283
for top, bone, pl_, C_, W_, Hh in ((1, 'head', 'bill', [(0, .016, .165), (0, .013, .270), (0, .004, .375), (0, -.014, .470), (0, -.040, .540)], (.050, .034, .023, .014, .002), (.040, .029, .021, .014, .002)), (0, 'jaw', 'bill2', [(0, -.018, .150), (0, -.008, .270), (0, -.012, .375), (0, -.026, .455), (0, -.044, .512)], (.044, .030, .020, .011, .002), (.017, .013, .010, .007, .002))):
    C = catmull([h(*q) for q in C_], 17); wd, hh = PI(np.linspace(0, 1, 5), W_)(np.linspace(0, 1, 17)) * H, PI(np.linspace(0, 1, 5), Hh)(np.linspace(0, 1, 17)) * H; T = unit3(np.gradient(C, axis=0)); up = np.stack([np.zeros(17), T[:, 2], -T[:, 1]], 1); cs, sn = np.cos(an), np.sin(an); prof_ = np.where(sn > 0, np.abs(sn) ** (.80 if top else 1.4), -np.abs(sn) ** (1.6 if top else .8) * .5); loft([C[i] + V(1, 0, 0) * (cs * wd[i])[:, None] + up[i] * (prof_ * hh[i])[:, None] for i in range(17)], pl_, bone, np.linspace(0, 1, 17))
# ================= HIS RING: the halo of the low sun
SP, SN_ = K.hit(V(0, 1.300, .03), V(0, 0, 1), .6); SC = SP + V(0, .020, .014); K.ball(SC, .056, 'sun', 'chest', False)
def ring(C_, U_, V_, RR, rr, dd, pal_, bone, m=120):
    a = np.linspace(0, 1, m + 1)[:-1]; e0 = -U_[None] * np.cos(a * 6.283)[:, None] + V_[None] * np.sin(a * 6.283)[:, None]; NA_ = unit(np.cross(V_, U_)); q8 = np.arange(8) / 8 * 6.283; G = C_ + e0[:, None] * (np.asarray(RR)[:, None] + np.cos(q8)[None] * rr[:, None])[..., None] + NA_[None, None] * (np.sin(q8)[None] * dd)[..., None]; f = np.array([q for i in range(m) for j in range(8) for q in ([i * 8 + j, (i + 1) % m * 8 + j, i * 8 + (j + 1) % 8], [i * 8 + (j + 1) % 8, (i + 1) % m * 8 + j, (i + 1) % m * 8 + (j + 1) % 8])]); v = G.reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - np.repeat(C_ + e0 * np.asarray(RR)[:, None], 8, 0)[f[:, 0]])).sum() > 0 else f[:, ::-1]; add(v, f, np.repeat(a, 8), np.tile(np.cos(q8) * .5 + .5, m), pal_, bone)
UA = unit(V(0, 1., -.12)); CH = V(0, 1.850, -.270); RR = .385; B('halo', 'neck', CH); w_ = np.minimum(np.arange(120) / 120, 1 - np.arange(120) / 120); ring(CH, UA, V(1, 0, 0), np.full(120, RR), np.interp(w_, [0, .10, .24, .285, .33, .5], [.007, .009, .011, .017, .011, .008]), .0045, 'halo', 'halo')
NA_ = np.cross(V(1, 0, 0), UA)
for i in range(22):                                                                                                                     # needles of ice that ride round on the wind, all in one direction, thinning out
    a0 = (.235 + .56 * i / 21) * 6.283; e1 = -UA * np.cos(a0) + V(1, 0, 0) * np.sin(a0); tg = UA * np.sin(a0) + V(1, 0, 0) * np.cos(a0); L_ = lerp(.120, .030, i / 21) * (1. if i % 2 else .62); shield(CH + e1 * (RR + .040 + .016 * (i % 3)) + NA_ * rj(.012), tg + e1 * .34, NA_, L_, L_ * .11, 'halo', f'sh{i % 4}', .0, False, .5)
# ================= the flippers: one blade from the shoulder to the point, and the light that hangs from it
FL = catmull([FA[0] + V(-.02, .02, 0), lerp(FA[0], FA[1], .5) + V(.012, .012, 0), FA[1], FA[2], V(.765, .500, .120), V(.775, .270, .215)], 41); FT = unit3(np.gradient(FL, axis=0)); FB = V(-.35, -.10, -1.); FQ = unit3(FB - FT * (FT @ FB)[:, None]); FNr = unit3(np.cross(FT, FQ)); u_ = np.linspace(0, 1, 41); FWD = PI([0, .12, .35, .60, .80, .93, 1.], [.074, .092, .114, .126, .104, .058, .001])(u_); FTH = np.interp(u_, [0, .15, .5, 1.], [.060, .044, .022, .004])
SECX = np.array([-.62, -.45, -.10, .40, .85, 1.0, .85, .40, -.10, -.45]); SECY = np.array([0, .42, 1., .82, .34, 0, -.34, -.82, -1., -.42]); G = FL[:, None] + FQ[:, None] * (SECX[None] * FWD[:, None])[..., None] + FNr[:, None] * (SECY[None] * FTH[:, None])[..., None]
f = np.array([q for i in range(40) for j in range(10) for q in ([i * 10 + j, (i + 1) * 10 + j, i * 10 + (j + 1) % 10], [i * 10 + (j + 1) % 10, (i + 1) * 10 + j, (i + 1) * 10 + (j + 1) % 10])]); v = G.reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - np.repeat(FL, 10, 0)[f[:, 0]])).sum() > 0 else f[:, ::-1]; add(v, f, np.repeat(u_, 10), np.tile((SECX + .62) / 1.62, 41), 'blade', 'waR', True); BLADE = v
armw = lambda t: (1 - smooth(.22, .46, t), smooth(.22, .46, t) * (1 - smooth(.50, .72, t)), smooth(.22, .46, t) * smooth(.50, .72, t))
def cloths(ix, nb):
    """Aurora: see-through sheets. Returns one mesh with weights and a picture (colour, light, transparency)."""
    VV, FF, UU, WW, TX = [], [], [], [], []; S_ = 512; side = lambda q, c: ix[q[:-1] + c] if q[-1] in 'RL' else ix[q]
    def sheet(G, weights, tex, mir):
        n_, m_ = G.shape[:2]; k = len(TX); f = np.array([q for i in range(n_ - 1) for j in range(m_ - 1) for q in ([i * m_ + j, (i + 1) * m_ + j, i * m_ + j + 1], [i * m_ + j + 1, (i + 1) * m_ + j, (i + 1) * m_ + j + 1])]); uu, vv_ = np.meshgrid(np.linspace(.004, .996, n_), np.linspace(.004, .996, m_), indexing='ij'); TX.append(tex)
        for c in ('R', 'L') if mir else ('R',):
            v = G.reshape(-1, 3) * V(1 if c == 'R' else -1, 1, 1); W = np.zeros((len(v), nb), np.float32)
            for q, w in weights.items(): W[:, side(q, c)] += np.repeat(w, m_)
            FF.append((f if c == 'R' else f[:, ::-1]) + sum(len(q) for q in VV)); VV.append(v); UU.append(np.c_[uu.ravel(), vv_.ravel() + k]); WW.append(W)
    def curtain(seed, rays, top=0., hue=(0., 1.), fade=(1., 1.), amount=1.):
        """u along the edge it hangs from, v downwards."""
        u, v = np.meshgrid((np.arange(S_) + .5) / S_, (np.arange(S_) + .5) / S_); q = np.c_[u.ravel() * rays, v.ravel() * .8, np.full(S_ * S_, seed)]; a = noise3(q, 1., 3).reshape(S_, S_); a2 = noise3(np.c_[u.ravel() * rays * .22, v.ravel() * .4, np.full(S_ * S_, seed + 5.)], 1., 2).reshape(S_, S_); ln = .45 + .55 * smooth(.32, .62, a2); al = (.16 + 1.05 * smooth(.38, .68, a)) * smooth(1., .25, v / ln) ** 1.15; al = al * smooth(0, .06, u) * smooth(1., .90, u) if fade[0] else al; hem = np.exp(-(v / .045) ** 2) * .55; al = np.clip((al + hem) * amount, 0, .92) * smooth(1., .80, v); t = np.clip(lerp(hue[0], hue[1], v / np.maximum(ln, .3) + .25 * (a2 - .5)), 0, 1).ravel(); c = aur(t); c = mix(c, AQUA, (hem.ravel() * .8 + .35 * smooth(.6, .8, a.ravel())) * .8); return c.reshape(S_, S_, 3), al
    top = FL[7:41] + FQ[7:41] * (FWD[7:41] * .90)[:, None]; s_ = np.linspace(0, 1, 34); r = np.linspace(0, 1, 14); L_ = np.interp(s_, [0, .3, .7, 1.], [.34, .56, .50, .26]); D = unit3(V(-.10, -1., -.42) + 0 * top); fo = np.sin(s_[:, None] * 17 + r[None] * 2.2) * r[None] ** .8 * .036 + np.sin(s_[:, None] * 7.3 + 1) * r[None] * .030; G = top[:, None] + D[:, None] * (L_[:, None] * r[None])[..., None] + V(1., .0, -.45)[None, None] * fo[..., None]; G[..., 1] = np.maximum(G[..., 1], .02); wa, wb, wc = armw(np.linspace(u_[7], 1, 34)); sheet(G, dict(waR=wa, wbR=wb, wcR=wc), curtain(1.3, 26., amount=1.35), True)
    j = np.linspace(2, 100, 60); jt = j.astype(int); T = TT[jt]; un = unit3(np.cross(T, V(1, 0, 0))); un = un * np.where(un[:, 1:2] + (T[:, 1:2] > .7) * -un[:, 2:3] * 3 > 0, 1, -1); s_ = np.linspace(0, 1, 60); hw = np.interp(s_, [0, .2, .6, 1.], [.20, .25, .15, .03]); r = np.linspace(-1, 1, 13); G = TP[jt][:, None] + V(1, 0, 0)[None, None] * (r[None] * hw[:, None])[..., None] + un[:, None] * (.018 + .018 * np.sin(s_[:, None] * 24 + r[None] * 2.4) * (.3 + s_[:, None]) + .03 * (1 - r[None] ** 2))[..., None]; w = {}; bl = [smooth(.2 * i - .10, .2 * i + .10, s_) for i in range(1, NT)]; left = np.ones(60)
    for i in range(NT): g = bl[i] if i < NT - 1 else 0 * s_; w[f'tail{i}'] = left * (1 - g); left = left * g
    u, v = np.meshgrid((np.arange(S_) + .5) / S_, (np.arange(S_) + .5) / S_); a = noise3(np.c_[u.ravel() * 5, v.ravel() * 13, 0 * u.ravel() + 8], 1., 3).reshape(S_, S_); al = np.clip((.30 + .95 * smooth(.36, .66, a)) * smooth(0, .30, v) * smooth(1, .70, v) * smooth(1., .72, u) * smooth(0, .04, u), 0, .9); c = aur(np.clip(u * 1.05 + .3 * (a - .5), 0, 1).ravel()).reshape(S_, S_, 3); c = mix(c, AQUA, .45 * smooth(.6, .8, a)); sheet(G, w, (c, al), False)
    BR = catmull([h(*q) for q in ((0, -.040, .500), (-.012, -.070, .590), (-.045, -.130, .680), (-.105, -.200, .745), (-.190, -.250, .770), (-.285, -.255, .760), (-.360, -.200, .740))], 26); BT = unit3(np.gradient(BR, axis=0)); u, v = np.meshgrid((np.arange(S_) + .5) / S_, (np.arange(S_) + .5) / S_); wd = np.interp(np.linspace(0, 1, 26), [0, .15, .5, .85, 1.], [.014, .040, .105, .150, .170]); r = np.linspace(-1, 1, 7)      # his breath: frost that glows
    for k_, e0 in enumerate((V(1, 0, 0), V(0, 1, .2), unit(V(1, 1, .1)), unit(V(-1, 1, .1)))):
        sd = unit3(np.cross(BT, np.cross(e0, BT))); G = BR[:, None] + sd[:, None] * (r[None] * wd[:, None])[..., None]; a = noise3(np.c_[u.ravel() * 5 - v.ravel(), v.ravel() * 3.2, 0 * u.ravel() + 20 + 7 * k_], 1., 4).reshape(S_, S_); av = np.abs(v * 2 - 1); al = np.clip((.10 + .85 * smooth(.36, .70, a)) * np.exp(-(av / .42) ** 2) * smooth(1., .70, av) * smooth(0, .10, u) * smooth(.96, .28, u + .22 * (a - .5)), 0, .62); al[u > .97] = 0; c = mix(AQUA * np.ones((S_ * S_, 3)), FROST, np.clip(.35 + 1.2 * (a.ravel() - .4), 0, 1)).reshape(S_, S_, 3); sheet(G, dict(prop0=np.ones(26)), (c, al), False)          # soft mist: nothing at the edges, nothing at the end
    n_ = len(TX); col = np.concatenate([np.dstack([srgb(c), a]) for c, a in TX]); em = np.concatenate([c * .85 for c, a in TX]); uv = np.vstack(UU); uv[:, 1] /= n_; v, f = np.vstack(VV), np.vstack(FF)
    return dict(name='veil', v=v, n=kit_.normals(v, f), uv=uv, f=f, w=np.vstack(WW), color=Image.fromarray((col.clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA'), emit=Image.fromarray((srgb(em).clip(0, 1) * 255 + .5).astype(np.uint8)), rough=.6, double=True, blend=True)
K.cloths = cloths
# ================= the window
WA = PI([.150, .185, .240, .340, .470, .600, .820, 1.040, 1.180, 1.270, 1.330, 1.375], [2, 30, 47, 55, 58, 61, 64, 65, 60, 46, 28, 2])
HUD = [(-.112, 1.02), (-.083, .95), (-.054, 1.05), (-.025, .97), (.004, 1.03), (.078, 1.14)]
def sky(X, Y):
    """The polar night behind the window. X: metres across, Y: height. Returns colour and light."""
    n = len(X); c = ramp(['#1d7d8c', '#0f5a70', '#0a4258', '#083246', '#07283a', '#0a3044', '#2a4a58', '#c98a5a', '#ffc870'], np.interp(Y, [.38, .46, .58, .78, 1.00, 1.14, 1.22, 1.285, 1.34], np.linspace(0, 1, 9))); em = c * (.10 + .34 * smooth(1.16, 1.30, Y))[:, None]
    d = np.hypot(X, (Y - 1.31) * 1.15); em += X_('#ff9a5a') * (.30 * np.exp(-(d / .15) ** 2))[:, None]; c = mix(c, X_('#ff9f6e'), .62 * np.exp(-(d / .150) ** 2)); c = mix(c, SUN, .8 * np.exp(-(d / .075) ** 2)); em += GOLD * (.45 * np.exp(-(d / .085) ** 2))[:, None]
    for y0, a1, k1, p1, a2, k2, p2, hg, am, h0, h1 in ((.900, .050, 10., 2.7, .018, 25., 4., .170, .66, .25, 1.1), (.610, .065, 8.5, .6, .022, 21., 1., .300, 1.1, .0, 1.)):       # two curtains of light, sharp below, rays above
        yb = y0 + a1 * np.sin(X * k1 + p1) + a2 * np.sin(X * k2 + p2); hh = Y - yb; sl = 1 / np.sqrt(1 + (a1 * k1 * np.cos(X * k1 + p1)) ** 2); r1 = noise3(np.c_[X * 48 + y0 * 40, Y * 1.6, X * 0], 1., 2); r2 = noise3(np.c_[X * 11 + y0 * 9, Y * .8, X * 0], 1., 2); up = hg * (.35 + .95 * smooth(.32, .66, r2)) * (.65 + .6 * r1); au = smooth(-.009, .005, hh) * np.exp(-np.clip(hh, 0, None) / up) * (.50 + .75 * smooth(.35, .65, r1)) * (.7 + .3 / sl); au = np.clip(au * am, 0, 1); hue = aur(np.clip(h0 + (h1 - h0) * hh / (hg * 1.1), 0, 1)); hue = mix(hue, AQUA, .65 * np.exp(-(hh / .018) ** 2)); c = mix(c, hue, au * .94); em += hue * (au * .80)[:, None]
    yh = .372 + .006 * np.sin(X * 31) + .004 * np.sin(X * 77 + 1); gl = np.exp(-np.clip(Y - yh, 0, None) / .045) * (Y > yh); ro_ = np.exp(-((Y - yh - .012) / .015) ** 2) * (Y > yh) + .55 * np.exp(-np.clip(Y - yh, 0, None) / .055) * (Y > yh); c = mix(c, X_('#ff9aa0'), np.clip(ro_, 0, 1)); em += X_('#ff7f86') * (np.clip(ro_, 0, 1) * .75)[:, None]; gr = smooth(-.002, .003, yh - Y); w = noise3(np.c_[X * 9 - Y * 16, Y * 60, X * 0], 1., 2); sn = mix(X_('#3f93a8') * np.ones((n, 3)), X_('#dcfbff'), smooth(.35, .7, w) * .8 + .2); sn = mix(sn, X_('#0f5468'), smooth(.32, .22, Y) * .8); c = mix(c, sn, gr); em = em * (1 - gr)[:, None] + sn * (gr * .10)[:, None]
    for i, (x0, s_) in enumerate(HUD):                                                                                                                         # the huddle. One stands outside, where the wind comes from
        h_ = .078 * s_; xx = (X - x0 - (.004 if i == 5 else 0) * (Y - .46) / .06) / h_; yy = (Y - (.352 - .005 * (i % 2))) / h_; body = np.hypot(xx / .23, (yy - .38) / .42); head = np.hypot(xx / .125, (yy - .86) / .15); m_ = np.maximum(smooth(1.06, .94, body), smooth(1.08, .92, head)); c = mix(c, X_('#041219'), m_); em = em * (1 - m_)[:, None]; be = smooth(1.1, .8, np.hypot((xx + .07) / .10, (yy - .36) / .27)); c = mix(c, X_('#8fc9d6'), be * .55); th = smooth(1.1, .7, np.hypot((xx + .05) / .075, (yy - .72) / .055)); c = mix(c, GOLD, th); em += GOLD * (th * (1.1 if i == 5 else .25))[:, None]
    for q, (sz, r0) in enumerate(((.052, .0036), (.034, .0024), (.024, .0016))):                                                                                  # falling snow, near and far, driven a little by the wind
        gx, gy = (X + .22 * Y) / sz, Y / sz; ii, jj = np.floor(gx), np.floor(gy); rn = lambda k: np.abs(np.sin(ii * 12.9898 + jj * 78.233 + k * 37.7 + q * 9.1) * 43758.5453) % 1; dx, dy = (gx - ii - .25 - .5 * rn(1)) * sz, (gy - jj - .25 - .5 * rn(2)) * sz; fl = smooth(1.15, .55, np.hypot(dx, dy * .72) / (r0 * (.7 + .6 * rn(3)))) * (rn(4) > .52) * smooth(.36, .42, Y) * smooth(1.10, .86, Y) * (.9 - .22 * q); c = mix(c, X_('#f2ffff'), fl); em += X_('#d8fbff') * (fl * .40)[:, None]
    dr = smooth(.60, .72, noise3(np.c_[X * 5 + Y * 9, Y * 85 - X * 14, X * 0 + 2], 1., 2)) * smooth(.50, .40, Y) * smooth(.30, .36, Y) * smooth(-.15, .1, X); c = mix(c, FROST, dr * .40); return c, em
# ================= paint
EY = K.dec[0]
def paint(s, P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; x, y, z = A.T; q = s.hp(P); hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .56); yc = np.clip(y, .115, 1.64); ph = np.degrees(np.arctan2(x, z - aty(yc, SZ))); rad_ = (aty(yc, SW) + aty(yc, SD)) / 2; hd = (y > 1.62)
    leg = smooth(.150, .120, y); arm = smooth(.0, .02, x - aty(yc, SW) * 1.02) * (y > .7)
    # plumage of the night: long narrow feathers, indigo at the root, a cold light at the tip
    fl = lambda p, n_: unit3(np.c_[p[:, 0] * .25, np.full(len(p), -1.), np.where(p[:, 1] > 1.6, -.9, -.12)]); sf = lambda p: np.where(p[:, 1] > 1.55, .017, .036); hh, rr, sh = fur(s, P, N, sf, fl, None, .050, 5, 3.6); c = mix(INK * np.ones((n, 3)), INDIGO, smooth(.30, .75, rr) * .55 + .30 * smooth(-.3, .7, N[:, 1])); c = mix(c, c * .45, sh * .7); hm += hh
    bk = smooth(-.05, -.45, N[:, 2]) * smooth(1.44, 1.30, y) * smooth(.33, .50, y); ry = noise3(np.c_[x * 34, y * 2.2, 0 * x], 1., 2); hu = aur(np.clip((1.36 - y) / .95, 0, 1)); c = mix(c, hu, bk * .55); em += hu * (bk * (.25 + .75 * smooth(.35, .65, ry)) * .55)[:, None]                    # the light behind the cape
    # the window: an old shield, its frame is ice that has grown inwards
    wa = WA(yc); X = np.radians(ph) * rad_; e_ = (np.radians(wa) * rad_ - X) * (y < 1.375) * (y > .150) + -1. * ((y >= 1.375) | (y <= .150)); lace = noise3(np.c_[np.sign(P[:, 0]) * X * 40, y * 40, 0 * y], 1., 3); wi = smooth(-.002 - .02 * smooth(1.20, 1.30, y), .002 + .05 * smooth(1.20, 1.30, y), e_) * (1 - arm) * (N[:, 2] > -.35); sc_, se_ = sky(np.sign(P[:, 0]) * X, y); c = mix(c, sc_, wi); em = em * (1 - wi)[:, None] + se_ * wi[:, None]; hm *= 1 - wi; ro = lerp(ro, .30, wi)
    top_ = smooth(1.26, 1.18, y); pt_ = noise3(np.c_[np.sign(P[:, 0]) * 3 + X * 0, y * 11, 0 * y], 1., 2); pt_ = smooth(.40, .66, pt_); fr = smooth(.008 + .026 * pt_ + .060 * (lace - .55), .060 * (lace - .55), e_) * wi * top_ * (.35 + .65 * pt_); c = mix(c, mix(X_('#7fdcea'), FROST, smooth(.018, .0, e_)), fr * .88); em = em * (1 - .75 * fr)[:, None] + ICE * (fr * .10)[:, None]; hm += .003 * fr; br_ = smooth(.40, .58, noise3(np.c_[X * 22, y * 22, np.sign(P[:, 0]) * 4], 1., 3)); ed = smooth(.0045, .0010, np.abs(e_ + .002)) * (1 - arm) * (y > .16) * (y < 1.38) * top_ * br_; c = mix(c, FROST, ed * .75); hm += .002 * ed
    # the gold of the emperor: a flame from behind the eye down the side of the neck to the sun
    ga = np.interp(y, [1.285, 1.33, 1.38, 1.44, 1.52, 1.60, 1.70, 1.80, 1.86], [0, 16, 36, 56, 76, 90, 102, 112, 120]); th_ = np.interp(y, [1.29, 1.38, 1.50, 1.62, 1.72, 1.80, 1.85], [.024, .017, .019, .026, .028, .017, .0]) * (1 + .16 * (noise3(P * V(1, .22, 1), 30., 1) - .5)); pn = np.degrees(np.arctan2(x, z - lerp(aty(yc, SZ), .055, smooth(1.50, 1.72, y)))); sl = np.interp(y, [1.28, 1.40, 1.50, 1.60, 1.70, 1.86], [.30, .42, .62, .80, .92, .92]); dg = np.abs(np.radians(pn - ga)) * np.interp(y, [1.28, 1.40, 1.50, 1.60, 1.80], [.24, .19, .15, .13, .15]) * sl; go = smooth(1.12, .62, dg / np.maximum(th_, .002)) * smooth(1.262, 1.285, y) * (y < 1.86); t_ = np.clip((1.86 - y) / .5, 0, 1); gc = ramp(['#ff7f8c', '#ff9a68', '#ffb95a', '#ffe39a'], t_); c = mix(c, gc, go * .95); c = c * (1 - go * (.34 * sh + .30 * (.5 - rr)))[:, None]; em += gc * (go * (.05 + .30 * t_ ** 2))[:, None]; go2 = smooth(1.75, .95, dg / np.maximum(th_, .016)) * (1 - go) * smooth(1.27, 1.33, y) * (y < 1.9) * (1 - wi); c = mix(c, X_('#8a4a66'), go2 * .45)
    # face
    d = A - EY['o']; u, w = d @ EY['u'] / EY['z'], d @ EY['v'] / EY['z']; near = (np.linalg.norm(d, axis=1) < EY['z'] * 3.2) * 1.; r = np.hypot(u * .84, w + .05); c = mix(c, INK, smooth(1.9, 1.1, r) * near * .85); em *= (1 - smooth(1.8, 1.2, r) * near)[:, None]; em_l = 0 * np.exp(-((r - 1.36 - .10 * u) / .07) ** 2) * smooth(.1, -.4, w) * near; c = mix(c, AQUA, em_l * .85); em += TEAL * (em_l * .55)[:, None]                                         # one thin line of light under the eye
    bl_ = np.interp(q[:, 2], [-.20, -.10, .05, .16, .26], [.170, .135, .092, .070, .050]); hm_ = smooth(-.004, .010, q[:, 1] - bl_) * smooth(-.17, .02, q[:, 2] + .06 * (noise3(P, 40., 2) - .5)) * hd; _, _, ec = cracks(P, .085, 6, .07); ic = ramp(['#0c3c62', '#2486b8', '#84d8f2', '#e8fbff'], np.clip(.18 + .55 * N[:, 1] + .35 * (noise3(P, 9., 2) - .5), 0, 1)); ic = mix(ic, FROST, smooth(.010, .002, ec) * .5); c = mix(c, ic, hm_); ro = lerp(ro, .22, hm_); hm *= 1 - hm_
    c = mix(c, X_('#092c46'), leg * .7); ft = smooth(.12, .02, y) * leg; c = mix(c, X_('#1b7f98'), ft * .55); return c, hm, ro, em
K.coat('#092c46', '#115074', '#092c46')
# ================= weights and files
def reweigh(v, W, bn):
    W = np.array(W, float); ix = {q: i for i, q in enumerate(bn)}; A = np.c_[np.abs(v[:, 0]), v[:, 1:]]; d, j = cKDTree(BLADE).query(A); m = d < 1e-5; t = u_[j // 10]; R = v[:, 0] >= 0; W[m] = 0
    for c, s_ in (('R', R), ('L', ~R)):
        for q, w in zip(('wa', 'wb', 'wc'), armw(t)): W[m & s_, ix[q + c]] = w[m & s_]
    root = m & (t < .16); k = .55 * smooth(.16, .0, t); W[root] *= (1 - k[root])[:, None]; W[root, ix['chest']] += k[root]; return W / W.sum(1, keepdims=True)
K.reweigh = reweigh; write_ = kit_.write_glb
def write_glb_(path, bones, parts, **k):
    names = [q[0] for q in bones]; ix = {q: i for i, q in enumerate(names)}; parts[0]['w'] = reweigh(np.asarray(parts[0]['v'], float), parts[0]['w'], names).astype(np.float32); veil = cloths(ix, len(names)); veil.pop('blend'); write_(path, bones, parts + [veil], **k)
    d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n])          # the writer only knows cut-out edges; light needs real transparency
    for m in J['materials']:
        if m['name'].startswith('eye'): m['pbrMetallicRoughness']['roughnessFactor'] = .85; m['extras'] = {'alive': 1}          # matt: the light on the eye is painted, gloss on top looks like plastic
        if m['name'] == 'veil': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
kit_.write_glb = write_glb_
# ================= pose: it stands in the wind for somebody. Chest out, one blade held away from the body, the train blown to the side
K.pose = dict(chest=[-.05, .06, 0], neck=[.02, .12, 0], head=[.05, .22, .02], waR=[-.12, 0, .20], wbR=[-.10, 0, .10], waL=[.06, 0, -.02], wbL=[.10, 0, .10], tail0=[0, -.16, 0], tail1=[0, -.16, 0], tail2=[0, -.14, 0], tail3=[.04, -.14, 0], tail4=[.06, -.10, 0], bbR=[0, 0, 0])
front = lambda c: (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .004)
dense_unwrap([(2.0, lambda c: front(c) & (c[:, 1] > 1.56)), (1.75, lambda c: front(c) & (c[:, 2] > aty(c[:, 1], SZ) - .02) & (c[:, 1] > .30)), (.75, lambda c: ~front(c))])
SHEET = {}
def away(A, N, q, P, hem=False):
    """The far third of the train goes over into snow, and snow falls from the hems of the aurora (hem). The sheets of light already fade by themselves; the painted window stays as it is."""
    if not SHEET: c = cloths({q_[0]: i for i, q_ in enumerate(b.bones)}, len(b.bones)); m, k = 2 * 34 * 14, 26 * 7; w = c['v']; SHEET.update(a=cKDTree(w), t=cKDTree(np.vstack([w[:m], w[-4 * k:]])), r=np.r_[np.tile(np.linspace(0, 1, 14), 68), np.tile(np.repeat(np.linspace(-.1, .9, 26), 7), 4)])
    d, j = cKDTree(TP).query(P); e = smooth(.56, .96, j / 100.) * (d < .34) * (P[:, 2] < -.9); d, j = SHEET['t'].query(P); return (smooth(.55, .95, SHEET['r'][j]) * (d < 1e-4) if hem else e * (SHEET['a'].query(P)[0] > 1e-4),)
from wonder import wonder
wonder(K, ends=[away], into='snow', shed=[lambda *q: away(*q, hem=True)], trace='frost', power=tuple(SC), reach=.55)
K.save(tris=36000, head_tex=1.)
