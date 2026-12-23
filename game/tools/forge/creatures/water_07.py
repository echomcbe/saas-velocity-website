"""WATER 7. MANTASTRA the manta ray, the Night Carpet: a piece of the night sky, seen through deep water, that learned to swim so it could show lost people the way.

ONE IDEA: its back is a map of the night. Through the back you look into a deep midnight sky; over it floats the one line a drowning navigator drew with a finger, star to star, and it points home.
IMPOSSIBLE BODY: the sky is open in the back, and towards the hem the wings thin out into running water with a foam edge.
INVENTED OUTLINE: a soft diamond with long swept tips that curl, two scrolled fins like a horned moon at the head, a ribbon tail longer than the body.
FACE: a broad quiet front, a deep-set eye under a pearl tide line, a mouth that goes from side to side and nearly smiles.
RING: the stars themselves, joined by one calm line.
MOTIF: the long curve. Big: the wings. Medium: scrolled fins, ribbon. Small: the finger line, rows of fine pearl dots.
SIZE: nine metres. Small eye, fine pattern, a slow heavy wing.
DIFFERENT from the class: the only flat, flying one, banked so that one sees its back; magic is a sky and a drawn line.
Power: the middle of the star map on the back, stars rise out of it and gather in the hem, Star Leap and The Sky Upside Down.
COLOUR: 60 midnight blue-teal, 25 sea green to aqua, 10 pearl, 5 white starlight.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from water_a_kit import *
GLOW = '#5fd6e6'
Y = 1.75; K = Sea('water_07'); W = K.W; b = K.b; B = b.bone; K.lift = .25; K.shade = (.42, .60, .74); K.alive = .05
NIGHT, DEEP, TEAL, AQUA, PEARL, MINT, WHITE, LILAC = [X(q) for q in ('#061026', '#0c2f52', '#12707f', '#62dcd8', '#eef8f4', '#b5e6de', '#ffffff', '#6f7fe0')]
K.H = H = 1.0; K.hc = V(0, Y + .02, .60); K.S, K.L = Y, 1.; K.nk = [V(0, Y, .5)]; K.nb = V(0, Y, .4); K.tail = [V(0, Y, -.8)] * 2; h = K.h
B('root', None, [0, Y, 0]); B('body0', 'root', [0, Y, .10]); B('head', 'body0', [0, Y, .42]); B('jaw', 'head', [0, Y - .10, .56]); B('back', 'root', [0, Y, -.45]); p_ = 'back'
for i in range(9): p_ = B(f'tail{i}', p_, [0, Y + .02, -1.0 - .36 * i])
for n, par, x, y in (('fa', 'body0', .22, .0), ('fb', 'fa', .66, .04), ('fc', 'fb', 1.10, .09), ('fd', 'fc', 1.52, .10)): K.pair(n, par, V(x, Y + y, -.08 - .12 * x))
# ------------------------------------------------ the wing: front edge, hem, height and thickness from the middle to the tip
SX = [0, .22, .50, .85, 1.20, 1.50, 1.75, 1.95, 2.12, 2.34]
LE = PI(SX, [.46, .50, .60, .62, .42, .08, -.34, -.78, -1.22, -1.80]); TE = PI(SX, [-1.12, -1.14, -1.12, -1.05, -1.00, -1.02, -1.12, -1.28, -1.50, -1.86]); WY = PI(SX, [.02, .02, .07, .18, .26, .27, .29, .37, .52, .84]); TH = PI(SX, [.230, .215, .165, .108, .068, .042, .026, .017, .012, .007])
for x in np.r_[np.linspace(.02, 1.5, 48), np.linspace(1.53, 2.32, 40)]:      # thin lenses side by side, so front edge and hem follow the drawn curves exactly
    bn = 'body0' if x < .24 else 'faR' if x < .68 else 'fbR' if x < 1.10 else 'fcR' if x < 1.52 else 'fdR'; sl = float(WY(x + .01) - WY(x - .01)) / .02; b.ell(bn, V(x, Y + WY(x), (LE(x) + TE(x)) / 2), V(.115 if x < 1.5 else .085 if x < 2 else .05, float(TH(x)), float(LE(x) - TE(x)) / 2), .020, rot(0, 0, np.degrees(np.arctan(sl))))
# the leading edge: thick flesh at the shoulder that thins out to nothing at the tip
LX = np.r_[np.linspace(.10, 1.5, 24), np.linspace(1.6, 2.30, 12)]; LR = np.interp(LX, [.1, .5, 1.0, 1.5, 2.0, 2.3], [.125, .120, .085, .045, .018, .007]); LP = np.stack([LX, Y + WY(LX) + LR * .10, LE(LX) - LR * 1.5 - .02], 1)
for i in range(len(LX) - 1): x = LX[i]; b.cap('body0' if x < .24 else 'faR' if x < .68 else 'fbR' if x < 1.10 else 'fcR' if x < 1.52 else 'fdR', LP[i], LP[i + 1], LR[i], LR[i + 1], .10 if x < 1.5 else .03)
# trunk: a low keel that runs from the brow to the tail, shoulders that carry the wing
b.ell('body0', (0, Y + .06, .06), (.27, .185, .62), .16); b.ell('back', (0, Y + .04, -.48), (.17, .13, .46), .14); b.ell('body0', (.30, Y + .07, .08), (.20, .10, .40), .14)
TP = polyline([(0, Y + .03, -.80), (0, Y + .03, -1.10), (0, Y + .02, -1.40), (0, Y + .02, -1.75)], 12)
for i in range(11): b.cap(f'tail{min(8, int(i * .34))}' if i else 'back', TP[i], TP[i + 1], np.interp(i, [0, 11], [.085, .030]), np.interp(i + 1, [0, 11], [.085, .030]), .06)
# small pelvic fins, two blades beside the tail root
for i in range(1): b.slab('back', V(.10, Y + .01, -.90), V(.24, Y - .01, -1.22), .11, .02, V(.1, 1, 0), .20, .05)
# ------------------------------------------------ the head: a broad brow, cheeks that carry the eyes, a long quiet mouth
e_, c_ = K._e, K._c
e_('head', (0, .025, .00), (.33, .135, .26), .12); e_('head', (0, .010, .190), (.285, .078, .115), .08)
e_('head', (.270, .070, .020), (.095, .080, .125), .07); c_('head', (0, .120, -.10), (0, .070, .16), .090, .055, .10)      # the mounds that carry the eyes, a ridge between them
c_('head', (.238, .112, .105), (.300, .155, -.055), .024, .034, .09)
c_('body0', (.10, .075, -.20), (.24, .085, -.17), .075, .070, .12)      # fills the sharp valley between brow and shoulder
e_('jaw', (0, -.075, .10), (.265, .050, .170), .05); K.nos = []; K.nz = .3
b.cut('jaw', h(0, -.012, .27), np.array([.245, .011, .11]) * H, .014, rot(5))
# scrolled fins: slim leaves that roll up at the end like the horns of a moon
CF = polyline([(.170, Y + .025, .66), (.265, Y + .025, .84), (.330, Y + .03, 1.01), (.425, Y + .05, 1.120), (.545, Y + .065, 1.08), (.595, Y + .080, .965), (.535, Y + .085, .880), (.455, Y + .090, .910), (.462, Y + .095, .985)], 34); CR = PI(np.linspace(0, 1, 7), [.135, .098, .070, .050, .034, .020, .006])(np.linspace(0, 1, 34)); K.pair('cfa', 'head', CF[0]); K.pair('cfb', 'cfa', CF[9]); K.pair('cfc', 'cfb', CF[18])
CT = unit3(np.gradient(CF, axis=0)); CN = carry(CT, V(-.25, 1, 0))
for i in range(33): T = CT[i]; m = CN[i]; b.slab(('cfa', 'cfb', 'cfc')[min(2, i // 10)] + 'R', CF[i], CF[i + 1], CR[i], CR[i + 1], unit(m - T * (m @ T)), .42, .12 if i < 3 else .05 if i < 6 else .006)
K.look('wild', at=(.338, .098, .075), look=(.66, .40, .64), size=.078, top='#0e4a66', low='#9ff4ea', tilt=10, lid=0, slit=0, lash='#050b16')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#0f5a62', low='#6fd8c4', pupil='#02080c', lash='#07333b', slit=0, iris=(.02, .0, .92), glow=.35, spark=0); return pupil(alive(c, e, x, y, iris=(.02, .0, .92), pupil=None), x, y, (.02, .02), (.52, .25))
hero._ep = hero.eye_paint; hero.eye_paint = eye
# the upper lid: one smooth fold over the whole eye
D_ = K.dec[-1]; tp = D_['shape'][:int(np.argmax(D_['shape'][:, 0])) + 1]; lc = catmull(np.c_[tp, tp[:, 0] * 0], 24)[:, :2] + V(0, .13)[:2]; lq = D_['o'] + (D_['u'] * lc[:, :1] + D_['v'] * lc[:, 1:]) * D_['z']; ld = (K.drop(b.arrays(), lq, D_['d']) - lq) @ D_['d']; tt = np.linspace(-1, 1, 24); cf_ = np.polyfit(tt, ld, 2); cf_ = np.polyfit(tt, np.maximum(ld, np.polyval(cf_, tt)), 2); LID = lq + D_['d'] * np.polyval(cf_, tt)[:, None]
for i in range(23): b.cap('head', LID[i] - D_['d'] * .006, LID[i + 1] - D_['d'] * .006, .010 + .011 * np.sin(np.pi * i / 23), .010 + .011 * np.sin(np.pi * (i + 1) / 23), .016)
K.freeze(); A0 = K.base; LT = KD(catmull(LID, 120))
# ------------------------------------------------ the hem: the wing thins out into running water
def hem(n=64, m=15):
    x = np.linspace(.20, 2.24, n); base = np.stack([x, Y + WY(x) - .003, TE(x) + .045 + .02 * (x > 1.9)], 1); L_ = .36 * np.interp(x, [.2, .5, 1.0, 1.6, 2.24], [.45, .95, 1.15, .95, .40]); s = np.linspace(0, 1, m); d = np.stack([.10 + .30 * smooth(1.2, 2.1, x), -.10 * np.ones(n), -np.ones(n)], 1); d = unit3(d); G = base[:, None] + d[:, None] * (s[None] * L_[:, None])[..., None]; r = np.sin(x * 11. + 1.)[:, None] * .055 + np.sin(x * 23.)[:, None] * .018; G[..., 1] += r * s[None] ** 1.4; G[..., 2] -= (.035 * np.sin(x * 11. + 2.4))[:, None] * s[None] ** 2; return G.transpose(1, 0, 2)      # n: root to hem, m: along the wing
def hempaint(t, q, P):
    wv = noise3(np.c_[P[:, 0] * 9 + t * .8, t * 1.2, 0 * t], 1., 3); c = ramp(['#072a30', '#0f6664', '#54bfae', '#d8f7ea'], np.clip(t * .85 + .5 * (wv - .5), 0, 1)); th = smooth(.58, .72, noise3(np.c_[P[:, 0] * 26, t * 1.6, 0 * t + 3], 1., 2)); c = mix(c, X('#d5fff8'), th * .45 * smooth(0, .4, t)); d = (1 - t) * .38 - .05 * (wv - .35); fo = lace(d, P, .030, .017, 5); al = np.maximum(smooth(-.004, .010, d) * lerp(.92, .45, t), fo * smooth(-.012, .002, d)) * smooth(1., .985, np.abs(q)); return mix(c, FOAM, fo * .95), al, c * (.20 + .25 * t)[:, None] + FOAM * (fo * .22)[:, None]
G = hem(); W.sheet(G, hempaint, 'root', px=300, mirror=True)
# ------------------------------------------------ the ribbon tail
TL = [(0, Y + .02, -1.35), (.0, Y + .02, -1.80), (.18, Y + .04, -2.30), (.36, Y + .20, -2.85), (.20, Y + .42, -3.40), (-.22, Y + .52, -3.86), (-.72, Y + .56, -3.98), (-1.10, Y + .66, -3.66), (-1.30, Y + .82, -3.16), (-1.06, Y + .98, -2.74), (-.66, Y + 1.06, -2.66)]
tb = [f'tail{i}' for i in range(1, 9)]
W.sheet(ribbon(TL, [.012, .10, .18, .235, .25, .21, .14, .02], (1, 0, 0), 96, 11, .22, .10, .16, 3.), water(('#062430', '#0f6468', '#74cfc0'), (.92, .60), .040, .017, 2., .24, .15, 3.4, streak=.6), tb, px=170)
W.tube([(p[0], p[1], p[2]) for p in TL], [.034, .026, .019, .014, .010, .007, .004, .001], lambda t, q, P: (ramp(['#0a1c38', '#125a78', '#8deee4', '#f4fffc'], t), 1, ramp(['#000000', '#0a3a50', '#5fd0d0', '#c0fff4'], t) * .5), tb, px=24, n=90)
# ------------------------------------------------ the map: stars, the ring and the finger line, floating a hand above the back
SKYX, SKYZ = 1.90, (-1.02, .50)
def onback(x, z): o = np.c_[np.abs(x), np.full(len(x), Y + .55), z]; r = rays(A0, o, V(0, -1, 0), .9, 120); return r
def mapsheet(n=70, m=33):
    x = np.linspace(-SKYX, SKYX, n); g = np.zeros((n, m, 3))
    for i, xx in enumerate(x): a = abs(xx); z = np.linspace(TE(a) + .03, LE(a) - .03, m); g[i] = np.c_[np.full(m, xx), np.full(m, np.nan), z]
    r = onback(g[..., 0].ravel(), g[..., 2].ravel()).reshape(n, m); y = Y + .55 - r; y = np.where(np.isnan(y), Y + np.array([WY(abs(q)) for q in x])[:, None], y); g[..., 1] = y + .012 + .020 * np.sin(np.linspace(0, np.pi, m))[None] * np.interp(np.abs(x), [0, 1.5, 1.9], [1, .8, .2])[:, None]; return g
LINE = np.array([(-1.50, -.78), (-1.12, -.34), (-.74, -.44), (-.34, -.10), (.02, -.24), (.40, -.52), (.78, -.18), (1.10, -.40), (1.42, -.74)]); STAR = [(x, z, r) for (x, z), r in zip(LINE, (.024, .036, .030, .046, .060, .036, .048, .034, .024))]
STAR += [(-1.00, .22, .020), (.62, .30, .022), (-.52, -.80, .024), (.12, -.78, .020), (.98, -.78, .018), (-1.42, -.36, .016), (-.30, .32, .018), (1.36, -.12, .016), (1.62, -.66, .012), (-1.68, -.72, .012)]
SC = catmull(np.c_[LINE, np.zeros(len(LINE))], 1200)[:, :2]; FT = KD(SC)
def star(dx, dy, r):
    "a clean star: a round heart and eight fine straight rays"
    d = np.hypot(dx, dy) + 1e-6; a = np.arctan2(dy, dx); ray = np.abs(np.cos(a * 4)) ** 40; lon = np.where(np.abs(np.cos(a * 2)) > .7, 1., .55); return np.clip(smooth(r * .34, r * .22, d) + .85 * ray * smooth(r * 1.9 * lon, 0, d) ** 1.6 + .55 * np.exp(-(d / (r * .75)) ** 1.3), 0, 1.4)
ZB = lambda x: lerp(.225, .45, smooth(.30, .80, x))      # the border of the sky behind the head, one soft bow
def mappaint(t, q, P):
    x, z = P[:, 0], P[:, 2]; n = noise3(np.c_[x * 4, z * 4, 0 * x], 1., 3) - .5; n2 = noise3(np.c_[x * 34, z * 34, 0 * x + 2], 1., 2); d, j = FT.query(np.c_[x + .014 * n, z + .014 * n]); w = .0082 * np.sin(np.pi * np.clip(j / 1199, .012, .988)) ** .55; line = smooth(w, w * .4, d) * (.70 + .5 * n2); a = np.maximum(line, .26 * np.exp(-(d / .030) ** 1.2) * np.sin(np.pi * j / 1199) ** .5)
    for sx, sz, r in STAR: a = np.maximum(a, star(x - sx, z - sz, r * 1.35))
    e = edgeness(np.c_[np.abs(x), 0 * x, z]); dust = 0 * a      # small stars that seep over the edge of the sky into the wing
    for k_, r_, sd in ((.105, .0085, 7), (.060, .0052, 21)): b_ = np.floor(P[:, [0, 2]] / k_).astype(np.int64); hs = ((b_[:, 0] * 73856093) ^ (b_[:, 1] * 19349663)) + sd * 7919; g_ = np.stack([((hs * m_) % 1000003) / 1000003. for m_ in (1103, 7477, 3571)], 1); dd = np.linalg.norm(b_ * k_ + (.2 + .6 * g_[:, :2]) * k_ - P[:, [0, 2]], axis=1); dust = np.maximum(dust, smooth(r_ * (.5 + g_[:, 2]), r_ * .2, dd) * (g_[:, 2] > .35) * (.4 + .6 * g_[:, 2]))
    dust = dust * smooth(.02, .10, e) * smooth(.34, .18, e); a = np.maximum(a, dust)
    ax = np.abs(x); zb = ZB(ax); hide = smooth(.085, .035, np.abs(z - zb + .012 * n)) * smooth(.80, .66, ax) * smooth(.02, .06, e)      # behind the head the border of the sky lies under a soft breath of night: no line
    veil = smooth(.050, .105, e + .05 * n) * smooth(.27, .14, e + .07 * n) * smooth(.56, .46, z + .05 * n); veil = np.maximum(veil, hide)      # night that lies over the border
    m = smooth(1., .97, np.abs(q)) * smooth(1., .985, np.abs(t * 2 - 1)) * np.maximum(smooth(.42, .52, np.abs(x)), smooth(.37, .30, z)); a = np.clip(a * m, 0, 1); c = mix(X('#7fe8f4'), WHITE, smooth(.35, .8, a)); al = np.maximum(a, veil * m); c = mix(X('#04222c'), c, a / np.maximum(al, 1e-4) * smooth(0, .15, a)); return c, al, mix(X('#7fe8f4'), WHITE, smooth(.35, .8, a)) * (.95 * a ** 1.1)[:, None]
W.sheet(mapsheet(), mappaint, 'skin', 'veilmap', px=720)
# ------------------------------------------------ the skin
def edgeness(A): x = np.clip(A[:, 0], 0, 2.33); z = A[:, 2]; le, te = LE(x), TE(x); return np.minimum(le - z, z - te)
CFf = np.stack([np.interp(np.linspace(0, 33, 660), np.arange(34), CF[:, i]) for i in range(3)], 1); CFf = np.stack([np.convolve(np.pad(CFf[:, i], 20, mode='edge'), np.ones(41) / 41, 'valid') for i in range(3)], 1); CRf = np.interp(np.linspace(0, 33, 660), np.arange(34), CR); CT_ = KD(CFf)
def coat(A, N, q, P, Na):
    x, y, z = A.T; w1, w2, w3 = noise3(P, 2.2, 3) - .5, noise3(P + 5, 8., 3) - .5, noise3(P + 9, 40., 2) - .5; ed = edgeness(A) + .05 * w1; up = N[:, 1]; head = z > .52
    st_ = noise3(np.c_[x * 1.6 + 2 * w1 * .2, y, z * 9.], 1., 3) - .5      # long strokes that run along the wing
    ed = lerp(ed, .4, smooth(.42, .30, x) * smooth(.30, .50, z)); dots = cracks(np.c_[x, 0 * x, z], .046, 5, .12)[2]; dot = smooth(.62, .80, dots) * smooth(.02, .06, ed) * smooth(.30, .12, ed)
    top = ramp([X('#04222c'), X('#052833'), X('#083a42'), X('#0d4a4e')], np.clip(1.0 - ed / .20 + .5 * st_, 0, 1)); hd_ = smooth(.40, .62, z) * smooth(.52, .36, x); top = mix(top, mix(X('#1f7370'), X('#46a597'), smooth(-.1, .5, st_ + w2)), hd_ * .9); top = mix(top, X('#0d4a50'), smooth(.52, .66, noise3(np.c_[x * 2, 0 * x, z * 16], 1., 3)) * .5); top = mix(top, X('#8fded0'), dot * .55)
    bel = mix(PEARL, MINT, smooth(.0, 1.5, x) * .6 + .4 * w2); bel = mix(bel, X('#2f8a86'), smooth(.16, .0, ed) * .75 * smooth(.6, 1.0, x)); bel = mix(bel, X('#3a8e8c'), smooth(1.35, 2.0, x) * .7)
    # gill slits under the breast
    for i in range(5): g0 = .30 - .115 * i; d = np.hypot((x - .19 - .016 * i) / .10, (z - g0 - .22 * (x - .19)) / .012); bel = mix(bel, X('#0f4a66'), smooth(1.2, .6, d) * (up < 0) * .85)
    line = -.30 + .20 * w1 * .4 + .05 * np.sin(x * 9 + z * 5); f = smooth(line - .30, line + .30, up); f = np.where(head & (x < .34), smooth(-.012, .012, q[:, 1] + .012), f); c = mix(bel, top, f); mw = 0
    cd, cj = CT_.query(A); s = cj / 659.; cf = smooth(1.5, 1.1, cd / CRf[cj]) * smooth(.06, .18, s); c = mix(c, ramp([X('#052833'), X('#07323a'), X('#11625f'), X('#4fb5a6'), X('#d5f3e6')], np.clip(s * 1.05 + .25 * st_ + .10 * (Na @ V(-.6, .7, .3)), 0, 1)), cf)
    X_ = np.c_[np.abs(q[:, 0]), q[:, 1:]]; tl = np.zeros(len(x))
    a_ = np.linspace(0, 1, 9)[:, None]; c1 = catmull(np.array([(.085, 0, .235), (.150, 0, .175), (.205, 0, .09), (.215, 0, -.02), (.180, 0, -.13), (.115, 0, -.22)]), 240)      # a bow of pale points before and beside the eye, the first stars of the chart
    iz = np.linspace(4, 235, 11).astype(int); kd, kj = KD(c1[iz][:, [0, 2]]).query(X_[:, [0, 2]]); rr = .0185 * np.sin(np.pi * (np.arange(11) + 1.2) / 13.) ** .9; dl, _ = KD(c1[:, [0, 2]]).query(X_[:, [0, 2]]); on_ = smooth(.1, .3, up); tl = smooth(1.12, .85, kd / rr[kj] + .25 * w3) * on_; c = mix(c, X('#7fd0c0'), np.exp(-(dl / .040) ** 2) * on_ * .45)
    c = mix(c, PEARL, tl * .95); mo = smooth(.017, .010, np.abs(q[:, 1] + .012 + .087 * (q[:, 2] - .27))) * smooth(.10, .15, q[:, 2]) * smooth(.262, .245, x) * (1 - cf); c = mix(c, X('#06181f'), mo)
    ld_ = smooth(.030, .016, LT.query(A)[0]); c = mix(c, X('#0b4a50'), ld_ * .85); gr = noise3(P + 2, 110., 2) - .5; hg = smooth(.30, .55, z) * smooth(.62, .45, x) * f; pr = smooth(.16, .04, cracks(P, .021, 9, .3)[2]); c = c * (1 + hg * (.34 * gr - .22 * pr))[:, None]
    c = c * (1 + .30 * w2 + .20 * w3)[:, None]; em = X('#0f4a50') * (f * .30)[:, None] + PEARL * (tl * .25)[:, None] + X('#5fe0da') * (cf * smooth(.5, 1., s) * .30)[:, None]; return c, .0008 * hg * gr - .0008 * hg * pr + .004 * st_ * f * smooth(.2, .5, x) + .0016 * w3 + .003 * tl, em
K.paint(coat, mouthc='#0a2036', rough=.95)
sky = lambda A, N, q, P: (smooth(.045, .10, edgeness(A) + .03 * (noise3(P, 6., 2) - .5)) * np.maximum(smooth(.12, .40, N[:, 1]), smooth(.0, .03, A[:, 1] - Y - WY(np.clip(A[:, 0], 0, 2.3))) * smooth(.10, .16, edgeness(A))) * smooth(.012, -.012, A[:, 2] - ZB(A[:, 0])) * smooth(.04, .10, A[:, 2] + 1.12 + .6 * np.clip(A[:, 0] - .12, 0, .4)), 0, 0)
# ------------------------------------------------ the bank: near wing dips, far wing stands like a sail
K.pose = dict(root=[.35, .0, -.80], faL=[0, 0, -.06], fbL=[0, 0, -.12], fcL=[.05, 0, -.18], fdL=[.12, 0, -.22], faR=[0, 0, -.06], fbR=[0, 0, -.04], fcR=[0, 0, .10], fdR=[.05, 0, .22], head=[-.42, .12, .14], tail0=[-.05, .05, 0], tail2=[0, .10, 0], back=[-.05, .04, 0])
W.rough = dict(veilmap=1.); W.done()
from wonder import wonder
wonder(K, sky='night', window=[sky], colors=['#030b14', '#0f4458', '#a8f4f4'], heart=(0, Y + .2, -.12), trace='stars', power=(0, Y + .34, -.12), reach=.45)
K.save(res=.0085, tris=90000)
