"""WATER 3. OCTORACLE the octopus, the Thinker in the Den: it has read the currents for so long that the sea now tells it things first.

ONE IDEA: it sees with its rings. Every turquoise ring on its skin is a quiet eye, the largest one sits on its forehead, and between two arms it keeps a small
whirlpool turning and reads it the way an oracle reads a bowl of water.
REAL ANIMAL: soft mantle over a narrow neck, eyes raised on the sides of the head, level bar pupils, skin between the arm roots, two clean rows of suckers,
the blue rings of the blue-ringed octopus, the bipedal walk on the back arms. The mantle is drawn out half as tall again, into a hood.
WHY WATER: a den keeper of the sea floor; plum above and coral below is the colouring of a reef at dusk.
RING: the whirlpool itself, a turning ring of water with an open eye, held by nothing but the tips of the two front arms.
MOTIF: the whirl. Big: the whirlpool. Medium: the painted swirl on the hood and the curl at the end of every arm. Small: the rings on the skin.
CROWN: living coral rooted along the brim of the hood, the reef it has sat still on for longer than coral needs to grow.
POSE: standing on four arms at the mouth of its den, two tips turning the water, one arm folded to its cheek in thought, one opening towards you.
"""
import sys, os, io, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plans import *
import kit, hero
from eyes import alive
from scipy.spatial import cKDTree as KD
GLOW = '#38d0c8'; X = hexc; TAU = 6.283185
DUSK, PLUM, WINE, CORAL, ROSE, PEACH, CREAM, TURQ, DEEP = [X(q) for q in ('#2b1338', '#5c2866', '#96324f', '#e2574a', '#f58a70', '#ffd9c9', '#fff2e6', '#38d0c8', '#0e4f63')]
from scipy.interpolate import PchipInterpolator as PI
class Octo(Beast):
    def _pal(s, p, t, x, P, N, wob=0.): return p['fn'](t, x, P, N) if p.get('fn') else super()._pal(p, t, x, P, N, wob)
    def _skin(s, P, N): c, hm, ro, em = super()._skin(P, N); return c, hm + s.rel, np.where(s.cut > .5, .42, ro), em + s.lit
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e
K = Octo('water_03'); K.lift = 0.; K.alive = .5; K.shade = (.80, .50, .58); b = K.b; B = b.bone
K.H = H = 1.0; K.hc = V(0, 1.02, .02); K.S, K.L = 1.2, 1.; K.nk = [V(0, .80, 0)]; K.nb = V(0, .7, 0); K.tail = [V(0, .6, -.2)] * 2; h = K.h
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .66, 0)); B('head', 'hips', V(0, .84, 0)); B('mant1', 'head', V(0, 1.22, -.03)); B('mant2', 'mant1', V(0, 1.62, -.14)); B('whirl', 'hips', V(0, .74, .78))
# ------------------------------------------------ the hood: a tall soft mantle over a narrow neck
b.ell('hips', (0, .690, 0), (.265, .185, .265), .10); b.ell('head', (0, .985, .020), (.292, .235, .272), .12)
MP = catmull([V(*q) for q in ((0, 1.10, -.010), (0, 1.33, -.040), (0, 1.58, -.075), (0, 1.83, -.140), (0, 2.05, -.250), (0, 2.19, -.400), (0, 2.18, -.560))], 25); MR = PI(np.linspace(0, 1, 7), [.245, .292, .300, .236, .148, .074, .018])(np.linspace(0, 1, 25))
for i in range(24): b.cap('head' if MP[i][1] < 1.22 else 'mant1' if MP[i][1] < 1.62 else 'mant2', MP[i], MP[i + 1], MR[i], MR[i + 1], .06)
b.ell('head', (.225, 1.045, .185), (.112, .108, .112), .06)                               # the eyes stand out from the head
b.ell('head', (.150, .900, .185), (.110, .075, .090), .08)                                # soft cheeks
# ------------------------------------------------ eight arms, one gesture each: two turn the water, two speak, four carry
class Arm:
    def __init__(s, pts, rad, under, end=None, n=57):
        P = catmull([V(*q) for q in pts], 400); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; f = np.linspace(0, L[-1], n); s.P = np.stack([np.interp(f, L, P[:, i]) for i in range(3)], 1); s.len = L[-1]; s.R = PI(np.linspace(0, 1, len(rad)), rad)(np.linspace(0, 1, n)); s.T = unit3(np.gradient(s.P, axis=0)); s.U = carry(s.T, V(*under), None if end is None else V(*end))
def carry(T, u0, end=None):
    """A frame that travels down the arm without twisting, then twists evenly so that the suckers look at `end` at the tip."""
    u = unit(u0 - T[0] * (T[0] @ u0)); U = [u]
    for a, c in zip(T[:-1], T[1:]): x = np.cross(a, c); s = np.linalg.norm(x); u = u if s < 1e-9 else turn(u, x / s, np.arctan2(s, a @ c)); u = unit(u - c * (u @ c)); U.append(u)
    U = np.array(U)
    if end is not None: e = unit(end - T[-1] * (end @ T[-1])); g = np.arctan2(np.cross(U[-1], e) @ T[-1], U[-1] @ e); U = np.array([turn(q, t, g * f) for q, t, f in zip(U, T, np.linspace(0, 1, len(U)) ** 1.3)])
    return U
