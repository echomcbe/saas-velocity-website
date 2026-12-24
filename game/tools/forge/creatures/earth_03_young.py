"""The two young stages of PANGODA (earth_03), made with its own tools. AGE=1: Pangolet. AGE=2: Pangotile.
The mark that grows up: the lamp and the house. In the first stage the lamp burns in the rolled-up tail and nobody lives there yet. In the second the light has moved into the belly and the first
mouse stands in it with a suitcase. In the grown one the whole family has supper. With it grow the loose tiles (one, worn as a hat; three; nine) and the coat (a pine cone, a coat hung the
wrong way with one crooked roof, five roofs in the air)."""
import os, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]
_s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'earth_03.py')).read(); _cut = lambda a, z: exec(compile(_s[_s.index(a):_s.index(z, _s.index(a))], 'earth_03.py', 'exec'), globals())
_cut('import sys, os', "K = Roof('earth_03')")      # eye, stone painter
AGE = int(os.environ.get('AGE', 1)); one = AGE == 1; by = lambda a, c: a if one else c
hero.eye_paint = lambda x, y, shape, **k: alive(*lamp_eye(x, y, shape, **k), x, y, iris=by((.02, .00, .80), (-.06, .02, .74)), pupil=(by(.52, .44), by(.60, .54)), calm=1, edge=.07)
class Young(Roof):
    def _skin(s, P, N):
        c, h, r, e = super(Roof, s)._skin(P, N); A = abx(P); q = hq(P); hd = smooth(-.40, -.28, q[:, 2]) * (A[:, 1] > HC_[1] - .30 * H); g = noise3(P, 60., 2) - .5; w = noise3(P, 9., 3) - .5; c = c * (1 + .10 * g + .10 * w)[:, None]; r = r * 0 + .62; h = h * .4 + .0008 * g
        # small soft stone scales on the cheek and the brow
        ck = hd * smooth(.36, .22, q[:, 2]) * smooth(-.38, -.24, q[:, 1]); l2, i2, d2 = cracks(A * V(1., 1.25, .85), .0185, 11, .22, .13); dm = smooth(.02, .55, d2); c = mix(c, c * .62 + mix(X('#8fcdb0'), X('#f4fbe6'), i2) * .38, ck * .7); c = c * (1 + ck * (.09 * dm - .05))[:, None]; h = h + ck * .0016 * dm
        c, h, r = ek.eyeskin(c, h, r, A, N, q, EO, ED, hd, by(.0090, .0135), by(('#2f7a62', '#58a888'), ('#0f4a3d', '#1f7a62')), by(('#a9dcbc', '#dff3d4'), ('#5cb592', '#a8dcbc')), by('#2a5f50', '#0a3329'), size=V(1.25, 1.05, 1.25) * EZ, u0=(1.10 * EZ, 1.02 * EZ), folds=by((1.12,), (1.08, 1.32)), deep=by(.0018, .0030), reach=by((1.30, .95), (1.50, 1.05)), rough=.86)
        dn = np.linalg.norm((q - V(*NOS)) / V(.018, .013, .020), axis=1); c = c * lerp(.35, 1., smooth(.8, 1.25, dn))[:, None]
        dy = (P[:, 1] - s.my(P)) / s.H; on = smooth(MZ[0], MZ[0] + .03, q[:, 2]) * smooth(MZ[1] + .02, MZ[1], q[:, 2]); ln = np.exp(-(dy / .0062) ** 2) * on; c = mix(c, X(by('#8a3f4a', '#123530')), ln * .85); h = h - .003 * ln
        if one:      # a light burns inside the cone: the skin between the scales glows, warm at the back and fading to the front
            u = (1 - hd) * smooth(.14, .24, P[:, 1]) * smooth(.15, .07, P[:, 2]) * smooth(.06, .02, np.abs(field(CORE, P))); f_ = u * (.45 + .55 * smooth(.10, -.30, P[:, 2])) * (.75 + .5 * w); c = mix(c, mix(X('#d8701c'), X('#ffcf6a'), np.clip(.5 + w, 0, 1)), u); e = e + X('#ff9a2a') * (f_ * .85)[:, None]
        else:        # a paper lantern with bamboo hoops, brightest where the visitor stands
            ph = np.arctan2(A[:, 0], P[:, 2] + .04); m = smooth(.012, .004, field(CORE, P)) * smooth(-.30, -.24, P[:, 2]) * (1 - smooth(.625, .665, P[:, 1] + .10 * w + .030 * np.abs(np.sin(ph * 5.)))); k = ((P[:, 1] - .115) / .0525); rb = np.abs((k % 1) - .5) * 2; hoop = smooth(.80, .97, rb); gl = np.exp(-((P[:, 1] - .43) / .22) ** 2) * np.exp(-(P[:, 0] / .16) ** 2)
            cp = mix(mix(X('#b04a10'), X('#ffab32'), smooth(.0, .55, gl)), X('#ffe79c'), smooth(.55, 1., gl + .25 * w)); ro = smooth(.85, 1.45, ph); cp = mix(cp, X('#0f4a3e'), ro * .85) * (1 - .45 * hoop * (1 - ro))[:, None]; c = mix(c, cp, m); e = e * (1 - m)[:, None] + cp * (m * (1 - ro) * (.16 + .80 * gl) * (1 - .6 * hoop))[:, None]; h = h * (1 - m) + .0045 * (1 - rb) * m * (1 - ro)
        if not one:      # every limb and the throat in small overlapping scales, light at the rim, that fade into bare skin at hands and feet
            lm = np.maximum(smooth(.004, .014, field(CORE, P)), smooth(.63, .68, P[:, 1])) * (1 - hd) * smooth(TS - .02, TS + .04, P[:, 2]); bare = np.clip(np.maximum(smooth(.150, .060, A[:, 1] + .05 * w) * (A[:, 0] > .05), smooth(.02, .15, (A - F_[1]) @ unit(F_[2] - F_[1]) + .05 * w) * (A[:, 2] > .13) * (A[:, 1] > .55) * (A[:, 1] < .75)), 0, 1); l3, i3, d3 = cracks(A * V(1., .72, 1.), .034, 31, .22, .12); base = mix(mix(X('#1f6a56'), X('#6fbf98'), np.clip(.35 + .5 * i3 + .5 * w + .55 * bare, 0, 1)), X('#d4efd0'), np.clip(.95 * bare + .5 * smooth(.66, .80, A[:, 1]) * (P[:, 2] > 0), 0, 1)); base = mix(base, X('#e9d58c'), smooth(.42, .22, d3) * smooth(.10, .22, d3) * .35 * (1 - bare)); c = mix(c, base * (1 - .42 * l3 * (1 - .5 * bare))[:, None], lm * (1 - m)); h = h + lm * (.0040 * smooth(.02, .5, d3) - .0014 * l3) * (1 - .6 * bare)
        t = smooth(TS + .01, TS - .03, P[:, 2]) * (1 - smooth(.02, .05, field(FULL, P))); rb = np.abs((np.linalg.norm(P - V(0, SC[1], SC[2]), axis=1) / .022 % 1) - .5) * 2; ct = mix(X('#ffc65a'), X('#c8661a'), smooth(-.5, .8, N[:, 1])); c = mix(c, ct, t); e = e * (1 - t)[:, None] + ct * (t * .42 * smooth(.6, -.3, N[:, 1]))[:, None]
        return c, h, r, e
