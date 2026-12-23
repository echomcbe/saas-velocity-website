"""ELECTRIC 3. CERVOLT, the oak's own lightning.
Power: The Gap. Between his open horns hangs a ball of lightning, fed by every tine. It grows fat and white and then leaps forward.
One idea: an old oak was struck ninety-one times. The lightning never left. It took root, it learned to grow, and one night it got up on six roots and walked off as a beetle.
Impossible body: there is no shell, there is bark. Legs are roots, the belly is one polished acorn, the wing cases are the two halves of the split trunk, open like a coat.
Something that cannot be: the wings are lightning that grew like a tree, bolt, branch, twig, and it carries leaves: ninety for the strokes the oak remembers, and one more that has let go and floats beside him.
Light from inside: in the middle of his chest is the hollow where the grub slept. The lightning lives there, it shines out of the knothole and through the seams of the bark.
Invented outline: a crown of branches that closes into a ring, and a canopy of light behind it. The two horns never touch, a cyan arc jumps the gap: that is his ring.
Real animal behind it: Lucanus cervus, the stag beetle of old oaks, which people believed called the lightning. It flies almost upright with its cases open.
Fierce but fair: heavy brow, front legs up like somebody who asks for a duel and shakes hands afterwards.
Motif: the fork, big (crown), medium (wings, roots), small (cracks). 60 violet bark, 30 oak gold, 10 cyan, the only thing that glows."""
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
K.pal('arc', ['#9ff2ff', '#e8feff', '#9ff2ff'], glow=1.); K.pal('bolt', ['#ffffff']); K.pal('oak', ['#ffffff']); K.pal('root', ['#2a1d40', '#4a3350', '#8a6238', '#d8a95c'], rough=.6)
GR = {}; mark = lambda n, i0: GR.setdefault(n, []).extend(range(i0, len(b.p)))
# ------------------------------------------------------------ body, already in its standing flight
i0 = len(b.p)
K.bug(head=((0, 1.205, .235), (.205, .118, .140), 8), thorax=((0, 1.045, .015), (.265, .205, .165), 24), abdomen=[((0, .800, -.120), (.235, .130, .215), 28), ((0, .660, -.190), (.220, .160, .200), 28), ((0, .500, -.270), (.195, .160, .180), 28), ((0, .370, -.335), (.130, .130, .125), 28)],
      legs=[], H=.50, neck=.10, k=.02)
b.ell('tail1', V(0, .585, -.228), V(.222, .285, .205), .06, rot(28)); b.cap('tail3', V(0, .330, -.360), V(0, .195, -.428), .040, .006, .035)  # one smooth nut with a point
mark('body', i0); i0 = len(b.p); b.ell('tail0', V(0, .815, -.112), V(.272, .118, .248), .02, rot(28)); b.ell('tail0', V(0, .770, -.136), V(.268, .060, .244), .03, rot(28)); mark('cup', i0); i0 = len(b.p); R28 = rot(28)  # the nut wears plates of bark. The light inside shows in the gaps
for al, n_, st_, hw_, hh_ in ((30, 6, 0., .062, .100), (58, 9, .5, .066, .112), (84, 9, 0., .077, .112), (108, 9, .5, .078, .100)):
    for k_ in range(n_):
        f_ = np.radians(-90 + 360. / n_ * (k_ + st_)); a_ = np.radians(al)
        if np.cos(f_) < -.02: continue
        l_ = V(np.sin(a_) * np.cos(f_), -np.cos(a_), np.sin(a_) * np.sin(f_)); p_ = V(0, .585, -.228) + R28 @ (l_ * V(.222, .285, .205)); nn_ = unit(R28 @ (l_ / V(.222, .285, .205))); dn_ = unit(R28 @ V(0, -1, 0) - nn_ * (nn_ @ (R28 @ V(0, -1, 0)))); nt_ = unit(nn_ + dn_ * -.20); dt_ = unit(dn_ - nt_ * (dn_ @ nt_)); b.ell('tail1', p_ + nn_ * .008, V(hw_ * (1 + .10 * np.sin(k_ * 2.7 + al)), hh_ * (1 + .10 * np.sin(k_ * 4.1 + al)), .024), .003, np.stack([np.cross(dt_, nt_), dt_, nt_], 1))
mark('plate', i0); H = K.H; h = K.h; c, e = K._c, K._e; K.nz = .30; K.nos = []
# shield of the thorax: a broad collar with a lobed edge like an oak leaf
i0 = len(b.p)
for a, l, r in ((90, .275, .070), (54, .290, .074), (20, .290, .070), (-12, .268, .060)): a = np.radians(a); d = V(np.cos(a), .80 * np.sin(a), 0); q = V(0, 1.085, -.045) + d * l; b.ell('chest', q, V(.105, .060 if a else .075, .030), .008, rot(24) @ align(unit(V(-d[1], d[0], 0) * 1.)).T[[1, 0, 2]].T if False else rot(24, 0, np.degrees(np.arctan2(d[1], d[0])) + 90))
b.ell('chest', V(0, 1.11, -.05), V(.24, .19, .12), .05, rot(24)); mark('shield', i0)
# the hollow in the chest: a knothole with a thick old lip, and nobody asleep in it any more
i0 = len(b.p); HO, HN = V(0, .975, .150), unit(V(0, -.30, 1.)); HU = unit(UP - HN * HN[1]); b.ell('chest', HO - HN * .05, V(.150, .150, .075), .05, np.stack([V(1, 0, 0), HU, HN], 1)); hq = [HO + V(1, 0, 0) * .082 * np.sin(a) * (1 + .10 * np.sin(3 * a)) + HU * .108 * np.cos(a) + HN * (.030 + .008 * np.cos(2 * a)) for a in np.linspace(0, np.pi, 13)]
for i in range(12): b.cap('chest', hq[i], hq[i + 1], .030 + .006 * np.sin(i * 1.7), .030 + .006 * np.sin(i * 1.7 + 1.7), .014)
b.cut('chest', HO + HN * .035, V(.062, .086, .085), .016, np.stack([V(1, 0, 0), HU, HN], 1)); mark('bib', i0)
# ------------------------------------------------------------ head: a broad helmet with a ridge behind, cheeks, heavy brow, wedge muzzle
i0 = len(b.p)
c('head', (0, .275, -.115), (.21, .270, -.130), .050, .052, .05); c('head', (.21, .270, -.130), (.415, .150, -.155), .052, .040, .05); c('head', (.415, .150, -.155), (.500, .165, -.215), .038, .014, .03)
e('head', (0, .130, .120), (.200, .110, .170), .08); e('head', (.345, -.040, .030), (.110, .150, .170), .06); e('head', (0, -.045, .265), (.150, .100, .130), .06); e('head', (0, -.090, .335), (.120, .042, .085), .035); c('head', (0, .02, .345), (0, .20, .04), .030, .045, .06)
EY, ER = V(.236, .050, .200), .1060; LK = ER / .092; D0 = unit(V(.52, .02, .86)); U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0)
c('head', (.055, .055, .325), (.150, .118, .312), .026, .032, .085); c('head', (.150, .122, .312), (.275, .184, .238), .032, .032, .080); c('head', (.275, .184, .238), (.400, .175, .080), .032, .026, .080)
b.cut('head', h(*(EY + D0 * .065)), V(.108, .086, .064) * H, .022 * H, np.stack([U0, V0, D0], 1)); b.ell('head', h(*EY), V(1, 1, 1) * ER * H, .004 * H)
def onball(x, y, k=1.): x, y = x / ER, y / ER; return EY + (U0 * x + V0 * y + D0 * np.sqrt(max(0., 1 - x * x - y * y))) * ER * k
def lid(pts, rad, k, sm):
    Q = catmull([onball(x * LK, y * LK, k) for x, y in pts], 11)
    for i in range(10): t = np.sin(np.pi * (i + .5) / 10) ** .5; c('head', Q[i], Q[i + 1], rad * (.60 + .40 * t), rad * (.60 + .40 * t), sm)
