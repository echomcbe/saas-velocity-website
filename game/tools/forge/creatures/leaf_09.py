"""LEAF 09. BAMBUDAO, the grandmaster of the grove.

One idea: a seated mountain range in the shape of a panda: his shoulders, back, knees are peaks of wet ink with ridges and cliffs, mist lies in the valleys between arm and belly, a few great bamboos stand on the ridges; only face, belly and paws are fur.
Power: the grove on its shoulders, it lays both paws on the ground, the ink runs into the ground and a hundred stalks come up out of it, Grove of a Hundred Staffs
Real animal, still readable: a giant panda, by the round ears, the dark limbs and the way it sits. Everything else is painted or grown: a crown of bamboo, a grove on its back, fur like torn paper.
What cannot be: one landscape runs through all four limbs, as if the body were a sheet laid over the mountains.
For the effects builder: the bamboo on its back sways in a wind of its own; one leaf falls all the time and never arrives.
Motif: the upright stroke. Big: the seated mountain. Medium: ink limbs, the grove on back and shoulders. Small: leaves, joints.
Colour: cream, ink green, jade, pale gold. The light: pale gold mist between the hills.
Differs from the others of the class: the calm one, cream and ink instead of bright green; seated, broad, upright strokes."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
GLOW = '#e8dca0'
K = Leafy('leaf_09'); K.joint = 0.07; b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(9)
K.paint('bam', ['#2f6a4a', '#5fae6a', '#b8d86a'], lambda P, N, t, x, c, e: (c * (1 - .35 * smooth(.10, .02, np.abs((t * 9) % 1 - .02)))[:, None], .012 * smooth(.10, .02, np.abs((t * 9) % 1 - .02)), e), rough=.45)
def rockart(P, N, t, x, c, e):
    """A peak in wet ink: black at the crest, brushed down in dry strokes, gone into pale mist at its foot."""
    n = noise3(P, 2.2, 3) - .5; st_ = noise3(np.c_[P[:, 0] * 7, P[:, 1] * 1.3, P[:, 2] * 7], 1.5, 3); q = np.clip(t + .22 * n + .30 * (x - .5) * smooth(0, .4, t), 0, 1); c = ramp(['#dfe2cc', '#b4c0aa', '#6f8a7c', '#2f453e', '#111c1a', '#070d0c'], q); c = mix(c, hexc('#cfd6c0'), .55 * smooth(.54, .66, st_) * smooth(.95, .35, t) * (1 - x)); c = mix(c, hexc('#4f8a5a'), .45 * smooth(.35, .8, N[:, 1]) * smooth(.75, .35, t) * smooth(.1, .3, t)); return c, .012 * st_, c * 0
K.paint('rock', ['#ffffff'], rockart, rough=.55); K.paint('leaf', ['#1f5a44', '#4fae7a', '#c8e08a'], veined('#f0f4c0', 9, .06, amt=.3), rough=.6); K.paint('leafg', ['#8a8a3a', '#d8c86a', '#fff0b0'], veined('#ffffff', 9, .06, amt=.3), rough=.6); K.paint('claw', ['#1a2a24', '#3a4a3a'], rough=.5)
K.pal('tuft', ['#d8c8a0', '#f5efdc', '#fffaf0'])
# ---- the seated mountain
H = 1.30; hc = V(0, 2.20, .42); K.H, K.hc, K.S, K.L = H, hc, 1.2, 1.; M = lambda x, y, z: hc + V(x, y, z); K.nk, K.nb = [V(0, 1.72, .14), hc], V(0, 1.72, .14); K.tail = [V(0, .3, -1.), V(0, .3, -1.2)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .60, -.22]); B('spine', 'hips', [0, 1.00, -.18]); B('chest', 'spine', [0, 1.45, -.02]); B('neck', 'chest', [0, 1.80, .16]); B('head', 'neck', M(0, -.16, -.16)); B('jaw', 'head', M(0, -.20, .08))
b.ell('hips', [0, .66, -.20], [.98, .68, .86], .25); b.ell('spine', [0, 1.05, -.12], [.92, .74, .80], .30); b.ell('chest', [0, 1.52, .0], [.80, .50, .60], .25); b.cap('neck', [0, 1.62, .04], M(0, -.06, -.10), .56, .46, .25)
K.bleg = [V(.62, .52, .02), V(.86, .56, .70), V(.74, .30, 1.18)]
for q, p in zip(('ba', 'bb', 'bc'), K.bleg): K.pair(q, {'ba': 'hips', 'bb': 'ba', 'bc': 'bb'}[q], p)
b.cap('baR', [.60, .48, .08], [.84, .46, .68], .43, .36, .16); b.cap('bbR', [.84, .44, .68], [.76, .30, 1.14], .34, .26, .10); b.ell('bcR', [.76, .36, 1.28], [.25, .31, .17], .08, rot(-18, 8, 0))
for i, a in enumerate((-1.0, -.5, 0, .5, 1.0)): p = V(.76 + .20 * np.sin(a), .52 + .11 * np.cos(a), 1.34); b.ell('bcR', p, [.066, .085, .066], .03); K.claws.append(('bcR', p + V(0, .05, .05), V(a * .2, .7, .7), 1.))
AR = [V(.70, 1.52, .10), V(1.10, 1.02, .38), V(.84, .80, .98)]; K.column('f', 'chest', AR, [.36, .25, .20], k=.35, swell=1.16); b.ell('faR', AR[0] + V(.06, .02, .02), [.34, .36, .36], .14); b.ell('fbR', AR[1] + V(.02, -.04, -.04), [.24, .24, .24], .06); b.ell('fbR', AR[2] + V(-.01, -.01, .08), [.20, .17, .20], .08)
for i in range(4): p = AR[2] + V(.14 - .095 * i, -.02, .23); d = unit(V(-.05, -.55, .8)); b.cap('fbR', p, p + d * .10, .064, .056, .03); K.claws.append(('fbR', p + d * .17, unit(d + V(0, -.4, 0)), .8))
# ---- head: broad bear skull, short muzzle, round ears
b.ell('head', hc, [.50, .42, .45], .10); b.ell('head', M(.26, -.10, .08), [.26, .27, .29], .12); b.cap('head', M(0, -.03, .28), M(0, -.115, .60), .235, .145, .12); b.ell('head', M(0, -.050, .725), [.105, .072, .060], .02); b.ell('jaw', M(0, -.25, .34), [.17, .09, .22], .08); b.cap('head', M(.11, .13, .36), M(.27, .07, .28), .085, .075, .08)
b.ell('head', M(.37, .37, -.06), [.165, .175, .095], .05, rot(0, 18, -25)); b.cut('head', M(.385, .385, .045), [.10, .11, .06], .04, rot(0, 18, -25)); b.cut('head', M(.042, -.055, .775), [.020, .017, .03], .008)
K.nz = .58; K.mouth(-.200, .34, .58, .0030, .070, 5.); K.nos = [M(.042, -.055, .77)]
from eyes import alive
import hero
from hero import eye_paint
EY = [(-1.02, -.14), (-.70, .22), (-.10, .40), (.52, .38), (1.02, .06), (.90, -.32), (.40, -.56), (-.24, -.58), (-.78, -.44)]
def eyefn(x, y, shape, **k): c, e = eye_paint(x, y, shape, top='#5a4a1a', low='#f0d88a', slit=.01, tall=.01, iris=k['iris'], edge=k['edge'], glow=.1, spark=0., lash='#0c1a16'); return alive(c, e, x, y, iris=k['iris'], pupil=(.46, .46), calm=.3, edge=k['edge'], glow=.6)
hero.eye_paint = eyefn
K.freeze()
EYP, EYN = K.hit(M(.185, .025, .10), V(.40, .02, 1), .8); EYD = unit(EYN + V(.05, .0, .25)); EYC = EYP - EYN * .030
def eyeb(P, N, t, x, c, e):          # a small black-brown eye with a warm ring and one fixed light
    f = np.clip((t - .5) * 2, 0, 1) ** 1.3; an = noise3(N * 9., 1., 3); c = ramp(['#060a0a', '#060a0a', '#0c1210', '#5a3a16', '#c08a34', '#e8c060', '#8a5a22', '#080808', '#040404', '#040404'], f); ir = smooth(.26, .34, f) * smooth(.72, .66, f); c = c * (1 - .35 * ir * smooth(.45, .62, an))[:, None]; sp = smooth(.980, .990, N @ unit(EYD + V(-.05, .42, .20))); return mix(c, hexc('#fffcf0'), sp), 0 * t, c * (.30 * ir)[:, None] + sp[:, None] * .9
K.paint('eyeb', ['#ffffff'], eyeb, rough=.12); K.orb(EYC, (.066, .060, .058), 'eyeb', 'head', EYD, 21, 28, mirror=True)
# ---- peaks, bamboo, mist
def stalk(P_, r, bone, leaves, L, seed=0, mirror=False):
    C = K.tube(P_, [r, r * .92, r * .70], 'bam', bone, 26, 9, mirror); g = np.random.default_rng(seed); T = unit3(np.gradient(C, axis=0)); it = []
    for i in range(leaves): j = int(lerp(11, 25, i / max(1, leaves - 1))); a = i * 2.4; o_ = V(np.cos(a), 0, np.sin(a)); it += [(C[j], T[j] * .35 + o_ + V(g.normal(0, .2), -.15 * q_, g.normal(0, .2)), V(0, 1, .2), L * g.uniform(.7, 1.15), L * .105, -.35) for q_ in (0, 1.6)]
    K.blades(it, 'leaf', bone, 'lance', 9, 3, fold=.25, thick=.06, mirror=mirror)
def peak(o, h, r, bone, seed, lean=(0, 0), m=15, n=40):
    """A real mountain: ridges that run down from the top, gullies between them, a lower second top, ledges."""
    g = np.random.default_rng(seed); p1, p2, p3 = g.uniform(0, 6.28, 3); t = np.linspace(0, 1, m) ** 1.15; a = np.linspace(0, 2 * PI, n + 1); T, A_ = np.meshgrid(t, a, indexing='ij'); rg = 1 - np.abs(np.sin(2.5 * A_ + p1 + .5 * np.sin(T * 5 + p2))) ** .8; r2 = 1 - np.abs(np.sin(5.5 * A_ + p2 + .8 * np.sin(T * 7)))
    R_ = r * (.03 + .97 * T ** .80) * (1 + (.34 * (rg - .45) + .14 * (r2 - .4)) * smooth(0, .3, T)); y = h * ((1 - T) ** 1.18 + .035 * np.sin(T * 17 + 2 * np.sin(A_ * 2 + p3)) * T * (1 - T) * 4) + h * .17 * np.exp(-(np.angle(np.exp(1j * (A_ - p3))) / .55) ** 2) * np.exp(-((T - .42) / .16) ** 2) - .10 * T ** 4
    v = V(*o) + np.stack([R_ * np.sin(A_) + lean[0] * h * (1 - T) ** 1.3, y, R_ * np.cos(A_) + lean[1] * h * (1 - T) ** 1.3], -1).reshape(-1, 3); M_ = n + 1; F = np.array([q for i in range(m - 1) for j_ in range(n) for q in ([i * M_ + j_, (i + 1) * M_ + j_, i * M_ + j_ + 1], [i * M_ + j_ + 1, (i + 1) * M_ + j_, (i + 1) * M_ + j_ + 1])]); K.mesh(v, F, (1 - T).ravel() ** 1.1, np.clip(rg, 0, 1).ravel(), 'rock', bone); return V(*o) + V(lean[0] * h, h, lean[1] * h)
TP = [peak((.70, 1.34, -.06), 1.42, .66, 'chest', 3, (.10, -.05)), peak((-.70, 1.34, -.06), 1.02, .64, 'chest', 8, (-.14, -.04)), peak((.06, 1.20, -.58), 1.72, .74, 'chest', 5, (-.10, -.06))]
for sd, k in ((1, 1.), (-1, .86)): peak((sd * 1.02, 1.04, .16), .66 * k, .40, 'fa' + 'RL'[sd < 0], 11 + sd, (sd * .10, 0)); peak((sd * .86, .50, -.44), .86 * k, .54, 'hips', 15 + sd, (sd * .16, -.10)); peak((sd * .88, .62, .60), .50 * k, .36, 'ba' + 'RL'[sd < 0], 21 + sd, (sd * .10, .04))
def bamboo(o, tip, r, bone, seed, L=.66):
    o, tip = V(*o), V(*tip); bn = B(f'grove{seed}', bone, o); C = K.tube([o - V(0, .15, 0), lerp(o, tip, .35) + V(0, .12, 0), lerp(o, tip, .72) + V(0, .10, 0), tip], [r, r * .94, r * .75, r * .35], 'bam', bn, 22, 7); g = np.random.default_rng(seed); it = []
    for i in range(15): j = int(lerp(9, 21, i / 14)); a = i * 2.4 + seed; d = V(np.cos(a), .15, np.sin(a)); it += [(C[j], d + V(g.normal(0, .15), q_, g.normal(0, .15)), V(0, 1, .1), L * g.uniform(.75, 1.15), L * .085, -.32) for q_ in (.1, -.5)]
    K.leaflets(it, 'leaf', bn, fold=.35)
for q in (((.98, 1.95, -.28), (1.42, 3.70, -.42), .062, 1), ((.42, 2.10, -.46), (.60, 4.05, -.72), .070, 2), ((-.92, 1.75, -.25), (-1.38, 3.20, -.50), .058, 3), ((-.34, 2.05, -.62), (-.56, 3.62, -.98), .062, 4), ((1.02, 1.02, -.62), (1.62, 2.30, -1.0), .048, 5)): bamboo(q[0], q[1], q[2], 'chest' if q[3] < 5 else 'hips', q[3])
K.glassy(.9)
def mistart(P, N, x): n = noise3(P * V(1.1, 2.6, 1.1), 1.5, 3); a = smooth(1., .05, np.abs(x)) * smooth(.34, .66, n) * .72; c = np.tile(hexc('#eef2e2'), (len(P), 1)); return c, 0 * a, a, c * .22
def veil(C, w, bone, m=40):
    C = catmull([V(*q) for q in C], m); x = np.linspace(-1, 1, 7); v = np.concatenate([C + V(0, w * q, 0) + V(0, 0, .03 * np.cos(q * 2)) for q in x]); f = np.array([g for i in range(6) for j in range(m - 1) for g in ([i * m + j, i * m + j + 1, i * m + m + j], [i * m + m + j, i * m + j + 1, i * m + m + j + 1])]); xs = np.repeat(x, m); e_ = np.tile(np.abs(np.linspace(-1, 1, m)), 7); xs = np.sign(xs + 1e-6) * np.maximum(np.abs(xs), smooth(.72, 1., e_)); [K.glass(v, f[:, ::k], xs, mistart, bone, hard=False) for k in (1, -1)]
veil([(1.35, .98, -.35), (1.30, .92, .30), (.62, .84, .82), (0, .90, .98), (-.62, .84, .82), (-1.30, .94, .30), (-1.35, 1.0, -.35)], .20, 'spine'); veil([(1.15, 1.62, .10), (.72, 1.50, .52), (.10, 1.44, .66), (-.55, 1.50, .55), (-1.15, 1.58, .12)], .13, 'chest'); veil([(1.25, .42, -.70), (.6, .34, -1.05), (0, .36, -1.15), (-.6, .34, -1.05), (-1.25, .42, -.70)], .22, 'hips')
K.claw(1.5)
# ---- skin: cream like old paper; the dark parts are ink with a country in it
def peaks(u, f, k):
    """Jagged silhouettes, high ones between low ones, never the same twice."""
    a = u * f + k * 3.7; i_ = np.floor(a); h = lambda i: .35 + .65 * np.abs(np.sin(i * 12.99 + k * 4.1)); t = a - i_; m1 = (1 - np.abs(t - .5) * 2) * h(i_); a2 = a + .5; i2 = np.floor(a2); m2 = (1 - np.abs(a2 - i2 - .5) * 2) * h(i2 + 40) * .8; return np.maximum(m1, m2)
def around(P): return np.arctan2(P[:, 0], P[:, 2] + .10) * .85 + P[:, 2] * .35
def country(P):
    """Wet black ink that thins into pale mist; in the mist stands a range of mountains, one in the arms, one in the legs."""
    u = P[:, 0] * .8 + P[:, 2] * .9; y = P[:, 1] + .07 * (noise3(P, 2.4, 3) - .5); fine = .025 * (noise3(P, 16., 2) - .5); c = np.tile(hexc('#080f0e'), (len(P), 1))
    for lo, hi, k in ((.86, 1.44, 1), (.20, .72, 2)):
        sky = smooth(hi + .10, hi - .16, y) * smooth(lo - .02, lo + .14, y); c = mix(c, mix(np.tile(hexc('#5d776c'), (len(P), 1)), hexc('#cfd6ba'), smooth(hi, lo + .16, y)), sky * .92)
        for q_, (up, am, f, dark, pale) in enumerate(((.10, .34, 3.4, '#5f7a70', '#b4c2ac'), (-.02, .27, 4.6, '#0b1614', '#3f5a50'))):
            cr = lo + up + am * peaks(u, f, k + q_ * 5) + fine; dn = np.clip((cr - y) / .30, 0, 1); c = mix(c, mix(np.tile(hexc(dark), (len(P), 1)), hexc(pale), smooth(.05, .9, dn) * (.9 if q_ == 0 else .45)), smooth(.010, -.010, y - cr) * smooth(lo - .16, lo - .02, y))
    return c
def ink(A, N, q, P):
    w = (noise3(P, 3.2, 4) - .5) * .30; C_ = lambda pts: np.vstack([np.linspace(V(*p), V(*q_), 12) for p, q_ in zip(pts[:-1], pts[1:])]); arm = smooth(.12, -.08, cKDTree(C_([lerp(AR[0], AR[1], .1), AR[1], AR[2], AR[2] + V(-.05, -.12, .4)])).query(A)[0] - .48 + w * .4) * smooth(.26, .44, A[:, 0]); leg = smooth(.12, -.08, cKDTree(C_([(.72, .42, .40), (.86, .44, .72), (.76, .34, 1.14), (.76, .40, 1.45)])).query(A)[0] - .50 + w * .4)
    band = smooth(.14, -.08, np.abs(A[:, 1] - 1.60) - .22 + w * .6) * smooth(.30, .60, A[:, 0] + .5 * (A[:, 2] < 0)); m = np.maximum(np.maximum(arm, leg), band); an = np.arctan2(A[:, 0], A[:, 2] + .1); dry = noise3(np.c_[an * 1.2, A[:, 1] * 11, 0 * an], 1.6, 3); m = np.clip(smooth(.0, .45, m - .60 * (1 - m) * dry), 0, 1); return m, country(P), .0
def far(A, N, q, P):
    """The paper itself: distant ranges in thin ink run round belly, flanks and back."""
    u = around(P); y = P[:, 1] + .02 * (noise3(P, 14., 2) - .5); c = np.tile(hexc('#f3ecd6'), (len(P), 1)); a = np.zeros(len(P)); bk = .55 + .45 * smooth(.25, -.35, A[:, 2])
    for y0, am, f, col, al in ((1.02, .52, 1.5, '#b3c0ae', .62), (.72, .42, 2.1, '#7f978a', .72), (.42, .30, 2.9, '#3b534b', .85)):
        cr = y0 + am * peaks(u, f, y0 * 9); dn = np.clip((cr - y) / .42, 0, 1); m = smooth(.010, -.010, y - cr) * (1 - smooth(.15, 1., dn)) * al * bk; c = mix(c, hexc(col), np.where(m > a, 1., .0) * smooth(0, .1, m)); a = np.maximum(a, m)
    return a * smooth(1.72, 1.55, A[:, 1]), c, 0.
def rim(A, N, q, P): m = ink(A, N, q, P)[0]; return smooth(.0, .25, m) * smooth(.8, .4, m) * .8, '#9aa896', 0.
def patch(A, N, q, P):
    """One wet brush stroke: set down heavy above the eye, dragged outwards and down until the hairs run dry."""
    x, y = np.abs(q[:, 0]) - .178, q[:, 1] + .010; t = x * .62 - y * .78; a = x * .78 + y * .62 + .9 * (t - .02) ** 2; w = .082 * np.interp(t, [-.12, -.07, .03, .16, .30], [.35, 1., .98, .62, .30]); st_ = noise3(np.c_[a * 34, t * 1.4, 0 * t], 1.5, 3); m = smooth(1.10, .88, np.abs(a) / w + .20 * (noise3(P, 9., 2) - .5)) * smooth(-.125, -.10, t) * smooth(.30, .20, t); m = m * (1 - smooth(.06, .24, t) * smooth(.46, .60, st_)); return m * (q[:, 2] > .02), ramp(['#050a09', '#101b18', '#4a6058'], np.clip(t * 3.2 + .2 + .3 * st_, 0, 1)), 0.
def nosem(A, N, q, P): D = (q - V(0, -.040, .560)) / V(.100, .068, .075); return smooth(1.15, .95, np.linalg.norm(D, axis=1)), '#0e1a18', 0.
def ears(A, N, q, P): return smooth(.245, .285, q[:, 1] + .35 * (np.abs(q[:, 0]) - .28) + .02) * (np.abs(q[:, 0]) > .17), ramp(['#070d0c', '#2a3a34'], noise3(P, 6., 2)), 0.
K.coat('#efe6cc', '#f7f0dc', '#fffaf0', 'fur', .11, marks=[far, rim, ink, patch, ears, nosem], nose='#12221e', mouthc='#8a7a68', tone=.12, gap=.34); K.shade = (.66, .70, .62)
K.pose = dict(spine=[-.05, .03, .02], chest=[.02, .06, -.02], neck=[.04, .10, .0], head=[.05, .14, .08], faL=[-.10, 0, 0], fbL=[.15, 0, 0], root=[0, -.32, 0])
from wonder import wonder
wonder(K, flow=[('leaf', .4), ('leafg', .4)], trace='leaves', power=(0, 1.9, -.4), reach=.9, colors=['#122e28', '#4fae7a', '#e8dca0'])
from solid import solid; solid(K)
K.save(res=.016, tris=40000)
