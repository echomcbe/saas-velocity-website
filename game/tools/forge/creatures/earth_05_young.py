"""The two young stages of CAMELAYA (earth_05), made with its own tools. AGE=1: Camlet. AGE=2: Cameldune.
The mark that grows up: THE HOURGLASS in the belly. Camlet has a round window no bigger than a coin, and a pinch of gold sand falls in it: three minutes. In Cameldune the window goes right through
the body, one can see daylight, and a thin stream falls from its roof on to a little heap: an hour. In the grown one there is only glass left between chest and hips. With it grow the mountains (two
tufts of snow-white wool, two loose dunes that slide about, two summits) and what floats (three grains, one little table, a whole desert)."""
import os, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]
_s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'earth_05.py')).read(); _cut = lambda a, z: exec(compile(_s[_s.index(a):_s.index(z, _s.index(a))], 'earth_05.py', 'exec'), globals())
_cut('import sys, os', "K = Camel('earth_05')"); _cut('def stonecol(', '# ===='); _cut('LAY = np.array', 'RY = Pchip'); _cut('SANDC = [', 'def strata(')
AGE = int(os.environ.get('AGE', 1)); one = AGE == 1; by = lambda a, c: a if one else c
hero.eye_paint = lambda x, y, shape, **k: alive(*hour_eye(x, y, shape, **k), x, y, iris=(.05, -.10, .72), pupil=None, calm=.8, edge=.06)
class Foal(Camel):
    def _skin(s, P, N):
        """Sandy velvet that the wind has combed a little, pale underneath; in the second stage beds of sandstone round the knees."""
        c, h, r, e = super(Camel, s)._skin(P, N); A = abx(P); q = hq(P); hd = K.keep(q); w = noise3(A, 6., 3) - .5; g = noise3(P, 110., 2) - .5; g2 = noise3(A, 34., 3) - .5; y = A[:, 1] / YB
        v = np.clip(.12 + .58 * smooth(.30, 1.15, y) + .20 * N[:, 1] + .30 * w, 0, 1); t = ramp(by(['#c98a66', '#e0a878', '#f2c795', '#fbe3bb'], ['#6e3448', '#b05a44', '#dc8a56', '#f4bd86']), v); t = t * (1 + .14 * g + .14 * g2)[:, None]; wv = np.sin((A[:, 1] + A[:, 2] * .34) * 6.283 / by(.040, .046) + 8. * noise3(A, 3.0, 3)); t = mix(t, X('#ffe6bf'), smooth(.4, 1., wv) * by(.20, .28) * smooth(.4, .9, y)); t = mix(t, X(by('#c07a5a', '#8a3f48')), smooth(-.5, -1., wv) * by(.12, .22)); c = mix(t, c * (1 + .12 * g + .12 * g2)[:, None], hd); h = h * .4 + .0008 * wv * (1 - hd) + .0007 * g
        # hocks and knees
        for J, r0 in ((F_[2], by(.052, .100)), (R_[2], by(.052, .105))):
            d = (A - J)[:, 1] + .02 * w; m = smooth(r0, r0 * .72, np.abs(d)) * (np.linalg.norm((A - J)[:, [0, 2]], axis=1) < by(.09, .13))
            if one: c = mix(c, X('#b87a5c'), m * .35)
            else: cl, o, l = layers((A[:, 1] * 1.9 + .05 * w) % .69); c = mix(c, cl * (1 + .25 * g2 + .14 * g)[:, None] * (1 - .45 * l)[:, None], m); h = h + m * (.0050 * o - .003 * l)
        # the face: a little darker on the bridge, dust on the muzzle, pits where the whiskers sit
        dy = (P[:, 1] - s.my(P)) / s.H; on = smooth(MZ[0], MZ[0] + .05, q[:, 2]) * smooth(MZ[1] + .02, MZ[1] - .01, q[:, 2]); ln = np.exp(-(dy / .0068) ** 2) * on; mz = smooth(MZ[1] - .24, MZ[1] - .12, q[:, 2]) * smooth(.06, .0, q[:, 1]) * (A[:, 1] > HC_[1] - .30 * H); pg = np.stack([q[:, 2] * 42, (q[:, 1] + .10 * q[:, 2]) * 46], 1); pg[:, 0] += .5 * (np.floor(pg[:, 1]) % 2); pt = smooth(.20, .10, np.hypot(*((pg % 1) - .5).T)) * mz * smooth(.014, .030, dy) * smooth(.095, .070, dy); c = mix(c, X('#6a3a2a'), pt * .6); h = h - .0010 * pt
        ph = np.exp(-(q[:, 0] / .0075) ** 2) * smooth(MZ[1] - .05, MZ[1] - .02, q[:, 2]) * (dy > 0) * smooth(-.03, -.055, q[:, 1]); c = mix(c, X('#4a2420'), np.maximum(ln * .85, ph * .75)); h = h - .0028 * ln - .0022 * ph
        nq = (q - V(*NOS)) @ NR; nl = smooth(1.15, .75, np.linalg.norm(nq / V(.0115, .030, .05), axis=1)); c = mix(c, X('#3a1a20'), nl * .92)
        c, h, r = ek.eyeskin(c, h, r, A, N, q, EO, ED, hd, by(.0100, .0145), by(('#b4704e', '#d49a70'), ('#7a3a2a', '#b05c3a')), by(('#eabf92', '#fbe0b8'), ('#d08a58', '#f2bd8c')), by('#7a4634', '#3a1a18'), size=V(1.22, 1.0, 1.22) * EZ, u0=(1.06 * EZ, .92 * EZ), folds=by((1.12,), (1.10, 1.36)), deep=by(.0016, .0030), reach=by((1.30, .95), (1.50, 1.05)), rough=.90)
        if one:      # the coin: dusk behind glass, and an hourglass of light in it
            q2 = (A - WC) @ WR; u, v2 = q2[:, 0] / WRD, q2[:, 1] / WRD; rr = np.hypot(u, v2); m = smooth(1.02, .94, rr) * (np.abs(q2[:, 2]) < .06); hw = .10 + .62 * np.abs(v2) ** 1.4; ins = smooth(.05, -.05, np.maximum(np.abs(u) - hw, np.abs(v2) - .74)); top = smooth(.30, .36, v2) * smooth(.74, .60, v2); bot = smooth(-.34 + .30 * u * u * 3, -.42 + .30 * u * u * 3, v2 + .10); th = np.exp(-(u / .055) ** 2) * smooth(.36, .30, v2) * smooth(-.55, -.48, v2); sd = np.clip(np.maximum(np.maximum(top * .0 + smooth(.22, .16, v2) * 0, bot), th) + smooth(.34, .28, np.abs(v2 - .36)) * smooth(.50, .40, v2 + .25 * u * u) * (v2 > .12), 0, 1) * ins; cw = mix(mix(X('#3a1f4a'), X('#8a4a78'), smooth(-.9, .9, v2)), X('#d8c4ea'), ins * .30); cw = mix(cw, mix(X('#ff9a22'), X('#ffe9a0'), np.clip(.5 + g2 + .3 * v2, 0, 1)), sd); c = mix(c, cw, m); r = lerp(r, .22, m); h = h * (1 - m); e = e * (1 - m)[:, None] + X('#ffb63c') * (m * sd * .75)[:, None] + X('#8a5ab0') * (m * ins * (1 - sd) * .12)[:, None]
        else:        # the sand runs off the dunes down the flanks, and the inside of the hole is polished by it
            for z0, wd, y0, y1 in RUNS: zz = z0 + .018 * np.sin(A[:, 1] * 17 + z0 * 40) + .03 * w; g_ = smooth(1.05, .75, np.abs(A[:, 2] - zz) / (wd * np.interp(A[:, 1], [y0, y1], [.25, 1.]))) * smooth(y0, y0 + .03, A[:, 1]) * (1 - hd) * (A[:, 0] > .05); gc, ge = sand(A, N); c = mix(c, gc, g_); e = mix(e, ge, g_); h = h - .003 * g_
            dh = np.hypot(A[:, 1] - WY, A[:, 2] - WZ); m = smooth(WRD * 1.12, WRD * 1.02, dh) * (np.abs(A[:, 2] - WZ) < .3); gc, ge = sand(A, N); c = mix(c, mix(gc, X('#8a3550'), .25), m); e = mix(e, X('#ffae3c') * (.35 * smooth(.16, .0, A[:, 0]))[:, None] * np.ones(3), m)
        return c, h, np.maximum(r, .22 if one else .72), e