# U0 points outward: the upper lid drops towards the inner corner, that is the fierce look
lid([(-.083, -.006), (-.048, .026), (-.004, .050), (.044, .053), (.086, .022)], .0165, 1.03, .008); lid([(-.083, .018), (-.048, .050), (-.004, .072), (.044, .075), (.087, .044)], .0170, 1.02, .018)
lid([(-.083, -.016), (-.045, -.043), (.004, -.056), (.050, -.047), (.086, -.012)], .0130, 1.03, .008); lid([(-.076, -.042), (-.034, -.068), (.010, -.077), (.056, -.066), (.087, -.032)], .0140, 1.01, .014)
e('head', (.205, -.135, .220), (.105, .085, .100), .05)  # socket the pincer sits in
e('jaw', (0, -.150, .240), (.095, .040, .125), .03); mark('head', i0)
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
LEG = [[V(.120, 1.000, .110), V(.385, 1.085, .270), V(.510, .850, .500)], [V(.165, .890, .035), V(.495, .965, .110), V(.700, .640, .230)], [V(.140, .765, -.020), V(.390, .745, .110), V(.500, .430, .090)]]; TIP = [V(.462, .775, .640), V(.735, .465, .345), V(.545, .205, .150)]; i0 = len(b.p)
for i in range(3):
    A_, B_, C_ = LEG[i]; T_ = TIP[i]; par = 'chest'; f = 1 - .06 * i
    for q, p in zip('abc', (A_, B_, C_)): K.pair(f'l{i}{q}', par, p); par = f'l{i}{q}'
    b.ell('chest', A_, V(.075, .075, .070), .035); g = np.random.default_rng(30 + i); d = unit(B_ - A_); s_ = unit(np.cross(d, V(0, .3, 1))); w = lambda P0, P1, a, n: [lerp(P0, P1, t) + s_ * a * np.sin(np.pi * t * 2 + i) * np.sin(np.pi * t) for t in np.linspace(0, 1, n)]
    for bn_, P0, P1, r0, r1, a in ((f'l{i}aR', A_, B_, .044, .036, .018), (f'l{i}bR', B_, C_, .036, .026, .022), (f'l{i}cR', C_, T_, .026, .014, .014)):
        Q = w(P0, P1, a, 7); R = np.linspace(r0, r1, 7) * f * (1 + .10 * np.sin(np.arange(7) * 2.1 + i))
        for j in range(6): b.cap(bn_, Q[j], Q[j + 1], R[j], R[j + 1], .012)
    b.ell(f'l{i}bR', B_, V(.043, .041, .042) * f, .02); b.ell(f'l{i}bR', C_, V(.032, .031, .031) * f, .02)
mark('legs', i0)
# ------------------------------------------------------------ wing cases: the two halves of the split trunk, open like a coat
K.pair('ec', 'chest', (.150, 1.130, -.150)); E0, Ed = V(.165, 1.130, -.165), unit(V(.56, -.80, -.12)); En = unit(V(-.42, .0, 1.)); En = unit(En - Ed * (En @ Ed)); Eq = np.cross(En, Ed); Eq = Eq * np.sign(Eq[0]); EL = .92; i0 = len(b.p)
ec = lambda t, w, n=0.: E0 + Ed * (t * EL) + Eq * w + En * n; EF = np.stack([Ed, Eq, En], 1)
b.ell('ecR', ec(.02, 0, .0), V(.10, .075, .055), .03, EF); b.ell('ecR', ec(.44, .02, -.01), V(.45, .205, .105), .03, EF)
for t, w, l, r_ in ((.80, -.105, .20, .034), (.84, -.040, .27, .042), (.84, .035, .22, .040), (.82, .105, .30, .036), (.72, .165, .24, .030)):  # broken wood at the end
    a_, c_ = ec(t, w, -.025), ec(t + l, w * 1.05, .005); b.cap('ecR', a_, lerp(a_, c_, .5), r_, r_ * .72, .03); b.cap('ecR', lerp(a_, c_, .5), c_, r_ * .72, .004, .004)
