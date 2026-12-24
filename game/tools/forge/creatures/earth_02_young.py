"""The two young stages of ANKYLADE (earth_02), made with its own tools. AGE=1: Ankylet. AGE=2: Ankylock.
The mark that grows up: THE WALL. Ankylet has found one single brick, with one little lit window in it; the brick floats over its head and it guards it with its life. Ankylock has begun to build:
a crooked bit of wall and half a tower on its back, everything hard, nothing in order, two lamps lit. In the grown one it is a whole fortress with a town in it. With it grow the tail (a drumstick,
a drum of loose stones that is far too heavy, a gate tower) and the brow (three milk teeth, five uneven ones, a parapet)."""
import os, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]
_s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'earth_02.py')).read(); _cut = lambda a, z: exec(compile(_s[_s.index(a):_s.index(z, _s.index(a))], 'earth_02.py', 'exec'), globals())
_cut('import sys, os', "K = Wall('earth_02')")      # eye, blocks, stone painter, panes
AGE = int(os.environ.get('AGE', 1)); one = AGE == 1; by = lambda a, c: a if one else c; SAF = ('#d9763a', '#ffc24a')
hero.eye_paint = lambda x, y, shape, **k: alive(*gate_eye(x, y, shape, **k), x, y, iris=(.02, -.04, .8), pupil=(.33, .44), calm=.6, edge=.06)
class Tot(Wall):
    def _skin(s, P, N):
        """Lilac hide, soft as clay that has not been in the kiln yet, small flat plates, a pale belly."""
        c, h, r, e = super(Wall, s)._skin(P, N); A = abx(P); q = hq(P); hd = smooth(-.36, -.22, q[:, 2]) * (A[:, 1] > HC_[1] - .34 * H); w = noise3(A, 7., 3) - .5; g = noise3(P, 70., 2) - .5; lg = 1 - hd; r = r * 0 + .80; h = h * .3 + .0008 * g
        up = smooth(by(.13, .30), by(.24, .52), A[:, 1] + .06 * w); l, i, d_ = cracks(A * V(1, 1.2, .9), by(.042, .066), 5, .28, .10); dm = smooth(.03, .5, d_); c = c * (1 + .12 * g + .14 * w)[:, None]; c = c * (1 + up * lg * (.24 * (i - .5) + .10 * dm - .06))[:, None]; c = mix(c, c * V(.58, .44, .62), l * lg * up * .7); h = h + lg * up * (by(.0026, .0046) * dm - .002 * l)
        if not one:
            nr = np.full(len(P), 9.)
            for m_, _, z_ in SEAT: nr = np.minimum(nr, np.linalg.norm(P - V(*m_), axis=1) - max(z_))
            k = l * lg * smooth(.05, .02, nr) * up; c = mix(c, X('#2a8f8c'), k * .8); e = e + X('#2fd0c0') * (k * .35)[:, None]      # where a stone has settled the joint begins to shine
        # face: plates like small tiles, folds behind the beak
        l2, i2, d2 = cracks(A * V(1., 1.2, .85), by(.017, .020), 23, .22, .12); ck = hd * smooth(by(.30, .46), by(.18, .32), q[:, 2]); d2m = smooth(.02, .5, d2); c = mix(c, X(by('#f6cfc0', '#e8a28c')), ck * .30 * (i2 > .80)); c = mix(c, X(by('#8a6cb4', '#40205a')), ck * by(.22, .34) * (i2 < .20)); c = c * (1 + ck * (.20 * (i2 - .5) + .10 * d2m - .05))[:, None]; c = mix(c, c * V(.60, .46, .62), l2 * ck * .6); h = h + ck * by(.0016, .0030) * d2m
        rd_ = 1 - np.abs(2 * noise3(A * V(.7, .35, 1.6) + 15, by(9., 8.), 3) - 1); L3 = smooth(.925, .985, rd_) * smooth(.02, -.14, q[:, 2]) * (A[:, 1] > by(.16, .34)) * smooth(by(-.55, -.60), -.40, q[:, 2]); c = c * (1 - .42 * L3)[:, None]; h = h - .005 * L3
        if not one:
            cre = lambda u: smooth(.80, .97, 1 - 2 * np.abs(u - np.floor(u) - .5)); on1 = smooth(-.14, -.22, q[:, 2]) * smooth(-.66, -.52, q[:, 2]) * smooth(.34, .46, A[:, 1]); on2 = smooth(.42, .36, A[:, 1]) * smooth(.12, .17, A[:, 1]) * smooth(.20, .25, A[:, 0]) * .8
            for u, o_ in (((A[:, 2] + .30 * (A[:, 1] - .6) + .05 * w + .010 * np.sin(A[:, 0] * 23)) / .066, on1), ((A[:, 1] + .20 * (A[:, 2] - .3) * np.sign(A[:, 2]) + .035 * w) / .052, on2)): L_ = cre(u) * o_; c = c * (1 - .46 * L_)[:, None]; c = mix(c, c * V(1.16, 1.10, 1.12), o_ * (1 - L_) * .5); h = h - .009 * L_ + .004 * o_ * (1 - L_)
        c, h, r = ek.eyeskin(c, h, r, A, N, q, EO, ED, hd, by(.0095, .0145), by(('#6d4a8c', '#9673b4'), ('#43214f', '#6c3672')), by(('#c4a4d2', '#ecc8d0'), ('#94507c', '#cc7c88')), by('#4a2c66', '#2a1234'), size=V(1.25, 1.05, 1.25) * EZ, u0=(1.12 * EZ, 1.02 * EZ), folds=by((1.12,), (1.10, 1.36)), deep=by(.0018, .0034), reach=by((1.30, .95), (1.50, 1.05)), rough=.88)
        # beak: thin young horn, almost white at the tip
        x_ = by(.268, .272); bk = smooth(x_, x_ + .030, q[:, 2] + .05 * w - .10 * smooth(.0, .10, q[:, 1])) * hd; dt = np.linalg.norm((q - TIP) * V(.9, 1.15, 1.), axis=1); gr = smooth(.34, .02, .5 + .5 * np.cos((dt / .020 + 1.5 * w) * 6.283)); st = noise3(q * V(60., 60., 9.), 1., 2) - .5; cb = ramp(by(['#fff6e2', '#f8dcb4', '#e2ae92', '#a87a92'], ['#fff0cf', '#efcb98', '#c08a70', '#6b4058']), np.clip(dt / by(.24, .27) + .16 * w + .20 * st, 0, 1)) * (1 - by(.14, .34) * gr)[:, None]; c = mix(c, cb, bk); r = lerp(r, .60, bk); h = h * (1 - .7 * bk) - .0014 * gr * bk
        dn = np.linalg.norm((q - NO_) / V(.022, .016, .026), axis=1); c = c * lerp(.25, 1., smooth(.7, 1.3, dn))[:, None]; dy = (P[:, 1] - s.my(P)) / s.H; on = smooth(MZ[0], MZ[0] + .05, q[:, 2]) * hd; ln = np.exp(-(dy / .0062) ** 2) * on; c = mix(c, X('#3a1c40'), ln * .85); h = h - .003 * ln
        if len(LICH): c, h, r, e = ek.lichen(c, h, r, e, A, LICH, ['#4a6b4c', '#98ad74', '#e6dfa0'])
        return ek.seat(c, h, r, e, A if one else P, N, SEAT, by(.018, .028), dark=by('#5a3c78', '#1c0d26'), cols=['#28482c', '#567f3c', '#9cbd57', '#d8e08c'], mortar=by('#e2c0cc', '#c99a86'), green=by(0., .8))