K = Foal(f'earth_05_s{AGE}'); b = K.b; B = b.bone; K.shade = (.60, .48, .46); K.alive = .5; add = ek.adder(K, STONE); rt_ = np.random.default_rng(31)
if one: H = K.H = .60; HC_ = V(0, .925, .420); N = [V(0, .600, .235), V(0, .665, .310), V(0, .775, .360)]; T = [V(0, .610, -.320), V(0, .560, -.370), V(0, .490, -.390), V(0, .425, -.395)]; F_ = [V(.085, .520, .140), V(.112, .400, .120), V(.100, .230, .150), V(.100, .072, .138), V(.102, .028, .160)]; R_ = [V(.080, .545, -.180), V(.116, .410, -.145), V(.104, .270, -.245), V(.104, .076, -.215), V(.106, .028, -.195)]; YB = .62; MZ = (.17, .43)
else: H = K.H = .72; HC_ = V(0, 1.430, .870); N = [V(0, .845, .455), V(0, .865, .610), V(0, 1.020, .735), V(0, 1.240, .775)]; T = [V(0, .905, -.560), V(0, .830, -.620), V(0, .735, -.645), V(0, .640, -.650), V(0, .555, -.645)]; F_ = [V(.125, .800, .300), V(.160, .615, .270), V(.146, .360, .308), V(.146, .102, .292), V(.148, .040, .328)]; R_ = [V(.110, .855, -.340), V(.166, .640, -.285), V(.150, .415, -.460), V(.150, .108, -.412), V(.152, .040, -.378)]; YB = 1.00; MZ = (.24, .56)
WY, WZ, WRD = by((.560, -.020, .040), (.835, -.030, .078)); PEAK = [(.235, .300, .205, .185), (-.320, .270, .205, .180)]; BY = .985; RUNS = [(.255, .038, .700, 1.05), (-.330, .034, .740, 1.05), (.120, .018, .860, 1.05)]
K.S, K.L, K.G, K.leg = by((.75, .5, .2, .55), (1., .55, .28, .8)); K.nk = N; K.nb = N[0]; K.hc = HC_; h = K.h; hq = lambda P: (abx(P) - HC_) / H; K.tail = T; K.fr, K.bk = F_, R_; NT, NN_ = len(T) - 1, len(N)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, YB * .94, by(-.17, -.30)]); B('spine', 'hips', [0, YB * .94, by(-.02, -.04)]); B('chest', 'spine', [0, YB * .92, by(.10, .18)]); p = 'chest'; nbn = ('neck', 'neck1', 'neck2', 'neck3')[:NN_]
for i in range(NN_): p = B(nbn[i], p, N[i])
B('head', p, h(0, -.02, -.12)); B('jaw', 'head', h(0, -.11, .02)); p = 'hips'
for i in range(NT): p = B(f'tail{i}', p, T[i])
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for n_, L_, par in (('f', F_, 'chest'), ('b', R_, 'hips')):
        for i, z in enumerate('abcd'): B(n_ + z + c, par if i == 0 else n_ + 'abcd'[i - 1] + c, L_[i] * m)