b.cut('ecR', ec(.46, .02, .085), V(.425, .168, .115), .012, EF); mark('cloud', i0)
K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=.066 * H))
from eyes import alive
def eyeballs(iris, one, S=384):
    """Round eyes behind sculpted lids: a bolt that struck in the middle and ran out in all directions."""
    from PIL import Image; VV, NN, UU, FF, cols, ems, n = [], [], [], [], [], [], 0; na, nr, TM = 48, 14, np.radians(80)
    for k, m in enumerate((1, -1)):
        g = unit(V(.30 * m, -.05, .94)); u = unit(np.cross(UP, g)); v = np.cross(g, u); th = np.linspace(0, 1, nr) ** .9 * TM; P, T_ = [], []
        for t in th:
            for a in np.arange(na) / na * 2 * np.pi: P.append(g * np.cos(t) + (u * np.cos(a) + v * np.sin(a)) * np.sin(t)); T_.append((.5 + .49 * t / TM * np.cos(a), .5 - .49 * t / TM * np.sin(a)))
        P = np.array(P); o = h(*(EY * V(m, 1, 1))); f = np.array([t for i in range(nr - 1) for j in range(na) for t in ([i * na + j, (i + 1) * na + j, i * na + (j + 1) % na], [i * na + (j + 1) % na, (i + 1) * na + j, (i + 1) * na + (j + 1) % na])])
        w = f[na * 4]; f = f if np.cross(P[w[1]] - P[w[0]], P[w[2]] - P[w[0]]) @ P[w[0]] > 0 else f[:, ::-1]; VV.append(o + P * (ER * H + .0022)); NN.append(P); UU.append(np.array(T_) * V(1, .5) + V(0, .5 * k)); FF.append(f + n); n += len(P)
        y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) / .49, (.5 - y) / .49; ro = np.hypot(x, y) * 80.
        an = np.arctan2(y, x); wob = noise3(np.c_[(np.cos(an) * 1.5).ravel(), (np.sin(an) * 1.5).ravel(), (ro * .16).ravel()], 1., 3).reshape(S, S) - .5; w2 = noise3(np.c_[(np.cos(an) * 3).ravel(), (np.sin(an) * 3).ravel(), (ro * .22 + 9).ravel()], 1., 3).reshape(S, S) - .5
        ln = lambda k, ph, wd: smooth(wd, wd * .3, np.abs(((an / 6.2832 * k + ph + 1.1 * wob + .5 * w2) % 1) - .5) / k * ro * 6.2832 / 10.); cell = np.clip(np.maximum(ln(7, 0., .26), .7 * ln(13, .3, .16)), 0, 1)
        RI, PU = 44., 15.; ir = smooth(RI + 1.2, RI - 1.2, ro); pu = smooth(PU + 1.2, PU - 1.2, ro); u_ = np.clip((ro - PU) / (RI - PU), 0, 1); I = mix(mix(hexc('#2f9ad6'), hexc('#2c2484'), smooth(.05, .95, u_)), hexc('#a6ecff'), cell * (.62 - .34 * u_)); I = I * (1 - .75 * smooth(.74, 1., u_))[..., None]; up = smooth(.0, .42, y)
        c_ = mix(np.broadcast_to(hexc('#1a1030'), I.shape) * 1., I, ir); c_ = mix(c_, np.broadcast_to(hexc('#05040c'), c_.shape), pu); em = I * ((ir * (1 - pu)) * (.70 - .40 * up))[..., None]; c_ = c_ * (1 - .55 * up)[..., None]
        c_, em = alive(c_, em, x * 1.078, y * 1.078, iris=(0, 0, RI / 80 * 1.078), pupil=(PU / RI, PU / RI), calm=1, fibre=1., glow=.55, top=.44); cols.append(c_); ems.append(em)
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
K.hard2([h(.350, .030, .160), h(.560, .110, .080), h(.780, .200, .090), h(.960, .270, .160)], np.array([.020, .016, .017, .022]) * H, 'stalk', 'head', n=20, seg=8); q_ = [V(.960, .270, .160), V(1.010, .325, .215), V(1.060, .372, .270), V(1.110, .412, .325), V(1.155, .445, .380)]
for i in range(4): K.hard2([h(*q_[i]), h(*lerp(q_[i], q_[i + 1], .5)), h(*q_[i + 1])], np.array([.013, .016, .020]) * H, 'stalk', 'head', n=6, seg=8)
for i, q in enumerate(q_[1:]): K.hard2([h(*q), h(*(q + V(.020, -.060, .030))), h(*(q + V(.036, -.128 - .010 * i, .062)))], np.array([.014, .024, .012]) * H, 'comb', 'head', n=10, seg=8)
for i in range(3):  # rootlets
    A_, B_, C_ = LEG[i]; T_ = TIP[i]; d = unit(C_ - B_); o_ = unit(np.cross(d, V(1, 0, 0) if i else V(0, 0, 1))); o_ = o_ * np.sign(o_[2] if i < 2 else -o_[2])
    for t, l, g in ((.42, .085, 1), (.78, .110, 1), (.66, .070, -1)): p = lerp(B_, C_, t); w = unit(o_ * g + V(.35, 0, 0)); K.hard2([p + w * .008, p + w * l * .45 + d * l * .25, p + w * l * .70 + d * l * .75, p + w * l * .72 + d * l * 1.25], [.0150, .0110, .0065, .0006], 'root', f'l{i}bR', n=12, seg=8)
    d = unit(T_ - C_); s_ = unit(np.cross(d, V(0, .2, 1) if i else V(0, 1, 0))); f_ = unit(np.cross(s_, d)); f_ = f_ * (np.sign(f_[2]) if i else -np.sign(f_[1]))
    for g, l in ((1, 1.), (-.15, 1.25), (-1, .85)): K.hard2([T_ - d * .020, T_ + (d * .030 + s_ * g * .018) * l, T_ + (d * .072 + s_ * g * .040 + f_ * .012) * l, T_ + (d * .105 + s_ * g * .046 + f_ * .045) * l], [.0150, .0120, .0070, .0006], 'root', f'l{i}cR', n=13, seg=8)
# ------------------------------------------------------------ the wings: lightning that learned to grow like a tree
K.pair('wa', 'chest', (.120, 1.120, -.170)); W0 = V(.105, 1.110, -.175)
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
WZ = lambda q: np.c_[q, W0[2] - .30 * np.linalg.norm(q - W0[:2], axis=1) ** 1.4 - .05 * np.sin(q[:, 0] * 7 + q[:, 1] * 5)]
VE = []; g_ = np.random.default_rng(21); GAP_[0] = .052
for a, l, r_ in ((34, 1.28, .0200), (62, 1.12, .0170), (8, 1.16, .0170), (-16, .80, .0130)): a = np.radians(a); fork(W0[:2] + V(np.cos(a), np.sin(a)) * .05, V(np.cos(a), np.sin(a)), l, r_, 2, g_, VE)
ANCH = []
for P, R in VE:
    Q = WZ(P); m = max(10, int(len(P) * 4 * np.linalg.norm(P[-1] - P[0]) / .8)); K.hard2(jag(list(Q), 3), np.interp(np.linspace(0, 1, 8), np.linspace(0, 1, len(R)), R), 'bolt', 'waR', n=22, seg=5); T_ = unit3(np.gradient(Q, axis=0)); ANCH.append((Q[-1], T_[-1], 0, 1.15))
    for i in range(2, len(Q) - 1): ANCH.append((Q[i], T_[i], 1 if i % 2 else -1, .95))
