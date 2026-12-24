"""The two young stages of GRANICEROS (earth_01), made with its own tools. AGE=1: Pebbleros. AGE=2: Cobbleros.
The mark that grows up: the white seam of a wishing pebble. In the calf it runs round the belly, CLOSED, a shimmer in it at most. In the second stage it has CRACKED OPEN and amber light
looks out. In the grown one it is WIDE OPEN: the stones hang apart round the light. With it grow the floating stones (one little pebble, three crooked ones, a circle of nine),
the horn (a button, a stump with a temper, a mountain) and what grows on its back (two leaves on the head, a sapling, old trees)."""
import os, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]
_s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'earth_01.py')).read(); exec(compile(_s[:_s.index("K = Hill('earth_01')")], 'earth_01.py', 'exec')); _a = _s.index('def horn('); exec(compile(_s[_a:_s.index('\nhorn(HC', _a)], 'earth_01.py', 'exec'))      # stone tools, painters, eye and horn of the grown one
AGE = int(os.environ.get('AGE', 1)); one = AGE == 1; by = lambda a, c: a if one else c
_eye = compile(_s[_s.index('def storm_eye('):_s.index('\nhero.eye_paint')].replace("np.interp(v, [-.62, -.5, .1, .46, .62], [.02, .20, .19, .13, .01]) + .02 * np.sin(v * 9)", ".40 * np.sqrt(np.clip(1 - (np.abs(v) / .62) ** 2.4, 0, 1)) + .01 * np.sin(v * 5)"), 'earth_01.py', 'exec')
if one: exec(_eye)      # the same stone in the eye, but round and wide awake
hero.eye_paint = lambda x, y, shape, **k: alive(*storm_eye(x, y, shape, **k), x, y, iris=by((.12, .10, .80), (.04, -.06, .7)), pupil=(by(.46, .25), .62), calm=.45, edge=.07)
def dots(P, f, seed, r=.22, keep=.5):
    """Round soft speckles: one point somewhere in every box of a grid, each with its own size. 0 .. 1"""
    Q = (P @ rot(23, 41, 9).T) * f + 100 + seed * 7.1; b = np.floor(Q).astype(np.int64); u = Q - b; rnd = lambda k: (((b[:, 0] * 73856093) ^ (b[:, 1] * 19349663) ^ (b[:, 2] * 83492791) ^ ((seed * 31 + k) * 7919)) * 1103 % 100003) / 100003.
    z = r * (.45 + .55 * rnd(3)); c = np.stack([.5 + (rnd(k) - .5) * (1 - 2 * r) for k in range(3)], 1); return smooth(1.15, .70, np.linalg.norm(u - c, axis=1) / z) * (rnd(4) < keep)