# ================================================================ body: all legs / all legs and two heaps of sand that it has to balance
if one: b.ell('chest', [0, .560, .135], [.142, .150, .158], .07); b.ell('spine', [0, .572, -.020], [.140, .130, .200], .08); b.ell('hips', [0, .586, -.180], [.130, .136, .145], .07); b.chain(['neck', 'neck', 'neck1', 'neck2'], [V(0, .580, .170), N[0], N[1], N[2], h(0, -.03, -.08)], [.105, .088, .076, .068, .072], .05)
else:
    b.ell('chest', [0, .835, .275], [.200, .232, .250], .10); b.ell('spine', [0, .845, -.020], [.198, .200, .330], .11); b.ell('hips', [0, .872, -.315], [.176, .186, .220], .09); b.chain(['neck', 'neck', 'neck1', 'neck2', 'neck3'], [V(0, .850, .330), N[0], N[1], N[2], N[3], h(0, -.03, -.09)], [.165, .132, .112, .096, .086, .090], .07)
    for (z, hh, l, w), bn in zip(PEAK, ('chest', 'hips')): b.ell(bn, [0, BY - .030, z], [w * .80, .080, l * .86], .07)
RT = by([.040, .028, .022, .018], [.062, .036, .028, .023, .016]); b.cap('hips', V(0, YB * .96, by(-.25, -.46)), T[0], by(.062, .090), RT[0], .05)
for i in range(NT): b.cap(f'tail{i}', T[i], T[i + 1], RT[i], RT[i + 1], .02)
def leg(n, P, r, kn):      # thin as reeds with thick knees
    b.cap(n + 'aR', P[0], P[1], r[0], r[1], .05); b.cap(n + 'bR', P[1], P[2], r[1], r[2], .03); b.cap(n + 'cR', P[2], P[3], r[2] * .90, r[3], .02); b.cap(n + 'dR', P[3], P[4], r[3], r[3] * 1.05, .02); b.ell(n + 'bR', P[2] + V(0, .006, .006), [r[2] * kn, r[2] * 1.35, r[2] * kn * 1.05], .02); f = P[4]; z = by(.66, .82); b.ell(n + 'dR', f + V(0, .002, -.004), V(.078, .040, .078) * z, .02)
    for sx in (-1, 1): b.ell(n + 'dR', f + V(sx * .036, -.004, .034) * z, V(.050, .034, .060) * z, .012, rot(0, sx * 14))
    b.cut(n + 'dR', f + V(0, .004, .096) * z, V(.005, .05, .034) * z, .008); return [f + V(sx * .046, .002, .086) * z for sx in (-1, 1)]
