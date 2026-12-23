"""POISON 2, stage 1. VIALING, the child of Scorvial. One idea: it owns one glass bead and is terribly careful with it.
Soft, grey and fuzzy like a young scorpion before its first moult, almost all of it head and eyes. The tail curls over the head and lets the bead hang down in front, and both little mittens are held up under it, just in case.
The bead is the first drop of venom of its life, and the only thing that glows; its light falls on the face that looks up at it. The rest is a child.
The mark of the family is the bottle: here a bead, no bigger than its own eye."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import kit, struct
from plans import *
K = Beast('poison_02_s1'); GLOW = '#5a6a2a'; B = K.b.bone; rad = np.radians; PI = np.pi; b = K.b
K.H = H = .66; K.hc = V(0, .345, .130); K.S, K.L = .34, .40; h = K.h
for n_, p_, at_ in (('root', None, (0, 0, 0)), ('hips', 'root', (0, .235, -.285)), ('spine', 'hips', (0, .245, -.165)), ('chest', 'spine', (0, .250, -.045)), ('head', 'chest', (0, .270, .020)), ('jaw', 'head', (0, .240, .260))): B(n_, p_, at_)
TP = [V(0, .250, -.375), V(0, .320, -.480), V(0, .450, -.555), V(0, .610, -.560), V(0, .765, -.490), V(0, .880, -.355), V(0, .935, -.185), V(0, .930, -.010), V(0, .870, .150)]; K.nk = [K.hc]; K.tail = TP
for i in range(8): B(f'tail{i}', f'tail{i - 1}' if i else 'hips', TP[i])
# ------------------------------------------------------------------ body: a bean with five soft folds; on it a head that is much too big
for z_, y_, rx, ry, bn in ((-.030, .245, .178, .118, 'chest'), (-.115, .243, .172, .112, 'spine'), (-.195, .240, .158, .104, 'spine'), (-.270, .238, .138, .094, 'hips'), (-.338, .240, .110, .080, 'hips')): b.ell(bn, (0, y_, z_), (rx, ry, .072), .014)
e, c = K._e, K._c
e('head', (0, .010, -.020), (.350, .250, .290), .05); e('head', (.180, -.070, .110), (.170, .135, .165), .08); e('head', (.165, .165, .085), (.150, .095, .170), .07); e('head', (0, -.060, .200), (.120, .105, .100), .07)
EC = V(.205, .040, .172); e('head', tuple(EC), (.150, .150, .150), .030)
e('jaw', (.052, -.172, .270), (.050, .058, .052), .010)
EYES['bead'] = [(-.97, -.04), (-.80, .42), (-.36, .76), (.20, .86), (.70, .68), (.97, .22), (.93, -.28), (.60, -.68), (.04, -.82), (-.52, -.68), (-.86, -.36)]
K.look('bead', at=(.262, .062, .300), look=(.42, .16, .88), size=.150, top='#3f8a08', low='#e6ff6a', glow=.45, slit=.5, tall=.60, tilt=0, lid=0, iris=(-.04, .10, .88), pupil='#120a1c', lash='#2a1c48')
_d = K.dec[-1]; _D = b.arrays(); ECW, ERW = h(*EC), .150 * H; _S = _d['shape']; _i = int(np.argmax(_S[:, 0])) + 1
def lidrow(pts, up, r, out, n=17, k=.014):  # lids of soft skin that lie on the ball of the eye
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; t_ = np.linspace(0, 1, n); R_ = r * H * (.45 + .55 * np.sin(PI * np.clip(t_ * .9 + .06, 0, 1)) ** .6)
    for i in range(n - 1): b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
lidrow(_S[:_i], .04, .020, .004, k=.012); lidrow(_S[:_i] * V(1.0, 1.05), .20, .024, -.010, k=.04); lidrow(np.vstack([_S[_i - 1:], _S[:1]]), -.045, .014, .002, k=.026)
# ------------------------------------------------------------------ eight stubs with a black toe, and two mittens held up under the bead
LEGS = [[(.120, .225, .040), (.225, .290, .120), (.300, .180, .185), (.325, .012, .205)], [(.130, .225, -.040), (.255, .295, -.030), (.345, .180, -.010), (.372, .012, -.005)], [(.125, .225, -.125), (.245, .290, -.175), (.330, .175, -.225), (.355, .012, -.240)], [(.105, .225, -.205), (.200, .280, -.310), (.262, .170, -.400), (.280, .012, -.430)]]
for i, l in enumerate(LEGS):
    P = [V(*q) for q in l]; par = 'chest' if i < 2 else 'spine'
    for j in range(3): q = f'l{i}' + 'abc'[j]; K.pair(q, par, P[j]); par = q; r0, r1 = ((.032, .025), (.026, .020), (.021, .0125))[j]; b.cap(q + 'R', P[j], P[j + 1], r0, r1, .012 if j else .03); j and b.ell(q + 'R', P[j], (.029 - .004 * j,) * 3, .010)
    b.ell(f'l{i}cR', P[3] + V(0, .008, 0), (.018, .016, .018), .010)
AR = [V(.130, .245, .110), V(.338, .318, .190), V(.292, .515, .262)]; PM = V(.212, .652, .296); K.pair('fa', 'chest', AR[0]); K.pair('fb', 'fa', AR[1]); K.pair('fc', 'fb', AR[2]); K.pair('fd', 'fc', PM + V(-.020, .034, .012))
b.cap('faR', AR[0], AR[1], .034, .026, .03); b.ell('fbR', AR[1], (.031, .031, .031), .010); b.cap('fbR', AR[1], AR[2], .025, .021, .010); b.ell('fcR', AR[2], (.027, .027, .027), .008); b.cap('fcR', AR[2], PM, .021, .040, .012); b.ell('fcR', PM + V(.008, 0, 0), (.062, .058, .054), .018)
for bn, pts, rr in (('fcR', [PM + V(-.020, -.022, .012), PM + V(-.076, -.046, .034), PM + V(-.146, -.034, .028)], (.036, .027, .014)), ('fdR', [PM + V(-.014, .034, .014), PM + V(-.044, .094, .036), PM + V(-.094, .128, .042)], (.031, .025, .014))): b.cap(bn, pts[0], pts[1], rr[0], rr[1], .014); b.cap(bn, pts[1], pts[2], rr[1], rr[2], .008)  # two soft fingers: one under the glass, one beside it
# ------------------------------------------------------------------ tail: a string of soft beads, thinner to the end
TRR = (.062, .056, .050, .045, .041, .037, .033, .029)
for i in range(8): d = unit(TP[i + 1] - TP[i]); b.cap(f'tail{i}', TP[i] + d * .012, TP[i + 1] - d * .022, TRR[i] * .80, TRR[i] * .92, .006); b.ell(f'tail{i}', lerp(TP[i], TP[i + 1], .62), V(1, 1, 1) * TRR[i] * 1.24, .012)
b.cap('hips', V(0, .240, -.330), TP[0], .070, .060, .05); K.freeze()
for n_, col, k_ in (('venom', '#8ef01f', {}), ('cuff', ['#3a3054', '#5d5280', '#8d83ac'], dict(rough=.85)), ('claw', ['#8d83ac', '#5a4f7c', '#2c2344'], dict(rough=.8)), ('fuzz', ['#7f76a0', '#b9b2d2', '#efeafa'], dict(rough=.95)), ('bub', ['#b9f54a', '#f0ffc4', '#ffffff'], dict(glow=.55, rough=.4)), ('eyelet', ['#0a0812', '#1a1230', '#3a5a2a'], dict(rough=.7)), ('cord', ['#c07cff', '#e2c2ff'], dict(glow=.15))): K.pal(n_, col, **k_)
K.pal('tongue', ['#a83a66', '#ff8ab4', '#ffb4cc'], rough=.6); GL = []; LIGHT = unit(V(.55, .62, .56))
def lathe(a, b_, r, nt=30, ns=40, u=None):
    """Surface of revolution between two points; r: function of t. Returns points (nt x ns), t and angle, and faces."""
    d = unit(b_ - a); u = V(1, 0, 0) if u is None else u; u = unit(u - d * np.dot(u, d)); w = np.cross(d, u); t = np.linspace(0, 1, nt); th = np.arange(ns) / ns * 2 * PI; rr = r(t); v = a + d * (t * np.linalg.norm(b_ - a))[:, None, None] + (u[None] * np.cos(th)[:, None] + w[None] * np.sin(th)[:, None])[None] * rr[:, None, None]; f = []
    for i in range(nt - 1):
        for j in range(ns): k = (j + 1) % ns; p, q, m_, o = i * ns + j, i * ns + k, (i + 1) * ns + j, (i + 1) * ns + k; f += [[p, q, m_], [q, o, m_]]
    f = np.array(f); v = v.reshape(-1, 3); g = f[nt // 2 * ns * 2]; nn = np.cross(v[g[1]] - v[g[0]], v[g[2]] - v[g[0]]); mid = lerp(a, b_, .5); f = f if np.dot(nn, v[g[0]] - mid) > 0 else f[:, ::-1]; return v, f, np.repeat(t, ns), np.tile(th, nt)
def pearl(p, r_, pal, bone):  # a small ball that costs little
    n, m = 6, 8; a, b = np.linspace(-PI / 2, PI / 2, n), np.arange(m) / m * 6.283; v = np.stack([np.outer(np.cos(a), np.cos(b)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(b))], 2).reshape(-1, 3) * r_ + p; f = [[i * m + j, (i + 1) * m + j, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)] + [[i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m] for i in range(n - 1) for j in range(m)]; K.parts.append(((v, np.array(f), np.c_[np.repeat(np.linspace(0, .99, n), m) + 2 * K.T(pal), np.zeros(n * m)]), 8, bone, False))

# ------------------------------------------------------------------ the bead
BA, BD = TP[8] + V(0, -.006, .012), unit(V(0, -.72, .52)); BL, BR = .262, .118; b1 = BA + BD * BL; r = lambda t: .030 + (BR - .030) * np.clip(np.sin(PI * np.clip(t, 0, 1) ** 1.18), 0, 1) ** .62
B('tail8', 'tail7', TP[8]); GL.append((lathe(BA, b1, lambda t: r(t) * np.where(t > .985, .30, 1), 18, 24, LIGHT), 'tail8', BD)); BC = lerp(BA, b1, .56)
q0, q1 = lerp(BA, b1, .09), lerp(BA, b1, .955); v, f, t, th = lathe(q0, q1, lambda t: np.maximum(r(.09 + .865 * t) - .014, .004) * np.sqrt(np.clip(1 - np.abs(2 * t - 1) ** 9, 0, 1)), 17, 24); lo, hi = v[:, 1].min(), v[:, 1].max(); lv = lerp(lo, hi, .66); depth = np.clip((v[:, 1] - lo) / (lv - lo), 0, 1); v[:, 1] = np.minimum(v[:, 1], lv); K.parts.append(((v, f, np.c_[depth * .998 + 2 * K.T('venom'), np.zeros(len(v))]), 8, 'tail8', False))
rg = np.random.default_rng(4)
for z in range(9): u_ = unit(rg.normal(size=3)); p = BC + u_ * (BR - .020); [pearl(p, rg.choice([.006, .009, .013]), 'bub', 'tail8') for _ in (0,) if p[1] < lv]
cu = lathe(BA - BD * .030, BA + BD * .040, lambda t: np.interp(t, [0, .12, .40, .62, .85, .96, 1], np.array([.030, .044, .050, .043, .051, .046, .034])), 11, 20); K.parts.append(((cu[0], cu[1], np.c_[cu[2] * .999 + 2 * K.T('cuff'), np.zeros(len(cu[0]))]), 8, 'tail8', False))
K.hard2([b1 - BD * .012, b1 + BD * .012, b1 + BD * .034 + V(0, 0, -.006), b1 + BD * .052 + V(0, .0, -.016)], [.024, .018, .010, .0012], 'claw', 'tail8', False, n=12, seg=10)  # a thorn that could not hurt a fly
# ------------------------------------------------------------------ toes, finger tips, the little side eyes, the fuzz of a young skin
for i, l in enumerate(LEGS): p = V(*l[3]); d = unit(V(l[3][0] - l[2][0], -.05, l[3][2] - l[2][2])); K.hard2([p + V(0, .012, 0) + d * .012, p + d * .030 + V(0, .006, 0), p + d * .046 - V(0, .006, 0)], [.0165, .0110, .0012], 'claw', f'l{i}cR', n=8, seg=8)
for q, r_ in (((.40, -.035, .13), .0135), ((.405, -.090, .085), .0100)): p, n = K.hit(h(.2, q[1], q[2]), V(1, 0, .15), .12); K.ball(p - n * r_ * .3, r_, 'eyelet', 'head')
rf = np.random.default_rng(12); S_ = K.b.arrays()
def fuzz(o, d, bn, l, w=.0030): p, n = K.hit(o, d, .5); q = unit(n + V(*rf.uniform(-.35, .35, 3)) + V(0, .12, -.30)); K.hard2([p - n * .003, p + n * l * .45 + q * l * .1, p + q * l + V(0, -.12 * l, 0)], [w, w * .62, w * .10], 'fuzz', bn, n=5, seg=4)
def down(o, d, bn, l, w, lean, sink=.012):  # a flat soft lock, as a chick has it
    p, n = K.hit(o, d, .5); q = unit(n * .55 + lean + V(*rf.uniform(-.22, .22, 3))); K.hard2([p - n * sink, p + n * l * .30 + q * l * .20, p + q * l * .72 + V(0, .02 * l, 0), p + q * l + V(0, -.06 * l, 0)], [w * .8, w, w * .62, w * .05], 'fuzz', bn, n=7, seg=6, flat=.55)
for r_, (z, l, w, m) in enumerate(((-.018, .085, .0190, 13), (-.052, .076, .0175, 12), (-.088, .062, .0155, 11))):  # the collar of a first winter
    for k in range(m): a = (k + .5 * (r_ % 2) + .25) / m * PI * .86; down(V(0, .245, z), V(np.sin(a), np.cos(a), 0), 'chest', l * rf.uniform(.82, 1.18), w * rf.uniform(.85, 1.15), V(.55 * np.sin(a), .5 * np.cos(a) - .10, -.75))
for x, z, l in ((.012, .02, .070), (.040, -.01, .058), (.018, -.05, .062), (.055, -.06, .046), (.0, -.09, .052)): down(h(x, .10, z), V(x * 2, 1, 0), 'head', l, .0125, V(x * 5, .55, -.45))  # a tuft that cannot be combed
for z, l in ((-.150, .044), (-.222, .040), (-.296, .036)):
    for k in range(5): a = (k + .5) / 5 * PI * .45; down(V(0, .24, z), V(np.sin(a), np.cos(a), 0), 'spine' if z > -.25 else 'hips', l * rf.uniform(.85, 1.15), .0100, V(.3 * np.sin(a), .1, -.9))
K.hard2([h(.004, -.196, .270), h(.004, -.214, .318), h(.008, -.240, .338)], [.0165, .0150, .0085], 'tongue', 'jaw', False, n=8, seg=10, flat=.6)  # with the tip of the tongue between the teeth, as everybody does who carries something
# ------------------------------------------------------------------ paint: ash, dove and a breath of violet; the light of the bead lies on everything that looks at it
def drop(x, y, w):  # a drop on its side: round in front (y = -1), drawn out to a point behind (y = 1). < 1 is inside
    y = np.asarray(y); k = np.sqrt(np.clip(1 - y * y, 0, 1)) * (1 - .62 * smooth(-.6, 1., y)); return np.where(np.abs(y) < 1, np.abs(x) / (w * k + 1e-4), 9.)

GLO = hexc('#a8f02c'); BODY = K.base
def _skin(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; big = noise3(P, 5., 3) - .5; g1, g2 = noise3(P, 130., 2) - .5, noise3(P, 32., 3) - .5; hd = smooth(-.36, -.26, q[:, 2]) * smooth(-.34, -.24, q[:, 1]) * (A[:, 1] < .535) * (A[:, 0] < .275); hm = .0010 * g1 + .0012 * g2; occ = np.clip(1 - field(BODY, P + N * .035) / .035, 0, 1)
    c = ramp(['#f1ebf6', '#cfc7de', '#a49bc0', '#7b7199', '#5d5380'], np.clip(.52 + .46 * N[:, 1] + .45 * big, 0, 1)); c = c * (1 + .20 * g1 + .34 * g2)[:, None]
    cap = smooth(.02, .20, q[:, 1] + .55 * np.clip(.18 - q[:, 2], 0, .5) - .05 * np.cos(Q[:, 0] * 16) + .05 * big) * hd; c = mix(c, ramp(['#8f83b4', '#5f5288', '#43376a'], np.clip(.5 + .6 * g2 + .5 * N[:, 1] - .3, 0, 1)), .78 * cap); sd_ = (1 - hd) * smooth(.15, .75, N[:, 1]) * (P[:, 2] < .05) * (A[:, 0] < .20) * (P[:, 1] < .42); c = mix(c, hexc('#5a4d84'), .60 * sd_)
    # folds of the back: every plate has a pale rear edge, in its middle sleeps a drop that does not glow yet
    y = np.arctan2(A[:, 0], P[:, 1] - .235); fz = np.interp(P[:, 2], [-.40, -.304, -.232, -.155, -.072, .02], [0, 1, 2, 3, 4, 5]); fr = fz % 1; bk = (1 - hd) * smooth(.0, .25, N[:, 1]) * (P[:, 2] < .03) * (P[:, 2] > -.40) * (P[:, 1] < .40) * (A[:, 0] < .19); c = mix(c, hexc('#ded7ec'), .55 * bk * smooth(.24, .06, fr)); m = drop(A[:, 0] - .062, -(fr - .56) / .26, .020); c = mix(c, hexc('#6a4aa0'), .62 * bk * smooth(1.1, .8, m)); c = mix(c, hexc('#8fbf5a'), .35 * bk * smooth(.6, .3, m))
    # tail: a dark ring in every joint
    D, j = TK.query(P, workers=-1); tl = smooth(.085, .070, D) * (P[:, 2] < .2) * ((P[:, 1] > .36) | (P[:, 2] < -.42)) * (A[:, 0] < .08) * (1 - hd); tt = (j / 319. * 8) % 1; c = mix(c, hexc('#544a78'), .55 * tl * smooth(.20, .05, np.minimum(tt, 1 - tt))); c = mix(c, hexc('#e4def0'), .35 * tl * smooth(.25, .0, np.abs(tt - .62)))
    kt = np.clip((j / 319. * 8).astype(int), 0, 7); ax_ = TA[kt]; o_ = P - TM[kt]; up_ = TU[kt]; rr = np.linalg.norm(o_ - ax_ * (o_ * ax_).sum(1, keepdims=True), axis=1) + 1e-6; cs = np.clip(np.maximum((o_ * up_).sum(1), np.abs(o_[:, 0])) / rr, -1, 1); da = np.hypot(np.arccos(cs) * TRK[kt], (o_ * ax_).sum(1)) / (.010 + .0022 * kt); gl = smooth(1.12, .80, da) * tl; ha = np.exp(-(da / 2.1) ** 2) * tl; c = mix(c, hexc('#c8ff5a'), gl); em_t = hexc('#a8f02c') * (gl * (.18 + .10 * kt) + .10 * ha * kt / 7)[:, None]  # venom that is on its way: a dot in every joint, each a little brighter than the last
    # face: a plum shadow round the eyes, a pale muzzle, two dark freckles as brows, rosy cheeks
    er = np.linalg.norm(Q - EC, axis=1); c = mix(c, hexc('#4a3570'), .40 * hd * np.exp(-((er - .150) / .030) ** 2) * smooth(-.25, .10, q[:, 1] - .04 + .5 * (Q[:, 0] - .2))); mz = np.exp(-(np.linalg.norm((Q - V(0, -.10, .30)) / V(.14, .11, .16), axis=1)) ** 2.4); c = mix(c, hexc('#f3eef8'), .62 * mz * hd); bl = np.exp(-(np.linalg.norm((Q - V(.300, -.120, .215)) / V(.075, .050, .10), axis=1)) ** 2.2); c = mix(c, hexc('#e79ad0'), .50 * bl * hd)
    br = drop((q[:, 1] - .228 - .10 * (Q[:, 0] - .17)), (Q[:, 0] - .175) / .062, .022) + 9. * (q[:, 2] < .05); c = mix(c, hexc('#3f3264'), .80 * hd * smooth(1.1, .85, br)); no = np.abs(Q[:, 0]) / .010; c = c * (1 - .30 * hd * smooth(1.2, .4, no) * smooth(.12, .20, q[:, 1]) * smooth(.36, .2, q[:, 2]))[:, None]
    jw = smooth(.066, .056, np.linalg.norm(Q - V(.052, -.172, .270), axis=1)); c = mix(c, hexc('#8a80aa'), .8 * jw); c = mix(c, hexc('#3c3158'), .8 * jw * smooth(-.195, -.215, q[:, 1]))
    # mittens and feet get darker to the point
    ft = smooth(.085, .015, P[:, 1]); c = mix(c, hexc('#4b4070'), .70 * ft); fd = smooth(.045, .125, (PM[0] - A[:, 0]) + .0) * (A[:, 0] > .04) * (P[:, 2] > .20) * (P[:, 1] > .56) * (~(hd > .5)); c = mix(c, hexc('#4b4070'), .75 * fd)
    c = c * (1 - .42 * smooth(.35, 1., occ))[:, None]; li = BC - P; r_ = np.linalg.norm(li, axis=1); w = np.clip((li * N).sum(1) / r_ * .75 + .25, 0, 1) * np.exp(-(r_ / .34) ** 2); em = GLO * (.46 * w)[:, None] + em_t; c = mix(c, c * hexc('#eaffb0') * 1.15, np.clip(1.1 * w, 0, 1)); return c, hm, np.clip(.88 + .12 * g2 + .1 * g1, .7, .98), em
TA = np.array([unit(TP[i + 1] - TP[i]) for i in range(8)]); TM = np.array([lerp(TP[i], TP[i + 1], .62) for i in range(8)]); TRK = np.array(TRR) * 1.24; TU = np.array([unit(np.cross(V(1, 0, 0), a)) for a in TA]); TU = TU * np.sign((TU * (TM - V(0, .60, -.20))).sum(1))[:, None]
TK = cKDTree(np.vstack([lerp(TP[i], TP[i + 1], s) for i in range(8) for s in np.linspace(0, .975, 40)])); _hard0 = K._hard
def _hard(k, P, sv, N, ed):
    c, h_, r, e_ = _hard0(k, P, sv, N, ed); nm = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(nm) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); z = i == nm.index('venom')
    if z.any(): u = t[z]; w = noise3(P[z] * V(1, 1.6, 1), 13., 3); q = ramp(['#1f5a06', '#4fae0c', '#8cec1c', '#c8ff46'], np.clip(u * .92 + .30 * (w - .5), 0, 1)); q = mix(q, hexc('#f2ffb4'), smooth(.965, .995, u) * .75); c[z] = q; e_[z] = q * (.36 + .46 * u)[:, None]; r[z] = .25
    return c, h_, r, e_
K._skin, K._hard = _skin, _hard; K.alive = .08; K.shade = (.60, .54, .78)
def glass(bn, bi, one, S):
    from PIL import Image
    v, n, uv, f, w, o = [], [], [], [], [], 0
    ns = 24; u = np.linspace(0, 1, ns + 1)
    for (q, g, t, th), bone, ax in GL:
        nt = len(q) // ns; wrap = lambda a: np.concatenate([a, a[:, :1]], 1); p = wrap(q.reshape(nt, ns, 3)).reshape(-1, 3); nn = wrap(kit.normals(q, g).reshape(nt, ns, 3)).reshape(-1, 3); m = nt * (ns + 1)
        G = np.array([k for i in range(nt - 1) for j in range(ns) for k in ([i * (ns + 1) + j, i * (ns + 1) + j + 1, (i + 1) * (ns + 1) + j], [i * (ns + 1) + j + 1, (i + 1) * (ns + 1) + j + 1, (i + 1) * (ns + 1) + j])]); z = G[ns * nt]; G = G if np.cross(p[z[1]] - p[z[0]], p[z[2]] - p[z[0]]) @ nn[z[0]] > 0 else G[:, ::-1]
        T_ = t.reshape(nt, ns)[:, 0]; v.append(p); n.append(nn); uv.append(np.c_[np.tile(u, nt), np.repeat(T_ * .98 + .01, ns + 1)]); f.append(G + o); o += m; w.append(one(m, bone))
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); X = lambda c0: np.abs((x - c0 + .5) % 1 - .5); band = lambda c0, wd, a, b_: smooth(wd, wd * .55, X(c0 + .02 * np.sin(y * 3))) * smooth(a, a + .10, y) * smooth(b_, b_ - .16, y); neck = np.maximum(smooth(.16, .02, y), smooth(.86, .98, y)); hi = np.maximum.reduce([band(0., .034, .20, .74), .55 * band(.075, .010, .26, .66), .85 * smooth(.030, .018, np.hypot(X(0.) * 1.0, (y - .83) * .55)), .38 * band(.55, .020, .30, .78)]); al = np.clip(.10 + .34 * neck + hi * .86, 0, 1); col = mix(np.broadcast_to(hexc('#c9f7a8'), (S, S, 3)), hexc('#ffffff'), smooth(.1, .5, hi)); col = mix(col, hexc('#a78ad0'), neck * .5 * (1 - hi)); em = Image.fromarray((srgb(col * (hi * .55)[..., None]).clip(0, 1) * 255).astype(np.uint8))
    return dict(name='glass', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray((np.dstack([srgb(col), al]).clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA'), emit=em, rough=.08, blend=True)
K.extra = [glass]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [glass(bn, bi, one, 512)], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] == 'glass': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
import hero; from eyes import alive; _ep = hero.eye_paint
def eye_paint(x, y, shape, **k):  # the pupil is a drop too: round below, drawn out to a point above
    pu = hexc(k.get('pupil', '#120a1c')); sl, tl = k.get('slit', .2), k.get('tall', .8); c, e = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0.}); ix, iy, ir = k['iris']; Y = (y - iy + .10 * ir) / (tl * ir); m = smooth(1.10, .92, drop(x - ix - .02 * Y, Y, sl * ir * 1.35)) * (c[..., 3] > 0); ins = smooth(.012, -.012, hero.poly(x.ravel(), y.ravel(), hero.catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2] if len(shape) > 5 else shape).reshape(x.shape) + .02); m = m * ins
    q = mix(c[..., :3], pu, m); e = e * (1 - m)[..., None]; return alive(np.dstack([q, c[..., 3]]), e, x, y, iris=(-.04, .10, .88), pupil=(.50, .60), light=(-.34, .20), fibre=1.0, shadow=.8, glow=.45)
hero.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512):  # the eye always lies on top of the face, never cut by it
    p = _ey(iris, one, S); A = K.b.arrays(); v = p['v']
    for _ in range(3): f_ = field(A, v); v = v + p['n'] * np.clip(.0035 - f_, 0, .02)[:, None]
    p['v'] = v; p['rough'] = .85; return p
K._eyes = _eyes

_ey2 = K._eyes
def _eyes(iris, one, S=512):  # the drawn eye lies exactly on the ball of the eye, so that lids cut it with a clean line
    p = _ey2(iris, one, S); v = p['v']; c_ = ECW * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = unit3(v - c_); p['n'] = d; p['v'] = c_ + d * (ERW + .0018); p['rough'] = .85; return p
K._eyes = _eyes
K.pose = dict(chest=[-.03, .05, .02], head=[-.20, .10, .10], faR=[0, .04, 0], l0aR=[0, -.10, 0], l1aL=[0, .08, 0])
# ============================================================ the power at work: venom that glows, runs and hisses, and the breath that rises from it
import struct
from PIL import Image
PI2 = 6.283185; SOL, MIS = [[], [], [], [], 0], [[], [], [], [], 0]; K.b.bone('perch', 'root', [0, 0, 0]); RX = np.random.default_rng(17)
def putx(M, v, f, u, w): M[0].append(np.asarray(v, float)); M[1].append(np.asarray(f, int) + M[4]); M[2].append(u); M[3].append((w, len(v))); M[4] += len(v)
def gridx(n, m): return np.array([k for i in range(n - 1) for j in range(m - 1) for k in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])])
def dropx(p, r, w, st=1.5, t0=0., t1=.9, n=8, m=9): a, q = np.linspace(-PI2 / 4, PI2 / 4, n), np.arange(m + 1) / m * PI2; k = np.sin(a); wd = np.cos(a) * (np.where(k > 0, 1 - .72 * np.clip(k, 0, 1) ** 1.3, 1) if st > 1.05 else 1.); putx(SOL, np.stack([np.outer(wd, np.cos(q)), np.outer(k * st, np.ones(m + 1)), np.outer(wd, np.sin(q))], 2).reshape(-1, 3) * r + p, gridx(n, m + 1), np.c_[np.tile(np.arange(m + 1) / m, n) * .34 + .02, np.repeat(np.linspace(t0, t1, n), m + 1)], w)
def tubex(P, r, w, u0=.42, u1=.66, seg=6): n = len(P); T = unit3(np.gradient(P, axis=0)); A2 = unit3(np.cross(T, V(.31, .27, .91))); B2 = np.cross(T, A2); a = np.arange(seg + 1) / seg * PI2; r = np.broadcast_to(r, (n,)); putx(SOL, (P[:, None] + (A2[:, None] * np.cos(a)[None, :, None] + B2[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3), gridx(n, seg + 1), np.c_[np.tile(lerp(u0, u1, np.arange(seg + 1) / seg), n), np.repeat(np.linspace(.01, .99, n), seg + 1)], w)
def leafx(q, d, L_, w_, up, w, n=9): C = q + d * (np.linspace(0, 1, n) * L_)[:, None] + V(0, 1, 0) * (.10 * L_ * np.sin(PI2 / 2 * np.linspace(0, 1, n)))[:, None]; s_ = unit(np.cross(d, up)); x = np.linspace(-1, 1, 5); W_ = w_ * np.sin(PI2 / 2 * np.linspace(.03, 1, n) ** .8); nn = np.cross(s_, d); putx(SOL, (C[:, None] + s_ * (x[None] * W_[:, None])[..., None] + nn * (.35 * W_[:, None] * np.abs(x)[None] ** 1.6)[..., None]).reshape(-1, 3), gridx(n, 5), np.c_[np.tile(.70 + .28 * (x * .5 + .5), n), np.repeat(np.linspace(.01, .99, n), 5)], w)
PUDS = []
def glasspud(bn, bi, one, S):  # flat shining puddles: a soft edge that runs out into nothing, and rings that spread where a drop has landed
    v, f, u, o_ = [], [], [], 0; m, g = 24, 8; tau = 2 * np.pi; a = np.arange(m + 1) / m * tau; r = np.linspace(0, 1., g); i, j = np.meshgrid(np.arange(g - 1), np.arange(m), indexing='ij'); q0 = (i * (m + 1) + j).ravel(); F0 = np.vstack([np.c_[q0, q0 + m + 1, q0 + 1], np.c_[q0 + 1, q0 + m + 1, q0 + m + 2]])
    for c0, R_, sd in PUDS:
        ed = 1 + .10 * np.cos(2 * a + sd) + .07 * np.cos(3 * a + 2 * sd) + .03 * np.cos(5 * a - sd); y = .0018 + .0030 * np.exp(-((r - .36) / .06) ** 2) + .0018 * np.exp(-((r - .64) / .07) ** 2); q = np.stack([c0[0] + (r[:, None] * R_ * 1.25 * ed[None]) * np.sin(a)[None], c0[1] + y[:, None] * np.ones(m + 1)[None], c0[2] + (r[:, None] * R_ * 1.25 * ed[None]) * np.cos(a)[None] * .92], -1).reshape(-1, 3)
        z = q[F0[len(F0) // 2]]; F = F0 if np.cross(z[1] - z[0], z[2] - z[0])[1] > 0 else F0[:, ::-1]; v.append(q); f.append(F + o_); o_ += len(q); u.append(np.c_[(.5 + .495 * r[:, None] * np.sin(a)[None]).ravel(), (.5 - .495 * r[:, None] * np.cos(a)[None]).ravel()])
        for k in range(7 if R_ > .09 else 4 if R_ > .045 else 3):  # half domes that swell and burst
            b0 = sd + k * 2.4; rb = R_ * (.30, .17, .23, .12, .19, .10, .14)[k]; cb = c0 + V(np.sin(b0), 0, np.cos(b0) * .92) * R_ * (.30 + .52 * ((k * .618) % 1)); el, az = np.meshgrid(np.linspace(0, PI2 / 4, 4), np.arange(11) / 10 * PI2, indexing='ij'); q = cb + np.stack([np.cos(el) * np.sin(az), np.sin(el) * .92, np.cos(el) * np.cos(az)], -1).reshape(-1, 3) * rb; F = gridx(4, 11); z = q[F[8]]; F = F if np.cross(z[1] - z[0], z[2] - z[0]) @ (z.mean(0) - cb) > 0 else F[:, ::-1]; rr_ = (1 - el / (PI2 / 4)) * .066; v.append(q); f.append(F + o_); o_ += len(q); u.append(np.c_[(.075 + rr_ * np.sin(az)).ravel(), (.075 - rr_ * np.cos(az)).ravel()])
    v, f, u = np.vstack(v), np.vstack(f), np.vstack(u); T_ = 512; y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.) * 2 - 1; r = np.hypot(x, y); n1 = noise3(np.c_[x.ravel() * 3, y.ravel() * 3, 0 * x.ravel()], 1., 3).reshape(T_, T_); sw = .55 + .45 * np.cos(np.arctan2(-y, x) - 2.1); rg = .62 * np.exp(-((r - .34) / .020) ** 2) * sw + .34 * np.exp(-((r - .60) / .022) ** 2) * sw[::-1] + .55 * np.exp(-(r / .07) ** 2); hl = np.exp(-((r - .52) / .07) ** 2) * smooth(.75, .2, np.abs(np.angle(np.exp(1j * (np.arctan2(-y, x) - 2.3)))))
    c = ramp(['#f2ff9a', '#b8f24a', '#63d85a', '#2fb890'], np.clip(r * .95 + .35 * (n1 - .5), 0, 1).ravel()).reshape(T_, T_, 3); c = mix(c, hexc('#fbffd8'), np.clip(.70 * rg + .85 * hl, 0, .92)); al = np.clip(.68 * smooth(.93, .70, r + .16 * (n1 - .5)) + .30 * rg * smooth(1., .7, r) + .4 * hl, 0, .92); im = lambda q: (srgb(np.clip(q, 0, 1)) * 255 + .5).astype(np.uint8); rb = np.hypot(x + .85, y + .85) / .132; B_ = rb < 1.08; hb = smooth(.24, .12, np.hypot(x + .885, y + .895) / .132); c = np.where(B_[..., None], mix(mix(hexc('#a8ec3c'), hexc('#f2ffb8'), smooth(.55, 1., rb)), hexc('#ffffff'), hb), c); al = np.where(B_, np.clip(.26 + .60 * smooth(.45, 1., rb) + .7 * hb, 0, .95), al)
    return dict(name='glasspud', v=v, n=kit.normals(v, f), uv=u, f=f, w=one(len(v), 'perch'), color=Image.fromarray(np.dstack([im(c), (al * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(im(c * (.08 + .16 * np.clip(rg, 0, 1))[..., None])), rough=.05, blend=True)
def puddlex(c0, R_, sd, w='perch'):  # a flat mirror of venom with a few drops that jump where one has landed
    PUDS.append((np.asarray(c0, float), R_, sd))
    for k in range(5 if R_ > .06 else 3): a_ = sd + k * PI2 / 5; dropx(c0 + V(np.sin(a_), 0, np.cos(a_)) * R_ * (.20 + .10 * (k % 2)) + V(0, .024 + .022 * ((k * 3) % 5), 0), .0056 + .0016 * (k % 3), w, 1.25, n=6, m=7)
def wispx(C, wd, w, sd, twist=1.2, n=34, m=6):  # a breath: two thin veils that cross and turn round each other
    C = catmull(C, n); t = np.linspace(0, 1, n); T = unit3(np.gradient(C, axis=0)); U = unit3(np.cross(T, V(.2, .1, .97))); Q = np.cross(T, U); W_ = np.interp(t, np.linspace(0, 1, len(wd)), wd); x = np.linspace(-1, 1, m)
    for k in range(2): a = twist * PI2 * t * .5 + k * PI2 / 4 + sd; S_ = U * np.cos(a)[:, None] + Q * np.sin(a)[:, None]; N_ = np.cross(T, S_); v = (C[:, None] + S_[:, None] * (x[None] * W_[:, None])[..., None] + N_[:, None] * (.30 * W_[:, None] * np.cos(x * 2.4 + 6 * t[:, None] + sd))[..., None]).reshape(-1, 3); putx(MIS, v, gridx(n, m), np.c_[np.repeat(t, m) * .98 + .01, (np.tile(x * .5 + .5, n) + (int(sd * 7 + k) % 2)) / 2], w)
def _w(one, n, w): return one(n, w) if isinstance(w, str) else sum(one(n, k) * np.broadcast_to(x, n)[:, None].astype(np.float32) for k, x in w)
def _pack(M, one): return dict(v=np.vstack(M[0]), n=kit.normals(np.vstack(M[0]), np.vstack(M[1])), uv=np.vstack(M[2]), f=np.vstack(M[1]), w=np.vstack([_w(one, n, w) for w, n in M[3]]))
def _im(q): return (srgb(np.clip(q, 0, 1)) * 255 + .5).clip(0, 255).astype(np.uint8)
def venomx(one, S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); R = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(S, S, 3); g = R(['#f3ff8a', '#d4fb4c', '#98ee3a', '#48d468', '#1fa08a', '#0f5a78'], y); g = mix(g, V(1, 1, 1), .8 * np.exp(-((x - .13) / .025) ** 2 - ((y - .62) / .10) ** 2)); c, e = g * .82, g * (.34 - .14 * y)[..., None]; L = (x >= .40) & (x < .69); g = R(STEM, y); c[L] = g[L]; e[L] = (g * (.05 + .30 * smooth(.6, 1., y))[..., None])[L]; L = x >= .69; xs = np.abs((x - .84) / .14); u_ = np.clip((x - .70) / .28, 0, 1); n_ = noise3(np.c_[np.cos(u_ * PI2).ravel() * 2, np.sin(u_ * PI2).ravel() * 2, y.ravel() * 5], 1.6, 3).reshape(S, S); g = R(['#1c0c30', '#3a1560', '#6a2790', '#a04ab4'], y / .66 * (.75 + .5 * n_)); e2 = g * .05; sp = np.zeros((S, S))
    for y0, k, r_ in ((.10, 3, .055), (.27, 5, .050), (.43, 8, .040), (.56, 11, .026)):  # spots of venom on the cap
        for i in range(k): du = np.abs((u_ - (i + .37 * k * y0 * 3 + .12 * np.sin(i * 9.1 + k)) / k + .5) % 1 - .5) * PI2 * np.sin(y0 / .66 * 1.45) * .42; sp = np.maximum(sp, smooth(r_, r_ * .6, np.hypot(du, y - y0) * (1 + .3 * np.sin(i * 5.3))))
    sp = sp * (y < .64); g = mix(g, hexc('#d6ff6a'), sp); e2 = mix(e2, hexc('#b4f43c') * .55, sp); gi = smooth(.67, .70, y); st = .5 + .5 * np.cos(u_ * PI2 * 26); gg = mix(hexc('#3f7a14') * .7, hexc('#e2ff90'), st); g = mix(g, gg, gi); e2 = mix(e2, gg * .50, gi); c[L] = g[L]; e[L] = e2[L]
    print('venom', sum(len(q) for q in SOL[1])); return dict(name='venom', color=Image.fromarray(_im(c)), emit=Image.fromarray(_im(e)), rough=.35, double=True, **_pack(SOL, one))
def hazex(one, S=512):
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); b_ = (y * 2) % 1; k = (y > .5) * 1.; wv = b_ + .13 * np.sin(x * 15 + 3 * k) + .06 * np.sin(x * 37 + 1); n1 = noise3(np.c_[x.ravel() * 9 + 5 * k.ravel(), wv.ravel() * 3.2, k.ravel() * 3], 1., 3).reshape(S, S); n2 = noise3(np.c_[x.ravel() * 5, wv.ravel() * 11, k.ravel() * 7 + 2], 1., 3).reshape(S, S); al = smooth(0, .42, b_) * smooth(1, .58, b_) * smooth(0, .06, x) * smooth(1., .45, x) * (.12 + .88 * smooth(.36, .68, .7 * n1 + .3 * n2)) * MISTA; c = ramp(MIST, np.clip(x * .95 + .25 * (n1 - .5), 0, 1).ravel()).reshape(S, S, 3)
    return dict(name='hazex', color=Image.fromarray(np.dstack([_im(c), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=Image.fromarray(_im(c * .30)), rough=.9, blend=True, double=True, **_pack(MIS, one))
_wx = kit.write_glb
def write_glbx(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wx(path, bones, parts + [venomx(one), hazex(one), glasspud(bn, bi, one, 512)], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('hazex', 'glasspud'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glbx; K.extra = list(getattr(K, 'extra', [])) + [lambda bn, bi, one, S: venomx(one), lambda bn, bi, one, S: hazex(one), glasspud]
def Rmx(p, y, r): cx, sx, cy, sy, cz, sz = np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def posed(bone, p):  # where a point of the rest pose is in the picture
    pr = {q[0]: q[1] for q in K.b.bones}; a_ = {q[0]: np.asarray(q[2], float) for q in K.b.bones}; ch = []; n = bone
    while n: ch.append(n); n = pr[n]
    R, o, pm = np.eye(3), None, None
    for m in ch[::-1]: o = a_[m] if o is None else o + R @ (a_[m] - a_[pm]); R = Rmx(*K.pose.get(m, [0, 0, 0])) @ R; pm = m
    return o + R @ (np.asarray(p, float) - a_[bone])
def toperch(p): return Rmx(*K.pose.get('root', [0, 0, 0])).T @ np.asarray(p, float)  # a place in the picture, for things on the ground
def sproutx(x, z_, L_, sg, face):  # a strange sprout that curls up where venom fell
    t = np.linspace(0, 1, 40); fi = PI2 / 4 + sg * PI2 * 1.35 * np.clip((t - .30) / .70, 0, 1) ** 1.5; dx = np.cumsum(np.c_[np.cos(fi), np.sin(fi)] * (L_ * 2.6 / 40 * (1 - .78 * t))[:, None], 0); ax = V(np.cos(face), 0, -np.sin(face)); C = V(x, -.004, z_) + ax * dx[:, :1] + V(0, 1, 0) * dx[:, 1:]; Rr = Rmx(*K.pose.get('root', [0, 0, 0])).T; C2 = C @ Rr.T; tubex(C2, L_ * np.interp(t, [0, .2, .9, 1], [.085, .062, .032, .044]), 'perch')
    for j, s2 in ((6, 1), (10, -1), (14, 1), (18, -1)): d_ = unit(ax * s2 + V(0, .5, 0)) @ Rr.T; q = C2[j]; tt = np.linspace(0, 1, 5); tubex(q + d_ * (tt * L_ * .20)[:, None], L_ * .034 * (1 - .96 * tt), 'perch', .42, .66, 5)
    for s2 in (1, -1): d_ = unit(ax * .8 * s2 + V(0, .55, 0) + np.cross(ax, V(0, 1, 0)) * .45 * s2) @ Rr.T; leafx(C2[4], d_, L_ * .72, L_ * .17, V(0, 1, .4), 'perch')
STEM, LEAF, X_LINE = ['#2a1850', '#4a2688', '#7d38d0', '#b8ff4a'], ['#2a1850', '#4a2688', '#7d38d0'], hexc('#c79bff'); MIST, MISTA = ['#f0ffa0', '#c4f86a', '#92e870', '#b49cf6', '#d0aaff'], 1.

m0 = TP[8] + V(.02, .02, .0); wispx([m0, m0 + V(.05, .06, .0), m0 + V(.02, .13, -.01), m0 + V(.06, .21, -.02)], [.010, .024, .028, .010], 'tail8', .4)
puddlex(V(.10, 0, .56), .046, 2.); dropx(b1 + BD * .052 - V(0, .030, .010), .0105, 'tail8', 1.6, n=7, m=8)
from wonder import wonder
wonder(K, power='tail8', trace='bubbles', reach=.22, colors=['#7b7199', '#8cec1c', '#eaffb0'])
K.save(res=.0048, tris=28000, head_tex=1.5)