K = Tot(f'earth_02_s{AGE}'); b = K.b; B = b.bone; K.shade = by((.62, .54, .74), (.56, .46, .66)); K.alive = .5
EYES['guard'] = by([(-1.00, -.06), (-.68, .40), (-.06, .58), (.56, .50), (1.00, .06), (.82, -.44), (.32, -.78), (-.26, -.80), (-.78, -.50)], [(-1.02, -.06), (-.66, .26), (-.06, .32), (.56, .30), (1.02, .08), (.84, -.42), (.34, -.74), (-.26, -.76), (-.80, -.46)])
# ================================================================ body. The small one: a flat cake of clay on four stubs. The second one: a half-built house that has already set out
if one: H = K.H = .66; HC_ = V(0, .335, .455); N = [V(0, .285, .270), V(0, .305, .350)]; T = [V(0, .285, -.440), V(0, .300, -.555), V(0, .345, -.660), V(0, .410, -.740)]; F_ = [V(.205, .215, .180), V(.262, .150, .160), V(.258, .085, .195), V(.258, .034, .205)]; R_ = [V(.205, .220, -.255), V(.268, .155, -.225), V(.260, .085, -.280), V(.260, .034, -.265)]; NT = 4
else: H = K.H = .88; HC_ = V(0, .700, .950); N = [V(0, .610, .560), V(0, .660, .740)]; T = [V(0, .560, -.720), V(0, .530, -.900), V(0, .470, -1.080), V(0, .395, -1.240), V(0, .325, -1.390)]; F_ = [V(.300, .500, .300), V(.372, .335, .265), V(.355, .170, .330), V(.355, .055, .345)]; R_ = [V(.300, .500, -.400), V(.380, .345, -.320), V(.360, .180, -.440), V(.360, .055, -.420)]; NT = 5
K.S, K.L, K.G, K.leg = by((.7, .55, .15, .25), (1., .8, .3, .5)); K.nk = N; K.nb = N[0]; K.hc = HC_; h = K.h; hq = lambda P: (abx(P) - HC_) / H; K.tail = T; K.fr, K.bk = F_, R_
B('root', None, [0, 0, 0]); B('hips', 'root', by([0, .260, -.250], [0, .550, -.420])); B('spine', 'hips', by([0, .270, -.040], [0, .570, -.040])); B('chest', 'spine', by([0, .265, .160], [0, .560, .270])); B('neck', 'chest', N[0]); B('head', 'neck', h(0, -.02, -.22)); B('jaw', 'head', h(0, -.12, -.02)); p = 'hips'
for i in range(NT): p = B(f'tail{i}', p, T[i])
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
if one:
    b.ell('hips', [0, .262, -.265], [.262, .172, .235], .09); b.ell('spine', [0, .275, -.035], [.292, .180, .300], .10); b.ell('chest', [0, .262, .170], [.258, .165, .210], .09); b.slab('neck', V(0, .27, .22), N[1], .200, .150, V(0, 1, 0), .82, .08); b.slab('neck', N[1], h(0, -.02, -.08), .165, .160, V(0, 1, 0), .84, .08); b.cap('hips', V(0, .27, -.36), T[0], .130, .072, .07)
    for i in range(3): b.cap(f'tail{i}', T[i], T[i + 1], (.072, .050, .040)[i], (.050, .040, .040)[i], .03)
    CL = V(0, .455, -.800); b.ell('tail3', CL, [.112, .096, .108], .045)
    b.cap('faR', F_[0], F_[1], .098, .088, .06); b.cap('fbR', F_[1], F_[2], .088, .078, .03); b.cap('fcR', F_[2], F_[3], .078, .080, .02); b.cap('baR', R_[0], R_[1], .112, .094, .06); b.cap('bbR', R_[1], R_[2], .094, .080, .03); b.cap('bcR', R_[2], R_[3], .080, .082, .02); fr, tr = .092, .036