FT = leg('f', F_, by((.058, .044, .034, .029), (.086, .066, .048, .040)), by(1.32, 1.36)); BT = leg('b', R_, by((.066, .046, .034, .029), (.098, .068, .049, .040)), by(1.32, 1.36))
if not one: b.cut('spine', V(0, WY, WZ), V(.60, WRD, WRD), .016)      # the window goes right through
# ================================================================ head: the long level face of a camel, still short in the calf
c_, e_ = K._c, K._e
if one:
    e_('head', (0, .030, -.030), (.196, .186, .200), .05); e_('head', (.098, -.040, .045), (.100, .104, .122), .05); c_('head', (0, -.010, .070), (0, -.050, .260), .142, .104, .06); e_('head', (0, -.060, .325), (.086, .064, .076), .04); e_('head', (.036, -.094, .330), (.052, .046, .062), .035); c_('head', (.070, .120, .085), (.150, .100, .030), .030, .030, .04)
    b.chain('jaw', [h(0, -.115, -.01), h(0, -.134, .19)], [.108 * H, .070 * H], .05 * H); c_('jaw', (0, -.134, .19), (0, -.142, .305), .066, .050, .010); yy = ([.0, .17, .28, .42], [-.100, -.104, -.116, -.124]); K.nz = .42; np_ = (0, -.040, .325)
else:
    e_('head', (0, .020, -.045), (.166, .172, .212), .06); e_('head', (0, .095, .02), (.108, .076, .150), .06); c_('head', (0, .035, .08), (0, -.005, .28), .138, .100, .06); c_('head', (0, -.005, .28), (0, -.040, .44), .100, .082, .05); e_('head', (.082, -.065, .06), (.074, .108, .126), .05); c_('head', (.074, .122, .100), (.142, .102, .036), .031, .034, .04); e_('head', (0, -.034, .490), (.070, .050, .062), .04); e_('head', (.031, -.082, .475), (.050, .052, .074), .04)
    b.chain('jaw', [h(0, -.108, -.02), h(0, -.130, .24)], [.108 * H, .064 * H], .06 * H); c_('jaw', (0, -.130, .24), (0, -.144, .430), .059, .044, .008); e_('jaw', (0, -.156, .465), (.044, .030, .054), .018); yy = ([.0, .24, .36, .46, .56], [-.084, -.092, -.108, -.122, -.126]); K.nz = .56; np_ = (0, -.026, .485)