K = Young(f'earth_03_s{AGE}'); b = K.b; B = b.bone; K.shade = (.45, .62, .56); K.alive = .35
if one: H = K.H = .62; HC_ = V(0, .365, .300); N = [V(0, .300, .130), V(0, .325, .205)]; T = [V(0, .315, -.300), V(0, .350, -.420), V(0, .470, -.495), V(0, .625, -.505)]; F_ = [V(.115, .215, .105), V(.140, .145, .100), V(.130, .080, .125), V(.130, .035, .140)]; R_ = [V(.115, .215, -.185), V(.145, .150, -.150), V(.135, .085, -.200), V(.135, .035, -.185)]; NT = 4; TS = -.30
else: H = K.H = .70; HC_ = V(0, 1.075, .170); N = [V(0, .855, .030), V(0, .955, .080)]; T = [V(0, .420, -.190), V(0, .340, -.340), V(0, .245, -.500), V(0, .160, -.660), V(0, .095, -.820), V(0, .060, -.980), V(0, .055, -1.110)]; F_ = [V(.108, .765, .050), V(.215, .655, .110), V(.128, .640, .240), V(.082, .655, .282)]; R_ = [V(.092, .290, .015), V(.152, .200, .110), V(.135, .085, .070), V(.135, .040, .110)]; NT = 7; TS = -.22
K.S, K.L, K.G, K.leg = by((.6, .5, .12, .2), (.7, .3, .2, .35)); K.nk = N; K.nb = N[0]; K.hc = HC_; h = K.h; hq = lambda P: (abx(P) - HC_) / H; K.tail = T; K.fr, K.bk = F_, R_
B('root', None, [0, 0, 0]); B('hips', 'root', by([0, .290, -.180], [0, .345, -.045])); B('spine', 'hips', by([0, .310, -.040], [0, .500, -.040])); B('chest', 'spine', by([0, .300, .080], [0, .700, -.005])); B('neck', 'chest', N[0]); B('head', 'neck', h(0, -.06, -.12)); B('jaw', 'head', h(0, -.10, .04)); p = 'hips'
for i in range(NT): p = B(f'tail{i}', p, T[i])
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
# ================================================================ body: a cone on four stubs / a thin lantern that has shot up too fast
if one: b.ell('hips', [0, .290, -.190], [.176, .172, .165], .09); b.ell('spine', [0, .312, -.050], [.196, .196, .210], .09); b.ell('chest', [0, .292, .085], [.160, .160, .150], .09); b.chain(['neck', 'neck', 'neck'], [V(0, .29, .10), N[0], N[1], h(0, -.03, -.08)], [.130, .118, .108, .100], .06)
else: b.ell('hips', [0, .345, -.045], [.172, .165, .168], .08); b.ell('spine', [0, .505, -.040], [.178, .195, .172], .09); b.ell('chest', [0, .705, -.002], [.142, .165, .136], .09); b.chain(['neck', 'neck', 'neck'], [V(0, .80, .015), N[0], N[1], h(0, -.05, -.08)], [.092, .076, .070, .078], .06)
K.freeze(); CORE = K.base; RT = by([.085, .058, .046, .038], [.066, .054, .046, .039, .033, .029, .027]); b.cap('hips', V(0, by(.29, .38), by(-.22, -.12)), T[0], by(.120, .100), RT[0], .06)
for i in range(NT - 1): b.cap(f'tail{i}', T[i], T[i + 1], RT[i], RT[i + 1], .04)
# the end of the tail is rolled up, and in the middle of the roll burns the lamp
RS, DS, AM = by((.128, .0126, 8.6), (.128, .0106, 9.6)); SC = T[-1] + (V(0, .02, RS) if one else V(0, RS, 0)); spiral = (lambda a: SC + V(0, np.sin(a), -np.cos(a)) * (RS - DS * a)) if one else (lambda a: SC + V(0, -np.cos(a), -np.sin(a)) * (RS - DS * a)); SA = np.linspace(0, AM, 36)
for i in range(35): b.cap(f'tail{NT - 1}', T[-1] if i == 0 else spiral(SA[i]), spiral(SA[i + 1]), lerp(RT[-1], .011, SA[i] / AM), lerp(RT[-1], .011, SA[i + 1] / AM), .010 if i < 2 else .002)
# ================================================================ head: a drop with a long bent nose
c_, e_ = K._c, K._e
if one:
    e_('head', (0, .030, -.035), (.222, .212, .218), .05); e_('head', (.092, -.045, .060), (.116, .110, .128), .06); SN = [(0, -.015, .10), (0, -.060, .24), (0, -.098, .37), (0, -.100, .480)]; rr = ((.142, .098), (.098, .066), (.066, .046)); e_('head', (0, -.092, .505), (.050, .042, .036), .012); NOS = (.024, -.084, .532); yy = [-.085, -.095, -.135, -.155, -.150]