else:
    b.ell('hips', [0, .560, -.400], [.390, .285, .390], .12); b.ell('spine', [0, .580, -.030], [.415, .280, .460], .12); b.ell('chest', [0, .565, .280], [.372, .272, .350], .12); b.slab('neck', V(0, .57, .46), N[1], .250, .200, V(0, 1, 0), .86, .10); b.slab('neck', N[1], h(0, -.02, -.10), .205, .200, V(0, 1, 0), .86, .09); b.cap('hips', V(0, .55, -.58), T[0], .215, .125, .10); TR = [.125, .096, .082, .075, .075]
    for i in range(NT - 1): b.cap(f'tail{i}', T[i], T[i + 1], TR[i], TR[i + 1], .05)
    b.cap('faR', F_[0], F_[1], .150, .118, .08); b.cap('fbR', F_[1], F_[2], .118, .096, .05); b.cap('fcR', F_[2], F_[3], .096, .106, .04); b.cap('baR', R_[0], R_[1], .172, .132, .08); b.cap('bbR', R_[1], R_[2], .128, .100, .05); b.cap('bcR', R_[2], R_[3], .100, .108, .04); fr, tr = .124, .046
NAILS = []
for bone, j in (('fcR', F_[3]), ('bcR', R_[3])):
    c = V(j[0], by(.036, .048), j[2] + by(.010, .016)); b.ell(bone, c, V(fr, by(.040, .054), fr * .98), .03)
    for a in (-.72, 0, .72): d = V(np.sin(a), 0, np.cos(a)); q = c + d * V(fr * .74, 0, fr * .74); b.ell(bone, q, V(tr, by(.034, .042), tr), .014, rot(0, np.degrees(a))); NAILS.append((bone, q + d * tr * .52, a))
