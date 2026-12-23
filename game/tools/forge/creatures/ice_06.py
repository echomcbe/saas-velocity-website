"""ICE 6. ERMINUET, the Skating Ribbon.
ONE IDEA: one brush stroke that got up and danced. The body swells and thins like a line drawn in a single breath, and the tail is the brush, still wet with ink.
CANNOT BE: its last steps stay written in the air as violet loops, then they fall apart into snow.
Power: the ink-black tip of the tail, a drop always hangs before it, Ink-Tip Flick and Ribbon Spin.
ANIMAL: ermine. Long back, small wedge face, round ears, black tail tip.
ITS RING: the tail itself, a ring round the foot it turns on.
MOTIF: the swelling stroke (body, tail, loops, lids). FLOW: up from the one foot, round, and out at the tip.
COLOUR: pearl with lilac in the turn of the form, ultraviolet strokes, one black.
DIFFERS: thinnest and most upright of the class, on one toe; the magic is writing."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_06'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(6); K.shade = (.66, .56, .95)
YAW = .30; AZ = rad(26); r_, f_ = V(np.cos(AZ), 0, -np.sin(AZ)), V(np.sin(AZ), 0, np.cos(AZ)); cy, sy = np.cos(-YAW), np.sin(-YAW)
def I(x, y, z): w = r_ * x + Y_ * y + f_ * z; return V(cy * w[0] + sy * w[2], w[1], -sy * w[0] + cy * w[2])
tn('hair', ['#cdbdf8', '#f1ecff', '#ffffff'], barbs=.1, under=.15); tn('hairv', ['#7a55e0', '#b9a2f8', '#f0eaff'], under=.1); tn('inkh', ['#4a2fb0', '#15102c', '#07060e'], rough=.35); tn('ink', ['#2a1a6a', '#0b0a16', '#05040a'], rough=.22); tn('lid', ['#1a1236', '#8f78dc', '#f4f0ff', '#ffffff']); tn('nose', ['#1a1230', '#3a2a5c'], rough=.35)
tn('skate', ['#4a2fd0', '#8d6cf8', '#d9ccff'], glow=(.25, .50), rough=.3); tn('ear', ['#e6defc', '#ffffff']); tn('earin', ['#a98cf0', '#e0a8e6']); tn('claw', ['#5a45b0', '#2a1f66'])
# ================================================================ the stroke: hips, thin waist, chest, thin neck
L = line([(0, .545, -.110), (0, .600, -.010), (0, .800, .105), (0, 1.020, .125), (0, 1.240, .030), (0, 1.430, -.070), (0, 1.600, -.060), (0, 1.730, .015)], 81); LR = pch([0, .12, .24, .42, .60, .74, .90, 1], [.085, .150, .140, .078, .124, .122, .082, .092])(np.linspace(0, 1, 81))
H = 1.12; hc = V(0, 1.850, .110); K.H, K.hc, K.S, K.L = H, hc, 1.4, .2; h = K.h; K.nk = [L[66], hc]; K.nb = L[66]; K.tail = [L[0], L[0] + V(0, 0, -.1)]
NB = ['hips', 'spine', 'spine2', 'chest', 'neck']; BI = [0, 20, 36, 50, 68]; B('root', None, [0, 0, 0]); [B(q, NB[i - 1] if i else 'root', L[BI[i]] if i else V(0, .57, -.03)) for i, q in enumerate(NB)]; B('head', 'neck', h(0, -.09, -.06)); B('jaw', 'head', h(0, -.08, .05))
bl = lambda j: NB[int(np.searchsorted(BI, j, side='right')) - 1]
for j in range(0, 80, 2): b.cap(bl(j + 1), L[j], L[min(80, j + 2)], LR[j], LR[min(80, j + 2)], .035)
K.limb('b', 'hips', [(.070, .570, -.010), (.105, .345, .085), (.100, .165, -.020), (.100, .060, .030)], [.098, .050, .030, .029], None, bulge=(1.25, 1.1)); b.cap('bcR', V(.100, .060, .030), V(.100, .038, .085), .030, .026, .02)
K.limb('f', 'chest', [(.085, 1.390, -.030), (.205, 1.285, .020), (.330, 1.175, .060), (.375, 1.130, .080)], [.056, .036, .023, .022], None, bulge=(1.15, 1.1)); b.cap('fcR', V(.375, 1.130, .080), V(.410, 1.098, .095), .026, .022, .015)
for g in (-1, 0, 1): b.cap('bcR', V(.100 + .014 * g, .036, .086), V(.100 + .021 * g, .030, .118 - .006 * abs(g)), .0135, .0105, .006); b.cap('fcR', V(.410, 1.098, .095) + V(.004, .004, .016) * g, V(.440, 1.074, .108) + V(.008, .008, .020) * g, .0120, .0090, .006)
# ================================================================ head: a small clear wedge, wide at the cheeks, all eyes
e, cc = K._e, K._c; K.nz = .33
e('head', (0, .030, -.040), (.172, .150, .225), .06); e('head', (.082, -.030, .030), (.100, .090, .130), .08); cc('head', (0, .000, .130), (0, -.046, .285), .086, .034, .08); e('head', (.022, -.066, .255), (.032, .026, .045), .03); e('jaw', (0, -.098, .180), (.040, .022, .080), .04); cc('neck', (0, -.050, -.090), (0, -.200, -.150), .125, .095, .09)
b.cut('jaw', h(0, -.098, .26), np.array([.040, .0028, .062]) * H, .006 * H, rot(4)); K.my = lambda P: hc[1] - .098 * H - np.tan(rad(6)) * (P[:, 2] - hc[2] - .26 * H); K.mz = (.16, .36)
for s0, r0 in ((.150, .076),): b.slab('head', h(.115, .105, -.075), h(.186, .172, -.095), .050 * H, .054 * H, unit(V(.45, -.05, 1)), .34, .03); b.ell('head', h(.186, .166, -.072), V(.034, .036, .024) * H, .012, rot(0, 24, -42), -1)
def ultra(x, y):
    """A violet night with one stroke of light: threads run round like a skater's lines."""
    dx, dy = x, y + .02; r = np.hypot(dx, dy) / .94; a = np.arctan2(dy, dx); q = nz(y * .5 + .5, x, 3, 3, 9) - .5; c = R3(['#efe2ff', '#b794ff', '#7a45ec', '#3a1f9e', '#170c44'], .06 + .55 * smooth(-.8, .55, dy + .2 * q) + .36 * smooth(.70, 1., r)); ln = np.abs(((r * 5.5 + a / TAU) % 1) - .5) * 2; c = mix(c, hexc('#e9dcff'), .28 * smooth(.80, 1., ln) * smooth(.45, .60, r) * smooth(.98, .85, r)); c = mix(c, hexc('#0a0618'), smooth(.52, .46, r)); E = c * (.30 * smooth(.5, .62, r) * smooth(.2, -.8, dy))[..., None]
    return alive(c, E, x, y, iris=(.0, -.02, .94), pupil=(.49, .49), calm=.5, shadow=.8, top=.62, light=(-.28, .28))