class Calf(Hill):
    def _skin(s, P, N):
        """A river pebble: grey with a breath of violet, fine speckles, pale underneath, and one white seam."""
        c, h, r, e = super(Hill, s)._skin(P, N); A = abx(P); q = hq(P); hd = smooth(-.42, -.26, q[:, 2]) * (A[:, 1] > HC_[1] - .34 * H); w = noise3(A, 3.4, 3) - .5; g = noise3(P, 70., 2) - .5; w2 = noise3(P, 8., 3) - .5
        v = np.clip(.47 + .34 * N[:, 1] + .55 * w + .10 * w2, 0, 1); b_ = ramp(by(['#e9e2e4', '#b4b8d2', '#878eb6', '#686f9e'], ['#c9c4d4', '#8088b4', '#4f5890', '#343b70']), v); b_ = b_ * (1 + .16 * g)[:, None]; la = np.sin((A[:, 1] * .9 + A[:, 2] * .45) * 6.283 / .115 + 7 * noise3(A, 2.6, 2)); b_ = mix(b_, b_ * V(.86, .86, .93), smooth(.35, 1., la) * .55)
        if not one: b_ = mix(b_, granite(P, N, 3)[0], .75 * smooth(.62, 1.02, A[:, 1] + .30 * w) * (1 - hd))
        dk = np.maximum(dots(P, 17., 1, .24, .5), dots(P, 31., 2, .26, .4)); lt = np.maximum(dots(P, 13., 3, .20, .42), dots(P, 27., 4, .24, .3)); b_ = mix(b_, X('#3e4470'), dk * .42); b_ = mix(b_, X('#fbf6f2'), lt * .60); k = np.clip(s.keep(A, N, q, P), 0, 1) * hd; c = mix(b_, c, k); h = h * .3 + .0010 * g + .0016 * w2; r = r * 0 + .82
        # the folds of a rhinoceros, soft as in clay
        for f_ in FOLDS: d, a_ = f_(A); l = np.exp(-(d / .0085) ** 2) * a_; c = c * (1 - .42 * l)[:, None]; h = h - .010 * l + .0045 * np.exp(-((np.abs(d) - .024) / .012) ** 2) * a_
        # the seam
        d = np.abs((P - SM) @ SN + .020 * np.sin(np.arctan2(P[:, 0], P[:, 1] - SM[1]) * 3 + .6) + .016 * w2); on = (1 - hd) * smooth(by(.08, .40), by(.12, .52), P[:, 1])
        if one:
            d1 = np.abs((P - SM) @ SN + .020 * np.sin(np.arctan2(P[:, 0], P[:, 1] - SM[1]) * 3 + .6) + .075 * facet(P, 7., 4) + .030 * facet(P, 19., 5)); wd = .0030 + .0070 * smooth(.40, .66, noise3(P, 6., 2)); m = smooth(wd + .0040, wd, d1) * on; l2, i2, _ = cracks(P, .115, 4, .4, .05); sd = l2 * (i2 > .45) * smooth(.085, .015, d1) * on * .8; m = np.maximum(m, sd); rm = smooth(.026, .006, d1) * on * (1 - m)      # one fine crack all round, jagged, with a few side cracks: the light only just shows
            c = mix(c, c * V(.62, .58, .72), rm * .55); c = mix(c, X('#ffcf86'), m); e = e + X('#ffa030') * (m * (.30 + .75 * smooth(.42, .62, noise3(P, 4., 2))))[:, None]; h = h - .008 * m - .002 * rm
        else:
            l, i, _ = cracks(A, .185, 9, .5, .034); near = smooth(.125, .04, d); l = l * near * smooth(.40, .52, i + .25 * near); wd = .024 + .026 * smooth(.35, .70, noise3(P, 3.2, 2)); m = np.maximum(smooth(wd + .010, wd, d), l) * on; rm = smooth(wd + .034, wd + .010, d) * on * (1 - m)
            for c_, R_, z_ in BRK: q3 = np.abs((P - c_) @ R_); k_ = np.linalg.norm((P - c_), axis=1) < .32; dd = np.maximum(q3[:, 0] - z_[0], q3[:, 1] - z_[1]); m = np.maximum(m, smooth(.030, .012, dd + .040 * w2 + .024 * g) * k_ * (q3[:, 2] < .14)); rm = np.maximum(rm, smooth(.060, .026, dd + .04 * w2) * k_ * (q3[:, 2] < .14) * (1 - m) * .5)
            sw = swirl(P, 6.5); lc = ramp(['#8a2c08', '#ff8a14', '#ffc04a', '#fff1bc'], np.clip(sw * .7 + .45 * m, 0, 1)); c = mix(c, X('#fff3e2'), rm * .75); c = mix(c, lc, m); e = e * (1 - m)[:, None] + lc * (m * (.55 + .5 * sw))[:, None]; e = e + X('#ff8a1c') * (rm * .12)[:, None]; h = h - .016 * m + .003 * rm
        no = np.linalg.norm((q - NO_) / V(.030, .022, .032) / by(.85, 1.), axis=1); gn = smooth(1.45, .55, no); c = mix(c, X('#33264a'), gn * .9); dy = (P[:, 1] - s.my(P)) / s.H; on = smooth(MZ[0] - .02, MZ[0] + .03, q[:, 2]) * hd; ln = np.exp(-(dy / .0080) ** 2) * on; c = mix(c, X('#2c2348'), ln * .8); h = h - .006 * ln
        c, h, r = ek.eyeskin(c, h, r, A, N, q, EO, ED, hd, by(.0085, .016), by(('#6b6c98', '#8d8fb8'), ('#2b2f60', '#454d86')), by(('#9a9fc4', '#c6cade'), ('#5b659f', '#8f9aca')), by('#4a4775', '#15173a'), size=V(1.25, .98, 1.25) * EZ, u0=(1.10 * EZ, 1.0 * EZ), folds=by((1.12,), (1.10, 1.36)), deep=by(.0018, .0032), reach=by((1.28, .95), (1.50, 1.05)), rough=.86)
        if len(SEAT): c, h, r, e = ek.seat(c, h, r, e, A if one else P * V(1, 1, 1), N, SEAT, .026, cols=MOS, dark=by('#4a4775', '#070614'), green=by(0., 1.))
        if not one:      # moss where it cannot scratch: along the spine and behind the horn
            mo = smooth(.60, .85, N[:, 1] + .55 * w2 + .35 * w) * smooth(1.00, 1.16, P[:, 1] + .12 * w2) * smooth(-.24, -.46, q[:, 2] + .10 * w2) * smooth(.24, .10, A[:, 0] + .10 * w2); c = mix(c, ramp(MOS, np.clip(.42 + .9 * g + .7 * w2, 0, 1)), mo); h = h + mo * (.004 + .008 * g); r = lerp(r, .95, mo); e = e * (1 - mo)[:, None]
        return c, h, r, e
