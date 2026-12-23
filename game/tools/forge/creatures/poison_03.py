"""POISON 3. ORCHIDART, the dart frog. One idea: a very small father who grew his own orchid, so that his nine children always have a flower full of rain with them.
It lives like the real one: bright as a warning and out in the open by day, because its skin is one of the strongest poisons there is. The real father carries his tadpoles on his back,
one by one, up to flowers that hold rain. Here the flower has rooted in his back, and its roots close round him and hold nine clear beads with a tadpole in each.
From nature: humped back, short round snout, wide closed mouth, large eyes with a level pupil and gold iris, thin strong arms, folded jumping legs with thigh, shin and long ankle, four fingers and five toes that end in sticky discs.
Its ring: the root band with the nine beads goes right round the body behind the arms.
Motif: the bead (toe pads, eggs, eyes, the round ends of the paint). Colour 60 cobalt, 30 yellow that looks freshly poured, 10 ink, orchid pink and one green."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import kit, struct, hero
from plans import *
K = Beast('poison_03'); GLOW = '#8a4a7a'; B = K.b.bone; rad = np.radians; PI = np.pi
K.H = H = .46; K.hc = V(0, .432, .225); K.S, K.L = .34, .40; h = K.h
for n_, p_, at_ in (('root', None, (0, 0, 0)), ('hips', 'root', (0, .160, -.30)), ('spine', 'hips', (0, .245, -.14)), ('chest', 'spine', (0, .310, .02)), ('head', 'chest', (0, .375, .12)), ('jaw', 'head', (0, .365, .17))): B(n_, p_, at_)
K.nk = [K.hc]; K.tail = [V(0, .20, -.44)] * 2; e, c = K._e, K._c
# ------------------------------------------------------------------ body: an egg that stands on its narrow end, with the little hump of the real animal
K.b.ell('chest', (0, .285, .045), (.172, .148, .155), .06); K.b.ell('spine', (0, .275, -.105), (.186, .156, .170), .08); K.b.ell('hips', (0, .162, -.290), (.140, .112, .150), .08); K.b.ell('hips', (0, .105, -.400), (.058, .046, .066), .05); K.freeze(); ARB = K.b.arrays()
# ------------------------------------------------------------------ head: broad, short, wet; the eyes are two domes
e('head', (0, .035, .02), (.425, .260, .400), .08); K.b.slab('head', h(0, .005, .14), h(0, -.045, .365), .335 * H, .215 * H, V(0, 1, .16), .62, .05); e('jaw', (0, -.150, .10), (.385, .150, .360), .05); K.b.slab('jaw', h(0, -.150, .13), h(0, -.135, .350), .300 * H, .200 * H, V(0, 1, 0), .46, .05)
e('head', (.298, .165, .120), (.168, .168, .168), .045)
c('head', (.195, .120, .295), (.080, .048, .430), .058, .036, .05)  # the ridge from the eye to the nostril
K.mouth(-.108, .02, .54, .0056, .60, 2., bow=-.048)
EYES['frog'] = [(-1.02, -.02), (-.80, .26), (-.35, .44), (.15, .50), (.62, .42), (.95, .16), (1.0, -.14), (.74, -.52), (.18, -.72), (-.42, -.66), (-.85, -.38)]
K.look('frog', at=(.330, .160, .165), look=(.76, .10, .64), size=.158, top='#b87400', low='#ffd64a', glow=.18, slit=.62, tall=.26, tilt=-5, lid=.022, iris=(-.01, -.05, .98), pupil='#0d0a16', lash='#100c1c')
# ------------------------------------------------------------------ arms: slim, four fingers with round pads
def digit(q, a, d, l, r, pad, arc=.016, up=V(0, 1, 0)):
    """One finger: thin, a little arched, a soft joint and a big round disc at the end."""
    d = unit(V(*d)); m = a + d * l * .52 + up * arc; b_ = a + d * l; b_ = V(b_[0], pad * .38, b_[2]); K.b.cap(q, a, m, r * 1.10, r * .88, .014); K.b.cap(q, m, b_, r * .88, r * .74, .006); f = V(b_[0], pad * .36, b_[2]) + d * pad * .35; K.b.ell(q, f, (pad, pad * .36, pad), .012); return f, d
PADS = []
A_ = [V(.118, .285, .100), V(.275, .190, .055), V(.268, .042, .165)]; K.pair('fa', 'chest', A_[0]); K.pair('fb', 'fa', A_[1]); K.pair('fc', 'fb', A_[2])
K.b.cap('faR', A_[0], A_[1], .066, .044, .05); K.b.cap('fbR', A_[1], lerp(A_[1], A_[2], .42) + V(.010, 0, -.006), .042, .053, .014); K.b.cap('fbR', lerp(A_[1], A_[2], .42) + V(.010, 0, -.006), A_[2], .053, .027, .02); K.b.ell('fcR', A_[2] + V(0, -.010, .012), (.036, .024, .036), .02)
for an, l in ((-38, .098), (-6, .128), (26, .138), (62, .104)): PADS.append(('fcR', digit('fcR', A_[2] + V(np.sin(rad(an)) * .020, -.012, np.cos(rad(an)) * .022), (np.sin(rad(an)), 0, np.cos(rad(an))), l, .0122, .0325)))
# ------------------------------------------------------------------ jumping legs, folded like a spring
L_ = [V(.085, .170, -.330), V(.318, .245, -.185), V(.232, .056, -.485), V(.345, .036, -.300)]; K.pair('ba', 'hips', L_[0]); K.pair('bb', 'ba', L_[1]); K.pair('bc', 'bb', L_[2]); K.pair('bd', 'bc', L_[3])
m = lerp(L_[0], L_[1], .48) + V(.006, .012, -.006); K.b.cap('baR', L_[0], m, .086, .096, .05); K.b.cap('baR', m, L_[1], .096, .056, .03); m = lerp(L_[1], L_[2], .36) + V(.018, .004, .0); K.b.cap('bbR', L_[1], m, .050, .067, .012); K.b.cap('bbR', m, L_[2], .067, .031, .02); K.b.cap('bcR', L_[2], L_[3], .036, .030, .012); K.b.ell('bdR', L_[3], (.038, .026, .042), .02)
for an, l in ((-24, .100), (2, .142), (24, .180), (46, .162), (74, .120)): PADS.append(('bdR', digit('bdR', L_[3] + V(np.sin(rad(an)) * .022, -.010, np.cos(rad(an)) * .024), (np.sin(rad(an)), 0, np.cos(rad(an))), l, .0130, .0345, .020)))
K.freeze(); ARR = K.b.arrays()
def onskins(P, D, A=None):
    """Moves points that lie outside down to the skin along -D. Returns the points and the way the skin faces there."""
    P = np.array(P, float); D = unit3(np.array(D, float)); A = ARR if A is None else A
    for _ in range(36): P = P - D * field(A, P)[:, None] * .9
    return P, unit3(grads(A, P))
def onskin(p, d, out=0., A=None): P, N_ = onskins([p], [d], A); return P[0] + N_[0] * out, N_[0]
# ------------------------------------------------------------------ colours of the added parts
for n_, col, k_ in (('petal', '#e88bd0', {}), ('lip', '#c2187e', {}), ('col', ['#ffd2ee', '#fff4fb', '#ffffff'], dict(rough=.3)), ('root', ['#5f9f7c', '#9fd8b0', '#d8f5d0', '#35c98a'], dict(rough=.45)), ('band', ['#3f8f6c', '#7fcca0', '#c9f2cc'], dict(rough=.40)), ('bud', ['#35c98a', '#9fe0a8', '#f0a8dc', '#d85cb4'], dict(rough=.4)), ('green', ['#0f6b48', '#35c98a', '#8ff0b4'], dict(rough=.28)),
                    ('tad', ['#14121c', '#241f3a', '#3a3358'], dict(rough=.3)), ('yolk', ['#a8e8ff', '#d8f8ff', '#ffffff'], dict(glow=.12, rough=.2)), ('nos', ['#0d1030', '#0d1030'], {})): K.pal(n_, col, **k_)
def surf(S, th, pal, bone, na=19, nt=17, close=False):
    """Thin sheet S(a, t) with a round rim. a -1..1 across, t 0..1 from the root to the tip. Side value: |a|, plus 2 on the back."""
    a = np.sin(np.linspace(-1, 1, na) * PI / 2 * .985); t = np.sin(np.linspace(0, 1, nt) * PI / 2 * .97); T_, A2 = np.meshgrid(t, a); X = S(A2, T_); e_ = 1e-3; du = S(np.clip(A2 + e_, -1, 1), T_) - S(np.clip(A2 - e_, -1, 1), T_); dv = S(A2, np.clip(T_ + e_, 0, 1)) - S(A2, np.clip(T_ - e_, 0, 1)); N_ = np.cross(du, dv); N_ = N_ / (np.linalg.norm(N_, axis=-1, keepdims=True) + 1e-12); w = th * np.sqrt(np.clip(1 - np.abs(A2) ** 8, 0, 1)) * np.sqrt(np.clip(1 - T_ ** 10, 0, 1)); w[[0, -1]] = 0
    v = np.concatenate([(X + N_ * w[..., None]).reshape(-1, 3), (X - N_ * w[..., None]).reshape(-1, 3)]); n0 = na * nt; f = []
    for i in range(na - 1):
        for j in range(nt - 1): p, q, r_, s_ = i * nt + j, (i + 1) * nt + j, i * nt + j + 1, (i + 1) * nt + j + 1; f += [[p, q, r_], [q, s_, r_], [n0 + p, n0 + r_, n0 + q], [n0 + q, n0 + r_, n0 + s_]]
    K.parts.append(((v, np.array(f), np.c_[np.tile(T_.ravel() * .998, 2) + 2 * K.T(pal), np.concatenate([np.abs(A2).ravel() * .999, np.abs(A2).ravel() * .999 + 2])]), 8, bone, False))
# ------------------------------------------------------------------ the ring: two roots twisted round the body, nine clear beads between them
RC, RAX = V(0, .275, -.055), unit(V(0, .20, 1)); RU = unit(V(0, 1, 0) - RAX * RAX[1]); RX = V(1, 0, 0); th = np.linspace(0, 2 * PI, 97); RP, RN = [], []
d = RU * np.cos(th)[:, None] + RX * np.sin(th)[:, None]; RP, RN = onskins(RC + d * .32, d, ARB); RN = unit3(RN - RAX * (RN @ RAX)[:, None]); RP[:, 0] = np.where(np.abs(RP[:, 0]) < 1e-6, 0, RP[:, 0]); NB = 9; BA = rad(np.array([-158, -124, -92, -61, -32, 32, 61, 92, 124])); al = lambda a: (np.interp(a % (2 * PI), th, RP[:, 0]), np.interp(a % (2 * PI), th, RP[:, 1]), np.interp(a % (2 * PI), th, RP[:, 2])); nl = lambda a: unit(V(*[np.interp(a % (2 * PI), th, RN[:, i]) for i in range(3)]))
BR = np.array([.030, .033, .036, .038, .036, .036, .040, .037, .033]); gap = lambda a: max([br * 1.02 * np.exp(-((((a - b + PI) % (2 * PI)) - PI) / (br / .19 * .92)) ** 2) for b, br in zip(BA, BR)] + [.0045])
def torus(P, r, pal, bone, seg=8):  # closed band along a loop of points
    P = np.asarray(P)[:-1]; m = len(P); T = unit3(np.roll(P, -1, 0) - np.roll(P, 1, 0)); u = unit3(P - RC - ((P - RC) @ RAX)[:, None] * RAX); u = unit3(u - (u * T).sum(1)[:, None] * T); w = np.cross(T, u); a = np.arange(seg) / seg * 2 * PI; r = np.broadcast_to(r, (m,)); v = (P[:, None] + (u[:, None] * np.cos(a)[None, :, None] + w[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3); f = np.array([k for i in range(m) for j in range(seg) for k in ([i * seg + j, ((i + 1) % m) * seg + j, i * seg + (j + 1) % seg], [i * seg + (j + 1) % seg, ((i + 1) % m) * seg + j, ((i + 1) % m) * seg + (j + 1) % seg])]); g = f[0]; nn = np.cross(v[g[1]] - v[g[0]], v[g[2]] - v[g[0]]); f = f if nn @ (v[g[0]] - P[0]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.tile((.5 + .5 * np.cos(a)) * .99, m) + 2 * K.T(pal), np.zeros(m * seg)]), 8, bone, False))
tq = np.linspace(0, 2 * PI, 145)
for sg in (1, -1): torus([V(*al(a)) + nl(a) * (.008 + .006 * np.sin(a * 11 + (0 if sg > 0 else PI)) * (gap(a) < .012)) + RAX * sg * gap(a) for a in tq], .0115, 'band', 'spine')
GL = []
def pearl(p, r_, pal, bone, n=7, m=10, sq=(1, 1, 1), R=np.eye(3)):
    a, b = np.linspace(-PI / 2, PI / 2, n), np.arange(m) / m * 2 * PI; u = np.stack([np.outer(np.cos(a), np.cos(b)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(b))], 2).reshape(-1, 3); v = (u * r_ * np.array(sq)) @ R.T + p; f = np.array([[i * m + j, (i + 1) * m + j, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)] + [[i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m] for i in range(n - 1) for j in range(m)]); K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, .99, n), m) + 2 * K.T(pal), np.zeros(n * m)]), 8, bone, False))
for i, (a, r_) in enumerate(zip(BA, BR)):
    p, n = V(*al(a)), nl(a); o = p + n * r_ * .62; GL.append((o, r_, n)); tn = unit(np.cross(n, RAX)); w = tn * (1 if i % 2 else -1); q = o + n * r_ * .18  # the tadpole: a round head and a tail that curls along the wall of its bead
    pearl(q + w * r_ * .30, r_ * .36, 'tad', 'spine', 6, 9); K.hard2([q + w * r_ * .30, q - w * r_ * .18 + RAX * r_ * .26, q - w * r_ * .52 + RAX * r_ * .02, q - w * r_ * .60 - RAX * r_ * .34], np.array([.30, .17, .10, .01]) * r_, 'tad', 'spine', False, n=9, seg=6)
# ------------------------------------------------------------------ the orchid: three sepals, two broad petals, a deep lip that holds rain, one white column
FC = V(.062, .590, -.110); FN = unit(V(.52, .48, .74)); FU = unit(V(-.10, 1, -.55) - FN * np.dot(V(-.10, 1, -.55), FN)); FX = np.cross(FU, FN); FL = np.stack([FX, FU, FN], 1); base, bn_ = onskin((.0, .60, -.105), (0, 1, 0), 0., ARB)
def petal(an, L, W, pw=.9, sh=.75, cup=.10, bend=-.10, ruf=.010, lift=.0, z0=0., pal='petal', r0=.010, tip=0., seed=0.):
    d = V(np.sin(rad(an)), np.cos(rad(an)), 0); s_ = V(d[1], -d[0], 0)
    def S(a, t):
        w = W * (np.sin(PI * np.clip(t, 0, 1) ** pw * .994 + .006) ** sh) * (1 - tip * t ** 6); y = r0 + L * t - .10 * L * (a * a) * t; z = z0 + lift * t * L + bend * L * t * t + cup * W * a * a * (1 - .5 * t) + ruf * np.sin(a * 7 + t * 9 + seed) * np.abs(a) ** 2 * t; q = d * y[..., None] + s_ * (a * w)[..., None] + V(0, 0, 1) * z[..., None]; return FC + q @ FL.T
    surf(S, .0032, pal, 'spine')
petal(4, .150, .058, 1.0, .72, .10, -.14, .006, z0=-.012, seed=1); petal(126, .145, .055, 1.0, .72, .10, -.16, .006, z0=-.012, seed=2); petal(-126, .145, .055, 1.0, .72, .10, -.16, .006, z0=-.012, seed=3)
petal(74, .165, .112, .74, .60, .06, -.10, .010, z0=-.004, seed=4); petal(-74, .165, .112, .74, .60, .06, -.10, .010, z0=-.004, seed=5)
petal(180, .098, .046, .72, .60, .50, -.10, .008, lift=.42, z0=.004, pal='lip', r0=.004, seed=6); petal(112, .058, .034, .74, .60, .60, .30, .004, lift=.75, z0=.004, pal='lip', seed=7); petal(-112, .058, .034, .74, .60, .60, .30, .004, lift=.75, z0=.004, pal='lip', seed=8)
F = lambda *q: FC + FL @ V(*q); K.hard2([F(0, .004, -.004), F(0, .010, .020), F(0, .002, .040), F(0, -.010, .046)], [.014, .0155, .014, .002], 'col', 'spine', False, n=14, seg=12)
# stem, two strap leaves, one closed bud
K.hard2([base - V(0, .03, 0), base + V(-.01, .045, -.03), F(0, -.045, -.060), F(0, 0, -.006)], [.020, .012, .010, .013], 'green', 'spine', False, n=18, seg=9); bp = [base - V(0, .02, .02), base + V(-.05, .070, -.060), base + V(-.115, .135, -.075), base + V(-.135, .180, -.050)]; K.hard2(bp, [.012, .0085, .0075, .0065], 'green', 'spine', False, n=16, seg=8); d = unit(bp[3] - bp[2]); K.hard2([bp[3] - d * .008, bp[3] + d * .018, bp[3] + d * .046, bp[3] + d * .074], [.007, .022, .021, .001], 'bud', 'spine', False, n=16, seg=12)
def strap(d, L, W, drop_):
    d = unit(V(*d)); s_ = unit(np.cross(d, V(0, 1, 0)))
    def S(a, t): w = W * np.sin(PI * np.clip(t, 0, 1) ** .72 * .97 + .05) ** .62; q = base[None, None] + d * (t * L)[..., None] + s_ * (a * w)[..., None]; q[..., 1] += .020 + .30 * L * np.sin(t * PI * .62) - drop_ * t ** 2.4 + .22 * w * np.abs(a); return q
    surf(S, .0042, 'green', 'spine', 13, 17)
strap((.62, 0, -.55), .215, .046, .060); strap((-.75, 0, -.35), .200, .044, .055)
# the roots run over the skin and hold on to it
def root(pts, r0, bone='spine', n=30):
    C = catmull([V(*p) for p in pts], 24); d = unit3(C - (RC + RAX * np.clip((C - RC) @ RAX, -.22, .22)[:, None])); q, n_ = onskins(C + d * .10, d, ARB); Q = q + n_ * r0 * .35
    K.hard2(Q, np.interp(np.linspace(0, 1, len(Q)), [0, .15, .8, 1], [1.15, 1, .62, .18]) * r0, 'root', bone, False, n=n, seg=8)
root([(.02, .46, -.09), (.06, .45, -.01), (.09, .43, .06), (.145, .39, .10), (.19, .34, .085)], .0115); root([(-.02, .46, -.09), (-.05, .45, .00), (-.11, .42, .06), (-.17, .37, .09)], .0110); root([(.0, .46, -.12), (.03, .44, -.21), (.075, .38, -.30), (.06, .30, -.385)], .0115); root([(-.01, .46, -.12), (-.06, .43, -.20), (-.10, .37, -.27), (-.085, .29, -.36)], .0105)
# nostrils
for sx in (1, -1): p, n = onskin(h(.070, .06, .50) * V(1, 1, 1) + V(0, .02, .03), (0, .35, 1)); pearl(p * V(sx, 1, 1) - n * V(sx, 1, 1) * .0030, .0068, 'nos', 'head', 5, 8)
# ------------------------------------------------------------------ paint
cob, deep, sky, yel, amb, ink = [hexc(q) for q in ('#1c4be8', '#10278f', '#4f9bff', '#ffc60a', '#f08c06', '#0f0d1c')]
smin = lambda a, b, k: (lambda g: lerp(b, a, g) - k * g * (1 - g))(np.clip(.5 + .5 * (b - a) / k, 0, 1))
AX_ = catmull([(0, .08, -.50), (0, .150, -.33), (0, .245, -.14), (0, .302, .04), (0, .390, .18), (0, .416, .34), (0, .411, .60)], 700); AXS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(AX_, axis=0), axis=1))]; AT = unit3(np.gradient(AX_, axis=0)); AK = cKDTree(AX_)
def flat(P):
    """The skin rolled flat: s from rump to snout, w from the middle of the back round to the side (signed)."""
    d, j = AK.query(P, workers=-1); r = P - AX_[j]; up = np.c_[np.zeros(len(P)), AT[j, 2], -AT[j, 1]]; return AXS[j] + (r * AT[j]).sum(1), np.arctan2(P[:, 0], (r * up).sum(1)) * np.minimum(np.linalg.norm(r, axis=1) + .01, .175)
# poured paint: how far down it reaches (width along the back), and the runs: (place, length, radius) for the right and the left side
WS = [0, .10, .22, .36, .50, .60, .70, .80, .92, 1.05, 1.3]; WW = [.02, .042, .058, .100, .120, .105, .075, .02, -.10, -.3, -.6]
RUNR = [(.262, .098, .017), (.335, .135, .015), (.415, .285, .026), (.500, .210, .018), (.585, .245, .021)]; RUNL = [(.245, .092, .015), (.315, .125, .018), (.392, .215, .018), (.465, .290, .024), (.560, .205, .017)]
DRR = [(.500, .262, .010), (.418, .345, .011), (.585, .300, .009)]; DRL = [(.466, .348, .011)]
def paint(P):
    s, w = flat(P); W = np.interp(s, WS, WW); o = np.full(len(P), 9.); aw = np.abs(w)
    for sg, runs, dr in ((1, RUNR, DRR), (-1, RUNL, DRL)):
        z = (w * sg) >= 0; d = np.where(s[z] < .15, np.hypot(s[z] - .15, aw[z]) - np.interp(.15, WS, WW), aw[z] - W[z]) - .008 * np.sin(s[z] * 21 + sg); a, b = s[z], aw[z]
        for x, l, r in runs: yy = np.clip(b, .03, l - r); q = np.hypot(a - x - .010 * np.sin(b * 26 + x * 40), b - yy) - r * (.72 + .28 * smooth(l - 3.2 * r, l - r, b)); d = smin(d, q, .045)
        for x, l, r in dr: d = np.minimum(d, np.hypot(a - x - .004, (b - l) * .82) - r)
        o[z] = d
    return o
SPL = [((.215, .295, -.275), .050), ((.262, .296, -.230), .040), ((.165, .272, -.312), .034), ((.235, .247, -.318), .021), ((.300, .208, -.265), .015)]  # the splash on the thigh
ta = lambda t, a, L=.16: (lambda d: (lambda u: (lambda w: lerp(L_[0], L_[1], t) + L * (w * np.cos(rad(a)) - u * np.sin(rad(a))))(np.cross(u, d) * np.sign(np.cross(u, d)[1])))(unit(np.cross(d, V(0, 1, 0))) * np.sign(np.cross(d, V(0, 1, 0))[0])))(unit(L_[1] - L_[0]))
RUNT = []
for t_, a1, r_ in ((.80, 78, .0135), (.56, 58, .0115)): c_ = lerp(L_[0], L_[1], t_); X = np.array([ta(t_, a) for a in np.linspace(0, a1, 16)]); RUNT.append((cKDTree(onskins(X, X - c_)[0]), r_))
SPA = [((.200, .280, .070), .028), ((.238, .246, .060), .021), ((.268, .206, .050), .012)]
DOT = []
for a, b_, r0, r1, T2, m in ((L_[0], L_[1], .010, .015, (.30, .62, .88), 3), (L_[1], L_[2], .015, .009, (.12, .36, .60, .82), 3), (L_[2], L_[3], .009, .007, (.25, .55, .85), 2), (A_[0], A_[1], .010, .011, (.45, .80), 2), (A_[1], A_[2], .012, .008, (.18, .45, .72), 3)):
    d = unit(b_ - a); u = unit(np.cross(d, V(0, 1, 0))); u = u if u[0] > 0 else -u; w = np.cross(d, u); w = w if w[1] > 0 else -w
    for i, t in enumerate(T2):
        for j in range(m): an = (j - (m - 1) / 2) * 1.05 + (.5 if i % 2 else 0) * .9; q = u * np.cos(an) + w * np.sin(an); DOT.append((*(lerp(a, b_, t) + q * .13), *q, lerp(r0, r1, t) * (1.15 if (i + j) % 2 else .80)))
for q in ((.170, .165, .135, .013), (.185, .205, .000, .009), (.150, .150, .020, .010), (.165, .150, -.12, .012), (.150, .185, -.13, .010), (.0, .425, .055, .0095), (.0, .385, .020, .0075), (.0, .372, .085, .0070), (.170, .185, .085, .010), (.165, .150, -.02, .013), (.150, .135, -.085, .009)): DOT.append((.36, q[1], q[2], 1, 0, 0, q[3]))
DOT = np.array(DOT); DOT = np.c_[onskins(DOT[:, :3], DOT[:, 3:6])[0], DOT[:, 6]]; PDS = np.array([q[1][0] for q in PADS]); PDD = np.array([q[1][1] for q in PADS])
onface = lambda x, z: onskins(K.hc + H * np.c_[x, 0 * x + .62, z + .20], np.tile(V(0, 1, .62), (len(x), 1)))[0]
RUNF = [(cKDTree(onface(np.linspace(x0, x1, 20), np.linspace(z0, z1, 20))), r_) for x0, z0, x1, z1, r_ in ((.120, .16, .158, .500, .0165), (.000, .20, -.002, .430, .0140), (-.120, .16, -.156, .430, .0130))]; DRF = onface(np.array([.166]), np.array([.600]))[0]
def _skin(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; em = np.zeros((n, 3)); big = noise3(P, 4., 3) - .5; hm = np.zeros(n); ro = np.full(n, .27)
    up = N[:, 1] + .7 * big; c = mix(hexc('#1f55f2'), hexc('#1230b8'), smooth(.10, .85, up)); c = mix(c, hexc('#122a9c'), smooth(-.10, -.80, N[:, 1] + .4 * big) * .7)  # dark on the back, bright on the flank, deep in the shade
    th_ = smooth(-.10, -.20, q[:, 1]) * smooth(-.35, .0, q[:, 2]); bel = np.clip(smooth(.25, -.45, N[:, 1] + .3 * big) * smooth(.160, .100, A[:, 0]) + th_, 0, 1); c = mix(c, mix(hexc('#2f8cf0'), hexc('#58c6ff'), smooth(-.1, .45, q[:, 2])), bel * .80)
    fbl = smooth(.006, .050, field(ARB, A)) * smooth(-.02, -.16, q[:, 1]); low = smooth(.20, .03, P[:, 1]) * fbl; c = mix(c, mix(hexc('#1a48dc'), hexc('#1b1c86'), low), .70 * fbl)
    kn = np.maximum.reduce([smooth(.075, .02, np.linalg.norm(A - p_, axis=1)) for p_ in (A_[1], A_[2], L_[1], L_[2], L_[3])]); c = mix(c, hexc('#4a34c8'), .38 * kn * (1 - low * .5)); mz_ = smooth(.34, .50, q[:, 2]) * smooth(-.09, .02, q[:, 1]); c = mix(c, hexc('#3f7dff'), .45 * mz_)
    gr = noise3(P, 190., 2); c = mix(c, hexc('#6fb4ff'), .14 * smooth(.45, .78, gr) * smooth(.75, .1, N[:, 1])); c = c * (1 + .10 * (gr - .5))[:, None]; hm += .0004 * gr  # the fine grain of wet skin
    # ink dots
    D, j = cKDTree(DOT[:, :3]).query(A, workers=-1); r = DOT[j, 3]; m = smooth(r + .0016, r - .0016, D * (1 + .10 * np.sin(np.arctan2(A[:, 1] - DOT[j, 1], A[:, 2] - DOT[j, 2]) * 3 + j))); c = mix(c, hexc('#4a86ff'), .5 * smooth(r + .008, r + .002, D)); c = mix(c, ink, m); hm -= .0008 * m
    # the paint: thick, with a round edge, a dark line where it lies on the blue, a deeper gold near the edge
    d = paint(P); fb = field(ARB, A); d = d + 34. * np.clip(fb, 0, .06) ** 2 * smooth(-.02, -.10, q[:, 2]); hd = kit.seg_d(Q, V(0, .30, -.34), V(0, .150, .215)); ht = np.clip((q[:, 2] + .34) / .555, 0, 1); hp_ = (hd[1] - lerp(.225, .160, ht) - .016 * np.sin(q[:, 2] * 17 + np.sign(q[:, 0]) * .9) * smooth(0, .1, Q[:, 0])) * H
    for C_, r_ in RUNF: dd, jj = C_.query(P, workers=-1); hp_ = smin(hp_, dd - r_ * (.74 + .26 * smooth(9, 18, jj)), .014)
    hp_ = np.minimum(hp_, np.linalg.norm(P - DRF, axis=1) - .0095); d = smin(d, hp_, .05); u = np.full(n, 9.)
    for L2 in (SPL, SPA):
        t = np.full(n, 9.)
        for p, r_ in L2: t = smin(t, np.linalg.norm(A - V(*p), axis=1) - r_, .022)
        if L2 is SPL:
            for C_, r_ in RUNT: dd, jj = C_.query(A, workers=-1); t = smin(t, dd - r_ * (.74 + .26 * smooth(7, 14, jj)), .016)
        u = np.minimum(u, t)
    eye = np.linalg.norm(Q - V(.298, .165, .120), axis=1); d = np.maximum(d, (.180 - eye) * .8 * H); lipz = (P[:, 1] - K.my(P)) / H; d = np.maximum(d, (.045 - lipz) * H * smooth(-.05, .05, q[:, 2]) - .5 * smooth(.04, -.10, q[:, 2]))
    D, j = cKDTree(PDS).query(A, workers=-1); u = np.minimum(u, D - .0365 + .003 * np.sin(np.arctan2(A[:, 0] - PDS[j, 0], A[:, 2] - PDS[j, 2]) * 3 + j * 2)); d = np.minimum(d, u)
    c = mix(c, ink, smooth(.0062, .0040, d)); pm = smooth(.0010, -.0010, d); yc = mix(amb, yel, smooth(-.001, -.017, d)); yc = yc * (1 - .26 * smooth(.1, -.7, N[:, 1]))[:, None]; D, j = cKDTree(PDS).query(A, workers=-1); o_ = A - PDS[j]; fw = (o_ * PDD[j]).sum(1); sd = np.linalg.norm(o_ * V(1, 0, 1) - fw[:, None] * PDD[j] * V(1, 0, 1), axis=1); on_ = smooth(.050, .044, D) * smooth(.1, .5, N[:, 1]); yc = mix(yc, amb, .75 * smooth(-.012, -.030, fw) * smooth(.05, .045, D)); yc = mix(yc, hexc('#a85a06'), .60 * on_ * smooth(.0026, .0010, sd) * smooth(-.030, -.016, fw) * smooth(.022, .010, fw)); c = mix(c, yc, pm); em = em + (yc * (.07 * pm)[:, None]); hm = hm * (1 - pm) + .0042 * np.sqrt(np.clip(-d / .012, 0, 1)); ro = lerp(ro, .30, pm)
    # round the eye: a dark, wet rim; the mouth line; the drum of the ear
    er = smooth(.222, .200, eye) * smooth(.150, .185, eye); c = mix(c, ink, .55 * er)
    ins = np.maximum(smooth(.016, .009, np.abs(lipz)) * smooth(.35, .7, np.abs(N[:, 1])), smooth(.0095, .0068, np.abs(lipz))) * smooth(.01, .05, q[:, 2]) * (q[:, 2] < K.mz[1]); c = mix(c, hexc('#1a0a1c'), ins); lip = smooth(.011, .004, np.abs(lipz)) * (q[:, 2] > .0) * (q[:, 2] < K.mz[1]) * (1 - ins); c = c * (1 - .65 * lip)[:, None]; c = mix(c, hexc('#7cb8ff'), .75 * smooth(.010, .004, np.abs(lipz - .024)) * smooth(.02, .10, q[:, 2]) * (N[:, 1] < .8))
    ea = np.linalg.norm((Q - V(.40, .02, -.13)) / V(1, 1, 1), axis=1); c = mix(c, hexc('#0f2170'), .75 * smooth(.050, .040, ea) * (Q[:, 0] > .3)); c = mix(c, hexc('#4a86ff'), .7 * smooth(.010, .004, np.abs(ea - .052)) * (Q[:, 0] > .3)); hm -= .0016 * smooth(.052, .040, ea) * (Q[:, 0] > .3)
    for e_ in K.dec: so = np.exp(-(np.linalg.norm(A - e_['o'], axis=1) / (e_['z'] * 1.05)) ** 4); c = c * (1 - .35 * so)[:, None]
    return c, hm, ro, em
_hard0 = K._hard
def _hard(k, P, sv, N, ed):
    c, h_, r, e_ = _hard0(k, P, sv, N, ed); nm = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = K.sidev
    for j in np.unique(i):
        z = i == j; a = nm[j]
        if a in ('petal', 'lip', 'green'):
            y = np.where(x[z] > 1.5, x[z] - 2, x[z]); u = t[z]; bk = x[z] > 1.5; vein = np.abs(((y * 4.2 * (1 - .35 * u) + .0) % 1) - .5) * 2
        if a == 'petal':
            q = ramp(['#c2348e', '#e36cc0', '#f2a2da', '#ffd9f1'], np.clip(u * .95 + .20 * y, 0, 1)); vn = smooth(.82, .98, vein) * smooth(.98, .55, u) * smooth(.02, .15, u); q = mix(q, hexc('#c23a94'), .55 * vn); q = mix(q, hexc('#fff0fa'), smooth(.86, .97, np.maximum(y, u * 1.0)) * .8); q = mix(q, hexc('#d070b4'), .55 * bk); c[z] = q; r[z] = .42; h_[z] = .0006 * vn
        elif a == 'lip': q = ramp(['#ffe14a', '#e8309a', '#a80f6c', '#7d0a58'], np.clip(u * 1.25 + .10 * y, 0, 1)); st_ = smooth(.80, .97, vein) * smooth(.45, .25, u); q = mix(q, hexc('#8a0c4a'), .8 * st_); q = mix(q, hexc('#ff9adb'), smooth(.88, .97, np.maximum(y, u))); c[z] = q; r[z] = .28
        elif a == 'green' and (x[z] > 0).any(): q = ramp(['#0d5a3e', '#1f9a66', '#35c98a', '#7fe8a8'], np.clip(u * .8 + .25 * (1 - y), 0, 1)); q = mix(q, hexc('#b4f7c4'), .8 * smooth(.06, .02, y)); q = mix(q, hexc('#8ff0b4'), .7 * smooth(.92, .97, y)); q = q * np.where(bk, .62, 1.)[:, None]; g = x[z] > 1e-9; c[z] = np.where(g[:, None], q, c[z]); r[z] = .30
    return c, h_, r, e_
K._skin, K._hard = _skin, _hard; K.alive = .05; K.shade = (.45, .42, .70)
# ------------------------------------------------------------------ the eye: gold leaf round a level pupil
_ep = hero.eye_paint
def eye_paint(x, y, shape, **k):
    ix, iy, ir = k['iris']; c, e_ = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0., 'edge': .085}); a_ = c[..., 3]; ins = smooth(.0, .12, e_.max(-1)); X, Y = (x - ix) / ir, (y - iy) / ir; r = np.hypot(X, Y); an = np.arctan2(Y, X)
    g = mix(hexc('#ffe27a'), hexc('#f2a81e'), smooth(.40, .80, r)); g = mix(g, hexc('#8a4a06'), smooth(.78, 1.02, r)); fl = .5 + .5 * np.sin(an * 46 + 3 * np.sin(an * 7) + r * 6); g = g * (1 - .20 * fl * smooth(.35, .55, r))[..., None]; g = g * (1 - .38 * smooth(.10, .75, Y))[..., None]
    px = np.abs(X) / k['slit']; py = np.abs(Y - .05 * X * X) / (k['tall'] * (1 - .20 * np.clip(px, 0, 1) ** 2)); pu = (px ** 2.6 + py ** 2.6) ** (1 / 2.6); g = mix(g, hexc('#fff0a8'), .85 * smooth(1.32, 1.16, pu)); g = mix(g, hexc(k['pupil']), smooth(1.05, .96, pu))
    hi = np.maximum(smooth(1.06, .90, np.hypot((X + .36) / .20, (Y - .40) / .17)), .60 * smooth(1.06, .90, np.hypot((X - .42) / .085, (Y + .40) / .075))); em = g * .16; g = mix(g, V(1, 1, 1), hi); em = mix(em, V(1, 1, 1) * .8, hi); q = mix(c[..., :3], g, ins); return np.dstack([q, a_]), em * ins[..., None]
hero.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512):
    p = _ey(iris, one, S); p['rough'] = .08; return p
K._eyes = _eyes
# ------------------------------------------------------------------ clear eggs
def glass(bn, bi, one, S):
    from PIL import Image
    v, n, uv, f, w, o = [], [], [], [], [], 0; nt, ns = 12, 18; t, a = np.linspace(0, PI, nt), np.linspace(0, 2 * PI, ns + 1)
    G = np.array([k for i in range(nt - 1) for j in range(ns) for k in ([i * (ns + 1) + j, (i + 1) * (ns + 1) + j, i * (ns + 1) + j + 1], [i * (ns + 1) + j + 1, (i + 1) * (ns + 1) + j, (i + 1) * (ns + 1) + j + 1])])
    for c_, r_, nn in GL: up = unit(V(.35, .75, .55)); X_ = unit(np.cross(up, nn)); Y_ = np.cross(nn, X_); T_, A2 = np.meshgrid(t, a, indexing='ij'); u = (nn * np.cos(T_)[..., None] + (X_ * np.cos(A2)[..., None] + Y_ * np.sin(A2)[..., None]) * np.sin(T_)[..., None]).reshape(-1, 3); p = c_ + u * r_; z = G[ns * 6]; g = G if np.cross(p[z[1]] - p[z[0]], p[z[2]] - p[z[0]]) @ u[z[0]] > 0 else G[:, ::-1]; v.append(p); n.append(u); uv.append(np.c_[(.5 + T_ / PI * .49 * np.cos(A2)).ravel(), (.5 - T_ / PI * .49 * np.sin(A2)).ravel()]); f.append(g + o); o += len(p); w.append(one(len(p), 'spine'))
    y, x = np.mgrid[0:S, 0:S] / (S - 1.) * 2 - 1; r = np.hypot(x, y) / .98; rim = smooth(.26, .52, r); hi = np.maximum(smooth(1.05, .85, np.hypot((x + .10) / .10, (y + .22) / .065)), .55 * smooth(1.05, .85, np.hypot((x - .17) / .045, (y - .20) / .035))); al_ = np.clip(.16 + .46 * rim + .8 * hi, 0, 1); col = mix(np.broadcast_to(hexc('#c8f6ff'), (S, S, 3)), hexc('#8fd8ff'), rim); col = mix(col, V(1, 1, 1), hi); em = Image.fromarray((srgb(col * (.10 + hi * .6)[..., None]).clip(0, 1) * 255).astype(np.uint8))
    return dict(name='glass', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray((np.dstack([srgb(col), al_]).clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA'), emit=em, rough=.06, blend=True)
K.extra = [glass]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [glass(bn, bi, one, 512)], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] == 'glass': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
K.pose = dict(chest=[-.02, .10, 0], head=[.03, .16, .05], faR=[-.667, -.10, 0], fbR=[.556, 0, 0], fcR=[.129, 0, .061], faL=[.409, .02, 0], fbL=[-.192, 0, 0], fcL=[-.197, 0, .006], baL=[-.031, .10, 0], bdL=[.031, 0, -.003])  # every pad flat on the ground, one hand forward
K.save(res=.0056, tris=88000, head_tex=1.5)
