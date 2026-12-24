"""ICE 6. ERMINUET, the Skating Ribbon.
ONE IDEA: one brush stroke that leapt off the paper. Nose, long back and tail are a single line that swells and thins, and its end is still wet with ink.
CANNOT BE: its last leap stays written in the air as a violet loop, then it falls apart into snow.
Power: the ink-black tip of the tail, Ink-Tip Flick and Ribbon Spin.
ANIMAL: ermine. Long low back, short legs, small wedge head, round ears set low, black tail tip.
ITS RING: the loop it leaves in the air.
MOTIF: the swelling stroke (body, tail, loop). FLOW: one S from the nose over the back and out at the tip.
COLOUR: pearl with lilac in the turn of the form, one ultraviolet stroke, one black.
DIFFERS: the thinnest of the class, the only one in the middle of a leap; the magic is writing."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_06'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(6); K.shade = (.66, .56, .95)
YAW = -.62; AZ = rad(26); r_, f_ = V(np.cos(AZ), 0, -np.sin(AZ)), V(np.sin(AZ), 0, np.cos(AZ)); cy, sy = np.cos(-YAW), np.sin(-YAW)
def I(x, y, z): w = r_ * x + Y_ * y + f_ * z; return V(cy * w[0] + sy * w[2], w[1], -sy * w[0] + cy * w[2])
tn('hair', ['#cdbdf8', '#f1ecff', '#ffffff'], barbs=.1, under=.15); tn('hairv', ['#7a55e0', '#b9a2f8', '#f0eaff'], under=.1); tn('inkh', ['#4a2fb0', '#15102c', '#07060e'], rough=.35); tn('ink', ['#2a1a6a', '#0b0a16', '#05040a'], rough=.22); tn('lid', ['#1a1236', '#8f78dc', '#f4f0ff', '#ffffff']); tn('nose', ['#1a1230', '#3a2a5c'], rough=.35)
tn('skate', ['#4a2fd0', '#8d6cf8', '#d9ccff'], glow=(.25, .50), rough=.3); tn('ear', ['#e6defc', '#ffffff']); tn('earin', ['#a98cf0', '#e0a8e6']); tn('claw', ['#5a45b0', '#2a1f66'])
# ================================================================ the stroke: hips, thin waist, chest, thin neck
L = line([(0, 1.060, -.640), (0, 1.300, -.500), (0, 1.480, -.230), (0, 1.490, .080), (0, 1.350, .340), (0, 1.250, .560), (0, 1.330, .760), (0, 1.480, .880)], 81); LR = pch([0, .10, .28, .48, .66, .80, 1], [.080, .122, .110, .092, .124, .106, .088])(np.linspace(0, 1, 81))
H = .92; hc = V(0, 1.570, .985); K.H, K.hc, K.S, K.L = H, hc, 1.4, .2; h = K.h; K.nk = [L[68], hc]; K.nb = L[68]; K.tail = [L[0], L[0] + V(0, -.05, -.1)]
NB = ['hips', 'spine', 'spine2', 'chest', 'neck']; BI = [0, 20, 36, 50, 68]; B('root', None, [0, 0, 0]); [B(q, NB[i - 1] if i else 'root', L[BI[i]] if i else V(0, 1.12, -.60)) for i, q in enumerate(NB)]; B('head', 'neck', h(0, -.09, -.06)); B('jaw', 'head', h(0, -.08, .05))
bl = lambda j: NB[int(np.searchsorted(BI, j, side='right')) - 1]
for j in range(0, 80, 2): b.cap(bl(j + 1), L[j], L[min(80, j + 2)], LR[j], LR[min(80, j + 2)], .035)
BJ, FJ = [(.070, 1.130, -.560), (.110, .960, -.500), (.105, .850, -.700), (.100, .770, -.830)], [(.075, 1.240, .520), (.110, 1.090, .600), (.100, 1.010, .780), (.090, .960, .860)]
K.limb('b', 'hips', BJ, [.092, .050, .030, .029], None, bulge=(1.25, 1.1)); b.cap('bcR', V(*BJ[3]), V(.100, .725, -.880), .030, .025, .02)
K.limb('f', 'chest', FJ, [.070, .042, .029, .028], None, bulge=(1.2, 1.1)); b.cap('fcR', V(*FJ[3]), V(.090, .925, .925), .029, .024, .02)
for g in (-1, 0, 1): b.cap('bcR', V(.100 + .013 * g, .722, -.882), V(.100 + .020 * g, .690, -.915), .0135, .0100, .006); b.cap('fcR', V(.090 + .013 * g, .922, .928), V(.090 + .020 * g, .895, .962), .0135, .0100, .006)
# ================================================================ head: a small clear wedge, wide at the cheeks, all eyes
e, cc = K._e, K._c; K.nz = .33
e('head', (0, .030, -.040), (.172, .150, .225), .06); e('head', (.082, -.030, .030), (.100, .090, .130), .08); cc('head', (0, .000, .130), (0, -.046, .285), .086, .034, .08); e('head', (.022, -.066, .255), (.032, .026, .045), .03); e('jaw', (0, -.098, .180), (.040, .022, .080), .04); cc('neck', (0, -.050, -.090), (0, -.200, -.150), .125, .095, .09)
b.cut('jaw', h(0, -.098, .26), np.array([.040, .0028, .062]) * H, .006 * H, rot(4)); K.my = lambda P: hc[1] - .098 * H - np.tan(rad(6)) * (P[:, 2] - hc[2] - .26 * H); K.mz = (.16, .36)
for s0, r0 in ((.150, .076),): b.slab('head', h(.115, .105, -.075), h(.186, .172, -.095), .050 * H, .054 * H, unit(V(.45, -.05, 1)), .34, .03); b.ell('head', h(.186, .166, -.072), V(.034, .036, .024) * H, .012, rot(0, 24, -42), -1)
def bead(x, y):
    """A bead of wet ink with ultraviolet at its foot."""
    r = np.hypot(x, y) / .98; c = R3(['#05040c', '#0b0820', '#1d1258', '#5a35d8'], np.clip(.35 * r * r + .8 * smooth(.0, -1., y) * smooth(.4, .95, r), 0, 1)); return alive(c, c * .06, x, y, iris=(.0, .0, .98), pupil=(.66, .66), calm=.4, shadow=.5, top=.80, light=(-.28, .34))
LID = [(np.cos(q), np.sin(q) * (.94 if np.sin(q) > 0 else 1.)) for q in np.linspace(PI, -PI, 13)[:-1]]
K.eyeball((.098, .030, .118), (.72, .10, .69), 0, .0520, 1.10, LID, sink=-.010, hollow=(1.0, 1.0, .10), lift=.10, rim=(.0030, .0040), paint=bead); K.freeze()
Beast.ball(K, h(0, -.030, .330), .021 * H, 'nose', 'head', False, (1.15, .82, .80))
# ================================================================ hair laid like bristles along the stroke
LT = unit3(np.gradient(L, axis=0)); SG = [(n_, L[a_], L[c_]) for n_, a_, c_ in (('hips', 0, 20), ('spine', 20, 36), ('spine2', 36, 50), ('chest', 50, 68), ('neck', 68, 80))]
for pre, J in (('b', BJ), ('f', FJ)): SG += [(f'{pre}{q}R', V(*J[i]), V(*J[i + 1])) for i, q in enumerate('abc')]
SG.append(('head', h(0, .02, -.10), h(0, -.02, .20)))
def seg_(P):
    D = []
    for n_, a_, c_ in SG: u = c_ - a_; t = np.clip(((P - a_) @ u) / (u @ u), 0, 1); D.append(np.linalg.norm(P - a_ - t[:, None] * u, axis=1) - (.10 if n_ == 'head' else .05 if n_ in ('hips', 'chest', 'spine', 'spine2', 'neck') else .0))
    return np.argmin(D, 0)
SD = np.array([unit(q[2] - q[1]) * (1 if q[0][0] in 'bf' else -1) for q in SG]); hq = lambda P: (P - hc) / H
def f_keep(P, N): q = hq(P); k = seg_(P); face = (k == 11) & ((np.linalg.norm((q - V(.100, .026, .128)) / V(.075, .075, .09), axis=1) < 1) | (q[:, 2] > .20) | ((q[:, 0] > .10) & (q[:, 1] > .10))); return ~face & (P[:, 1] > .74) & ~((k == 10) & (P[:, 1] < .945))
def f_flow(P, N): k = seg_(P); d = SD[k]; d = np.where((k == 11)[:, None], V(.25, -.25, -1.), d); return d + np.cross(d, N) * .22
def f_len(P, N): k = seg_(P); q = hq(P); return np.select([k == 11, k < 5], [lerp(.026, .060, smooth(.16, -.12, q[:, 2])), .092], np.where(np.isin(k, (5, 8)), .052, .034))
f_pal = lambda P, N: np.where(noise3(P * V(1, .35, 1), 13., 2) > .66, 'hairv', 'hair')
pelt(K, (0, .66, -1.0), (.30, 1.90, 1.35), f_keep, f_flow, f_len, lambda P, N: f_len(P, N) * .30, lambda P, N: np.array([q[0] for q in SG])[seg_(P)], f_pal, lift=.07, width=.085, sag=.02)
# ================================================================ the tail: the brush. Once round the foot it turns on, then up, and the tip is wet
S.tex('brush', 1536, 384, bristle(['#ffffff', '#f3efff', '#e2d8ff', '#ffffff', '#efe8ff', '#cbb8fb'], (.80, .90), glow=.05), blend=False, rough=.6)
TC = line([V(0, 1.150, -.575), V(0, 1.000, -.700), V(0, .800, -.880), V(.02, .640, -1.170), V(.06, .660, -1.520), V(.08, .910, -1.780), V(.06, 1.290, -1.840), V(.02, 1.660, -1.760), V(-.02, 1.990, -1.800), V(-.04, 2.230, -2.000)], 100); TB = [f'tail{i}' for i in range(9)]
for i, q in enumerate(TB): B(q, 'hips' if i == 0 else TB[i - 1], TC[int(i * 99 / 9.)])
T, U, W, R = tube(K, 'brush', TC, [.060, .070, .066, .058, .052, .054, .066, .086, .118, .140, .100, .003], TB, n=19)
for i in range(150):      # loose bristles, most of them where the brush is fullest
    q = 1 - rg.random() ** 1.5 * .93; j = int(q * 95); a = rg.uniform(0, TAU); n = U[j] * np.cos(a) + W[j] * np.sin(a); l = .10 + .20 * smooth(.55, .85, q); K.quill(TC[j] + n * (R[j] - .008), T[j] + n * .20, n, l * rg.uniform(.7, 1.2) * (1 - .5 * smooth(.88, 1, q)), .010 + .006 * smooth(.6, .85, q), 'inkh' if q > .835 + .05 * rg.random() else 'hair', TB[min(8, int(j / 11.))], 'strand', bend=-.10, camber=.3, m=6, nx=3, mirror=False)
# ================================================================ the dance written in the air
S.tex('stroke', 1536, 256, torn(['#5a2fe0', '#7a4cf4', '#a184fb', '#cdbcff', '#ffffff'], 6.4, .66, .24, 1., '#e9e0ff'), blend=False)
C = catmull([I(*p) for p in [(-.62, 1.02, -.30), (-.30, .74, -.42), (.14, .72, -.50), (.52, 1.02, -.52), (.60, 1.52, -.52), (.34, 1.92, -.50), (-.04, 1.94, -.46), (-.16, 1.68, -.44), (.10, 1.48, -.44), (.56, 1.56, -.46), (1.02, 1.92, -.50), (1.34, 2.36, -.52)]], 110); T_ = unit3(np.gradient(C, axis=0)); up = np.cross(T_, unit(I(0, .1, 1) - I(0, 0, 0))); B('veil0', 'root', C[40]); S.ribbon('stroke', C, up, [.000, .018, .050, .082, .070, .040, .026, .034, .060, .050, .020, .000], 'veil0', n=7, cup=.05, wave=.03)
# ================================================================ coat and pose: up on one toe, the other foot drawn to the knee, one arm over the head, one held out
LK = cKDTree(L)
def m_stroke(A, N, q, P):
    d, j = LK.query(A); T = LT[j]; o = unit3(P - L[j]); u_ = unit3(np.cross(X_, T)); a = np.arctan2((o * X_).sum(1), (o * u_).sum(1)); Z = np.c_[np.cos(a) * 5, np.sin(a) * 5, j / 80. * 3.5]; s = noise3(Z, 1., 3) - .5 + .7 * (noise3(Z * V(3, 3, 1.5), 1., 2) - .5); shade = smooth(.15, -.75, N[:, 1] * .5 + (o * u_).sum(1) * .5); return np.clip(.55 * smooth(.02, .20, s) + .45 * shade, 0, .85) * (np.linalg.norm(A - hc, axis=1) > .20 * H) * (d < .19), mix(np.broadcast_to(hexc('#d5c6fb'), (len(P), 3)), hexc('#9577ee'), smooth(.1, .32, s)), .02
K.coat('#fbf9ff', '#f7f3ff', '#ffffff', 'fur', .022, .4, tone=.06, gap=.10, mouthc='#8d78b8', marks=[m_stroke, K.m_head('#cbb8fb', (0, .20, -.14), (.13, .10, .16), .5), K.m_head('#c49cf0', (.186, .166, -.072), (.030, .032, .034), .35)])
K.pose = dict(root=[0, YAW, .0], neck=[0, .22, 0], head=[.10, .42, .10])
K.extra = dict(lid='#b7a2ee')
from wonder import wonder
wonder(K, flow=[('hair', .3)], trace='frost', power=TB[8], reach=.24)
from solid import solid; solid(K)
from fairykit import follow; follow(K)      # feathers, fur and scales bend with the skin
K.save(res=.0060, tris=26000)