LID = [(-1.02, -.18), (-.72, .24), (-.26, .54), (.26, .64), (.78, .54), (1.16, .34), (1.00, -.14), (.62, -.56), (.06, -.76), (-.52, -.64), (-.88, -.42)]
K.eyeball((.100, .026, .128), (.60, .06, .80), 12, .0700, 1.26, LID, sink=-.002, hollow=(1.2, 1.2, .42), lift=.28, rim=(.0035, .0045), paint=ultra); K.dec[-1]['z'] *= .7; K.freeze(); K.lids(LID, 'lid')
Beast.ball(K, h(0, -.030, .330), .021 * H, 'nose', 'head', False, (1.15, .82, .80))
# eyeliner: one flick of ink from the outer corner of each eye
E_ = K.ball; pE = lambda x, y: K.snug((E_['c'] + E_['d'] * E_['R'] + (E_['u'] * x + E_['v'] * y) * E_['z'])[None])
FL = np.array([(lambda p, n: p[0] + n[0] * .003)(*pE(x, y)) for x, y in ((1.02, .30), (1.35, .46), (1.75, .74), (2.10, 1.16))]); FN = pE(1.5, .55)[1][0]; C = catmull(FL, 12); C = np.array([K.snug(q[None])[0][0] + K.snug(q[None])[1][0] * .002 for q in C]); K.rope(C, [.0020, .0060, .0045, .0006], 'ink', 'head', seg=6, up=FN, mirror=True, flat=.35)
# ================================================================ hair laid like bristles along the stroke
LT = unit3(np.gradient(L, axis=0)); SG = [(n_, L[a_], L[c_]) for n_, a_, c_ in (('hips', 0, 20), ('spine', 20, 36), ('spine2', 36, 50), ('chest', 50, 68), ('neck', 68, 80))]
for pre, J in (('b', [(.070, .570, -.010), (.105, .345, .085), (.100, .165, -.020), (.100, .060, .030)]), ('f', [(.085, 1.390, -.030), (.205, 1.285, .020), (.330, 1.175, .060), (.375, 1.130, .080)])): SG += [(f'{pre}{q}R', V(*J[i]), V(*J[i + 1])) for i, q in enumerate('abc')]
SG.append(('head', h(0, .02, -.10), h(0, -.02, .20)))
def seg_(P):
    D = []
    for n_, a_, c_ in SG: u = c_ - a_; t = np.clip(((P - a_) @ u) / (u @ u), 0, 1); D.append(np.linalg.norm(P - a_ - t[:, None] * u, axis=1) - (.10 if n_ == 'head' else .05 if n_ in ('hips', 'chest', 'spine', 'spine2', 'neck') else .0))
    return np.argmin(D, 0)
