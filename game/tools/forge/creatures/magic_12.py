"""MAGIC 12. CUTTLUSION, the Greatest Show Under Water (cuttlefish + illusion). Size 2.4 m.
ONE IDEA: his skin is a stage: a whale's shadow, far too large for him, swims inside the lit lantern of his back, and its flukes do not fit and stick out into his veil.
BODY: a long leaf-shaped lantern, hovering at a slant, a veil fin all the way round in one slow wave; rings of colour (violet, rose, gold) run out from the shadow. Eight arms hang as a drawn curtain, two parted on warm light; two sleeve arms sweep out like a conjurer's.
Power: the lantern of the back, where the shadow swims; the colours travel out in rings, The Final Act (and Passing Cloud, Ink Double)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from magickit2 import *
GLOW = '#c8a0ff'
K = Beast('magic_12'); b = K.b; B = b.bone; K.alive = .03; K.shade = (.72, .58, .88); X_ = hexc; UP = V(0, 1, 0)
# ============================================================ the mantle: a slanting leaf. s = metres back from its front, u = metres up across it
A0 = V(0, .76, .10); A1 = V(0, 1.10, -1.10); LEN = float(np.linalg.norm(A1 - A0)); AX = (A1 - A0) / LEN; AU = unit(np.cross(AX, V(1, 0, 0))); AU = AU if AU[1] > 0 else -AU
PS = np.array([0, .14, .34, .60, .86, 1.06, LEN]); PG = np.array([.215, .285, .335, .305, .225, .130, .022]); PW = np.array([.165, .175, .165, .140, .108, .070, .016])
gf = PchipInterpolator(PS, PG); wf = PchipInterpolator(PS, PW); at = lambda s, u=0., x=0.: A0 + AX * s + AU * u + V(x, 0, 0)
H = K.H = .62; HC = K.hc = V(0, .72, .28); K.S, K.L = .8, .6; h = K.h; e = K._e
B('root', None, (0, 0, 0)); B('body1', 'root', at(.55)); B('body0', 'body1', at(.45)); B('body2', 'body1', at(.85)); B('head', 'body0', at(.06)); B('jaw', 'head', HC + V(0, -.12, .02))
SB = lambda s: 'body0' if s < .42 else 'body1' if s < .80 else 'body2'
ss = np.linspace(0, LEN, 17)
for s0, s1 in zip(ss[:-1], ss[1:]): w0, w1, g0, g1 = float(wf(s0)), float(wf(s1)), float(gf(s0)), float(gf(s1)); b.slab(SB((s0 + s1) / 2), at(s0), at(s1), w0, w1, AU, (g0 + g1) / (w0 + w1), .045)
# ============================================================ the head: round, wide, two great eyes, no mouth
e('head', (0, .03, .00), (.275, .300, .290), .10); e('head', (0, -.085, .12), (.230, .175, .220), .09)
ER = .215; EL = unit(V(.78, .05, .63)); EC = V(.150, .045, .120); e('head', tuple(EC), (ER,) * 3, .040)
EYES['cut'] = [(-1.0, -.06), (-.86, .36), (-.50, .60), (.02, .68), (.56, .64), (.90, .46), (1.04, .06), (.88, -.46), (.48, -.84), (.0, -.98), (-.50, -.86), (-.86, -.52)]
K.look('cut', at=tuple(EC + EL * ER), look=tuple(EL), size=.162, top='#6a3208', low='#ffe27a', tilt=4, lid=0, iris=(.0, -.04, .86), pupil='#14061f', lash='#2a0f38')
_d = K.dec[-1]; _D = b.arrays(); ECW, ERW = h(*EC), ER * H; SH = _d['shape']; IO = int(np.argmax(SH[:, 0])) + 1
def eyepts(c2, out): q = K.drop(_D, _d['o'] + (_d['u'] * c2[:, :1] + _d['v'] * c2[:, 1:]) * _d['z'], _d['d']); return q + _d['d'] * out
def fold(pts, up, r, out, k, n=19):
    c2 = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q = eyepts(c2, out); R = r * (.35 + .65 * np.sin(PI * np.linspace(.06, .96, n)) ** .6)
    for i in range(n - 1): b.cap('head', q[i], q[i + 1], R[i], R[i + 1], k)
RG_ = np.vstack([SH, SH[:1]]) * V(1.17, 1.18); q_ = eyepts(catmull(np.c_[RG_, RG_[:, 0] * 0], 45)[:, :2], 0.)
for i in range(44): b.cap('head', q_[i], q_[i + 1], .011, .011, .020)
OP = _d['z'] * V(1.12, 1.02, 0); b.cut('head', ECW + _d['d'] * ERW * .99, V(OP[0], OP[1], .040), .007, np.stack([_d['u'], _d['v'], _d['d']], 1))
top = SH[:IO].copy(); fold(top, .12, .020, .006, .016); fold(top * V(1.04, 1.), .38, .022, -.006, .030)   # a calm heavy lid and a brow fold over it
# ============================================================ the curtain: eight arms, four a side, the middle two parted
ARMS = []
for i, (pts, rr) in enumerate((
    ([(.030, .66, .42), (.060, .52, .55), (.150, .36, .58), (.125, .20, .57), (.045, .085, .60), (.050, .050, .67)], .048),
    ([(.090, .65, .39), (.130, .50, .51), (.200, .35, .52), (.205, .20, .50), (.150, .070, .51), (.185, .045, .57)], .050),
    ([(.140, .66, .32), (.190, .52, .41), (.235, .38, .41), (.265, .24, .38), (.240, .12, .39), (.285, .10, .44)], .047),
    ([(.160, .69, .23), (.230, .58, .28), (.270, .45, .26), (.300, .33, .22), (.290, .23, .22), (.335, .22, .25)], .040))):
    P = catmull([V(*p) for p in pts], 22); R = np.interp(np.linspace(0, 1, 22), [0, .3, .65, .9, 1], [rr * 1.1, rr, rr * .72, rr * .34, rr * .16]); ARMS.append((P, R))
    for j in range(21): b.slab('head', P[j], P[j + 1], R[j], R[j + 1], V(0, 0, 1), .62, .012)
AP = np.vstack([a for a, _ in ARMS]); AR_ = np.concatenate([r for _, r in ARMS]); AI = np.repeat(np.arange(4), 22); AT = np.tile(np.linspace(0, 1, 22), 4); ATree = cKDTree(AP)
K.freeze(); ARR = b.arrays()
# ============================================================ the shadow: a whale, far too large
WH = np.array([(.075, .000), (.100, .085), (.19, .150), (.34, .180), (.52, .170), (.68, .135), (.755, .160), (.80, .112), (.93, .085), (1.02, .130), (1.065, .230), (.99, .330), (.925, .430), (1.06, .400), (1.14, .345), (1.215, .425), (1.37, .500), (1.31, .370), (1.20, .285), (1.165, .140), (1.09, .040), (.95, -.035), (.78, -.080), (.63, -.095),
               (.665, -.170), (.755, -.255), (.860, -.335), (.745, -.335), (.610, -.265), (.490, -.150), (.36, -.150), (.20, -.115), (.11, -.060)])
WP = catmull(np.c_[np.vstack([WH, WH[:1]]), np.zeros(len(WH) + 1)], 260)[:-1, :2]
def su(P): d = P - A0; return d @ AX, d @ AU
def whale(s, u): return poly(np.asarray(s, float).ravel(), np.asarray(u, float).ravel(), WP).reshape(np.shape(s))
R3_ = R3
def inshadow(s, u, noise):
    """colour of the shadow itself"""
    c = R3(['#0a0522', '#160a3a', '#241252'], (u + .10) / .40 + .5 * noise)
    belly = smooth(.02, -.06, u - .05 * np.sin(s * 3)) * smooth(.12, .22, s) * smooth(.66, .52, s); c = mix(c, X_('#3a2a78'), .75 * belly * smooth(.55, .80, .5 + .5 * np.sin((u - .03 * s) * 210)))
    rg = np.random.default_rng(12)
    for _ in range(34):
        s0, u0, r0 = rg.uniform(.15, 1.0), rg.uniform(-.03, .14), rg.uniform(.0035, .0085); c = mix(c, X_('#9ff4ff'), np.exp(-((s - s0) ** 2 + (u - u0) ** 2) / r0 ** 2))
    return c
def rings(d):
    """colour bands running out from the shadow: sharp at the front (outer) edge, fading behind."""
    def band(r, w): return smooth(r + .004, r - .004, d) * np.clip((d - (r - w)) / w, 0, 1) ** 1.2
    return [(band(.050, .050), '#fff6d8'), (band(.105, .055), '#ff7fa8'), (band(.165, .060), '#f6b23c'), (band(.235, .068), '#8d4fd1'), (band(.310, .070), '#ff8fb0'), (band(.400, .085), '#7a3cc4')]
def _skin(P, N):
    n = len(P); Q = np.c_[np.abs(P[:, 0]), P[:, 1:]]; s, u = su(P); g = gf(np.clip(s, 0, LEN)); w1, w2 = noise3(P, 6., 3) - .5, noise3(P, 17., 3) - .5; hm = np.zeros(n); em = np.zeros((n, 3))
    mant = smooth(.015, .085, s + .25 * u); head = 1 - mant
    # lantern skin: milk light in the middle, lilac and violet towards the rims
    rim = np.clip(np.abs(u) / g, 0, 1.2); c = R3(['#fdf0ee', '#f4dcf4', '#cfaef2', '#9466da', '#5c2f9c'], np.clip((rim - .25) / .85 + .2 * w1, 0, 1))
    d = whale(s, u); dn = d + .020 * w1
    for a, col in rings(dn): c = mix(c, X_(col), np.clip(a * .92, 0, 1) * smooth(1.25, .95, rim))
    glow_ = (.30 * smooth(1.0, .2, rim) + .30 * np.exp(-np.clip(d, 0, 9) / .09)) * mant
    top_ = smooth(.55, 1.0, N[:, 1]); c = mix(c, X_('#4a2384'), .55 * top_ * smooth(.02, .12, d))
    # small colour cells of a cuttlefish's skin
    l_, r_, ed = cracks(P, .030, 3, .5); c = c * (1 + .14 * (r_ - .5))[:, None]; hm += .0006 * smooth(0, .5, ed)
    em = c * glow_[:, None]
    soft = smooth(.040, -.010, d); sharp = smooth(.006, -.006, d + .003 * w2); c = mix(c, X_('#4a2a80'), .55 * soft * mant); c = mix(c, inshadow(s, u, w1), sharp * mant); em = em * (1 - np.maximum(sharp, .5 * soft))[:, None]
    # head: violet velvet, pale round the eyes, rings like cheeks of light behind them
    ee = np.linalg.norm(Q - ECW, axis=1) / ERW; hc_ = R3(['#c59cf0', '#9a66da', '#6e3cb4', '#4c2488'], np.clip((P[:, 1] - .72) * 1.9 + .42 + .5 * w1, 0, 1)); hc_ = mix(hc_, X_('#ffc4d4'), .80 * smooth(.75, .55, P[:, 1] + .2 * w1) * smooth(.30, .40, P[:, 2]))
    hc_ = mix(hc_, X_('#ffd68a'), .92 * gauss(ee, 1.22, .10)); hc_ = mix(hc_, X_('#ff86b0'), .80 * gauss(ee, 1.50, .085)); hc_ = hc_ * (1 + .16 * (r_ - .5))[:, None]
    stripe = smooth(.55, .85, np.sin(P[:, 2] * 52 + 9 * w1)) * smooth(.84, .95, P[:, 1]); hc_ = mix(hc_, X_('#2c1260'), .55 * stripe)
    c = mix(c, hc_, head); em = em * mant[:, None] + hc_ * (.05 * head)[:, None]
    # the curtain of arms: plum velvet in folds, a gold hem, warm light on the inner sides
    dd, j = ATree.query(Q, workers=-1); arm = smooth(.018, .004, dd - AR_[j]) * smooth(.03, .16, AT[j]) * smooth(.66, .58, Q[:, 1])
    t = AT[j]; ac = R3(['#7a2a86', '#a02c80', '#c43a78', '#e85a80', '#ffb46a', '#ffe09a'], np.clip(t * .95 + .1 * w1 + .06 * (AI[j] % 2), 0, 1)); fo = .5 + .5 * np.sin((Q[:, 0] - AP[j, 0]) * 150); ac = ac * (.72 + .36 * fo)[:, None]
    band = (.5 + .5 * np.cos(t * 30 + AI[j] * 1.3)) ** 6; ac = mix(ac, X_('#ffd070'), .55 * band)
    inner = smooth(.2, -.6, N[:, 0] * np.sign(P[:, 0] + 1e-6)) * (AI[j] < 2); back = smooth(.1, -.7, N[:, 2]); lit = np.clip(inner + .6 * back, 0, 1) * smooth(.62, .45, t) ** .3 * smooth(.95, .6, t)
    ac = mix(ac, X_('#ffd27a'), .85 * lit); c = mix(c, ac, arm); em = em * (1 - arm)[:, None] + (ac * (.08 + .75 * lit)[:, None]) * arm[:, None]
    hm = hm * (1 - .5 * arm) + .0014 * fo * arm
    return c, hm, np.full(n, .58), em
K._skin = _skin
# ============================================================ the eyes: gold, with the W of a cuttlefish
W_ = [(-.66, .30), (-.50, -.16), (-.30, -.30), (-.13, -.08), (0, .14), (.13, -.08), (.30, -.30), (.50, -.16), (.66, .30)]
def wpupil(u, v, g):
    d = np.full(u.shape, 9.); T = np.full(u.shape, 0.)
    for i, (p, q) in enumerate(zip(W_[:-1], W_[1:])):
        p, q = np.array(p), np.array(q); ab = q - p; t = np.clip(((u - p[0]) * ab[0] + (v - p[1]) * ab[1]) / (ab @ ab), 0, 1); dd = np.hypot(u - p[0] - ab[0] * t, v - p[1] - ab[1] * t); w = .105 + .035 * np.cos((i + t) / 8 * 2 * PI); d = np.minimum(d, dd - w)
    g = mix(g, X_('#fff3b0'), .75 * np.exp(-((d - .075) / .06) ** 2)); return mix(g, X_('#14061f'), smooth(.025, -.025, d))
iris_paint(['#fff6b8', '#ffd850', '#f7ae28', '#d8761e', '#7a3018', '#3a1038'], pupil=.001, edge=.055, light=(-.34, .34), glint=.55, flecks=26, glow=.42, start=.05, extra=wpupil)
seated(K, ECW, ERW)
# ============================================================ warm light behind the parted curtain
K.pal('lamp', ['#fff6d0', '#ffd878', '#ff9a50'], glow=(1., .7), rough=.8)
K.ball(V(0, .34, .455), .082, 'lamp', 'head', mirror=False, sq=(.95, 1.75, .45))
# ============================================================ the sleeves: two arms sweeping out like a conjurer's, their drapes hanging
K.pal('stalk', ['#8a46c8', '#c05ac0', '#ff8fb0', '#f6c95a'], glow=(.04, .35), rough=.65)
SL = [V(*p) for p in ((.17, .62, .26), (.40, .50, .24), (.63, .48, .06), (.76, .56, -.20), (.80, .72, -.44), (.72, .84, -.58), (.66, .79, -.66))]
SC = catmull(SL, 61); SN = ['fall0', 'fall1', 'fall2', 'fall3']; par = 'head'
for i, n_ in enumerate(SN): K.pair(n_, par, SC[i * 15]); par = n_
SR = np.interp(np.linspace(0, 1, 61), [0, .3, .7, 1], [.055, .034, .022, .004])
for i, n_ in enumerate(SN): sl_ = slice(i * 15, i * 15 + 16); K.hard2([p for p in SC[sl_][::3]], SR[sl_][::3], 'stalk', n_ + 'R', mirror=True, n=16, seg=8)
C = Cloth(K)
# ---- the drape
m, nx = 56, 9; tt = np.linspace(0, 1, m); i0 = 8; line = np.array([SC[int(round(i0 + t * (60 - i0)))] for t in tt]); wd = np.interp(tt, [0, .15, .40, .65, .85, 1], [.0, .12, .20, .30, .30, .03])
v = np.linspace(0, 1, nx); DOWN = unit(V(.12, -1, -.18))
P = line[:, None] + DOWN * (wd[:, None] * v[None])[..., None] + V(1, 0, .4) * (.055 * np.sin(tt[:, None] * 17 + v[None] * 2.2) * v[None] * smooth(.05, .3, tt)[:, None])[..., None] + V(0, 0, -1) * (.12 * v[None] ** 2 * tt[:, None])[..., None]
def p_drape(t, x):  # t across the drape (0 at the arm), x along it
    n1 = nz(t, x, 4, 5, 3); c = R3(['#6a2fa8', '#8d4fd1', '#c95ac0', '#ff8fb0', '#ffc47a'], t * .9 + .1 * x + .15 * (n1 - .5))
    barb = .5 + .5 * np.sin((x * 1.0 - t * .22) * 2 * PI * 34); c = c * (.80 + .30 * barb)[..., None]
    eye_ = np.hypot((x - .72) / .13, (t - .55) / .30)
    for r0, col in ((1.0, '#f6c95a'), (.74, '#3b1f5c'), (.50, '#ff8fb0'), (.26, '#fff6d8')): c = mix(c, X_(col), smooth(r0 + .03, r0 - .03, eye_))
    hem = np.exp(-((t - .91) / .045) ** 2); c = mix(c, X_('#ffe7a0'), hem)
    cut_ = .90 + .09 * np.abs(np.sin(x * PI * 13)) ** .5; al = smooth(cut_, cut_ - .02, t) * np.clip(.97 - .22 * t + .25 * hem, 0, 1) * smooth(0, .02, x) * smooth(1., .97, x)
    return c, np.clip(al, 0, 1), c * (.06 + .12 * t + .25 * hem)[..., None]
C.pic('drape', 768, 384, p_drape, rough=.6)
w8 = hats(SN, [0, 15 / 60, 30 / 60, 45 / 60], .08, np.linspace(i0 / 60, 1, m))
C.sheet('drape', P, np.tile(v, (m, 1)), np.tile(tt[:, None], (1, nx)), [(n_ + 'R', np.tile(w8[:, i][:, None], (1, nx))) for i, n_ in enumerate(SN)], mirror=True)
# ---- the veil fin all the way round, one slow wave, the flukes of the shadow standing up in it
s_ = np.linspace(.07, LEN - .02, 40); top_ = [(s, gf(s)) for s in s_]; bot = [(s, -gf(s)) for s in s_[::-1]]
OL = np.array(top_ + [(LEN + .012, 0.)] + bot, float); OL = catmull(np.c_[OL, OL[:, 0] * 0], 800)[:, :2]; arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(OL, axis=0), axis=1))]; M_, NX = 200, 11; a_ = np.linspace(0, arc[-1], M_); OL = np.c_[np.interp(a_, arc, OL[:, 0]), np.interp(a_, arc, OL[:, 1])]; q = a_ / arc[-1]
T_ = np.gradient(OL, axis=0)
for _ in range(30): T_[1:-1] = (T_[:-2] + T_[2:] + 2 * T_[1:-1]) / 4
T_ /= np.linalg.norm(T_, axis=1, keepdims=True); NR = np.c_[-T_[:, 1], T_[:, 0]]
if NR[len(NR) // 4, 1] < 0: NR = -NR
NR = NR + np.c_[.45 * np.sin(PI * q) ** 2, q * 0]; NR /= np.linalg.norm(NR, axis=1, keepdims=True)
FW = np.interp(q, [0, .05, .18, .33, .43, .50, .57, .68, .82, .95, 1], [.0, .070, .115, .230, .300, .260, .200, .165, .115, .070, .0])
v = np.linspace(0, 1, NX); base = OL[:, None] - NR[:, None] * .022; G = base + NR[:, None] * ((FW + .022 * np.sign(FW))[:, None] * v[None])[..., None]
wave = .085 * np.sin(a_[:, None] * 2 * PI / .36 + v[None] * 1.6) * (v[None] ** 1.3) * smooth(0, .06, q)[:, None] * smooth(1, .94, q)[:, None]
P = A0 + AX * G[..., 0, None] + AU * G[..., 1, None] + V(1, 0, 0) * wave[..., None]
GS, GU = G[..., 0], G[..., 1]
def p_fin(t, x):  # t round the body, x from the root to the edge
    i = np.clip(t * (M_ - 1), 0, M_ - 1.001); j = np.clip(x * (NX - 1), 0, NX - 1.001); i0_, j0_ = i.astype(int), j.astype(int); fi, fj = i - i0_, j - j0_
    lk = lambda A: (A[i0_, j0_] * (1 - fi) + A[i0_ + 1, j0_] * fi) * (1 - fj) + (A[i0_, j0_ + 1] * (1 - fi) + A[i0_ + 1, j0_ + 1] * fi) * fj
    s, u = lk(GS), lk(GU); d = whale(s, u); wv = np.sin(t * arc[-1] * 2 * PI / .36 + x * 1.6); n1 = nz(t, x, 20, 3, 5)
    c = R3(['#c9a2f4', '#9a5ce0', '#8d4fd1', '#e070bc', '#ff8fb0', '#ffc070'], x * 1.05 + .15 * (n1 - .5))
    for a, col in rings(d): c = mix(c, X_(col), .65 * a)
    ray = np.abs(((t * 150 + .6 * x) % 1) - .5) * 2; ray = smooth(.80, 1., ray); c = mix(c, X_('#fff2ea'), .28 * ray)
    c = c * (.82 + .26 * wv * x + .08 * (1 - x))[..., None]; hem = np.exp(-((x - .935) / .045) ** 2); c = mix(c, X_('#fff0b4'), hem)
    al = np.clip(lerp(.92, .58, smooth(.1, .75, x)) + .15 * ray + .5 * hem, 0, 1) * smooth(1.0, .975, x)
    sh = smooth(.006, -.008, d); soft = smooth(.045, -.01, d); c = mix(c, X_('#4a2a80'), .5 * soft); c = mix(c, inshadow(s, u, 0 * s), sh); al = np.maximum(al, .98 * sh); em = c * ((.12 + .18 * x + .40 * hem) * (1 - np.maximum(sh, .6 * soft)))[..., None]
    return c, al, em
C.pic('fin', 512, 2048, p_fin, rough=.55)
FN = [f'fin{i}' for i in range(8)]; FQ = (np.arange(8) + .5) / 8
for i, n_ in enumerate(FN): k = int(FQ[i] * (M_ - 1)); B(n_, SB(OL[k, 0]), at(OL[k, 0], OL[k, 1]))
wq = hats(FN, np.arange(8) / 8, .06, q); free = smooth(.05, .65, v)
BW = {n_: np.array([float(SB(s) == n_) for s in OL[:, 0]]) for n_ in ('body0', 'body1', 'body2')}
for _ in range(20):
    for n_ in BW: BW[n_][1:-1] = (BW[n_][:-2] + BW[n_][2:] + 2 * BW[n_][1:-1]) / 4
C.sheet('fin', P, np.tile(q[:, None], (1, NX)), np.tile(v, (M_, 1)), [(n_, wq[:, i][:, None] * free[None]) for i, n_ in enumerate(FN)] + [(n_, BW[n_][:, None] * (1 - free[None])) for n_ in BW])
K.lift = .22
from wonder import wonder
wonder(K, power=tuple(at(.5)), reach=.4, colors=['#3b1f5c', '#8d4fd1', '#ffe0f0'])
K.save(res=.0068, tris=30000, head_tex=1.7)