# ================================================================ head: as flat and as wide as a doormat
c_, e_ = K._c, K._e
if one:
    e_('head', (0, .030, -.045), (.335, .200, .240), .06); e_('head', (0, -.035, .115), (.300, .165, .220), .08); e_('head', (.215, -.070, .010), (.130, .108, .165), .07); b.slab('head', h(0, -.060, .15), h(0, -.094, .345), .215 * H, .140 * H, V(0, 1, .20), .60, .08 * H); e_('head', (0, -.098, .358), (.112, .060, .058), .04); b.slab('jaw', h(0, -.160, -.04), h(0, -.165, .260), .230 * H, .135 * H, V(0, 1, 0), .34, .06 * H); e_('jaw', (0, -.164, .305), (.104, .040, .056), .04)
    K.nz = .46; np_, mp, MZ, TIP = (.072, -.050, .29), (-.134, .10, .48, .0040, .34, 0., .030), (.10, .48), V(0, -.105, .420)
else:
    e_('head', (0, .034, -.050), (.312, .212, .240), .06); e_('head', (0, -.030, .115), (.280, .170, .225), .08); e_('head', (.208, -.080, -.005), (.130, .118, .176), .07); b.slab('head', h(0, -.048, .16), h(0, -.086, .345), .206 * H, .138 * H, V(0, 1, .20), .60, .08 * H); e_('head', (0, -.092, .360), (.112, .068, .060), .04); c_('head', (0, .010, .24), (0, -.046, .382), .032, .026, .045); b.slab('jaw', h(0, -.170, -.04), h(0, -.176, .270), .232 * H, .132 * H, V(0, 1, 0), .36, .06 * H); e_('jaw', (0, -.176, .312), (.108, .046, .060), .04)
    K.nz = .48; np_, mp, MZ, TIP = (.078, -.030, .275), (-.140, .16, .50, .0034, .34, 0., .035), (.16, .50), V(0, -.098, .436)
K.freeze(); NO, NN = K.hit(h(*np_), V(.60, .16, 1.), .4); NO_ = (NO - K.hc) / H; b.cut('head', NO, V(.018, .013, .022) * H, .010 * H, align(NN)[:, [0, 2, 1]]); K.mouth(*mp); c_('head', (0, TIP[1] + .022, TIP[2] - .055), (0, TIP[1] - .052, TIP[2] - .006), .036, .011, .030); K.freeze()
EZ = by(.112, .098); ED = unit(by(V(.72, .16, .68), V(.78, .14, .62))); p, n = K.hit(h(0, by(.020, .026), by(.090, .100)), ED, .6); EO = (p - K.hc) / H; print('eye', EO.round(3), n.round(2)); b.cut('head', h(*(EO + ED * .010)), V(1.13, .36, by(1.04, .98)) * EZ * H, .028 * H, align(ED)); b.ell('head', h(*(EO - ED * EZ * .56)), V(1.17, .60, by(1.07, 1.03)) * EZ * H, .011 * H, align(ED)); K.freeze()
K.look('guard', at=tuple(EO - ED * by(.006, .009)), look=tuple(ED), size=EZ, tilt=by(-6, -1), lid=by(.015, .021), lash=by('#3a2256', '#2a1730')); D0 = K.dec[-1]; D0['paint'] = dict(lash=by('#3a2256', '#2a1730'), edge=.06); K.freeze(); CORE = FULL = K.base
# ================================================================ stones
SEAT, LICH = [], []; _cut('def arch(', 'def pane('); _cut('def pane(', '# ---- side gates'); _cut('def split(', 'for key, (a, r, top'); _cut('def seated(', 'def grow('); cy = by(.235, .500)
if not one:      # young stones are clean and bright: moss only in the joint itself
    def seated(P, N, c, R, h, id, tone=0., hue=None, **k):
        b_, hh, r, e = stonepaint(P, N, c, R, h, id, tone, hue, lit=0.); q = (P - c) @ R; w = noise3(P, 17., 3) - .5; g = noise3(P, 60., 2) - .5; cl = mix(X(hue[0]), X(hue[1]), smooth(-.9, .9, q[:, 1] / h[1] + .8 * w)) * (1 + .30 * g + .34 * w + .22 * (id - .5))[:, None]; b_ = mix(b_, cl, .62)
        d = field(FULL, abx(P)); m = smooth(.034, .004, d + .07 * w); b_ = mix(b_, ramp(['#28482c', '#567f3c', '#9cbd57', '#d8e08c'], np.clip(.42 + g + .6 * w, 0, 1)), m * .85); return b_ * (1 - .60 * smooth(.012, -.006, d))[:, None], hh + m * (.003 + .006 * g), np.maximum(r, .92 * m), e * 0