K.my = lambda P: K.hc[1] + H * np.interp((P[:, 2] - K.hc[2]) / H, *yy); K.freeze(); p, n = K.hit(h(*np_), V(.80, .10, .60), .5); NOS = tuple((p - K.hc) / H); xn = unit(np.cross(V(0, 1, .55), n)); NR = np.stack([xn, unit(np.cross(n, xn)), n], 1); b.cut('head', p, V(.0080, .026, .016) * H, .008 * H, NR); K.freeze()
EZ = by(.138, .110); ED = unit(by(V(.78, .06, .62), V(.84, .06, .54))); p, n = K.hit(h(0, by(.040, .062), by(.080, .140)), ED, .5); EO = (p - K.hc) / H; print('eye', EO.round(3), n.round(2)); b.cut('head', h(*(EO + ED * .014)), V(1.04, .26, .92) * EZ * H, .034 * H, align(ED)); b.ell('head', h(*(EO - ED * EZ * .42)), V(1.06, .46, .93) * EZ * H, .013 * H, align(ED)); K.freeze()
EYES['proud'] = by([(-1.00, -.10), (-.66, .36), (-.06, .56), (.54, .50), (1.00, .10), (.80, -.40), (.32, -.74), (-.24, -.78), (-.76, -.54)], [(-1.00, -.18), (-.64, .26), (-.06, .45), (.50, .41), (1.00, .08), (.78, -.34), (.30, -.68), (-.22, -.74), (-.74, -.54)])
K.look('proud', at=tuple(EO - ED * .004), look=tuple(ED), size=EZ, top='#1a0c06', low='#8a4f22', tilt=by(-10, -5), lid=by(.015, .022), slit=.56, tall=.60, iris=(.0, -.10, .80), glow=.12, lash=by('#5a3226', '#2a1022'), pupil='#070303'); D0 = K.dec[-1]; D0['paint'] = dict(lash=by('#5a3226', '#2a1022'), edge=.055)
_cut('def lid(', 'lid([(-1.04')
if not one: lid([(-1.04, -.28), (-.70, -.56), (-.16, -.74), (.38, -.76), (.94, -.34)], 1.20, .009); lid([(-1.06, .10), (-.62, .54), (-.02, .78), (.56, .70), (1.04, .28)], 1.10, .012)
E0, E1, E2 = [h(*q) for q in by(((.120, .135, -.060), (.205, .205, -.105), (.262, .262, -.120)), ((.112, .132, -.085), (.182, .210, -.125), (.224, .268, -.142)))]; ew = by(1.15, 1.); eu = unit(V(.35, -.10, .93)); b.slab('head', E0, E1, .036 * ew * H, .046 * ew * H, eu, .42, .02 * H); b.slab('head', E1, E2, .046 * ew * H, .016 * H, eu, .42, .008 * H); b.cut('head', lerp(E0, E1, .96) + eu * .022 * H, V(.022, .050, .014) * ew * H, .010 * H, align(V(.045, .070, -.025))); K.freeze()
K.pal('nail', by(['#8a5a48', '#c99470', '#f0d2a4'], ['#5a2748', '#b5503c', '#f0a24a', '#ffe0a0']), rough=.5)
for bn, Q in (('fdR', FT), ('bdR', BT)):
    for q in Q: K.ball(q + V(0, -.002, -.004), by(.016, .021), 'nail', bn, sq=(1.05, .85, 1.0))
# ================================================================ wool: where the mountains will be there are two tufts of snow / a crown and the first beard
r_g = np.random.default_rng(4); NW = [0]; K.pal('wool', ['#b89ab4', '#e6d6ea', '#fbf8fd', '#ffffff'], rough=.72); _cut('def wool(', 'from fairykit import pelt')
from fairykit import pelt
for i, c_ in enumerate((['#c3a8bf', '#e0d0e3', '#f6f1f9'], ['#d3bfd0', '#efe6f2', '#fefcff'], ['#d0ae98', '#edd9cc', '#faf2ea'])): K.pal(f'hr{i}', c_, glow=(.0, .06), rough=.92)
_tn = lambda P, N: np.array(['hr0', 'hr1', 'hr2'])[np.clip(np.searchsorted([.44, .72], .5 + 1.3 * (noise3(P, 13., 2) - .5) + .8 * (noise3(P, 90., 1) - .5)), 0, 2)]; _bn = lambda P, N: ek.bone_at(K, P); U3 = lambda v: v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9)
def _eyefree(P):
    A = abx(P); ok = np.ones(len(P), bool)
    for e in K.dec: d = A - e['o']; ok &= ~((np.hypot(d @ e['u'], d @ e['v']) < e['z'] * 1.35) & (np.abs(d @ e['d']) < .12))
    return ok
