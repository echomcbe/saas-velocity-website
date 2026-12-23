"""WATER 1, STAGE 1. PLESLING, the calf that will be Plesiora. The tools come from water_01.py, the body is its own.

Power: one drip of water that stands up on its head and never falls; rings run out from it over the forehead as if the head were a small pond.
ONE IDEA: the sea has only just found this child and sits on its head as one drop. Plesling can feel it, cannot see it, and holds very still so that it does not run away.
THE MARK that goes through all three stages: standing water. Here a drip whose tip already curls forward, at stage 2 a low wave along the crest, at stage 3 the great breaking wave.
WHAT IS STILL A CHILD: a head as wide as the chest, big wet eyes, a neck only a little too long, four thick paddles that slide apart, no teeth, no plates, only pale drops on the back.
RING: the rings of the pond on the forehead. SHAPE MOTIF: the drop. Big: the body. Medium: the drip. Small: the spots. OUTLINE: a round pup under an exclamation mark of water.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = open(os.path.join(HERE, 'water_01.py')).read().split('\n')
def take(a, b, *swap):
    """The lines of water_01.py from the one that starts with a up to the one that starts with b. swap: (old, new) in that text."""
    i = next(k for k, q in enumerate(SRC) if q.startswith(a)); j = next(k for k, q in enumerate(SRC) if k > i and q.startswith(b)); t = '\n'.join(SRC[i:j])
    for o, n in swap: assert o in t, o; t = t.replace(o, n)
    return '\n' * i + t
def use(*a): return compile(take(*a), 'water_01.py', 'exec')
exec(use('import sys', 'def iris'))
class Calf(Plesio):
    def _skin(s, P, N):
        """Wet skin with the net of sunlight that shallow water throws on every back."""
        c, hm, ro, em = Beast._skin(s, P, N); w = np.stack([noise3(P + o, 2.6, 2) for o in (0., 9.)], 1) - .5; Q = np.c_[P[:, 0] + .3 * w[:, 0], P[:, 1] * .45, P[:, 2] + .3 * w[:, 1]]
        l = smooth(.20, .0, cracks(Q, .150, 5, .5)[2]) ** 1.6 * smooth(.10, .75, N[:, 1]) * (1 - s.pe) * (1 - s.hd * .85); return mix(c, AQUA * .9 + FOAM * .25, l * .20), hm + s.rel, lerp(.46, .40, s.pe), em + s.em_
EYE_AT = (.05, .00, .80)
exec(use('def iris', 'EYE_AT', ('ix, iy, ir = .06, .02, .60', 'ix, iy, ir = EYE_AT'), ('pw = .232 * ir * np.clip(1 - (dy / (ir * .74)) ** 2, 0, 1) ** .62', 'pw = .50 * ir * np.sqrt(np.clip(1 - (dy / (ir * .60)) ** 2, 0, 1))'), ('(np.abs(dy) < ir * .74)', '(np.abs(dy) < ir * .60)'), ('pupil=(.235, .74)', 'pupil=(.50, .60)')))
hero.eye_paint = iris
K = Calf('water_01_s1'); K.lift = 0.; b = K.b; B = b.bone
# ================= the spine line, tail to nape: z, y, half width, half height. A drop lying on its belly
ST = np.array([(-.90, .330, .026, .034), (-.74, .262, .052, .056), (-.54, .222, .108, .098), (-.31, .246, .226, .198), (-.04, .284, .300, .258), (.19, .330, .276, .250), (.340, .440, .204, .206), (.408, .570, .156, .162), (.420, .690, .138, .144), (.452, .795, .136, .140)])
M_ = 1500; q_ = np.linspace(0, len(ST) - 1, M_); C = catmull(np.c_[np.zeros(len(ST)), ST[:, 1], ST[:, 0]], M_); CW, CH = PchipInterpolator(range(len(ST)), ST[:, 2])(q_), PchipInterpolator(range(len(ST)), ST[:, 3])(q_); CT = unit3(np.gradient(C, axis=0)); CU = np.c_[np.zeros(M_), CT[:, 2], -CT[:, 1]]; CS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; CT_ = cKDTree(C)
CHAIN = [('tail2', -9, -.68), ('tail1', -.68, -.48), ('hips', -.48, -.18), ('spine', -.18, .08), ('chest', .08, .30)]; NY = [.40, .50, .61, .71]; atz = lambda z: C[int(np.argmin(np.abs(C[:, 2] - z) + (C[:, 1] > .40) * 9))]; aty = lambda y: C[int(np.argmin(np.abs(C[:, 1] - y) + (C[:, 2] < .25) * 9))]
def boneof(j):
    z, y = C[j, 2], C[j, 1]
    return f'neck{max(0, sum(y > q for q in NY) - 1)}' if y > .40 and z > .2 else next((n for n, a, c in CHAIN if a <= z <= c), 'chest')
B('root', None, [0, 0, 0]); B('spine', 'root', atz(-.06)); B('chest', 'spine', atz(.12)); B('hips', 'spine', atz(-.22)); B('tail1', 'hips', atz(-.50)); B('tail2', 'tail1', atz(-.70))
for i, y in enumerate(NY): B(f'neck{i}', 'chest' if i == 0 else f'neck{i-1}', aty(y))
K.H = H = .92; K.hc = V(0, .970, .510); K.S, K.L = .5, .8; K.nb = aty(.38); K.nk = [C[-1]]; K.tail = [C[0], C[0] - V(0, 0, .2)]; K.nline, K.bline = C[-500:], C[::-1]; h = K.h
B('head', 'neck3', K.hc + V(0, -.10, -.10) * H); B('jaw', 'head', K.hc + V(0, -.09, .02) * H)
g_ = np.linspace(0, M_ - 1, 40).astype(int)
for a, c in zip(g_[:-1], g_[1:]): b.slab(boneof((a + c) // 2), C[a], C[c], CW[a], CW[c], CU[(a + c) // 2], float((CH[a] + CH[c]) / (CW[a] + CW[c])), .06)
b.cap('neck3', C[-1], h(0, -.04, -.04), .126, .140, .07); b.ell('chest', (0, .215, .20), (.190, .150, .200), .12); b.ell('hips', (.10, .200, -.26), (.120, .120, .160), .10)
b.ell('spine', (0, .165, -.04), (.215, .120, .30), .10)      # a full tummy
# ================= four paddles: round, thick, too big to walk on
exec(use('def flipper', '# ---- colour of the sails')); exec(use('def sailpaint', 'FL, FS ='))
SRC_ = K.sail; K.sail = lambda R, pal, bone, **k: SRC_(R, pal, bone, **{**k, 'th': .017, 'rb': .010, 'sc': .10, 'K_': 4, 'T_': 14, 'bead': 0})
FL, FS = flipper('f', 'chest', [(.145, .255, .300), (.300, .215, .400), (.450, .150, .400), (.575, .090, .300), (.640, .055, .160)], [(.170, .215, .060), (.310, .180, .030), (.440, .125, .010), (.560, .080, .010), (.640, .052, .090)], [.090, .085, .078, .070, .052, .034, .012], 6, 'sailF')
RL, RS = flipper('b', 'hips', [(.120, .200, -.230), (.260, .165, -.200), (.390, .110, -.260), (.480, .065, -.380), (.520, .045, -.490)], [(.110, .175, -.420), (.230, .140, -.460), (.340, .095, -.520), (.430, .060, -.560), (.500, .042, -.550)], [.078, .074, .066, .058, .044, .028, .010], 5, 'sailB'); K.sail = SRC_
K.pals['sailF']['fn'] = sailpaint(5, 1.); K.pals['sailB']['fn'] = sailpaint(4, 1.)
# ================= head: round skull, chubby cheeks, a short soft nose, a smile that goes up at the ends
e_, c_ = K._e, K._c
e_('head', (0, .035, -.020), (.232, .212, .232), .06); e_('head', (.128, -.062, .060), (.106, .098, .130), .09); e_('head', (0, -.040, .190), (.122, .086, .140), .09); e_('head', (0, -.034, .286), (.074, .054, .056), .05); e_('head', (.090, .118, .110), (.080, .040, .080), .07)
e_('jaw', (0, -.120, .130), (.118, .050, .150), .06); e_('jaw', (0, -.108, .245), (.066, .034, .056), .04)
for q in ((.029, -.012, .322),): K.b.cut('head', h(*q), np.array([.0085, .0065, .014]) * H, .010 * H, rot(20, -16, 0))
K.nz = .33; K.nos = []; K.mouth(-.094, .058, .330, .0056, .16, 14.)
AT, LK = V(.142, .040, .150), unit(V(.70, .10, .70)); b.ell('head', h(*(AT - LK * .078)), np.array([.110, .110, .110]) * H, .018 * H)      # the eyeball is a real ball under the skin
EYES['pup'] = [(-1.00, -.12), (-.74, .44), (-.22, .74), (.38, .76), (.86, .42), (1.02, -.08), (.66, -.60), (.04, -.80), (-.62, -.62)]
K.look('pup', at=tuple(AT), look=tuple(LK), size=.104, top='#0a7486', low='#a6fbee', slit=.5, tall=.6, tilt=4, lid=0, lash='#021219', pupil='#021016', glow=.55)
E_ = K.dec[-1]; tp = E_['shape'][:int(np.argmax(E_['shape'][:, 0])) + 1]; tc = catmull(np.c_[tp, tp[:, 0] * 0], 17)[:, :2] + V(0, .10); tq = K.drop(b.arrays(), E_['o'] + (E_['u'] * tc[:, :1] + E_['v'] * tc[:, 1:]) * E_['z'], E_['d']); tr = np.interp(np.linspace(0, 1, 17), [0, .25, .6, 1], [.003, .0095, .0125, .004]) * H
for i in range(1, 16): b.cap('head', tq[i] - E_['d'] * tr[i] * .3, tq[i + 1] - E_['d'] * tr[i + 1] * .3, tr[i], tr[i + 1], .014 * H)      # a soft upper lid that is part of the skin
K.freeze()
# ================= a little fan at the end of the tail, one bud of the gill plumes behind each cheek
fo = C[0]; F_ = []
for i in range(6): f = i / 5; a = np.radians(lerp(-50, 62, f)); j = int(np.searchsorted(CS, np.interp(f, [0, .42, 1], [.13, .0, .20]))); ft, fu = -CT[j], CU[j]; o = C[j] + fu * np.interp(f, [0, .42, 1], [-1, 0, 1]) * CH[j] * .5; d = unit(ft * np.cos(a) + fu * np.sin(a)); L_ = np.interp(f, [0, .3, .75, 1], [.15, .20, .235, .18]); F_.append([o - d * .02, o + d * L_ * .4, o + d * L_ * .75, o + d * L_ + V(0, .02, 0)])
K.sail(F_, 'fan', 'tail2', False, 4, 13, th=.016, rb=.007, sc=.12); K.pals['fan']['fn'] = sailpaint(5)
exec(use('def plumepaint', 'plume(['))
def bud(y0, y1, z1, L_): return [h(.150, y0, -.050), h(.205, lerp(y0, y1, .5), lerp(-.10, z1, .5)), h(.238, y1, z1)]
K.pal('plume', ['#0f5a69']); K.sail([bud(.078, .165, -.235, 1), bud(.045, .080, -.285, 1), bud(.005, -.010, -.270, 1), bud(-.030, -.075, -.215, 1)], 'plume', 'head', True, 4, 12, th=.013, rb=.006, sc=.14); K.pals['plume']['fn'] = plumepaint(3)
# ================= the drip: see-through water with a picture of its own
WAT = []; WS = (512, 1024); BAND = dict(drip=(4, 300), crown=(308, 420), rip=(428, 504)); B('veilT', 'head', h(0, .245, .020)); B('orb0', 'head', h(0, .245, .020)); B('perch', 'root', V(0, 0, 0))
exec(use('def grid_', 'B(\'veilR\'')); TOP = K.hit(h(0, .02, .030), V(0, 1, 0), .6)[0]; UPH = V(0, 1, 0)
def lathe(P, R, band, bone, m=33):
    """A round body of water along a path: P points, R radii."""
    n = len(P); T = unit3(np.gradient(P, axis=0)); X_ = np.tile(V(1, 0, 0), (n, 1)); Y_ = np.cross(T, X_); a = np.linspace(0, TAU, m); d = X_[:, None] * np.cos(a)[None, :, None] + Y_[:, None] * np.sin(a)[None, :, None]; v = (P[:, None] + d * R[:, None, None]).reshape(-1, 3); f = grid_(n, m)
    g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * d.reshape(-1, 3)[f[:, 0]]).sum() > 0 else f[:, ::-1]; addw(v, f, np.repeat(np.linspace(0, 1, n), m), np.tile(np.linspace(0, 1, m), n), band, (bone, None))
s_ = np.linspace(0, 1, 34); DP = catmull([TOP + V(0, y, z) * H for y, z in ((-.030, .0), (.022, .0), (.068, -.006), (.118, -.010), (.172, -.004), (.222, .018), (.246, .058))], 34); DR = np.interp(s_, [0, .08, .20, .34, .48, .62, .78, .92, 1], [.100, .052, .030, .052, .074, .066, .036, .012, .0015]) * H; DR = np.convolve(np.r_[DR[:1], DR, DR[-1:]], [.25, .5, .25], 'valid'); lathe(DP, DR, 'drip', 'veilT')
o_ = TOP + V(0, .330, .085) * H; t_ = np.linspace(0, 1, 15); lathe(o_ + np.c_[t_ * 0, (t_ - .42) * .072, t_ * 0] * H, .023 * H * np.sin(np.pi * t_ ** 1.35) ** .8 + .0004, 'drip', 'orb0', 19)      # and one drop that has already let go and stays where it is
def rings(c, rr, bone, sx=1.):
    for r0, w in (): m = 60;      # ripples: drawn by the game
       # a = np.linspace(0, TAU, m); r = np.array([r0 - w, r0, r0 + w]); v = np.stack([c[0] + np.outer(np.sin(a), r) * sx, np.full((m, 3), .008), c[2] + np.outer(np.cos(a), r)], -1).reshape(-1, 3); addw(v, turned(v, grid_(m, 3), V(0, 1, 0)), np.repeat(np.linspace(0, 1, m), 3), np.tile([0, .5, 1.], m), 'rip', (bone, None))
rings(V(0, 0, -.02), ((.50, .045), (.72, .036)), 'perch')
def waterimage():
    H_, W_ = WS; C_, AL, EM = np.zeros((H_, W_, 3)), np.zeros((H_, W_)), np.zeros((H_, W_, 3)); im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8)
    def co(b_): r0, r1 = BAND[b_]; q, t = np.meshgrid(np.clip((np.arange(r1 - r0) - 2) / (r1 - r0 - 4), 0, 1), np.clip((np.arange(W_) / (W_ - 1) - .004) / .992, 0, 1), indexing='ij'); return t.ravel(), q.ravel()
    def put(b_, c, al, e): r0, r1 = BAND[b_]; C_[r0:r1], AL[r0:r1], EM[r0:r1] = c.reshape(r1 - r0, W_, 3), al.reshape(r1 - r0, W_), e.reshape(r1 - r0, W_, 3)
    t, q = co('drip'); a = q * TAU; cs, sn = np.cos(a), np.sin(a); n1 = noise3(np.c_[cs * .8, t * 3, sn * .8], 1.6, 3) - .5; c = ramp([DEEP, TEAL, SEA, AQUA, FOAM], np.clip(.18 + .72 * t + .5 * n1, 0, 1)); hi = np.exp(-(((q - .60 + .05 * np.sin(t * 5)) / .040) ** 2)) * smooth(.25, .34, t) * smooth(.74, .62, t); hi2 = np.exp(-(((q - .17) / .026) ** 2)) * smooth(.30, .40, t) * smooth(.66, .54, t) * .6; ln = smooth(.10, .02, np.abs(((t * 5.5 + .35 * n1) % 1) - .5)) * smooth(.40, .10, t) * .7; tip = smooth(.80, .92, t); w = np.clip(hi + hi2 + ln + tip * .8, 0, 1); c = mix(c, PEARL, w); al = np.clip(.50 + .25 * n1 + .16 * smooth(.3, .0, t) + .45 * w, .3, .96) * smooth(0, .05, t); put('drip', c, al, c * (.16 + .30 * w)[:, None])
    t, q = co('rip'); d = np.abs(q - .5) * 2; al = smooth(1., .0, d) ** 1.6 * np.clip(.55 + 1.1 * (noise3(np.c_[np.sin(t * TAU) * 2.2, np.cos(t * TAU) * 2.2, t * 0], 1., 3) - .5), .1, .9); put('rip', 0 * np.repeat(t[:, None], 3, 1) + FOAM, al, mix(AQUA, LIGHT, .5) * (al * .35)[:, None])
    return Image.fromarray(np.dstack([im(srgb(C_)), im(AL)]), 'RGBA'), Image.fromarray(im(srgb(EM)))
exec(use('def withwater', 'WG0 = kit')); WG0 = kit.write_glb
exec(compile("def bend(path, bones, parts, **k):\n    bi = {q[0]: i for i, q in enumerate(bones)}; v, w = parts[0]['v'], parts[0]['w'].copy()\n" + take("    # shoulders and hips", "    ii = [bi[f'wave", ('far < .40', 'far < .26'), ('.045', '.028')).lstrip('\n') + "\n    parts[0]['w'] = w; withwater(path, bones, parts, **k)\n", 'bend', 'exec')); kit.write_glb = bend
# ================= paint: teal above, pearl below, a border of small round waves, pale drops on the back, a pond on the forehead
SP = np.array([(.10, .52, .02, .021), (.155, .47, -.10, .016), (.04, .505, -.16, .024), (.19, .44, .10, .014), (.115, .455, -.24, .017), (.03, .415, -.33, .015), (.215, .40, -.05, .012), (.06, .55, .16, .015), (.09, .37, -.42, .012), (.075, .72, .315, .013), (.05, .62, .28, .016), (.045, .84, .335, .011)])      # x, y, z, radius
def coat(A, N, q, P):
    d, j = CT_.query(A, workers=-1); D = A - C[j]; a = np.arctan2(A[:, 0] / CW[j], (D * CU[j]).sum(1) / CH[j]); s = CS[j]; x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; hd = smooth(-.18, -.02, y + .35 * z) * smooth(.75, .85, A[:, 1]); arm = smooth(.215, .285, x * H) * (A[:, 1] < .5); n1 = noise3(P, 3.2, 3) - .5
    c = mix(DEEP, TEAL, smooth(.0, .8, a + n1 * .6)); c = mix(c, SEA, smooth(.6, 1.6, a + n1 * .5) * .75); ph = (s * 6.2) % 1; wv = (1 - np.sin(np.pi * ph)) ** .9; fd = smooth(.10, .30, s) * smooth(CS[-1], CS[-1] - .25, s); ed = 1.96 - .36 * wv * fd
    yb = np.interp(z, [-.2, -.06, .02, .06, .33, .45], [-.090, -.066, -.056, -.059, -.128, -.150])      # the colour ends at the lip, so the lip is the smile; sd = lerp((ed - a) * .19, (y - yb) * H, smooth(.4, .6, hd)); pe = smooth(.005, -.005, sd) * (1 - arm); pc = mix(X('#fbf3e2'), X('#bfe6e0'), smooth(2.75, 1.95, a) * .6 * (1 - hd)); pc = mix(pc, X('#f6d9cb'), smooth(.35, .75, noise3(P, 2.2, 2)) * .35); c = mix(c, pc, pe)
    ln = smooth(.0078, .0038, np.abs(sd - .017)) * (1 - arm); c = mix(c, AQUA, ln * .85); ln2 = smooth(.0044, .0018, np.abs(sd - .034)) * (1 - arm) * (1 - hd); c = mix(c, AQUA, ln2 * .5); rel = .0016 * ln
    for p in SP: r = np.linalg.norm((A - p[:3]) * V(1, .8, .9), axis=1); g = smooth(p[3] * 1.12, p[3] * .86, r) * (1 - pe) * (1 - arm); c = mix(c, mix(SEA, AQUA, smooth(p[3], 0, r) * .5 + .3), g * .85); rel = rel + .0012 * g
    # the pond: rings that run out from the foot of the drip
    o = (TOP - K.hc) / H; r = np.linalg.norm((q - o) * V(1, 1.2, 1), axis=1); em = np.zeros((len(P), 3)); up = smooth(.05, .14, y)
    for r0, w0, k_ in ((.098, .0085, 1.), (.142, .0068, .8), (.190, .0052, .55), (.240, .0040, .32)): g = smooth(w0, w0 * .45, np.abs(r - r0 - .004 * np.sin(np.arctan2(q[:, 0], z - o[2]) * 3 + r0 * 40))) * k_ * up; c = mix(c, mix(AQUA, FOAM, .55), g); em += LIGHT * (g * .30)[:, None]; rel = rel + .0022 * g
    pool = smooth(.105, .06, r) * up; c = mix(c, SEA, pool * .7); bl = np.exp(-(np.linalg.norm((q * V(1, 1, 1) - V(.168, -.062, .165)) / V(.05, .036, .06), axis=1)) ** 2); c = mix(c, X('#f2a79c'), bl * .42)      # cheeks
    ac = mix(DEEP, TEAL, .6) * (1 + .3 * n1)[:, None]; ac = mix(ac, PEARL, smooth(-.25, -.60, N[:, 1])); c = mix(c, ac, arm); K.hd, K.pe, K.rel, K.em_ = hd, pe, rel, em; return np.ones(len(P)), c, 0.
K.coat('#0a3a48', '#0f5a69', '#f4f0e2', 'slick', .05, relief=.5, tone=.06, bellyw=.5, mouthc='#5a2a34', rough=.5, marks=[coat])
K.pose = dict(neck0=[.02, -.05, .05], neck1=[-.04, -.08, .05], neck2=[-.05, -.06, .04], head=[-.06, .10, .13], faR=[.05, -.10, .42], fbR=[0, 0, .20], fcR=[0, 0, .16], faL=[.0, .12, .02], hips=[0, -.16, 0], tail1=[-.10, -.46, 0], tail2=[-.16, -.52, .12], jaw=[0, 0, 0])
from wonder import wonder
wonder(K, trace='ripples', power=tuple(TOP + V(0, .12, .0) * H), reach=.22)
K.save(res=.0048, tris=30000)