SD = np.array([unit(q[2] - q[1]) * (1 if q[0][0] in 'bf' else -1) for q in SG]); hq = lambda P: (P - hc) / H
def f_keep(P, N): q = hq(P); k = seg_(P); face = (k == 11) & ((np.linalg.norm((q - V(.100, .026, .128)) / V(.105, .100, .12), axis=1) < 1) | (q[:, 2] > .20) | ((q[:, 0] > .10) & (q[:, 1] > .10))); return ~face & (P[:, 1] > .085)
def f_flow(P, N): k = seg_(P); d = SD[k]; d = np.where((k == 11)[:, None], V(.25, -.25, -1.), d); return d + np.cross(d, N) * .22
def f_len(P, N): k = seg_(P); q = hq(P); return np.select([k == 11, k < 5], [lerp(.030, .085, smooth(.16, -.12, q[:, 2])), .115], np.where(np.isin(k, (5, 8)), .060, .034))
f_pal = lambda P, N: np.where(noise3(P * V(1, .35, 1), 13., 2) > .66, 'hairv', 'hair')
pelt(K, (0, .06, -.35), (.46, 2.12, .50), f_keep, f_flow, f_len, lambda P, N: f_len(P, N) * .30, lambda P, N: np.array([q[0] for q in SG])[seg_(P)], f_pal, lift=.10, width=.115, sag=.03)
# ================================================================ the ruff: one snow crystal cut like lace, worn round the neck
def lace(t, x):
    a = t * TAU; u = x * .5 + .5; q = np.abs(((t * 12) % 1) - .5) * 2; ed = .80 + .19 * (1 - q) ** 1.2 - .10 * smooth(.75, 1., q); v = np.abs((((t * 12 + .5) % 1) - .5)) * 2 * (.25 + .75 * u) * 1.05; m = smooth(.10, .04, v); m = np.maximum(m, smooth(.05, .02, np.abs(u - .34 - .05 * (1 - q)))); m = np.maximum(m, smooth(.05, .02, np.abs(u - .60 - .10 * (1 - q))))
    for k in (.46, .70): m = np.maximum(m, smooth(.055, .02, np.abs(u - k - v * .55)) * smooth(.55, .45, v))
    m = np.maximum(m, smooth(.065, .03, np.abs(u - ed + .03))) * (u < ed); al = np.clip(.38 + .62 * m, 0, 1) * smooth(.0, .02, ed - u); c = R3(['#b9a2f8', '#e3dbff', '#ffffff'], .25 + .6 * m + .3 * (u - .5)); return c, al, c * (.06 + .16 * m)[..., None]