K = Calf(f'earth_01_s{AGE}'); b = K.b; B = b.bone; K.shade = (.50, .47, .62); K.alive = .5
EYES['storm'] = by([(-1.00, -.14), (-.66, .34), (-.04, .56), (.60, .52), (1.00, .14), (.80, -.42), (.30, -.74), (-.30, -.76), (-.80, -.52)], [(-1.04, -.30), (-.62, .06), (.0, .28), (.62, .44), (1.06, .34), (.82, -.26), (.28, -.60), (-.32, -.66), (-.82, -.50)])
# ================================================================ body. The calf: a round pebble on four short posts. The second one: legs too long, shoulders too heavy, a back that has not decided yet
if one: H = K.H = .74; HC_ = V(0, .70, .55); N = [V(0, .60, .24), V(0, .66, .38)]; T = [V(0, .60, -.50), V(0, .56, -.575), V(0, .48, -.615), V(0, .395, -.620)]; F_ = [V(.185, .44, .20), V(.215, .290, .165), V(.205, .155, .20), V(.205, .060, .21)]; R_ = [V(.180, .44, -.28), V(.215, .300, -.22), V(.200, .165, -.31), V(.200, .060, -.29)]; SM, SN = V(0, .44, -.045), unit(V(.10, .24, 1.))
else: H = K.H = .86; HC_ = V(0, 1.00, 1.00); N = [V(0, 1.02, .54), V(0, 1.00, .74)]; T = [V(0, 1.02, -.80), V(0, .95, -.90), V(0, .82, -.97), V(0, .67, -.98)]; F_ = [V(.250, .88, .34), V(.300, .600, .26), V(.285, .300, .33), V(.285, .085, .35)]; R_ = [V(.235, .86, -.50), V(.295, .580, -.36), V(.270, .310, -.56), V(.270, .085, -.52)]; SM, SN = V(0, .88, -.085), unit(V(.14, .30, 1.))
K.S, K.L, K.G, K.leg = by((.9, .5, .25, .5), (1.3, .7, .35, .9)); K.nk = N; K.nb = N[0]; K.hc = HC_; h = K.h; hq = lambda P: (abx(P) - HC_) / H; K.tail = T; K.fr, K.bk = F_, R_
y0 = by(.46, .92); B('root', None, [0, 0, 0]); B('hips', 'root', [0, y0, by(-.30, -.50)]); B('spine', 'hips', [0, y0, by(-.05, -.10)]); B('chest', 'spine', [0, y0, by(.16, .26)]); B('neck', 'chest', N[0]); B('head', 'neck', h(0, -.04, -.20)); B('jaw', 'head', h(0, -.16, .02)); p = 'hips'
for i in range(3): p = B(f'tail{i}', p, T[i])
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
if one:
    b.ell('chest', [0, .490, .155], [.262, .262, .250], .10); b.ell('spine', [0, .465, -.08], [.282, .272, .300], .12); b.ell('hips', [0, .480, -.300], [.262, .262, .235], .10); b.chain(['neck', 'neck', 'neck'], [V(0, .54, .14), N[0], N[1], h(0, -.02, -.10)], [.20, .195, .185, .165], .08); b.chain([f'tail{i}' for i in range(3)], T, [.040, .028, .021, .016], .03)
    b.cap('faR', F_[0], F_[1], .118, .106, .06); b.cap('fbR', F_[1], F_[2], .106, .092, .04); b.cap('fcR', F_[2], F_[3], .092, .100, .03); b.cap('baR', R_[0], R_[1], .128, .110, .07); b.cap('bbR', R_[1], R_[2], .110, .092, .04); b.cap('bcR', R_[2], R_[3], .092, .100, .03)
    for bone, j in (('fcR', F_[3]), ('bcR', R_[3])): b.ell(bone, V(j[0], .042, j[2] + .012), [.108, .050, .112], .03)
