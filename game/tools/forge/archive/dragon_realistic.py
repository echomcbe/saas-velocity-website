"""Fire line, adult form: a heavy winged drake."""
import sys, time, os
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forge import *

OUT = sys.argv[1]; TEX = int(sys.argv[2]) if len(sys.argv) > 2 else 1024; RES = float(sys.argv[3]) if len(sys.argv) > 3 else .010; TRIS = int(sys.argv[4]) if len(sys.argv) > 4 else 60000
T0 = time.time(); say = lambda *a: print(f'[{time.time() - T0:5.1f}s]', *a, flush=True)
b = Body(); B = b.bone
SP = V(0, 1.16, -.1)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.12, -.62]); B('spine', 'hips', SP); B('chest', 'spine', [0, 1.15, .36]); B('neck', 'chest', [0, 1.34, .74]); B('neck2', 'neck', [0, 1.62, .96]); B('head', 'neck2', [0, 1.87, 1.17]); B('jaw', 'head', [0, 1.80, 1.24])
TAIL = [V(0, 1.12, -.86), V(0, 1.02, -1.28), V(0, .85, -1.74), V(0, .72, -2.2), V(0, .69, -2.66), V(0, .76, -3.12)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, TAIL[i])
for s, c in ((-1, 'L'), (1, 'R')):
    B('fa' + c, 'chest', [s * .27, 1.03, .52]); B('fb' + c, 'fa' + c, [s * .335, .68, .41]); B('fc' + c, 'fb' + c, [s * .345, .19, .52]); B('ba' + c, 'hips', [s * .2, 1.08, -.62]); B('bb' + c, 'ba' + c, [s * .31, .74, -.43]); B('bd' + c, 'bb' + c, [s * .30, .41, -.86]); B('bc' + c, 'bd' + c, [s * .312, .12, -.74])
    B('wa' + c, 'chest', [s * .17, 1.40, .28]); B('wb' + c, 'wa' + c, [s * .78, 1.72, .08]); B('wc' + c, 'wb' + c, [s * 1.30, 1.94, .40])
# --- torso: ribcage, keel, belly, pelvis, long back muscles
b.ell('chest', [0, 1.06, .26], [.300, .370, .52]); b.cap('spine', [0, 1.05, -.05], [0, 1.09, -.5], .250, .205, .11); b.ell('hips', [0, 1.10, -.63], [.225, .250, .32], .09); b.cap('chest', [0, .80, .58], [0, .79, .08], .10, .09, .1)
b.ell('chest', [.14, .97, .60], [.170, .230, .185], .032, rot(0, 18, -8)); b.ell('chest', [.235, 1.20, .40], [.098, .285, .175], .03, rot(14, 0, 12)); b.chain(['chest', 'spine', 'hips'], [V(.085, 1.36, .56), V(.095, 1.335, .1), V(.085, 1.29, -.45), V(.05, 1.22, -.85)], [.085, .095, .09, .07], .05)
for i in range(6): b.cap('chest' if i < 4 else 'spine', [.262 - i * .006, 1.20 - i * .012, .30 - i * .085], [.225 - i * .008, .84 + i * .018, .36 - i * .085], .026, .020, .016)
b.cap('spine', [.17, .95, -.15], [.16, 1.02, -.52], .09, .08, .06)
# --- foreleg
b.ell('faR', [.305, .99, .53], [.122, .225, .165], .04, rot(-10, 0, 8)); b.ell('faR', [.335, .90, .60], [.066, .145, .075], .025, rot(-16, 0, 6)); b.cap('faR', [.30, .97, .41], [.335, .71, .36], .132, .078, .028); b.cap('faR', [.30, .92, .58], [.338, .70, .47], .088, .062, .022); b.ell('fbR', [.335, .69, .375], [.052, .058, .05], .025)
b.cap('fbR', [.345, .66, .44], [.348, .42, .485], .102, .058, .026); b.cap('fbR', [.325, .63, .39], [.338, .36, .455], .074, .042, .018); b.cap('fbR', [.345, .44, .48], [.346, .20, .52], .056, .053, .025); b.ell('fbR', [.346, .20, .525], [.066, .058, .066], .02); b.cap('fbR', [.295, .54, .41], [.312, .24, .462], .021, .016, .010); b.cap('fbR', [.372, .56, .47], [.372, .28, .52], .022, .014, .010)
def paw(bn, x, z, sc=1.):
    b.ell(bn, [x, .062, z - .03 * sc], [.068 * sc, .055, .078 * sc], .03); tips = []
    for i, (ox, f) in enumerate(((-.072, .0), (-.026, .055), (.024, .06), (.070, .02))):
        ox *= sc; a = V(x + ox * .55, .115, z + .02); k = V(x + ox, .098, z + (.105 + f) * sc); e = V(x + ox * 1.12, .042, z + (.185 + f) * sc); b.cap(bn, a, k, .036 * sc, .032 * sc, .016); b.ell(bn, k + V(0, .006, 0), [.033 * sc, .031 * sc, .036 * sc], .01); b.cap(bn, k, e, .029 * sc, .026 * sc, .010); b.ell(bn, e + V(0, -.012, -.004), [.026 * sc, .020, .034 * sc], .010); tips.append((e, V(ox * .3, 0, 1)))
    e = V(x - .085 * sc, .085, z - .05 * sc); b.cap(bn, V(x - .03, .1, z - .02), e, .028 * sc, .022 * sc, .015); tips.append((e, V(-.55, -.1, .6))); return tips