def pillow(c, R, z, bone, hue, mirror, seed):
    """A tile of soft clay: a cushion with round edges, pressed on by hand."""
    v, f = ek.blob(np.random.default_rng(seed), 2); v = v / np.linalg.norm(v, axis=1, keepdims=True); v = np.sign(v) * np.abs(v) ** .55 * (1 + .05 * (np.random.default_rng(seed).random(3) - .5)); K.mesh7(V(*c) + (v * V(*z)) @ R.T, f, bone, mirror, softstone, c=V(*c), R=R, h=V(*z), id=np.random.default_rng(seed).random(), hue=hue)
def softstone(P, N, c, R, h, id, hue):
    q = (P - c) @ R; w = noise3(P, 13., 3) - .5; g = noise3(P, 90., 2) - .5; b_ = mix(X(hue[0]), X(hue[1]), np.clip(.5 + .55 * q[:, 1] / h[1] + .5 * w + .3 * (id - .5), 0, 1)) * (1 + .10 * g + .10 * (id - .5))[:, None]; rim = np.abs(q[:, [0, 2]]) / h[[0, 2]]; ed = smooth(.62, .92, np.linalg.norm(rim, axis=1)); b_ = mix(b_, mix(b_, X('#fff0dc'), .6), ed * smooth(.0, .5, N @ R[:, 1]) * .5); d = field(FULL, abx(P)); return b_ * (1 - .45 * smooth(.012, -.004, d))[:, None], .0016 * g + .003 * w, np.full(len(P), .82), b_ * 0
HU = [('#c8628a', '#f7b6a0'), ('#d9763a', '#ffcf78'), ('#a466a8', '#f0a8b4')]; tg = np.random.default_rng(by(5, 9))
def back(a, z, w, l, t, bone, hue, tw=0., mirror=True, seed=0, lift=0.):
    """One stone on the back: a = angle from the top, z along the body."""
    p, n = K.hit(V(0, cy, z), V(np.sin(a), np.cos(a), 0), .6); f_ = unit(V(0, 0, 1) - n * n[2]); R = np.stack([np.cross(n, f_), n, f_], 1) @ rot(0, tw, 0); c = ek.sink(K, p, n, R[:, [0, 2, 1]] * V(1, -1, 1), V(w, l, t), part=.80, most=1.6) + n * lift; SEAT.append((c, R, V(w, t, l))); mirror = mirror and c[0] > .02
    if one: pillow(c, R, (w, t, l), bone, hue, mirror, seed)
    else: K.block(c, R, (w, t, l), bone, mirror, paint=seated, hue=hue, ax=1, chip=.4, jit=.09)