else:
    e_('head', (0, .020, -.030), (.178, .176, .200), .05); e_('head', (.080, -.045, .070), (.096, .092, .120), .06); SN = [(0, -.005, .10), (0, -.040, .24), (0, -.095, .37), (0, -.160, .485)]; rr = ((.126, .090), (.090, .062), (.062, .042)); e_('head', (0, -.172, .510), (.042, .035, .033), .014); NOS = (.021, -.166, .535); yy = [-.075, -.088, -.118, -.170, -.195]
for i, (r0, r1) in enumerate(rr): c_('head', SN[i], SN[i + 1], r0, r1, .05)
b.chain('jaw', [h(0, -.108, .04), h(0, by(-.112, -.128), .22)], [.068 * H, .046 * H], .05 * H); c_('jaw', (0, by(-.112, -.128), .22), (0, yy[3] - by(.006, .028), by(.375, .400)), by(.052, .042), by(.030, .022), by(.012, .005))
MZ = by((.20, .44), (.265, .450)); K.my = lambda P: K.hc[1] + H * np.interp((P[:, 2] - K.hc[2]) / H, [.10, .20, .33, .44, .52], yy); K.nz = .50; K.freeze()
EZ = by(.128, .104); ED = unit(by(V(.76, .10, .64), V(.74, .08, .66))); p, n = K.hit(h(0, by(.035, .030), by(.130, .150)), ED, .5); EO = (p - K.hc) / H; print('eye', EO.round(3)); b.cut('head', h(*(EO + ED * .014)), V(1.13, .28, 1.08) * EZ * H, .034 * H, align(ED)); b.ell('head', h(*(EO - ED * EZ * .48)), V(1.17, .53, 1.10) * EZ * H, .013 * H, align(ED)); K.freeze()
EYES['lamp'] = by([(-1.00, -.02), (-.68, .44), (-.06, .64), (.56, .54), (1.00, .06), (.82, -.44), (.32, -.80), (-.26, -.82), (-.78, -.52)], [(-1.02, .12), (-.66, .46), (-.06, .52), (.54, .34), (1.00, -.06), (.82, -.46), (.34, -.78), (-.24, -.80), (-.76, -.46)])
K.look('lamp', at=tuple(EO - ED * .004), look=tuple(ED), size=EZ, tilt=by(-4, -14), lid=by(.015, .020), lash=by('#143f36', '#06201c')); D0 = K.dec[-1]; D0['paint'] = dict(lash=by('#143f36', '#06201c'), edge=.06); b.cut('head', h(*NOS), V(.010, .009, .014) * H, .005 * H, rot(0, 24, 20)); K.freeze()
# ================================================================ limbs
FT = []
if one:
    for nm, J, r_ in (('f', F_, (.074, .060, .052)), ('b', R_, (.086, .066, .056))):
        b.cap(nm + 'aR', J[0], J[1], r_[0], r_[1], .05); b.cap(nm + 'bR', J[1], J[2], r_[1], r_[2], .03); b.ell(nm + 'cR', V(J[3][0], .034, J[3][2] + .006), [.062, .036, .068], .025)
        for a in (-.62, 0, .62): d = V(np.sin(a + .1), 0, np.cos(a + .1)); FT.append((V(J[3][0], .026, J[3][2] + .006) + d * V(.050, 0, .056), d, nm + 'cR', by(1., 1.)))
