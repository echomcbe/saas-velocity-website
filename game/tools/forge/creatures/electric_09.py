"""ELECTRIC 09. TEMPETREL, the bird who leaves its wingbeats standing.
Power: a wingbeat of his is a sheet of lightning, and it does not go out at once. The last six stand behind him in the air, the newest with a white heart, the oldest only a few threads that still glow.
One idea: you do not see a bird that flies, you see its flight.
Impossible body: a slim streak of night with storm light running through it, and a row of old wings opening behind it like a hand of cards.
Face: a stern frontal gaze under a brow of small feathers that stand up with charge; dark bill, only its cutting edge glows.
Differs from the class: the only one made of a row; no cloud, no fur, nothing round. Pairs one and two beat (the game lets the second follow the first), the older ones stand.
Motif: the branching vein (sails, body, tail). 45 blue light, 30 violet, 15 white, 10 white gold."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_09'); GLOW = '#6fa8ff'; F = Volt(K, ('#3f6cff', '#cfe4ff')); g = np.random.default_rng(9)
H = .33; Y = .56; K.bird(ht=Y, body=(.035, .035, .215), pitch=6, neck=[(0, Y + .046, .172), (0, Y + .084, .232)], head=(0, Y + .112, .292), H=H, legs=0, nr=(.034, .032, .037))
b, B = K.b, K.b.bone; h = K.h
# ------------------------------------------------------------ the head: brow, bill, gaze
b.ell('head', h(0, .020, -.02), V(.140, .115, .200) * H, .03); b.ell('head', h(.060, -.035, .070), V(.070, .070, .110) * H, .03)
K.pal('beak', ['#3a3670', '#24214e', '#15132f'], rim='#9cc8ff', rimw=.05, rough=.35)
K.beak([(.040, .135), (.044, .222), (.026, .296), (-.016, .344), (-.072, .352)], r=(.130, .112, .200), width=.042, low=[(-.028, .13), (-.034, .215), (-.050, .285)], lowr=.8); b.cap('head', h(0, .004, .120), h(0, .002, .205), .066 * H, .043 * H, .03 * H)
b.cap('head', h(.028, .058, .200), h(.138, .092, .050), .024 * H, .034 * H, .014 * H); b.cap('head', h(.138, .092, .050), h(.128, .108, -.14), .034 * H, .026 * H, .04 * H)      # the brow: one line from the bill to the back of the skull
K.freeze(); EG = unit(V(.56, -.02, .83)); ER = .035 * H; EC = seat(K, h(.03, .030, .108), EG, ER); socket(K, 'head', EC, EG, ER, (1.16, .52), lid=1.24, k=.006); K.freeze(); fn_ = F.fn
def gaze_(p, t, x, P, N):   # storm gold round the pupil, electric blue outside, a dark rim; no strokes, no white
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; z = EG; xx = unit(np.cross(V(0, 1, 0), z)); y = np.cross(z, xx); d = unit3(A - EC); a = np.arccos(np.clip(d @ z, -1, 1)); u_, v_ = d @ xx, d @ y; pu = smooth(1.10, .92, np.hypot(u_ / .20, v_ / .34)); c = ramp(['#fff0b8', '#ffc23a', '#5fa8ff', '#2456e0', '#0e1238'], np.clip((a - .18) / .86, 0, 1)); c = c * (.82 + .30 * smooth(.5, -.5, v_))[:, None]; dk = smooth(.88, 1.06, a); c = mix(c, hexc('#0c0a22'), dk); c = mix(c, hexc('#06050f'), pu); gl = smooth(.17, .11, np.hypot(u_ + .30, v_ - .30)); c = mix(c, hexc('#ffffff'), gl)
    return c, 0 * a, np.full(len(a), .16), c * (.85 * (1 - pu) * (1 - dk) + gl * .4)[:, None]
F.fn = lambda n, f: fn_(n, gaze_); ball_eye(F, 'eye_', EC, EG, ER); F.fn = fn_
def p_edge(p, t, x, P, N): e = np.sin(np.pi * np.clip(t, .03, 1)) ** .5; return np.tile(hexc('#dcecff'), (len(t), 1)), 0 * t, 0 * t + .6, hexc('#a8d0ff')[None] * e[:, None]
F.fn('edge', p_edge); F.tube([h(.036, .012, .148), h(.0335, .018, .222), h(.026, .005, .294), h(.015, -.028, .342), h(.002, -.074, .353)], [.0006, .0014, .0016, .0013, .0005], 'edge', 'head', seg=6, m=16, mirror=True)      # the cutting edge of the bill
def p_charge(p, t, x, P, N): a = np.abs(x * 2 - 1); c = ramp(['#2a2266', '#4a3ea8', '#7f8cf4', '#f2f7ff'], t ** .9); q = smooth(.20, .05, a) * smooth(.1, .5, t); return mix(c, hexc('#ffffff'), q * .8), 0 * t, 0 * t + .7, hexc('#9fc0ff')[None] * (smooth(.45, 1., t) * .6 + q * .6)[:, None]
F.fn('charge', p_charge)
def spike(p, n, d, l, w, mir): q = np.linspace(0, 1, 9); C = p - n * .004 + d * (q * l)[:, None] + V(0, 0, -.30 * l) * (q ** 2)[:, None]; F.tube(C, np.interp(q, [0, .2, .55, 1], [.55, 1., .66, .02]) * w, 'charge', 'head', seg=7, mirror=mir, raw=True, up=(1, 0, 0), flat=.35); return C[-1]
rc = np.random.default_rng(12); TP = []
for i in range(15):      # small feathers on end, uneven, in two waves: a low one over the bill, a high one behind the eye
    t = (i + rc.uniform(-.25, .25)) / 14; t = float(np.clip(t, 0, 1)); wv = max(.62 * np.exp(-((t - .20) / .13) ** 2), 1.0 * np.exp(-((t - .66) / .20) ** 2)); q = V(lerp(.024, .128, min(1, t * 1.7)), .10, lerp(.195, -.165, t)); p, n = K.hit(h(0, .02, q[2]), V(q[0], q[1], 0), .3)
    TP.append((t, spike(p, n, unit(V(.18 + .50 * t + rc.uniform(-.14, .14), 1., -.30 - .95 * t + rc.uniform(-.16, .16))), H * (.055 + .27 * wv * rc.uniform(.62, 1.08)), .0058 * rc.uniform(.75, 1.15), True)))
for t in (.16, .30, .52, .66, .84): p, n = K.hit(h(0, .02, lerp(.16, -.15, t)), V(0, 1, 0), .3); wv = max(.6 * np.exp(-((t - .20) / .13) ** 2), np.exp(-((t - .66) / .20) ** 2)); spike(p, n, unit(V(0, 1, -.4 - .8 * t)), H * (.06 + .24 * wv * rc.uniform(.75, 1.05)), .0060, False)
for a in (2, 6, 8, 10, 12):      # sparks jump between the tips
    z_ = F.zig(TP[a][1], TP[a + 1][1], .22, 50 + a, 3); F.tube(z_, [.0004, .0013, .0013, .0004], 'vcore', 'head', seg=4, m=9, mirror=True, t=(0, .2))
# ------------------------------------------------------------ the sails: sheet lightning. A tree of veins, and round it as much light as it can still hold
SW, SH_, X0 = .66, .98, .115      # the picture in metres; the root of the sail lies at (X0, .02)
def zig2(a, d, l, amp, r, n=26, bend=0.):   # a jagged line that wanders and curves
    s_ = np.linspace(0, 1, n); k = np.linspace(0, 1, 8); o = np.interp(s_, k, np.r_[0, r.uniform(-1, 1, 6), 0]) * amp * l; an = np.arctan2(d[1], d[0]) + bend * s_; st = np.stack([np.cos(an), np.sin(an)], 1) * l / (n - 1); C = np.array(a) + np.r_[[[0, 0]], st[1:].cumsum(0)]; q = np.stack([-np.sin(an), np.cos(an)], 1); return C + q * o[:, None]
def tree(seed, nb, R):   # points: x, y, half width of the core, reach of the light round it
    r = np.random.default_rng(seed); T_ = zig2((X0, .02), (.05, 1.), .93, .020, r, 80, -.42); s_ = np.linspace(0, 1, 80); P = [np.c_[T_, 0.0085 * (1 - .92 * s_), R * np.interp(s_, [0, .12, .5, 1], [.45, .85, .80, .14])]]
    for i in range(nb):
        t = lerp(.10, .84, (i + r.uniform(.25, .75)) / nb); j = int(t * 79); l = .36 * np.sin(np.pi * (.20 + .66 * t)) * r.uniform(.86, 1.10); an = np.radians(lerp(26, 52, t) + r.uniform(-5, 5)); d = (np.cos(an), np.sin(an)); C = zig2(T_[j], d, l, .045, r, 40, .30); q = np.linspace(0, 1, 40); P.append(np.c_[C, .0036 * (1 - .88 * q), R * np.interp(q, [0, .3, 1], [.85, .80, .10])])
        for m in range(2 if nb > 4 else 1): k = int(lerp(12, 28, r.uniform())); a2 = an + np.radians(r.choice([-1, 1]) * r.uniform(24, 40)) + .15; D = zig2(C[k], (np.cos(a2), np.sin(a2)), l * r.uniform(.26, .42), .05, r, 20); q2 = np.linspace(0, 1, 20); P.append(np.c_[D, .0021 * (1 - .85 * q2), R * np.interp(q2, [0, 1], [.60, .06])])
    return np.vstack(P)
#        branches, reach, light in the sheet, sheet colour, its colour near the vein, rim
AGE = [(7, .092, .92, '#8ea6ff', '#ffffff', '#ffd263'), (8, .066, .84, '#4f8cff', '#f4fbff', '#1c38c8'), (6, .050, .74, '#3a68f2', '#e6f3ff', '#2a2eb0'), (5, .036, .62, '#4550de', '#d6e4ff', '#3426a0'), (4, .024, .46, '#5240c8', '#cfd2ff', '#40249a'), (2, .012, .28, '#6238b8', '#d8ccff', '#4c2490')]
def dense(Pt):   # the veins again, point beside point, or they turn into beads
    o = []
    for a, b_ in zip(Pt[:-1], Pt[1:]):
        l = np.hypot(*(b_ - a)[:2]); n = max(1, int(l / .0008)); o.append(lerp(a[None], b_[None], (np.arange(n) / n)[:, None])) if l < .03 else None      # a longer step is the jump to the next branch
    return np.vstack(o)
def sheet(i):
    nb, R, al, cs, ch, cr = AGE[i]; Pt = tree(40 + i * 3, nb, R); KD = cKDTree(Pt[:, :2]); Pd = dense(Pt); KF = cKDTree(Pd[:, :2])
    def f(u, v):
        x, y = u * SW, v * SH_; w1 = noise3(np.stack([x * 9, y * 9, 0 * x + i], 1), 1., 3) - .5; w2 = noise3(np.stack([x * 34, y * 34, 0 * x + i], 1), 1., 2) - .5; Q = np.c_[x, y]; d, j = KF.query(Q, k=6, workers=2); core = np.max(smooth(1.25, .55, d / np.maximum(Pd[j, 2], .0010)), 1); near = np.max(np.exp(-(d / (Pd[j, 2] * 3.2 + .002)) ** 2), 1); d, j = KD.query(Q, k=48, workers=2); rel = np.min(d / np.maximum(Pt[j, 3], 1e-4), 1) * (1 + .75 * w1 + .55 * w2)      # 1: the torn edge
        ins = smooth(1.02, .90, rel); rim = np.exp(-((rel - .90) / (.13 if i == 0 else .085)) ** 2) * ins; fine = np.exp(-(np.abs(noise3(np.stack([x * 15, y * 8, 0 * x + 5 + i], 1), 1., 3) - .5) / .030) ** 2) * ins * smooth(.95, .5, rel)
        body = ins * al * (.42 + .58 * smooth(.9, .1, rel)); c = mix(np.tile(hexc(cs), (len(u), 1)), hexc(ch), np.clip(near * .60 + fine * .16, 0, 1)); c = mix(c, hexc(cr), np.clip(rim * .92, 0, 1) * (1 - core)); c = mix(c, hexc('#ffffff'), core); a = np.clip(np.max([body + fine * .16, rim * .80 * (1 - .10 * i), near * (.75 - .05 * i), core], 0), 0, 1); fade = smooth(1., .985, v) * smooth(1., .985, u) * smooth(0, .015, u)
        e = hexc(cs) * (.22 * ins * (1 - rim))[:, None] + hexc(cr) * (.45 * rim * (i == 0))[:, None] + hexc(ch) * np.clip(core * 1. + near * .30 + fine * .08, 0, 1)[:, None]; return c, e, a * fade
    return f
for i in range(6): F.glass(f'sail{i}', sheet(i), 1024 if i < 3 else 768, .7, cull=.004)
NM = [('wa', 'wb'), ('va', 'vb'), ('ska',), ('skb',), ('skc',), ('skd',)]; PAR = ['chest', 'chest', 'spine', 'spine', 'hips', 'hips']; Z0 = [.092, .040, -.012, -.064, -.114, -.160]
nu, nv = 8, 19; Us, Vs = np.linspace(0, 1, nu), np.linspace(0, 1, nv)
def sail_(i, sc, ph, back, bow, down=False):   # ph: how far it leans out from the upright; the sheet is turned a little to the front, so that it has a face from there too
    ph = np.radians(ph); up_ = unit(V(np.sin(ph), (-1 if down else 1) * np.cos(ph), -back)); bk_ = unit(V(0, 0, -1) - up_ * (V(0, 0, -1) @ up_)); n_ = np.cross(up_, bk_); n_ = n_ if n_[0] > 0 else -n_; ps = np.radians(30); ch_ = bk_ * np.cos(ps) + n_ * np.sin(ps); nn = np.cross(up_, ch_); nn = nn if nn[0] > 0 else -nn
    r0 = V(.030, Y + (-.022 if down else .030), Z0[i]); x, y = Us[None] * SW - X0, Vs[:, None] * SH_ - .02; return r0, r0 + (up_ * (y * sc)[..., None] + ch_ * (x * sc)[..., None] + nn * (bow * sc * (np.sin(np.pi * np.clip(y / .95, 0, 1)) * .16 + .10 * (x / .5) ** 2))[..., None]), up_
UV = np.stack(np.meshgrid(Vs, Us, indexing='ij')[::-1], -1)
for i in range(6):
    r0, G, up_ = sail_(i, [.80, .84, .86, .86, .84, .80][i], [10, 23, 36, 49, 62, 75][i], [.18, .30, .42, .54, .66, .78][i], .8); nm = NM[i]
    K.pair(nm[0], PAR[i], r0)
    if len(nm) > 1: K.pair(nm[1], nm[0], r0 + up_ * .34); s2 = np.repeat(smooth(.20, .66, Vs), nu); F.pane(f'sail{i}', G, UV, {nm[0] + 'R': 1 - s2, nm[1] + 'R': s2}, True)      # a soft elbow: the sheet bends, it does not break
    else: F.pane(f'sail{i}', G, UV, nm[0] + 'R', True)
    r1, G1, _ = sail_(i, [.27, .29, .30, .29, .27, .24][i], [18, 26, 34, 42, 50, 58][i], [.55, .62, .70, .78, .86, .94][i], .6, True); F.pane(f'sail{i}', G1, UV, PAR[i])
    F.pane(f'sail{i}', G1 * V(-1, 1, 1), UV, PAR[i])
# ------------------------------------------------------------ the forked tail trails two threads of light
T0 = K.tail[0]; K.pal('fork', ['#2c2470', '#4038a4', '#5f86ff', '#eef6ff'], rim='#b8d4ff', rimw=.12, glow=(.05, .8), rough=.6)
for x, l in ((.7, .20), (.25, .13)): K.leaf(T0 + V(.008, 0, .02), unit(V(x * .52, .05, -1)), (0, 1, .1), l, .020, 'fork', 'tail0', 'feather', bend=.04, fold=.1)
th = even(catmull([T0 + V(.060, .004, -.150), T0 + V(.085, -.050, -.36), T0 + V(.060, -.030, -.62), T0 + V(.115, -.085, -.90), T0 + V(.095, -.060, -1.20)], 90), 46); K.pair('tha', 'tail0', th[0]); K.pair('thb', 'tha', th[15]); K.pair('thc', 'thb', th[30])
F.fn('thread', lambda p, t, x, P, N: (ramp(['#ffffff', '#ffd873', '#ffb326'], t), 0 * t, 0 * t + .8, ramp(['#ffffff', '#ffd873', '#ffb326'], t) * .9)); F.glass('ghalo', halo('#ffb326', '#fff0c0', .5), 256)      # gold like the rim of the newest sail, so that they are not lost among the old ones
for nm, a, e in (('thaR', 0, 17), ('thbR', 15, 32), ('thcR', 30, 46)): q = th[a:e]; w = np.interp(np.linspace(a / 45, (e - 1) / 45, len(q)), [0, .1, .8, 1], [.0034, .0042, .0028, .0005]); F.tube(q, w, 'thread', nm, seg=6, mirror=True, raw=True, t=(a / 45, (e - 1) / 45)); F.ribbon('ghalo', q, w * 4, nm, cross=2, mirror=True)
# ------------------------------------------------------------ two very thin legs of light: he walks ahead of the storm
LG = [V(.020, Y - .020, -.020), V(.030, .350, .030), V(.031, .180, -.040), V(.031, .010, -.012)]; p_ = 'hips'
for nm, q in zip(('ba', 'bb', 'bc'), LG): K.pair(nm, p_, q); p_ = nm
F.fn('leg', lambda p, t, x, P, N: (lambda c: (c, 0 * t, 0 * t + .6, c * (.25 + .60 * smooth(.45, .0, P[:, 1]))[:, None]))(ramp(['#eaf5ff', '#7ab4ff', '#3f6cf0', '#40358c'], np.clip(P[:, 1] / .52, 0, 1))))
for nm, a, e, r0, r1 in (('baR', 0, 1, .0100, .0050), ('bbR', 1, 2, .0050, .0040), ('bcR', 2, 3, .0040, .0036)): F.tube(lerp(LG[a][None], LG[e][None], np.linspace(0, 1, 7)[:, None]), np.linspace(r0, r1, 7), 'leg', nm, seg=7, mirror=True, raw=True); K.ball(LG[e] if e < 3 else LG[e], r1 * 1.5, 'leg', nm, True)
for a in (-38, 0, 38): a_ = np.radians(a + 6); d = V(np.sin(a_), 0, np.cos(a_)); F.tube([LG[3], LG[3] + d * .030 + V(0, .003, 0), LG[3] + d * .062 - V(0, .006, 0)], [.0036, .0030, .0008], 'leg', 'bcR', seg=6, m=7, mirror=True)
F.tube([LG[3], LG[3] + V(0, -.004, -.030)], [.0034, .0008], 'leg', 'bcR', seg=6, m=4, mirror=True)
# ------------------------------------------------------------ the body: violet night, and the storm runs through it from breast to tail
LN = []
for k, (a0, a1, w0, sd) in enumerate(((52, 66, .0042, 1), (104, 88, .0032, 3), (146, 134, .0024, 5))):   # three veins that wander, fork and thin out; no even zigzag
    r = np.random.default_rng(sd); s_ = np.linspace(0, 1, 60); wob = np.interp(s_, np.linspace(0, 1, 7), np.r_[0, r.uniform(-1, 1, 5), 0]) * 15 + np.interp(s_, np.sort(np.r_[0, r.uniform(0, 1, 15), 1]), r.uniform(-1, 1, 17)) * 6
    def way(s0, s1, da, w, n=60): sq = np.linspace(s0, s1, n); an = np.radians(lerp(a0, a1, sq) + np.interp(sq, s_, wob) + da * (sq - s0) / max(1e-6, s1 - s0)); C = np.array([K.hit(V(0, Y + .004 + .040 * smooth(.12, .22, lerp(.215, -.205, q)), lerp(.215, -.205, q)), V(np.sin(a), np.cos(a), 0), .2)[0] for q, a in zip(sq, an)]); t = np.linspace(0, 1, n * 6); C = np.stack([np.interp(t, np.linspace(0, 1, n), C[:, m]) for m in range(3)], 1); return np.c_[C, w * (1 - .88 * t) if da else w * (.30 + .70 * np.sin(np.pi * np.clip(t, .05, .95)) ** .6)]
    LN.append(way(0, 1, 0, w0))
    for f_ in (.14, .33, .52, .70): LN.append(way(f_ + r.uniform(-.04, .04), min(1, f_ + r.uniform(.16, .30)), r.choice([-1, 1]) * r.uniform(16, 30), w0 * .55, 24))
LN = np.vstack(LN); LT = cKDTree(LN[:, :3])
vein = lambda A, N, q, P: (lambda d, j: (smooth(1.2, .6, d / LN[j, 3]), hexc('#f2f8ff'), .95))(*LT.query(A, workers=2)); vglow = lambda A, N, q, P: (lambda d, j: (np.exp(-(d / (LN[j, 3] * 4.2)) ** 2) * .75, hexc('#5f7cff'), .55))(*LT.query(A, workers=2))
K.coat('#5a4cb4', '#40358c', '#30286e', 'feather', .016, .5, marks=[K.m_region('#7f86ea', (0, Y - .02, .13), (.07, .06, .10), .7, .22), K.m_head('#2c2468', (.120, .035, .11), (.06, .040, .08), .55), K.m_head('#8a84dc', (0, -.08, .02), (.10, .06, .12), .4), vglow, vein], tone=.34, gap=.6, mouthc='#17122e')
K.pose = {'chest': [-.04, .05, 0], 'neck': [.0, .14, 0], 'head': [.06, .26, .06], 'tail0': [-.06, -.06, 0]}
wonder(K, trace='sparks', power=(0, Y, .02), reach=.7)
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(res=.0030, tris=42000)
import json; J_ = json.load(open(sys.argv[1] + '.json')); J_['whole'] = True; json.dump(J_, open(sys.argv[1] + '.json', 'w'))   # the sails are most of him: keep them in the far model