fp = paw('fcR', .346, .555); 
# --- hind leg
b.ell('baR', [.235, .945, -.56], [.150, .315, .270], .05, rot(-16, 0, 14)); b.cap('baR', [.20, 1.06, -.80], [.285, .74, -.60], .138, .080, .03); b.cap('baR', [.24, 1.02, -.46], [.305, .77, -.415], .142, .092, .03); b.ell('bbR', [.312, .745, -.415], [.064, .066, .060], .025); b.cap('bbR', [.308, .72, -.48], [.300, .52, -.72], .112, .056, .026); b.cap('bbR', [.33, .70, -.43], [.315, .46, -.79], .058, .036, .014)
b.cap('bbR', [.298, .60, -.75], [.300, .44, -.895], .030, .026, .012); b.ell('bdR', [.300, .415, -.875], [.043, .048, .048], .02); b.cap('bdR', [.302, .40, -.855], [.312, .15, -.765],   .055, .052, .02); hp = paw('bcR', .314, -.735, 1.06)
# --- neck and tail
b.chain(['chest', 'neck', 'neck', 'neck2', 'neck2'], [V(0, 1.20, .56), V(0, 1.34, .76), V(0, 1.52, .92), V(0, 1.72, 1.04), V(0, 1.86, 1.14)], [.250, .205, .168, .142, .126], .07); b.chain(['neck', 'neck2'], [V(.075, 1.40, .66), V(.062, 1.60, .86), V(.048, 1.84, 1.03)], [.090, .076, .062], .022); b.chain(['neck', 'neck2'], [V(.07, 1.17, .82), V(.055, 1.43, 1.02), V(.05, 1.70, 1.17)], [.066, .060, .050], .022)
b.chain([f'tail{min(i, 4)}' for i in range(6)], [V(0, 1.12, -.72)] + TAIL[1:], [.205, .150, .110, .076, .046, .019], .06)
# --- skull
R15 = rot(12, 0, 0); b.ell('head', [0, 1.895, 1.255], [.118, .112, .155], .05); b.ell('head', [.084, 1.838, 1.235], [.050, .080, .092], .03); b.cap('head', [0, 1.880, 1.36], [0, 1.832, 1.66], .078, .046, .05); b.cap('head', [.040, 1.850, 1.38], [.030, 1.812, 1.66], .054, .034, .03); b.ell('head', [0, 1.846, 1.675], [.054, .040, .050], .03); b.ell('head', [.030, 1.858, 1.690], [.024, .022, .030], .015)
b.cap('head', [.082, 1.955, 1.22], [.082, 1.936, 1.425], .040, .022, .014); b.cap('head', [.060, 1.935, 1.40], [.034, 1.888, 1.60], .020, .011, .022); b.cap('head', [.092, 1.862, 1.43], [.112, 1.852, 1.22], .021, .032, .02); b.cap('head', [.064, 1.800, 1.36], [.040, 1.786, 1.67], .021, .015, .012); b.cap('head', [0, 1.79, 1.70], [0, 1.80, 1.66], .022, .03, .015); b.cap('head', [0, 1.965, 1.30], [0, 1.905, 1.50], .022, .012, .03)
EY = V(.0835, 1.9085, 1.392); b.cut('head', EY + V(.012, 0, .002), [.027, .024, .031], .012); b.cut('head', [.036, 1.861, 1.716], [.011, .009, .017], .006, rot(0, -28, 0))
for q in range(9):  # eyelids
    a0, a1 = np.pi * q / 9, np.pi * (q + 1) / 9; E = lambda a, up: EY + V(.021 - .012 * abs(np.cos(a)), (.0165 if up else -.0175) * np.sin(a) + .003 * np.cos(a), .0315 * np.cos(a)); b.cap('head', E(a0, 1), E(a1, 1), .0075, None, .006); b.cap('head', E(a0, 0), E(a1, 0), .0058, None, .005)