else:
    b.ell('chest', F_[0] + V(-.004, 0, .002), [.064, .066, .066], .035); b.cap('faR', F_[0], F_[1], .048, .034, .03); b.cap('fbR', F_[1], F_[2], .035, .025, .02); b.ell('fbR', lerp(F_[1], F_[2], .30), [.038, .038, .054], .02, align(F_[2] - F_[1])[:, [0, 2, 1]]); b.ell('fcR', lerp(F_[2], F_[3], .55), [.034, .036, .046], .014, align(F_[3] - F_[2])[:, [0, 2, 1]])
    b.cap('baR', R_[0], R_[1], .086, .064, .05); b.cap('bbR', R_[1], R_[2], .062, .048, .04); b.ell('bcR', V(.138, .042, .118), [.070, .042, .108], .03, rot(0, 12))
    for a in (-.55, 0, .55): d = V(np.sin(a + .2), 0, np.cos(a + .2)); q = V(.138, .032, .124) + d * V(.056, 0, .090); b.ell('bcR', q, [.025, .027, .029], .010, rot(0, np.degrees(a))); FT.append((q, d, 'bcR', 1.))
K.freeze(); FULL = K.base; _cut('def hitA(', '# ====')
# ================================================================ scales
_cut("for nm, c in (('t0'", 'VT, VW ='); _cut('VT, VW =', '# ---- five roofs'); OPEN = np.radians(132); _cut('def tier(', "E1 = tier(")
if one:      # a green young cone: soft jade that turns to honey at the tips
    for nm, c in (('t0', ['#1c5a48', '#3f9474', '#86c79a', '#d9d08a']), ('t1', ['#22604a', '#4a9e76', '#97cf97', '#e6c878']), ('t2', ['#1c5650', '#3c8c80', '#7fbfa8', '#cfd094'])): K.pal(nm, c, rim='#ffd27a', rough=.6); K.pals[nm].update(tile=1, edge_glow=.10)
    K.pal('e0', ['#22604a', '#4a9e76', '#a4d49a', '#f0cc7c'], rim='#ffd27a', rough=.6); K.pals['e0'].update(tile=1, edge_glow=.2); K.pal('e1', ['#1c5a48', '#3f9474', '#86c79a', '#e6c878'], rim='#ffd27a', rough=.6); K.pals['e1'].update(tile=1, edge_glow=.2)