else:
    b.ell('chest', [0, .95, .30], [.330, .345, .36], .12); b.ell('chest', [0, 1.16, .22], [.225, .220, .30], .14); b.ell('spine', [0, .91, -.12], [.318, .300, .44], .12); b.ell('hips', [0, .90, -.48], [.292, .292, .30], .12); b.chain(['neck', 'neck', 'neck'], [V(0, 1.02, .42), N[0], N[1], h(0, -.02, -.10)], [.27, .245, .205, .175], .10); b.cap('neck', V(0, 1.16, .42), h(0, .08, -.16), .14, .11, .10); b.chain([f'tail{i}' for i in range(3)], T, [.058, .040, .030, .022], .04)
    b.ell('chest', [.215, .88, .33], [.125, .240, .195], .07, rot(-10, 0, 5)); b.cap('faR', F_[0], F_[1], .128, .098, .07); b.cap('fbR', F_[1], F_[2], .098, .078, .04); b.cap('fcR', F_[2], F_[3], .078, .096, .03); b.ell('baR', lerp(R_[0], R_[1], .45), [.120, .235, .190], .08, rot(-24, 0, 6)); b.cap('baR', R_[0], R_[1], .140, .105, .07); b.cap('bbR', R_[1], R_[2], .102, .076, .05); b.cap('bcR', R_[2], R_[3], .076, .094, .03)
    for bone, j in (('fcR', F_[3]), ('bcR', R_[3])): b.ell(bone, V(j[0], .052, j[2] + .014), [.110, .060, .116], .03)
def ringfold(m, n, lo=-9., hi=9.): n = unit(V(*n)); return lambda A: ((A - V(*m)) @ n + .010 * np.sin(A[:, 1] * 16), smooth(lo - .04, lo + .04, A[:, 1]) * smooth(hi + .04, hi - .04, A[:, 1]))
FOLDS = [ringfold(lerp(N[0], N[1], .15), (0, -.30, 1)), ringfold(lerp(N[0], N[1], by(.75, .62)), (0, -.35, 1), hi=by(.62, .98)), ringfold((0, y0, by(.055, .02)), (0, .22, 1), lo=by(.30, .62)), ringfold(lerp(F_[1], F_[2], .55), (0, 1, .2)), ringfold(lerp(R_[1], R_[2], .55), (0, 1, -.2))]
# ================================================================ head
c_, e_ = K._c, K._e
if one:
    e_('head', (0, .045, -.055), (.262, .225, .250), .06); b.slab('head', h(0, -.005, .05), h(0, -.090, .315), .162 * H, .130 * H, V(0, 1, .12), 1.0, .08 * H); e_('head', (0, -.124, .352), (.146, .112, .098), .05); e_('head', (.140, -.070, .045), (.112, .130, .155), .07); e_('head', (.074, -.092, .372), (.060, .058, .060), .03); c_('jaw', (0, -.172, .0), (0, -.186, .235), .112, .092, .06); e_('jaw', (0, -.168, .330), (.120, .072, .092), .04); MZ = (.185, .55); mp = (-.150, .185, .55, .0036, .20, 1., .0); np_ = (0, -.052, .345)