S.tex('lace', 2048, 256, lace, blend=True)
j0 = 69; ax = unit(LT[j0] + V(0, 0, .25)); Q = align(ax); e1, e2 = Q[:, 0], Q[:, 2]
for r1, dy, sc in ((.250, .0, 1.), (.190, .030, .8)): g, u = np.meshgrid(np.linspace(0, TAU, 73), np.linspace(0, 1, 5), indexing='ij'); rr = lerp(.060, r1, u); w = .020 * np.sin(g * 6) * u; P = L[j0] + ax * dy + (e1 * np.cos(g)[..., None] + e2 * np.sin(g)[..., None]) * rr[..., None] + ax * (w - .075 * u ** 2 * sc + .02)[..., None]; S.grid('lace', P, np.broadcast_to(ax, P.shape), g / TAU, u, 'neck')
# ================================================================ the tail: the brush. Once round the foot it turns on, then up, and the tip is wet
S.tex('brush', 1536, 384, bristle(['#ffffff', '#f3efff', '#e2d8ff', '#ffffff', '#efe8ff', '#cbb8fb'], (.80, .90), glow=.05), blend=False, rough=.6)
TC = line([V(0, .555, -.120), I(.16, .500, -.300), I(.52, .330, -.300), I(.80, .260, .060), I(.52, .235, .500), I(-.08, .270, .640), I(-.66, .430, .420), I(-.98, .840, .060), I(-.92, 1.330, -.200), I(-.72, 1.700, -.240), I(-.78, 2.060, -.120), I(-1.02, 2.330, .020)], 100); TB = [f'tail{i}' for i in range(9)]
for i, q in enumerate(TB): B(q, 'hips' if i == 0 else TB[i - 1], TC[int(i * 99 / 9.)])
T, U, W, R = tube(K, 'brush', TC, [.050, .044, .052, .078, .098, .080, .058, .056, .090, .128, .098, .003], TB, n=19)
for i in range(150):      # loose bristles, most of them where the brush is fullest
    q = 1 - rg.random() ** 1.5 * .93; j = int(q * 95); a = rg.uniform(0, TAU); n = U[j] * np.cos(a) + W[j] * np.sin(a); l = .10 + .20 * smooth(.55, .85, q); K.quill(TC[j] + n * (R[j] - .008), T[j] + n * .20, n, l * rg.uniform(.7, 1.2) * (1 - .5 * smooth(.88, 1, q)), .010 + .006 * smooth(.6, .85, q), 'inkh' if q > .835 + .05 * rg.random() else 'hair', TB[min(8, int(j / 11.))], 'strand', bend=-.10, camber=.3, m=6, nx=3, mirror=False)
d0 = unit(TC[-1] - TC[-4]); C = np.array([TC[-3] + d0 * .10 * q + V(0, .03 * q * q, 0) for q in np.linspace(0, 1, 8)]); K.rope(C, [.022, .014, .006, .001], 'ink', TB[8], seg=9)
DP = TC[-1] + d0 * .20; B('orb0', TB[8], DP); q = np.linspace(0, 1, 14); K.rope(np.array([DP + d0 * (.115 * (t - .35)) for t in q]), .040 * np.sin(PI * q ** .62) ** .9 + .0005, 'ink', 'orb0', seg=14)
# ================================================================ the dance written in the air
S.tex('stroke', 1536, 256, torn(['#5a2fe0', '#7a4cf4', '#a184fb', '#cdbcff', '#ffffff'], 6.4, .66, .24, 1., '#e9e0ff'), blend=False)
for i, (pts, w) in enumerate((([(-.10, .16, -.42), (.55, .30, -.62), (1.02, .78, -.55), (.92, 1.36, -.50), (.48, 1.38, -.52), (.42, .98, -.55), (.86, .90, -.52), (1.26, 1.40, -.42), (1.20, 2.06, -.40), (.82, 2.42, -.46)], [.001, .030, .095, .060, .018, .030, .100, .080, .030, .001]), ([(-.45, .62, -.55), (-.60, 1.10, -.62), (-.30, 1.52, -.66), (.02, 1.30, -.64), (-.22, 1.06, -.62), (-.52, 1.42, -.60), (-.46, 1.98, -.55), (-.02, 2.34, -.50), (.42, 2.38, -.46)], [.010, .034, .054, .034, .020, .046, .058, .036, .02]))):
    if i: continue
    C = catmull([I(*p) for p in pts], 70); T_ = unit3(np.gradient(C, axis=0)); up = np.cross(T_, unit(I(0, .1, 1) - I(0, 0, 0))); B(f'veil{i}', 'root', C[30]); S.ribbon('stroke', C, up, w, f'veil{i}', n=7, cup=.05, wave=.03)