g_ = np.random.default_rng(by(6, 21)); turn = lambda f, n, a: f * np.cos(a) + np.cross(n, f) * np.sin(a)
if one:
    rows = 7
    for i in range(rows):      # rows from the neck to the tail, each covering the one behind it like a cone
        t = i / (rows - 1); z = lerp(.120, -.310, t); o = V(0, lerp(.285, .285, t), z); m = 4.5 if i % 2 else 4; js = np.arange(5) if i % 2 == 0 else np.arange(5) + .5; am = np.radians(lerp(100, 116, np.sin(np.pi * t)))
        for j in js:
            a = min(j / m, 1.06) * am; d = V(np.sin(a), np.cos(a), lerp(.25, -.35, t)); p, n = hitA(FULL, o, d, .4); f = unit(V(0, 0, -1) - n * -n[2]); L_ = lerp(.150, .125, t) * (1.12 if j == 0 else 1.); w = np.linalg.norm((p - o)[:2]) * am / m * .64
            rooftile(p + n * .002 + f * -.02, unit(f + V(0, -.12, 0) * np.sin(a)), n, L_, max(w, .034), 'chest' if t < .3 else 'spine' if t < .68 else 'hips', False, .34, .22, j != 0, .5)
    for i, (z, y) in enumerate(((-.345, .290), (-.425, .285))):
        for a in (0, 1.15): d = V(np.sin(a), np.cos(a), 0); p, n = hitA(FULL, V(0, y - .02, z), d, .2); rooftile(p, V(0, .02 + .12 * i, -1), n, .105 - .012 * i, .044 - .006 * i, f'tail{i}', False, .20, .22, a != 0, .4)
    a = -1.0; SHAPE[0] = ES
    while a < 5.0:      # small scales over the roll
        r_ = RS - DS * max(a, 0); k = lerp(1., .55, max(a, 0) / 8.); p = spiral(max(a, 0)) if a > 0 else lerp(T[2], T[3], 1 + a * .9); n = V(0, np.sin(a), -np.cos(a)) if a > 0 else unit(V(0, -.25, -1)); f = V(0, np.cos(a), np.sin(a)) if a > 0 else unit(V(0, 1, -.15)); rooftile(p + n * .022 * k, f, n, .070 * k, .040 * k, f'tail{NT - 1}' if a > -.2 else 'tail2', False, .16, .10, False, .2); a += .050 * k / r_
    SHAPE[0] = None
