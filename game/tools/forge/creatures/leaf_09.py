"""LEAF 09. BAMBUDAO, the grandmaster of the grove.

One idea: a panda whose dark parts are wet ink, and in the ink stand mountains, mist and bamboo, painted and yet deep.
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
K = Leafy('leaf_09'); b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(9)
K.paint('bam', ['#2f6a4a', '#5fae6a', '#b8d86a'], lambda P, N, t, x, c, e: (c * (1 - .35 * smooth(.10, .02, np.abs((t * 9) % 1 - .02)))[:, None], .012 * smooth(.10, .02, np.abs((t * 9) % 1 - .02)), e), rough=.45)
K.paint('leaf', ['#1f5a44', '#4fae7a', '#c8e08a'], veined('#f0f4c0', 9, .06, amt=.3), rough=.6); K.paint('leafg', ['#8a8a3a', '#d8c86a', '#fff0b0'], veined('#ffffff', 9, .06, amt=.3), rough=.6); K.paint('claw', ['#1a2a24', '#3a4a3a'], rough=.5)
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
K.decal((.150, .020, .30), (.52, .04, .85), .062, EY, -4, .014, dict(iris=(.0, -.08, .72), edge=.05))
def eyefn(x, y, shape, **k): c, e = eye_paint(x, y, shape, top='#5a4a1a', low='#f0d88a', slit=.01, tall=.01, iris=k['iris'], edge=k['edge'], glow=.1, spark=0., lash='#0c1a16'); return alive(c, e, x, y, iris=k['iris'], pupil=(.46, .46), calm=.3, edge=k['edge'], glow=.6)
hero.eye_paint = eyefn
K.freeze()
# ---- crown and grove
def stalk(P_, r, bone, leaves, L, seed=0, mirror=False):
    C = K.tube(P_, [r, r * .92, r * .70], 'bam', bone, 26, 9, mirror); g = np.random.default_rng(seed); T = unit3(np.gradient(C, axis=0)); it = []
    for i in range(leaves): j = int(lerp(11, 25, i / max(1, leaves - 1))); a = i * 2.4; o_ = V(np.cos(a), 0, np.sin(a)); it += [(C[j], T[j] * .35 + o_ + V(g.normal(0, .2), -.15 * q_, g.normal(0, .2)), V(0, 1, .2), L * g.uniform(.7, 1.15), L * .105, -.35) for q_ in (0, 1.6)]
    K.blades(it, 'leaf', bone, 'lance', 9, 3, fold=.25, thick=.06, mirror=mirror)
GR = np.random.default_rng(12)
for i, (a, R, hgt, sp) in enumerate(((3.14, .30, 2.45, .10), (2.75, .34, 2.10, .25), (-2.75, .34, 2.25, .28), (2.35, .46, 1.85, .45), (-2.35, .46, 1.75, .48), (3.0, .62, 1.75, .35), (-2.9, .66, 1.60, .45), (1.95, .60, 1.45, .62), (-1.95, .60, 1.55, .60), (1.62, .72, 1.05, .70), (-1.62, .72, 1.15, .72), (2.6, .72, 1.25, .75), (-2.55, .74, 1.15, .78))):          # stalks out of his back and both shoulders, tallest behind the head
    d = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(V(0, 1.35, -.05) + d * R * .4, V(d[0] * R * 1.3, .75, d[2] * R * 1.3), 1.6); bn = B(f'grove{i}', 'chest', p); tip = p + V(d[0] * sp, hgt, d[2] * sp); stalk([p - n * .10, p + n * .10 + V(0, hgt * .25, 0), lerp(p, tip, .65), tip], .040 + .010 * (hgt > 1.7), bn, 10, .50, i); K.blades([(p + V(np.cos(q), 0, np.sin(q)) * .05, V(np.cos(q), .9, np.sin(q)), n, .22, .055, -.3) for q in np.arange(5) * 1.257 + i], 'leaf', bn, 'broad', 7, 3, fold=.25, thick=.06)
it = {}
for i in range(26): a = lerp(-1.9, 1.9, i / 25) + PI; p, n = K.hit(M(0, .14, -.04), V(np.sin(a), 1.15, np.cos(a)), .8); it.setdefault('leafg' if i % 4 == 0 else 'leaf', []).append((p - n * .02, n * .9 + V(np.sin(a) * .7, .3 + .4 * (i % 2), np.cos(a) * .7), V(0, 1, 0) - V(np.sin(a), 0, np.cos(a)) * .4, .42 + .12 * (i % 3), .052, -.25))
for pal, q in it.items(): K.blades(q, pal, 'head', 'lance', 11, 5, fold=.28, thick=.06)
for i, (a, L) in enumerate(((1.72, .20), (2.0, .24), (2.3, .25), (2.6, .22))): p, n = K.hit(M(0, -.06, .06), V(np.sin(a), np.cos(a), 0), .8); K.lock(p, V(n[0] * .7, -.75, .1), n, L, .075, 'head', .10, .10, flat=.45, tint=K.T('tuft'))
K.claw(1.5)
# ---- skin: cream like old paper; the dark parts are ink with a country in it
def country(P):
    """A scroll of hills in wet black ink: every crest is black and thins out downwards into mist, bamboo stands in front."""
    u = P[:, 0] * .9 + P[:, 2] * .75; y = P[:, 1]; wash = noise3(P, 2.6, 4) - .5; c = mix(np.tile(hexc('#16211f'), (len(P), 1)), hexc('#8fa898'), .55 * smooth(1.30, 1.75, y + .5 * wash)[:, None][:, 0])
    for k, (y0, am, fq) in enumerate(((1.44, .26, 2.3), (1.10, .26, 3.0), (.76, .24, 3.8), (.42, .20, 4.6))):
        rg = y0 + am * (.9 - 2.4 * np.abs(noise3(np.c_[u * fq * .55, 0 * u + k * 9.1, 0 * u], 1., 3) * 2 - 1)) + .02 * (noise3(P, 14., 2) - .5); dn = np.clip((rg - y) / .36, 0, 1); m = smooth(.008, -.008, y - rg)
        hill = mix(np.tile(hexc('#070d0c'), (len(P), 1)), hexc(('#c8d0b0', '#a8bca4', '#7f9a88', '#3f5a50')[k]), smooth(.12, 1., dn + .35 * wash) * .85); rid = smooth(.42, .56, noise3(np.c_[u * 9 + dn * 3, dn * 1.2, 0 * u + k], 1.6, 3)) * smooth(.0, .15, dn) * smooth(.75, .3, dn); c = mix(c, mix(hill, hexc('#070d0c'), .65 * rid), m)
    for fq, w_, top_, s_ in ((3.1, .026, 1.25, 0.), (4.7, .018, 1.05, .4)): f = (u * fq + s_) % 1; i_ = np.floor(u * fq + s_); h = top_ * (.55 + .45 * np.abs(np.sin(i_ * 7.3))); st_ = smooth(w_ * 1.3, w_ * .8, np.abs(f - .5 - .02 * np.sin(y * 3 + i_))) * (y < h) * (1 - smooth(.012, .004, np.abs((y * 5 + i_ * .37) % 1 - .5) / 5)); c = mix(c, hexc('#050a09'), st_ * .95)
    return c
def ink(A, N, q, P):
    w = (noise3(P, 3.2, 4) - .5) * .30; C_ = lambda pts: np.vstack([np.linspace(V(*p), V(*q_), 12) for p, q_ in zip(pts[:-1], pts[1:])]); arm = smooth(.03, -.05, cKDTree(C_([lerp(AR[0], AR[1], .1), AR[1], AR[2], AR[2] + V(-.05, -.12, .4)])).query(A)[0] - .50 + w * .4) * smooth(.30, .42, A[:, 0]); leg = smooth(.03, -.05, cKDTree(C_([(.72, .42, .40), (.86, .44, .72), (.76, .34, 1.14), (.76, .40, 1.45)])).query(A)[0] - .52 + w * .4)
    band = smooth(.05, -.05, np.abs(A[:, 1] - 1.58) - .24 + w * .6) * smooth(.30, .55, A[:, 0] + .4 * (A[:, 2] < 0)); m = np.maximum(np.maximum(arm, leg), band); an = np.arctan2(A[:, 0], A[:, 2] + .1); dry = noise3(np.c_[an * 1.2, A[:, 1] * 11, 0 * an], 1.6, 3); m = np.clip(smooth(.0, .22, m - .75 * (1 - m) * dry), 0, 1); return m, country(P), .0
def rim(A, N, q, P): m = ink(A, N, q, P)[0]; return smooth(.0, .25, m) * smooth(.8, .4, m) * .8, '#9aa896', 0.
def patch(A, N, q, P): D = q - V(.165, -.005, .27); d = np.hypot(((np.abs(q[:, 0]) - .178) * .62 - (q[:, 1] + .030) * .78) / .118, ((np.abs(q[:, 0]) - .178) * .78 + (q[:, 1] + .030) * .62) / .078) + .25 * (noise3(P, 9., 2) - .5); return smooth(1.12, .88, d) * (q[:, 2] > .1), ramp(['#070d0c', '#16211f', '#33453f'], np.clip(d, 0, 1)), 0.
def nosem(A, N, q, P): D = (q - V(0, -.040, .560)) / V(.100, .068, .075); return smooth(1.15, .95, np.linalg.norm(D, axis=1)), '#0e1a18', 0.
def ears(A, N, q, P): return smooth(.245, .285, q[:, 1] + .35 * (np.abs(q[:, 0]) - .28) + .02) * (np.abs(q[:, 0]) > .17), ramp(['#070d0c', '#2a3a34'], noise3(P, 6., 2)), 0.
K.coat('#efe6cc', '#f7f0dc', '#fffaf0', 'fur', .11, marks=[rim, ink, patch, ears, nosem], nose='#12221e', mouthc='#8a7a68', tone=.12, gap=.34); K.shade = (.66, .70, .62)
K.pose = dict(spine=[-.05, .03, .02], chest=[.02, .06, -.02], neck=[.04, .10, .0], head=[.05, .14, .08], faL=[-.10, 0, 0], fbL=[.15, 0, 0], root=[0, -.32, 0])
from wonder import wonder
wonder(K, flow=[('leaf', .4), ('leafg', .4)], trace='leaves', power=(0, 1.9, -.4), reach=.9, colors=['#122e28', '#4fae7a', '#e8dca0'])
K.save(res=.016, tris=40000)