zb = lambda z: 'chest' if z > by(.08, .14) else 'spine' if z > by(-.16, -.24) else 'hips'
if one:
    for i, z in enumerate((.175, .075, -.030, -.140, -.255, -.365)):      # rows of soft tiles, one of them is missing: that is where it itches
        for j, a in enumerate(np.radians(np.array((0, 34, 64)) + 17 * (i % 2))):
            if i in (0, 5) and j == 2: continue
            back(a, z, .054 - .006 * (i in (0, 5)) - .004 * j, .047, .024, zb(z), HU[(i + j) % 3], tg.uniform(-9, 9), True, 10 * i + j)
    for i in range(4): t = i / 4 * 6.283 + .4; d = V(np.sin(t) * .9, np.cos(t), .15); p, n = K.hit(CL, d, .3); f_ = unit(V(0, .3, -1) - n * np.dot(V(0, .3, -1), n)); R = np.stack([np.cross(n, f_), n, f_], 1); pillow(p + n * .004, R, (.046, .020, .050), 'tail3', HU[i % 3], False, 70 + i)      # the drumstick
    for x, z in ((.0, .135), (.092, .118), (.176, .070)): p, n = K.hit(h(x * .9, -.02, z), V(x * 1.1, 1., .10), .8); n = unit(n * .4 + V(x * .6, 1., 0)); f_ = unit(V(x * 3, 0, 1.) - n * np.dot(V(x * 3, 0, 1.), n)); R = np.stack([np.cross(n, f_), n, f_], 1); pillow(p + n * .008, R, (.0225, .026, .0200), 'head', SAF, x > 0, 90 + int(x * 100)); SEAT.append((p, R, V(.0225, .020, .0200)))      # milk teeth of a battlement
    # THE brick. Somebody has moved in already: the window is lit
    BC = h(.03, .420, .020); B('veil0', 'head', BC); RB = rot(8, 34, 11); K.block(BC, RB, (.082, .056, .052), 'veil0', False, tone=.06, lit=1., y0=.62, chip=.5); window(BC + RB[:, 2] * .055, RB, .0165, .0250, 'veil0', False); [ek.tuft(K, BC + RB @ V(x, .054, z), .042, 'veil0', seed=i, n=4, cols=('#2f5130', '#6f9a44', '#d3dc82')) for i, (x, z) in enumerate(((-.045, .010), (.050, -.016)))]
    K.pal('under', ['#0f6a68', '#2fc9bb', '#b8fff0'], glow=(.5, .9), rough=.5)
    for i in range(6): a = i * 2.4; f = i / 5; K.ball(lerp(h(.02, .235, .020), BC - V(0, .066, 0), f) + V(np.sin(a), 0, np.cos(a)) * (.030 - .012 * f), .0075 - .0035 * abs(f - .4), 'under', 'veil0', mirror=False, sq=(1, 1.3, 1)); PW = tuple(lerp(h(.02, .235, .020), BC, .5))