else:
    for i, y in enumerate(np.linspace(.800, .300, 7)):      # every second scale has made up its own mind
        zc = np.interp(y, [.3, .5, .8], [-.045, -.040, .0]); nc = 6 if i % 2 == 0 else 6.5; js = np.arange(-6, 7) if i % 2 == 0 else np.arange(-6.5, 7)
        for j in js:
            a = j / nc * np.radians(116); o = V(np.sin(a), 0, -np.cos(a)); p, n = hitA(CORE, V(0, y, zc), o, .4); f = unit(V(0, -1, 0) + n * n[1]); wr = g_.random() < .5; an = g_.uniform(.9, 2.7) * g_.choice([-1, 1]) if wr else g_.uniform(-.10, .10); f = unit(turn(f, n, an) + n * (.16 if wr else 0)); L_ = .125 * g_.uniform(.88, 1.12); w = np.hypot(*(p - V(0, y, zc))[[0, 2]]) * np.radians(116) / nc * .64
            rooftile(p + n * (.012 if wr else .002) - f * L_ * (.30 if wr else .10), f, n, L_, max(w, .032), 'chest' if y > .62 else 'spine' if y > .42 else 'hips', wr, .20 if wr else .14, .24, False, .8)
    E1 = tier('veil0', 'hips', .400, -.045, .190, .085, .150, 9, .165, rows=((0., 46), (.45, 64)), corner=1.1, a1=np.radians(122))      # its first roof, and it hangs crooked
    for i, t in enumerate(np.linspace(0, 1, 10)):
        z = lerp(-.250, -1.030, t); y = float(np.interp(-z, [-q[2] for q in T], [q[1] for q in T])) + np.interp(t, [0, 1], [.055, .026]); wr = i in (2, 5, 6); bn = f'tail{max(0, min(NT - 2, int(np.searchsorted([-q[2] for q in T], -z) - 1)))}'; f = unit(V(0, -.35 + .25 * t, -1)); n = unit(V(0, 1, -.30)); f = unit(turn(f, n, (2.3, -1.1, 1.9)[(2, 5, 6).index(i)]) + n * .22) if wr else f
        for sx in ((0,) if t > .75 else (0, 1)): rooftile(V(sx * np.interp(t, [0, 1], [.060, .030]), y - sx * .028, z + (.03 if sx else 0)), f, unit(n + V(sx * 1.6, 0, 0)), .118 - .030 * t, np.interp(t, [0, 1], [.068, .046]), bn, False, .16, .20, bool(sx), .5)
    a = -.2; SHAPE[0] = ES; UND[0] = 'lamp0'
    while a < 8.6: r_ = RS - DS * max(a, 0); k = lerp(1., .5, max(a, 0) / 8.6); L_ = .082 * k; am = a + L_ * .42 / r_; p = spiral(max(a, 0)); n = V(0, -np.cos(am), -np.sin(am)); f = V(0, np.sin(am), -np.cos(am)); rooftile(SC + n * (r_ + .024 * k) - f * L_ * .36, f, n, L_, .070 * k, f'tail{NT - 1}', True, .0, -.06, False, .15); a += L_ * .80 / r_
    SHAPE[0] = None; UND[0] = None
