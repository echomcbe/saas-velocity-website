"""ELECTRIC 10. ARACHNODE, the weaver at the exchange (DRAFT of the redesign).
A velvet midnight jumping spider with two large kind eyes and short strong furred legs. The wonder lies on it: its abdomen lifts behind it into a round shield of dark velvet
woven with threads of golden light, a sun that every call of the city runs into."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
K = Beast('electric_10'); GLOW = '#ffd24a'; F = Volt(K, ('#ffc21e', '#fff6c8')); g = np.random.default_rng(10)
H = .62; DC = V(0, 1.06, -.34); DR = .50
lg = lambda a, r1, r2, r3, up, mid: [(.17 * np.sin(np.radians(a)) + .04, .46, .08 + .19 * np.cos(np.radians(a))), (r1 * np.sin(np.radians(a)), up, .08 + r1 * np.cos(np.radians(a))), (r2 * np.sin(np.radians(a)), mid, .08 + r2 * np.cos(np.radians(a))), (r3 * np.sin(np.radians(a)), .030, .08 + r3 * np.cos(np.radians(a)))]
K.bug(head=((0, .640, .300), (.270, .235, .230), 0), thorax=((0, .540, .030), (.235, .190, .270), 0), abdomen=[((0, .620, -.270), (.135, .135, .160), 30)],
      legs=[lg(32, .44, .52, .58, .40, .17), lg(76, .54, .70, .80, .66, .27), lg(112, .52, .68, .78, .64, .27), lg(150, .52, .70, .82, .60, .26)], legr=(.082, .070, .052, .032), H=H, neck=.17, k=.03)
b, B = K.b, K.b.bone; h = K.h; K.hc = V(0, .640, .300)
b.ell('tail0', DC + V(0, 0, .0), V(DR, DR * .98, .105), .06); b.ell('tail0', DC + V(0, -.06, -.05), V(.30, .34, .17), .10); b.cap('tail0', V(0, .62, -.27), DC + V(0, -.28, -.03), .12, .11, .10)
for x in (.075,): b.ell('jaw', V(x - .020, .512, .512), V(.060, .046, .048), .035)
b.ell('head', V(.10, .80, .34), V(.10, .09, .09), .09)
for i, (a, r3) in enumerate(((24, .52), (76, .80), (112, .78), (150, .82))): b.ell(f'l{i}cR', V(r3 * np.sin(np.radians(a)), .045, .08 + r3 * np.cos(np.radians(a))), V(.066, .050, .072), .040)
K.freeze()
EG = unit(V(.24, .04, .97)); ER = .136
EC, _ = kind_eye(K, F, V(.136, .668, .36), EG, ER, ('#0a2a70', '#2496d0', '#b8fff4'), lid=('#0b1038', '#1c2670', '#3c4cac'), hi=50, lo=50, tilt=6, sink=.66, pupil=.60, look=(.14, .04, .99), iris_=1.0, glow=.35)
e2 = unit(V(.82, .22, .52)); c2 = seat(K, V(.16, .72, .30), e2, .050, .9); ball_eye(F, 'eye2_', c2, e2, .050, ('#0a2a70', '#2496d0', '#b8fff4'), rim='#060a20', white='#0c1238', pupil=(.7, .7), size=1.1, glow=.35)
# ---- the woven sun, painted on the shield and carried on into its hairs
def sun(P):      # mirror-equal about the middle line: straight rays of three fine threads each, shorter waving ones between them, and a sagging web strung from ray to ray; nothing turns
    d = P[:, :2] - DC[:2]; r = np.linalg.norm(d, axis=1) / DR; th = np.arctan2(np.abs(d[:, 0]), d[:, 1]); n = 8; step = np.pi / n
    k = th / step; u = k - np.floor(k + .5); arc = np.abs(u) * step * r      # distance to the nearest long ray
    spread = .058 * np.sin(np.pi * np.clip((r - .12) / .80, 0, 1)); thr = lambda off: smooth(.022, .008, np.abs(arc - off))
    ray = np.maximum.reduce([thr(0 * r), thr(spread) * .9]) * smooth(.93, .86, r) * smooth(.12, .20, r)
    u2 = (k % 1) - .5; wav = np.abs(u2 * step * r - .022 * np.sin(r * 26)); short = smooth(.028, .011, wav) * smooth(.66, .56, r) * smooth(.18, .26, r)
    sag = .045 * (1 - (2 * u) ** 2); web = 0 * r
    for c in (.40, .60, .78): web = np.maximum(web, smooth(.022, .008, np.abs(r - (c - sag * c * 1.3))) * .7)
    heart = smooth(.24, .12, r); rim = smooth(.034, .012, np.abs(r - (.93 - sag * .9))); line = np.clip(np.maximum.reduce([ray, short, web, rim]), 0, 1)
    on = (P[:, 2] < DC[2] + .24) * smooth(1.06, .96, r); return line * on, heart * on, np.exp(-((r - .12) / .30) ** 2) * on
velvet = lambda P: ramp(['#0d1140', '#1a2270', '#2c3aa0', '#4d62c8'], np.clip(.34 + .55 * (P[:, 1] - .5) + .5 * (noise3(P, 14., 3) - .5), 0, 1))
def shield(P):
    line, heart, halo_ = sun(P); c = ramp(['#0a0c2e', '#141a55', '#26246c'], np.clip(halo_ + .3 * (noise3(P, 11., 3) - .5), 0, 1)); c = mix(c, ramp(['#d8780a', '#ffc22a', '#fff0a8'], np.clip(1 - np.linalg.norm(P[:, :2] - DC[:2], axis=1) / DR, 0, 1)), line); return mix(c, hexc('#fff6c8'), heart), np.maximum(line, heart)
ond = lambda P: (np.linalg.norm(P[:, :2] - DC[:2], axis=1) < DR * 1.1) & (P[:, 2] < DC[2] + .22) & (P[:, 1] > .70)
F.fn('rim_', living(lambda P: mix(velvet(P), hexc('#3a2f8c'), .4), .05, .10, lambda P, t, a: hexc('#ffc22a')[None] * (smooth(.45, 1., t) * .85)[:, None]))
def legc(P): A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; far = smooth(.34, .50, np.hypot(A[:, 0], A[:, 2] - .08)) * smooth(.80, .62, A[:, 1]); c = velvet(P); c = mix(c, hexc('#2fa8d0'), far * smooth(.55, .85, np.cos(A[:, 1] * 38) * .5 + .5) * smooth(.40, .20, A[:, 1]) * .8); c = mix(c, ramp(['#c9b8f0', '#fff3d0'], np.clip(.5 + .4 * (noise3(P, 14., 2) - .5), 0, 1)), smooth(.14, .06, A[:, 1])); face_ = smooth(1.25, .65, np.linalg.norm((A - V(.0, .512, .53)) / V(.135, .068, .10), axis=1)); c = mix(c, hexc('#b4d8f8'), face_); smile = smooth(.011, .004, np.abs(A[:, 1] - (.474 + 2.6 * (A[:, 0] - .028) ** 2))) * (A[:, 0] < .075) * (A[:, 2] > .49); c = mix(c, hexc('#141a4c'), smile); c = mix(c, hexc('#d070b8'), smooth(1.3, .5, np.linalg.norm((A - V(.175, .530, .47)) / V(.055, .035, .08), axis=1)) * .55); palp = smooth(1.2, .8, np.linalg.norm((A - V(.085, .45, .53)) / V(.075, .12, .09), axis=1)); return mix(c, hexc('#dff4ff'), palp)
F.fn('coat_', living(legc, .09, .12))
P, N = scatter_skin(K, 60000, (0, .02, -.45), (.95, .95, .62), .046, lambda P, N: (np.linalg.norm(P - EC, axis=1) > ER * 1.14) & (np.linalg.norm(P - c2, axis=1) > .066) & ~ond(P) & (P[:, 1] > .13), 4)
def flow(p):
    if np.hypot(p[0], p[2] - .08) > .34: return unit(V(p[0], -.55, p[2] - .08))
    return unit((p - V(0, .60, .56)) + V(0, -.20, -.2))
print('velvet', lay(K, F, P, N, flow, lambda p: .078 if p[2] < .44 or p[1] > .62 else .052, 'coat_', lambda p: 'head' if p[2] > .18 else 'chest', 2, lift=.16, wide=.20, eye=(EC, ER * .92), lean=True))
# little tufts above the eyes, soft, not horns
def two(v, f, pal, t, bone, mirror):      # a thin piece seen from both sides: the back has points of its own
    for q, f_ in ((v, f), (v + unit(np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]])) * -.0012, f[:, ::-1])): F.mesh(q, f_, pal, t, np.zeros(len(t)), bone, mirror)
for i in range(9):
    a = (i - 4) / 4; p = V(.135 + .048 * a, .805 + .012 * (1 - a * a), .40); P_, N_ = K.hit(V(.10, .66, .28), unit(p - V(.10, .66, .28)), .5); q = V(.012, 0, 0); C = P_ - N_ * .01
    two(np.vstack([C - q, C + q, P_ + unit(V(.25 * a + .1, .8, -.25)) * (.050 - .018 * abs(a))]), np.array([[0, 1, 2]]), 'coat_', np.r_[0, 0, 1.], 'head', True)
# the hairs round the edge of the shield, gold at their points
a = np.linspace(0, 2 * np.pi, 111)[:-1]
for i, t in enumerate(a):
    if np.sin(t) < -.80: continue
    d = V(np.cos(t), np.sin(t), 0); l = (.085 + .030 * np.sin(i * 1.7)) * g.uniform(.85, 1.15)
    for dz in (.045, -.045):
        p = DC + d * DR * .955 + V(0, 0, dz); e = unit(d + V(0, 0, dz * 3) + g.normal(0, .12, 3)); q = unit(np.cross(e, V(0, 0, 1))) * .019; v = np.array([p - q, p + q, p + e * l * .55 + q * .6, p + e * l * .55 - q * .6, p + e * l]); f = np.array([[0, 1, 2], [0, 2, 3], [3, 2, 4]]); two(v, f, 'rim_', np.r_[0, 0, .55, .55, 1.], 'tail0', False)
K.coat('#2a3592', '#1d2672', '#171d5c', 'fur', .022, .5, marks=[lambda A, N, q, P: (np.ones(len(P)), legc(P), 0.), lambda A, N, q, P: (ond(P) * 1., shield(P)[0], shield(P)[1] * .95)], tone=.14, gap=.3, mouthc='#0a0c24')
K.pose = {'chest': [-.06, .05, 0], 'head': [-.04, .16, .06], 'tail0': [.06, 0, 0], 'l0aR': [-.04, 0, 0], 'l0aL': [-.02, 0, 0]}
wonder(K, trace='sparks', power=(0, 1.06, -.22), reach=.4)
from solid import solid; solid(K)
print('tris parts', sum(len(q_[0][1]) * (2 if q_[3] else 1) for q_ in K.parts))
F.save(res=.0070, tris=11000)