turn = lambda v, k, a: v * np.cos(a) + np.cross(k, v) * np.sin(a) + k * (k @ v) * (1 - np.cos(a))
NB = 9; WC = V(0, .745, .800)
ARM = dict(ta=Arm([(.085, .660, .185), (.235, .560, .400), (.440, .505, .590), (.545, .590, .790), (.440, .700, .930), (.300, .715, .930), (.215, .700, .860)], [.112, .104, .082, .060, .043, .028, .012], (-.9, -.45, .1)),
           tb=Arm([(.185, .680, .080), (.460, .575, .210), (.760, .620, .300), (.950, .820, .310), (1.010, 1.070, .260), (1.130, 1.230, .230), (1.280, 1.180, .230), (1.295, 1.055, .240), (1.205, 1.030, .245)], [.112, .108, .090, .070, .054, .041, .030, .020, .010], (0, -1, 0)),
           tc=Arm([(.185, .660, -.080), (.460, .390, -.120), (.720, .145, -.050), (1.020, .078, .110), (1.270, .062, .350), (1.330, .050, .620), (1.190, .040, .800), (1.035, .032, .745), (1.045, .026, .640)], [.118, .114, .098, .078, .061, .046, .034, .022, .010], (-.2, -1, 0)),
           td=Arm([(.080, .660, -.190), (.240, .370, -.450), (.420, .130, -.690), (.700, .072, -.910), (1.010, .058, -.980), (1.235, .046, -.850), (1.235, .036, -.660), (1.105, .028, -.610), (1.060, .022, -.690)], [.118, .112, .094, .074, .057, .042, .030, .019, .009], (0, -1, .2)))