# ---- the lamp in the roll
K.pal('flame', ['#ff9a2a', '#ffd070', '#fff6cc'], glow=(1.0, 1.5), rough=.5); K.ball(SC + V(0, -.004, 0), by(.026, .021), 'flame', f'tail{NT - 1}', mirror=False, sq=(1.15, 1.15, 1.15))
# ---- scales on the head
HR = V(*by((.222, .212, .218), (.206, .204, .228))) * H; HM = h(*by((0, .030, -.035), (0, .016, -.030)))
def crown(ph, a): cp, sp, ca, sa = np.cos(ph), np.sin(ph), np.cos(a), np.sin(a); d = V(sa, ca * sp, ca * cp); return HM + d * HR, unit(V(0, ca * cp, -ca * sp) * HR + V(sa * .10, -sa * .16, -sa * .10) * H), unit(d / HR)
for ri, (ph, am, nc, L_) in enumerate(by(((100, 62, 2, .120), (134, 84, 3, .130), (166, 84, 3, .120)), ((74, 50, 2, .084), (98, 66, 3, .096), (124, 80, 3, .108), (150, 88, 3, .116)))):
    js = np.arange(nc + 1) if ri % 2 == 0 else np.arange(nc) + .5
    for j in js:
        a = np.radians(j / nc * am); p, f, n = crown(np.radians(ph - 10 * np.sin(a)), a); mid = j == 0; w = HR[0] * np.radians(am) / nc * .62; q = (p + f * L_ * .7 - D0['o'])
        if np.hypot((q @ D0['u']) / D0['z'] / 1.5, (q @ D0['v']) / D0['z'] / 1.25) < 1: continue
        if one: rooftile(p, unit(f + n * .20), n, L_, w, 'head', False, .22, .24, not mid, .5)
        else:
            for sx in ((0,) if mid else (-1, 1)): m = V(sx or 1, 1, 1); wr = g_.random() < .20; f1 = unit(turn(f * m, n * m, g_.uniform(.7, 1.3) * g_.choice([-1, 1])) + n * m * .10) if wr else unit(f * m + n * m * .03); rooftile(p * m + n * m * (.006 if wr else 0), f1, n * m, L_, w, 'head', wr, .16, .16, False, .6)
if one:      # the hat: one loose tile, far too big, over one eye. The other eye looks out from under it
    p0, _, n0 = crown(np.radians(118), -.10); p1, _, n1 = crown(np.radians(42), -.52); n = unit(n0 + n1); f = unit(p1 - p0); L_ = np.linalg.norm(p1 - p0) * 1.12; B('veil0', 'head', lerp(p0, p1, .4)); SHAPE[0] = EL; UND[0] = 't0'; rooftile(p0 + n * .016 - f * .010, f, n, L_, .092, 'veil0', True, -.02, .46, False, .7); SHAPE[0] = None; UND[0] = None      # it lies on the head like a cap that is too big
# ---- the loose tiles of the second stage: three nights so far
if not one:
    SHAPE[0] = EL; UND[0] = 'lamp0'
    for i, (a, y, L_) in enumerate(((58, .93, .150), (172, .76, .125), (292, .62, .140))): a = np.radians(a); o = V(np.sin(a), 0, np.cos(a)); c = V(0, y, -.02) + o * .52; B(f'orb{i}', 'root', c); f = unit(V(np.cos(a), .30 * np.sin(i * 1.7 + .5), -np.sin(a))); n = unit(o * .75 + V(0, .75, 0) + V(*np.sin(np.array([1.3, 2.1, 3.7]) * (i + 1))) * .30); rooftile(c - f * L_ * .4, f, n, L_, L_ * .34, f'orb{i}', True, .12, .28, False, 1.)
    SHAPE[0] = None; UND[0] = None
