"""ELECTRIC 09. TEMPETREL, the bird who leaves its wingbeats standing.
Power: a wingbeat of his is a sheet of lightning, and it does not go out at once. The last six stand behind him in the air, the newest with a white heart, the oldest only a few threads that still glow.
One idea: you do not see a bird that flies, you see its flight.
Impossible body: only head and breast are bird. Behind them he is dark storm glass, slim as a swallow, the light runs through it and leaves as two threads; over it a row of old wings opens like a hand of cards.
Face: long narrow eyes, electric blue to white, under a brow of feathers; a crest of fine quills that stand with charge; a small slim dark bill, only its cutting edge glows.
Differs from the class: the only one made of a row; no cloud, no fur, nothing round. Pairs one and two beat (the game lets the second follow the first), the older ones stand.
Motif: the branching vein (sails, body, tail). 45 blue light, 30 violet, 15 white, 10 white gold."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_09'); GLOW = '#6fa8ff'; F = Volt(K, ('#3f6cff', '#cfe4ff')); g = np.random.default_rng(9)
H = .30; Y = .56; K.bird(ht=Y, body=(.030, .032, .240), pitch=5, neck=[(0, Y + .030, .178), (0, Y + .050, .222)], head=(0, Y + .068, .272), H=H, legs=0, nr=(.030, .027, .028)); K.alive = .35
b, B = K.b, K.b.bone; h = K.h; b.p.clear()      # the slim body is built here by hand: feathers only on head and breast
b.ell('chest', (0, Y + .010, .128), (.0270, .0295, .092), .02, rot(-10)); b.chain('neck', [V(0, Y + .022, .175), V(0, Y + .044, .222), K.hc], (.0235, .0205, .0205), .014); b.ell('head', K.hc, V(.086, .080, .165) * H, .010)
# ------------------------------------------------------------ the head: brow, bill, gaze
b.ell('head', h(0, .022, -.03), V(.088, .074, .190) * H, .010); b.ell('head', h(.034, -.026, .060), V(.042, .042, .100) * H, .010)
K.pal('beak', ['#3a3670', '#24214e', '#15132f'], rim='#9cc8ff', rimw=.05, rough=.35)
K.beak([(.034, .118), (.036, .166), (.024, .206), (-.004, .230), (-.036, .234)], r=(.078, .072, .175), width=.027, low=[(-.018, .115), (-.022, .162), (-.030, .194)], lowr=.75); b.p[-1] = (*b.p[-1][:-2], .008, 1); b.cap('head', h(0, .004, .100), h(0, .004, .146), .044 * H, .027 * H, .010 * H)
b.cap('head', h(.022, .046, .150), h(.086, .064, .030), .015 * H, .021 * H, .010 * H); b.cap('head', h(.086, .064, .030), h(.082, .078, -.13), .021 * H, .016 * H, .02 * H)      # the brow: one line from the bill to the back of the skull
K.freeze(); EG = unit(V(.72, -.02, .69)); ER = .036 * H; EC = seat(K, h(.02, .020, .070), EG, ER, .60); fn_ = F.fn
def gaze_(p, t, x, P, N):   # white round the pupil, electric blue outside, dark only as a shadow of the lid
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; z = EG; xx = unit(np.cross(V(0, 1, 0), z)); y = np.cross(z, xx); d = unit3(A - EC); a = np.arccos(np.clip(d @ z, -1, 1)); u_, v_ = d @ xx, d @ y; pu = smooth(1.10, .92, np.hypot(u_ / .17, v_ / .30)); c = ramp(['#ffffff', '#c4ecff', '#4fb0ff', '#1f5cf0', '#142a8c'], np.clip((a - .14) / 1.0, 0, 1)); c = c * (.55 + .45 * smooth(.42, -.05, v_))[:, None]; c = mix(c, hexc('#06050f'), pu); gl = smooth(.13, .08, np.hypot(u_ + .24, v_ - .16)); c = mix(c, hexc('#ffffff'), gl)
    return c, 0 * a, np.full(len(a), .16), c * (.95 * (1 - pu) + gl * .4)[:, None]
F.fn = lambda n, f: fn_(n, gaze_); ball_eye(F, 'eye_', EC, EG, ER); F.fn = fn_
F.fn('lid', lambda p, t, x, P, N: (mix(ramp(['#1c1644', '#40358c', '#5a4cb4'], np.clip(t * 2.2, 0, 1)), hexc('#30286e'), smooth(.6, 1., t)), 0 * t, 0 * t + .6, np.zeros((len(t), 3))))      # lids of their own: the eye is so small that the skin cannot make them
ez = EG; ex = unit(np.cross(V(0, 1, 0), ez)); ex = ex if ex[0] > 0 else -ex; ey = unit(np.cross(ez, ex)); ey = ey if ey[1] > 0 else -ey
for sg, hi, tl in ((1, 13, -13), (-1, 20, -13)):      # long and narrow, the upper lid nearly straight and falling towards the bill
    u = np.linspace(-1, 1, 23); az = np.radians(u * 100); op = np.sqrt(np.clip(1 - (u * 100 / 66) ** 2, 0, 1)); ed = np.radians(sg * hi * op - tl * np.clip(u * 100 / 66, -1.2, 1.2)); w = np.linspace(0, 1, 7)[:, None]; el = ed[None] + (np.radians(sg * 88) - ed[None]) * w; R_ = ER * (1.05 + .10 * np.sin(np.pi * np.clip(w * 2.4, 0, 1)) * (sg > 0) + .03 * (w > .01)); LV = EC + ((np.cos(el) * np.sin(az)[None])[..., None] * ex + (np.cos(el) * np.cos(az)[None])[..., None] * ez + np.sin(el)[..., None] * ey) * R_[..., None]; LV = LV.reshape(-1, 3); LF = gridf(7, 23); m_ = LF[23 * 4]; LF = LF if np.cross(LV[m_[1]] - LV[m_[0]], LV[m_[2]] - LV[m_[0]]) @ (LV[m_[0]] - EC) > 0 else LF[:, ::-1]; F.mesh(LV, LF, 'lid', np.repeat(w.ravel(), 23), np.tile(u * .5 + .5, 7), 'head', True)
def p_edge(p, t, x, P, N): e = np.sin(np.pi * np.clip(t, .03, 1)) ** .5; return np.tile(hexc('#dcecff'), (len(t), 1)), 0 * t, 0 * t + .6, hexc('#a8d0ff')[None] * e[:, None]
F.fn('edge', p_edge); F.tube([h(.0235, .012, .136), h(.0215, .013, .168), h(.0165, .004, .202), h(.0095, -.014, .226), h(.0012, -.036, .235)], [.0003, .0008, .0009, .0008, .0003], 'edge', 'head', seg=6, m=16, mirror=True)      # the cutting edge of the bill
def p_charge(p, t, x, P, N): a = np.abs(x * 2 - 1); c = ramp(['#2a2266', '#4a3ea8', '#7f8cf4', '#f2f7ff'], t ** .9); q = smooth(.20, .05, a) * smooth(.1, .5, t); return mix(c, hexc('#ffffff'), q * .8), 0 * t, 0 * t + .7, hexc('#9fc0ff')[None] * (smooth(.45, 1., t) * .6 + q * .6)[:, None]
F.fn('charge', p_charge)
def spike(p, n, d, l, w, mir): q = np.linspace(0, 1, 9); C = p - n * .004 + d * (q * l)[:, None] + V(0, 0, -.30 * l) * (q ** 2)[:, None]; F.tube(C, np.interp(q, [0, .2, .55, 1], [.55, 1., .66, .02]) * w, 'charge', 'head', seg=7, mirror=mir, raw=True, up=(1, 0, 0), flat=.35); return C[-1]
def quill(p, n, d, l, w, mir, bend=-.22): q = np.linspace(0, 1, 11); C = p - n * .003 + d * (q * l)[:, None] + V(0, 0, bend * l) * (q ** 2)[:, None]; F.tube(C, np.interp(q, [0, .12, .5, 1], [.8, 1., .55, .05]) * w, 'charge', 'head', seg=6, mirror=mir, raw=True, up=(1, 0, 0), flat=.6); return C[-1]
rc = np.random.default_rng(12); TP = []
for i in range(11):      # fine quills of uneven length, on end with charge: a low wave over the bill, a high one behind the eye
    t = float(np.clip((i + rc.uniform(-.30, .30)) / 10, 0, 1)); wv = max(.42 * np.exp(-((t - .16) / .12) ** 2), np.exp(-((t - .64) / .24) ** 2)); p, n = K.hit(h(0, .02, lerp(.115, -.150, t)), V(lerp(.020, .085, min(1, t * 1.6)), .10, 0), .3)
    TP.append(quill(p, n, unit(V(.16 + .42 * t + rc.uniform(-.16, .16), 1., -.20 - .95 * t + rc.uniform(-.20, .20))), H * (.07 + .40 * wv * rc.uniform(.45, 1.10)), .0026 * rc.uniform(.8, 1.2), True))
for t in (.18, .40, .60, .82): p, n = K.hit(h(0, .02, lerp(.10, -.14, t)), V(0, 1, 0), .3); TP.append(quill(p, n, unit(V(0, 1, -.3 - .9 * t)), H * (.10 + .34 * np.exp(-((t - .62) / .22) ** 2) * rc.uniform(.7, 1.05)), .0027, False))
TQ = np.array(TP[:11]); pr = [(np.linalg.norm(TQ[i] - TQ[j]) - 1.5 * (TQ[i][1] + TQ[j][1]), i, j) for i in range(11) for j in range(i) if .010 < np.linalg.norm(TQ[i] - TQ[j]) < .040]; _, i_, j_ = min(pr); F.tube(F.zig(TQ[i_], TQ[j_], .16, 51, 3), [.0002, .0006, .0006, .0002], 'vcore', 'head', seg=5, m=24, t=(0, .2))      # one thin spark between two high tips
F.fn('browf', lambda p, t, x, P, N: (ramp(['#2c2468', '#4a3ea8', '#8a8cf0'], t), 0 * t, 0 * t + .7, hexc('#5f7cff')[None] * (.25 * smooth(.5, 1., t))[:, None]))
for i, t in enumerate(np.linspace(0, 1, 7)): p, n = K.hit(h(0, .030, lerp(.135, .0, t)), V(1, lerp(.95, .62, t), 0), .3); q = np.linspace(0, 1, 7); l = H * (.045 + .050 * np.sin(np.pi * (.12 + .70 * t))); fd = V(.30, .34 + .16 * t, -.85); fd = unit(unit(fd - n * (fd @ n)) + n * .30); C = p - n * .0012 + fd * (q * l)[:, None]; F.tube(C, np.interp(q, [0, .3, 1], [.6, 1., .04]) * .0034, 'browf', 'head', seg=7, mirror=True, raw=True, up=(0, 1, 0), flat=.45)      # the brow of feathers over the eye
# ------------------------------------------------------------ the sails: sheet lightning. A tree of veins, and round it as much light as it can still hold
SW, SH_, X0 = .66, .98, .115      # the picture in metres; the root of the sail lies at (X0, .02)
def zig2(a, d, l, amp, r, n=26, bend=0.):   # a jagged line that wanders and curves
    s_ = np.linspace(0, 1, n); k = np.linspace(0, 1, 8); o = np.interp(s_, k, np.r_[0, r.uniform(-1, 1, 6), 0]) * amp * l; an = np.arctan2(d[1], d[0]) + bend * s_; st = np.stack([np.cos(an), np.sin(an)], 1) * l / (n - 1); C = np.array(a) + np.r_[[[0, 0]], st[1:].cumsum(0)]; q = np.stack([-np.sin(an), np.cos(an)], 1); return C + q * o[:, None]
def tree(seed, nb, R):   # points: x, y, half width of the core, reach of the light round it
    r = np.random.default_rng(seed); T_ = zig2((X0, .02), (.05, 1.), .93, .020, r, 80, -.42); s_ = np.linspace(0, 1, 80); P = [np.c_[T_, (.0115 if nb == 7 else .0085) * (1 - .92 * s_), R * np.interp(s_, [0, .12, .5, 1], [.45, .85, .80, .14])]]
    for i in range(nb):
        t = lerp(.10, .84, (i + r.uniform(.25, .75)) / nb); j = int(t * 79); l = .36 * np.sin(np.pi * (.20 + .66 * t)) * r.uniform(.86, 1.10); an = np.radians(lerp(26, 52, t) + r.uniform(-5, 5)); d = (np.cos(an), np.sin(an)); C = zig2(T_[j], d, l, .045, r, 40, .30); q = np.linspace(0, 1, 40); P.append(np.c_[C, (.0048 if nb == 7 else .0036) * (1 - .88 * q), R * np.interp(q, [0, .3, 1], [.85, .80, .10])])
        for m in range(2 if nb > 4 else 1): k = int(lerp(12, 28, r.uniform())); a2 = an + np.radians(r.choice([-1, 1]) * r.uniform(24, 40)) + .15; D = zig2(C[k], (np.cos(a2), np.sin(a2)), l * r.uniform(.26, .42), .05, r, 20); q2 = np.linspace(0, 1, 20); P.append(np.c_[D, .0021 * (1 - .85 * q2), R * np.interp(q2, [0, 1], [.60, .06])])
    return np.vstack(P)
#        branches, reach, light in the sheet, sheet colour, its colour near the vein, rim
AGE = [(7, .092, .34, '#b9ccff', '#ffffff', '#ffc84a'), (8, .066, .58, '#4f8cff', '#f4fbff', '#1c38c8'), (6, .050, .56, '#3a68f2', '#e6f3ff', '#2a2eb0'), (5, .036, .50, '#4550de', '#d6e4ff', '#3426a0'), (4, .024, .46, '#5240c8', '#cfd2ff', '#40249a'), (2, .012, .28, '#6238b8', '#d8ccff', '#4c2490')]
def dense(Pt):   # the veins again, point beside point, or they turn into beads
    o = []
    for a, b_ in zip(Pt[:-1], Pt[1:]):
        l = np.hypot(*(b_ - a)[:2]); n = max(1, int(l / .0008)); o.append(lerp(a[None], b_[None], (np.arange(n) / n)[:, None])) if l < .03 else None      # a longer step is the jump to the next branch
    return np.vstack(o)
def sheet(i):
    nb, R, al, cs, ch, cr = AGE[i]; Pt = tree(40 + i * 3, nb, R); KD = cKDTree(Pt[:, :2]); Pd = dense(Pt); KF = cKDTree(Pd[:, :2])
    def f(u, v):
        x, y = u * SW, v * SH_; w1 = noise3(np.stack([x * 9, y * 9, 0 * x + i], 1), 1., 3) - .5; w2 = noise3(np.stack([x * 34, y * 34, 0 * x + i], 1), 1., 2) - .5; Q = np.c_[x, y]; d, j = KF.query(Q, k=6, workers=2); core = np.max(smooth(1.25, .55, d / np.maximum(Pd[j, 2], .0010)), 1); near = np.max(np.exp(-(d / (Pd[j, 2] * 3.2 + .002)) ** 2), 1); d, j = KD.query(Q, k=48, workers=2); rel = np.min(d / np.maximum(Pt[j, 3], 1e-4), 1) * (1 + .75 * w1 + .55 * w2)      # 1: the torn edge
        fk = float(i > 0); ins = smooth(1.02, .90, rel); rim = np.exp(-((rel - .90) / (.10 if i == 0 else .085)) ** 2) * ins; fine = np.exp(-(np.abs(noise3(np.stack([x * 15, y * 8, 0 * x + 5 + i], 1), 1., 3) - .5) / .030) ** 2) * ins * smooth(.95, .5, rel) * fk      # no grain in the newest
        body = ins * al * (.42 + .58 * smooth(.9, .1, rel)); c = mix(np.tile(hexc(cs), (len(u), 1)), hexc(ch), np.clip(near * .60 + fine * .16, 0, 1)); c = mix(c, hexc(cr), np.clip(rim * .92, 0, 1) * (1 - core)); c = mix(c, hexc('#ffffff'), core); a = np.clip(np.max([body + fine * .16, rim * .80 * (1 - .10 * i), near * (.75 - .05 * i), core], 0), 0, 1); fade = smooth(1., .985, v) * smooth(1., .985, u) * smooth(0, .015, u)
        e = hexc(cs) * (.22 * ins * (1 - rim))[:, None] + hexc(cr) * (.85 * rim * (i == 0))[:, None] + hexc(ch) * np.clip(core * 1. + near * (.55 if i == 0 else .30) + fine * .08, 0, 1)[:, None]; return c, e, a * fade
    return f
for i in range(6): F.glass(f'sail{i}', sheet(i), 1024 if i < 3 else 768, .7, cull=.004)
NM = [('wa', 'wb'), ('va', 'vb'), ('ska',), ('skb',), ('skc',), ('skd',)]; PAR = ['chest', 'chest', 'spine', 'spine', 'hips', 'hips']; Z0 = [.092, .040, -.012, -.064, -.114, -.160]
nu, nv = 8, 19; Us, Vs = np.linspace(0, 1, nu), np.linspace(0, 1, nv)
def sail_(i, sc, ph, back, bow, down=False):   # ph: how far it leans out from the upright; the sheet is turned a little to the front, so that it has a face from there too
    ph = np.radians(ph); up_ = unit(V(np.sin(ph), (-1 if down else 1) * np.cos(ph), -back)); bk_ = unit(V(0, 0, -1) - up_ * (V(0, 0, -1) @ up_)); n_ = np.cross(up_, bk_); n_ = n_ if n_[0] > 0 else -n_; ps = np.radians(30); ch_ = bk_ * np.cos(ps) + n_ * np.sin(ps); nn = np.cross(up_, ch_); nn = nn if nn[0] > 0 else -nn
    r0 = V(.014, Y + (-.014 if down else .018), Z0[i]); x, y = Us[None] * SW - X0, Vs[:, None] * SH_ - .02; return r0, r0 + (up_ * (y * sc)[..., None] + ch_ * (x * sc)[..., None] + nn * (bow * sc * (np.sin(np.pi * np.clip(y / .95, 0, 1)) * .16 + .10 * (x / .5) ** 2))[..., None]), up_
UV = np.stack(np.meshgrid(Vs, Us, indexing='ij')[::-1], -1)
for i in range(6):
    r0, G, up_ = sail_(i, [.80, .84, .86, .86, .84, .80][i], [10, 23, 36, 49, 62, 75][i], [.18, .30, .42, .54, .66, .78][i], .8); nm = NM[i]
    K.pair(nm[0], PAR[i], r0)
    if len(nm) > 1: K.pair(nm[1], nm[0], r0 + up_ * .34); s2 = np.repeat(smooth(.20, .66, Vs), nu); F.pane(f'sail{i}', G, UV, {nm[0] + 'R': 1 - s2, nm[1] + 'R': s2}, True)      # a soft elbow: the sheet bends, it does not break
    else: F.pane(f'sail{i}', G, UV, nm[0] + 'R', True)
    r1, G1, _ = sail_(i, [.27, .29, .30, .29, .27, .24][i], [18, 26, 34, 42, 50, 58][i], [.55, .62, .70, .78, .86, .94][i], .6, True); F.pane(f'sail{i}', G1, UV, PAR[i])
    F.pane(f'sail{i}', G1 * V(-1, 1, 1), UV, PAR[i])
# ------------------------------------------------------------ the body: dark storm glass. It begins under the feathers of the breast and ends as the two threads of the tail
from scipy.interpolate import PchipInterpolator
ZR = np.array([[.150, .012, .0170], [.115, .010, .0245], [.080, .008, .0272], [.040, .005, .0268], [-.02, .001, .0240], [-.09, -.003, .0192], [-.17, -.006, .0136], [-.25, -.007, .0088], [-.32, -.006, .0060], [-.38, -.004, .0046]]); zq = np.linspace(.150, -.38, 74); GY = Y + PchipInterpolator(-ZR[:, 0], ZR[:, 1])(-zq); GR = PchipInterpolator(-ZR[:, 0], ZR[:, 2])(-zq); GC = np.c_[0 * zq, GY, zq]
on = lambda z, a: (lambda r, y: np.stack([r * np.sin(a), y + r * np.cos(a), z], -1))(np.interp(-z, -zq, GR), np.interp(-z, -zq, GY)); LN = []
for k, (a0, a1, w0, sd) in enumerate(((40, 96, .0026, 1), (100, 84, .0030, 3), (158, 92, .0020, 5))):   # three veins on each side that wander, fork, and run together towards the tail
    r = np.random.default_rng(sd); s_ = np.linspace(0, 1, 90); wob = (np.interp(s_, np.linspace(0, 1, 9), np.r_[0, r.uniform(-1, 1, 7), 0]) * 17 + np.interp(s_, np.sort(np.r_[0, r.uniform(0, 1, 26), 1]), r.uniform(-1, 1, 28)) * 9) * (1 - .6 * s_)
    def way(s0, s1, da, w, n=300): q = np.linspace(s0, s1, n); an = np.radians(lerp(a0, a1, q) + np.interp(q, s_, wob) + da * (q - s0) / (s1 - s0)); C = on(lerp(.135, -.38, q), an); return np.c_[C, w * (1 - .88 * (q - s0) / (s1 - s0)) if da else np.minimum(w * (.45 + .55 * smooth(0, .12, q)), .32 * np.interp(-C[:, 2], -zq, GR))]
    LN.append(way(0, 1, 0, w0))
    for f_ in (.10, .22, .34, .47, .60): LN.append(way(f_ + r.uniform(-.03, .03), f_ + r.uniform(.10, .20), r.choice([-1, 1]) * r.uniform(26, 48), w0 * .6, 90))
LN = np.vstack(LN); LT = cKDTree(LN[:, :3])
def p_glass(p, t, x, P, N):   # light at three depths: a slow glow far inside, veins near the skin, and the sky mirrored on the back. Never black: the form must show without a rim light
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d, j = LT.query(A, workers=2); core = smooth(1.15, .55, d / LN[j, 3]); near = np.exp(-(d / (LN[j, 3] * 3.4 + .0008)) ** 2); deep = smooth(.46, .74, noise3(P * V(1, 1, .45), 26., 3)); up = N[:, 1]; en = smooth(.62, 1., t)
    c = ramp(['#2a2478', '#3a34a4', '#5a5cd8', '#8f9cf8'], np.clip(.30 + .42 * up + .30 * deep, 0, 1)); c = mix(c, hexc('#d4dcff'), .75 * smooth(.86, .97, N @ unit(V(0, .90, .42)) + .10 * (noise3(P, 40., 2) - .5) - .02 * np.abs(P[:, 0] * 30))); c = mix(c, hexc('#8fb4ff'), near * .55); c = mix(c, hexc('#f4f9ff'), np.maximum(core, en * .85))
    e = hexc('#3a50e8')[None] * (deep * .34 + .05)[:, None] + hexc('#6f92ff')[None] * (near * .50)[:, None] + hexc('#eef5ff')[None] * np.maximum(core, en * .8)[:, None]; return c, 0 * t, 0 * t + .14, e
F.fn('storm', p_glass); F.tube(GC, GR, 'storm', 'spine', seg=26, raw=True, up=(0, 1, 0)); F.fn('bfeather', lambda p, t, x, P, N: (lambda c, q: (mix(c, hexc('#c8d8ff'), q), 0 * t, 0 * t + .6, hexc('#7f9cff')[None] * (.5 * q + .25 * smooth(.6, 1., t))[:, None]))(ramp(['#4a3ea8', '#5a52c4', '#7a7cec', '#b4c4ff'], t), smooth(.16, .04, np.abs(x - .5)) * .5))
rb = np.random.default_rng(4)
for row, (z0, l) in enumerate(((.118, .062), (.098, .070), (.078, .066))):   # the last feathers of the breast lie over the glass, uneven, so that there is no edge
    for a in np.linspace(10, 172, 9): a_ = np.radians(a + 9 * row + rb.uniform(-5, 5)); z = z0 + rb.uniform(-.008, .008); o = V(np.sin(a_), np.cos(a_), 0); p = on(np.array([z]), np.array([a_]))[0]; K.leaf(p + o * .0010, unit(V(0, 0, -1) + o * .02), o, l * rb.uniform(.75, 1.15), .0088, 'bfeather', 'chest', 'feather', bend=-.05, fold=.10, grow=False, thick=.0010, m=9)
# ------------------------------------------------------------ the tail: the glass parts into two threads of light
th = even(catmull([V(.0012, GY[-1], -.365), V(.012, GY[-1] + .004, -.45), V(.052, Y - .022, -.62), V(.050, Y - .012, -.84), V(.105, Y - .060, -1.08), V(.090, Y - .040, -1.34)], 120), 52); K.pair('tha', 'tail0', th[0]); K.pair('thb', 'tha', th[17]); K.pair('thc', 'thb', th[34])
TC = ['#f4f9ff', '#ffffff', '#ffe9a8', '#ffc84a', '#ffb326']; F.fn('thread', lambda p, t, x, P, N: (ramp(TC, t), 0 * t, 0 * t + .8, ramp(TC, t) * .9)); F.glass('ghalo', halo('#ffb326', '#fff0c0', .5), 256)      # white from the body, gold towards the end like the rim of the newest sail
for nm, a, e in (('thaR', 0, 19), ('thbR', 17, 36), ('thcR', 34, 52)): q = th[a:e]; w = np.interp(np.linspace(a / 51, (e - 1) / 51, len(q)), [0, .1, .8, 1], [.0040, .0034, .0024, .0004]); F.tube(q, w, 'thread', nm, seg=6, mirror=True, raw=True, t=(a / 51, (e - 1) / 51)); F.ribbon('ghalo', q, w * 4, nm, cross=2, mirror=True)
# ------------------------------------------------------------ two very thin legs of light: he walks ahead of the storm
LG = [V(.010, Y - .012, -.020), V(.030, .350, .030), V(.031, .180, -.040), V(.031, .010, -.012)]; p_ = 'hips'
for nm, q in zip(('ba', 'bb', 'bc'), LG): K.pair(nm, p_, q); p_ = nm
F.fn('leg', lambda p, t, x, P, N: (lambda c: (c, 0 * t, 0 * t + .6, c * (.25 + .60 * smooth(.45, .0, P[:, 1]))[:, None]))(ramp(['#eaf5ff', '#7ab4ff', '#3f6cf0', '#40358c'], np.clip(P[:, 1] / .52, 0, 1))))
for nm, a, e, r0, r1 in (('baR', 0, 1, .0100, .0050), ('bbR', 1, 2, .0050, .0040), ('bcR', 2, 3, .0040, .0036)): F.tube(lerp(LG[a][None], LG[e][None], np.linspace(0, 1, 7)[:, None]), np.linspace(r0, r1, 7), 'leg', nm, seg=7, mirror=True, raw=True); K.ball(LG[e] if e < 3 else LG[e], r1 * 1.5, 'leg', nm, True)
for a in (-38, 0, 38): a_ = np.radians(a + 6); d = V(np.sin(a_), 0, np.cos(a_)); F.tube([LG[3], LG[3] + d * .030 + V(0, .003, 0), LG[3] + d * .062 - V(0, .006, 0)], [.0036, .0030, .0008], 'leg', 'bcR', seg=6, m=7, mirror=True)
F.tube([LG[3], LG[3] + V(0, -.004, -.030)], [.0034, .0008], 'leg', 'bcR', seg=6, m=4, mirror=True)
LB = []
for a0, a1, w, sd in ((62, 48, .0017, 2), (108, 98, .0020, 4), (150, 156, .0014, 6)):      # the light begins on the breast, between the feathers, and runs on into the glass
    r = np.random.default_rng(sd); q = np.linspace(0, 1, 60); an = np.radians(lerp(a0, a1, q) + np.interp(q, np.linspace(0, 1, 9), np.r_[0, r.uniform(-1, 1, 7), 0]) * 15); C = np.array([K.hit(V(0, Y + .012, lerp(.195, .070, a)), V(np.sin(b_), np.cos(b_), 0), .2)[0] for a, b_ in zip(q, an)]); t = np.linspace(0, 1, 300); C = np.stack([np.interp(t, q, C[:, m]) for m in range(3)], 1); LB.append(np.c_[C, w * smooth(0, .55, t) + .0002])
LB = np.vstack(LB); LK = cKDTree(LB[:, :3]); vein = lambda A, N, q, P: (lambda d, j: (smooth(1.2, .6, d / LB[j, 3]), hexc('#f2f8ff'), .95))(*LK.query(A, workers=2)); vglow = lambda A, N, q, P: (lambda d, j: (np.exp(-(d / (LB[j, 3] * 4.5)) ** 2) * .8 * smooth(.0004, .0014, LB[j, 3]), hexc('#5f7cff'), .55))(*LK.query(A, workers=2))
K.coat('#5a4cb4', '#40358c', '#30286e', 'feather', .012, .5, marks=[vglow, vein, K.m_region('#7f86ea', (0, Y - .02, .15), (.05, .04, .07), .7, .22), K.m_head('#8a84dc', (0, -.07, .03), (.08, .05, .10), .4)], tone=.34, gap=.6, mouthc='#17122e')
K.pose = {'chest': [-.04, .05, 0], 'neck': [.0, .14, 0], 'head': [.06, .26, .06], 'tail0': [-.04, -.05, 0]}
wonder(K, trace='sparks', power=(0, Y, .02), reach=.7)
wg_ = kit_.write_glb; BZ = [('tail0', -.30), ('hips', -.13), ('spine', -.01), ('chest', .07)]
def soft(path, bones, parts, *a, **k):   # the glass bends like one piece: weights run from bone to bone along the back
    bn = [q[0] for q in bones]; v = np.asarray(parts[0]['v'], float); w = np.array(parts[0]['w'], np.float32); r = np.hypot(v[:, 0], v[:, 1] - np.interp(-v[:, 2], -zq, GY)); q = (np.abs(r - np.interp(-v[:, 2], -zq, GR)) < 4e-4) & (v[:, 2] <= .1501) & (v[:, 2] >= -.3801); W = np.zeros((q.sum(), len(bn)), np.float32)
    for i, (n, z) in enumerate(BZ): o = np.zeros(4); o[i] = 1; W[:, bn.index(n)] = np.interp(v[q, 2], [y for _, y in BZ], o)
    w[q] = W; parts[0]['w'] = w; print('soft glass', int(q.sum())); return wg_(path, bones, parts, *a, **k)
kit_.write_glb = soft
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(res=.0030, tris=42000)
import json; J_ = json.load(open(sys.argv[1] + '.json')); J_['whole'] = True; json.dump(J_, open(sys.argv[1] + '.json', 'w'))   # the sails are most of him: keep them in the far model