else:
    e_('head', (0, .035, -.05), (.218, .186, .245), .07); b.slab('head', h(0, .000, .05), h(0, -.080, .425), .172 * H, .128 * H, V(0, 1, .12), 1.0, .08 * H); e_('head', (0, -.128, .488), (.132, .106, .096), .05); e_('head', (.126, -.095, .010), (.096, .142, .170), .07); e_('head', (.075, -.098, .515), (.058, .056, .062), .03); c_('head', (.085, .094, .300), (.190, .088, .110), .034, .034, .045); c_('jaw', (0, -.198, -.02), (0, -.224, .36), .114, .086, .07); b.slab('jaw', h(0, -.216, .33), h(0, -.196, .480), .106 * H, .100 * H, V(0, 1, 0), .56, .05 * H); MZ = (.36, .72); mp = (-.164, .36, .72, .0032, .18, -12., .0); np_ = (0, -.066, .475)
K.nz = by(.49, .66); K.freeze(); NO, NN = K.hit(h(*np_), V(1, .12, 1.2), .4); NO_ = (NO - K.hc) / H; b.cut('head', NO, V(.026, .015, .026) * by(.85, 1.) * H, .010 * H, align(NN)[:, [0, 2, 1]] @ rot(0, 0, -28)); K.mouth(*mp); K.freeze()
MC = [K.hit(h(0, (K.my(h(0, 0, z_)[None])[0] - K.hc[1]) / H, z_), V(1, 0, .05), .5)[0] for z_ in (MZ[0] - .008, MZ[0] + .018)]; b.ell('head', MC[0] - V(.020, -.004, 0) * H, V(.040, .034, .040) * H, .020 * H); b.ell('head', MC[1] - V(.022, -.016, 0) * H, V(.030, .018, .030) * H, .014 * H)
# ---- ears: round spoons in the calf, turned forward to every sound; longer and torn at one edge later
EA = by([(.195, .205, -.090, .104, .114, (-6, 38, -30))], [(.150, .176, -.120, .058, .092, (-6, 52, -34))])
for x_, y_, z_, w_, l_, an in EA:
    Re = rot(*an); pe = h(x_, y_, z_); b.cap('head', h(x_ * .72, y_ * .66, z_ + .01), pe - Re[:, 1] * l_ * .5 * H, .046 * H, .040 * H, .03 * H); b.ell('head', pe, V(w_, l_, .044) * H, .02 * H, Re); b.cut('head', pe + Re[:, 2] * .040 * H + Re[:, 1] * .004, V(w_ * .74, l_ * .76, .034) * H, .012 * H, Re); EAR = (pe, Re, w_ * H, l_ * H)
EZ = by(.090, .100); ED = unit(by(V(.74, .10, .66), V(.82, .06, .57))); p, n = K.hit(h(0, by(.026, .018), by(.120, .150)), ED, .6); EO = (p - K.hc) / H; print('eye', EO.round(3)); b.cut('head', h(*(EO + ED * by(.006, .012))), V(1.11, .26, by(1.0, .82)) * EZ * H, .034 * H, align(ED)); b.ell('head', h(*(EO - ED * EZ * by(.56, .46))), V(1.15, .50, by(1.02, .87)) * EZ * H, .013 * H, align(ED)); K.freeze()
K.look('storm', at=tuple(EO - ED * by(.009, .002)), look=tuple(ED), size=EZ, tilt=by(2, 11), lid=by(.016, .026), lash='#1d1a36'); D0 = K.dec[-1]; D0['paint'] = dict(lash='#1d1a36', edge=.07); K.freeze(); CORE = FULL = K.base; SEAT = []; BRK = []; g = np.random.default_rng(4); add = lambda v, f, fn, bone, mirror=False: (STONE.append((fn, mirror)), K.parts.append(((v, f, np.full(len(v), len(STONE) - 1.)), 7, bone, mirror)))
# ================================================================ toes: three little pebbles to every foot
K.pal('toe', by(['#7d7fa8', '#b9b8d0', '#ddd8e2'], ['#5a6096', '#9aa3cc', '#d6daee']), rough=.6); rf = by(1., 1.08)
for bone, j in (('fcR', F_[3]), ('bcR', R_[3])):
    for a in (-.72, 0, .72): d = V(np.sin(a), 0, np.cos(a)); K.ball(V(j[0], .034, j[2] + .010) + d * V(.088, 0, .092) * rf, .033 * rf, 'toe', bone, sq=(1.05, .92, .90), R=rot(0, np.degrees(a)))