b.cut('head', [.094, 1.836, 1.50], [.022, .016, .085], .022); b.cut('head', [.120, 1.918, 1.30], [.016, .030, .045], .02)
for a_, c_, r_ in (([.047, 1.922, 1.45], [.027, 1.872, 1.665], .012), ([.101, 1.882, 1.350], [.080, 1.868, 1.455], .0085), ([.099, 1.868, 1.345], [.076, 1.852, 1.470], .007), ([.108, 1.822, 1.180], [.074, 1.803, 1.40], .013), ([.020, 1.905, 1.52], [.013, 1.878, 1.65], .008), ([.112, 1.895, 1.31], [.118, 1.870, 1.20], .012), ([.066, 1.830, 1.58], [.050, 1.822, 1.665], .009)): b.cap('head', a_, c_, r_, r_ * .62, .008)
JR = -7.; hinge = V(0, 1.80, 1.24)
def J(*q): return hinge + rot(-JR) @ (V(*q) - hinge)
b.cap('jaw', J(0, 1.752, 1.30), J(0, 1.744, 1.62), .046, .030, .012); b.cap('jaw', J(.052, 1.765, 1.24), J(.030, 1.752, 1.63), .032, .021, .02); b.ell('jaw', J(0, 1.745, 1.645), [.034, .025, .032], .015); b.cap('jaw', J(.082, 1.79, 1.215), J(.070, 1.765, 1.32), .040, .026, .025)
for q in range(5): b.cap('jaw', J(.050 - q * .003, 1.742, 1.36 + q * .055), J(.043 - q * .003, 1.738, 1.385 + q * .055), .011, .009, .006)
b.cut('jaw', J(0, 1.7795, 1.56), [.030, .011, .15], .006)
# --- wing arm
b.cap('waR', [.10, 1.30, .32], [.22, 1.42, .27], .115, .085, .06); b.cap('waR', [.17, 1.40, .28], [.76, 1.71, .085], .078, .046, .05); b.cap('waR', [.26, 1.42, .33], [.62, 1.65, .16], .048, .030, .03); b.ell('wbR', [.78, 1.72, .08], [.052, .052, .052], .02); b.cap('wbR', [.80, 1.735, .10], [1.28, 1.93, .39], .046, .031, .025); b.cap('wbR', [.82, 1.72, .15], [1.12, 1.86, .33], .033, .022, .02); b.ell('wcR', [1.30, 1.94, .40], [.042, .042, .042], .018)
A = b.arrays(); say('muscles', len(A)); v, f = polygonise(A, [0, -.02, -3.2], [1.4, 2.1, 1.8], RES); say('raw', len(v), 'verts', len(f), 'tris')
import fast_simplification as fs
v = v.astype(np.float32); vv = v.copy(); v, f = fs.simplify(vv, f.astype(np.int32), target_count=TRIS, agg=4); v = v.astype(float); n = grads(A, v); say('simplified', len(f))
fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]);
if (fn * n[f].mean(1)).sum() < 0: f = f[:, ::-1]
bn = [q[0] for q in b.bones]; bi = {q: i for i, q in enumerate(bn)}; side = np.array([[bi.get(q[:-1] + 'L', i) if q[-1] in 'LR' and q[:-1] + 'R' in bi else i, bi.get(q[:-1] + 'R', i) if q[-1] in 'LR' and q[:-1] + 'R' in bi else i] for i, q in enumerate(bn)]); W = skin(A, v, len(bn), side)
M = Mesh(); M.add(v, f, 0, None, W); one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1))
def hard(pts, rad, mat, bone, mirror=True, **k):
    q, g, s = sweep(pts, rad, **k)
    if mirror: L = bone[:-1] + 'L' if bone[-1] == 'R' else bone; M.mirror(q, g, mat, s, one(len(q), bone), one(len(q), L))
    else: M.add(q, g, mat, s, one(len(q), bone))
# --- horns, cheek spikes, claws, teeth, dorsal spines (materials: 1 horn, 2 tooth)
hard([V(.062, 1.965, 1.225), V(.100, 2.045, 1.12), V(.135, 2.095, .96), V(.150, 2.125, .78), V(.138, 2.185, .62)], [.040, .036, .027, .016, .003], 1, 'head', n=44, seg=18, ridge=.035, rn=15)
hard([V(.100, 1.90, 1.20), V(.160, 1.915, 1.08), V(.195, 1.955, .94)], [.024, .016, .002], 1, 'head', n=22, seg=12, ridge=.03, rn=8); hard([V(.104, 1.845, 1.18), V(.160, 1.825, 1.09), V(.190, 1.835, .99)], [.019, .012, .002], 1, 'head', n=16, seg=10); hard([V(.074, 1.765, 1.20), V(.110, 1.725, 1.12), V(.128, 1.715, 1.04)], [.015, .010, .002], 1, 'jaw', n=14, seg=9)
for i in range(4): z = 1.27 + i * .045; hard([V(.088 - i * .003, 1.975 - i * .006, z), V(.100, 2.003 - i * .008, z - .022), V(.104, 2.022 - i * .010, z - .05)], [.0115 - i * .0015, .007, .001], 1, 'head', n=8, seg=8)
hard([V(0, 1.885, 1.665), V(0, 1.915, 1.655), V(0, 1.940, 1.625)], [.015, .009, .001], 1, 'head', False, n=10, seg=10)
for tips, bone in ((fp, 'fcR'), (hp, 'bcR')):
    for e, d in tips: d = d / np.linalg.norm(d); hard([e + d * .008 + V(0, .012, 0), e + d * .045 + V(0, .016, 0), e + d * .082 + V(0, -.008, 0), e + d * .100 + V(0, -.036, 0)], [.0165, .0150, .0085, .001], 1, bone, n=14, seg=10, flat=.78)