for n, a in ARM.items():
    par = 'hips'; J = np.linspace(0, 56, NB + 1).astype(int); a.J = J
    for i in range(NB): K.pair(n + 'abcdefghi'[i], par, a.P[J[i]]); par = n + 'abcdefghi'[i]
    for i in range(56): b.cap(n + 'abcdefghi'[min(NB - 1, i * NB // 56)] + 'R', a.P[i], a.P[i + 1], a.R[i], a.R[i + 1], .05 if i < 7 else min(.012, .22 * a.R[i]))
# the robe: skin hung between the arm roots
for p, q in (('ta', 'tb'), ('tb', 'tc'), ('tc', 'td')):
    for i, r, k in [(i, .064 - .0022 * i, .080) for i in range(3, 17)]: m = (ARM[p].P[i] + ARM[q].P[i]) / 2 * V(.93, 1, .93) + V(0, .02, 0); [b.cap('hips', c.P[i], m, r * .9, r * .8, k) for c in (ARM[p], ARM[q])]
for n in ('ta', 'td'):
    for i, r, k in [(i, max(.036, .064 - .0024 * i), .085) for i in range(3, 16)]: p = ARM[n].P[i]; b.cap('hips', p, V(0, p[1] + .015, p[2] * .93), r * .9, r * .7, k)
# ------------------------------------------------ the brim of the hood, heavy lids, soft brows
BR = catmull([V(*q) for q in ((0, 1.285, .310), (.120, 1.272, .290), (.225, 1.225, .215), (.300, 1.150, .100), (.320, 1.040, -.020), (.285, .930, -.110), (.210, .840, -.170))], 25); BD = unit3(BR - V(0, 1.08, -.02)); BP = (lambda A_: np.array([K.drop(A_, BR[i:i + 1], BD[i])[0] for i in range(25)]))(b.arrays())
for i in range(24): r0, r1 = [.036 * np.interp(q / 24, [0, .5, 1], [1.05, 1., .35]) for q in (i, i + 1)]; b.cap('head', BP[i] - BD[i] * r0 * .25, BP[i + 1] - BD[i + 1] * r1 * .25, r0, r1, .035)
EYE = [(-.90, .00), (-.70, .40), (-.26, .60), (.26, .61), (.70, .42), (.92, .00), (.72, -.46), (.26, -.70), (-.26, -.70), (-.70, -.45)]
K.nz = .30; K.nos = []; K.decal((.262, .028, .262), (.52, .03, .85), .108, EYE, -5, 0, dict(top='#c9782a', low='#ffe2a0', pupil='#0d0608', lash='#0c0608', slit=.22, tall=.8, iris=(.1, .02, .62), glow=.5, white=None))
E_ = K.dec[-1]
def lid(pts, off, rad, sink, k):
    t = catmull(np.c_[np.array(pts, float), np.zeros(len(pts))], 15)[:, :2] + V(0, off); q = K.drop(b.arrays(), E_['o'] + (E_['u'] * t[:, :1] + E_['v'] * t[:, 1:]) * E_['z'], E_['d']); r = PI(np.linspace(0, 1, len(rad)), rad)(np.linspace(0, 1, 15))
    for i in range(14): b.cap('head', q[i] - E_['d'] * r[i] * sink, q[i + 1] - E_['d'] * r[i + 1] * sink, r[i], r[i + 1], k)
lid([(-1.02, .06), (-.72, .50), (-.26, .72), (.26, .73), (.72, .52), (1.04, .06)], .05, [.004, .013, .016, .013, .004], .50, .024); lid([(1.02, -.10), (.74, -.60), (.0, -.88), (-.74, -.58), (-1.0, -.10)], -.04, [.003, .009, .011, .009, .003], .55, .024)
FLAG = []
for e_, h_, r_ in ((( .10, 1.02), .098, .0165), ((-.52, .92), .052, .0115), ((.70, .84), .064, .0125)):      # raised skin flags above each eye: octopuses lift them when they listen
    o_ = K.drop(b.arrays(), (E_['o'] + (E_['u'] * e_[0] + E_['v'] * e_[1]) * E_['z'])[None], E_['d'])[0]; q_ = catmull([o_ - V(0, .010, 0), o_ + V(.10, .50, .12) * h_, o_ + V(.34, .86, .05) * h_, o_ + V(.72, .98, -.10) * h_], 9); FLAG.append(q_)
    for i in range(8): b.cap('head', q_[i], q_[i + 1], r_ * (1 - .11 * i), r_ * (1 - .11 * (i + 1)), .022 if i < 2 else .006)
# ------------------------------------------------ the crown: living coral that grew out of the brim, thick at the root, forked, pale at the growing tips
rg = np.random.default_rng(11); COR = []
def coral(p, d, L_, r, depth, side, t0, out):
    """One bent branch, then its forks. Every joint is a smooth union, so the coral is one piece with the brim."""
    d = unit(d); q = [p]; e = d; ns = 4; bend = side * rg.uniform(-.10, .10) * (abs(p[0]) > 1e-6 or abs(d[0]) > 1e-6)
    for i in range(ns): e = unit(e + V(0, .10, 0) + bend); q.append(q[-1] + e * L_ / ns)
    t1 = t0 + (1 - t0) * (.42 if depth < 2 else 1.); r1 = r * (.80 if depth < 2 else .70)
    for i in range(ns): f0, f1 = i / ns, (i + 1) / ns; b.cap('head', q[i], q[i + 1], lerp(r, r1, f0), lerp(r, r1, f1), .030 if depth == 0 and i == 0 else .010); [COR.append((*lerp(q[i], q[i + 1], u), lerp(r, r1, lerp(f0, f1, u)), lerp(t0, t1, lerp(f0, f1, u)))) for u in (0., .5, 1.)]
    if depth == 2: return
    mid = abs(p[0]) < 1e-6
    for a in ((0., .60) if mid else (-.52, .46) if depth == 0 else (-.44, .50)): u = rg.uniform(.88, 1.12); coral(q[-1] - e * r1 * .4, e * np.cos(a * u) + side * np.sin(a * u) + out * rg.uniform(.06, .38), L_ * rg.uniform(.66, .88), r1 * .92, depth + 1, side, t1, out)
for f, L_, r in ((0, .180, .026), (.140, .150, .024), (.270, .120, .021), (.385, .086, .018), (.485, .054, .0145)): j = int(f * 24); p, o = BP[j], BD[j]; sd = V(1, 0, 0) if f == 0 else unit(np.cross(V(0, 1, 0), o)); coral(p - o * .005, o * .64 + V(0, 1, 0) + V(.22 * (f > 0), 0, 0), L_ * rg.uniform(.92, 1.10), r, 0, sd, 0., unit(o * V(1, .3, 1)))
COR = np.array(COR); CK = KD(COR[:, :3])
K.freeze()
# ------------------------------------------------ suckers: two clean rows that shrink towards the tip
K.pal('sucker', ['#ffd9c9'])
def cups(n, a):
    prof = np.array([(.90, -.40, 0.), (1.0, .14, .22), (.78, .34, .45), (.40, .13, .78), (.0, .05, 1.)]); by = {}; fr = np.linspace(0, 1, 57); s, j_ = .115 * a.len, 0
    while True:
        f = s / a.len; r = float(np.interp(f, fr, a.R)); rs = .33 * r + .0012
        if f > .975 or rs < .0042: break
        P, T, U = [np.array([np.interp(f, fr, Q[:, i]) for i in range(3)]) for Q in (a.P, a.T, a.U)]; T = unit(T); U = unit(U - T * (T @ U)); S = np.cross(T, U); sg = 1 if j_ % 2 else -1; o = unit(U * np.cos(.52) + S * sg * np.sin(.52)); e1, e2 = T, np.cross(o, T); m = 9 if rs > .018 else 8 if rs > .010 else 6; an = np.arange(m) / m * TAU; c = P + o * r * 1.015; grow = smooth(.10, .20, f) * .35 + .65; rs *= grow
        v = np.concatenate([c + o * z * rs + (e1 * np.cos(an)[:, None] + e2 * np.sin(an)[:, None]) * q * rs for q, z, _ in prof[:-1]] + [(c + o * prof[-1][1] * rs)[None]]); k = len(prof) - 1; F = [[i * m + q, i * m + (q + 1) % m, (i + 1) * m + q] for i in range(k - 1) for q in range(m)] + [[i * m + (q + 1) % m, (i + 1) * m + (q + 1) % m, (i + 1) * m + q] for i in range(k - 1) for q in range(m)] + [[(k - 1) * m + q, (k - 1) * m + (q + 1) % m, k * m] for q in range(m)]; F = np.array(F); g = np.cross(v[F[0, 1]] - v[F[0, 0]], v[F[0, 2]] - v[F[0, 0]]); F = F if g @ (e1 * np.cos(an[0]) + e2 * np.sin(an[0])) > 0 else F[:, ::-1]
        by.setdefault(min(NB - 1, int(f * NB)), []).append((v, F, np.r_[np.repeat(prof[:-1, 2], m), 1.], np.full(len(v), f))); s += rs * 1.20 / grow; j_ += 1
    for i, q in by.items():
        o_ = np.cumsum([0] + [len(x[0]) for x in q])[:-1]; K.parts.append(((np.concatenate([x[0] for x in q]), np.concatenate([x[1] + d for x, d in zip(q, o_)]), np.c_[np.concatenate([x[2] for x in q]) * .999 + 2 * K.T('sucker'), np.concatenate([x[3] for x in q])]), 8, n + 'abcdefghi'[i] + 'R', True))
for n, a in ARM.items(): cups(n, a)
def cup(t, u, P, N): c = mix(mix(ROSE, PEACH, smooth(.0, .22, t)), CREAM, smooth(.18, .34, t) * .7); c = mix(c, CORAL * .8, smooth(.52, .74, t)); c = mix(c, WINE * .6, smooth(.80, .97, t)); return c, np.zeros(len(t)), np.full(len(t), .40), c * .02
K.pals['sucker']['fn'] = cup
# ------------------------------------------------ the rings: marks that see
RING = []      # both sides; never one in the middle of the brow, never a pair on the breast
for y, a, r in ((1.62, 54, .066), (1.36, 88, .040), (1.66, 112, .044), (1.92, 72, .032), (1.42, 132, .040), (1.92, 128, .028), (1.66, 158, .034), (2.06, 95, .018)): j = int(np.argmin(np.abs(MP[:, 1] - y))); d = V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))); RING.append((K.hit(MP[j], d, .7)[0], r))
for n, a in ARM.items():
    s, i = dict(ta=.42, tb=.29, tc=.27, td=.24)[n] * a.len, 0; fr = np.linspace(0, 1, 57)
    while s < .90 * a.len and np.interp(s / a.len, fr, a.R) > .30 * a.R.max(): f = s / a.len; r = float(np.interp(f, fr, a.R)); P, T, U = [np.array([np.interp(f, fr, Q[:, i_]) for i_ in range(3)]) for Q in (a.P, a.T, a.U)]; S = np.cross(T, U); g = .55 * (1 if i % 2 else -1); RING.append((P + unit(-U * np.cos(g) + S * np.sin(g)) * r, .44 * r)); s += r * 2.35; i += 1