# ================================================================ claws
K.pal('claw', by(['#6a5a48', '#a8927a', '#e8dcc0'], ['#0f1a18', '#2c4038', '#8fae90']), rough=.6)
for q, d, bn, k in FT: K.hard2([q - d * .008 + V(0, .005, 0), q + d * .020 + V(0, .004, 0), q + d * .042 - V(0, .012, 0)], [.0125, .0125, .002], 'claw', bn, flat=1.15, n=8, seg=8)
if not one:      # the picks: half grown, too heavy, so it holds them together in front of itself, tips touching
    hd = unit(F_[3] - F_[2]); o = F_[3]; ek.pick(add, [o - hd * .030, o + V(.004, .030, .030), o + V(.004, .022, .085), o + V(-.012, -.045, .125), o + V(-.040, -.120, .128)], [.018, .033, .032, .021, .002], 'fcR', rows=9, seg=6, seed=1)
    for k, (dx, L_) in enumerate(((.030, .070), (-.028, .066))): p = o + V(dx, -.006, 0); ek.pick(add, [p - hd * .02, p + V(dx * .1, .012, .026), p + V(dx * .16, -.010, .026 + L_ * .5), p + V(dx * .1, -.058, .020 + L_ * .8)], [.011, .014, .010, .001], 'fcR', rows=6, seg=6, seed=3 + k)
    # the first guest: a mouse with a suitcase, who has knocked and is waiting politely
    _cut('def cap2(', 'def scene(')
    def scene(x, y): fy = .318; s_ = .200; u, v = (x + .012) / s_, (y - fy) / s_; return np.minimum.reduce([sitting(u, v, arm=.30, ay=.40) * s_, cap2(x, y, (.060, fy + .022), (.098, fy + .022), .0185, .0185), np.maximum(np.abs(np.hypot(x - .079, y - fy - .040) - .012) - .0028, fy + .038 - y), cap2(x, y, (-.090, fy - .004), (.130, fy - .004), .0042, .0042)])
    _cut('from scipy.spatial import Delaunay', 'q = K.hit(V(.044')
# ================================================================ skin
if one: MK = [K.m_head('#fdf1dc', (0, -.06, .16), (.15, .12, .18), .8), K.m_head('#f3a9a4', (0, -.095, .42), (.10, .09, .15), .9), K.m_head('#e58a90', (0, -.092, .515), (.055, .048, .040), .5), (lambda A, N, q, P: (smooth(.115, .055, A[:, 1]) * (A[:, 0] > .05), '#f2e6c8', 0.))]
else: MK = [(lambda A, N, q, P: (smooth(.86, .97, A[:, 1]) * smooth(-.12, .02, q[:, 2]), '#dcf3d8', 0.)), K.m_head('#f3fbe4', (.05, -.05, .20), (.13, .11, .18), .8), K.m_head('#eec0b0', (0, -.125, .43), (.08, .08, .12), .8), K.m_head('#8a4a50', (0, -.172, .525), (.050, .042, .034), .3), (lambda A, N, q, P: (smooth(.03, .10, (A - F_[1]) @ unit(F_[2] - F_[1])) * (A[:, 2] > .15) * (A[:, 1] > .55) * (A[:, 1] < .74) * smooth(.012, .03, field(CORE, P)), '#cdebcd', 0.)), (lambda A, N, q, P: (smooth(.115, .055, A[:, 1]) * (A[:, 2] > -.02) * (A[:, 0] > .05), '#bfe3c4', 0.))]
K.coat(by('#8fd0ae', '#0f4a40'), by('#b4e2bf', '#1b6a58'), by('#f0f4d4', '#8fcfa8'), 'plain', .050, 1., tone=.10, rough=.6, nose=None, under=lambda A, N: 0 * A[:, 0], marks=MK)
P_ = by(dict(hips=[-.04, .06, 0], chest=[.02, -.06, 0], neck=[.02, .06, 0], head=[.02, .10, .14], tail0=[0, .10, 0], tail1=[0, .10, 0], faR=[-.35, 0, 0], fbR=[.50, 0, 0], fcR=[.25, 0, 0]), dict(spine=[.03, .02, .02], chest=[.05, .03, -.02], neck=[.08, .06, .02], head=[.10, .08, .10], veil0=[.02, 0, .11], tail0=[0, .32, 0], tail1=[0, .30, 0], tail2=[0, .26, 0], tail3=[0, .22, 0], tail4=[0, .16, 0], tail5=[0, .10, 0]))
K.pose = P_; print('tile tris', NTILE[0], 'hard tris', sum(len(q[0][1]) * (1 + bool(q[3])) for q in K.parts), 'parts', len(K.parts))
from wonder import wonder
wonder(K, trace='dust', power=tuple(SC) if one else (0., .43, .15), reach=by(.12, .22))
