"""MAGIC 7. SCRYSTAL, the Fortune on the Ceiling (scry + crystal). Size 1 m.
ONE IDEA: a gecko that hangs head down from nothing and wears the evening upside down on its skin; only in the crystal ball that its tail has become does the same evening stand the right way up.
BODY: hills with a few lit windows lie over the rump, the last gold of the day round the waist, then rose, orchid and amethyst down to the first stars on neck and head. The tail thins out into clear glass and ends as a ball bigger than its head.
CANNOT BE: there is no wall. Where a toe rests, the air answers with a small ring of light, as if the evening were a pane one can walk on.
GECKO: star toes with soft pads, a frill along flanks and tail, lashes of soft skin over huge eyes with a slit, the head lifted off the wall to look at you. FACE: it knows already, and it is in a good mood about it.
Its ring: the glass ring round the ball. Motif: circle and lozenge (the cards of the fortune teller run down its back). Colour: 60 amethyst to rose, 30 dusk gold, 10 mint; only mint glows.
Power: the crystal ball at the tip of its tail, out of it cold mint light pours in a long bow round the body with the cards that are about to be drawn, Crystal Gaze (and The Future, All Of It)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from magickit2 import *
from eyes import alive
GLOW = '#9df0cf'
K = Beast('magic_07'); b = K.b; B = b.bone; K.alive = .04; K.shade = (.60, .48, .86); X_ = hexc
K.H = H = .60; Y = .165; K.hc = HC = V(0, .225, .570); K.S, K.L = Y, .3; h = K.h; e, c = K._e, K._c
# ============================================================ bones: one long line from the ball to the nose
JT = [-.40 - .165 * i for i in range(9)]; ZB = -1.930; RB = .235
for n, p, a in (('root', None, (0, 0, 0)), ('hips', 'root', (0, Y, -.30)), ('spine', 'hips', (0, Y, -.13)), ('spine1', 'spine', (0, Y, .04)), ('chest', 'spine1', (0, Y, .18)), ('neck', 'chest', (0, Y + .005, .305)), ('head', 'neck', (0, Y + .015, .425)), ('jaw', 'head', (0, .165, .50))): B(n, p, a)
for i in range(8): B(f'tail{i}', f'tail{i - 1}' if i else 'hips', (0, Y, JT[i]))
B('orb0', 'tail7', (0, Y, ZB)); K.nk = [V(0, Y, .305), HC]; K.nb = K.nk[0]; K.tail = [V(0, Y, z) for z in JT]
CHAIN = [f'tail{i}' for i in range(7, -1, -1)] + ['hips', 'spine', 'spine1', 'chest', 'neck', 'head']; CJ = [JT[8]] + JT[7:0:-1] + [JT[0], -.13, .04, .18, .305, .425]; SOFT = [.06] * 8 + [.07, .07, .07, .06, .055, .060]
smoothchain(K, CHAIN, CJ, SOFT, lambda P: P[:, 2]); cw = lambda P: [(n, q) for n, q in zip(CHAIN, hats(CHAIN, CJ, SOFT, P[:, 2]).T)]
# ============================================================ body: a drop with a waist, then the tail
UP = V(0, 1, 0)
b.slab('chest', V(0, Y, .25), V(0, Y, .12), .122, .146, UP, .74, .05); b.slab('spine1', V(0, Y, .12), V(0, Y, -.04), .146, .154, UP, .74, .06); b.slab('spine', V(0, Y, -.04), V(0, Y, -.22), .154, .130, UP, .74, .06); b.slab('hips', V(0, Y, -.22), V(0, Y, -.37), .132, .088, UP, .80, .06); b.cap('neck', V(0, Y, .24), V(0, Y + .02, .43), .102, .112, .06)
TR = [.078, .086, .080, .068, .056, .045, .035, .026, .016]
for i in range(8): b.cap(f'tail{i}', V(0, Y, JT[i] + (.05 if i == 0 else 0)), V(0, Y, JT[i + 1]), TR[i], TR[i + 1], .035)
# ============================================================ head: a soft wedge with two great domes and a long knowing mouth
e('head', (0, .030, -.03), (.285, .195, .315), .07); b.slab('head', h(0, .004, .10), h(0, -.030, .400), .245 * H, .118 * H, V(0, 1, .22), .62, .07); e('head', (.165, -.040, .03), (.115, .105, .175), .07); e('jaw', (0, -.112, .06), (.245, .080, .275), .05); b.slab('jaw', h(0, -.112, .12), h(0, -.092, .365), .205 * H, .112 * H, UP, .38, .05)
EC = V(.196, .088, .150); ER = .186; EL = unit(V(.55, .12, .82)); e('head', tuple(EC), (ER,) * 3, .05); c('head', (.10, .115, .30), (.045, .020, .40), .040, .022, .07)
K.mouth(-.108, .10, .56, .0050, .36, 1., bow=-.250)
EYES['scry'] = [(-1.06, -.10), (-.82, .26), (-.36, .68), (.16, .84), (.68, .70), (1.03, .26), (.98, -.24), (.66, -.64), (.10, -.84), (-.46, -.76), (-.88, -.46)]
K.look('scry', at=tuple(EC + EL * ER), look=tuple(EL), size=.163, top='#1c8f8a', low='#f7ffd0', tilt=3, lid=0, iris=(-.04, -.05, .92), pupil='#12062c', lash='#1b0d3e')
_d = K.dec[-1]; _D = b.arrays(); ECW, ERW = h(*EC), ER * H; SH = _d['shape']; IO = int(np.argmax(SH[:, 0])) + 1
def lidrow(pts, up, r, out, n=17, k=.014):
    c_ = catmull(np.c_[pts, pts[:, 0] * 0], n)[:, :2] + V(0, up); q_ = K.drop(_D, _d['o'] + (_d['u'] * c_[:, :1] + _d['v'] * c_[:, 1:]) * _d['z'], _d['d']) + _d['d'] * out * H; t_ = np.linspace(0, 1, n); R_ = r * H * (.42 + .58 * np.sin(PI * np.clip(t_ * .9 + .06, 0, 1)) ** .6)
    for i in range(n - 1): b.cap('head', q_[i], q_[i + 1], R_[i], R_[i + 1], k * H)
lidrow(SH[:IO] * V(.97, 1.), .04, .024, .003, k=.012); lidrow(SH[1:IO - 1] * V(.92, 1.0), .16, .024, -.014, k=.045); lidrow(np.vstack([SH[IO - 1:], SH[:1]]), -.045, .013, .002, k=.028)
# ============================================================ legs that swell and narrow, and star toes
PADS, FEET = [], []
def star_foot(q, j, a0, spread, L):
    ct = V(j[0], .026, j[2]); b.ell(q, ct, (.032, .019, .032), .02); FEET.append((q, V(j[0], 0, j[2])))
    for i in range(5):
        a = D2R(a0 + (i - 2) * spread); l = L * (1. - .10 * abs(i - 2) + .04 * (i == 3)); d = V(np.sin(a), 0, np.cos(a)); m = ct + d * l * .45 + V(0, .006, 0); t = ct + d * l; t[1] = .0165; b.cap(q, ct, m, .0155, .0125, .012); b.slab(q, m, t - d * .012, .0125, .0265, UP, .60, .010); b.ell(q, t, (.0290, .0155, .0330), .008, rot(0, np.degrees(a))); PADS.append((t, d))
FR = [V(.080, Y + .005, .195), V(.235, .185, .235), V(.330, .060, .355), V(.352, .030, .385)]; BK = [V(.066, Y, -.290), V(.235, .190, -.215), V(.300, .062, -.385), V(.330, .030, -.420)]
for n, J, par, r in (('f', FR, 'chest', (.056, .036, .045, .023)), ('b', BK, 'hips', (.070, .042, .050, .025))):
    K.pair(n + 'a', par, J[0]); K.pair(n + 'b', n + 'a', J[1]); K.pair(n + 'c', n + 'b', J[2]); m = lerp(J[0], J[1], .48) + V(0, .006, 0); b.cap(n + 'aR', J[0], m, r[0], r[0] * .98, .045); b.cap(n + 'aR', m, J[1], r[0] * .98, r[1], .025); m = lerp(J[1], J[2], .36) + V(.008, .004, 0); b.cap(n + 'bR', J[1], m, r[1], r[2], .014); b.cap(n + 'bR', m, J[2], r[2], r[3], .02); b.cap(n + 'cR', J[2], J[3], r[3], .020, .014)
star_foot('fcR', FR[3], 48, 52, .118); star_foot('bcR', BK[3], 112, 54, .124); K.freeze(); ARR = b.arrays()
# ============================================================ the pose: down an invisible wall, head lifted to look at you
YAW = .30; ex, en = V(np.cos(YAW), 0, -np.sin(YAW)), V(np.sin(YAW), 0, np.cos(YAW)); pane = lambda x, y, z=0.: ex * x + UP * y + en * z
K.pose = dict(hips=[PI / 2, YAW, 0]); rz = lambda *z: [V(0, Y, q) for q in z]
follow(K, ['hips', 'spine', 'spine1', 'chest'], rz(-.30, -.13, .04, .18, .305), [pane(*q) for q in ((0, 0), (.085, -.150), (.095, -.330), (.030, -.460), (-.075, -.550))])
follow(K, [f'tail{i}' for i in range(8)], [V(0, Y, z) for z in JT], [pane(*q) for q in ((0, 0), (-.115, .145, .0), (-.215, .310, .03), (-.215, .500, .08), (-.105, .660, .14), (.075, .735, .20), (.255, .700, .25), (.385, .570, .27), (.425, .390, .27))])
face(K, 'neck', pane(-.30, -.62, .74), pane(-.05, .6, .6)); face(K, 'head', pane(-.06, -.06, 1.), pane(.13, 1., 0))
swing(K, 'faR', en, .42); swing(K, 'fbR', en, -.25); swing(K, 'faL', en, .55); swing(K, 'fbL', en, -.25); swing(K, 'baR', en, -.30); swing(K, 'baL', en, -.42); swing(K, 'bbL', en, .3)
K.pose['jaw'] = [0., 0, 0]; MP = posed(K); BC = onto(K, 'orb0', V(0, Y, ZB), MP); hp_ = onto(K, 'head', HC, MP)
# ============================================================ sheets: frill, rings of light, the ball, the bow of mint light
C = Cloth(K); MINT, GOLD, NIGHT = X_('#9df0cf'), X_('#ffd76a'), X_('#1d0f4a')
DUSK = ['#ffdc78', '#ffb068', '#ff8492', '#e071bd', '#a65cd0', '#7a48c8', '#51309e', '#2f1c74', '#1e1256']
def p_ring(t, x):
    r = np.hypot(2 * x - 1, 2 * t - 1); a = np.arctan2(2 * t - 1, 2 * x - 1); al = .95 * gauss(r, .50, .030) + .55 * gauss(r, .72, .018) * (.6 + .4 * np.cos(a - 1)) + .30 * gauss(r, .92, .013) * (.5 + .5 * np.cos(a + 2)) + .55 * np.exp(-(r / .36) ** 2) + .16 * smooth(.55, .0, r); cc = R3(['#ffffff', '#d6ffe9', '#8df0cf', '#6fd6e6'], r * 1.1); return cc, np.clip(al, 0, 1) * smooth(1., .97, r), cc * .85
def p_halo(t, x): r = np.hypot(2 * x - 1, 2 * t - 1); cc = R3(['#eafff4', '#9df0cf', '#7ac0f0'], r); return cc, .50 * np.exp(-(r / .52) ** 2) * smooth(1., .8, r), cc * .7
def p_spark(t, x): g = star(2 * x - 1, 1 - 2 * t, .7); cc = mix(np.tile(MINT, (*t.shape, 1)), V(1, 1, 1), smooth(.2, .7, g)); return cc, g, cc
def p_frill(t, x):  # x runs from the skin (0) to the hem (1), t along the body
    f = np.abs(((t * 34) % 1) - .5) * 2; ve = smooth(.86, 1., f) * smooth(.95, .5, x); n = nz(t, x, 14, 2, 3); cc = R3(['#7a48c8', '#b572e0', '#f0a8e0', '#c8fff0'], x * 1.05 + .12 * (n - .5)); cc = mix(cc, X_('#ffe6fb'), .55 * ve + .7 * gauss(x, .955, .03)); return cc, np.clip(.94 - .42 * smooth(.15, .85, x) + .3 * ve + .4 * gauss(x, .955, .03), 0, 1) * smooth(1., .985, x), cc * (.05 + .30 * smooth(.3, 1., x))[..., None]
def p_beam(t, x):
    a = np.abs(2 * x - 1); s1, s2 = nz(t, x, 3., 8., 5), nz(t, x, 10, 2.4, 6, 3); al = smooth(1., .15, a) * (.14 + .40 * np.exp(-((2 * x - 1) / .30) ** 2) + .50 * smooth(.50, .72, s1)) + .6 * gauss(a, .72 + .10 * np.sin(t * 17), .03) * smooth(.4, .65, s2); al = al * smooth(0, .03, t) * smooth(1., .55, t); cc = mix(R3(['#f2fff9', '#a8f5d8', '#8fe6e0', '#a9c8ff', '#c9a8ff'], t), V(1, 1, 1), .5 * smooth(.6, .8, s1)); return cc, np.clip(al, 0, 1), cc * .8
def p_card(t, x):  # a card of light: a frame, a lozenge, and in it the thing that will happen (moon, star, drop)
    k = (np.floor(x * 3)).astype(int); u, v = (x * 3 % 1) * 2 - 1, 1 - 2 * t; q = np.maximum(np.abs(u) / .94, np.abs(v) / .97); al = .42 + .5 * smooth(-1, 1, v); cc = R3(['#7a48c8', '#a06be0', '#6fd6d8', '#c8fff0'], .5 + .5 * v); fr = gauss(q, .88, .035); lz = np.abs(u) / .62 + np.abs(v) / .60; m = np.zeros(t.shape)
    m = np.where(k == 0, smooth(.33, .30, np.hypot(u, v * 1.45)) * smooth(.27, .30, np.hypot(u - .13, (v - .06) * 1.45)), m); m = np.where(k == 1, star(u, v * 1.45, .55), m); m = np.where(k == 2, smooth(.03, -.02, np.hypot(u, (v + .08) * 1.45) - .22 * (1 - .95 * smooth(-.05, .42, v))), m); g = np.clip(fr + .9 * gauss(lz, 1., .05) + m, 0, 1); cc = mix(cc, X_('#fffbe0'), g); return cc, np.clip(al + g, 0, 1) * smooth(1., .985, q), cc * (.35 + .6 * g)[..., None]
C.atlas('light', 1024, 1024, dict(ring=(0, 0, .25, .25, p_ring), halo=(.25, 0, .5, .25, p_halo), spark=(.5, 0, .625, .125, p_spark), card=(.5, .125, .75, .25, p_card), beam=(.75, 0, 1., 1., p_beam), frill=(.5, .25, .75, 1., p_frill)))
# ---- frill along the flanks and the tail, in soft round lobes
def lobes(z0, z1, n, W, root, side_y=0.):
    m = n * 8 + 1; z = np.linspace(z0, z1, m); t = np.linspace(0, 1, m); r = root(z); lo = np.abs(np.sin(PI * n * t)) ** .55; w = W * np.sin(PI * np.clip(t * .94 + .03, 0, 1)) ** .5 * (.36 + .64 * lo); q = np.linspace(0, 1, 6); P = np.stack([np.stack([r * .86 + w * k + r * .14 * (k > 0), Y - .012 + side_y + w * (.30 * k * k + .10 * np.sin(z * 60) * k * k), z - .30 * w * k * k], 1) for k in q], 1); C.sheet('frill', P, np.tile(t[:, None] * abs(z1 - z0) / 1.3, (1, 6)), np.tile(q, (m, 1)), cw, mirror=True)
lobes(.150, -.205, 5, .080, lambda z: np.interp(z, [-.22, -.04, .12, .25], [.128, .150, .146, .124])); lobes(-.43, -1.60, 11, .098, lambda z: np.interp(-z, [-q for q in JT], TR))
# ---- toes: rings of light on nothing
for bn, p in FEET:
    for sg in (1, -1): P, t, x = disc(p * V(sg, 0, 1) + V(0, .004, 0), (0, 1, 0), .205, u=(0, 0, 1)); C.sheet('ring', P, t, x, bn if sg > 0 else bn[:-1] + 'L')
# ---- the ball: the evening the right way up, looked at through clear glass
def p_scene(t, x):  # x runs once round the ball, t from its top to its foot: the evening is there from every side
    q = (x - .5) * TAU; v = 1 - 2 * t; k = np.sqrt(np.clip(1 - v * v, .02, 1)); ne = lambda ft, fr, sd, o=4: noise3(np.c_[(np.cos(q) * k * fr).ravel(), (v * ft).ravel(), (np.sin(q) * k * fr + sd).ravel()], 1., o).reshape(t.shape); w1, w2 = ne(1.5, .9, 3), ne(7., 1.2, 9)
    cc = R3(DUSK, (v + .24) / 1.02 + .06 * (w1 - .5)); cc = mix(cc, R3(['#ffe9a8', '#ffb09c', '#f088c4'], (v + .2) / .6), .75 * smooth(.50, .70, w2) * smooth(-.2, -.05, v) * smooth(.5, .1, v)); cc = mix(cc, X_('#fff0b8'), .8 * np.exp(-((v + .20) / .10) ** 2)); g = np.zeros(t.shape); rg = np.random.default_rng(4); wrap = lambda d: (d + PI) % TAU - PI
    for _ in range(70): p, w = rg.uniform(-PI, PI), rg.uniform(.24, .88); g = np.maximum(g, star(wrap(q - p) * np.sqrt(1 - w * w), (v - w) / np.sqrt(1 - w * w), rg.choice([.05, .08, .14], p=[.6, .3, .1])))
    mq, mv = wrap(q - .05) * .89, (v - .44) / .89; mo = smooth(.165, .155, np.hypot(mq + .22, mv)) * smooth(.128, .140, np.hypot(mq + .155, mv - .045)); cc = mix(cc, V(1, 1, .95), np.clip(g + mo, 0, 1)); em = cc * (.30 + .45 * np.exp(-((v + .15) / .25) ** 2))[..., None]; em = mix(em, X_('#fff6d8'), np.clip(mo + g, 0, 1))
    for y0, a1, f1, ph, co in ((-.24, .07, 4, .4, '#8a4fc0'), (-.36, .08, 5, 2.2, '#5a2fa0'), (-.52, .06, 3, 4.0, '#2a1668')): hl = y0 + a1 * np.sin(q * f1 + ph) + .03 * np.sin(q * 11 + ph); m = smooth(-.008, .008, hl - v); cc = mix(cc, X_(co), m); em = em * (1 - m)[..., None] + X_(co) * (m * .22)[..., None]
    for i in range(34): p, w = i / 34 * TAU - PI + rg.uniform(-.07, .07), rg.uniform(-.74, -.50); d1, d2 = wrap(q - p) * np.sqrt(1 - w * w), (v - w) / np.sqrt(1 - w * w); m = smooth(1.2, .8, np.maximum(np.abs(d1) / .020, np.abs(d2) / .028)); gl = np.exp(-(d1 ** 2 + d2 ** 2) / .055 ** 2); cc = mix(cc, X_('#ffe08a'), np.clip(m + .35 * gl, 0, 1)); em = mix(em, X_('#ffd070'), np.clip(m + .35 * gl, 0, 1))
    return cc * .75, 1, em
C.pic('scene', 1024, 512, p_scene, blend=False, double=False, rough=.6)
def p_shell(t, x):  # one whole skin of glass: t from its top to its foot, x once round
    q = (x - .5) * TAU; th = t * PI; k = np.sin(th); hi = np.zeros(t.shape)
    for i in range(3): dq = (q - (-.62 + i * TAU / 3) + PI) % TAU - PI; hi = np.maximum(hi, smooth(1.15, .55, np.hypot((dq * k + .5 * (th - .95)) / .15, (th - .95 - .3 * dq) / .24))); hi = np.maximum(hi, .75 * smooth(1.15, .55, np.hypot(((dq - 1.15) * k) / .20, (th - 2.25 + .35 * (dq - 1.15)) / .07)))
    top, low = np.exp(-(th / .62) ** 2), np.exp(-((PI - th) / .55) ** 2); cc = mix(R3(['#c9b4ff', '#e6fff6', '#9df0cf'], t), V(1, 1, 1), hi); return cc, np.clip(.07 + .50 * top + .42 * low + .88 * hi, 0, 1), cc * (.10 + .35 * top + .35 * low + .75 * hi)[..., None]
C.pic('shell', 768, 384, p_shell, double=False, rough=.12)
CAM = unit(V(np.sin(D2R(30)), .05, np.cos(D2R(30)))); th, ph = np.meshgrid(np.linspace(.001, PI - .001, 25), np.linspace(-PI, PI, 49), indexing='ij'); sx = unit(np.cross(UP, CAM)); sz = np.cross(sx, UP); d = UP * np.cos(th)[..., None] + (sz * np.cos(ph)[..., None] + sx * np.sin(ph)[..., None]) * np.sin(th)[..., None]
P = BC + d * RB * .955; C.sheet('scene', P, .5 - .5 * np.cos(th), ph / TAU + .5, 'orb0', posed=True)
C.sheet('shell', BC + d * RB, th / PI, ph / TAU + .5, 'orb0', posed=True)
P, t, x = disc(BC - CAM * .26, CAM, .50); C.sheet('halo', P, t, x, 'orb0', posed=True)
# ---- the bow of mint light with the cards that are about to be drawn
BOW = [BC + pane(.02, -.18, .06), BC + pane(.12, -.40, .10), BC + pane(.11, -.68, .16), BC + pane(-.10, -.98, .28), BC + pane(-.46, -1.10, .32), BC + pane(-.82, -.98, .20), BC + pane(-.98, -.70, .02), BC + pane(-.96, -.42, -.05)]; BV = catmull(BOW, 80); BT = unit3(np.gradient(BV, axis=0))
for i, (w, tw, ph) in enumerate(((.105, 5.5, 0.), (.070, -6.5, 1.8))): P, t, x = ribbon(BV, np.array([.35, .8, 1., 1., .8, .5, .2]) * w, CAM, m=80, nx=7, cup=.3, ruf=.12, waves=4, roll=[.9 * np.sin(q * tw + ph) for q in np.linspace(0, 1, 12)]); C.sheet('beam', P, t, x, 'orb0', posed=True)
for i, (u, off, tilt) in enumerate(((.20, .03, .25), (.36, -.02, -.2), (.50, .03, .3), (.63, -.03, -.35), (.76, .03, .3), (.88, -.01, -.3))):
    j = int(u * 79); s_ = .070 * (1 - .45 * u); o = BV[j] + CAM * .05 + UP * off; f = frame(CAM + V(.5 * np.sin(i * 2.1), .3 * np.cos(i * 1.7), 0), UP * np.cos(tilt) + unit(np.cross(UP, CAM)) * np.sin(tilt)); g = np.array([[o + f @ V((q - .5) * 2 * s_, (.5 - w) * 3 * s_, .25 * s_ * (2 * q - 1) ** 2) for q in np.linspace(0, 1, 5)] for w in (0, .5, 1.)]); C.sheet('card', g, np.array([[0.], [.5], [1.]]), (np.linspace(0, 1, 5)[None] * .98 + .01 + i % 3) / 3, 'orb0', posed=True)
RG = np.random.default_rng(5)
for i in range(26): j = int(RG.uniform(.02, .95) * 79); p = BV[j] + RG.normal(0, .055, 3); P, t, x = disc(p, CAM, RG.choice([.014, .020, .034], p=[.5, .35, .15]), seg=8, k=2); C.sheet('spark', P, t, x, 'orb0', posed=True)
K.lift = .16   # it hangs in the air; the floor stays empty
K.pal('lash', ['#5a35a8', '#a070e0', '#d8c4ff', '#c8fff0'], rib='#f0dcff', glow=(.0, .30), rough=.75); K.pal('cup', ['#8a5cd8', '#c8b0f8', '#dffff4'], glow=(.02, .22), rough=.6)
# ---- lashes: soft points of skin from the brow down the side of the neck
for i in range(7):
    u = i / 6; a = D2R(lerp(-52, 74, u)); d = _d['u'] * np.sin(a) + _d['v'] * np.cos(a); p = ECW + (unit(d * .93 + _d['d'] * .30)) * ERW * 1.02; L = H * lerp(.10, .20, np.sin(PI * (.12 + .75 * u)))
    K.leaf(p - d * .008, unit(d * .75 + V(.10, .35, -.85)), d, L, H * .036, 'lash', 'headR' if False else 'head', 'leaf', .30, .0, .25, thick=.003, m=9)
for i in range(6):
    u = i / 5; z = lerp(.420, .215, u); p, n_ = K.hit(V(0, Y + .01, z), V(.78, .62, 0), .4); K.leaf(p - n_ * .006, unit(n_ * .75 + V(.1, 0, -.75)), n_, lerp(.070, .036, u), lerp(.015, .010, u), 'lash', 'neck' if z > .30 else 'chest', 'leaf', .25, 0, .25, thick=.0025, m=8)
# ---- the tail holds the ball like a bud: five soft points of half clear skin
for i in range(5):
    a = i / 5 * TAU + .3; d = V(np.cos(a), np.sin(a), 0); th = np.linspace(.05, 1.02 if i % 2 else .80, 6); o = V(0, Y, ZB); pts = [o + (V(0, 0, 1) * np.cos(q) + d * np.sin(q)) * RB * 1.012 for q in th]; K.hard2(pts, [.016, .022, .021, .016, .010, .002], 'cup', 'tail7', mirror=False, flat=1., n=18, seg=9, up=tuple(np.cross(d, V(0, 0, 1))))
# ============================================================ paint of the living skin
SPOT = [(z, .0235 * s_) for z, s_ in ((.262, .72), (.205, .95), (.140, 1.15), (.068, 1.32), (-.010, 1.42), (-.088, 1.38), (-.163, 1.24), (-.232, 1.05), (-.292, .86), (-.345, .70))]
PT = np.array([p for p, _ in PADS]); PTK = cKDTree(PT)
def _skin(P, N):
    n = len(P); q = K.hp(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; z = P[:, 2]; em = np.zeros((n, 3)); w1, w2 = noise3(P, 4., 3) - .5, noise3(P * V(3.2, 1.5, 12.), 1.2, 4)
    core = smooth(.175, .145, A[:, 0]) * (z < .33); hd = smooth(.36, .44, z); limb = smooth(.125, .19, A[:, 0]) * (1 - hd) * (z > -.6)
    s = (z + .270) / .80 + .05 * w1; c = ramp(DUSK[:-1], s); cl = smooth(.52, .72, w2) * smooth(-.27, -.20, z) * smooth(.24, .05, z); c = mix(c, ramp(['#ffe49a', '#ffb49a', '#ff96c4'], (z + .25) / .4), .75 * cl); gl = np.exp(-((z + .235) / .070) ** 2); c = mix(c, X_('#ffd970'), .85 * gl); em += c * (.42 * gl + .16 * cl + .10 * smooth(-.26, -.2, z) * smooth(.25, .0, z) * core)[:, None]
    # the hills lie over the rump, upside down: their tops point to the head
    an = np.arctan2(P[:, 0], P[:, 1] - Y)
    for z0, a1, f1, ph, co in ((-.262, .018, 3., .4, '#a04fc0'), (-.306, .024, 4., 2.0, '#6328a4'), (-.356, .020, 3., 4.1, '#331a70')): ln = z0 + a1 * np.sin(an * f1 + ph) + .006 * np.sin(an * 9 + ph); m = smooth(.0035, -.0035, z - ln); c = mix(c, X_(co), m); em *= (1 - m)[:, None]
    tl = smooth(-.40, -.60, z); c = mix(c, ramp(['#43247f', '#5a35a8', '#8458cc', '#b08cec', '#c8e4f8', '#dffff4'], (-z - .45) / 1.40), tl); em += c * (.30 * smooth(-1.2, -1.85, z))[:, None]
    for i, (z0, a0) in enumerate(((-.352, .25), (-.366, -.30), (-.398, .70), (-.404, .08), (-.425, -.62), (-.440, .38), (-.470, -.15), (-.392, -1.0), (-.415, 1.15))): d = np.hypot((z - z0), (an - a0) * .075); m = smooth(.0052, .0038, np.maximum(np.abs(z - z0), np.abs(an - a0) * .075 * 1.3)); g = .4 * np.exp(-(d / .013) ** 2); c = mix(c, X_('#ffe08a'), np.clip(m + g, 0, 1)); em = mix(em, X_('#ffcf62'), np.clip(m + g, 0, 1) * .9)
    # limbs: from the colour of the place they grow from into lilac and mint finger tips
    fd = np.minimum(np.linalg.norm(A - FR[3], axis=1), np.linalg.norm(A - BK[3], axis=1)); lc = ramp(['#a8f2dc', '#8fcff0', '#9c86e8', '#8a58d4', '#7a48c8'], fd / .24); c = mix(c, lc, limb)
    # head: amethyst crown, orchid cheek, pale lilac chin
    hc_ = ramp(['#e8d4ff', '#c79cf2', '#9a62dc', '#7340c0', '#55309f'], np.clip((q[:, 1] + .20 + .10 * w1 + .10 * smooth(.30, -.30, q[:, 2])) / .46, 0, 1)); c = mix(c, hc_, hd); bl = np.exp(-(np.linalg.norm((Q - V(.215, -.055, .225)) / V(.10, .055, .12), axis=1)) ** 2) * hd; c = mix(c, X_('#ff8fd0'), .55 * bl)
    un = smooth(.15, -.55, N[:, 1]) * (1 - hd) * (A[:, 0] < .14) * (z > -.42); c = mix(c, X_('#ecd6ff'), .6 * un)
    # first stars on neck, shoulders and crown
    bs = np.floor(P / .034).astype(np.int64); hh = (bs[:, 0] * 73856093) ^ (bs[:, 1] * 19349663) ^ (bs[:, 2] * 83492791) ^ 11; g3 = np.stack([((hh * k) % 1009) / 1009. for k in (1103, 7477, 3571)], 1); ds = np.linalg.norm(P - (bs + .25 + .5 * g3) * .034, axis=1); st = smooth(1.1, .6, ds / (.0032 * (.55 + g3[:, 0]))) * (g3[:, 1] > .52) * smooth(.10, .26, z) * smooth(.10, .5, N[:, 1]) * (1 - limb) * (1 - smooth(.10, .25, q[:, 2])); c = mix(c, X_('#f4fff8'), st); em = mix(em, X_('#e6fff4'), st * .8)
    # the cards run down its back: lozenges of mint with a gold edge
    for z0, r in SPOT:
        d = np.abs(z - z0) / (r * 1.25) + A[:, 0] / r; m = smooth(1.04, .96, d) * (N[:, 1] > .2); e_ = gauss(d, 1.10, .085) * (N[:, 1] > .2); c = mix(c, X_('#ffe09a'), .9 * e_); c = mix(c, ramp(['#effff6', '#9df0cf', '#5fd0c0'], d), m); em = mix(em, MINT * .55 * smooth(1.1, .1, d)[:, None], m)
    # soft beaded skin
    pb = noise3(P, 95., 2) - .5; bd = noise3(P, 42., 2) - .5; _, br, be = cracks(P, .0125, 3, .3); be = np.clip(be, 0, 1); bk = 1 - .55 * hd * smooth(-.1, .2, q[:, 2]); c = c * (1 + (.10 * pb + .10 * bd + .20 * (br - .5) + .30 * (smooth(0, .5, be) - .7)) * bk)[:, None]; hm = .0009 * pb + .0010 * bd + .0030 * smooth(0, .7, be) * bk; ro = np.full(n, .62) + .1 * bd
    # pads: drops of mint light
    D, j = PTK.query(A); tb = smooth(.040, .024, D) * (P[:, 1] < .04); c = mix(c, ramp(['#f4fffa', '#a8f5d8', '#6fd8d0'], D / .036), tb); em = em * (1 - tb)[:, None] + MINT * (tb * .30)[:, None]
    # eye socket, folds, lips, nostrils, line of light over the lip
    er = np.linalg.norm(Q - EC, axis=1) / ER; so = smooth(1.42, 1.02, er) * hd; c = mix(c, X_('#4a2590'), .55 * so * smooth(.55, -.10, (Q[:, 1] - EC[1]) / ER)); fo = sum(k_ * gauss(er, r_, .030) for r_, k_ in ((1.30, 1.), (1.46, .6))) * hd * smooth(.1, -.5, (Q[:, 1] - EC[1]) / ER); hm -= .0014 * fo; c = c * (1 - .25 * fo)[:, None]
    lz = (P[:, 1] - K.my(P)) / H; fr = smooth(.06, .14, q[:, 2]) * (q[:, 2] < K.mz[1]) * hd; lp = gauss(np.abs(lz), .022, .012) * fr; c = mix(c, X_('#d6b4ff'), .45 * lp); hm += .0018 * lp; c = mix(c, X_('#3a1a72'), smooth(.0130, .0050, np.abs(lz)) * fr); no = np.linalg.norm((Q - NOS) / V(.014, .010, .016), axis=1); c = mix(c, X_('#2a1160'), smooth(1.3, .7, no)); hm -= .002 * smooth(1.2, .6, no)
    for x0, y0, z0, r in ((.000, .205, .02, .030), (.052, .185, .06, .015), (.040, .150, .16, .012)): d = np.abs(q[:, 2] - z0) / (r * 1.3) + np.abs(Q[:, 0] - x0) / r; m = smooth(1.05, .95, d) * (N[:, 1] > .1) * hd; c = mix(c, X_('#b8f8e0'), m); em = mix(em, MINT * .45, m)
    return c, hm, ro, em
def push(P, D_):
    P = np.array(P, float); D_ = unit3(np.array(D_, float))
    for _ in range(40): P = P - D_ * field(ARR, P)[:, None] * .9
    return P
NOS = (push([h(.052, .020, .75)], [(0, .1, 1)])[0] - HC) / H
K._skin = _skin
# ============================================================ the eye: mint evening light, a tall slit with a waved edge
_ep = hero_.eye_paint
def eye_paint(x, y, shape, **k):
    ix, iy, ir = k['iris']; c, e_ = _ep(x, y, shape, **{**k, 'slit': 0, 'spark': 0., 'edge': .075}); a_ = c[..., 3]; ins = smooth(.012, -.012, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape) + .02); u, v = (x - ix) / ir, (y - iy) / ir; r = np.hypot(u, v); an = np.arctan2(u, v)
    g = R3(['#fff3b0', '#d8ffc8', '#8df0cf', '#3cc0c0', '#2a78b8', '#2b2f86'], (r - .18) / .86); ray = .5 + .5 * np.cos(an * 46 + 2.5 * np.sin(an * 7)); g = g * (1 - .18 * ray * smooth(.3, .6, r))[..., None]; g = mix(g, X_('#ffd76a'), .55 * gauss(r, .60 + .03 * np.sin(an * 9), .035)); hw = (.155 + .030 * np.cos(v * 21)) * np.sqrt(np.clip(1 - (v / .80) ** 2, 0, 1)); pu = np.abs(u) - hw; g = mix(g, X_('#fff8d0'), .7 * smooth(.09, .01, pu) * (np.abs(v) < .84)); g = mix(g, X_(k['pupil']), smooth(.012, -.012, pu) * (np.abs(v) < .80)); q = mix(c[..., :3], g, ins); return alive(np.dstack([q, a_]), g * .24 * ins[..., None], x, y, iris=(ix, iy, ir), calm=1, light=(-.34, .30), edge=.075, glint=.8)
hero_.eye_paint = eye_paint; _ey = K._eyes
def _eyes(iris, one, S=512): p = _ey(iris, one, S); v = p['v']; c_ = ECW * np.where(v[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = unit3(v - c_); p['n'] = d; p['v'] = c_ + d * (ERW + .0022); p['rough'] = .85; return p
K._eyes = _eyes
from wonder import wonder
wonder(K, power=(0, Y, ZB), reach=.34, colors=['#2a1668', '#7a48c8', '#9df0cf'])
K.save(res=.0050, tris=60000, head_tex=1.7)