for q, r in (((.330, .925, .30), .0125), ((.365, .955, .25), .0100), ((.385, .990, .20), .0080)): RING.append((K.drop(K.base, np.array([q]), unit(V(.75, -.05, .65)))[0], r))
RC, RR = np.array([q[0] for q in RING]), np.array([q[1] for q in RING]); RT = KD(RC); SW = RING[0][0]
# marks that only one side has: three uneven ones climb the front of the hood, a few sit on the shoulders of the arms
SOLO = []
for y, a, r in ((1.55, -15, .040), (1.76, 10, .027), (1.94, -4, .018)): j = int(np.argmin(np.abs(MP[:, 1] - y))); SOLO.append((K.hit(MP[j], V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))), .7)[0], r))
for n, f, g, k, sd in (('tb', .150, -.35, .34, 1), ('tb', .195, .30, .24, -1), ('tc', .150, .20, .26, -1)): a = ARM[n]; j = int(round(f * 56)); P, T, U, r = a.P[j], unit(a.T[j]), a.U[j], a.R[j]; U = unit(U - T * (T @ U)); S = np.cross(T, U); q = P + unit(-U * np.cos(g) + S * np.sin(g)) * r; SOLO.append((q * V(sd, 1, 1), k * r))
SO, SR = np.array([q[0] for q in SOLO]), np.array([q[1] for q in SOLO]); SK = KD(SO)
AP = np.concatenate([a.P for a in ARM.values()]); AU = np.concatenate([a.U for a in ARM.values()]); AR = np.concatenate([a.R for a in ARM.values()]); AF = np.tile(np.linspace(0, 1, 57), 4); AK = KD(AP); AT = np.concatenate([a.T for a in ARM.values()]); AL = np.repeat([a.len for a in ARM.values()], 57); AN = np.concatenate([np.gradient(a.U, axis=0) / (a.len / 56) for a in ARM.values()])
def coat(A, N, q, P):
    n = len(P); x, y, z = A.T; Na = N * np.where(P[:, :1] < 0, V(-1, 1, 1), V(1, 1, 1)); d, j = AK.query(A); r = A - AP[j]; go = np.clip((r * AT[j]).sum(1), -AL[j] / 104, AL[j] / 104); u_ = unit3(r - AT[j] * go[:, None]); under = (u_ * unit3(AU[j] + AN[j] * go[:, None])).sum(1); f = np.clip(AF[j] + go / AL[j], 0, 1); arm = smooth(1.75, 1.15, d / AR[j]) * smooth(.06, .20, f); body = 1 - arm
    w1, w2, w3 = noise3(P, 3.2, 3) - .5, noise3(P + 5, 9., 3) - .5, noise3(P + 9, 30., 2) - .5
    # dusk on the hood, warming to coral as it comes down into the face and the arms
    hy = y + .10 * w1 - .22 * z; c = ramp([CORAL, X('#c8464f'), WINE, PLUM, DUSK], np.clip((hy - .62) / 1.25, 0, 1)); face = np.exp(-((x / .36) ** 4 + ((y - .985) / .20) ** 4)) * smooth(.02, .22, z); c = mix(c, mix(X('#f6735a'), X('#ff9c7c'), np.exp(-((x / .16) ** 2 + ((y - .97) / .20) ** 2)) * .45), face * .85)
    fl, fi = KD(np.concatenate(FLAG)).query(A); c = mix(c, mix(CORAL, PEACH, (fi % 9) / 8), smooth(.024, .012, fl) * smooth(.8, 3.5, (fi % 9).astype(float)))
    ca = mix(ramp([X('#a93650'), CORAL, X('#ee6a55'), ROSE], np.clip(f * 1.1 + .25 * w1, 0, 1)), PLUM, smooth(-.35, -.98, under) * .55 * smooth(1., .45, f)); c = mix(c, ca, arm)
    # soft mottling, the way colour cells open and close
    ck = cracks(P, .055, 3, .7); cell = smooth(.10, .42, ck[2]); c = c * (1 + .10 * (cell - .5) + .14 * w2 + .06 * w3)[:, None]; 
    # the painted whirl on the hood
    e2 = unit(V(0, 1, -.35)); o = unit(SW - V(0, SW[1], -.12)); e2 = unit(e2 - o * (e2 @ o)); e1 = np.cross(e2, o); D = A - SW; a_, b_ = D @ e1, D @ e2; rr = np.hypot(a_, b_) + 1e-6; th = np.arctan2(b_, a_); ph = (3 * (th + 2.1 * np.log(rr / .09)) / TAU + .10 * w1); s_ = np.abs((ph % 1) - .5) * 2; wd = np.interp(rr, [.09, .16, .30, .44], [.30, .46, .34, .06]); sw = smooth(wd + .07, wd - .07, s_) * smooth(.092, .120, rr) * smooth(.45, .34, rr) * smooth(1.18, 1.30, y) * body * smooth(.35, .15, np.abs(D @ o)); c = mix(c, mix(CORAL, ROSE, smooth(.30, .10, rr)), sw * .72); ln = np.exp(-((s_ - wd) / .07) ** 2) * (sw > .02); c = mix(c, PEACH, ln * .38 * smooth(.44, .2, rr))
    # pale undersides, edge drawn as a row of small waves
    ed = under - (.40 + .07 * np.sin(f * 88)) - .25 * w2; un = smooth(-.05, .09, ed) * arm * smooth(.20, .36, f); und = np.maximum(un, smooth(.0, -.55, Na[:, 1]) * smooth(.62, .48, y) * body * 0); c = mix(c, mix(PEACH, ROSE, .25 + .5 * w2), un); c = mix(c, WINE, np.exp(-((ed + .10) / .06) ** 2) * arm * .40 * smooth(1., .7, f))
    br, bj = KD(BP).query(A); br = br + .06 * smooth(1.6, 1.2, CK.query(A)[0] / COR[CK.query(A)[1], 3]); c = mix(c, PEACH, np.exp(-(br / .026) ** 2) * .45); c = mix(c, DUSK, np.exp(-((br - .060) / .022) ** 2) * .35)
    # coral: deep red at the root, pale where it grows
    cd, cj = CK.query(A); md, mj = KD(MP).query(A); cm = np.maximum(smooth(1.6, 1.3, cd / COR[cj, 3]), smooth(2.6, 2.1, cd / COR[cj, 3]) * smooth(1.03, 1.07, md / MR[mj])) * smooth(.0, .10, COR[cj, 4]); cc = ramp([X('#a52a48'), CORAL, X('#ff8f72'), X('#ffc3a8'), X('#ffe6d6')], np.clip(COR[cj, 4] + .16 * w3, 0, 1)); pol = cracks(P + 7, .0135, 4, .6); cc = cc * (1 - .28 * smooth(.45, .15, pol[0] / .0135) * smooth(1., .8, COR[cj, 4]))[:, None]; c = mix(c, cc, cm)
    # the rings
    dd, jj = RT.query(A, k=4); q_ = dd / RR[jj]; i_ = np.argmin(q_, 1); q_ = q_[np.arange(n), i_]; R_ = RR[jj[np.arange(n), i_]]; ds, js = SK.query(P); R_ = np.where(ds / SR[js] < q_, SR[js], R_); q_ = np.minimum(q_, ds / SR[js]); wob = 1 + .10 * w2; q_ = q_ * wob; halo = smooth(1.62, 1.18, q_); ring = smooth(.30, .16, np.abs(q_ - .86)); core = smooth(.62, .50, q_); c = mix(c, DUSK, halo * .85 * smooth(.010, .026, R_ / RR.max() * .066)); c = mix(c, mix(TURQ, X('#b8fff4'), np.exp(-((q_ - .86) / .12) ** 2) * .5), ring); c = mix(c, mix(DEEP, X('#2aa7a8'), smooth(.45, .0, q_)), core * .9); lit = (ring * .62 + core * .10)[:, None] * TURQ + cc * (cm * .16 * smooth(.3, 1., COR[cj, 4]))[:, None]
    K.rel = .0002 * (cell - .5) * (1 - ring) * (1 - un * .8) + .0030 * ring - .0020 * halo * (1 - ring) + .003 * w1 * body * smooth(1.2, 1.5, y); K.cut = np.ones(n); K.lit = lit; return np.ones(n), c, 0.
