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
ROSE = (1.0, .66); SCALP = '#74583a'; LIGHT = None; LEVEL = .0048      # rose in the quill tips (how much, from where along the quill), colour of the scalp under them, light painted on the skin
K = Lit('fairy_11'); G = Glow(K); b = K.b; B = b.bone; h = K.h; c_, e_ = K._c, K._e; rg = np.random.default_rng(11)
# ================================================================ the body: a round pear standing on two short legs, the back a dome
H = K.H = 1.0; K.S, K.L = .55, .24; K.alive = .05; K.shade = (.80, .66, .66); HC = K.hc = V(0, .790, .105); K.nk = [V(0, .60, .015), V(0, .69, .055)]; K.nb = K.nk[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .26, -.04]); B('spine', 'hips', [0, .40, -.06]); B('chest', 'spine', [0, .52, -.02]); B('neck', 'chest', K.nk[0]); B('head', 'neck', h(0, -.13, -.07)); B('jaw', 'head', h(0, -.10, .03))
b.ell('hips', [0, .300, -.030], [.232, .200, .212], .10); b.ell('hips', [0, .305, .050], [.205, .180, .172], .07); b.ell('spine', [0, .445, -.105], [.300, .272, .215], .11); b.ell('chest', [0, .530, .000], [.162, .140, .150], .09); b.cap('neck', [0, .56, .00], h(0, -.07, -.04), .140, .150, .09)
BK = [V(.125, .245, -.010), V(.172, .175, .085), V(.160, .072, .022), V(.164, .036, .150)]; FR = [V(.140, .575, .040), V(.250, .440, .125), V(.200, .420, .285), V(.120, .450, .365)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('baR', [.150, .215, .030], [.100, .105, .115], .050); b.cap('bbR', BK[1], BK[2], .070, .052, .030); b.cap('bcR', BK[2], BK[3] + V(0, .004, -.055), .050, .043, .022)
for i, (dx, dz, r) in enumerate(((-.038, -.006, .0215), (.000, .022, .025), (.038, -.002, .0215))): b.cap('bcR', BK[3] + V(dx * .5, -.002, -.060), BK[3] + V(dx, -.010, dz), r * 1.10, r, .006)
b.cap('faR', FR[0], FR[1], .072, .060, .030); b.cap('fbR', FR[1], FR[2], .058, .048, .014); ax_ = unit(FR[3] - FR[2]); b.ell('fcR', lerp(FR[2], FR[3], .40), [.052, .050, .048], .014, align(ax_)); b.ell('faR', FR[0] + V(-.012, .012, 0), [.070, .066, .070], .040)
PAW = lerp(FR[2], FR[3], .62)
for i in range(3): q = PAW + V(.002 * (i - 1), (i - 1) * .030, 0); b.cap('fcR', q, q + ax_ * .022, .0195, .0170, .006)
# ================================================================ the head: round, broad cheeks, a short soft snout
K.nz = .24; e_('head', (0, .022, -.028), (.202, .188, .178), .06); e_('head', (0, .052, .052), (.134, .098, .096), .08); e_('head', (.106, -.068, .035), (.112, .092, .108), .07)
c_('head', (0, -.044, .080), (0, -.054, .198), .078, .041, .055); c_('head', (0, -.054, .198), (0, -.050, .290), .041, .022, .028); e_('head', (0, -.045, .298), (.023, .021, .022), .016); e_('jaw', (0, -.118, .080), (.078, .042, .092), .045)
ep, eu, ev, ed = K.seat_eye((.099, -.004, .135), (.42, .03, .91), 3, .057, [(-.98, -.04), (-.76, .52), (-.14, .86), (.54, .80), (.98, .34), (.96, -.26), (.52, -.72), (-.16, -.84), (-.76, -.56)], ball=(.066, .064, .052), sink=.0545, socket=(.067, .063, .028), so=.026)
K.eyelid((0, 1, 2, 3, 4), .23, .0062, .0, .016); K.eyelid((5, 6, 7, 8), -.14, .0060, .0, .010)
MO = K.drop(b.arrays(), [h(*p) for p in catmull([V(0, -.077, .266), V(.011, -.077, .256), V(.022, -.076, .236), V(.031, -.074, .216)], 14)], unit(V(.30, -.55, .80)))
MT = cKDTree(catmull(MO, 90))
K.pair('ea', 'head', h(.130, .140, -.040)); EC = h(.158, .183, -.035); ER = rot(-6, 24, -30); b.cap('eaR', h(.112, .120, -.045), h(.145, .165, -.040), .046, .040, .03); b.ell('eaR', EC, V(.052, .055, .024), .020, ER); b.ell('eaR', EC + ER @ V(0, .004, .026), V(.034, .037, .017), .010, ER, -1)
K.claws = []; K.nos = []; K.tail = [V(0, .3, -.3), V(0, .3, -.4)]; K.nline = catmull([V(0, .52, 0), *K.nk, h(0, 0, -.03)], 60); K.bline = catmull([K.nk[0], V(0, .42, -.1), V(0, .3, -.2)], 60); K.freeze()
# ================================================================ colour
EDX = K.dec[0]
def eyed(P): d = P - K.ep; return np.hypot(d @ EDX['u'], (d @ EDX['v']) * 1.10) / EDX['z'] + 9. * (np.abs(d @ K.ed) > .10)
_A = b.arrays(); _m = np.isin(_A[:, 1], [b.names[q] for q in ('faR', 'fbR', 'fcR')]) & (_A[:, 21] > 0); ARMS, BODY = _A[_m], _A[~_m]
def q_spine(P):
    """Below zero where the head wears spines: everything outside the face, its frame running from the brow behind the cheeks."""
    q = P - HC; face = np.sqrt((q[:, 0] / .168) ** 2 + ((q[:, 1] + .040) / .148) ** 2) - 1.
    face = np.where((q[:, 2] > -.015), face, .5); out = np.maximum(face * -.15, 0) + np.minimum(-face * .15, 0)
    return np.where((np.linalg.norm(q, axis=1) < .275) & ((q[:, 1] > .0) | (q[:, 2] < -.075)), out, 1.)
def level_mouth(P, z):
    """Distance to a short straight mouth that lies level in the hero picture, whatever the tilt of the head."""
    PB_ = lambda n: (n, b.bones[b.names[n]][2]); t, M = world(K, [PB_(n) for n in ('hips', 'spine', 'chest', 'neck', 'head')], V(0, 0, 0)); d = (P - MO[0]) @ M.T; a = D(28)
    u = d[:, 0] * np.cos(a) - d[:, 2] * np.sin(a); return np.where(z > .17, np.hypot(d[:, 1], np.maximum(np.abs(u) - .021, 0)), 1.)
def coat(A, N, q, P):
    n = len(A); w = noise3(P, 6., 3) - .5; f1 = noise3(P * V(1, .5, 1), 30., 2) - .5; y = A[:, 1]
    if GREY:
        c = np.tile(hexc('#9a9a9c'), (n, 1)); c = mix(c, hexc('#4a4a4e'), np.exp(-(MT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]])[0] / .0046) ** 2) * .9); return c * (1 + .10 * f1)[:, None], np.zeros((n, 3))
    haz = ramp(['#3e2a20', '#5a4030', '#7c5c42', '#9c7c5a', '#b69874'], (y - .02) / .80 + .14 * w + .10 * N[:, 1]); c = haz.copy()
    arm = smooth(.007, -.007, field(ARMS, A) - field(BODY, A))
    bel = smooth(1.12, .72, np.linalg.norm((A - V(0, .36, .20)) / V(.19, .25, .17), axis=1) + .5 * w) * (1 - arm); c = mix(c, ramp(['#d8ac80', '#f0d2a8', '#fbe6c6'], (y - .16) / .40 + .2 * w), bel)
    bk = np.maximum(smooth(.01, -.07, A[:, 2] - .09 * smooth(.12, .24, A[:, 0])), smooth(.02, -.03, q_spine(P))) * smooth(.09, .15, y); c = mix(c, ramp(['#2e2016', '#3e2c1e', '#4c3a24'], (y - .2) / .6 + .2 * w), bk * .92)
    paw = np.maximum(arm * smooth(.10, .045, np.linalg.norm(A - FR[3], axis=1)), smooth(.085, .035, y)); c = mix(c, ramp(['#8a4e40', '#b87460', '#d8988a'], .5 + .4 * N[:, 1] + .6 * w), paw)
    # the face
    x, yy, z = q[:, 0], q[:, 1], q[:, 2]; ax = np.abs(x); hd = smooth(.30, .255, np.linalg.norm(q * V(1, 1, .78), axis=1)) * smooth(-.085, -.035, z) * smooth(-.22, -.15, yy)
    hc = ramp(['#80603f', '#96744f', '#ac8a64'], .5 + .4 * w + .4 * N[:, 1])
    # the cream mask: over muzzle, round the eyes and down the cheeks; a hazel point comes down the middle of the brow
    top = .012 + .040 * np.exp(-((ax - .098) / .055) ** 2) - .030 * np.exp(-(ax / .034) ** 2)
    mask = smooth(.020, -.022, yy - top + .03 * w) * smooth(.170, .125, ax + .25 * np.clip(yy, 0, 1)) * smooth(.045, .115, z)
    cream = ramp(['#e8c198', '#f8dfba', '#fff0d6'], .5 + .45 * N[:, 1] + .8 * w)
    fc = mix(hc, cream, mask)
    near = eyed(np.c_[np.abs(P[:, 0]), P[:, 1:]]); ring = np.exp(-((near - 1.22) / .24) ** 2); fc = mix(fc, hexc('#7e5a3c'), ring * .60 * smooth(.050, -.020, yy)); fc = mix(fc, hexc('#c8a47a'), np.exp(-((ax / .085) ** 2 + ((yy - .040) / .055) ** 2)) * smooth(.06, .11, z) * .75)
    ns = smooth(1.15, .90, np.linalg.norm((np.c_[ax, yy, z] - V(0, -.034, .318)) / V(.035, .030, .030), axis=1)); fc = mix(fc, hexc('#3a1c22'), ns)
    mt = MT.query(np.c_[np.abs(P[:, 0]), P[:, 1] + .007 * smooth(.010, .032, P[:, 0]) + LEVEL * smooth(.008, .030, np.abs(P[:, 0])), P[:, 2]])[0]
    if LEVEL: mt = level_mouth(P, z)
    fc = mix(fc, hexc('#4a2420'), np.exp(-(mt / .0056) ** 2)); fc = mix(fc, hexc('#8a4a3c'), np.exp(-(x / .0034) ** 2) * smooth(-.080, -.070, yy) * smooth(-.042, -.052, yy) * (z > .25) * .85)
    fc = fc * (1 + .07 * f1)[:, None]
    c = mix(c, fc, hd)
    ear = smooth(.110, .082, np.linalg.norm(A - EC, axis=1)) * (yy > .11); c = mix(c, ramp(['#7a4628', '#a86a3a', '#d8a070'], (yy - .12) / .12), ear); inn = ear * smooth(.052, .034, np.linalg.norm((A - EC) @ ER * V(1, .9, 0), axis=1)) * (N[:, 2] > 0); c = mix(c, hexc('#e89a8a'), inn * .85)
    sc = smooth(.000, -.012, q_spine(P)) * smooth(.30, .26, np.linalg.norm(q, axis=1)) * (1 - ear); c = mix(c, hexc(SCALP) * (1 + .5 * w)[:, None], sc)
    # soft tufts, painted along the growth: outwards from the nose on the face, downwards on the body; more light than dark, never a line
    d_ = q - V(0, -.036, .318); r_ = np.linalg.norm(d_, axis=1) + 1e-6; u_ = d_ / r_[:, None]
    face_ = .6 * noise3(np.c_[u_[:, 0] * 26, u_[:, 1] * 26, r_ * 30], 1., 2) + .4 * noise3(np.c_[u_[:, 0] * 46, u_[:, 1] * 46, r_ * 55], 1., 2)
    body_ = .6 * noise3(P * V(1, .24, 1), 58., 2) + .4 * noise3(P * V(1, .30, 1) + 5., 105., 2)
    st_ = np.where(hd > .5, face_, body_) - .5; calm = 1. - .65 * np.maximum(bel, mask * hd) ; k_ = np.clip(st_ * 1.5 + .012, -.09, .12) * calm * (1 - paw)
    c = c * (1 + k_)[:, None]
    e = c * (.05 * hd * mask)[:, None]
    if LIGHT:
        c, lit = LIGHT(c, P); e = e + c * lit[:, None]
    return c, e