r = np.random.default_rng(4)
for i in range(13): t = i / 12; z = 1.40 + t * .275; x = .057 - .017 * t; L = (.040 if i in (9, 10) else .030 if i == 3 else .016) * (.85 + .3 * r.random()); y = 1.788 - t * .006; hard([V(x, y, z), V(x + .002, y - L * .6, z - .001), V(x - .002, y - L, z - .005)], [.0058, .0042, .0004], 2, 'head', n=6, seg=7)
for i in range(11): t = i / 10; q = J(.045 - .018 * t, 1.772, 1.40 + t * .235); L = (.030 if i == 9 else .013) * (.85 + .3 * r.random()); hard([q, q + V(.002, L * .6, 0), q + V(-.001, L, -.004)], [.0052, .0036, .0004], 2, 'jaw', n=6, seg=7)
LINE = catmull([V(0, 1.99, 1.10), V(0, 1.745, .92), V(0, 1.52, .70), V(0, 1.415, .40), V(0, 1.385, 0), V(0, 1.345, -.45), V(0, 1.305, -.80), V(0, 1.155, -1.28), V(0, .95, -1.74), V(0, .79, -2.2), V(0, .733, -2.66), V(0, .775, -3.05)], 400); arc = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(LINE, axis=0), axis=1))]); NS = 46
for i in range(NS):
    t = (i + .3) / NS; q = np.array([np.interp(t * arc[-1], arc, LINE[:, j]) for j in range(3)]); q2 = np.array([np.interp(t * arc[-1] + .02, arc, LINE[:, j]) for j in range(3)]); T = (q2 - q) / np.linalg.norm(q2 - q); U = np.cross(V(1, 0, 0), T); U *= np.sign(U[1] + 1e-6); d = field(A, (q + U * np.linspace(-.12, .06, 60)[:, None])); k = np.argmax(d > 0); q = q + U * np.linspace(-.12, .06, 60)[k]
    h = (.055 + .085 * np.exp(-((t - .20) / .16) ** 2) + .035 * np.exp(-((t - .5) / .2) ** 2)) * (1 - .6 * max(0, t - .7) / .3) * (.85 + .3 * r.random()); bone = 'neck2' if q[2] > .94 else 'neck' if q[2] > .68 else 'chest' if q[2] > .12 else 'spine' if q[2] > -.36 else 'hips' if q[2] > -.86 else f'tail{min(4, int((-q[2] - .86) / .46))}'
    hard([q - U * .02, q + U * h * .5 + T * h * .16, q + U * h + T * h * .62], [.030 * (.5 + h * 4.4), .021 * (.5 + h * 4.4), .0015], 1, bone, False, n=11, seg=10, flat=.42, up=(1, 0, 0))