K.pal('tuft', by(['#5b6090', '#8f96c0', '#e6e2ea'], ['#3a4176', '#6a75ac', '#b9c0e0']), rough=.85)
for i in range(7): a = i * .9; d = V(np.sin(a) * .7, -.9, np.cos(a) * .7 - .25); q = T[3]; s_ = by(.85, 1.25); K.hard2([q + V(0, .02, 0), q + d * .045 * s_, q + d * V(.7, 1, .7) * .105 * s_], [.012 * s_, .018 * s_, .002], 'tuft', 'tail2', False, n=6, seg=5)
def whitestone(c, r, nrm, seed):
    """A small river pebble with a white seam of its own."""
    def fn(P, N, **_): g_ = noise3(P + seed, 70., 2) - .5; w = noise3(P + seed, 12., 2) - .5; q = (P - V(*c)) @ unit(V(*nrm)) / r; v = np.clip(.45 + .35 * N[:, 1] + .7 * w, 0, 1); co = ramp(['#dcd8e4', '#a2a8c8', '#767da8'], v) * (1 + .2 * g_)[:, None]; m = smooth(.17, .12, np.abs(q + .10 * w)); co = mix(co, X('#fffaf2'), m); s2 = np.exp(-(q / .07) ** 2); co = mix(co, X('#ffd488'), s2 * .8); return co, .001 * g_, np.full(len(P), .7), X('#ffa836') * (s2 * .7)[:, None]
    return fn
if one:
    # the button on the nose: amber, one spark of the storm asleep in it, in a little rim of skin
    K.pal('amber', ['#5a1604', '#a83c08', '#f0820f', '#ffb63a', '#ffe08a'], glow=(.10, .75), rough=.22, veins='#fff3c4'); p, n = K.hit(h(0, .02, .300), V(0, .62, .78), .6); K.ball(p + n * .004 * H, .056 * H, 'amber', 'head', False, sq=(1., .72, 1.), R=np.stack([V(1, 0, 0), n, np.cross(V(1, 0, 0), n)], 1)); PW = p + n * .03; SEAT.append((p, np.stack([V(1, 0, 0), n, np.cross(V(1, 0, 0), n)], 1), V(.040, .015, .040) * H)); DOT = p
    # two leaves have sprouted between the ears, and it is very proud of them
    p, n = K.hit(h(.012, .10, -.06), V(.05, 1, -.02), .6); K.pal('stem', ['#4f6d22', '#a8c94a'], rough=.8); K.pal('leaf', ['#4f8a22', '#9cc83a', '#e6f58a'], rib='#eaf6a8', rough=.7); t_ = p + V(.006, .082, .010); K.hard2([p - n * .02, p + V(.004, .045, -.006), t_], [.0085, .0065, .005], 'stem', 'head', False, n=7, seg=6)
    for sx, L_, up in ((1, .092, .38), (-1, .074, .60)): K.hard2([t_, t_ + V(sx * .30, up * .55, .10) * L_, t_ + V(sx * .72, up * .85, .16) * L_, t_ + V(sx * 1.08, up * .72, .16) * L_], [.004, .022, .021, .001], 'leaf', 'head', False, flat=.24, n=12, seg=8, up=(0, 0, 1))
    # the first stone that floats: a pebble no bigger than an egg, and it cannot stop looking at it
    c = h(.02, .215, .560); B('veil0', 'head', c); v, f = ek.blob(np.random.default_rng(3), 2); v = v / np.abs(v).max(0) * V(1.12, .80, 1.) * .050; add(v @ rot(12, 20, 14).T + c, f, whitestone(c, .050, (.25, 1., .15), 5), 'veil0')