else:
    ZT = -.10      # here the house begins: one tower, small, but a real one
    for i, z in enumerate((.36, .22, .08, -.06, -.20, -.34, -.48)):      # plates on the flanks, laid by somebody who is learning it
        for sx in (-1, 1):
            for j, a in enumerate(np.radians(np.array((37, 60)) + 8 * (i % 2))):
                if tg.random() < .10: continue
                back(sx * a + tg.uniform(-.03, .03), z, *(np.array([.066, .058]) * tg.uniform(.88, 1.10, 2)), .036 * tg.uniform(.9, 1.2), zb(z), HU[(i + j) % 3], tg.uniform(-9, 9), False, 0)
    zs = [z for z in np.arange(.46, -.66, -.098) if abs(z - ZT) > .185]      # the wall along the spine: one course at its ends, two where it reaches the tower, a tooth on every second stone
    def onspine(z, up): p, n = K.hit(V(0, cy, z), V(0, 1, 0), .8); n = unit(n * V(0, 1, 1)); return p + n * up, np.stack([unit(np.cross(V(1, 0, 0), n)), n, V(1, 0, 0) * np.sign(np.linalg.det(np.stack([unit(np.cross(V(1, 0, 0), n)), n, V(1, 0, 0)], 1)))], 1)
    for i, z in enumerate(zs):
        two = abs(z - ZT) < .43; c, Rw = onspine(z + tg.uniform(-.005, .005), .026); Rw = Rw @ rot(0, tg.uniform(-6, 6), tg.uniform(-3, 3)); K.block(c, Rw, (.046, .043, .050), zb(z), False, paint=seated, hue=HU[i % 3], chip=.4, jit=.05); SEAT.append((c, Rw, V(.046, .040, .050)))
        if two: c, Rw = onspine(z - .040 * np.sign(z - ZT), .108); K.block(c, Rw @ rot(0, tg.uniform(-5, 5), 0), (.044, .036, .045), zb(z), False, hue=('#b8586c', '#f0a088'), lit=.8, chip=.4, jit=.05)
        if i % 2 == 0: c, Rw = onspine(z - (.040 * np.sign(z - ZT) if two else 0), .172 if two else .094); K.block(c, Rw @ rot(0, tg.uniform(-9, 9), tg.uniform(-5, 5)), (.030, .030, .034), zb(z), False, hue=SAF, lit=.3, tap=-.10, chip=.4)
    p, n = K.hit(V(0, cy, ZT), V(0, 1, 0), .8); Rt = rot(-4, 0, 3); TC, tr_ = p - V(0, .050, 0), .152; HT = ('#b4566e', '#f2a88a')
    tower(TC, Rt, tr_, split([(-.02, .16, 1.12), (.16, .43, 1.)], .088), 9, 'spine', 'ring0', a_win=[(.335, a, .021, .036, 1.) for a in (.30, 1.55, -.62, -1.85, 3.1)], crown=1.24, mirror=False, mer=6, hue=HT, nodraw=lambda li, t: False)
    dg = unit(Rt[:, 0] * np.sin(.98) + Rt[:, 2] * np.cos(.98)); Rg = np.stack([np.cross(Rt[:, 1], dg), Rt[:, 1], dg], 1); GC = TC + Rt[:, 1] * .150 + dg * (tr_ * 1.12 + .018 + .10 * tr_); pane(GC, Rg, .044, .080, 'spine', True, n=12, dim=0.); arch(GC + Rg[:, 1] * .036, Rg, .044, .032, .028, 7, 2, 'spine', True, lh=.056, hue=('#d9763a', '#ffcf78'), lit=0.); K.block(GC - Rg[:, 1] * .092 + dg * .026, Rg, (.066, .013, .034), 'spine', True, hue=HU[0], lit=0., jit=.03); PW = tuple(GC)      # the gate: light falls out of it on both sides
    for i, (x, z, k) in enumerate(((.0, .200, 1.), (.080, .186, .7), (.158, .140, 1.1))):
        for sx in ((1,) if x == 0 else (1, -1)):
            if (i, sx) == (1, -1): continue      # this one has been knocked out
            p, n = K.hit(h(x * .92, -.02, z), V(x * 1.1, 1., .10), .8); n = unit(n * .3 + V(x * .75, 1., 0)); f_ = unit(V(x * 5, 0, 1.) - n * np.dot(V(x * 5, 0, 1.), n)); m = V(sx, 1, 1); R = np.stack([np.cross(n, f_), n, f_], 1) * m[:, None] * V(sx, 1, 1) @ rot(0, 0, tg.uniform(-11, 11)); c = (p + n * .014 * k * H) * m; K.block(c, R, V(.026, .034 * k * tg.uniform(.85, 1.1), .025) * H, 'head', False, paint=seated, hue=SAF if i != 1 else HU[0], tap=-.08, chip=.4); SEAT.append((c, R, V(.026, .030, .025) * H))
    LICH = [(K.hit(h(0, y_, z_), V(1, -.05, .20), .7)[0], r_) for y_, z_, r_ in ((-.090, .140, .036), (-.050, -.010, .028), (-.180, .060, .034))]
    # the tail ends in a drum of loose stones, far too heavy. It has never been lifted all the way
    CL = T[-1] + V(0, -.018, -.06); ax_ = unit(T[-1] - T[-2] + V(0, .05, 0)); s1 = V(1, 0, 0); RT_ = np.stack([s1, ax_, np.cross(s1, ax_)], 1); tower(CL, RT_, .195, [(-.02, .075, .62), (.075, .175, .92), (.175, .275, 1.)], 9, 'tail4', 'ring1', a_win=[(.225, 1.57, .030, .052, 1.0)], crown=1.20, mirror=False, mer=6, y0=.5, nodraw=lambda li, t: li == 2 and 3.3 < t % 6.283 < 4.1)
    for i, (a, k) in enumerate(((.9, .050), (3.3, .038))): c = CL + ax_ * .20 + V(np.sin(a) * .34, np.cos(a) * .22 + .10, 0); B(f'orb{i}', 'tail4', c); K.block(c, rot(50 * i, 60, 25), (k, k * .74, k * .86), f'orb{i}', False, hue=HU[i], chip=.5)
    for i in range(12): x, z = tg.uniform(-.24, .24), tg.uniform(-.50, .42); p, n = K.hit(V(0, cy, z), V(x * 2, 1, 0), .8); ek.tuft(K, p - V(0, .004, 0), tg.uniform(.05, .08), zb(z), seed=i, n=4, cols=('#2f5130', '#6f9a44', '#d3dc82'), wind=(0, -.3))