# ================================================================ skates of violet ice under both hind feet
for sx in (1,): C = catmull([V(.100, .034, -.030), V(.100, .000, .010), V(.100, -.012, .070), V(.100, .000, .130), V(.100, .040, .175), V(.100, .075, .180)], 18); K.rope(C, [.004, .013, .017, .014, .008, .001], 'skate', 'bcR', seg=8, up=X_, mirror=True, flat=.45)
# ================================================================ coat and pose: up on one toe, the other foot drawn to the knee, one arm over the head, one held out
LK = cKDTree(L)
def m_stroke(A, N, q, P):
    d, j = LK.query(A); T = LT[j]; o = unit3(P - L[j]); u_ = unit3(np.cross(X_, T)); a = np.arctan2((o * X_).sum(1), (o * u_).sum(1)); Z = np.c_[np.cos(a) * 5, np.sin(a) * 5, j / 80. * 3.5]; s = noise3(Z, 1., 3) - .5 + .7 * (noise3(Z * V(3, 3, 1.5), 1., 2) - .5); shade = smooth(.15, -.75, N[:, 1] * .5 + (o * u_).sum(1) * .5); return np.clip(.55 * smooth(.02, .20, s) + .45 * shade, 0, .85) * (np.linalg.norm(A - hc, axis=1) > .20 * H) * (d < .19), mix(np.broadcast_to(hexc('#d5c6fb'), (len(P), 3)), hexc('#9577ee'), smooth(.1, .32, s)), .02
K.coat('#fbf9ff', '#f7f3ff', '#ffffff', 'fur', .022, .4, tone=.06, gap=.10, mouthc='#8d78b8', marks=[m_stroke, K.m_head('#cbb8fb', (0, .20, -.14), (.13, .10, .16), .5), K.m_head('#c49cf0', (.186, .166, -.072), (.030, .032, .034), .35), K.m_line('#7a55e0', [(0, .215, .02), (0, .165, .115), (0, .110, .160)], .012, head=True)])
K.pose = dict(root=[0, YAW, .05], spine=[-.04, .10, .06], spine2=[.02, .12, -.10], chest=[-.05, .14, -.08], neck=[.06, .0, .10], head=[.10, .02, .16])
G = eulerm(*K.pose['root']); lj = lambda s, *p: [V(*q) * V(s, 1, 1) for q in p]; BJ = [(.070, .570, -.010), (.105, .345, .085), (.100, .165, -.020), (.100, .030, .100)]; FJ = [(.085, 1.390, -.030), (.205, 1.285, .020), (.330, 1.175, .060), (.440, 1.074, .108)]; W3 = lambda x, y, z: r_ * x + Y_ * y + f_ * z
aim_chain(K, ['baL', 'bbL', 'bcL'], lj(-1, *BJ), [W3(.16, -1, .10), W3(.10, -1, -.06), W3(-.02, -1, .16)], G)
aim_chain(K, ['baR', 'bbR', 'bcR'], lj(1, *BJ), [W3(.80, -.30, .62), W3(-.62, -.80, -.12), W3(-.70, -.62, .20)], G)
for q in ('spine', 'spine2', 'chest'): G = eulerm(*K.pose[q]) @ G
aim_chain(K, ['faR', 'fbR', 'fcR'], lj(1, *FJ), [W3(.80, .55, .15), W3(.35, .95, .10), W3(-.55, .85, .10)], G); aim_chain(K, ['faL', 'fbL', 'fcL'], lj(-1, *FJ), [W3(-.85, -.25, .40), W3(-.85, .15, .45), W3(-.90, .45, .20)], G)
K.extra = dict(lid='#b7a2ee')
from wonder import wonder
wonder(K, flow=[('hair', .3)], trace='frost', power=TB[8], reach=.24)
K.save(res=.0060, tris=26000)