else:
    # the horn: a stump of amber, crooked, in half a hoop of stones
    HB = h(0, .050, .365); HD = unit(V(.05, .80, .60)); HC = [HB - HD * .04, HB + HD * .13, HB + HD * .28 + V(.008, .006, -.015), HB + HD * .43 + V(.020, .02, -.055)]; horn(HC, .098 * H, 'head', n=20, seg=8); PW = tuple(lerp(HC[1], HC[2], .6)); ho = np.stack([V(1, 0, 0), np.cross(HD, V(1, 0, 0)), HD], 1)
    for i, (a, k_) in enumerate(((.4, 1.), (1.25, .8), (2.2, 1.1), (3.5, .75), (4.4, 1.05), (5.5, .85))): d = ho[:, 0] * np.sin(a) + ho[:, 1] * np.cos(a); u = np.cross(HD, d); c = HB + HD * .035 + d * .112 * H; K.rock(c, np.stack([u, HD, d], 1), V(.044, .036, .026) * k_ * H, 'head', hewnpaint(i + 40, base=(-9, -8), moss=.5, seat=True), False, 90, seed=70 + i, tilt=8.); SEAT.append((c, np.stack([u, HD, d], 1), V(.044, .036, .026) * k_ * H))
    # slabs have come up through the skin of the shoulders. The right one is higher, and it knows
    def slab(p0, d, sz, bone, seed, moss=1., lift=.0, tw=0.):
        p, n = K.hit(V(*p0), V(*d), .9); up = unit(V(0, 1, 0) - n * n[1]) if abs(n[1]) < .93 else unit(V(0, 0, 1) - n * n[2]); R_o = np.stack([np.cross(up, n), up, n], 1) @ rot(0, 0, tw); sz = V(*sz); c = ek.sink(K, p, n, R_o, sz, most=1.2) + n * lift; SEAT.append((c, R_o, sz)); K.rock(c, R_o, sz, bone, hewnpaint(seed, base=(-9, -8), moss=moss, seat=True), False, 320, seed=seed, tilt=9.)
    slab((0, 1.02, .26), (.72, .70, .05), (.118, .168, .056), 'chest', 61, 1., .012, 12); slab((0, 1.00, .28), (-.92, .38, .05), (.120, .140, .050), 'chest', 62, .9, .0, -10); slab((0, 1.05, .10), (-.30, 1, -.1), (.105, .115, .048), 'spine', 64, 1.2, .0, 20)
    def brk(p0, d, sz, bone, seed, tw, moss=.5):      # a plate that has just broken through: it stands clear of the hide and the light comes out all round it
        p, n = K.hit(V(*p0), V(*d), .9); up = unit(V(0, 1, 0) - n * n[1]) if abs(n[1]) < .93 else unit(V(0, 0, 1) - n * n[2]); R_o = np.stack([np.cross(up, n), up, n], 1) @ rot(0, 0, tw); sz = V(*sz); c = p + n * (sz[2] * .55 + .012); BRK.append((p, R_o, sz)); K.rock(c, R_o @ rot(g.uniform(-7, 7), g.uniform(-7, 7), 0), sz, bone, hewnpaint(seed, gap=(-.005, .085), moss=moss), False, 260, seed=seed, tilt=12.)
    brk((0, 1.02, .56), (.93, .34, .0), (.092, .125, .038), 'neck', 65, 14); brk((0, 1.02, .70), (.72, .70, .0), (.070, .078, .032), 'neck', 66, -20, .9); brk((0, 1.02, .60), (-.90, .44, .0), (.082, .108, .036), 'neck', 67, -12)
    brk((0, .92, -.50), (.90, .42, -.05), (.112, .135, .042), 'hips', 68, -9); brk((0, .92, -.40), (.55, .84, .0), (.084, .092, .036), 'hips', 69, 22, .9); brk((0, .92, -.52), (-.86, .50, -.05), (.100, .120, .040), 'hips', 70, 16)
    # three stones float over it, crooked, bumping into each other
    for i, (x, y, z, hh, w_, ln) in enumerate(((.13, 1.72, .22, .130, .060, 12), (-.11, 1.66, .06, .092, .050, -16), (.02, 1.60, -.17, .064, .042, 24))): c = V(x, y, z); B(f'orb{i}', 'chest', c); K.rock(c, rot(ln * .6, i * 50, ln), (w_, hh, w_ * .66), f'orb{i}', hewnpaint(80 + i, base=(y - hh, y + hh * .1)), False, 160, seed=82 + i, tilt=8.)
    q, bn = ek.top_of(K, .03, .10, ('chest', 'spine')); p, n = K.hit(V(0, .92, -.42), V(-.10, 1, 0), .8); ek.tree(K, add, p - V(0, .01, 0), .27, 'hips', seed=9, lean=(.02, -.30), cols=MOS, lumps=3)
    for i in range(16): x, z = g.uniform(-.20, .20), g.uniform(-.70, .40); p, n = K.hit(V(0, .95, z), V(x * 1.6, 1, 0), .8); ek.tuft(K, p - V(0, .006, 0), g.uniform(.055, .095), 'chest' if z > .1 else 'spine' if z > -.35 else 'hips', seed=i, n=4, wind=(0, -.7))