# ================================================================ nails, hide, pose
K.pal('nail', by(['#b98aa8', '#f2d0c0', '#fff2dc'], ['#b0567c', '#f0a07c', '#ffe0b4']), rough=.55)
for bone, q, a in NAILS: K.ball(q - V(0, .006, 0), by(.026, .038), 'nail', bone, sq=(1.05, .92, .72), R=rot(-20, np.degrees(a)))
K.keep = lambda A, N, q, P: smooth(1.1, .8, np.linalg.norm((q - V(0, -.09, by(.28, .30))) / V(.24, .13, .20), axis=1))
K.coat(by('#8f72bc', '#5f4080'), by('#a88cce', '#74529a'), by('#f8d2bc', '#c094b8'), 'plain', .050, 1., tone=.10, rough=.8, mouthc='#4a2048', marks=[K.m_below(by('#f9cdb0', '#b88cba'), by(.165, .38), by(.05, .10), .0), (lambda A, N, q, P: (smooth(-.30, -.12, q[:, 2]) * (A[:, 1] > by(.20, .42)) * by(.55, .8), by('#c89ac8', '#a0608c'), 0.)), K.m_head(by('#f4c6bc', '#dc9088'), (0, -.055, by(.235, .26)), (.24, .13, .22), .8)])
def step(J, dz, dy=0., toe=0.):
    R = lambda p, d: V(0, d[1] * np.cos(p) - d[2] * np.sin(p), d[1] * np.sin(p) + d[2] * np.cos(p)); D = [J[i + 1] - J[i] for i in range(3)]; goal = J[3] - J[0] + V(0, dy, dz); fn = lambda q: np.r_[(R(q[0], D[0]) + R(q[0] + q[1], D[1]) + R(toe, D[2]) - goal)[1:] * 20, q * .02]; a, c = least_squares(fn, [0., .05]).x; return [a, 0, 0], [c, 0, 0], [toe - a - c, 0, 0]
P_ = by(dict(chest=[-.03, .05, .03], neck=[-.10, .06, 0], head=[-.10, .06, -.12], tail0=[.10, .25, 0], tail1=[.05, .25, 0], tail2=[0, .2, 0]), dict(hips=[-.03, 0, .02], chest=[.02, -.04, 0], neck=[-.06, -.05, 0], head=[.02, -.05, .07], tail0=[-.02, .14, 0], tail1=[.0, .16, 0], tail2=[.0, .14, 0], tail3=[.02, .10, 0]))
for n, J, dz, dy, toe in by((('fR', F_, .05, .055, .4), ('fL', F_, .02, 0., 0.), ('bR', R_, .03, 0., 0.), ('bL', R_, -.03, .035, .5)), (('fR', F_, .09, 0., 0.), ('fL', F_, .01, .085, .5), ('bR', R_, .04, 0., 0.), ('bL', R_, -.09, 0., 0.))):
    for q, r in zip('abc', step(J, dz, dy, toe)): P_[n[0] + q + n[1]] = r
K.pose = P_; print('hard tris', sum(len(q[0][1]) * (1 + bool(q[3])) for q in K.parts), 'parts', len(K.parts))
from wonder import wonder
wonder(K, trace='dust', power=tuple(PW), reach=by(.12, .24))