hard([V(1.30, 1.955, .42), V(1.33, 1.995, .485), V(1.325, 1.99, .55), V(1.31, 1.955, .59)], [.019, .017, .009, .001], 1, 'wcR', n=14, seg=10)
W0 = V(1.30, 1.94, .40); TIPS = [V(2.80, 1.86, .06), V(2.52, 1.50, -.86), V(1.94, 1.26, -1.38), V(1.18, 1.12, -1.52)]; FING = [[W0, W0 * .52 + t * .48 + V(0, h, .05), t] for t, h in zip(TIPS, (.15, .16, .13, .09))]
for q in FING: hard(q, [.027, .0185, .012, .0035], 3, 'wcR', n=26, seg=9)
v, f, mat, sl, W = M.done(); say('assembled', len(v), 'verts', len(f), 'tris')
n = normals(v, f); body = mat == 0; n[body] = grads(A, v[body]); hd = 1 + 1.7 * smooth(1.02, 1.2, v[:, 2]) * smooth(1.60, 1.70, v[:, 1]) + .35 * smooth(.3, .1, v[:, 1]) * (v[:, 2] > -1.2); vs_ = v.copy(); hc_ = V(0, 1.85, 1.3); q_ = (v[:, 2] > 1.02) & (v[:, 1] > 1.55); vs_[q_] = hc_ + (v[q_] - hc_) * hd[q_][:, None]; mi, f2, uv = unwrap(vs_, f, n, TEX); v, n, mat, sl, W = v[mi], n[mi], mat[mi], sl[mi], W[mi]; say('unwrapped')
O, MK = raster(uv, f2.astype(np.int64), np.concatenate([v, n, mat[:, None], sl[:, None]], 1).astype(np.float32), TEX); say('texels', int(MK.sum()))
m = MK.astype(bool); P = O[m][:, :3].astype(float); N = O[m][:, 3:6].astype(float); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; mt = np.round(O[m][:, 6]); s = O[m][:, 7]
# --- skin fields
SPN = np.vstack([LINE[:, :]]); axis = catmull([V(0, 1.86, 1.62), V(0, 1.87, 1.20), V(0, 1.72, 1.04), V(0, 1.52, .92), V(0, 1.34, .76), V(0, 1.12, .40), V(0, 1.08, -.1), V(0, 1.1, -.62)] + TAIL[1:], 500); AT = np.gradient(axis, axis=0); AT /= np.linalg.norm(AT, axis=1, keepdims=True); atree = cKDTree(axis); alen = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(axis, axis=0), axis=1))])
LEG = [(V(.27, 1.05, .52), V(.335, .68, .41)), (V(.335, .68, .41), V(.346, .2, .52)), (V(.346, .12, .5), V(.346, .05, .85)), (V(.2, 1.1, -.62), V(.31, .74, -.43)), (V(.31, .74, -.43), V(.3, .41, -.87)), (V(.3, .41, -.87), V(.312, .12, -.76)), (V(.312, .1, -.8), V(.312, .05, -.45)), (V(.17, 1.4, .28), V(.78, 1.72, .08)), (V(.78, 1.72, .08), V(1.3, 1.94, .4))]
def flowf(Q, Nn):
    ax = np.abs(Q[:, 0]); X = Q.copy(); X[:, 0] = ax; _, i = atree.query(X); F = AT[i].copy(); dist = np.linalg.norm(X - axis[i], axis=1); best = np.where(ax < .16, dist * .55, dist)
    for a, c in LEG: d = c - a; t = np.clip(((X - a) @ d) / (d @ d), 0, 1); e = np.linalg.norm(X - a - t[:, None] * d, axis=1) * 1.35; g = e < best; best[g] = e[g]; F[g] = d / np.linalg.norm(d)
    F[:, 0] *= np.where(Q[:, 0] < 0, -1, 1); return F
def bellyf(Q, Nn): _, i = atree.query(np.c_[np.zeros(len(Q)), Q[:, 1:]]); U = np.cross(AT[i], V(1, 0, 0)); U *= np.sign(U[:, 1:2] + 1e-9); dn = -np.sum(Nn * U, 1); hw = np.interp(alen[i], [0, .35, .6, 1.1, 1.6, 2.4, 3.2, 4.6], [.028, .05, .062, .085, .125, .12, .065, .015]); return smooth(1.12, .86, np.abs(Q[:, 0]) / hw) * smooth(.12, .42, dn) * smooth(.45, .6, alen[i]), alen[i]
def sizef(Q):
    X = np.abs(Q); z = Q[:, 2]; y = Q[:, 1]; o = np.full(len(Q), .034); head = smooth(1.08, 1.26, z) * smooth(1.6, 1.72, y); o = mix(o, np.full(len(Q), .0125), head[:]) if False else o * (1 - head) + .0095 * head; muz = smooth(1.4, 1.62, z) * head; lip = np.exp(-((y - 1.797) / .012) ** 2) * (z > 1.32) * head; nose = smooth(1.86, 1.9, y) * smooth(1.40, 1.5, z) * head; o = o * (1 + .75 * lip + .9 * nose); o *= 1 - .5 * smooth(.45, .12, y) * (z > -1.2); o *= 1 - .45 * smooth(.2, .9, X[:, 0]) * smooth(1.3, 1.5, y) * (1 - head); o *= 1 - .6 * smooth(-1.3, -3.0, z); up = smooth(1.05, 1.35, y) * (X[:, 0] < .3) * (1 - head); return np.clip(o * (1 + .30 * up) * (1 - .22 * smooth(1.05, .8, y)), .0075, .05)