# ================================================================ colour that stays on the head, pose
def earin(A, N, q, P): pe, Re, w_, l_ = EAR; u = (A - pe) @ Re; return smooth(1.0, .55, np.hypot(u[:, 0] / (w_ * .80), u[:, 1] / (l_ * .84))) * smooth(-.012, .004, u[:, 2]) * smooth(.050, .030, u[:, 2]) * smooth(-.80, -.62, u[:, 1] / l_) * smooth(.0, .4, N @ Re[:, 2] * (P[:, 0] > 0) + (N * V(-1, 1, 1)) @ Re[:, 2] * (P[:, 0] <= 0)), by('#f0a58c', '#c9705e'), 0.
MK = [K.m_head(by('#e6dfe8', '#8b95c6'), (0, by(-.12, -.10), by(.385, .485)), (.17, .11, .13), .5), earin]
K.keep = lambda A, N, q, P: np.clip(smooth(1.15, .80, np.linalg.norm((q - V(0, by(-.12, -.10), by(.385, .485))) / V(.17, .11, .13), axis=1)) * .7 + earin(A, N, q, P)[0], 0, 1)
K.coat(by('#8790b8', '#3a427c'), by('#a4abc9', '#4f5890'), by('#e6e2ea', '#aab0d0'), 'plain', .050, 1., tone=.10, rough=.8, mouthc='#7a3238', marks=MK)
def step(J, dz, dy=0., toe=0.):
    R = lambda p, d: V(0, d[1] * np.cos(p) - d[2] * np.sin(p), d[1] * np.sin(p) + d[2] * np.cos(p)); D = [J[i + 1] - J[i] for i in range(3)]; goal = J[3] - J[0] + V(0, dy, dz); fn = lambda q: np.r_[(R(q[0], D[0]) + R(q[0] + q[1], D[1]) + R(toe, D[2]) - goal)[1:] * 20, q * .02]; a, c = least_squares(fn, [0., .05]).x; return [a, 0, 0], [c, 0, 0], [toe - a - c, 0, 0]
P_ = by(dict(chest=[-.03, .04, .02], neck=[-.06, .08, .0], head=[-.06, .10, -.16], tail0=[-.5, .2, 0], tail1=[-.5, .3, 0], tail2=[-.3, .2, 0]), dict(chest=[.05, .03, 0], neck=[.16, .03, 0], head=[.10, .03, .07], tail0=[-.6, .1, 0], tail1=[-.5, .2, 0], tail2=[-.4, .2, 0]))
for n, J, dz, dy, toe in by((('fR', F_, .10, .085, .5), ('fL', F_, -.03, 0., 0.), ('bR', R_, .05, 0., 0.), ('bL', R_, -.06, 0., 0.)), (('fR', F_, .10, 0., 0.), ('fL', F_, -.10, .16, .7), ('bR', R_, -.10, 0., 0.), ('bL', R_, .08, 0., 0.))):
    for q, r in zip('abc', step(J, dz, dy, toe)): P_[n[0] + q + n[1]] = r
K.pose = P_; print('hard tris', sum(len(q[0][1]) * (1 + bool(q[3])) for q in K.parts), 'parts', len(K.parts))
from wonder import wonder
wonder(K, trace='dust', power=tuple(PW), reach=by(.10, .22))