def oakleaf(p, d, n, L_, bone, mirror=True, m=15):
    """An oak leaf: round lobes, a bend, a rib. Two sides."""
    d = unit(d); n = unit(n - d * (n @ d)); q = np.cross(d, n); t = np.linspace(0, 1, m); w = L_ * .30 * np.sin(np.pi * np.clip(t * .94 + .06, 0, 1) ** 1.25) ** .7 * (.80 + .26 * np.cos(2 * np.pi * (t * 3.6 - .15))) * (t > .10) + L_ * .012; C = p + d * (t * L_)[:, None] + n * (L_ * (.10 * np.sin(np.pi * t) - .16 * t * t))[:, None]; v, tt, x = [], [], []
    for sg in (1, -1):
        for j, k in enumerate((-1, -.5, 0, .5, 1)): v.append(C + q * (w * k)[:, None] + n * (L_ * .10 * abs(k) * np.sin(np.pi * t))[:, None] + n * sg * .0016); tt.append(t); x.append(np.full(m, abs(k)))
    f = np.array([u for s_ in range(2) for j in range(4) for i in range(m - 1) for u in ((lambda a, b_, c_, e_: ([a, b_, c_], [b_, e_, c_]) if s_ else ([a, c_, b_], [b_, c_, e_]))(s_ * 5 * m + j * m + i, s_ * 5 * m + j * m + i + 1, s_ * 5 * m + (j + 1) * m + i, s_ * 5 * m + (j + 1) * m + i + 1))])
    v = np.vstack(v); t0 = v[f[len(f) // 4]]; f = f if np.cross(t0[1] - t0[0], t0[2] - t0[0]) @ n > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[2 * K.T('oak') + np.clip(np.concatenate(tt), .005, .995), np.concatenate(x)]), 8, bone, mirror))
got = []; g_ = np.random.default_rng(5)
for Q, T_, sd, k in sorted(ANCH, key=lambda q: abs(q[2])):  # the ends of the twigs first, then along them
    if len(got) == 45: break
    L_ = .155 * k * g_.uniform(.85, 1.15); a = np.radians(sd * g_.uniform(42, 62)); d = unit(V(T_[0] * np.cos(a) - T_[1] * np.sin(a), T_[0] * np.sin(a) + T_[1] * np.cos(a), T_[2] * .5 + g_.uniform(-.1, .25))); ce = Q + d * L_ * .55
    if np.linalg.norm(Q[:2] - W0[:2]) < .34 or any(np.linalg.norm(ce - c2) < (L_ + l2) * .40 for c2, l2 in got): continue
    got.append((ce, L_)); oakleaf(Q, d, unit(V(g_.uniform(-.45, .45), g_.uniform(-.2, .5), 1.)), L_, 'waR')
print('leaves', len(got) * 2 + 1)
b.bone('orb0', 'chest', V(-.88, .66, .30)); oakleaf(V(-.88, .72, .30), V(-.35, -.80, .25), V(.35, .25, 1.), .175, 'orb0', False)  # number ninety-one has let go
# ------------------------------------------------------------ real lightning: a bright core inside a cyan skin of light, jagged, branching, tapering
K.pal('core', ['#d6fbff', '#f6ffff', '#f6ffff'], glow=1.); K.pal('halo', ['#9ff0ff', '#2fb8ff', '#2a4fe0'], glow=.85)
def strike(a, c_, bow, amp, r_, seed, br=4, dep=1, tip=(.55, .55)):
    """One stroke from a to c_: [(points, radii)], the first is the stem, then its branches."""
    g = np.random.default_rng(seed); a, c_ = np.asarray(a, float), np.asarray(c_, float); l = np.linalg.norm(c_ - a); n = max(6, int(l / .052)); u = np.linspace(0, 1, n + 1); P = a + (c_ - a) * u[:, None] + np.asarray(bow, float) * (4 * u * (1 - u))[:, None]; D = np.zeros((n + 1, 3))
    for m, k in ((3, 1.), (7, .60), (15, .38), (n, .16)):
        q = np.sort(np.r_[0, np.linspace(0, 1, m + 1)[1:-1] + g.uniform(-.3, .3, max(m - 1, 0)) / m, 1]); d = g.normal(size=(len(q), 3)); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; d[0] = d[-1] = 0; D += k * np.stack([np.interp(u, q, d[:, i]) for i in range(3)], 1)
    P = P + D * amp * l; out = [(P, r_ * np.interp(u, [0, .12, .85, 1], [tip[0], 1, .85, tip[1]]))]
    for j in range(br):
        i = int(n * np.clip((j + .7) / (br + .4) + g.uniform(-.05, .05), .08, .92)); t = unit(P[min(n, i + 2)] - P[max(0, i - 2)]); w = g.normal(size=3); w = unit(w - t * (w @ t)); an = np.radians(g.uniform(28, 55)); e_ = P[i] + (t * np.cos(an) + w * np.sin(an)) * l * g.uniform(.15, .36) * (1.1 - .5 * j / br); out += strike(P[i], e_, (0, 0, 0), amp * 1.15, r_ * .55, seed * 31 + j, 2 if dep and np.linalg.norm(e_ - P[i]) > .16 else 0, 0, (1., .08))
    return out
def lightning(S_, bn, back=None, flat=False, hw=2.1):
    """Core: a thin tube. Light: four thin blades round it, so that from every side the core has a violet edge."""
    for P, R_ in S_:
        T = unit3(np.gradient(P, axis=0)); n1 = unit3(np.cross(T, V(0, 1, 0) if flat else V(.43, .15, .89))); n2 = np.cross(T, n1); n1, n2 = (n1, n2) if flat else ((n1 + n2) * .7071, (n2 - n1) * .7071); m = len(P); v, f, t = [], [], []; a = np.arange(5) / 5 * 6.2832; v0 = (P[:, None] + R_[:, None, None] * (np.cos(a)[None, :, None] * n1[:, None] + np.sin(a)[None, :, None] * n2[:, None])).reshape(-1, 3)
        f0 = np.array([q for i in range(m - 1) for k in range(5) for q in ([i * 5 + k, i * 5 + (k + 1) % 5, (i + 1) * 5 + k], [i * 5 + (k + 1) % 5, (i + 1) * 5 + (k + 1) % 5, (i + 1) * 5 + k])]); w = v0[f0[:10]]; f0 = f0 if (np.cross(w[:, 1] - w[:, 0], w[:, 2] - w[:, 0]) * (w.mean(1) - P[:2].mean(0))).sum() > 0 else f0[:, ::-1]
        put = lambda v, f, pal, t: K.parts.append(((v if back is None else back(v), f, np.c_[2 * K.T(pal) + np.clip(t, .02, .98), np.zeros(len(v))]), 8, bn, False)); put(v0, f0, 'core', np.full(len(v0), .7))
        for d in ((n1, -n1) if flat else (n1, n2, -n1, -n2)):
            v = np.concatenate([P + d * R_[:, None] * .5, P + d * (R_ * hw)[:, None]]); f = np.array([q for i in range(m - 1) for q in ([i, i + 1, m + i], [i + 1, m + i + 1, m + i])]); k = np.r_[np.full(m, .05), np.full(m, .95)]; put(v, f, 'halo', k); put(v + np.cross(d, T)[np.r_[np.arange(m), np.arange(m)]] * 1e-4, f[:, ::-1], 'halo', k)
# ------------------------------------------------------------ his power: a ball of lightning held in the gap of the horns
K.pal('ball', ['#ffffff']); BC = h(0, .680, .660); BR = .270 * H; b.bone('orb1', 'head', BC); LIT = []
th_ = np.linspace(-np.pi / 2, np.pi / 2, 17); v = np.array([V(np.cos(a) * np.cos(q), np.sin(a), np.cos(a) * np.sin(q)) for a in th_ for q in np.arange(26) / 26 * 6.2832]); f = np.array([t for i in range(16) for j in range(26) for t in ([i * 26 + j, (i + 1) * 26 + j, i * 26 + (j + 1) % 26], [i * 26 + (j + 1) % 26, (i + 1) * 26 + j, (i + 1) * 26 + (j + 1) % 26])]); w = v[f[len(f) // 2]]; f = f if np.cross(w[1] - w[0], w[2] - w[0]) @ w.mean(0) > 0 else f[:, ::-1]; K.parts.append(((BC + v * BR, f, np.c_[np.full(len(v), 2 * K.T('ball') + .5), np.zeros(len(v))]), 8, 'orb1', False)); g_ = np.random.default_rng(17)
for i in range(7): z_ = 1 - 2 * (i + .5) / 7; a = i * 2.399; d = V(np.sqrt(1 - z_ * z_) * np.cos(a), z_, np.sqrt(1 - z_ * z_) * np.sin(a)); lightning(strike(BC + d * BR * .92, BC + d * BR * g_.uniform(1.22, 1.50), (0, 0, 0), .12, .0046, 500 + i, 2, 0, (1., .08)), 'orb1')
for sd, (q, rad, br, bow) in enumerate((((.500, .720, .645), .0120, 2, .02), ((-.500, .720, .645), .0120, 2, .02), ((.520, .945, .660), .0080, 3, .03), ((-.520, .945, .660), .0080, 3, .03), ((.205, 1.285, .620), .0085, 3, 0.))):  # every tine feeds it
    q = h(*q); d = unit(BC - q); w = strike(q, BC - d * BR * .9, UP * bow, .060, rad, 520 + sd, br, 0, (.6, .7)); lightning(w, 'head'); LIT.append(np.vstack([x for x, _ in w]))
LIT.append(BC + v * BR); LTR = cKDTree(np.vstack(LIT))
# ------------------------------------------------------------ the paint
BASE = b.arrays()[:NP0]; LAB = np.zeros(NP0, int)
for i, n in enumerate(('body', 'shield', 'head', 'pin', 'legs', 'cloud', 'bib', 'cup', 'plate')): LAB[GR[n]] = i
BN_ = BASE[:, 1].astype(int); LB = np.array([q[0].startswith('l') and q[0][1:2].isdigit() for q in b.bones]); LAB[(LAB == 0) & LB[BN_]] = 4; BIB = BASE[GR['bib']]; PM = catmull([h(*p) for p in PP], 4000); PTr = cKDTree(PM); PTan = unit3(np.gradient(PM, axis=0))
SC = []; GAP_[0] = .010; g_ = np.random.default_rng(3)  # fern shaped burns, drawn on the unrolled pincer: length along it, way round it
for y, a in ((.10, .3), (.24, -.9), (.40, 1.4), (.55, .2)): fork(np.array([y, a * .05]), [1., g_.uniform(-.2, .2)], .24, .0042, 2, g_, SC)
SP = np.vstack([np.c_[np.interp(np.linspace(0, len(P) - 1, 200), np.arange(len(P)), P[:, 0]), np.interp(np.linspace(0, len(P) - 1, 200), np.arange(len(P)), P[:, 1])] for P, _ in SC]); SR = np.concatenate([np.interp(np.linspace(0, len(P) - 1, 200), np.arange(len(P)), r) for P, r in SC]); ST = cKDTree(SP)
SI = []; GAP_[0] = .022; fork(np.array([.03, .015]), [1., .02], .66, .0068, 2, np.random.default_rng(14), SI); ip = lambda P, m=200: np.c_[[np.interp(np.linspace(0, len(P) - 1, m), np.arange(len(P)), P[:, k]) for k in (0, 1)]].T
IT = cKDTree(np.vstack([ip(P) for P, _ in SI])); IW = np.concatenate([np.interp(np.linspace(0, len(R) - 1, 200), np.arange(len(R)), R) for _, R in SI])
VIO, INK, LIL, CY = hexc('#3a2a5c'), hexc('#150e24'), hexc('#8f78cc'), hexc('#4fe6ff'); skin0 = K._skin
def skin(P, N):
    c0, hm0, ro0, em0 = skin0(P, N); A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); q[:, 0] = np.abs(q[:, 0]); on = np.zeros(len(P)); O = owner(BASE, P); lb = LAB[O[:, 0].astype(int)]; n1, n2, n3 = noise3(P, 6., 4) - .5, noise3(P, 26., 3) - .5, noise3(P, 90., 2) - .5; up = np.clip(N[:, 1] * .5 + .5, 0, 1)
    # shell: black violet with a lilac bloom on what faces the sky, fine points like the real animal
    c_ = mix(INK, VIO, np.clip(.12 + .85 * up + .9 * n1, 0, 1)); c_ = mix(c_, LIL, smooth(.66, 1.05, up + .5 * n1) * .40); c_ = c_ * (1 + .30 * n2)[:, None]; hm = .0006 * n3; ro = np.full(len(P), .34) + .10 * n2; em = np.zeros((len(P), 3))
    wg = noise3(np.c_[P[:, 0] * 34, P[:, 1] * 4.5, P[:, 2] * 34], 1., 3) - .5; ks = (lb == 0) | (lb == 2) | (lb == 1); c_ = c_ * (1 + ks * .55 * wg)[:, None]; hm = hm + ks * .0012 * wg; c_ = mix(c_, hexc('#6b3f6e'), np.clip(ks * smooth(.05, .30, wg) * .35, 0, 1))
    def barkpaint(U, f=1.):  # deep furrows, warm on the ridges, violet in the shade
        w_ = U + (noise3(U, .9, 3) - .5)[:, None] * .7; rg = np.abs(noise3(w_, 1.6, 4) - .5) * 2; r2 = np.abs(noise3(w_ + 9, 4.2, 3) - .5) * 2; hi = smooth(.04, .42, rg) * (.7 + .5 * smooth(.02, .4, r2)); return ramp(['#150f2a', '#33264f', '#5b4a86', '#8d7ab8'], np.clip(.10 + .62 * hi + .30 * n1 + .16 * up, 0, 1)) * f, .0065 * hi
    # the acorn: polished nut, bronze above, violet to the tip, and its cup of small overlapping scales
    ax = unit(V(0, -.62, -.30)); y_ = (A_ - V(0, .80, -.12)) @ ax; rv = A_ - V(0, .80, -.12) - y_[:, None] * ax; an_ = np.arctan2(rv[:, 0], rv @ unit(np.cross(V(1, 0, 0), ax))); z = (lb == 0) * (P[:, 1] < .86) * (A_[:, 1] < .82); st_ = noise3(np.c_[np.cos(an_) * 7, np.sin(an_) * 7, y_ * 1.6], 1., 3) - .5; nu = ramp(['#f0bf62', '#c07a34', '#7a3f5e', '#3a2464', '#241746'], np.clip(y_ * 1.55 - .02 + .30 * st_, 0, 1)) * (.80 + .45 * up)[:, None] * (1 + .35 * st_)[:, None]; c_ = np.where(z[:, None], nu, c_); hm = np.where(z, .0008 * st_, hm); ro = np.where(z, .24, ro); tp = z * smooth(.60, .69, y_); c_ = mix(c_, CY, tp); em = em + CY * (tp * .8)[:, None]
    ga = (lb == 0) * (P[:, 1] < .86) * (A_[:, 1] < .82) * smooth(.04, .10, y_) * smooth(.60, .50, y_); gc = mix(hexc('#2fb4ff'), hexc('#a8f2ff'), smooth(-.05, .30, n1)); c_ = mix(c_, gc, ga * .95); em = em + gc * (ga * .62)[:, None]
    z = lb == 8; bc, bh = barkpaint(np.c_[np.cos(an_) * 4.6, np.sin(an_) * 4.6, y_ * 5.0]); bc = mix(bc, ramp(['#d49a4a', '#a8653a', '#6a3a62', '#3a2464'], np.clip(y_ * 1.7 + .1 * n2, 0, 1)) * (.75 + .5 * up)[:, None], .55); eg = z * smooth(.010, .0, O[:, 2] - .002) ; c_ = np.where(z[:, None], bc, c_); hm = np.where(z, bh * .9, hm); ro = np.where(z, .60, ro); c_ = mix(c_, hexc('#7fe6ff'), eg * .55); em = em + CY * (eg * .30)[:, None]
    z = lb == 7; rw = (y_ + .13) / .034; ro_ = np.floor(rw); an2 = an_ / np.pi * 11 + .5 * (ro_ % 2); u_ = (an2 % 1) - .5; v_ = rw - ro_; sc_ = np.clip(1 - np.hypot(u_ * 1.7, (v_ - .25) * 1.15), 0, 1); cu = mix(hexc('#2a1a3a'), hexc('#8a6038'), smooth(.0, .75, sc_ + .4 * n1)) * (.8 + .4 * up)[:, None]; c_ = np.where(z[:, None], cu, c_); hm = np.where(z, .008 * smooth(0, .8, sc_), hm); ro = np.where(z, .62, ro)
    # plates of bark round the neck
    z = lb == 1; an = np.arctan2(A_[:, 1] - 1.08, A_[:, 0]); rd = np.hypot(A_[:, 0], (A_[:, 1] - 1.08) / .78); bc, bh = barkpaint(np.c_[an * 5, rd * 5, P[:, 2] * 4]); c_ = np.where(z[:, None], bc, c_); hm = np.where(z, bh, hm); ro = np.where(z, .70, ro)
    # the hollow: an old lip, and inside it the light
    z = lb == 6; v = A_ - HO; hx, hy, hz = A_[:, 0] / .062, (v @ HU) / .086, v @ HN; rr = np.hypot(hx, hy); bc, bh = barkpaint(np.c_[np.arctan2(hy, hx) * 2.2, rr * 3, hz * 8]); c_ = np.where(z[:, None], bc, c_); hm = np.where(z, bh * .8, hm); ro = np.where(z, .7, ro); inn = z * smooth(1.18, .92, rr) * smooth(.052, .020, hz) * (N @ HN > -.2); sx = P[:, 0] / .062; sw = noise3(np.c_[sx * 1.1, hy * 1.1, hz * 9 + 3], 1.3, 3) - .5; s2_ = noise3(np.c_[sx * 1.9 + 5, hy * 1.9, hz * 9], 1.3, 3) - .5; fl_ = np.maximum(smooth(.060, .010, np.abs(sw)), .7 * smooth(.045, .008, np.abs(s2_))) * smooth(1.05, .6, rr); lc = mix(hexc('#58d8ff'), hexc('#1c1c78'), smooth(.10, .95, rr + .5 * sw)); lc = mix(lc, hexc('#eaffff'), fl_); c_ = mix(c_, lc, inn); em = mix(em, lc * (.45 + .50 * fl_)[:, None], inn); hm = hm * (1 - inn)
    near = np.exp(-(np.linalg.norm(A_ - HO - HN * .05, axis=1) / .17) ** 2); gl = near * (1 - inn) * smooth(-.4, .5, N[:, 2]) * (lb != 3); c_ = mix(c_, hexc('#58c8f0'), gl * .05); em = em + CY * (gl * .035)[:, None]
    # helmet: grain that runs from the muzzle to the ridge, warm edge on the ridge
    z = lb == 2; gr = noise3(np.c_[q[:, 0] * 26, q[:, 1] * 5, q[:, 2] * 5], 1., 3) - .5; c_ = c_ * (1 + z * .35 * gr)[:, None]; hm = hm + z * .0016 * gr; rg = z * smooth(-.075, -.125, q[:, 2]) * smooth(.10, .20, q[:, 1]) * smooth(.0, .5, N[:, 1] + .4); c_ = mix(c_, hexc('#a87a3c'), rg * .70); mz = z * smooth(-.02, -.12, q[:, 1]) * smooth(.24, .34, q[:, 2]) * smooth(.20, .12, q[:, 0]); c_ = mix(c_, hexc('#b07c3e'), mz * .60)
    ey = z * np.exp(-(np.linalg.norm(q - (EY + D0 * ER), axis=1) / .115) ** 4); c_ = c_ * (1 - .45 * ey)[:, None]; ct = z * np.exp(-np.clip(np.linalg.norm(q - EY, axis=1) - ER, 0, None) / .014); c_ = c_ * (1 - .62 * ct)[:, None]  # lids and cheek meet the ball with a soft shadow
    # pincers: bark at the root, polished horn to the tip, burnt ferns
    z = lb == 3; d, j = PTr.query(A_, workers=-1); s = j / 3999.; T = PTan[j]; v = A_ - PM[j]; X = unit3(np.cross(T, V(0, .2, 1.))); Y = np.cross(T, X); a = np.arctan2((v * Y).sum(1), (v * X).sum(1)); s2 = s + .55 * np.clip(d - .055, 0, .2); fib = noise3(np.c_[np.cos(a) * 5, np.sin(a) * 5, s * 9], 1., 4) - .5; ba = np.abs(noise3(np.c_[np.cos(a) * 3.6, np.sin(a) * 3.6, s * 12 + 5], 1., 3) - .5) * 2
    hn = ramp(['#2a1a1c', '#5a3820', '#9a6a2c', '#c99a48', '#f2d894'], np.clip(s2 * 1.02 + .10 * fib, 0, 1)) * (1 + .75 * fib)[:, None]; k = smooth(.34, .06, s + .25 * n1); hn = mix(hn, mix(hexc('#241a1a'), hexc('#7d6040'), smooth(.04, .55, ba)), k); h_ = .0060 * k * smooth(0, .35, ba) + .0022 * fib * (1 - .6 * s)
    ds, js = ST.query(np.c_[s, a * .05], workers=-1); sc = smooth(1.35, .65, ds / SR[js]) * smooth(.050, .0, np.clip(d - .055, 0, 1)); hn = mix(hn, hexc('#2a1210'), sc * .85); h_ = h_ - .0022 * sc; hn = hn * ((.78 + .44 * up) * (.42 + .58 * smooth(.02, .36, s)))[:, None]
    c_ = np.where(z[:, None], hn, c_); hm = np.where(z, h_, hm); ro = np.where(z, .50 - .16 * s, ro)
    # legs: roots
    z = lb == 4; tw = np.zeros(len(P)); L0 = np.full(len(P), 9.); AXL = np.zeros((len(P), 3))
    for i in range(3):
        for j_, (A0, B0) in enumerate(((LEG[i][0], LEG[i][1]), (LEG[i][1], LEG[i][2]), (LEG[i][2], TIP[i]))): l_ = np.linalg.norm(B0 - A0); t = np.clip((A_ - A0) @ (B0 - A0) / l_ ** 2, 0, 1); w = np.linalg.norm(A_ - A0 - t[:, None] * (B0 - A0), axis=1); tw = np.where(w < L0, (j_ + t) / 3., tw); AXL = np.where((w < L0)[:, None], (B0 - A0) / l_, AXL); L0 = np.minimum(L0, w)
    bc, bh = barkpaint((A_ - AXL * (A_ * AXL).sum(1)[:, None] * .80) * 26.); lt = smooth(.50, 1., tw); bc = mix(bc, hexc('#c98f4a') * (1 + .8 * n2)[:, None], lt * .60); c_ = np.where(z[:, None], bc, c_); hm = np.where(z, bh * .55, hm); ro = np.where(z, .68, ro)
    # the split trunk: bark outside, the rings of its years inside, and the mark of the stroke that opened it
    z = lb == 5; r = A_ - E0; w = r @ Eq; t = (r @ Ed) / EL; nn = np.c_[np.where(P[:, 0] < 0, -N[:, 0], N[:, 0]), N[:, 1:]]; dn = r @ En; ins = smooth(.10, .45, nn @ En) * smooth(1.12, .98, np.hypot((t - .46) * EL / .425, (w - .02) / .168)); bc, bh = barkpaint(np.c_[w * 16, t * 3.2, dn * 14]); rr = np.hypot((w - .02) * 1.0, (t - .40) * EL * .30) + .012 * (noise3(P, 7., 3) - .5); rg = .5 + .5 * np.sin(rr * 6.2832 / .0155); wd = ramp(['#ffd98a', '#e0a04c', '#a8623c', '#5e3560'], np.clip(rr * 5.6 + .10 * n2, 0, 1)) * (.80 + .28 * rg)[:, None]; ed = z * smooth(.35, .75, 1 - np.abs(nn @ En)) * smooth(.06, .02, np.abs(dn - .02)) * (1 - ins); c1 = mix(bc, hexc('#d8a35a'), ed * .5); c1 = mix(c1, wd, ins); c_ = np.where(z[:, None], c1, c_); hm = np.where(z, bh * (1 - ins) + .0012 * rg * ins, hm); ro = np.where(z, .70 - .2 * ins, ro)
    d, j = IT.query(np.c_[t * EL, w], workers=-1); a = z * ins * smooth(1.15, .7, d / IW[j]); g = z * ins * np.exp(-np.clip(d - IW[j], 0, None) / .022); c_ = mix(c_, hexc('#2f6fc0'), g * .55 * (1 - a)); c_ = mix(c_, hexc('#d8fcff'), a); em = em + CY * (g * .16)[:, None]; em = mix(em, hexc('#9ff2ff') * .9, a)
    # the storm that is still inside the trunk flashes through the old wood, and the ball lights whatever is near it
    fl = z * ins * np.exp(-(d / .075) ** 2) * np.clip(1 + 1.6 * n1, .3, 1.8); c_ = mix(c_, hexc('#7fdcff'), fl * .34 * (1 - a)); em = em + hexc('#3fb4ff') * (fl * .26 * (1 - a))[:, None]
    dl = LTR.query(P, workers=-1)[0]; lt = np.exp(-(dl / .11) ** 1.3) * (.25 + .75 * smooth(-.4, .7, (N * unit3(BC - P)).sum(1))) * (1 - .55 * (lb == 2)); c_ = mix(c_, hexc('#a8eaff'), lt * .30); em = em + hexc('#2fa8ff') * (lt * .24)[:, None]
    f = on[:, None]; return c_ * (1 - f) + c0 * f, hm * (1 - on) + hm0 * on, np.clip(ro * (1 - on) + ro0 * on, .22, .9), em
K._skin = skin; _pal0 = K._pal
def palpaint(p, t, x, P, N, wob=0.):
    if p is K.pals['ball']:
        u_ = unit3(P - BC); w1, w2 = noise3(u_ * 1.7 + 4, 1.3, 3) - .5, noise3(u_ * 3.1 + 11, 1.3, 3) - .5; fl_ = np.maximum(smooth(.075, .012, np.abs(w1)), .75 * smooth(.055, .010, np.abs(w2))); c_ = mix(mix(hexc('#2466ff'), hexc('#4fd8ff'), smooth(-.25, .30, w1)), hexc('#f8ffff'), fl_); return c_, np.zeros(len(P)), np.full(len(P), .3), c_ * (.72 + .28 * fl_)[:, None]
    if p is K.pals['bolt']:
        q = np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1]] - W0[:2], axis=1); k = smooth(.10, 1.25, q); c_ = mix(hexc('#f0ffff'), mix(CY, hexc('#6a7cff'), smooth(.4, 1., k)), smooth(.0, .5, k)); return c_, np.zeros(len(P)), np.full(len(P), .4), c_ * (.95 - .45 * k)[:, None]
    if p is K.pals['oak']:
        n = noise3(P, 9., 3) - .5; f = np.abs(((t * 5.2 - x * .9) % 1) - .5) * 2; vn = np.maximum(smooth(.16, .02, x), smooth(.80, .97, f) * (x < .8) * .8); q = np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1]] - W0[:2], axis=1); hu = np.clip(.10 + .55 * q + .50 * n + .22 * x, 0, 1); c_ = ramp(['#ffdf7a', '#f2a93a', '#d8683a', '#a83a6e', '#5e2f8e'], hu); c_ = c_ * (1 - .18 * x)[:, None]; c_ = mix(c_, hexc('#d6fbff'), vn * .75); return c_, .001 * vn, np.full(len(P), .5), c_ * .10 + CY * (vn * .38)[:, None]
    return _pal0(p, t, x, P, N, wob)