K.coatfn = coat; K.furtip = .05
def paint(A, N, q, P): c, e = K.coatfn(A, N, q, P); return np.ones(len(A)), c, e.max(1) / np.maximum(c.max(1), .05)
K.coat('#935c34', '#b47c48', '#f0d2a8', 'fur', .030, .03, tone=.05, gap=.10, rough=.92, nose=None, mouthc='#7a3a34', marks=[paint]); K.furpal('fur')
# ---------------------------------------------------------------- nose, claws
K.pal('nose', ['#1c0c14', '#321620', '#54282f'], rough=.10)
def ellipsoid(c, r, pal, bone, seg=18, n=11):
    a = np.linspace(-np.pi / 2, np.pi / 2, n); d = np.arange(seg + 1) / seg * TAU; v = V(*c) + np.stack([np.outer(np.cos(a), np.sin(d)), np.outer(np.sin(a), np.ones(seg + 1)), np.outer(np.cos(a), np.cos(d))], 2).reshape(-1, 3) * V(*r)
    i, j = [z.ravel() for z in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; q = i * (seg + 1) + j; f = np.concatenate([np.c_[q, q + 1, q + seg + 1], np.c_[q + 1, q + seg + 2, q + seg + 1]]); G._part(v, f, np.repeat(np.linspace(0, 1, n), seg + 1), np.zeros(len(v)), pal, bone, False)
ellipsoid(h(0, -.034, .315), (.030, .026, .025), 'nose', 'head', 14, 9)
K.pal('glint', ['#fff8ee'], glow=.55, rough=.2); ellipsoid(h(-.010, -.017, .336), (.0095, .0058, .004), 'glint', 'head', 8, 5)
K.pal('claw', ['#c89a84', '#f0d8c4'], rough=.5)
for i in range(3):
    a = i - 1.; q = BK[3] + V(.038 * a, -.012, .022 * (a == 0) - .004); G.tube([q + V(0, 0, .010), q + V(.002 * a, -.004, .030), q + V(.003 * a, -.016, .040)], [.0085, .0065, .001], 'claw', 'bcR', n=5, seg=6, mirror=True)
for i in range(3):
    q = PAW + V(.002 * (i - 1), (i - 1) * .030, 0) + ax_ * .032; G.tube([q, q + ax_ * .014 + V(0, -.002, 0), q + ax_ * .024 + V(0, -.008, 0)], [.0068, .0050, .0008], 'claw', 'fcR', n=4, seg=5, mirror=True)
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
def lid_ring():
    """A thin, smooth, closed lid along the outline of the drawn eye: it hides the saw-tooth where the simplified skin meets the ball."""
    q = K.dec[0]; sh = np.array(K.eshape, float); P = catmull(np.c_[np.vstack([sh[-2:], sh, sh[:3]]), np.zeros(len(sh) + 5)], 24 * (len(sh) + 5))[:, :2]
    i0 = int(np.argmin(np.linalg.norm(P[:len(P) // 2] - sh[0], axis=1))); i1 = len(P) // 2 + int(np.argmin(np.linalg.norm(P[len(P) // 2:] - sh[0], axis=1))); P = P[i0:i1 + 1]; P = P[np.linspace(0, len(P) - 1, 41).astype(int)]; P[-1] = P[0]
    o = K.ep + (q['u'] * P[:, :1] * 1.01 + q['v'] * P[:, 1:] * 1.01) * q['z']; o = K.drop(b.arrays(), o, K.ed) + K.ed * .0022
    for _ in range(3): o[1:-1] = o[1:-1] * .5 + (o[:-2] + o[2:]) * .25
    K.pal('rim', ['#6a4430'], rough=.8); G.tube(o, (.0040 + .0016 * smooth(-.2, .7, P[:, 1])) * K.H, 'rim', 'head', n=len(o), seg=5, mirror=True, closed=True)
lid_ring()
# ================================================================ the pose: upright, shy, head a little down and to the side
K.pose = dict(hips=[D(-9), 0, D(3)], spine=[D(-5), 0, D(-3)], chest=[D(1), D(3), D(-2)], neck=[D(11), D(3), D(5)], head=[D(12), D(19), D(13)], eaR=[D(-10), 0, D(-12)], eaL=[D(-4), 0, D(8)])
PB = lambda n: (n, b.bones[b.names[n]][2]); CH = [PB('hips'), PB('spine'), PB('chest')]
OUT = V(-.046, -.050, .004); HELD = {1: V(.050, .425, .335) + OUT, -1: V(-.075, .485, .325) + OUT}
for s_ in (1, -1): plant(K, 'f', FR, HELD[s_], s_, CH, unit(V(-s_ * .70, .05, .70)))
plant(K, 'b', BK, V(.150, .036, .120), 1, [PB('hips')], (-.15, -.12, 1.)); plant(K, 'b', BK, V(-.105, .036, .185), -1, [PB('hips')], (.85, -.14, .55))      # weight on the right foot, the left one turns in
def torest(chain, p):
    """Where a point must lie at rest so that the pose brings it to p."""
    t0, M = world(K, chain, V(0, 0, 0)); return M.T @ (V(*p) - t0)
# ================================================================ the garden
def garden():
    DC = V(0, .46, -.11)                                                  # the middle of the back, from where the spines point
    for n_, at, par in (('veil1', (.005, 1.325, .070), 'chest'),): B(n_, par, at)
    K.pal('thorn', ['#2e2a16', '#4c4c22', '#8c8a44', '#ecd9a0'], rough=.7, glow=(.0, .05))
    K.pal('thorn2', ['#241a10', '#4a3222', '#8a6844', '#f4dcb4'], rough=.7)
    K.pal('stem', ['#3c3a1c', '#545c28', '#6c7c34', '#869a44'], rough=.8, glow=(.0, .06))
    K.pal('heart', ['#ff7a28', '#ff9a30', '#ffbc50'], glow=1.)
    # ------------------------------------------------------------ pictures: dark petals outside, a warm bright core inside; leaves with a rib
    NIGHT = hexc('#17414e')
    def petal_tex(base, mid, tip, rim, warm, kind, seed, night):
        def f(t, x):
            w = nz(t, x, 3., 3.2, seed, 3) - .5; v = smooth(.55, .95, np.abs(np.sin((x * (3.4 - 1.2 * t) + seed) * np.pi))) * smooth(.05, .3, t) * smooth(.95, .5, t)
            ed_ = np.maximum(smooth(.84, .99, t), smooth(.76, .99, np.abs(x)) * smooth(.3, .7, t))
            if kind == 'out':      # two steps darker, only the rim catches the light
                c = ramp2([base, mid, mid, rim], t * .8 + .14 + .2 * w) * .92; c = c * (1 - .12 * v)[..., None]; c = mix(c, hexc(base) * .6, ed_ * .75); e = c * .05
            else:
                lamp = np.exp(-((t - .36) / .44) ** 2) * (1 - .45 * x ** 2); c = ramp2([tip, rim, tip, mid, base], t * .95 + .12 * w); c = mix(c, hexc(warm), np.clip(lamp * 1.2 - .25, 0, 1)); c = c * (1 - .09 * v - .28 * smooth(.62, 1., np.abs(x)) * smooth(.2, .6, t))[..., None]
                e = hexc(warm) * (1.0 * np.clip(lamp * 1.2 - .05, 0, 1) * (1 - .3 * v))[..., None] + c * .28
            if night: c = mix(c, NIGHT, .42 if kind == 'out' else .18); e = e * (.55 if kind == 'out' else .85)
            return c, 1. + 0 * t, e
        return f
    COL = dict(wine=('#62083c', '#a8105a', '#d8326e', '#ff8cb0', '#ffb45e'), rose=('#6e0c34', '#a81e50', '#f86a90', '#ffc0c6', '#ffd27a'), apri=('#8a2418', '#b8421e', '#ff9448', '#ffd294', '#ffe27a'), moon=('#8c6a90', '#b89cb4', '#fbeede', '#fffdf4', '#ffe7a0'))
    LIT = dict(wine=('#70083c', '#b81458', '#f8486c', '#ff8088', '#ff7c28'), rose=('#8a1040', '#cc285a', '#ff6478', '#ff9890', '#ff8c30'), apri=('#a02412', '#d8421a', '#ff7c2c', '#ffa04c', '#ff9418'), moon=('#a83458', '#dc5468', '#ff8668', '#ffac88', '#ff9830'))
    for i, (k_, q) in enumerate(COL.items()):
        for night, sfx in ((False, ''), (True, 'N')):
            G.tex(k_ + sfx, 96, 160, petal_tex(*q, 'out', i + 1, night), True); G.tex(k_ + 'L' + sfx, 96, 160, petal_tex(*LIT[k_], 'lit', i + 11, night), True)
    def leaf_tex(cs, seed, vein='#b4cc7a', edge='#8a3a3a'):
        def f(t, x):
            w = nz(t, x, 4., 3., seed, 3) - .5; c = ramp2(cs, t * .8 + .1 + .5 * w); rib = np.exp(-(x / .07) ** 2) * smooth(.98, .6, t); side = np.exp(-(np.abs(((t * 4.2 - np.abs(x) * 1.6) % 1) - .5) / .09) ** 2) * smooth(.06, .2, np.abs(x)) * smooth(.95, .7, np.abs(x))
            c = mix(c, hexc(vein), rib * .70 + side * .28); c = mix(c, hexc(edge), smooth(.80, 1., np.abs(x)) * .35); return c, 1. + 0 * t, c * .05
        return f
    G.tex('leafa', 96, 160, leaf_tex(['#1c3a22', '#2f5a2c', '#4c7c38', '#78a04a'], 21), True); G.tex('leafb', 96, 160, leaf_tex(['#12343a', '#1c5250', '#2e746a', '#5a9c86'], 22), True)
    G.tex('leafn', 96, 160, leaf_tex(['#07161e', '#0d2a34', '#164450', '#23606a'], 23, '#4a8a8c', '#203050'), True)
    def leaf(p, d, n, L, w, bone, pic=None):
        """A rose leaflet: pointed, saw-toothed, folded along its rib."""
        d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(d, n); t = np.linspace(0, 1, 7); W = w * np.interp(t, [0, .16, .40, .62, .82, 1], [.12, .74, 1., .86, .50, .0]) * (1 + .13 * (np.arange(7) % 2) * (t < .9)); x = np.array([-1, 0, 1.])
        C = V(*p) + d * (t * L)[:, None] - n * (L * .16 * t ** 2)[:, None]; P = C[:, None] + s_[None, None] * (W[:, None] * x[None])[..., None] + n[None, None] * (w * .34 * (np.abs(x) - .4)[None] * np.sin(np.pi * t * .9)[:, None])[..., None]
        G.sheet(pic or ('leafn' if p[1] < .46 + .14 * rg.random() else 'leafa' if rg.random() < .6 else 'leafb'), P, bone, n)
    def sprig(p, d, n, L, bone):
        """A short stalk with three leaflets."""
        d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(d, n); p = V(*p); q = p + d * L * .7 + n * L * .1
        G.tube([p, lerp(p, q, .5) + n * L * .08, q], [.0060, .0030], 'stem', bone, n=3, seg=3)
        leaf(q, d, n, L, L * .36, bone)
        for sg in (1, -1): leaf(lerp(p, q, .55), d * .5 + s_ * sg, n + d * .2, L * .72, L * .26, bone)
    def thorn(p, n, d, L, r, bone, pal='thorn'):
        n, d = unit(V(*n)), unit(V(*d)); p = V(*p)
        G.tube([p - n * r, p + unit(n + d * .25) * L * .45, p + unit(n + d * .9) * L], [r, r * .62, .0007], pal, bone, n=3, seg=4)
    def mark(): return len(G.sh), len(K.parts)
    def stay(mk, bone):
        """The pose turns the chest a little further than the spine: what now rides on the chest is set back by that, so the picture stays as it was."""
        if bone != 'chest': return
        t0, M0 = world(K, CH[:2], V(0, 0, 0)); t1, M1 = world(K, CH, V(0, 0, 0)); A_ = M1.T @ M0; d_ = M1.T @ (t0 - t1)
        for k in range(mk[0], len(G.sh)): n_, v, nn, uv, f, w = G.sh[k]; G.sh[k] = (n_, v @ A_.T + d_, nn @ A_.T, uv, f, w)
        for k in range(mk[1], len(K.parts)):
            q, mat, bn, mir = K.parts[k]; assert not mir; K.parts[k] = ((q[0] @ A_.T + d_, *q[1:]), mat, bn, mir)
    # ------------------------------------------------------------ one rose
    def rose(c, up, R, kind, col, bone, spin=0., stemto=None):
        c = V(*c); N_ = 'N' if c[1] < .56 else ''; A = align(unit(V(*up)), (0, 0, 1) if abs(unit(V(*up))[2]) < .9 else (0, 1, 0)); ax, up_, az = A[:, 0], A[:, 1], A[:, 2]
        def petal(phi, span, prof, pic, curl=0., tilt=0.):
            m, k = 6, 6; u = np.linspace(0, 1, m); v = np.linspace(-1, 1, k); pr = np.array(prof, float); C = catmull(np.c_[pr, np.zeros(len(pr))], m)
            wid = np.interp(u, [0, .2, .55, .8, .93, 1], [.35, .78, 1., .95, .72, .36])
            rho = np.clip(C[:, 0], .02, None)[:, None] * R * (1 + .07 * v[None] + curl * (u ** 4)[:, None] * (1 - .55 * v[None] ** 2)); zz = C[:, 1][:, None] * R - R * .16 * (u ** 3)[:, None] * (v[None] ** 2) + tilt * R * u[:, None] * v[None]
            ph = phi + v[None] * (span * wid)[:, None]; P = c + up_ * zz[..., None] + (ax * np.cos(ph)[..., None] + az * np.sin(ph)[..., None]) * rho[..., None]
            G.sheet(pic + N_, P, bone)
        def ring(n, span, prof, pic, off, curl=0., jit=.06):
            for i in range(n): petal(spin + off + i / n * TAU + rg.uniform(-.1, .1), span * rg.uniform(.94, 1.08), [(a * (1 + rg.uniform(-jit, jit)), b_) for a, b_ in prof], pic, curl * rg.uniform(.7, 1.3), rg.uniform(-.05, .05))
        if kind == 'bud':
            ring(3, 1.20, [(.14, 0), (.66, .14), (.90, .58), (.84, 1.02), (.54, 1.38), (.20, 1.58)], col + 'L', 0.)
            ring(3, 1.20, [(.14, -.01), (.74, .10), (1.00, .52), (.96, .94), (.74, 1.22), (.58, 1.34)], col + 'L', 1.05, .05)
        elif kind == 'half':
            ellipsoid(c + up_ * R * .45, (R * .30, R * .34, R * .30), 'heart', bone, 7, 5)
            ring(5, .92, [(.14, 0), (.72, .06), (1.04, .40), (1.10, .76), (1.14, .98)], col, 0., .12)
            ring(3, 1.22, [(.12, .06), (.60, .20), (.80, .56), (.70, .92), (.62, 1.08)], col + 'L', .7, .05)
            ring(3, 1.10, [(.08, .12), (.36, .30), (.50, .66), (.38, .94), (.30, 1.02)], col + 'L', 1.75)
        else:
            ring(6, .76, [(.14, 0), (.70, -.02), (1.16, .14), (1.38, .36), (1.52, .46)], col, 0., .08)
            ring(5, .90, [(.12, .04), (.62, .10), (.94, .34), (1.04, .60), (1.14, .74)], col, .5, .08)
            ring(4, 1.02, [(.10, .08), (.48, .20), (.66, .46), (.66, .70), (.70, .82)], col + 'L', .2, .03)
            ring(3, 1.20, [(.06, .10), (.30, .24), (.40, .48), (.30, .66), (.26, .72)], col + 'L', 1.1)
            ellipsoid(c + up_ * R * .42, (R * .17, R * .15, R * .17), 'heart', bone, 7, 5)
        for i in range(5):      # green sepals under the flower
            g = spin + i / 5 * TAU + .3; d = ax * np.cos(g) + az * np.sin(g); P_ = [c - up_ * R * .03, c + d * R * .55 - up_ * R * .02, c + d * R * (.92 if kind == 'bud' else 1.05) + up_ * R * (.36 if kind == 'bud' else -.14)]
            G.petal(P_, up_, R * .20, 'stem', bone, 'lance', cup=.2, m=3, q=3)
        ellipsoid(c - up_ * R * .06, (R * .26, R * .22, R * .26), 'stem', bone, 6, 4)
    def stalk(a, b_, bend, r, bone, thorns=3):
        a, b_ = V(*a), V(*b_); C = catmull([a, lerp(a, b_, .34) + V(*bend), lerp(a, b_, .72) + V(*bend) * .7, b_], 12); G.tube(C, [r, r * .62], 'stem', bone, seg=5)
        for i in range(thorns):
            j = 2 + i * 8 // max(1, thorns); T = unit(C[j + 1] - C[j - 1]); o = unit(np.cross(T, rg.normal(0, 1, 3))); thorn(C[j] + o * r * .6, o, -T, .034, .0065, bone, 'thorn2')
        return C
    def onback(d, inset=.012): p, n = K.hit(DC, unit(V(*d)), .9); return p - n * inset, n
    # ------------------------------------------------------------ the roses: a wild hill, high on one side. (centre, size, kind, colour, facing)
    ROSES = [((.335, .640, -.040), .092, 'open', 'wine', (.75, .50, .60)), ((.250, .930, -.200), .112, 'open', 'rose', (.45, .60, .66)), ((-.385, .680, .000), .090, 'open', 'apri', (-.55, .50, .65)), ((-.405, .940, -.010), .096, 'open', 'rose', (-.50, .50, .70)), ((-.405, 1.100, -.030), .084, 'open', 'apri', (-.35, .55, .76)), ((-.485, .805, -.005), .074, 'half', 'wine', (-.75, .40, .55)),
             ((.405, .800, -.190), .078, 'half', 'apri', (.80, .55, .25)), ((.085, 1.105, -.245), .082, 'half', 'wine', (.05, .85, .50)), ((-.270, 1.060, -.120), .074, 'half', 'apri', (-.55, .62, .55)),
             ((.385, .460, -.210), .076, 'half', 'rose', (.95, .30, .10)), ((.110, .690, -.385), .085, 'open', 'apri', (.35, .40, -.85)), ((-.190, .520, -.335), .072, 'half', 'wine', (-.55, .30, -.75)),
             ((.345, 1.085, -.160), .056, 'bud', 'apri', (.45, .88, .10)), ((.180, 1.200, -.210), .048, 'bud', 'moon', (.15, .98, .05)), ((.465, .960, -.150), .046, 'bud', 'wine', (.72, .68, .05)),
             ((-.140, 1.150, -.180), .054, 'bud', 'apri', (-.25, .95, .10)), ((-.500, .930, -.080), .050, 'bud', 'moon', (-.70, .70, .15)), ((-.390, .520, -.140), .044, 'bud', 'wine', (-.92, .38, .10)),
             ((.270, .280, -.305), .046, 'bud', 'moon', (.75, .15, -.60)), ((.020, .895, -.345), .064, 'bud', 'rose', (.05, .80, -.55)), ((.335, .640, -.320), .056, 'bud', 'wine', (.70, .45, -.50)), ((-.300, .710, -.290), .052, 'bud', 'apri', (-.65, .55, -.50))]
    for i, (c, R, kind, col, up) in enumerate(ROSES):
        bone = 'chest' if c[1] > .75 else 'spine'; mk = mark()
        c, up = V(*c), unit(V(*up)); root, n = onback(c - DC); base = c - up * R * .12
        stalk(root, base, (n + V(0, .3, 0) - up * .2) * .05, .016 if R > .07 else .012, bone, 3); rose(c, up, R, kind, col, bone, i * 1.9)
        side = unit(np.cross(up, V(.2, .1, 1)))
        for k_, sg in enumerate((1, -1)): sprig(lerp(root, base, .55 + .2 * k_), side * sg - up * .1 + n * .2, up + V(0, 0, .5), .085 if R > .07 else .065, bone)
        stay(mk, bone)
    # ------------------------------------------------------------ leaves over the upper back, spines everywhere lower down
    GA = np.pi * (3 - 5 ** .5)
    def sphere(n):
        for i in range(n): y = 1 - 2 * (i + .5) / n; r = (1 - y * y) ** .5; yield V(np.cos(i * GA) * r, y, np.sin(i * GA) * r)
    def clear(p): return (np.linalg.norm(p - HC) > .235) and (p[1] > .12) and (np.linalg.norm((p - V(0, .52, .04)) / V(.30, .17, .13)) > 1. or p[2] < -.06)
    for d in sphere(170):
        if d[2] > .25 or d[1] < -.15: continue
        p, n = onback(d)
        if not clear(p) or p[1] < .54: continue
        t = unit(V(n[0] * .5, -.6, n[2] * .5) + rg.normal(0, .35, 3)); bn = 'chest' if p[1] > .75 else 'spine'; mk = mark(); sprig(p + n * .015, t + n * .35, n + V(0, .5, 0), rg.uniform(.075, .105) * (1.1 if p[1] > .55 else .9), bn); stay(mk, bn)
    for c_ in ((.22, .83, -.21), (.17, 1.01, -.23), (.33, .90, -.17), (.02, .98, -.27), (-.21, .80, -.20), (-.20, .98, -.20), (-.33, .77, -.13), (-.40, .66, -.10), (-.37, .95, -.13), (-.36, 1.05, -.09), (.34, .55, -.17)):
        bn = 'chest' if c_[1] > .75 else 'spine'; mk = mark()
        c_ = V(*c_); root, n = onback(c_ - DC); stalk(root, c_, (0, .02, -.02), .010, bn, 2)
        for i in range(5):
            g = i * 1.3 + rg.uniform(0, .6); d = V(np.cos(g), np.sin(g), rg.uniform(-.2, .2)); leaf(c_ + d * .012, d, (rg.uniform(-.25, .25), .25, 1), rg.uniform(.080, .110), rg.uniform(.030, .040), bn)
        stay(mk, bn)
    # ------------------------------------------------------------ the coat: real single spines in even rows, like roof tiles, all back and out
    def spine_tex(root, band, tip):
        def f(t, x):
            c = ramp2([root, root, band, band, tip], np.interp(t, [0, .28, .46, .72, .90, 1], [0, .25, .50, .75, 1., 1.])); c = c * (1 + .10 * np.sin(x * 9))[..., None]; k = smooth(ROSE[1], ROSE[1] + .14, t) * ROSE[0]; c = mix(c, hexc('#c01e58'), k); return c, 1. + 0 * t, c * (.05 + .16 * k)[..., None]
        return f
    G.tex('spA', 32, 128, spine_tex('#3a281a', '#e2c692', '#3c2a1c'), True); G.tex('spG', 32, 128, spine_tex('#44361e', '#c8cc80', '#3e5a26'), True); G.tex('spN', 32, 128, spine_tex('#221c1a', '#c4c2ae', '#202a2e'), True)
    COUNT = [0]
    def one(p, n, L, r, bone, pic, lift):
        n = unit(V(*n)); f = V(0, -.22, -1.); d = unit(f - n * (f @ n) + n * lift + V(0, -.12, 0)); e1 = unit(np.cross(d, V(.3, 1., .1))); e2 = np.cross(d, e1); a = np.arange(5) / 4. * TAU; ring = e1 * np.cos(a)[:, None] + e2 * np.sin(a)[:, None]
        p = V(*p) - n * .010; C = [p, p + d * L * .55 + n * L * .05, p + d * L + n * L * .02]; P = np.array([C[i] + ring * rr for i, rr in enumerate((r, r * .66, .0004))]); G.sheet(pic, P, bone, ring[None] * np.ones((3, 1, 1))); COUNT[0] += 1
    def rows(C, gap_t, gap_p, fn):
        """Rays from C in rings round the front-back axis, every second ring half a step on."""
        R0 = .25; th = .30; i = 0
        while th < np.pi - .05:
            m = max(1, int(TAU * np.sin(th) * R0 / gap_p))
            for j in range(m):
                ph = (j + .5 * (i % 2)) / m * TAU; a = th + rg.uniform(-.015, .015); fn(V(np.sin(a) * np.sin(ph), np.sin(a) * np.cos(ph), np.cos(a)))
            th += gap_t / R0; i += 1
    G.tex('hdA', 32, 128, spine_tex(SCALP, '#e2c692', '#e8c8a0'), True); G.tex('hdG', 32, 128, spine_tex(SCALP, '#c8cc80', '#c0c480'), True); G.tex('eA', 32, 64, spine_tex(SCALP, SCALP, '#dcc090'), True)
    def soft(p, n, L, r, bone):
        """A short fur-quill, closed at both ends, its root in the colour of the scalp."""
        n = unit(V(*n)); f = V(0, -.22, -1.); d = unit(f - n * (f @ n) + n * .35 + V(0, -.10, 0)); e1 = unit(np.cross(d, V(.3, 1., .1))); e2 = np.cross(d, e1); a = np.arange(5) / 4. * TAU; ring = e1 * np.cos(a)[:, None] + e2 * np.sin(a)[:, None]
        p = V(*p) - n * .006; C = [p, p + d * L * .42 + n * L * .20, p + d * L + n * L * .24]; G.sheet('eA', np.array([C[i] + ring * rr for i, rr in enumerate((.0006, r, .0002))]), bone, ring[None] * np.ones((3, 1, 1))); COUNT[0] += 1
    def onhead(d):
        p, n = K.hit(HC, d, .5); q = p - HC
        if q_spine(p[None])[0] > -.030 or (q[1] < .012 and q[2] > -.075) or p[1] < .645 or np.linalg.norm(p - EC * V(np.sign(p[0]), 1, 1)) < .066: return
        front = smooth(-.08, .03, q[2]); one(p, n + rg.normal(0, .04, 3), rg.uniform(.072, .092) + .022 * (1 - front), .0104, 'head', 'hdA', .55 + .25 * front)
    rows(HC, .0286, .0350, onhead)
    def onedge(d):
        p, n = K.hit(HC, d, .5); q = p - HC; v = q_spine(p[None])[0]
        if v > .003 or v <= -.030 or (q[1] < .012 and q[2] > -.075) or p[1] < .645 or np.linalg.norm(p - EC * V(np.sign(p[0]), 1, 1)) < .058: return
        soft(p, n + rg.normal(0, .08, 3), rg.uniform(.026, .038) + .9 * max(0., -v), .0076, 'head')
    rows(HC, .017, .019, onedge)
    AR = _A[_m]
    def onback_(d):
        p, n = K.hit(DC, d, .9); x = abs(p[0])
        if p[1] < .10 or p[2] > -.035 + .125 * smooth(.12, .235, x) * smooth(.62, .50, p[1]) or np.linalg.norm(p - HC) < .232 or field(AR, p[None] * V(np.sign(p[0]) if p[0] else 1, 1, 1))[0] < .006: return
        up = smooth(.56, .68, p[1] + rg.uniform(-.04, .04)); low = False
        one(p, n + rg.normal(0, .05, 3), rg.uniform(.085, .105) * (1 + .40 * up), .0112, 'spine' if p[1] > .36 else 'hips', 'spG' if up > .5 else 'spN' if low else 'spA', .62)
    rows(DC, .030, .034, onback_)
    G.tex('spF', 32, 128, spine_tex('#8a6c4c', '#e2c692', '#6a4c34'), True)
    for sg, sd in ((1, 'R'), (-1, 'L')):      # down the outside of the upper arms
        ax = unit(FR[1] - FR[0]); e1 = unit(np.cross(ax, V(0, 0, 1))); e2 = np.cross(ax, e1)
        for i, t in enumerate(np.linspace(-.05, .85, 6)):
            for j in range(12):
                a = (j + .5 * (i % 2)) / 12 * TAU; o = e1 * np.cos(a) + e2 * np.sin(a)
                if o[0] < .25 and o[2] > -.4: continue
                c0 = lerp(FR[0], FR[1], t); pp, n = K.hit(c0, o, .16); pp = c0 + o * min(np.linalg.norm(pp - c0), .072); one(pp * V(sg, 1, 1), o * V(sg, 1, 1), rg.uniform(.060, .075), .0088, 'fa' + sd, 'spF', .45)
    print('spines', COUNT[0])
    for nm, cs in (('qA', ('#8a6a48', '#c4a47c', '#d8bc92')), ('qG', ('#847048', '#bcb07a', '#cccc90'))): G.tex(nm, 32, 128, spine_tex(*cs), True, 'quill')
    Q = [0]
    def quill(p, n, L, bone, pic, lift):
        n = unit(V(*n)); f = V(0, -.22, -1.); d = unit(f - n * (f @ n) + n * lift + V(0, -.12, 0)); e1 = unit(np.cross(d, V(.3, 1., .1))); e2 = np.cross(d, e1); a = np.arange(5) / 4. * TAU; ring = e1 * np.cos(a)[:, None] + e2 * np.sin(a)[:, None] * .7
        p = V(*p) - n * .010; G.sheet(pic, np.array([p + ring * .024, p + d * L + n * L * .02 + ring * .002]), bone, ring[None] * np.ones((2, 1, 1))); Q[0] += 1
    def qhead(d):
        p, n = K.hit(HC, d, .5); q = p - HC
        if q_spine(p[None])[0] > -.02 or (q[1] < .03 and q[2] > -.085) or p[1] < .655 or np.linalg.norm(p - EC * V(np.sign(p[0]), 1, 1)) < .085: return
        quill(p, n, .055, 'head', 'qA', .42 + .2 * smooth(-.08, .03, q[2]))
    rows(HC, .130, .140, qhead)
    def qback(d):
        p, n = K.hit(DC, d, .9); x = abs(p[0])
        if p[1] < .13 or p[2] > -.065 + .125 * smooth(.12, .235, x) * smooth(.62, .50, p[1]) or np.linalg.norm(p - HC) < .25 or field(AR, p[None] * V(np.sign(p[0]) if p[0] else 1, 1, 1))[0] < .025: return
        up = smooth(.56, .68, p[1]); quill(p, n, .068 * (1 + .35 * up), 'spine' if p[1] > .36 else 'hips', 'qG' if up > .5 else 'qA', .46)
    rows(DC, .140, .152, qback)
    print('quills', Q[0])
    def cord(C, r, pic, bone, seg=8):
        T = unit3(np.gradient(C, axis=0)); e1 = unit3(np.cross(T, V(.2, .1, 1.))); e2 = np.cross(T, e1); a = np.arange(seg + 1) / seg * TAU; o = e1[:, None] * np.cos(a)[None, :, None] + e2[:, None] * np.sin(a)[None, :, None]; G.sheet(pic, C[:, None] + o * r[:, None, None], bone, o)
    G.tex('qS', 32, 64, lambda t, x: (ramp2(['#4a5424', '#68782e', '#7e9440'], .5 + .4 * np.cos(x * np.pi) + .3 * (nz(t, x, 3., 3., 7, 3) - .5)), 1. + 0 * t, hexc('#10140a') * np.ones(t.shape + (1,))), True, 'quill')
    # ------------------------------------------------------------ the roof of his garden: stems twisted round each other
    def side_(pts, strands, spread, bn):
        C = catmull([V(*p) for p in pts], 26); T = unit3(np.gradient(C, axis=0)); n1 = unit3(np.cross(T, V(.1, .1, 1.))); n2 = np.cross(T, n1); u = np.linspace(0, 1, 26)
        for k, (r0, turns, lo_, hi_) in enumerate(strands):
            a = TAU * (turns * u + k / len(strands)); o = spread * (1 - .72 * u) * (1 + .5 * np.sin(u * 9 + k * 2)); Q = C + (n1 * np.cos(a)[:, None] + n2 * np.sin(a)[:, None]) * o[:, None]; j = int(hi_ * 25) + 1; Q = Q[:j]
            G.tube(Q, [r0, r0 * .62, r0 * .22], 'stem', bn, seg=5)
            for i in range(3 + k, j - 2, 4):
                out = unit(n1[i] * np.cos(a[i]) + n2[i] * np.sin(a[i])); thorn(Q[i] + out * r0 * .5, out, -T[i], .034, .0062, bn, 'thorn2')
        return C, T
    Cr, Tr = side_([(.19, .62, -.15), (.36, .84, -.12), (.315, 1.07, -.09), (.330, 1.22, -.03), (.190, 1.335, .03), (.040, 1.325, .068), (-.060, 1.285, .075), (-.098, 1.243, .078)], ((.025, 1.6, 0, 1.), (.015, 1.6, 0, .92), (.010, 2.4, 0, .66)), .030, 'chest')
    Cl, Tl = side_([(-.17, .64, -.16), (-.270, .84, -.17), (-.225, 1.01, -.12), (-.265, 1.13, -.05), (-.215, 1.215, .02), (-.138, 1.222, .072)], ((.016, 1.3, 0, 1.), (.009, 1.9, 0, .80)), .022, 'chest')
    def shoot(C, T, i, d, L, kind, col, R):
        a = C[i]; d = unit(V(*d)); e = a + d * L; G.tube([a, a + d * L * .5 + V(0, .018, 0), e], [.0080, .0050], 'stem', 'chest', n=5, seg=4)
        rose(e + d * R * .2, d + V(0, .5, .3), R, kind, col, 'chest', i * 1.3); sprig(a + d * L * .4, unit(np.cross(d, V(0, 0, 1))) + T[i] * .5, V(0, .3, 1), .058, 'chest')
    shoot(Cr, Tr, 9, (1., .25, .3), .085, 'bud', 'rose', .042); shoot(Cr, Tr, 15, (.45, 1., .1), .070, 'bud', 'apri', .034); shoot(Cl, Tl, 14, (-1., .45, .2), .075, 'bud', 'moon', .034)
    for C, T, ids in ((Cr, Tr, (4, 7, 12, 17, 20, 23)), (Cl, Tl, (5, 10, 17, 22))):
        for k, i in enumerate(ids):
            o = unit(np.cross(T[i], V(0, 0, 1))) * (1 if k % 2 else -1); o = o if o[1] > -.5 else -o
            sprig(C[i], o + T[i] * .5 + V(0, 0, rg.uniform(-.4, .2)), V(0, .3, 1), rg.uniform(.060, .095), 'chest')
    TOP = V(.008, 1.322, .070)
    G.tube([TOP, TOP + V(.012, -.030, .016), V(.010, 1.262, .098)], [.0055, .0044], 'stem', 'veil1', n=5, seg=5)
    rose((.010, 1.252, .100), (0, -1, .06), .069, 'bud', 'apri', 'veil1', .4)
    ellipsoid((.010, 1.128, .108), (.019, .025, .019), 'heart', 'veil1', 8, 6)
    # ------------------------------------------------------------ the one perfect rose he holds out
    TOR = lambda p: torest(CH + [PB('faR'), PB('fbR'), PB('fcR')], p)
    g0, g1 = V(.046, .418, .355) + OUT, V(-.078, .480, .345) + OUT; top = V(-.245, .625, .345) + OUT; up = unit(V(.10, .50, .86))
    C = catmull([g0 + V(.035, -.022, 0), g0, g1, lerp(g1, top, .55) + V(0, .018, .012), top - up * .012], 16); cord(np.array([TOR(p) for p in C]), np.linspace(.0140, .0152, 16), 'qS', 'fcR')
    r0, r1 = TOR(top), TOR(top + up)
    rose(r0, r1 - r0, .072, 'open', 'rose', 'fcR', 2.4)
    for p_, d_ in ((lerp(g1, top, .35), (-1, .15, .2)), (lerp(g0, g1, .45), (.9, -.5, .3))):
        a_ = TOR(p_); leaf(a_, TOR(p_ + unit(V(*d_)) * 1.) - a_, TOR(p_ + V(0, .2, 1.)) - a_, .070, .026, 'fcR', 'leafa')
if not GREY: garden()
from wonder import wonder
wonder(K, trace='none', power=tuple(V(0, .80, -.25)), reach=.35)
_fin = K.finish
def finish(*a, **k): k.update(res=.0056, tris=16000); return _fin(*a, **k)      # a small creature: the coarse draft grid would lose the face
K.finish = finish
G.cut = ('hair', 'quill')      # solid, its own material, so it can be named for the far model
_atlas = G._atlas
def atlases():
    all_, size = G.t, G.size; out = {}
    for grp, sz in (('painted', size), ('quill', 256)): G.t = {n: q for n, q in all_.items() if q[4] == grp}; G.size = sz; out.update(_atlas())
    G.t, G.size = all_, size; return out
G._atlas = atlases
if G.sh or G.t: G.install()
K.save(res=.0056, tris=16000, head_tex=2.6)
import json; J_ = json.load(open(sys.argv[1] + '.json')); J_.update(lid='#9a7b58', whole=['quill']); json.dump(J_, open(sys.argv[1] + '.json', 'w'))