_top = lambda P, N: (np.hypot(hq(P)[:, 0] * 1.15, (hq(P)[:, 2] + .06) * .80) < by(.140, .175)) & (N[:, 1] > .10) & (hq(P)[:, 1] > .05) & _eyefree(P)
def _whirl(P, N): q = hq(P); x = np.sign(P[:, 0]) * q[:, 0]; z = q[:, 2] + .10; return U3(np.c_[x * 1.1, np.full(len(P), -.02), z]) + V(0, 0, .10) + np.c_[-z, 0 * z, x] * .45
pelt(K, h(0, -.05, -.40), h(.34, .38, .32), _top, _whirl, by(.058, .088), by(.0092, .0110), _bn, _tn, lift=by(.55, .28), width=.10, sag=by(.10, .25), m=5, sway=.34, n0=70000, name='crown')
if one:      # where the mountains will be stand two puffs of snow: long and upright in the middle, short at the edge, the tips lean together
    ZC = ((.145, .100), (-.165, .086)); _rr = lambda P: np.min([np.hypot(P[:, 0], P[:, 2] - z) / r for z, r in ZC], 0); _zc = lambda P: np.where(np.abs(P[:, 2] - ZC[0][0]) < np.abs(P[:, 2] - ZC[1][0]), ZC[0][0], ZC[1][0])
    pelt(K, (0, .45, -.30), (.13, .80, .27), lambda P, N: (_rr(P) < 1 + .25 * (noise3(P, 24., 2) - .5)) & (N[:, 1] > .25), lambda P, N: np.c_[-P[:, 0], np.full(len(P), .02), _zc(P) - P[:, 2] - .03], lambda P, N: lerp(.128, .046, np.clip(_rr(P), 0, 1) ** 1.3), .0088, _bn, _tn, lift=2.1, width=.085, sag=.0, m=5, sway=.5, n0=90000, name='puffs')
else:      # the first beard, under the neck and down the chest
    NC = catmull([V(0, .87, .33)] + N + [h(0, -.03, -.09)], 25); _tc = np.gradient(NC, axis=0); _tc /= np.linalg.norm(_tc, axis=1, keepdims=True); _uc = np.cross(_tc, V(1, 0, 0)); _uc = np.where((_uc[:, 2] - .5 * _uc[:, 1] > 0)[:, None], _uc, -_uc)
    def _beard(P): j = cKDTree(NC).query(abx(P) * V(0, 1, 1))[1]; f = (P - NC[j]) * V(0, 1, 1); f = (f * _uc[j]).sum(1) / (np.linalg.norm(P - NC[j], axis=1) + 1e-9); return smooth(.10, .75, f + .5 * (noise3(P, 15., 2) - .5)) * smooth(.10, .22, j / 24) * smooth(.97, .88, j / 24), j / 24
    from scipy.spatial import cKDTree
    pelt(K, (0, .62, .25), (.26, 1.50, 1.05), lambda P, N: (_beard(P)[0] > .12) & _eyefree(P), lambda P, N: np.c_[np.sign(P[:, 0]) * .05, -np.ones(len(P)), np.full(len(P), .03)], lambda P, N: lerp(.050, .150, _beard(P)[0]), .0125, _bn, _tn, lift=.13, width=.085, sag=.10, m=5, sway=.18, n0=150000, name='beard')
q = T[-1]
for i in range(by(5, 7)): a = i / by(5, 7) * 6.283; d_ = V(np.sin(a), 0, np.cos(a)); wool(q + V(0, .015, 0) + d_ * .008, d_, V(d_[0] * .15, -1, d_[2] * .15), by(.085, .140) * r_g.uniform(.85, 1.15), by(.017, .021), f'tail{NT - 1}', .006, r_g.uniform(-1, 1), False)
K.pal('whisk', ['#8a5a40', '#d9b48a', '#fbeed6'], rough=.7); wk = np.random.default_rng(12)
for i in range(by(5, 8)): p, n = K.hit(h(0, -.058 - .012 * (i % 3), MZ[1] - .14 + .013 * i), V(1, -.05, .12 * (i % 2)), .5); l = wk.uniform(.045, .080) * H; d = unit(n + V(0, -.35, .25)); K.hard2([p - n * .003, p + d * l * .5, p + d * l + V(0, -l * .22, 0)], [.0019, .0014, .0003], 'whisk', 'head', n=6, seg=4)
# ================================================================ the hourglass
_cut("K.pal('grain'", 'for i in range(6):\n    a = i / 6'); K.pal('band', ['#7a3052', '#c86a42', '#f0a24a', '#ffd88a'], rough=.5); K.pal('fall', ['#f59f2c', '#ffcb58', '#fff0b4', '#ffcb58', '#e07a28'], glow=(.30, .55), rough=.7); K.pal('heap', ['#a8481e', '#e08a2a', '#ffc24e', '#ffe9a0'], glow=(.06, .25), rough=.75)
def rim(c0, rad, th, n=30):
    """A hoop of stone that lies on the flank round the window."""
    a = np.linspace(0, 6.283, n + 1); return [K.hit(V(0, c0[1] + np.cos(q) * rad, c0[2] + np.sin(q) * rad), V(1, 0, 0), .6)[0] + V(th * .25, 0, 0) for q in a]