bm = f2[(mat[f2] == 0).all(1)]; sd, ss = scatter(v, bm, sizef); say('scales', len(sd)); _, ni = cKDTree(v).query(sd); fl = flowf(sd, n[ni]); 
sk = mt == 0; Ps, Ns = P[sk], N[sk]; h, who, ed = shingles(Ps, Ns, sd, ss, fl); size = ss[who]; bel, al = bellyf(Ps, Ns); say('shingled')
hm = np.zeros(len(P)); hs = h * size * .52; pf = (al / .052) % 1.; ply = np.clip(pf * 1.15, 0, 1) * .011 + .003 * smooth(.0, .06, pf) - .006 * smooth(.93, 1., pf); hs = hs * (1 - bel) + ply * bel
fine = noise3(Ps, 420., 3); med = noise3(Ps, 60., 4); big = noise3(Ps, 7., 4); hs += (fine - .5) * .0016 + (med - .5) * .0036
for j, (c, rr) in enumerate(((V(.335, .68, .47), .10), (V(.30, .44, -.80), .08), (V(.31, .76, -.52), .10), (V(.346, .22, .55), .06))): X = np.abs(Ps) * V(1, 0, 0) + Ps * V(0, 1, 1); d = np.linalg.norm(X - c, axis=1); hs += .0030 * smooth(rr, rr * .3, d) * np.sin(X[:, 1] * 330 + (med - .5) * 9)
hm[sk] = hs
hk = mt == 1; hm[hk] = (noise3(np.c_[P[hk][:, 0] * 1, P[hk][:, 1], P[hk][:, 2]], 90., 4) - .5) * .005 + .0016 * np.sin(s[hk] * 95 + noise3(P[hk], 30., 2) * 5); fk = mt == 3; hm[fk] = (noise3(P[fk], 70., 4) - .5) * .004
# --- colour, roughness, glow
rid = np.random.default_rng(2).random(len(sd)); rs = rid[who]; dors = smooth(.05, .85, Ns[:, 1]) * smooth(.9, 1.3, Ps[:, 1]) * (np.abs(Ps[:, 0]) < .35) ; ext = np.maximum(smooth(.50, .10, Ps[:, 1]) * (Ps[:, 2] > -1.4), np.maximum(smooth(-1.6, -3., Ps[:, 2]), smooth(.5, 1.2, np.abs(Ps[:, 0]))))
C = mix(hexc('#5e0f0b'), hexc('#8a2012'), smooth(.25, .75, big)); C = mix(C, hexc('#33090a'), smooth(.40, .85, rs) * .7); C = mix(C, hexc('#a8481f'), smooth(.88, 1., rs) * .45); blot = smooth(.50, .66, noise3(Ps * V(1, 1, .55), 11., 3)); C = mix(C, hexc('#1b1214'), np.clip(dors * (.62 + .5 * blot) + ext * .88, 0, .96)); flank = smooth(1.02, .82, Ps[:, 1]) * (1 - ext); C = mix(C, hexc('#8a4a26'), flank * .5)
C = C * (.42 + .86 * np.clip(h, 0, 1))[:, None] * (.82 + .36 * med)[:, None]; C = mix(C, hexc('#0a0506'), smooth(.74, 1.0, ed) * .88 * (1 - bel)); bc = mix(hexc('#c9a06a'), hexc('#8a5a34'), smooth(.3, .8, noise3(Ps, 22., 4))) * (.55 + .6 * smooth(0, .5, pf))[:, None]; bc = mix(bc, hexc('#1a0f0c'), smooth(.93, .99, pf) * .8 + smooth(.02, 0, pf) * .5); C = mix(C, bc, bel)
face = smooth(1.24, 1.5, Ps[:, 2]) * smooth(1.68, 1.76, Ps[:, 1]); C = mix(C, C * V(.55, .5, .52), face * .55); eye = smooth(.052, .024, np.linalg.norm(np.abs(Ps) * V(1, 0, 0) + Ps * V(0, 1, 1) - EY, axis=1)); C = mix(C, hexc('#0c0708'), eye * .85); inm = smooth(-.35, -.75, Ns[:, 1]) * (Ps[:, 2] > 1.34) * (Ps[:, 1] > 1.775) * (np.abs(Ps[:, 0]) < .042) + smooth(.4, .8, Ns[:, 1]) * (Ps[:, 2] > 1.34) * (Ps[:, 1] < 1.775) * (Ps[:, 1] > 1.70) * (np.abs(Ps[:, 0]) < .034); C = mix(C, hexc('#6b1a1c'), np.clip(inm, 0, 1) * .9)
rgb = np.zeros((len(P), 3)); rough = np.full(len(P), .6); em = np.zeros((len(P), 3)); rgb[sk] = C; rough[sk] = np.clip(.80 - .24 * h + .26 * (fine - .5) + .06 * bel - .45 * inm, .22, .95); ember = smooth(.80, .97, ed) * smooth(.55, .8, noise3(Ps, 4.2, 3)) * smooth(.62, .85, Ps[:, 1]) * (1 - bel) * (1 - face) * (Ps[:, 2] > -1.5); em[sk] = hexc('#ff5a12') * (ember * .75)[:, None]
ph, sh = P[hk], s[hk]; hn = noise3(ph, 45., 4); hc = mix(hexc('#3a2b26'), hexc('#0d0b0c'), smooth(.0, .55, sh)); hc = mix(hc, hexc('#8a6d52'), smooth(.55, .85, hn) * .35 * (1 - sh)); hc = mix(hc, hexc('#5b4638'), smooth(.86, 1., sh) * .5); rgb[hk] = hc * (.7 + .6 * hn)[:, None]; rough[hk] = .36 + .25 * hn
tk = mt == 2; rgb[tk] = mix(hexc('#b89a62'), hexc('#efe4c8'), smooth(.05, .6, s[tk])); rough[tk] = .28; rgb[fk] = mix(hexc('#4a1410'), hexc('#150c0d'), smooth(.1, .8, s[fk])) * (.7 + .6 * noise3(P[fk], 60., 3))[:, None]; rough[fk] = .55
H = np.zeros((TEX, TEX)); H[m] = hm; ao = occlusion(A, P, N); ao[mt != 0] = np.maximum(ao[mt != 0], .55); cav = np.zeros((TEX, TEX)); cav[m] = hm; lo = gaussian_filter(cav, TEX / 340.) / np.maximum(gaussian_filter(m.astype(float), TEX / 340.), .05); cv = np.clip((hm - lo[m]) * 210, -1, 1); rgb *= (1 + .34 * cv)[:, None]; say('coloured')
nm = height_normal(H, O[..., :3], O[..., 3:6], MK)
def img(a, S=None, lin=False): q = np.zeros((TEX, TEX, 3)); q[m] = a; q = bleed(q, MK); q = q if lin else srgb(q); return Image.fromarray((np.clip(q, 0, 1) * 255 + .5).astype(np.uint8))
orm = np.stack([np.clip(ao * (1 + .3 * cv), 0, 1), rough, np.zeros(len(P))], 1); nmi = bleed(nm, MK) * .5 + .5; nmi = Image.fromarray((nmi * 255 + .5).astype(np.uint8))
# --- wing membranes: sagging skin between the fingers, veins and thin worn edges
def wing():
    U = 30; shp = lambda q, t: catmull(q, 41)[np.clip((t * 40).round().astype(int), 0, 40)]; rows = [FING[0], FING[1], FING[2], FING[3], [V(.80, 1.71, .06), V(.62, 1.40, -.42), V(.62, 1.20, -1.04)], [V(.17, 1.36, .20), V(.18, 1.30, -.30), V(.16, 1.24, -.80)]]; vs, fs_, us, wt = [], [], [], []; K = 12; bw = ['wcR', 'wcR', 'wcR', 'wcR', 'wbR', 'chest']; t = np.linspace(.0, .985, U); base = 0
    for q in range(5):
        a, c = shp(rows[q], t), shp(rows[q + 1], t)
        for j in range(K + 1):
            w = j / K; p_ = a * (1 - w) + c * w; bow = np.sin(np.pi * w); chord = np.linalg.norm(a - c, axis=1); inward = (p_[0] - p_); p_ = p_ + inward * (bow * .17 * smooth(.35, 1., t))[:, None]; p_[:, 1] -= bow * chord * .10; vs.append(p_); us.append(np.stack([np.full(U, (q + w) / 5 * .98 + .01), t * .98 + .01], 1)); m_ = np.zeros((U, len(bn))); m_[:, bi[bw[q]]] += 1 - w; m_[:, bi[bw[q + 1]]] += w; 
            if q == 3: m_ = np.zeros((U, len(bn))); m_[:, bi['wcR']] = 1 - w; m_[:, bi['wbR']] = w
            wt.append(m_)
        for j in range(K):
            for i in range(U - 1): o = base + j * U + i; fs_ += [[o, o + 1, o + U], [o + U, o + 1, o + U + 1]]
        base += (K + 1) * U
    return np.vstack(vs), np.array(fs_), np.vstack(us), np.vstack(wt)