K._pal = palpaint
K.coat('#3a2a5c', '#241a3a', '#4a2c18', 'shell', .05, relief=.4, rough=.45, nose=None, mouthc='#1a0f18')
# ------------------------------------------------------------ pose: a small sway, head low, one fist a little higher
K.pose = dict(root=[0, 0, 0], chest=[-.05, .10, .05], head=[.10, .06, -.03], jaw=[.05, 0, 0], tail0=[.06, -.04, 0], tail1=[.06, -.05, 0], tail2=[.10, -.05, 0], tail3=[.12, 0, 0], l0aR=[-.10, .10, .10], l0aL=[.12, .05, .02], l1aR=[0, .06, .05], l1aL=[.05, -.04, .06], l2aR=[.10, 0, 0], l2aL=[-.10, 0, .05], ecR=[0, .06, .04], ecL=[0, -.02, .02], waR=[0, .06, .02], waL=[0, .02, -.04])
AT = {n: (q, a) for n, q, a in b.bones}
def rm(v): return rot(0, 0, np.degrees(v[2])) @ rot(0, np.degrees(v[1]), 0) @ rot(np.degrees(v[0]), 0, 0)
def glob(n):
    if n is None: return np.eye(3), V(0, 0, 0)
    q, a = AT[n]; R, t = glob(q); j = R @ a + t; r_ = rm(K.pose.get(n, [0, 0, 0])); return r_ @ R, r_ @ (t - j) + j