# ------------------------------------------------ the eyes: warm gold, a level bar, half asleep and missing nothing
def iris(x, y, shape, **k):
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 120)[:-1, :2]).reshape(n); ix, iy, ir = -.02, -.05, .70; dx, dy = x - ix, y - iy; r = np.hypot(dx, dy) / ir; a = np.arctan2(dy, dx); fb = .5 + .5 * np.sin(a * 34 + 3 * np.sin(a * 7) + r * 4)
    I = ramp([X('#fff3c4'), X('#ffd06a'), X('#e8913a'), X('#a4472c'), X('#3b1230')], np.clip(r, 0, 1).ravel() ** 1.15).reshape(*n, 3); I = I * (.78 + .34 * fb * smooth(.2, .7, r))[..., None]; I = mix(I, X('#fff0b8'), smooth(.10, -.50, dy) * smooth(1., .5, r) * .55); I = mix(I, TURQ, np.exp(-((r - .90) / .045) ** 2) * .55); I = mix(I, X('#1c0820'), smooth(.93, 1.02, r)); W = mix(np.broadcast_to(X('#5a2a3c'), I.shape), X('#1c0a1c'), smooth(1., 1.8, r)); c = mix(W, I, smooth(1.03, .97, r))
    by = dy - .030 * np.cos(dx * 7.5); px = np.abs(dx) / .40; hh_ = .098 * np.clip(1 - px ** 5, 0, 1) ** .5; pm = smooth(.014, -.014, np.abs(by) - hh_) * (px < 1); c = mix(c, X('#0a0410'), pm); c = mix(c, X('#7a3a18'), np.exp(-(np.clip(np.abs(by) - hh_, 0, 1) / .035) ** 2) * (1 - pm) * smooth(1.25, .9, px) * .55); sh = smooth(-.36, -.02, d) * smooth(-.15, .22, y); c = c * (1 - .62 * sh)[..., None]; g = (smooth(1.0, .5, r) * (1 - pm) * (1 - .8 * sh))[..., None]; e = c * g * .42
    lidc = mix(np.broadcast_to(mix(WINE, DUSK, .55), c.shape), mix(CORAL, WINE, .30), smooth(-.02, .05, d)); inn = smooth(.018, -.030, d + .015); c = mix(lidc, c, inn); e = e * inn[..., None]; up = .030 + .022 * smooth(-.25, .25, y); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=(ix, iy, ir), calm=1, edge=.045)