wv, wf, wu, ww = wing(); L = wv.copy(); L[:, 0] *= -1; wl = ww.copy()
for q in ('wa', 'wb', 'wc'): wl[:, bi[q + 'L']] = ww[:, bi[q + 'R']]; wl[:, bi[q + 'R']] = 0
WT = TEX // 2 * 1; WO, WM = raster(wu, wf, np.c_[wv, wu].astype(np.float32), WT); wm = WM.astype(bool); wp = WO[wm][:, :3].astype(float); wq = WO[wm][:, 3:]; warp = np.stack([noise3(wp + o, 5., 4) for o in (0, 9, 21)], 1) - .5
def veins(f_, wd): k = np.abs(noise3(wp + warp * .22, f_, 2) - .5); return smooth(wd, 0, k)
v1, v2, v3 = veins(4.2, .035), veins(11., .05), veins(31., .08); fing = np.abs(((wq[:, 0] * 5) % 1) - .5) * 2; root = 1 - wq[:, 1]; g1 = noise3(wp, 9., 5); g2 = noise3(wp, 160., 3); wr = np.sin((wq[:, 0] * 5) % 1 * 40 + g1 * 14) * smooth(.3, .9, fing)
wc = mix(hexc('#7a1f12'), hexc('#c65a28'), smooth(.25, .75, g1) * smooth(1., .15, fing)); wc = mix(wc, hexc('#2a0f0e'), np.clip(smooth(.72, 1., fing) * .7 + root * .35, 0, .9)); wc = mix(wc, hexc('#3c0c0c'), np.clip(v1 * .8 + v2 * .5 + v3 * .22, 0, .85)); wc = mix(wc, hexc('#160b0c'), smooth(.88, 1., wq[:, 1] + (g1 - .5) * .1) * .8) * (.75 + .5 * g2)[:, None]
edge = wq[:, 1] + (noise3(wp, 22., 3) - .5) * .11; alpha = (edge < .985) & ~((noise3(wp, 15., 2) > .86) & (wq[:, 1] > .82)); wh = v1 * .0035 + v2 * .002 + v3 * .0008 + (g2 - .5) * .0007 + wr * .0011; WH = np.zeros((WT, WT)); WH[wm] = wh; wn = height_normal(WH, WO[..., :3], WO[..., :3], WM)
def wimg(a, lin=False): q = np.zeros((WT, WT, 3)); q[wm] = a; q = bleed(q, WM); return ((q if lin else srgb(q)).clip(0, 1) * 255 + .5).astype(np.uint8)
al_ = np.full((WT, WT), 255, np.uint8); al_[wm] = alpha * 255; wcol = Image.fromarray(np.dstack([wimg(wc), al_])); worm = Image.fromarray(wimg(np.stack([1 - .4 * smooth(.7, 1., fing), .52 + .2 * g2 - .15 * v1, np.zeros(len(wp))], 1), True)); wnm = Image.fromarray(((bleed(wn, WM) * .5 + .5) * 255 + .5).astype(np.uint8))
# --- eyes: slit pupil, fibrous iris, dark limbal ring
def ball(c, rad, seg=24): th = np.linspace(0, np.pi, seg // 2 + 1); ph_ = np.linspace(0, 2 * np.pi, seg + 1); a, q = np.meshgrid(th, ph_, indexing='ij'); d = np.stack([np.sin(a) * np.cos(q), np.sin(a) * np.sin(q), np.cos(a)], 2).reshape(-1, 3); g = []; [g.extend([[i * (seg + 1) + j, (i + 1) * (seg + 1) + j, i * (seg + 1) + j + 1], [i * (seg + 1) + j + 1, (i + 1) * (seg + 1) + j, (i + 1) * (seg + 1) + j + 1]]) for i in range(seg // 2) for j in range(seg)]; return d, np.array(g)
d, g = ball(None, 1); ev, ef, en, eu = [], [], [], []; 
for sgn in (1, -1): look = V(sgn * .88, .02, .47); look /= np.linalg.norm(look); X_ = np.cross(V(0, 1, 0), look); X_ /= np.linalg.norm(X_); Rm = np.stack([X_, np.cross(look, X_), look], 1); q = d @ Rm.T; ev.append(q * .0268 + EY * V(sgn, 1, 1) + V(-sgn * .0035, 0, 0)); en.append(q); eu.append(np.c_[.5 + d[:, 0] * .5 * .98, .5 - d[:, 1] * .5 * .98]); ef.append(g + len(d) * (0 if sgn > 0 else 1))
ES = 256; yy, xx = np.mgrid[0:ES, 0:ES] / (ES - 1) * 2 - 1; rr = np.hypot(xx, yy); an = np.arctan2(yy, xx); fib = noise3(np.stack([np.cos(an) * 5, np.sin(an) * 5, rr * 1.2], -1).reshape(-1, 3), 2.6, 4).reshape(ES, ES); iris = mix(hexc('#ffc21a'), hexc('#c23c06'), smooth(.25, .72, rr + (fib - .5) * .4)); iris = iris * (.45 + 1.1 * fib)[..., None]; pup = smooth(.17, .11, np.abs(xx) / np.sqrt(np.clip(1 - (yy / .66) ** 2, .02, 1)) * 1.) * (np.abs(yy) < .66); iris = mix(iris, V(0, 0, 0), pup); iris = mix(iris, hexc('#0a0504'), smooth(.66, .76, rr)); ecol = Image.fromarray((srgb(iris) * 255).astype(np.uint8)); eem = Image.fromarray((srgb(iris * .55) * 255).astype(np.uint8)); ew = one(len(d) * 2, 'head')
parts = [dict(name='skin', v=v, n=n, uv=uv, f=f2, w=W, color=img(rgb), orm=img(orm, lin=True), normal=nmi, emit=img(em)), dict(name='membrane', v=np.vstack([wv, L]), n=np.vstack([normals(wv, wf), normals(L, wf[:, ::-1])]), uv=np.vstack([wu, wu]), f=np.vstack([wf, wf[:, ::-1] + len(wv)]), w=np.vstack([ww, wl]), color=wcol, orm=worm, normal=wnm, double=True), dict(name='eye', v=np.vstack(ev), n=np.vstack(en), uv=np.vstack(eu), f=np.vstack(ef), w=ew, color=ecol, emit=eem, rough=.06)]
write_glb(OUT, b.bones, parts); say('saved', OUT, os.path.getsize(OUT) // 1024, 'KB', 'tris', sum(len(q['f']) for q in parts))