if one:
    WC, wn = K.hit(V(0, WY, WZ), V(1, 0, 0), .5); fz = unit(V(0, 0, 1) - wn * wn[2]); WR = np.stack([fz, np.cross(wn, fz), wn], 1); K.hard2(rim(WC, WRD * 1.10, .009), [.0088 + .0022 * np.sin(i * 2.6) for i in range(31)], 'band', 'spine', n=60, seg=7)
    c0 = V(0, .775, .120); B('veil0', 'chest', c0)      # three grains have started on their way from one tuft to the other, and have stopped to think
    for i, f in enumerate((.12, .45, .80)): grain(lerp(V(0, .800, .130), V(0, .760, -.140), f) + V(.012 * (-1) ** i, .055 * np.sin(f * 3.14), 0), (.017, .013, .010)[i], 'veil0')
    PW = tuple(WC + wn * .02)
else:
    K.hard2(rim(V(0, WY, WZ), WRD * 1.22, .014), [.0155 + .0040 * np.sin(i * 2.6) for i in range(31)], 'band', 'spine', n=64, seg=8)
    y1 = WY + WRD * .96; y0 = WY - WRD * .92; K.hard2([V(0, y1 + .02, WZ), V(.002, lerp(y1, y0, .3), WZ), V(-.001, lerp(y1, y0, .7), WZ), V(0, y0, WZ)], [.016, .0095, .0080, .0095], 'fall', 'spine', mirror=False, n=14, seg=7); K.hard2([V(0, y0 + q, WZ) for q in (-.020, .004, .022, .046)], [.070, .056, .030, .003], 'heap', 'spine', mirror=False, n=10, seg=12); PW = (0., WY, WZ)
    for sx in (-1, 1):
        for i in range(4): a = i * 1.57 + .5; grain(V(sx * (.24 + .02 * (i % 2)), WY + np.cos(a) * .055, WZ + np.sin(a) * .055), .010 - .001 * i, 'spine')
    # the humps: two heaps of sand. One slides forward, one slides back, and it has to run after both of them
    LEAN = (.34, -.42); SX = (.10, -.13)
    def dune2(P, k):
        zc, hh, l, w = PEAK[k]; y = np.clip(P[:, 1] - BY, 0, hh); x, z = (P[:, 0] - SX[k] * y / hh * .8) / w, (P[:, 2] - zc - LEAN[k] * y) / l; r_ = np.hypot(x, z); a = np.degrees(np.arctan2(x, z)) + 26 * r_; E_ = np.array([-180., -105., -25., 48., 128., 180. + 0.]) + 8 * k; i = np.clip(np.searchsorted(E_, a) - 1, 0, 4); t = np.clip((a - E_[i]) / (E_[i + 1] - E_[i]), 0, 1); tr = np.minimum(t, 1 - t) * 2; b_ = np.sin(tr * np.pi / 2); return hh * (1 - np.clip(r_ * (.88 + .50 * b_), 0, 1.6) ** 1.05), np.where(t < .5, 1., -1.) * smooth(.0, .10, tr), r_
    def dsdf(k):
        def fn(P): tp, sd, r_ = dune2(P, k); y = P[:, 1] - BY; rp = .0026 * np.sin(y * 6.283 / .024 + 7 * noise3(P, 6., 2)); return np.maximum((y - tp + .10 * np.clip(r_ - 1., 0, 1)) * .50 - rp, BY - .13 - P[:, 1])
        return fn
    def dpaint(k):
        def fn(P, N): tp, sd, r_ = dune2(P, k); y = (P[:, 1] - BY) / PEAK[k][1]; rp = np.sin((P[:, 1] - BY) * 6.283 / .024 + 7 * noise3(P, 6., 2)); f = noise3(P, 150., 1) - .5; v = np.clip(.48 + .20 * sd + .13 * rp + .24 * y + .16 * f + .24 * (noise3(P, 5., 2) - .5), 0, 1); c = ramp(['#8a3550', '#cf5f2e', '#f0a03c', '#ffd070', '#fff0c0'], v); sn = smooth(.80, .90, y + .08 * (noise3(P, 16., 2) - .5)); c = mix(c, X('#fbf6ff'), sn); return c, .0010 * rp * (1 - sn), np.full(len(P), .80), c * (.05 + .22 * smooth(.35, 1.05, y) * (1 - sn))[:, None]
        return fn
    def heapsolid(fn, lo, hi, bone, paint, tris):
        r = QK or (.0105 if DR else .0062); lo, hi = V(*lo), V(*hi); n = np.ceil((hi - lo) / r).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * r for i in range(3)], indexing='ij'), -1).reshape(-1, 3); v, f, _, _ = marching_cubes(np.pad(fn(g).reshape(n), 1, constant_values=.05), 0.); v = (v - 1) * r + lo; K.stone(v, f, bone, paint, tris, ang=26., keep=False)
    for k, bn in enumerate(('chest', 'hips')): zc, hh, l, w = PEAK[k]; heapsolid(dsdf(k), (-w * 1.15, BY - .15, zc - l * 1.25), (w * 1.15, BY + hh * 1.05, zc + l * 1.25), bn, dpaint(k), 7000)
    for k in (0, 1): zc, hh, l, w = PEAK[k]; B(f'veil{k}', ('chest', 'hips')[k], V(SX[k], BY + hh, zc + LEAN[k] * hh)); [grain(V(SX[k] * (1 + .5 * f), BY + hh + .03 + .10 * f, zc + LEAN[k] * hh * (1 + .55 * f)) + V(.03 * np.sin(i * 2.4), 0, .03 * np.cos(i * 2.4)), .015 - .007 * f, f'veil{k}') for i, f in enumerate(np.linspace(0, 1, 6))]
    _cut('def hash3(', 'for i, (x, y, z, Rt'); B('orb0', 'root', V(-.52, .98, .10)); table((-.52, .98, .10), .125, .155, 'orb0', 5, (7, -9), .0)      # the first piece of desert that forgot to fall