hero.eye_paint = iris
K.coat('#4a2054', '#c8464f', '#ffd9c9', 'slick', .05, relief=.35, tone=.0, bellyw=.5, mouthc='#3a1420', rough=.44, marks=[coat])
# ------------------------------------------------ the whirlpool: a turning ring of water with an open eye, five small waves chase each other round the rim
WG = rot(0, 24, 0) @ rot(40, 0, 0); WN, WS = 101, 14
def crest(x): x = x % 1; return np.where(x < .72, smooth(0, .72, x), 1 - smooth(.72, 1., x))
def whirl():
    th = np.linspace(0, TAU, WN); s = np.linspace(0, 1, WS); Th, S = np.meshgrid(th, s, indexing='ij'); cr = crest(Th * 5 / TAU) * S ** 3.5; tw = Th + 1.9 * (1 - S) ** 1.3; r = .026 + .200 * S ** .85 + .040 * cr; yy = -.190 * (1 - S) ** 2.2 + .034 * cr + .010 * S ** 6; top = np.stack([r * np.cos(tw), yy, r * np.sin(tw)], 2); hh = .010 + .040 * np.sin(np.pi * np.clip(S, 0, 1) ** .8) ** .8; bot = np.stack([(r - .012 * S) * np.cos(tw), yy - hh, (r - .012 * S) * np.sin(tw)], 2); bot[:, -1] = lerp(bot[:, -1], top[:, -1], .7); return top, bot, Th / TAU, S
