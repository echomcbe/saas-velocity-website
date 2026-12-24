"""FAIRY 11. HEDGELANTINE, the Rose behind the Hedge.  Size 0.8 m
ONE IDEA: a shy hedgehog whose back IS a small rose garden at night: its spines are rose stems, and the roses are lanterns.
Power: moonlit sap in the stems lights the buds from inside; thorns below, flowers above; the finisher is The Whole Bush.
STORY: every night it leaves a rose on somebody's step, to pay the rent for one hard winter.
SHAPE: pear body standing, cream face a third of the height, wild garden behind and above leaning to one side, two stems
meeting over the head as an arch with one hanging bud, one perfect rose held out in both paws.
GREY=1 in front of draft.sh builds the plain grey body and head without the garden."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from lightkit2 import *
import hero as hero_
from eyes import alive
GREY = bool(os.environ.get('GREY'))
K = Lit('fairy_11'); G = Glow(K); b = K.b; B = b.bone; h = K.h; c_, e_ = K._c, K._e; rg = np.random.default_rng(11)
# ================================================================ the body: a round pear standing on two short legs, the back a dome
H = K.H = 1.0; K.S, K.L = .55, .24; K.alive = .05; K.shade = (.80, .66, .66); HC = K.hc = V(0, .815, .105); K.nk = [V(0, .60, .015), V(0, .69, .055)]; K.nb = K.nk[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .26, -.04]); B('spine', 'hips', [0, .40, -.06]); B('chest', 'spine', [0, .52, -.02]); B('neck', 'chest', K.nk[0]); B('head', 'neck', h(0, -.13, -.07)); B('jaw', 'head', h(0, -.10, .03))
b.ell('hips', [0, .300, -.030], [.232, .200, .212], .10); b.ell('hips', [0, .305, .050], [.205, .180, .172], .07); b.ell('spine', [0, .445, -.105], [.300, .272, .215], .11); b.ell('chest', [0, .530, .000], [.162, .140, .150], .09); b.cap('neck', [0, .56, .00], h(0, -.07, -.04), .140, .150, .09)
BK = [V(.125, .245, -.010), V(.172, .175, .085), V(.160, .072, .022), V(.164, .036, .150)]; FR = [V(.140, .545, .055), V(.232, .445, .120), V(.176, .430, .250), V(.104, .462, .318)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('baR', [.150, .215, .030], [.100, .105, .115], .050); b.cap('bbR', BK[1], BK[2], .070, .052, .030); b.cap('bcR', BK[2], BK[3] + V(0, .004, -.055), .050, .043, .022)
for i, (dx, dz, r) in enumerate(((-.038, -.006, .0215), (.000, .022, .025), (.038, -.002, .0215))): b.cap('bcR', BK[3] + V(dx * .5, -.002, -.060), BK[3] + V(dx, -.010, dz), r * 1.10, r, .006)
b.cap('faR', FR[0], FR[1], .062, .050, .030); b.cap('fbR', FR[1], FR[2], .049, .036, .012); ax_ = unit(FR[3] - FR[2]); b.ell('fcR', lerp(FR[2], FR[3], .42), [.038, .046, .032], .012, align(ax_))
for i in range(3): a = (i - 1.) ; q = lerp(FR[2], FR[3], .66) + V(.004 * a, a * .026, 0); b.cap('fcR', q, q + ax_ * .040 + V(-.006, a * .004, -.004), .0145, .0118, .004)
# ================================================================ the head: round, broad cheeks, a short soft snout
K.nz = .24; e_('head', (0, .022, -.028), (.202, .188, .178), .06); e_('head', (0, .052, .052), (.134, .098, .096), .08); e_('head', (.106, -.068, .035), (.112, .092, .108), .07)
c_('head', (0, -.042, .085), (0, -.060, .200), .086, .036, .065); e_('head', (0, -.054, .220), (.031, .027, .027), .022); e_('jaw', (0, -.118, .080), (.078, .042, .092), .045)
ep, eu, ev, ed = K.seat_eye((.099, -.004, .135), (.42, .03, .91), 3, .057, [(-.98, -.04), (-.76, .52), (-.14, .86), (.54, .80), (.98, .34), (.96, -.26), (.52, -.72), (-.16, -.84), (-.76, -.56)], ball=(.066, .064, .052), sink=.0545, socket=(.067, .063, .028), so=.026)
K.eyelid((0, 1, 2, 3, 4), .17, .0100, .0, .011); K.eyelid((5, 6, 7, 8), -.14, .0060, .0, .010)
MO = K.drop(b.arrays(), [h(*p) for p in catmull([V(0, -.097, .215), V(.015, -.106, .205), V(.033, -.103, .185), V(.046, -.094, .165), V(.054, -.085, .15)], 14)], unit(V(.25, -.15, 1.)))
MT = cKDTree(catmull(MO, 90))
K.pair('ea', 'head', h(.130, .140, -.040)); EC = h(.158, .183, -.035); ER = rot(-6, 24, -30); b.cap('eaR', h(.112, .120, -.045), h(.145, .165, -.040), .046, .040, .03); b.ell('eaR', EC, V(.052, .055, .024), .020, ER); b.ell('eaR', EC + ER @ V(0, .004, .026), V(.034, .037, .017), .010, ER, -1)
K.claws = []; K.nos = []; K.tail = [V(0, .3, -.3), V(0, .3, -.4)]; K.nline = catmull([V(0, .52, 0), *K.nk, h(0, 0, -.03)], 60); K.bline = catmull([K.nk[0], V(0, .42, -.1), V(0, .3, -.2)], 60); K.freeze()
# ================================================================ colour
EDX = K.dec[0]
def eyed(P): d = P - K.ep; return np.hypot(d @ EDX['u'], (d @ EDX['v']) * 1.10) / EDX['z'] + 9. * (np.abs(d @ K.ed) > .10)
_A = b.arrays(); _m = np.isin(_A[:, 1], [b.names[q] for q in ('faR', 'fbR', 'fcR')]) & (_A[:, 21] > 0); ARMS, BODY = _A[_m], _A[~_m]
def coat(A, N, q, P):
    n = len(A); w = noise3(P, 6., 3) - .5; f1 = noise3(P * V(1, .5, 1), 30., 2) - .5; y = A[:, 1]
    if GREY:
        c = np.tile(hexc('#9a9a9c'), (n, 1)); c = mix(c, hexc('#4a4a4e'), np.exp(-(MT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]])[0] / .0046) ** 2) * .9); return c * (1 + .10 * f1)[:, None], np.zeros((n, 3))
    haz = ramp(['#3e2a20', '#5a4030', '#7c5c42', '#9c7c5a', '#b69874'], (y - .02) / .80 + .35 * w + .10 * N[:, 1]); c = haz.copy()
    arm = smooth(.007, -.007, field(ARMS, A) - field(BODY, A))
    bel = smooth(1.12, .72, np.linalg.norm((A - V(0, .36, .20)) / V(.19, .25, .17), axis=1) + .5 * w) * (1 - arm); c = mix(c, ramp(['#d8ac80', '#f0d2a8', '#fbe6c6'], (y - .16) / .40 + .2 * w), bel)
    bk = smooth(-.05, -.19, A[:, 2] + .10 * w) * smooth(.12, .24, y); c = mix(c, ramp(['#2c2c1c', '#414626', '#566034'], (y - .2) / .6 + .5 * w), bk * .85)
    paw = np.maximum(arm * smooth(.10, .045, np.linalg.norm(A - FR[3], axis=1)), smooth(.085, .035, y)); c = mix(c, ramp(['#8a4e40', '#b87460', '#d8988a'], .5 + .4 * N[:, 1] + .6 * w), paw)
    # the face
    x, yy, z = q[:, 0], q[:, 1], q[:, 2]; ax = np.abs(x); hd = smooth(.30, .255, np.linalg.norm(q * V(1, 1, .92), axis=1)) * smooth(-.085, -.035, z + .25 * ax * 0) * smooth(-.22, -.15, yy)
    hc = ramp(['#705038', '#8c6a4a', '#a4825e'], .5 + 1.2 * w + .4 * N[:, 1])
    # the cream mask: over muzzle, round the eyes and down the cheeks; a hazel point comes down the middle of the brow
    top = .058 + .055 * np.exp(-((ax - .100) / .062) ** 2) - .075 * np.exp(-(ax / .034) ** 2)
    mask = smooth(.020, -.022, yy - top + .03 * w) * smooth(.205, .160, ax + .25 * np.clip(yy, 0, 1)) * smooth(-.02, .05, z)
    cream = ramp(['#e8c198', '#f8dfba', '#fff0d6'], .5 + .45 * N[:, 1] + .8 * w)
    fc = mix(hc, cream, mask)
    near = eyed(np.c_[np.abs(P[:, 0]), P[:, 1:]]); ring = np.exp(-((near - 1.22) / .24) ** 2); fc = mix(fc, hexc('#94704e'), ring * .55 * mask)
    blush = np.exp(-(((ax - .136) / .045) ** 2 + ((yy + .072) / .030) ** 2)) * smooth(.02, .09, z); fc = mix(fc, hexc('#f28a80'), blush * .70)
    ns = smooth(1.15, .90, np.linalg.norm((np.c_[ax, yy, z] - V(0, -.043, .248)) / V(.034, .028, .028), axis=1)); fc = mix(fc, hexc('#3a1c22'), ns)
    mt = MT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]])[0]; fc = mix(fc, hexc('#7a3a34'), np.exp(-(mt / .0042) ** 2) * .95); fc = mix(fc, hexc('#8a4a3c'), np.exp(-(x / .0030) ** 2) * smooth(-.102, -.094, yy) * smooth(-.066, -.074, yy) * (z > .19) * .8)
    fc = fc * (1 + .45 * f1)[:, None]
    c = mix(c, fc, hd)
    ear = smooth(.110, .082, np.linalg.norm(A - EC, axis=1)) * (yy > .11); c = mix(c, ramp(['#7a4628', '#a86a3a', '#d8a070'], (yy - .12) / .12), ear); inn = ear * smooth(.052, .034, np.linalg.norm((A - EC) @ ER * V(1, .9, 0), axis=1)) * (N[:, 2] > 0); c = mix(c, hexc('#e89a8a'), inn * .85)
    e = c * (.05 * hd * mask)[:, None]
    return c, e
K.coatfn = coat
def paint(A, N, q, P): c, e = K.coatfn(A, N, q, P); return np.ones(len(A)), c, e.max(1) / np.maximum(c.max(1), .05)
K.coat('#935c34', '#b47c48', '#f0d2a8', 'fur', .030, .35, tone=.05, gap=.10, rough=.92, nose=None, mouthc='#7a3a34', marks=[paint]); K.furpal('fur')
# ---------------------------------------------------------------- short soft fur
def bone_of(P):
    A_ = b.arrays(); ids = [q[0] for q in b.bones]; best = np.full(len(P), 9.); o = np.zeros(len(P), int)
    for i in np.unique(A_[:, 1]).astype(int):
        z = A_[(A_[:, 1] == i) & (A_[:, 21] > 0)]
        if len(z): d = field(z, P); m = d < best; best[m] = d[m]; o[m] = i
    return np.array([ids[i][:-1] + 'R' if ids[i][-1] in 'LR' and ids[i][:-1] + 'R' in ids else ids[i] for i in o])
def hq(P): return P - HC
def onface(P): q = hq(P); return (np.linalg.norm(q, axis=1) < .31) & (q[:, 1] > -.19) & (q[:, 2] > -.02)
def keep(P, N): q = hq(P); return (P[:, 1] > .075) & ((P[:, 2] > -.13) | onface(P) | ((q[:, 1] > -.05) & (np.linalg.norm(q, axis=1) < .27))) & (eyed(P) > 1.14) & (np.linalg.norm(q - V(0, -.045, .244), axis=1) > .040) & (MT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]])[0] > .009) & (np.linalg.norm(P - FR[3], axis=1) > .045) & ~((np.linalg.norm(((P - EC) @ ER)[:, :2], axis=1) < .062) & (((P - EC) @ ER)[:, 2] > -.004))
def flow(P, N):
    f = onface(P)[:, None]; o = unit3(P - h(0, -.046, .245)) + V(.03, -.12, -.30); bd = V(.05, -1., -.25) + V(.8, 0, .4) * (noise3(P, 7., 2)[:, None] - .5); return np.where(f, o, bd)
def flen(P, N):
    q = hq(P); dn = np.linalg.norm(P - h(0, -.046, .245), axis=1); fl = np.interp(dn, [.035, .09, .17, .25, .33], [.006, .011, .022, .040, .046]); bd = np.interp(P[:, 1], [.08, .15, .35, .65], [.016, .030, .042, .042]) * np.where(np.isin(bone_of(P), ['fbR', 'fcR', 'bcR']), .45, 1.); return np.where(onface(P), fl, bd)
K.pelt([0, .05, -.35], [.34, 1.09, .38], keep, flow, flen, lambda P, N: .0122 + .18 * flen(P, N), lambda P, N: bone_of(P), lambda P, N: np.full(len(P), 'fur'), lift=lambda P, N: np.where(onface(P), .006, .028), width=.27, sag=.04, n0=150000, m=3, sway=.20)
# ---------------------------------------------------------------- nose, claws
K.pal('nose', ['#24101a', '#3a1a24', '#5a2c34'], rough=.18)
def ellipsoid(c, r, pal, bone, seg=18, n=11):
    a = np.linspace(-np.pi / 2, np.pi / 2, n); d = np.arange(seg + 1) / seg * TAU; v = V(*c) + np.stack([np.outer(np.cos(a), np.sin(d)), np.outer(np.sin(a), np.ones(seg + 1)), np.outer(np.cos(a), np.cos(d))], 2).reshape(-1, 3) * V(*r)
    i, j = [z.ravel() for z in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; q = i * (seg + 1) + j; f = np.concatenate([np.c_[q, q + 1, q + seg + 1], np.c_[q + 1, q + seg + 2, q + seg + 1]]); G._part(v, f, np.repeat(np.linspace(0, 1, n), seg + 1), np.zeros(len(v)), pal, bone, False)
ellipsoid(h(0, -.040, .244), (.026, .019, .019), 'nose', 'head')
K.pal('glint', ['#fff8ee'], glow=.55, rough=.2); ellipsoid(h(-.007, -.029, .260), (.0065, .0042, .003), 'glint', 'head', 8, 5)
K.pal('claw', ['#c89a84', '#f0d8c4'], rough=.5)
for i in range(3):
    a = i - 1.; q = BK[3] + V(.038 * a, -.012, .022 * (a == 0) - .004); G.tube([q + V(0, 0, .010), q + V(.002 * a, -.004, .030), q + V(.003 * a, -.016, .040)], [.0085, .0065, .001], 'claw', 'bcR', n=5, seg=6, mirror=True)
# ================================================================ the eye: wide, wet and dark, warm light low in it
def eye(x, y, shape, **k):
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = .0, -.02, 1.0; r = np.hypot(x - ix, y - iy) / ir
    c = ramp2(['#c8763a', '#6a3020', '#2a100e', '#100708'], .5 + .72 * (y - iy) / ir + .16); c = mix(c, hexc('#160a0a'), smooth(.78, 1.05, r) * .9); e = c * (.30 * smooth(.2, -.8, (y - iy) / ir))[..., None]
    p = smooth(1.08, .90, r / .60); c = mix(c, hexc('#120810'), p * .92); e = e * (1 - p)[..., None]; inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#2a1412'), c.shape), c, inn); e = e * inn[..., None]
    c, e = alive(np.dstack([c, smooth(.012, -.012, d - .030)]), e, x, y, iris=(ix, iy, ir), pupil=(.58, .58), calm=.7, edge=.07, glow=.45)
    for px, py, s_, k_ in ((-.34, .36, .21, 1.), (.34, -.34, .085, .85)):
        w = k_ * smooth(1.12, .80, np.hypot(x - px, y - py) / s_); c[..., :3] = c[..., :3] + (1 - c[..., :3]) * w[..., None]; e = e + (.7 * w)[..., None]
    return c, np.clip(e, 0, 1)
hero_.eye_paint = eye
# ================================================================ the pose: upright, shy, head a little down and to the side
K.pose = dict(spine=[D(1), 0, D(-2)], chest=[D(2), D(3), D(-2)], neck=[D(2), D(4), D(2)], head=[D(6), D(9), D(7)], eaR=[D(-6), 0, D(-6)], eaL=[D(4), 0, D(2)])
PB = lambda n: (n, b.bones[b.names[n]][2]); CH = [PB('hips'), PB('spine'), PB('chest')]
HELD = {1: V(.050, .430, .335), -1: V(-.030, .500, .345)}
for s_ in (1, -1): plant(K, 'f', FR, HELD[s_], s_, CH, unit(V(-s_ * .80, .05, .55)))
plant(K, 'b', BK, V(.180, .036, .165), 1, [PB('hips')], (0, -.12, 1.)); plant(K, 'b', BK, V(-.140, .036, .140), -1, [PB('hips')], (.60, -.10, .80))      # the left foot turns in
def torest(chain, p):
    """Where a point must lie at rest so that the pose brings it to p."""
    t0, M = world(K, chain, V(0, 0, 0)); return M.T @ (V(*p) - t0)
# ================================================================ the garden
def garden():
    DC = V(0, .46, -.11)                                                  # the middle of the back, from where the spines point
    for n_, at, par in (('orb1', (.17, .66, -.22), 'spine'), ('orb2', (-.17, .62, -.20), 'spine'), ('orb3', (0, .45, -.30), 'spine'), ('veil1', (0, 1.375, .075), 'chest')): B(n_, par, at)
    K.pal('thorn', ['#2e2a16', '#4c4c22', '#8c8a44', '#ecd9a0'], rough=.7, glow=(.0, .05))
    K.pal('thorn2', ['#241a10', '#4a3222', '#8a6844', '#f4dcb4'], rough=.7)
    K.pal('stem', ['#3c3a1c', '#545c28', '#6c7c34', '#869a44'], rough=.8, glow=(.0, .06))
    K.pal('heart', ['#ffb23c', '#ffd874', '#fff2c0'], glow=.95)
    # ------------------------------------------------------------ pictures: petals that glow from inside, leaves with a rib
    def petal_tex(base, mid, tip, rim, glow, gs, seed):
        def f(t, x):
            w = nz(t, x, 3., 3.2, seed, 3) - .5; c = ramp2([base, mid, mid, tip], t + .14 * w); v = smooth(.55, .95, np.abs(np.sin((x * (3.4 - 1.2 * t) + seed) * np.pi))) * smooth(.05, .3, t) * smooth(.95, .5, t); c = c * (1 - .10 * v)[..., None]
            ed_ = np.maximum(smooth(.80, .99, t), smooth(.72, .99, np.abs(x)) * smooth(.3, .7, t)); c = mix(c, hexc(rim), ed_ * .75)
            lamp = np.exp(-((t - .38) / (.34 if gs < .6 else .27)) ** 2) * (1 - .6 * x ** 2); e = hexc(glow) * (gs * (lamp + .06) * (1 - .55 * v) * (1 - .7 * ed_))[..., None]
            if gs > .6: e = mix(e, hexc('#ffd878') * (gs * .95), np.clip(lamp * 1.25 - .35, 0, 1) * (1 - .5 * v)); c = c * (1 - .32 * smooth(.55, 1., t) - .15 * smooth(.6, 1., np.abs(x)))[..., None]
            return c, 1. + 0 * t, e
        return f
    COL = dict(wine=('#3e0628', '#8e0c48', '#c01c62', '#ee5e92', '#ff2e5a', .36), rose=('#8a1440', '#cc2e66', '#ee6488', '#ffb4c0', '#ff5a58', .36), apri=('#a83428', '#e05a36', '#f98a4a', '#ffd098', '#ff8424', .40), moon=('#b890a8', '#e8d0d4', '#f8ece0', '#fffdf4', '#ffd690', .42))
    for i, (k_, q) in enumerate(COL.items()):
        G.tex(k_, 96, 160, petal_tex(*q, i + 1), True); G.tex(k_ + 'L', 96, 160, petal_tex(*q[:5], q[5] * 2.6, i + 11), True)      # L: a lantern, closed round its light
    def leaf_tex(cs, seed):
        def f(t, x):
            w = nz(t, x, 4., 3., seed, 3) - .5; c = ramp2(cs, t * .8 + .1 + .5 * w); rib = np.exp(-(x / .07) ** 2) * smooth(.98, .6, t); side = np.exp(-(np.abs(((t * 4.2 - np.abs(x) * 1.6) % 1) - .5) / .09) ** 2) * smooth(.06, .2, np.abs(x)) * smooth(.95, .7, np.abs(x))
            c = mix(c, hexc('#b4cc7a'), rib * .70 + side * .28); c = mix(c, hexc('#8a3a3a'), smooth(.80, 1., np.abs(x)) * .35); return c, 1. + 0 * t, c * .05
        return f
    G.tex('leafa', 96, 160, leaf_tex(['#1c3a22', '#2f5a2c', '#4c7c38', '#78a04a'], 21), True); G.tex('leafb', 96, 160, leaf_tex(['#12343a', '#1c5250', '#2e746a', '#5a9c86'], 22), True)
    def leaf(p, d, n, L, w, bone, pic=None):
        """A rose leaflet: pointed, saw-toothed, folded along its rib."""
        d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(d, n); t = np.linspace(0, 1, 7); W = w * np.interp(t, [0, .16, .40, .62, .82, 1], [.12, .74, 1., .86, .50, .0]) * (1 + .13 * (np.arange(7) % 2) * (t < .9)); x = np.array([-1, -.5, 0, .5, 1.])
        C = V(*p) + d * (t * L)[:, None] - n * (L * .16 * t ** 2)[:, None]; P = C[:, None] + s_[None, None] * (W[:, None] * x[None])[..., None] + n[None, None] * (w * .34 * (np.abs(x) - .4)[None] * np.sin(np.pi * t * .9)[:, None])[..., None]
        G.sheet(pic or ('leafa' if rg.random() < .6 else 'leafb'), P, bone, n)
    def sprig(p, d, n, L, bone):
        """A short stalk with three leaflets."""
        d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(d, n); p = V(*p); q = p + d * L * .7 + n * L * .1
        G.tube([p, lerp(p, q, .5) + n * L * .08, q], [.0060, .0030], 'stem', bone, n=4, seg=4)
        leaf(q, d, n, L, L * .36, bone)
        for sg in (1, -1): leaf(lerp(p, q, .55), d * .5 + s_ * sg, n + d * .2, L * .72, L * .26, bone)
    def thorn(p, n, d, L, r, bone, pal='thorn'):
        n, d = unit(V(*n)), unit(V(*d)); p = V(*p)
        G.tube([p - n * r, p + unit(n + d * .25) * L * .45, p + unit(n + d * .9) * L], [r, r * .62, .0007], pal, bone, n=4, seg=5)
    # ------------------------------------------------------------ one rose
    def rose(c, up, R, kind, col, bone, spin=0., stemto=None):
        c = V(*c); A = align(unit(V(*up)), (0, 0, 1) if abs(unit(V(*up))[2]) < .9 else (0, 1, 0)); ax, up_, az = A[:, 0], A[:, 1], A[:, 2]
        def petal(phi, span, prof, pic, curl=0., tilt=0.):
            m, k = 7, 6; u = np.linspace(0, 1, m); v = np.linspace(-1, 1, k); pr = np.array(prof, float); C = catmull(np.c_[pr, np.zeros(len(pr))], m)
            wid = np.interp(u, [0, .2, .55, .8, .93, 1], [.35, .78, 1., .95, .72, .36])
            rho = np.clip(C[:, 0], .02, None)[:, None] * R * (1 + .07 * v[None] + curl * (u ** 4)[:, None] * (1 - .55 * v[None] ** 2)); zz = C[:, 1][:, None] * R - R * .16 * (u ** 3)[:, None] * (v[None] ** 2) + tilt * R * u[:, None] * v[None]
            ph = phi + v[None] * (span * wid)[:, None]; P = c + up_ * zz[..., None] + (ax * np.cos(ph)[..., None] + az * np.sin(ph)[..., None]) * rho[..., None]
            G.sheet(pic, P, bone)
        def ring(n, span, prof, pic, off, curl=0., jit=.06):
            for i in range(n): petal(spin + off + i / n * TAU + rg.uniform(-.1, .1), span * rg.uniform(.94, 1.08), [(a * (1 + rg.uniform(-jit, jit)), b_) for a, b_ in prof], pic, curl * rg.uniform(.7, 1.3), rg.uniform(-.05, .05))
        if kind == 'bud':
            ring(3, 1.20, [(.14, 0), (.66, .14), (.90, .58), (.84, 1.02), (.54, 1.38), (.20, 1.58)], col + 'L', 0.)
            ring(3, 1.20, [(.14, -.01), (.74, .10), (1.00, .52), (.96, .94), (.74, 1.22), (.58, 1.34)], col + 'L', 1.05, .05)
        elif kind == 'half':
            ellipsoid(c + up_ * R * .45, (R * .30, R * .34, R * .30), 'heart', bone, 8, 6)
            ring(5, .92, [(.14, 0), (.72, .06), (1.04, .40), (1.10, .76), (1.14, .98)], col, 0., .12)
            ring(3, 1.22, [(.12, .06), (.60, .20), (.80, .56), (.70, .92), (.62, 1.08)], col + 'L', .7, .05)
            ring(3, 1.10, [(.08, .12), (.36, .30), (.50, .66), (.38, .94), (.30, 1.02)], col + 'L', 1.75)
        else:
            ring(6, .76, [(.14, 0), (.70, -.02), (1.16, .14), (1.38, .36), (1.52, .46)], col, 0., .08)
            ring(5, .90, [(.12, .04), (.62, .10), (.94, .34), (1.04, .60), (1.14, .74)], col, .5, .08)
            ring(4, 1.02, [(.10, .08), (.48, .20), (.66, .46), (.66, .70), (.70, .82)], col, .2, .03)
            ring(3, 1.20, [(.06, .10), (.30, .24), (.40, .48), (.30, .66), (.26, .72)], col + 'L', 1.1)
            ellipsoid(c + up_ * R * .42, (R * .17, R * .15, R * .17), 'heart', bone, 8, 6)
        for i in range(5):      # green sepals under the flower
            g = spin + i / 5 * TAU + .3; d = ax * np.cos(g) + az * np.sin(g); P_ = [c - up_ * R * .03, c + d * R * .55 - up_ * R * .02, c + d * R * (.92 if kind == 'bud' else 1.05) + up_ * R * (.36 if kind == 'bud' else -.14)]
            G.petal(P_, up_, R * .20, 'stem', bone, 'lance', cup=.2, m=4, q=3)
        ellipsoid(c - up_ * R * .06, (R * .26, R * .22, R * .26), 'stem', bone, 8, 5)
    def stalk(a, b_, bend, r, bone, thorns=3):
        a, b_ = V(*a), V(*b_); C = catmull([a, lerp(a, b_, .34) + V(*bend), lerp(a, b_, .72) + V(*bend) * .7, b_], 12); G.tube(C, [r, r * .62], 'stem', bone, seg=6)
        for i in range(thorns):
            j = 2 + i * 8 // max(1, thorns); T = unit(C[j + 1] - C[j - 1]); o = unit(np.cross(T, rg.normal(0, 1, 3))); thorn(C[j] + o * r * .6, o, -T, .034, .0065, bone, 'thorn2')
        return C
    def onback(d, inset=.012): p, n = K.hit(DC, unit(V(*d)), .9); return p - n * inset, n
    # ------------------------------------------------------------ the roses: a wild hill, high on one side. (centre, size, kind, colour, facing, bone)
    ROSES = [((.335, .640, -.040), .092, 'open', 'wine', (.75, .50, .60), 'orb1'), ((.250, .930, -.200), .112, 'open', 'rose', (.45, .60, .66), 'orb1'), ((-.345, .655, -.050), .088, 'open', 'apri', (-.55, .55, .62), 'orb2'),
             ((.405, .800, -.190), .078, 'half', 'apri', (.80, .55, .25), 'orb1'), ((.085, 1.105, -.245), .082, 'half', 'wine', (.05, .85, .50), 'orb1'), ((-.330, .885, -.150), .082, 'half', 'rose', (-.55, .62, .55), 'orb2'),
             ((.385, .460, -.210), .076, 'half', 'rose', (.95, .30, .10), 'orb3'), ((.110, .690, -.385), .085, 'open', 'apri', (.35, .40, -.85), 'orb3'), ((-.190, .520, -.335), .072, 'half', 'wine', (-.55, .30, -.75), 'orb3'),
             ((.345, 1.085, -.160), .056, 'bud', 'apri', (.45, .88, .10), 'orb1'), ((.180, 1.200, -.210), .048, 'bud', 'moon', (.15, .98, .05), 'orb1'), ((.465, .960, -.150), .046, 'bud', 'wine', (.72, .68, .05), 'orb1'),
             ((-.230, 1.085, -.190), .058, 'bud', 'apri', (-.25, .95, .10), 'orb2'), ((-.450, .775, -.110), .052, 'bud', 'moon', (-.75, .65, .10), 'orb2'), ((-.390, .520, -.140), .044, 'bud', 'wine', (-.92, .38, .10), 'orb2'),
             ((.270, .280, -.305), .046, 'bud', 'moon', (.75, .15, -.60), 'orb3'), ((.020, .895, -.345), .064, 'bud', 'rose', (.05, .80, -.55), 'orb3'), ((.335, .640, -.320), .056, 'bud', 'wine', (.70, .45, -.50), 'orb3'), ((-.300, .710, -.290), .052, 'bud', 'apri', (-.65, .55, -.50), 'orb2')]
    for i, (c, R, kind, col, up, bone) in enumerate(ROSES):
        c, up = V(*c), unit(V(*up)); root, n = onback(c - DC); base = c - up * R * .12
        stalk(root, base, (n + V(0, .3, 0) - up * .2) * .05, .016 if R > .07 else .012, bone, 3); rose(c, up, R, kind, col, bone, i * 1.9)
        side = unit(np.cross(up, V(.2, .1, 1)))
        for k_, sg in enumerate((1, -1)): sprig(lerp(root, base, .55 + .2 * k_), side * sg - up * .1 + n * .2, up + V(0, 0, .5), .085 if R > .07 else .065, bone)
    # ------------------------------------------------------------ leaves over the upper back, spines everywhere lower down
    GA = np.pi * (3 - 5 ** .5)
    def sphere(n):
        for i in range(n): y = 1 - 2 * (i + .5) / n; r = (1 - y * y) ** .5; yield V(np.cos(i * GA) * r, y, np.sin(i * GA) * r)
    def clear(p): return (np.linalg.norm(p - HC) > .235) and (p[1] > .12) and (np.linalg.norm((p - V(0, .52, .04)) / V(.30, .17, .13)) > 1. or p[2] < -.06)
    for d in sphere(250):
        if d[2] > .25 or d[1] < -.15: continue
        p, n = onback(d)
        if not clear(p) or p[1] < .40: continue
        t = unit(V(n[0] * .5, -.6, n[2] * .5) + rg.normal(0, .35, 3)); sprig(p + n * .015, t + n * .35, n + V(0, .5, 0), rg.uniform(.075, .105) * (1.1 if p[1] > .55 else .9), 'orb1' if p[0] > .08 and p[1] > .55 else 'orb2' if p[0] < -.08 and p[1] > .5 else 'spine' if p[1] > .36 else 'hips')
    for d in sphere(1100):
        if d[2] > .40: continue
        p, n = onback(d)
        front = -.035 + .03 * np.sin(p[1] * 37) + .05 * smooth(.5, .25, p[1])
        if not clear(p) or p[2] > front or np.linalg.norm(p - DC) < .12: continue
        low = smooth(.62, .28, p[1]); back = unit(V(0, -.5, -1.)); L = (.075 + .065 * low) * rg.uniform(.75, 1.25)
        thorn(p, n + rg.normal(0, .16, 3), back * .55 + V(0, .5 * (1 - low), 0), L, .0115, 'spine' if p[1] > .36 else 'hips', 'thorn' if rg.random() < .6 else 'thorn2')
    for c_, bn in (((.22, .83, -.21), 'orb1'), ((.17, 1.01, -.23), 'orb1'), ((.33, .90, -.17), 'orb1'), ((.02, .98, -.27), 'orb1'), ((-.21, .80, -.20), 'orb2'), ((-.20, .98, -.20), 'orb2'), ((-.33, .77, -.13), 'orb2'), ((-.40, .66, -.10), 'orb2'), ((-.37, .95, -.13), 'orb2'), ((.34, .55, -.17), 'orb3')):
        c_ = V(*c_); root, n = onback(c_ - DC); stalk(root, c_, (0, .02, -.02), .010, bn, 2)
        for i in range(5):
            g = i * 1.3 + rg.uniform(0, .6); d = V(np.cos(g), np.sin(g), rg.uniform(-.2, .2)); leaf(c_ + d * .012, d, (rg.uniform(-.25, .25), .25, 1), rg.uniform(.080, .110), rg.uniform(.030, .040), bn)
    # ------------------------------------------------------------ spines on his head: from a clean hairline back over crown and nape
    for d in sphere(760):
        if d[2] > .62 or d[1] < -.25: continue
        p, n = K.hit(HC, d, .5); q = p - HC
        hair = q[1] > .118 + .55 * max(q[2] - .02, 0) - .03 * np.exp(-(q[0] / .05) ** 2) or q[2] < -.075
        if not hair or p[1] < .66 or np.linalg.norm(p - EC * V(np.sign(p[0]), 1, 1)) < .085: continue
        thorn(p - n * .008, n * .55 + V(n[0] * .2, .1, -.55) + rg.normal(0, .08, 3), V(n[0] * .3, .15, -1.), rg.uniform(.075, .120), .0095, 'head', 'thorn' if rg.random() < .55 else 'thorn2')
    # ------------------------------------------------------------ two long stems bend over him from both sides and meet as a little arch
    TOP = V(0, 1.395, .075)
    for sg, pts, bn in ((1, [(.175, .66, -.14), (.365, .90, -.10), (.300, 1.15, -.05), (.265, 1.32, .02), (.120, 1.385, .06), (.0, 1.395, .075)], 'chest'), (-1, [(-.165, .66, -.14), (-.265, .88, -.13), (-.355, 1.08, -.06), (-.250, 1.22, .00), (-.185, 1.36, .04), (.0, 1.395, .075)], 'chest')):
        C = catmull([V(*p) for p in pts], 28); G.tube(C, [.024, .014, .0075], 'stem', bn, seg=6)
        for i, j in enumerate(range(5, 27, 3)):
            T = unit(C[j + 1] - C[j - 1]); o = unit(np.cross(T, V(0, 0, 1))) * (1 if i % 2 else -1); o = o if o[1] > -.6 else -o
            sprig(C[j], o + T * .5 + V(0, 0, rg.uniform(-.4, .2)), V(0, .3, 1), rg.uniform(.062, .090), bn); thorn(C[j + 1], -o, -T, .030, .0058, bn, 'thorn2')
    rose((.305, 1.215, .000), (.75, .60, .30), .042, 'bud', 'rose', 'chest', 1.); rose((-.235, 1.300, .035), (-.6, .75, .3), .036, 'bud', 'moon', 'chest', 2.)
    for sg in (1, -1): leaf(TOP, (sg, .35, .1), (0, .4, 1), .080, .028, 'chest')
    G.tube([TOP, TOP + V(.012, -.050, .022), V(.004, 1.298, .112)], [.0052, .0042], 'stem', 'veil1', n=6, seg=5)
    rose((.004, 1.292, .114), (0, -1, .06), .052, 'bud', 'apri', 'veil1', .4)
    ellipsoid((.004, 1.200, .119), (.014, .018, .014), 'heart', 'veil1', 8, 6)
    # ------------------------------------------------------------ the one perfect rose he holds out
    TOR = lambda p: torest(CH + [PB('faR'), PB('fbR'), PB('fcR')], p)
    g0, g1 = V(.046, .400, .352), V(-.030, .510, .360); top = V(-.085, .625, .395); up = unit(V(-.14, .80, .58))
    C = catmull([g0 - V(-.012, .045, 0), g0, g1, top - up * .012], 16); G.tube(np.array([TOR(p) for p in C]), [.0095, .0105], 'stem', 'fcR', seg=7)
    r0, r1 = TOR(top), TOR(top + up)
    rose(r0, r1 - r0, .068, 'half', 'wine', 'fcR', 2.4)
    for p_, d_ in ((lerp(g1, top, .35), (-1, .15, .2)), (lerp(g0, g1, .45), (.9, -.5, .3))):
        a_ = TOR(p_); leaf(a_, TOR(p_ + unit(V(*d_)) * 1.) - a_, TOR(p_ + V(0, .2, 1.)) - a_, .070, .026, 'fcR', 'leafa')
if not GREY: garden()
from wonder import wonder
wonder(K, trace='none', power=tuple(V(0, .80, -.25)), reach=.35)
_fin = K.finish
def finish(*a, **k): k.update(res=.0056, tris=22000); return _fin(*a, **k)      # a small creature: the coarse draft grid would lose the face
K.finish = finish
if G.sh or G.t: G.install()
K.save(res=.0056, tris=22000, head_tex=2.6)
import json; J_ = json.load(open(sys.argv[1] + '.json')); J_.update(lid='#b8855c'); json.dump(J_, open(sys.argv[1] + '.json', 'w'))