# ================================================================ coat, pose
K.keep = lambda q: smooth(-.24, -.02, q[:, 2]) * smooth(-.46, -.30, q[:, 1])
K.coat(by('#edbd8c', '#dd8a56'), by('#f6d2a4', '#f0b080'), by('#fbe6c4', '#b0584a'), 'plain', .040, .8, tone=.10, rough=.80, marks=[K.m_head(by('#fff0d8', '#ffe2c2'), (0, -.08, MZ[1] - .10), (.16, .13, .17), .85), K.m_head(by('#dda070', '#cf7a4c'), (0, .110, .16), (.06, .10, .22), .55), K.m_head(by('#d9a274', '#b05c3c'), tuple(EO), tuple(V(1.2, 1., 1.2) * EZ), .5), K.m_head(by('#b87a60', '#6a3040'), tuple((lerp(E0, E1, .96) + eu * .012 * H - HC_) / H), (.034, .060, .040), .6)])
P_ = by(dict(hips=[0, .03, .02], chest=[-.03, -.04, 0], neck=[-.05, .08, 0], neck1=[-.02, .08, 0], neck2=[.02, .08, 0], head=[.02, .10, .12], tail0=[-.5, .2, 0], tail1=[-.3, .2, 0], faR=[-.42, 0, -.05], fbR=[.62, 0, 0], fcR=[.30, 0, 0], faL=[.10, 0, -.10], fbL=[.02, 0, 0], fdL=[-.10, 0, 0], baR=[.08, 0, -.06], bdR=[-.08, 0, 0], baL=[-.16, 0, .05], bdL=[.14, 0, 0]),
         dict(hips=[0, .03, .03], spine=[0, .02, -.02], chest=[.02, .02, -.03], neck=[-.02, -.05, 0], neck1=[-.02, -.05, 0], neck2=[.02, -.05, 0], neck3=[.03, -.05, 0], head=[-.02, -.06, .08], tail0=[-.35, .15, 0], tail1=[-.25, .15, 0], faR=[-.26, 0, 0], fcR=[.12, 0, 0], fdR=[.12, 0, 0], baR=[.14, 0, 0], bdR=[-.14, 0, 0], faL=[.20, 0, 0], fbL=[.10, 0, 0], fdL=[-.24, 0, 0], baL=[-.24, 0, 0], bcL=[.06, 0, 0], bdL=[.16, 0, 0]))
K.pose = P_; print('hard tris', sum(len(q[0][1]) * (1 + bool(q[3])) for q in K.parts), 'parts', len(K.parts))
from wonder import wonder
wonder(K, trace='dust', power=tuple(PW), reach=by(.10, .22))