def whirlmesh():
    top, bot, u, s = whirl(); G = WG; v = np.concatenate([top.reshape(-1, 3), bot.reshape(-1, 3)]) @ G.T + WC; m = WN * WS; i, j = np.meshgrid(np.arange(WN - 1), np.arange(WS - 1), indexing='ij'); a = (i * WS + j).ravel(); f = np.concatenate([np.c_[a, a + WS, a + 1], np.c_[a + WS, a + WS + 1, a + 1]]); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g @ (G @ V(0, 1, 0))).sum() > 0 else f[:, ::-1]; i = np.arange(WN - 1); e = np.concatenate([np.c_[i * WS + WS - 1, (i + 1) * WS + WS - 1, i * WS + WS - 1 + m], np.c_[(i + 1) * WS + WS - 1, (i + 1) * WS + WS - 1 + m, i * WS + WS - 1 + m]]); uv = np.c_[u.ravel(), s.ravel()]
    return v, np.concatenate([f, f[:, ::-1] + m, e]), np.r_[np.c_[uv[:, 0] * .996 + .002, uv[:, 1] * .47 + .015], np.c_[uv[:, 0] * .996 + .002, uv[:, 1] * .47 + .515]]
def whirlimage(S1=1024, S2=512):
    y, x = np.mgrid[0:S2, 0:S1]; t = (x / (S1 - 1)).ravel(); q = (((y / (S2 - 1)) * 2) % 1).ravel(); q = np.clip((q - .03) / .94, 0, 1); a = t * TAU; w = noise3(np.c_[np.cos(a) * 2.2, np.sin(a) * 2.2, q * 2.6], 1., 3) - .5; w2 = noise3(np.c_[np.cos(a) * 6, np.sin(a) * 6, q * 7], 1., 4)
    c = ramp(['#052a45', '#0c5f86', '#1fb3bd', '#7ff0e2'], .02 + .90 * q + .45 * w); s_ = np.abs(((t * 15 + 1.1 * w + .3 * q) % 1) - .5) * 2; ln = smooth(.76, .97, s_) * smooth(.04, .3, q) * (1 - .35 * q); cr = crest(t * 5); fo = smooth(.03, -.03, (1 - q) - (.04 + .20 * cr) * (.35 + 1.3 * w2)); lace = smooth(.035, .012, np.abs(w2 - .5)) * smooth(.42, .05, (1 - q) - .12 * cr) * .75; fo = np.maximum(fo, lace); c = mix(c, X('#d8fff8'), ln * .70); c = mix(c, X('#fbfffd'), fo); al = np.maximum(.90 - .20 * q + .20 * ln, fo * .98); em = c * (.22 + .10 * fo)[:, None]; r = lambda a: a.reshape(S2, S1, -1); im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8); return Image.fromarray(np.dstack([im(srgb(r(c))), im(r(al))[..., 0]]), 'RGBA'), Image.fromarray(im(srgb(r(em))))
