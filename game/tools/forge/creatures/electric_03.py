"""ELECTRIC 3. CERVOLT, the oak's own lightning.
One idea: a storm on legs. Two thunderclouds open on its shoulders, lightning runs out of them as the veins of its wings, and its giant pincers are the forked bolt that never quite touches the ground:
they bend into a circle and a cyan arc jumps the last gap. That circle is its ring, and its face looks straight through it.
Real animal: Lucanus cervus, the stag beetle of old oaks, that people once put on their roofs or feared there because it called lightning. It flies almost standing up, wing cases raised, legs dangling. True to life: antler jaws of the male with one big
inner tooth and a forked tip, helmet ridge behind the head, elbowed antennae with a comb at the end, orange patch on every thigh, golden velvet on the chest, golden brush tongue for tree sap, wing cases that swing up and forward in flight.
From its home: oak bark at the root of the pincers and fern shaped lightning scars burnt into them. Exaggerated: the pincers.
Fierce but fair: heavy brow ridge, head low, front legs up like somebody who asks for a duel and shakes hands afterwards.
Motif: the fork, big (pincers), medium (wing veins), small (scars). 60 black violet, 30 storm lilac and horn, 10 cyan, the only thing that glows."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from forge import _field, _prim; from numba import njit, prange
@njit(fastmath=True)
def _ray(A, o, d, far):
    t = far
    for i in range(240):
        q = far * i / 239.
        if _field(A, o[0] + d[0] * q, o[1] + d[1] * q, o[2] + d[2] * q) > 0: t = q; break
    p = o + d * t; e = .0015; n = np.array([_field(A, p[0] + e, p[1], p[2]) - _field(A, p[0] - e, p[1], p[2]), _field(A, p[0], p[1] + e, p[2]) - _field(A, p[0], p[1] - e, p[2]), _field(A, p[0], p[1], p[2] + e) - _field(A, p[0], p[1], p[2] - e)]); return p, n / (math.sqrt((n * n).sum()) + 1e-12)
@njit(parallel=True, fastmath=True)
def owner(A, P):  # which muscle a point of the skin belongs to, and how much further the next one is
    O = np.zeros((len(P), 3))
    for q in prange(len(P)):
        a, b_, k = 1e3, 1e3, 0
        for i in range(len(A)):
            if A[i, 21] < 0: continue
            e = _prim(A, i, abs(P[q, 0]), P[q, 1], P[q, 2])
            if e < a: b_ = a; a = e; k = i
            elif e < b_: b_ = e
        O[q, 0] = k; O[q, 1] = a; O[q, 2] = b_ - a
    return O
K = Beast('electric_03'); GLOW = '#6f66a8'; b = K.b; rnd = np.random.default_rng(8); K.lift = .30; UP = V(0, 1, 0)
K.pal('hair', ['#3a2418', '#6e4520', '#a5742c', '#c99a4c'], rough=.75); K.pal('claw', ['#1f1530', '#6b4420', '#e0b468'], rough=.35); K.pal('comb', ['#5a3a20', '#b98b3c', '#4fe6ff'], glow=(0, .55), rough=.5); K.pal('stalk', ['#241a38', '#4a3560', '#7a5a3a'], rough=.4)
K.pal('arc', ['#9ff2ff', '#e8feff', '#9ff2ff'], glow=1.); K.pal('wing', ['#3a2f62', '#6a5ca8', '#9b90d0'], glow=0., rough=.35); K.pal('tongue', ['#4a2a12', '#8f5a20', '#c98d38'], rough=.7)
GR = {}; mark = lambda n, i0: GR.setdefault(n, []).extend(range(i0, len(b.p)))
# ------------------------------------------------------------ body, already in its standing flight
i0 = len(b.p)
K.bug(head=((0, 1.205, .235), (.205, .118, .140), 8), thorax=((0, 1.045, .015), (.265, .205, .165), 24), abdomen=[((0, .835, -.115), (.245, .155, .150), 28), ((0, .640, -.210), (.238, .145, .146), 32), ((0, .455, -.305), (.200, .135, .126), 38), ((0, .300, -.385), (.135, .110, .096), 46)],
      legs=[], H=.50, neck=.10, k=.02)
for t_, y, z, rx, ry, rz in ((0, .755, -.150, .232, .150, .138), (1, .565, -.248, .212, .160, .130), (2, .385, -.345, .160, .140, .106)): b.ell(f'tail{t_}', V(0, y, z), V(rx, ry, rz), .010, rot(29 + 4 * t_))  # broad smooth belly, only shallow rings
mark('body', i0); H = K.H; h = K.h; c, e = K._c, K._e; K.nz = .30; K.nos = []
# shield of the thorax: a broad collar with a lobed edge like an oak leaf
i0 = len(b.p)
for a, l, r in ((90, .285, .050), (62, .290, .055), (34, .285, .055), (8, .272, .050), (-18, .255, .042)): a = np.radians(a); b.ell('chest', V(l * np.cos(a) * 1.02, 1.085 + l * .78 * np.sin(a) * .92, -.035 - .03 * np.sin(a)), V(.075, .075, .034), .030, rot(24))
b.ell('chest', V(0, 1.11, -.05), V(.24, .19, .12), .05, rot(24)); mark('shield', i0)
# golden velvet bib, one soft shape that ends in a few points
i0 = len(b.p); b.ell('chest', V(0, 1.020, .085), V(.165, .125, .118), .030, rot(-10))
for x, y0, y1, z0, z1, q in ((0, .955, .800, .165, .150, .044), (.052, .960, .825, .162, .142, .040), (.100, .975, .862, .145, .122, .036), (.140, 1.000, .905, .112, .092, .030), (.026, 1.020, .885, .190, .188, .036), (.080, 1.025, .910, .175, .166, .034), (.124, 1.050, .955, .146, .132, .030)):
    Q = catmull([V(x, y0, z0), V(x * 1.06, lerp(y0, y1, .55), lerp(z0, z1, .5) + .010), V(x * 1.02 - .008 * (x > 0), y1, z1)], 9)
    for i in range(8): t0, t1 = i / 8, (i + 1) / 8; b.cap('chest', Q[i], Q[i + 1], q * (1 - t0 ** 1.6) + .004, q * (1 - t1 ** 1.6) + .004, .012)
mark('bib', i0)
# ------------------------------------------------------------ head: a broad helmet with a ridge behind, cheeks, heavy brow, wedge muzzle
i0 = len(b.p)
c('head', (0, .275, -.115), (.21, .270, -.130), .050, .052, .05); c('head', (.21, .270, -.130), (.415, .150, -.155), .052, .040, .05); c('head', (.415, .150, -.155), (.500, .165, -.215), .038, .014, .03)
e('head', (0, .130, .120), (.200, .110, .170), .08); e('head', (.345, -.040, .030), (.110, .150, .170), .06); e('head', (0, -.045, .265), (.150, .100, .130), .06); e('head', (0, -.090, .335), (.120, .042, .085), .035); e('head', (0, -.128, .372), (.074, .026, .046), .022); c('head', (0, .02, .345), (0, .20, .04), .030, .045, .06)
EY, ER = V(.240, .036, .206), .0920; D0 = unit(V(.52, .02, .86)); U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0)
c('head', (.055, .055, .325), (.150, .118, .312), .026, .032, .085); c('head', (.150, .118, .312), (.275, .164, .238), .032, .032, .080); c('head', (.275, .164, .238), (.400, .155, .080), .032, .026, .080)
b.cut('head', h(*(EY + D0 * .065)), V(.098, .076, .062) * H, .020 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H)
def onball(x, y, k=1.): x, y = x / ER, y / ER; return EY + (U0 * x + V0 * y + D0 * np.sqrt(max(0., 1 - x * x - y * y))) * ER * k
def lid(pts, rad, k, sm):
    Q = catmull([onball(x, y, k) for x, y in pts], 11)
    for i in range(10): t = np.sin(np.pi * (i + .5) / 10) ** .5; c('head', Q[i], Q[i + 1], rad * (.60 + .40 * t), rad * (.60 + .40 * t), sm)
# U0 points outward: the upper lid drops towards the inner corner, that is the fierce look
lid([(-.083, -.010), (-.048, .018), (-.004, .042), (.044, .046), (.086, .018)], .0165, 1.03, .008); lid([(-.083, .014), (-.048, .043), (-.004, .066), (.044, .069), (.087, .040)], .0170, 1.02, .018)
lid([(-.083, -.016), (-.045, -.043), (.004, -.056), (.050, -.047), (.086, -.012)], .0130, 1.03, .008); lid([(-.076, -.042), (-.034, -.068), (.010, -.077), (.056, -.066), (.087, -.032)], .0140, 1.01, .014)
e('head', (.205, -.135, .220), (.105, .085, .100), .05)  # socket the pincer sits in
e('jaw', (0, -.175, .230), (.115, .045, .110), .03); e('jaw', (.070, -.165, .315), (.040, .034, .055), .02); mark('head', i0)
# ------------------------------------------------------------ the pincers: a ring of living horn
K.pair('pin', 'head', h(.215, -.130, .260)); i0 = len(b.p)
PP = [(.195, -.130, .220), (.330, -.155, .390), (.560, -.075, .535), (.765, .170, .610), (.850, .460, .650), (.800, .780, .665), (.630, 1.060, .660), (.400, 1.230, .640), (.205, 1.285, .620)]
PC = catmull([V(*p) for p in PP], 49); PR = np.interp(np.linspace(0, 1, 49), [0, .10, .25, .45, .62, .78, .90, 1], [.105, .118, .112, .092, .080, .062, .044, .010]); MIDP = V(0, .60, .62)
for i in range(48):
    m = unit(np.cross(PC[i + 1] - PC[i], MIDP - PC[i])); b.slab('pinR', h(*PC[i]), h(*PC[i + 1]), PR[i] * H, PR[i + 1] * H, m, .80, .008)
def tine(pts, rad, n=22, k=.016):
    Q = catmull([V(*p) for p in pts], n); R = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(rad)), rad)
    for i in range(n - 1): b.cap('pinR', h(*Q[i]), h(*Q[i + 1]), R[i] * H, R[i + 1] * H, k if i == 0 else .006)
tine([(.830, .400, .640), (.690, .470, .655), (.560, .590, .655), (.500, .720, .645)], [.074, .064, .042, .008]); tine([(.700, .980, .665), (.600, .930, .665), (.520, .945, .660)], [.050, .034, .008])
tine([(.520, 1.150, .650), (.455, 1.275, .640), (.410, 1.385, .620), (.395, 1.480, .595)], [.056, .046, .030, .007]); mark('pin', i0)
# ------------------------------------------------------------ legs: spurs, beaded feet, two hooks
LEG = [[V(.120, 1.000, .110), V(.385, 1.085, .270), V(.510, .850, .500)], [V(.165, .890, .035), V(.495, .965, .110), V(.700, .640, .230)], [V(.140, .765, -.060), V(.440, .765, -.060), V(.600, .385, -.130)]]; TIP = [V(.462, .775, .640), V(.735, .465, .345), V(.605, .180, -.100)]; i0 = len(b.p)
for i in range(3):
    A_, B_, C_ = LEG[i]; T_ = TIP[i]; par = 'chest'; f = 1 - .06 * i
    for q, p in zip('abc', (A_, B_, C_)): K.pair(f'l{i}{q}', par, p); par = f'l{i}{q}'
    d = unit(B_ - A_); l = np.linalg.norm(B_ - A_); b.ell('chest', A_, V(.075, .075, .070), .035); b.cap(f'l{i}aR', A_, B_, .034 * f, .026 * f, .012); b.ell(f'l{i}aR', lerp(A_, B_, .52), V(.043, l * .46, .056) * f, .012, align(d)); b.ell(f'l{i}bR', B_, V(.034, .034, .034) * f, .006)
    d = unit(C_ - B_); b.cap(f'l{i}bR', lerp(B_, C_, .04), C_, .0190 * f, .0300 * f, .008); b.ell(f'l{i}bR', lerp(B_, C_, .90), V(.028, .060, .036) * f, .010, align(d))
    d = T_ - C_
    for j in range(5): t = .13 + .185 * j; b.cap(f'l{i}cR', C_ + d * (t - .075), C_ + d * (t + .075), .0105, .0170 - .0012 * j, .003)
mark('legs', i0)
# ------------------------------------------------------------ the thunderclouds: raised wing cases, flat base below, billows on top
K.pair('ec', 'chest', (.150, 1.170, -.120)); E0, Ed = V(.135, 1.150, -.125), unit(V(.80, .60, -.16)); En = unit(V(-.02, .06, 1.)); En = unit(En - Ed * (En @ Ed)); Eq = np.cross(En, Ed); Eq = Eq * np.sign(Eq[1]); EL = .80; i0 = len(b.p)
ec = lambda t, w, n=0.: E0 + Ed * (t * EL) + Eq * w + En * n
EF = np.stack([Ed, Eq, En], 1); cl_ = lambda t, w, n, r, k, s_=(1., 1., 1.): b.ell('ecR', ec(t, w, n), V(*s_) * r, k, EF)
cl_(.02, .02, -.01, .10, .03, (1., .62, .45)); cl_(.24, .070, -.005, .150, .03, (1.05, .72, .42)); cl_(.52, .090, -.005, .185, .03, (1.05, .72, .38)); cl_(.80, .080, -.005, .150, .03, (1.05, .70, .40)); cl_(1.00, .055, -.005, .095, .03, (1.1, .60, .45))
for t, w, n, r in ((.20, .125, .040, .098), (.46, .175, .050, .138), (.72, .165, .045, .118), (.93, .110, .035, .088)): cl_(t, w, n, r, .020)  # the big domes
for t, w, n, r in ((.09, .075, .040, .062), (.33, .085, .085, .080), (.60, .080, .080, .088), (.83, .070, .070, .070), (1.05, .070, .030, .058), (.32, .225, .030, .070), (.60, .275, .030, .078), (.40, .290, .015, .062), (.83, .215, .025, .068), (.985, .175, .015, .048), (.74, .255, .005, .060), (.16, .180, .012, .056)): cl_(t, w, n, r, .018)
for t, w, n, r in ((.52, .318, .020, .052), (.68, .310, .010, .046), (.245, .235, .015, .050), (.46, .045, .085, .056), (.70, .045, .075, .054), (.545, .185, .150, .066), (.365, .165, .125, .058), (.80, .165, .115, .054)): cl_(t, w, n, r, .020)
for t in np.linspace(.20, .93, 13): b.ell('ecR', ec(t, -.012 + .030 * np.sin(np.pi * min(t, 1.)), .012), V(.070, .030, .062 * (.55 + .45 * np.sin(np.pi * min(t, 1.)))), .022, EF)  # flat base, like every real storm cloud
mark('cloud', i0)
K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.066 * H))
def eyeballs(iris, one, S=384):
    """Round eyes behind sculpted lids: cyan, dark pupil, and the six sided cells of an insect eye shining through."""
    from PIL import Image; VV, NN, UU, FF, cols, ems, n = [], [], [], [], [], [], 0; na, nr, TM = 48, 14, np.radians(80)
    for k, m in enumerate((1, -1)):
        g = unit(V(.30 * m, -.05, .94)); u = unit(np.cross(UP, g)); v = np.cross(g, u); th = np.linspace(0, 1, nr) ** .9 * TM; P, T_ = [], []
        for t in th:
            for a in np.arange(na) / na * 2 * np.pi: P.append(g * np.cos(t) + (u * np.cos(a) + v * np.sin(a)) * np.sin(t)); T_.append((.5 + .49 * t / TM * np.cos(a), .5 - .49 * t / TM * np.sin(a)))
        P = np.array(P); o = h(*(EY * V(m, 1, 1))); f = np.array([t for i in range(nr - 1) for j in range(na) for t in ([i * na + j, (i + 1) * na + j, i * na + (j + 1) % na], [i * na + (j + 1) % na, (i + 1) * na + j, (i + 1) * na + (j + 1) % na])])
        w = f[na * 4]; f = f if np.cross(P[w[1]] - P[w[0]], P[w[2]] - P[w[0]]) @ P[w[0]] > 0 else f[:, ::-1]; VV.append(o + P * (ER * H + .0022)); NN.append(P); UU.append(np.array(T_) * V(1, .5) + V(0, .5 * k)); FF.append(f + n); n += len(P)
        y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) / .49, (.5 - y) / .49; ro = np.hypot(x, y) * 80.
        hx = np.stack([x * 15, y * 15], 2); s3 = np.array([1., 3 ** .5]); d1 = np.hypot(*((((hx / s3) % 1) - .5) * s3).transpose(2, 0, 1)); d2 = np.hypot(*((((hx / s3 + .5) % 1) - .5) * s3).transpose(2, 0, 1)); cell = smooth(.52, .28, np.minimum(d1, d2))
        RI, PU = 40., 17.; ir = smooth(RI + 1.2, RI - 1.2, ro); pu = smooth(PU + 1.2, PU - 1.2, ro); u_ = np.clip((ro - PU) / (RI - PU), 0, 1); I = mix(hexc('#b8fbff'), hexc('#1590c8'), smooth(.05, .9, u_)) * (.55 + .60 * cell)[..., None]; I = I * (1 - .75 * smooth(.74, 1., u_))[..., None]; up = smooth(.0, .42, y)
        c_ = mix(np.broadcast_to(hexc('#1a1030'), I.shape) * (.8 + .5 * cell)[..., None], I, ir); c_ = mix(c_, np.broadcast_to(hexc('#05040c'), c_.shape), pu); em = I * ((ir * (1 - pu)) * (.62 - .40 * up))[..., None]; c_ = c_ * (1 - .55 * up)[..., None]
        sp = smooth(1.15, .80, np.hypot((x + .15) / .080, (y - .10) / .070)) + .30 * smooth(1.2, .5, np.hypot((x - .16) / .06, (y + .17) / .04)); c_ = mix(c_, np.ones_like(c_), sp); em = mix(em, np.ones_like(em) * .8, sp); cols.append(c_); ems.append(em)
    im = lambda q: Image.fromarray((srgb(np.concatenate(q)).clip(0, 1) * 255 + .5).astype(np.uint8)); return dict(name='eye', v=np.vstack(VV), n=np.vstack(NN), uv=np.vstack(UU), f=np.vstack(FF), w=one(n, 'head'), color=im(cols).convert('RGBA'), emit=im(ems), rough=.16)
K._eyes = eyeballs; NP0 = len(b.p); K.freeze(); K.hit = lambda o, d, far=.7: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far))
# ------------------------------------------------------------ hard parts: arc, tongue, feelers, spurs, hooks
def bolt(P0, P1, n, amp, bow=V(0, 0, 0), seed=1):
    g = np.random.default_rng(seed); t = np.linspace(0, 1, n); return [lerp(P0, P1, q) + bow * np.sin(np.pi * q) + (g.uniform(-1, 1, 3) * V(.35, 1, .5) * amp if 0 < i < n - 1 else 0) for i, q in enumerate(t)]
def crackle(P, r, bone, pal='arc'): K.hard2([lerp(P[i], P[i + 1], q) for i in range(len(P) - 1) for q in np.linspace(0, 1, 5, endpoint=False)] + [P[-1]], [r, r * .8, r * .1], pal, bone, False, n=22, seg=6)
TI = h(*PC[-1]); TL = TI * V(-1, 1, 1); AR = bolt(TI, TL, 11, .021, V(0, .050, 0), 12)
jag = lambda P, m=6: [lerp(P[i], P[i + 1], q) for i in range(len(P) - 1) for q in np.linspace(0, 1, m, endpoint=False)] + [P[-1]]
K.hard2(jag(AR), [.0070, .0115, .0115, .0070], 'arc', 'head', False, n=90, seg=8)
crackle(bolt(AR[3], AR[3] + V(.030, .120, .01), 7, .010, seed=2), .0065, 'head')
for j in range(9):
    x = .008 + .0065 * j; g = rnd.uniform(-1, 1); l = .092 - .0050 * j + .010 * g; K.hard2([h(x * .8, -.150, .335), h(x * 1.1, -.190, .385 + .006 * g), h(x * 1.45, -.190 - l * .55, .398 + .008 * g), h(x * 1.7 + .004 * g, -.190 - l, .372)], np.array([.010, .011, .008, .0008]) * H, 'tongue', 'jaw', n=11, seg=6)
for q0_, q1_, r_ in (((.090, -.165, .320), (.135, -.200, .385), .0135), ((.135, -.200, .385), (.150, -.262, .405), .0125), ((.150, -.262, .405), (.138, -.318, .398), .0110)): K.hard2([h(*q0_), h(*lerp(V(*q0_), V(*q1_), .5)), h(*q1_)], np.array([.62, .9, 1.1]) * r_ * H * 1.1, 'stalk', 'jaw', n=7, seg=8)
K.hard2([h(.350, .030, .160), h(.560, .110, .080), h(.780, .200, .090), h(.960, .270, .160)], np.array([.020, .016, .017, .022]) * H, 'stalk', 'head', n=20, seg=8); q_ = [V(.960, .270, .160), V(1.010, .325, .215), V(1.060, .372, .270), V(1.110, .412, .325), V(1.155, .445, .380)]
for i in range(4): K.hard2([h(*q_[i]), h(*lerp(q_[i], q_[i + 1], .5)), h(*q_[i + 1])], np.array([.013, .016, .020]) * H, 'stalk', 'head', n=6, seg=8)
for i, q in enumerate(q_[1:]): K.hard2([h(*q), h(*(q + V(.020, -.060, .030))), h(*(q + V(.036, -.128 - .010 * i, .062)))], np.array([.014, .024, .012]) * H, 'comb', 'head', n=10, seg=8)
for i in range(3):
    A_, B_, C_ = LEG[i]; T_ = TIP[i]; d = unit(C_ - B_); o_ = unit(np.cross(d, V(1, 0, 0) if i else V(0, 0, 1))); o_ = o_ * np.sign(o_[2] if i < 2 else -o_[2])
    for t, l, g in ((.36, .034, 1), (.52, .044, 1), (.68, .054, 1), (.83, .064, 1), (.97, .078, 1), (.97, .062, -1)): p = lerp(B_, C_, t); w = unit(o_ * g + V(.35, 0, 0)); K.hard2([p + w * .010, p + w * l * .55 + d * l * .35, p + w * l * .85 + d * l * .85], [.0100, .0070, .0006], 'claw', f'l{i}bR', n=10, seg=8)
    d = unit(T_ - C_); s_ = unit(np.cross(d, V(0, .2, 1) if i else V(0, 1, 0))); f_ = unit(np.cross(s_, d)); f_ = f_ * (np.sign(f_[2]) if i else -np.sign(f_[1]))
    for g in (1, -1): K.hard2([T_ - d * .012, T_ + d * .022 + s_ * g * .018, T_ + d * .046 + s_ * g * .026 + f_ * .010, T_ + d * .052 + s_ * g * .022 + f_ * .036], [.0095, .0085, .0060, .0006], 'claw', f'l{i}cR', n=13, seg=8)
# ------------------------------------------------------------ hind wings: smoke with lightning for veins
K.pair('wa', 'chest', (.120, 1.080, -.160)); W0 = V(.115, 1.085, -.170); LEAD = catmull([W0, V(.46, 1.215, -.255), V(.82, 1.255, -.335), V(1.10, 1.175, -.400)], 14); TRL = catmull([W0 + V(.02, -.05, 0), V(.300, .800, -.205), V(.520, .570, -.265), V(.780, .560, -.335), V(1.000, .720, -.385), V(1.130, .960, -.412), V(1.10, 1.175, -.400)], 14)
WC = [[LEAD[i] if i < 14 else 0, lerp(LEAD[i], TRL[i], .5) + V(0, 0, .035 * np.sin(np.pi * i / 13)), TRL[i]] for i in range(14)]; K.sheet(WC, ['waR'] * 14, 0., .0, K.R('wing'), 20, 4, (0, 0, -1), 1.)
def crosses(P, out, own):
    a, b_ = P[:-1], P[1:]; cr = lambda u, v: u[..., 0] * v[..., 1] - u[..., 1] * v[..., 0]
    for Q, _ in out:
        c_, d = Q[:-1], Q[1:]; r = (b_ - a)[:, None]; q = (d - c_)[None]; w = c_[None] - a[:, None]; k = cr(r, q) + 1e-12; t, u = cr(w, q) / k, cr(w, r) / k; hit = (t > (.02 if Q is own else -.02)) & (t < 1.02) & (u > -.02) & (u < 1.02)
        if Q is own: hit[0] &= t[0] > .10
        if hit.any() or (Q is not own and np.linalg.norm(P[1:, None] - Q[None], axis=2).min() < GAP_[0]): return True
    return False
GAP_ = [.040]
def fork(P0, d, l, r, dep, g, out, own=None, tries=14):
    """A bolt that splits like a branch, the pattern of the wing veins. Twigs leave one at a time, always forward."""
    for _ in range(tries):
        P = [np.asarray(P0, float)]; k = g.choice([-1, 1])
        for i in range(7): a = k * g.uniform(.18, .52); k = -k; q = np.array([d[0] * np.cos(a) - d[1] * np.sin(a), d[0] * np.sin(a) + d[1] * np.cos(a)]); P.append(P[-1] + q * l / 7 * g.uniform(.8, 1.2))
        P = np.array(P)
        if not crosses(P, out, own): break
        l *= .90
    else: return
    out.append((P, np.linspace(r, r * .35, len(P))))
    if dep:
        for n, i in enumerate((2, 4, 5)): a = g.uniform(.55, .85) * (1 if (n + dep) % 2 else -1); fork(P[i], [d[0] * np.cos(a) - d[1] * np.sin(a), d[0] * np.sin(a) + d[1] * np.cos(a)], l * g.uniform(.42, .58), r * .60, dep - 1, g, out, P)
VE = [(LEAD[:, :2], np.linspace(.014, .005, 14))]; g_ = np.random.default_rng(21)
for o, d, l, r in (((.035, -.020), (.95, .02), .92, .0110), ((.032, -.045), (.88, -.42), .86, .0100), ((.026, -.075), (.62, -.76), .56, .0080)): fork(W0[:2] + V(*o), unit(V(*d)), l, r, 2, g_, VE)
VP = np.vstack([np.c_[np.interp(np.linspace(0, len(P) - 1, 260), np.arange(len(P)), P[:, 0]), np.interp(np.linspace(0, len(P) - 1, 260), np.arange(len(P)), P[:, 1])] for P, _ in VE]); VR = np.concatenate([np.interp(np.linspace(0, len(P) - 1, 260), np.arange(len(P)), r) for P, r in VE]); VT = cKDTree(VP)
def wingpaint(P, u, t, c_, e_):
    q = np.c_[np.abs(P[:, 0]), P[:, 1]]; d, j = VT.query(q, workers=-1); r = VR[j]; v = smooth(1.15, .70, d / r); hal = np.exp(-np.clip(d - r, 0, None) / .020); n = noise3(np.c_[q * 5, P[:, 2] * 0], 1., 4); c_ = mix(hexc('#2a2150'), hexc('#7d70bd'), np.clip(.15 + .9 * (n - .25) + .35 * t, 0, 1)); ed = smooth(.90, .99, t); c_ = mix(c_, hexc('#b9aee6'), ed * .6)
    far = smooth(1.15, .15, np.linalg.norm(q - W0[:2], axis=1)); c_ = mix(c_, hexc('#3aa8d8'), hal * .35); c_ = mix(c_, hexc('#bff6ff'), v); return c_, hexc('#4fe6ff') * (v * (.30 + .65 * far) + hal * .10 * far)[:, None]
K.sheetfn = {'wing': wingpaint}
# ------------------------------------------------------------ the paint
BASE = b.arrays()[:NP0]; LAB = np.zeros(NP0, int)
for i, n in enumerate(('body', 'shield', 'head', 'pin', 'legs', 'cloud', 'bib')): LAB[GR[n]] = i
BN_ = BASE[:, 1].astype(int); LB = np.array([q[0].startswith('l') and q[0][1:2].isdigit() for q in b.bones]); LAB[(LAB == 0) & LB[BN_]] = 4; BIB = BASE[GR['bib']]; PM = catmull([h(*p) for p in PP], 4000); PTr = cKDTree(PM); PTan = unit3(np.gradient(PM, axis=0))
SC = []; GAP_[0] = .010; g_ = np.random.default_rng(3)  # fern shaped burns, drawn on the unrolled pincer: length along it, way round it
for y, a in ((.10, .3), (.24, -.9), (.40, 1.4), (.55, .2)): fork(np.array([y, a * .05]), [1., g_.uniform(-.2, .2)], .24, .0042, 2, g_, SC)
SP = np.vstack([np.c_[np.interp(np.linspace(0, len(P) - 1, 200), np.arange(len(P)), P[:, 0]), np.interp(np.linspace(0, len(P) - 1, 200), np.arange(len(P)), P[:, 1])] for P, _ in SC]); SR = np.concatenate([np.interp(np.linspace(0, len(P) - 1, 200), np.arange(len(P)), r) for P, r in SC]); ST = cKDTree(SP)
VIO, INK, LIL, CY = hexc('#3a2a5c'), hexc('#150e24'), hexc('#8f78cc'), hexc('#4fe6ff'); skin0 = K._skin
def skin(P, N):
    c0, hm0, ro0, em0 = skin0(P, N); A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); q[:, 0] = np.abs(q[:, 0]); on = np.zeros(len(P)); O = owner(BASE, P); lb = LAB[O[:, 0].astype(int)]; n1, n2, n3 = noise3(P, 6., 4) - .5, noise3(P, 26., 3) - .5, noise3(P, 90., 2) - .5; up = np.clip(N[:, 1] * .5 + .5, 0, 1)
    # shell: black violet with a lilac bloom on what faces the sky, fine points like the real animal
    c_ = mix(INK, VIO, np.clip(.12 + .85 * up + .9 * n1, 0, 1)); c_ = mix(c_, LIL, smooth(.66, 1.05, up + .5 * n1) * .40); c_ = c_ * (1 + .30 * n2)[:, None]; hm = .0006 * n3; ro = np.full(len(P), .34) + .10 * n2; em = np.zeros((len(P), 3))
    wg = noise3(np.c_[P[:, 0] * 34, P[:, 1] * 4.5, P[:, 2] * 34], 1., 3) - .5; ks = (lb == 0) | (lb == 2) | (lb == 1); c_ = c_ * (1 + ks * .55 * wg)[:, None]; hm = hm + ks * .0012 * wg; c_ = mix(c_, hexc('#6b3f6e'), np.clip(ks * smooth(.05, .30, wg) * .35, 0, 1))
    # belly rings
    z = lb == 0; seam = smooth(.020, .003, O[:, 2]) * z * (P[:, 1] < .86); c_ = c_ * (1 - .60 * seam)[:, None]; hm = hm - .004 * seam
    ve = smooth(.026, .004, owner(BIB, P)[:, 1] + .030 * n2) * (lb != 3) * (lb != 2) * smooth(.0, .02, P[:, 2]); fh, fr2, fs2 = fur(K, P, N, lambda p: np.full(len(p), .040), lambda p, n_: unit3(np.c_[p[:, 0] * .8, np.full(len(p), -1.), np.full(len(p), .05)]), None, .040, 5, 2.6); fr_ = fr2 - .5; c_ = mix(c_, mix(hexc('#54331a'), hexc('#a8742e'), smooth(.80, 1.10, P[:, 1] + .10 * fr_)) * ((1 + .9 * fr_) * (1 - .50 * fs2))[:, None], ve); hm = lerp(hm, fh, ve); ro = lerp(ro, .75, ve)
    fg = smooth(.016, .004, O[:, 2]) * (lb == 0) * (P[:, 1] < .86) * smooth(-.2, .3, N[:, 2]); c_ = mix(c_, hexc('#7a5122') * (1 + 1.6 * fr_)[:, None], fg * .50); hm = hm + fg * .002 * fr_
    # shield: oak bark along the edge
    z = lb == 1; an = np.arctan2(A_[:, 1] - 1.08, A_[:, 0]); rd = np.hypot(A_[:, 0], (A_[:, 1] - 1.08) / .78); bark = np.abs(noise3(np.c_[an * 9, rd * 9, P[:, 2] * 6], 1., 3) - .5) * 2; k = z * smooth(.215, .275, rd); c_ = mix(c_, mix(hexc('#33231c'), hexc('#8a6638'), smooth(.05, .5, bark)), k * .85); hm = hm + k * .006 * smooth(0, .4, bark)
    # helmet: grain that runs from the muzzle to the ridge, warm edge on the ridge
    z = lb == 2; gr = noise3(np.c_[q[:, 0] * 26, q[:, 1] * 5, q[:, 2] * 5], 1., 3) - .5; c_ = c_ * (1 + z * .35 * gr)[:, None]; hm = hm + z * .0016 * gr; rg = z * smooth(-.075, -.125, q[:, 2]) * smooth(.10, .20, q[:, 1]) * smooth(.0, .5, N[:, 1] + .4); c_ = mix(c_, hexc('#a87a3c'), rg * .70); mz = z * smooth(.02, -.10, q[:, 1]) * smooth(.24, .34, q[:, 2]) * smooth(.20, .12, q[:, 0]); c_ = mix(c_, hexc('#7a5430'), mz * .55)
    ey = z * np.exp(-(np.linalg.norm(q - (EY + D0 * ER), axis=1) / .115) ** 4); c_ = c_ * (1 - .45 * ey)[:, None]
    # pincers: bark at the root, polished horn to the tip, burnt ferns
    z = lb == 3; d, j = PTr.query(A_, workers=-1); s = j / 3999.; T = PTan[j]; v = A_ - PM[j]; X = unit3(np.cross(T, V(0, .2, 1.))); Y = np.cross(T, X); a = np.arctan2((v * Y).sum(1), (v * X).sum(1)); s2 = s + .55 * np.clip(d - .055, 0, .2); fib = noise3(np.c_[np.cos(a) * 5, np.sin(a) * 5, s * 9], 1., 4) - .5; ba = np.abs(noise3(np.c_[np.cos(a) * 3.6, np.sin(a) * 3.6, s * 12 + 5], 1., 3) - .5) * 2
    hn = ramp(['#2a1a1c', '#5a3820', '#9a6a2c', '#c99a48', '#f2d894'], np.clip(s2 * 1.02 + .10 * fib, 0, 1)) * (1 + .75 * fib)[:, None]; k = smooth(.34, .06, s + .25 * n1); hn = mix(hn, mix(hexc('#241a1a'), hexc('#7d6040'), smooth(.04, .55, ba)), k); h_ = .0060 * k * smooth(0, .35, ba) + .0022 * fib * (1 - .6 * s)
    ds, js = ST.query(np.c_[s, a * .05], workers=-1); sc = smooth(1.35, .65, ds / SR[js]) * smooth(.050, .0, np.clip(d - .055, 0, 1)); hn = mix(hn, hexc('#2a1210'), sc * .85); h_ = h_ - .0022 * sc; hn = hn * (.78 + .44 * up)[:, None]
    c_ = np.where(z[:, None], hn, c_); hm = np.where(z, h_, hm); ro = np.where(z, .50 - .16 * s, ro)
    # legs: the orange window on the thigh
    z = lb == 4; L0 = np.full(len(P), 9.)
    for i in range(3): A0, B0 = V(*LEG[i][0]), V(*LEG[i][1]); t = ((A_ - A0) @ (B0 - A0)) / ((B0 - A0) @ (B0 - A0)); w = np.linalg.norm(A_ - A0 - np.clip(t, 0, 1)[:, None] * (B0 - A0), axis=1); L0 = np.where(w < .075, np.minimum(L0, np.abs(t - .58) / .26), L0)
    pa = z * smooth(1.05, .75, L0 + .5 * n1) * smooth(-.05, .55, N[:, 2] + .3 * n1); c_ = mix(c_, hexc('#8a4c20') * (1 + .8 * n2)[:, None], pa * .80); c_ = c_ * (1 + z * .25 * n1)[:, None]
    # thundercloud: dark flat base, light billows, lightning inside
    z = lb == 5; r = A_ - E0; w = r @ Eq; t = (r @ Ed) / EL; nn = N * V(1, 1, 1); nn = np.c_[np.where(P[:, 0] < 0, -N[:, 0], N[:, 0]), N[:, 1:]]; li = np.clip(.36 * (nn @ unit(Eq * .85 + En * .5)) + .10 + 1.75 * w + .50 * (noise3(P, 11., 4) - .5), 0, 1); cl = ramp(['#1d1433', '#38275f', '#6a4bb0', '#a08ad6', '#d6cbf4'], li); cr = np.exp(-O[:, 2] / .007) * .8 * (nn @ En > -.2); cl = cl * (1 - .50 * cr)[:, None]
    h_ = .0050 * (noise3(P, 17., 4) - .5) + .0016 * n3; fl = np.exp(-(((t - .50) / .26) ** 2 + ((w - .060) / .070) ** 2)) * (nn @ En > -.1); fl = fl * smooth(.05, .55, nn @ En) * smooth(-.75, -.1, nn @ Eq); fk = fl * (.26 + 1.1 * np.exp(-O[:, 2] / .016)) * smooth(.30, .62, noise3(P, 7., 3)); cl = mix(cl, hexc('#7fdcf2'), np.clip(fk * .75, 0, 1)); inn = smooth(.0, -.35, nn @ En); cl = mix(cl, hexc('#2a1d48') * (1 + .8 * n1)[:, None], inn * .8)
    c_ = np.where(z[:, None], cl, c_); hm = np.where(z, h_, hm); ro = np.where(z, .72, ro); em = em + CY * (z * np.clip(fk, 0, 1.2) * .55)[:, None]
    f = on[:, None]; return c_ * (1 - f) + c0 * f, hm * (1 - on) + hm0 * on, np.clip(ro * (1 - on) + ro0 * on, .22, .9), em
K._skin = skin
K.coat('#3a2a5c', '#241a3a', '#4a2c18', 'shell', .05, relief=.4, rough=.45, nose=None, mouthc='#1a0f18')
# ------------------------------------------------------------ pose: a small sway, head low, one fist a little higher
K.pose = dict(root=[0, 0, 0], chest=[-.05, .10, .05], head=[.10, .06, -.03], jaw=[.05, 0, 0], tail0=[.06, -.04, 0], tail1=[.06, -.05, 0], tail2=[.10, -.05, 0], tail3=[.12, 0, 0], l0aR=[-.10, .10, .10], l0aL=[.12, .05, .02], l1aR=[0, .06, .05], l1aL=[.05, -.04, .06], l2aR=[.10, 0, 0], l2aL=[-.10, 0, .05], ecR=[0, 0, .03], ecL=[0, 0, .02], waR=[0, .06, .02], waL=[0, .02, -.04])
K.save(tris=92000)