# the ground answers: a stroke from the lowest feet, and sparks that run out where it lands
YG = float(min((glob(f'l2c{c}')[0] @ (TIP[2] * V(m, 1, 1)) + glob(f'l2c{c}')[1])[1] for c, m in (('R', 1), ('L', -1)))) - .34; K.lift = 0.; b.bone('perch', 'root', V(0, 0, 0)); g_ = np.random.default_rng(9)
for k_, (c, m, off, fan, l0, l1, rad) in enumerate((('R', 1, (.10, .16), (-20, 12, 40, 78, 150), .26, .52, .0140), ('L', -1, (.02, -.06), (95, 150, 185, 240, 290, 330, 20, 60), .10, .26, .0095))):  # one stroke lands and runs forward, the other only taps the ground
    R, t = glob(f'l2c{c}'); q = R @ (TIP[2] * V(m, 1, 1) + V(.0, -.07, .03)) + t; e_ = V(q[0] + off[0], YG + .01, q[2] + off[1]); bk = lambda v, R=R, t=t: (np.asarray(v) - t) @ R; w = strike(q, e_, (0, 0, 0), .075, rad, 640 + k_, 4, 0, (.5, .9)); lightning(w, f'l2c{c}', bk)
    if c == 'R': P_ = w[0][0]; e2 = V(q[0] + .20, YG + .01, q[2] - .12); lightning(strike(P_[len(P_) // 3], e2, (0, 0, 0), .08, .0080, 77, 2, 0, (.9, .8)), f'l2c{c}', bk)
    for j, an in enumerate(fan): an = np.radians(an + g_.uniform(-8, 8)); d = V(np.cos(an), 0, np.sin(an)); w = strike(e_ + d * .012, e_ + d * g_.uniform(l0, l1), (0, 0, 0), .085, .0080 if c == 'R' else .0056, 660 + j + 20 * k_, 3 if c == 'R' else 1, 0, (1., .1)); lightning([(np.c_[u[:, 0], np.full(len(u), YG + .010), u[:, 2]], r_) for u, r_ in w], 'perch', None, True, 2.2)
from wonder import wonder
def cloudcase(A, N, q, P):  # the back of each wing case is a thundercloud in a frame of bark
    v = A - E0; t, w = (v @ Ed) / EL, v @ Eq; nn = np.c_[np.where(P[:, 0] < 0, -N[:, 0], N[:, 0]), N[:, 1:]]; return (LAB[owner(BASE, P)[:, 0].astype(int)] == 5) * smooth(-.05, -.30, nn @ En) * smooth(1.12, .94, np.hypot((t - .42) / .36, (w - .02) / .150)), 0, 0.
wonder(K, sky='storm', window=[cloudcase], colors=['#1a1038', '#6a4bb0', '#7df0ff'], shed=['oak'], into='leaves', trace='sparks', heart=tuple(HO), power='orb1', reach=.34)
K.save(tris=69500)