K.pal('foam', ['#e8fffb', '#ffffff', '#ffffff'], glow=(.16, .22))
for i in range(9): a = i * 2.4; r = .10 + .020 * i; K.ball(WC + WG @ V(np.cos(a) * r, .075 + .030 * np.sin(i * 1.7) + .012 * i, np.sin(a) * r), .0055 + .0045 * abs(np.sin(i * 2.3)), 'foam', 'whirl', False)
# ------------------------------------------------ gestures: every arm is posed by drawing the curve it should follow
def gesture(n, side, pts, end=None):
    a = ARM[n]; M_ = V(side, 1, 1); P0 = a.P * M_; T0 = unit3(np.gradient(P0, axis=0)); U0 = a.U * M_; C = catmull([V(*q) for q in pts], 500); J = a.J; C = np.concatenate([C, C[-1] + unit(C[-1] - C[-6]) * np.linspace(.005, 1., 200)[:, None]]); jp, k_ = [C[0]], 0
    for i in range(NB): l_ = np.linalg.norm(P0[J[i + 1]] - P0[J[i]]); k_ += int(np.argmax(np.linalg.norm(C[k_:] - jp[-1], axis=1) >= l_)); jp.append(jp[-1] + unit(C[k_] - jp[-1]) * l_)      # walk the drawn curve in steps as long as the bones
    print('gesture', n, side, 'used %d of 500' % k_)
    D0, D1 = unit3(np.diff(P0[J], axis=0)), unit3(np.diff(np.array(jp), axis=0)); u0 = [unit(U0[(J[i] + J[i + 1]) // 2] - D0[i] * (U0[(J[i] + J[i + 1]) // 2] @ D0[i])) for i in range(NB)]; x = np.cross(D0[0], D1[0]); s = np.linalg.norm(x); st_ = u0[0] if s < 1e-9 else turn(u0[0], x / s, np.arctan2(s, D0[0] @ D1[0])); u1 = carry(D1, st_, None if end is None else V(*end)); G0 = np.eye(3); fr = lambda d, u: np.stack([d, u, np.cross(d, u)], 1)
    for i in range(NB): G = fr(D1[i], unit(u1[i] - D1[i] * (u1[i] @ D1[i]))) @ fr(D0[i], u0[i]).T; Q = G @ G0.T; K.pose[n + 'abcdefghi'[i] + ('R' if side > 0 else 'L')] = [round(float(q), 3) for q in (np.arctan2(Q[2, 1], Q[2, 2]), np.arcsin(np.clip(-Q[2, 0], -1, 1)), np.arctan2(Q[1, 0], Q[0, 0]))]; G0 = G
K.pose = dict(head=[.05, .10, -.09], mant1=[.05, -.08, -.08], mant2=[-.05, -.50, -.20])
gesture('tb', 1, [(.185, .680, .080), (.440, .560, .200), (.700, .495, .320), (.890, .560, .450), (.880, .715, .540), (.730, .815, .560), (.560, .855, .515), (.425, .845, .425), (.350, .850, .345), (.335, .878, .298), (.350, .910, .262)], (-.6, .1, -.7))
gesture('tc', 1, [(.185, .660, -.080), (.430, .380, .000), (.660, .140, .160), (.860, .078, .400), (.880, .062, .680), (.730, .052, .890), (.550, .070, .960), (.420, .160, .970), (.430, .285, .955), (.530, .310, .945), (.560, .235, .940)])
gesture('tc', -1, [(-.185, .660, -.080), (-.480, .400, -.100), (-.760, .150, -.120), (-1.080, .078, -.040), (-1.380, .062, .080), (-1.640, .050, .220), (-1.740, .042, .430), (-1.630, .034, .600), (-1.470, .028, .560)])
# ------------------------------------------------ arms that bend like water: smooth weights by the length along each arm
WG0 = kit.write_glb
def write(path, bones, parts, **k):
    bi = {q[0]: i for i, q in enumerate(bones)}; v, w = parts[0]['v'], parts[0]['w'].copy(); hw0 = w[:, bi['head']].copy()
    names = list(ARM); ID = np.array([[[bi[n + c + sd] for c in 'abcdefghi'] for n in names] for sd in 'RL']); low = np.nonzero((w[:, ID.ravel()].sum(1) > .5) | ((w[:, bi['hips']] > .4) & (v[:, 1] < .82)))[0]; q = v[low] * V(1, 1, 1); q[:, 0] = np.abs(q[:, 0]); own = np.stack([w[low][:, ID[:, n].ravel()].sum(1) for n in range(4)], 1); S, F = np.zeros((len(low), 4)), np.zeros((len(low), 4))
    for n, a in enumerate(ARM.values()): d, j = KD(a.P).query(q); i2 = np.clip(j, 0, 55); ab = a.P[i2 + 1] - a.P[i2]; F[:, n] = np.clip((i2 + ((q - a.P[i2]) * ab).sum(1) / (ab * ab).sum(1)) / 56, 0, 1); S[:, n] = np.exp(-np.clip(d - a.R[j], 0, 1) / .040)
    far = np.argmax(own, 1); on = (own.max(1) > .5) & (F[np.arange(len(low)), far] > .30); S[on] = np.eye(4)[far[on]]; S /= S.sum(1, keepdims=True); W = np.zeros((len(low), w.shape[1]), w.dtype)
    for n in range(4):
        f = F[:, n]; share = S[:, n] * smooth(.02, .17, f); rt = np.where(on, v[low][:, 0] > 0, smooth(-.07, .07, v[low][:, 0])); left = np.ones(len(f)); W[:, bi['hips']] += S[:, n] - share
        for i in range(NB): g = 1 - smooth((i + 1) / NB - .055, (i + 1) / NB + .055, f) if i < NB - 1 else np.ones(len(f)); u = share * left * g; W[:, ID[0, n, i]] += u * rt; W[:, ID[1, n, i]] += u * (1 - rt); left = left * (1 - g)
    w[low] = W
    y = v[:, 1] - .12 * v[:, 2]; md = [bi[q] for q in ('hips', 'head', 'mant1', 'mant2')]; ct = (w[:, md].sum(1) > .999) & (v[:, 1] > .70); hd = ct & (w[:, bi['head']] > .99) & (y > 1.16) & (np.abs(v[:, 0]) < .001 * 0 + .5); core = np.nonzero(ct)[0]; yy = v[core, 1]; g1, g2, g3 = smooth(.72, .92, yy), smooth(1.18, 1.42, yy), smooth(1.50, 1.80, yy); front = smooth(.35, .65, hw0[core]) * smooth(1.26, 1.34, yy); g2 = g2 * (1 - front); g3 = g3 * (1 - front)   # the coral and the brim move with the head, the hood behind them with the mantle
    W = np.zeros((len(core), w.shape[1]), w.dtype); W[:, md[0]] = 1 - g1; W[:, md[1]] = g1 * (1 - g2); W[:, md[2]] = g1 * g2 * (1 - g3); W[:, md[3]] = g1 * g2 * g3; w[core] = W
    parts[0]['w'] = w; tv, tf, tuv = whirlmesh(); tw = np.zeros((len(tv), len(bones)), np.float32); tw[:, bi['whirl']] = 1; col, em = whirlimage(); parts = [parts[0], dict(name='water', v=tv, n=normals(tv, tf), uv=tuv, f=tf, w=tw, color=col, emit=em, rough=.22, double=False)] + parts[1:]; WG0(path, bones, parts, **k)
    if WG0.__module__ == 'forge':  # the writer only knows cut-out alpha; water needs real transparency
        d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); [(m.update(alphaMode='BLEND'), m.pop('alphaCutoff', None)) for m in J['materials'] if m['name'] == 'water']; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
kit.write_glb = write
from wonder import wonder
wonder(K, trace='ripples', power=tuple(WC), reach=.34)
K.save(res=.0070, tris=70000)
