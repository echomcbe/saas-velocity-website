"""SKY 6. ODONAUT, the pilot that wears four panes of sky. Size 1.8 m.
Power: the soft tuft at the tip of its long tail; it winds up the air, and the weather in its wings runs out behind it as cloud and rain, Rotor Tail / The One That Got Away.

One idea: it pulled four wet pieces of sky out of its own back, and each kept its weather: sunrise, noon, thunderstorm, stars. The panes have no lower edge, there the weather simply runs out into the air.
Real animal, still readable at once: a dragonfly, by the four long wings, the great eyes that fill the head and the long thin body.
What cannot be: rain falls out of the third wing, stars drift out of the fourth.
Motif: the long drop. Big: wings. Medium: the two compound eyes. Small: fur of the chest.
Colour: ice blue to storm violet body, lime only in seams and eyes; the skies carry the colour."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from skykit2 import *
from fairykit import pelt
from fairykit2 import lid_line
import darkkit as dk
GLOW = '#8fd0ff'
K = Sky('sky_06'); b = K.b; B = b.bone; H = 1.22; hc = V(0, 1.51, .405); TC = V(0, 1.50, 0); K.H, K.hc, K.S, K.L = H, hc, 1.5, .4; K.headtex, K.bodytex, K.headr = 'fur', 'fur', .22
h = K.h; col = lambda q, n: np.tile(hexc(q), (n, 1))
# ------------------------------------------------------------ the four skies. s: root 0 to tip 1, c: front edge 0 to open edge 1, u and y: the same in metres, y upwards
WINGS = dict(f=dict(root=V(.075, 1.660, .085), d=unit(V(1, .10, .40)), L=1.72, lead=pch([0, .2, .5, .8, 1], [.02, .035, .045, .015, -.075]), wd=pch([0, .06, .30, .62, .86, .96, 1], [.08, .19, .45, .55, .44, .24, .02])),
             h=dict(root=V(.075, 1.645, -.085), d=unit(V(1, .04, -.42)), L=1.56, lead=pch([0, .2, .5, .8, 1], [.02, .035, .045, .010, -.085]), wd=pch([0, .06, .15, .30, .55, .84, .96, 1], [.05, .13, .36, .62, .65, .47, .25, .02])))
for w in WINGS.values(): w['n'] = unit(Y_ - w['d'] * (Y_ @ w['d'])); w['q'] = np.cross(w['d'], w['n']); w['q'] = w['q'] if w['q'][2] < 0 else -w['q']
def heap(u, y, y0, r0, seed, L=1.8, n=11):
    """Cumulus as a painter does it: round heads side by side. Returns how much cloud, and how lit it is."""
    g = np.random.default_rng(seed); X = np.linspace(0, L, n) + g.uniform(-.05, .05, n); R = r0 * g.uniform(.6, 1.35, n); m, lit = np.zeros(len(u)), np.zeros(len(u))
    for x, r in [(x + dx * r, r * k, dy * r) for x, r in zip(X, R) for dx, dy, k in ((0, 0, 1.), (.7, .35, .5), (-.7, .25, .55), (.1, .75, .55))] and [((x + dx * r, y0 + dy * r), r * k) for x, r in zip(X, R) for dx, dy, k in ((0, 0, 1.), (.7, .35, .5), (-.7, .25, .55), (.1, .75, .55))]:
        d = np.hypot(u - x[0], y - x[1]) / r; a = smooth(1.03, .90, d); l = np.clip(.52 + .50 * ((y - x[1]) * .85 + (x[0] - u) * .40) / r, 0, 1); lit = lerp(lit, l, a); m = np.maximum(m, a)
    m = np.maximum(m, smooth(.02, -.04, y - y0)); return m, lit
def grow(a, z, seed, n=12, j=.016):      # lightning: one line that wanders a little and always goes on
    g = np.random.default_rng(seed); t = np.linspace(0, 1, n)[:, None]; P = np.array(a) + (np.array(z) - a) * t; q = np.array([-(z[1] - a[1]), z[0] - a[0]]); q = q / np.hypot(*q); w = np.cumsum(g.normal(0, j, n)); w = w - np.linspace(0, w[-1], n); return P + q * w[:, None]
BT = grow((.30, -.07), (1.34, -.34), 5, 17, .021); BOLT = ((BT, 1.), (grow(tuple(BT[6]), (BT[6][0] + .36, BT[6][1] - .24), 6, 9, .014), .6), (grow(tuple(BT[10]), (BT[10][0] + .30, BT[10][1] + .10), 7, 8, .011), .5))
def bdist(u, y, P): return np.min([seg_d(np.c_[u, y, 0 * u], (*p, 0), (*q, 0))[1] for p, q in zip(P[:-1], P[1:])], 0)
def weather(kind, u, y, s, c):
    n = len(u); fb = noise3(np.c_[u * 1.0, y * 2.2, np.full(n, 3.)], 3., 4) - .5
    if kind == 'dawn':
        o = ramp(['#5a4cb8', '#a35cc0', '#f0719a', '#ff9d6e', '#ffd079', '#ffeaa8'], np.clip(c * 1.0 + .10 * fb, 0, 1)); d = np.hypot(u - .95, y + .36); g = np.exp(-(d / .30) ** 2); o = mix(o, hexc('#ffe39a'), .75 * g); sun = smooth(.115, .105, d); o = mix(o, hexc('#fff6d2'), sun); e = .16 + .40 * g + .30 * sun
        bar = smooth(.10, .20, fb + .10 * np.sin(y * 34 + 5 * fb)) * smooth(.1, .3, c); o = mix(o, hexc('#ff8f9e'), .55 * bar); m, l = heap(u, y, -.50, .10, 5); o = mix(o, ramp(['#c45a9a', '#ff8f8a', '#ffd9b0'], l), m)
    elif kind == 'noon':
        o = ramp(['#1560c8', '#2f8fe8', '#6cc4f8', '#c4ecff'], np.clip(c * 1.05 + .05 * fb, 0, 1)); m0, l0 = heap(u, y, -.32, .085, 11); o = mix(o, ramp(['#8cc6f0', '#d8f0ff'], l0), .75 * m0); m, l = heap(u, y, -.45, .14, 12); o = mix(o, ramp(['#8fb8ea', '#dcecff', '#ffffff'], l), m); e = .13 + .10 * m
    elif kind == 'storm':
        o = ramp(['#1a1440', '#33246e', '#5a3f9e', '#7f68b8'], np.clip(c * .9 + .5 * fb, 0, 1)); wx, wy = noise3(np.c_[u * 2.2, y * 2.6, np.full(n, 9.)], 1., 3) - .5, noise3(np.c_[u * 2.2, y * 2.6, np.full(n, 19.)], 1., 3) - .5; f_ = lambda du, dy: noise3(np.c_[(u + du + .5 * wx) * 4.2, (y + dy + .5 * wy) * 6.0, np.full(n, 29.)], 1., 4)
        a, b2 = f_(0, 0), f_(-.03, .045); m0 = smooth(.40, .66, a); li = np.clip(.5 + 3.4 * (a - b2), 0, 1); o = mix(o, ramp(['#1b1442', '#3b2c78', '#7462b6', '#b3a2e0'], np.clip(.15 + .75 * li * m0 + .25 * c, 0, 1)), .80); e = np.full(n, .05)      # cloud banks, lit on the side of the light, dark in their folds
        for B_, w in BOLT:
            d = bdist(u, y, B_); k = np.exp(-(d / (.050 * w)) ** 2); o = mix(o, hexc('#9a80f0'), .42 * k); e = e + .22 * k      # only the glow; the line itself is a fine thread on the pane
    else:
        o = ramp(['#0a1040', '#152068', '#2a3a9c', '#5a62c4'], np.clip(c * .95 + .1 * fb, 0, 1)); mw = np.exp(-((y + .24 - .13 * np.sin(u * 2.2 + .4)) / .085) ** 2) * (.7 + 1.5 * fb); o = mix(o, hexc('#a58af0'), np.clip(.60 * mw, 0, 1)); e = .06 + .12 * np.clip(mw, 0, 1);
        e = e + .22 * np.exp(-(np.hypot(u - 1.12, y + .15) / .15) ** 2); m, l = heap(u, y, -.58, .10, 31); o = mix(o, ramp(['#2a348c', '#5c66cc', '#a9b4f4'], l), .9 * m)
    return o, e
def pane(w, kinds):
    def art(P, t, x, c0, e0):
        A = np.c_[np.abs(P[:, 0]), P[:, 1:]] - w['root']; u = A @ w['d']; s = np.clip(u / w['L'], 0, 1); y = -(A @ w['q']); ld = w['lead'](s); wd = np.maximum(w['wd'](s), .02); c = np.clip((-y + ld) / wd, 0, 1); R = P[:, 0] > 0; o, e = np.zeros((len(P), 3)), np.zeros(len(P))
        for q, k in ((R, kinds[0]), (~R, kinds[1])):
            if q.any(): o[q], e[q] = weather(k, u[q], y[q], s[q], c[q])
        return o, np.clip(o * e[:, None], 0, 1)
    return art
K.colour('panef', ['#8fd0ff'], art=pane(WINGS['f'], ('dawn', 'noon')), rough=.55); K.colour('paneh', ['#8fd0ff'], art=pane(WINGS['h'], ('storm', 'star')), rough=.55)
K.colour('strut', ['#2c2a6a', '#4a6fc0', '#9fe0f4', '#e4fbd0'], rough=.7);
def veinart(P, t, x, c0, e0):      # in the storm the veins are only a little lighter than the cloud
    q = (P[:, 0] > 0) & (P[:, 2] < -.30 * P[:, 0]);      # behind the gap between the two right wings
    o = np.where(q[:, None], ramp(['#3c2f86', '#6a58b8', '#8d7cd4'], t), c0); return o, np.where(q[:, None], 0., e0)
K.colour('vein', ['#5a6fd0', '#bfe4fa', '#f2fcff'], glow=(0, .12), rough=.7, art=veinart); K.colour('ruff', ['#5f86d0', '#9cc0ee', '#dcecfc'], rough=.9); K.colour('ruff2', ['#5068c0', '#7a9ae2', '#b4d0fa'], rough=.9); K.colour('fur3', ['#3f48ac', '#4f68c8', '#7a9ae4'], rough=.9); K.colour('furf', ['#1c2266', '#2f3c9c', '#5f7ad8'], rough=.85); K.colour('vane', ['#5a4ac0', '#4fb4e8', '#b8f0ff', '#d8f77a'], glow=(.05, .40), rough=.6); K.colour('feel', ['#2c2a6a', '#6f7fe0', '#c9f04a'], glow=(0, .5)); K.colour('leg', ['#6fb4e8', '#5f78d4', '#4a3fa8'], rough=.8); K.colour('leg2', ['#4a3fa8', '#3a3090', '#8fa8f0'], rough=.8)
for n, q in dict(pufdawn=['#fff0d8', '#ffc0a0', '#e8709e'], pufnoon=['#ffffff', '#e4f3ff', '#9cc6f2'], pufstorm=['#7f70cc', '#46388c', '#1e1650'], pufstar=['#a9b8ff', '#5666cc', '#26307e']).items(): K.colour(n, q, glow=.14, rough=.85)
K.colour('bolt', ['#fff6dc', '#f0e6ff', '#cdb8ff'], glow=1., rough=.6); K.colour('rain', ['#cfd8ff', '#a9b8ff'], glow=.35, rough=.5); K.colour('spark', ['#fff8e0', '#ffe9a8'], glow=.9)
# ------------------------------------------------------------ body: a deep furry chest, a waist, a long tapering tail
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('neck', 'chest', V(0, 1.50, .20)); B('head', 'neck', V(0, 1.50, .28)); B('jaw', 'head', h(0, -.08, .02)); K.nk, K.nb = [V(0, 1.5, .2), hc], V(0, 1.5, .2)
b.ell('chest', TC + V(0, .02, .02), [.180, .198, .245], .08, rot(-8)); b.ell('chest', TC + V(0, .10, -.02), [.145, .118, .205], .08); b.ell('chest', TC + V(0, -.06, .06), [.138, .134, .170], .07); b.cap('neck', V(0, 1.50, .16), V(0, 1.50, .30), .080, .070, .05)
NT = 9; TZ = np.linspace(-.17, -1.72, NT + 1); tb = [f'tail{i}' for i in range(NT)]
for i in range(NT): B(tb[i], 'chest' if i == 0 else tb[i - 1], V(0, 1.515, TZ[i]))
TR = pch([0, .10, .30, .60, .85, 1], [.112, .088, .060, .042, .028, .016]); K.tail = [V(0, 1.515, z) for z in TZ[:6]]
for i in range(NT):
    for k in range(3): q0, q1 = (i + k / 3) / NT, (i + (k + 1) / 3) / NT; f = (1., 1.); b.cap(tb[i], V(0, 1.515, lerp(TZ[0], TZ[-1], q0)), V(0, 1.515, lerp(TZ[0], TZ[-1], q1)), float(TR(q0)) * f[0], float(TR(q1)) * f[1], .012 if i or k else .06)
# ---- head: almost nothing but two great compound eyes, a small furry face between them
e_, cc = K._e, K._c; e_('head', (0, -.005, -.035), (.118, .112, .100), .05); e_('head', (0, -.050, .055), (.056, .064, .066), .05); K.nz = .18; K.eyerim = -.02
def cells(x, y, s):
    """Honeycomb: distance to the wall of the cell (0..1) and a chance number for every cell. Source: cells() in creatures/fairy_03.py (class fairy)."""
    r3 = 3 ** .5; X, Y = x / s, y / s; a = np.stack([X % 1 - .5, Y % r3 - r3 / 2]); b_ = np.stack([(X - .5) % 1 - .5, (Y - r3 / 2) % r3 - r3 / 2]); z = (a ** 2).sum(0) < (b_ ** 2).sum(0); g = np.where(z[None], a, b_); q = np.abs(g); f = np.modf(np.abs(np.sin(np.round((X - g[0]) * 2) * 12.9898 + np.round((Y - g[1]) * 2 / r3) * 78.233) * 43758.5453))[0]; return 1 - 2 * np.maximum(q[0] * .5 + q[1] * r3 / 2, q[0]), f
def eyepaint(x, y):
    """A compound eye, after clover_eye() in creatures/fairy_03.py: dark above, light gathered at the foot, a shimmering honeycomb. Its own four skies are mirrored in it: night and thunder above, dawn and noon below."""
    S = x.shape; r = np.hypot(x, y); k = 1 + .22 * r * r; cw, cf = cells(x * k, y * k, .105); w = (noise3(np.c_[x.ravel() * 1.3, y.ravel() * 1.3, np.zeros(x.size)], 2., 3).reshape(S) - .5) * .5; f3 = lambda c: np.broadcast_to(hexc(c), (*S, 3))
    lr = smooth(-.55, .55, x + w)[..., None]; low = np.clip(.46 - .60 * y + .5 * w, 0, 1); up = f3('#070c38') * (1 - lr) + f3('#1c1048') * lr; mid = f3('#4a2a86') * (1 - lr) + f3('#17479c') * lr; dn = f3('#ff9c74') * (1 - lr) + f3('#5fd0ff') * lr; a, b2 = smooth(.22, .60, low)[..., None], smooth(.60, .98, low)[..., None]; c = (up * (1 - a) + mid * a) * (1 - b2) + dn * b2
    c = mix(c, hexc('#d9f56a'), .55 * smooth(.88, 1.0, low) * smooth(.98, .8, r)); c = c * (.62 + .30 * low)[..., None] * (.80 + .40 * cf)[..., None] * (1 - .55 * smooth(.20, .03, cw))[..., None]; sh = np.exp(-(np.hypot(x + .30, y - .42) / .40) ** 2); c = mix(c, hexc('#7fb0f0'), .20 * sh * (.4 + .8 * cf)); st = (cf > .93) * smooth(.35, .75, cw) * smooth(.40, .15, low); c = mix(c, hexc('#cfe0ff'), .7 * st)
    px, py = PP; dp = np.hypot(x - px, y - py); pu = smooth(.36, .15, dp); c = mix(c, hexc('#05061c'), .94 * pu); low = low * (1 - pu); st = st * (1 - pu)      # the dark spot of a real compound eye: those cells that look straight at you
    for q in range(6): a_ = PI / 3 * q + .5; c = mix(c, hexc('#0a0b2c'), .30 * smooth(.13, .03, np.hypot(x - px - .52 * np.cos(a_), y - py - .52 * np.sin(a_))))      # and its faint echoes in the honeycomb
    su = smooth(.085, .045, np.hypot(x - px + .17, y - py - .21));
    e = c * (.05 + .34 * low ** 2 + .5 * st)[..., None]; c = c * (1 - .55 * smooth(.72, 1.0, r))[..., None]; o, gl = alive(c, e, x, y, iris=(0., 0., 1.05), calm=1, glow=.7, top=1.05, shadow=.4, glint=0.); o[..., :3] = mix(o[..., :3], hexc('#fffaf0'), su); gl[..., :3] = gl[..., :3] + .7 * su[..., None]; return o, gl      # the sun comes last: alive() takes painted spots away
K.eyeball((.088, .030, .035), (.76, .30, .58), -10, .150, 1.045, [(.94 * np.sin(q), .94 * np.cos(q)) for q in np.linspace(0, 2 * PI, 17)[:-1]], sink=-.075, hollow=(.9, .9, .2), lift=1.6, rim=(.0060, .0080), paint=eyepaint)
E0 = K.ball_; vw = unit(V(.58, .08, .81)); PP = [float(E0['R'] * (vw @ E0[q])/ E0['z']) for q in 'uv']; print('eye looks from', np.round(PP, 2))
# ---- six legs folded to a basket
LEGS = []
for i, (z, zk, zf, l) in enumerate(((.12, .20, .235, .98), (.03, .08, .13, 1.), (-.07, -.13, -.04, 1.1))):
    J = [V(.080, 1.40, z), V(.215 * l, 1.29, zk), V(.120, 1.105 - .02 * i, zf), V(.050, 1.040 - .02 * i, zf + .05)]; K.pair(f'l{i}a', 'chest', J[0]); K.pair(f'l{i}b', f'l{i}a', J[1]); LEGS.append(J)
K.freeze()
for i, (a, k, f, t_) in enumerate(LEGS):
    K.yarn([a, lerp(a, k, .5) + V(.01, .012, 0), k], lambda t: .021 * pch([0, .3, .8, 1.], [.95, 1.15, .62, .60])(t), 'leg', f'l{i}aR', plies=1, m=18, seg=9, mirror=True); K.yarn([k + (k - f) * .02, lerp(k, f, .4) + V(.012, 0, 0), f, t_], lambda t: .0135 * pch([0, .06, .3, .75, 1.], [.75, 1., 1.05, .50, .16])(t), 'leg2', f'l{i}bR', plies=1, m=26, seg=9, mirror=True)
    for j in range(0): p = lerp(k, f, .25 + .2 * j); K.quill(p, unit(f - k) * .7 + V(-.7, 0, 0), Z_, .050 - .005 * j, .0045, 'leg2', f'l{i}bR', 'lance', m=6, nx=3)
# ---- fur: deep on the chest, thinning out along the tail, short on the face
EB = K.ball_; hd = lambda P: P[:, 2] > .285
def keep(P, N): d = np.linalg.norm(P - EB['c'], axis=1) / EB['R']; return np.where(hd(P), d > 1.012, P[:, 2] > -.75)
flen = lambda P, N: np.where(hd(P), .021, .062 * smooth(-.85, -.12, P[:, 2]) + .020)
pelt(K, (0, 1.15, -.78), (.32, 1.80, .56), keep, lambda P, N: N * .22 - Z_ - Y_ * .12, flen, lambda P, N: np.where(hd(P), .0086, .0185), lambda P, N: np.where(hd(P), 'head', np.where(P[:, 2] > -.17, 'chest', np.where(P[:, 2] > TZ[1], tb[0], np.where(P[:, 2] > TZ[2], tb[1], np.where(P[:, 2] > TZ[3], tb[2], tb[3]))))), lambda P, N: np.where(hd(P), 'furf', np.where(P[:, 2] > .16, 'ruff2', np.where(P[:, 2] > -.02, 'ruff', np.where(P[:, 2] > -.18, 'ruff2', 'fur3')))), lift=lambda P, N: np.where(hd(P), .05, .10), width=.13, sag=.04, sway=.16, n0=420000, m=3)
tone = lambda P, N: np.interp(P[:, 2] + .03 * N[:, 1], [-.72, -.42, -.16, .10], [3, 2.2, 1., 0.])
dk.use(K); dbone = lambda P, N: np.where(P[:, 2] > -.17, 'chest', np.where(P[:, 2] > TZ[1], tb[0], np.where(P[:, 2] > TZ[2], tb[1], np.where(P[:, 2] > TZ[3], tb[2], tb[3]))))
FACE = K.down((0, 1.28, .27), (.30, 1.78, .72), lambda P, N: hd(P) & (np.linalg.norm(P - EB['c'], axis=1) / EB['R'] > 1.006), lambda P, N: -Z_ - Y_ * .45 + N * .1, .044, .0118, lambda P, N: np.full(len(P), 'head'), lambda P, N: 1.5 + 6 * (P[:, 1] - 1.52), (('#1b2160', '#3444a4'), ('#1f2870', '#4458ba'), ('#263280', '#5a72cc'), ('#2c3a90', '#6f8ada')), lift=.06, width=.24, m=4, seed=9, name='facedown', hairs=14)
DOWN = K.down((0, 1.15, -.80), (.32, 1.80, .30), lambda P, N: (P[:, 2] > -.78) & (P[:, 2] < .285), lambda P, N: N * .12 - Z_ - Y_ * .10, lambda P, N: .135 * smooth(-.95, -.10, P[:, 2]) + .030, lambda P, N: .0300 - .004 * smooth(-.2, -.6, P[:, 2]), dbone, tone, (('#7fa0de', '#f1f8ff'), ('#5f84d6', '#cfe4fb'), ('#4660c0', '#8fb4ee'), ('#4448a8', '#6a86dc')))
for x, a in ((.014, .40),): K.quill(h(x, -.106, .080), V(a * .4, -.9, .30), Z_, .050, .0085, 'furf', 'jaw', 'lance', bend=-.40, camber=.5, m=8, nx=3)      # soft feelers under the face
for i, (x, L_) in enumerate(((.022, .20),)): p, _ = K.hit(h(x, -.03, .05), V(.05, .7, 1.), .4); K.quill(p - Y_ * .01, V(.30 + .3 * i, .62, -.35), V(0, .4, 1), L_, .010, 'feel', 'head', 'lance', bend=-.35, camber=.5, m=12)
# ---- the panes
for n, w in WINGS.items():
    for q, s_ in ((-1, 'L'), (1, 'R')): B('w' + n + s_, 'chest', w['root'] * V(q, 1, 1))
    S, C = np.linspace(0, 1, 40), np.linspace(0, 1, 17); w['at'] = at = lambda s, c, w=w: w['root'] + w['d'] * (s * w['L'])[..., None] + w['q'] * (-w['lead'](s) + c * w['wd'](s))[..., None] + w['n'] * (.05 * np.sin(PI * s) - .10 * s ** 2.5 + .035 * np.sin(PI * c) * smooth(0, .3, s) + .006 * np.cos(c * 22) * (1 - c))[..., None]
    G = np.stack([at(S, np.full(40, c)) for c in C]); w['pal'] = 'pane' + n; w['G'] = G
    K.yarn(at(np.linspace(0, .985, 14), np.zeros(14)), lambda t: .0135 * (1 - .72 * t) + .010 * smooth(.12, .0, t), 'strut', 'w' + n + 'R', plies=1, m=60, seg=8, mirror=True)
for n, w in WINGS.items():      # a few long veins fan out of the root and hold the pane
    for a, e1, r in ((.13, .93, .0062), (.32, .88, .0054), (.55, .80, .0048), (.78, .62, .0042)): q = np.linspace(.015, e1, 16); K.yarn(w['at'](q, a * smooth(-.05, .28, q)) + w['n'] * .002, lambda t, r=r: r * (1 - .75 * t), 'vein', 'w' + n + 'R', plies=1, m=40, seg=6, mirror=True)
w = WINGS['h']
for B_, r in zip([q[0] for q in BOLT], (.0042, .0028, .0024)): u, y = B_.T; sv = u / w['L']; K.yarn(w['at'](sv, (-y + w['lead'](sv)) / w['wd'](sv)) + w['n'] * .004, lambda t, r=r: r * (.25 + .75 * smooth(0, .16, t)) * (1 - .8 * t), 'bolt', 'whR', plies=1, m=70, seg=6)
def on_pane(u, y, up): s_ = np.asarray(u) / w['L']; return w['at'](s_, (-np.asarray(y) + w['lead'](s_)) / w['wd'](s_)) + w['n'] * up
def patch(u, y, f, pal):      # a flat shape lying on both sides of the left hind pane
    for up in (.0050, -.0050): P = on_pane(u, y, up) * V(-1, 1, 1); f_ = np.array(f); n_ = np.cross(P[f_[0, 1]] - P[f_[0, 0]], P[f_[0, 2]] - P[f_[0, 0]]) @ (w['n'] * V(-1, 1, 1)) * up; K.parts.append(((P, f_ if n_ > 0 else f_[:, ::-1], np.c_[np.full(len(P), .5) + 2 * K.T(pal), np.zeros(len(P))]), 8, 'whL', False))
K.colour('moon', ['#fff0bc', '#fff6d6'], glow=.85, rough=.7); K.colour('star', ['#fff8e4', '#ffffff'], glow=1., rough=.7)
q = np.linspace(-1, 1, 17) * rad(112); ro = .080; ou = np.c_[-np.cos(q) * ro, np.sin(q) * ro]; inn = np.c_[-np.cos(q * .80) * ro * .845 + .0245, ou[:, 1] * .985]; r_ = rad(24); R2 = np.array([[np.cos(r_), -np.sin(r_)], [np.sin(r_), np.cos(r_)]]); MO = np.vstack([ou, inn]) @ R2.T + V(1.12, -.155); patch(MO[:, 0], MO[:, 1], [z for i in range(16) for z in ([i, i + 1, 17 + i], [i + 1, 18 + i, 17 + i])], 'moon')
g = np.random.default_rng(14); ST_ = []
while len(ST_) < 34:
    u_ = g.uniform(.22, 1.46); s_ = u_ / w['L']; c_ = g.uniform(.08, .80); y_ = float(w['lead'](s_) - c_ * w['wd'](s_))
    if np.hypot(u_ - 1.12, y_ + .155) > .13 and all(np.hypot(u_ - a, y_ - b) > .055 for a, b in ST_): ST_.append((u_, y_))
for i, (u_, y_) in enumerate(ST_): r = .0085 if i % 9 == 0 else .0050 if i % 3 == 0 else .0032; a_ = np.arange(6) * PI / 3; patch(u_ + r * np.cos(a_), y_ + r * np.sin(a_), [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5]], 'star')
air = Air(K)
for n, w in WINGS.items():
    K.grid(w['G'], np.linspace(0, 1, 40), np.linspace(-1, 1, 17), w['n'], w['pal'], 'w' + n + 'R', th=.0022)
    def fade(t, x, P, w=w):
        A = np.c_[np.abs(P[:, 0]), P[:, 1:]] - w['root']; u = A @ w['d']; s = np.clip(u / w['L'], 0, 1); c = (A @ w['q'] + w['lead'](s)) / np.maximum(w['wd'](s), .02); k = noise3(np.c_[u * 5, c * .6, 0 * u], 1., 3) - .5; return np.clip(.95 * smooth(.80, 1.04, c + .34 * k) * smooth(.05, .2, s), 0, 1)
    air.part(fade)
# ---- pose: thrown over on one side, the open back with all four skies towards you
CAM, RT = unit(V(.5, .16, .87)), V(.87, 0, -.5); W = Pose(K); fwd = unit(-.84 * RT + .26 * CAM + .34 * Y_); W.set('chest', fwd, unit(.84 * CAM + .40 * Y_)); hf = unit(-.55 * RT + .82 * CAM - .05 * Y_); W.set('head', hf, unit(Y_ - .22 * RT))
for i in range(NT): a = rad(np.interp(i, [0, 2, 5, 8], [-24, -16, 8, 98])); d = RT * np.cos(a) + Y_ * np.sin(a) + CAM * .10; W.set(tb[i], -unit(d), unit(CAM + .2 * Y_))
# ---- weather that runs out of the open edges
rc = W.at('chest')[0]; light = rc.T @ unit(.35 * RT + Y_ + .3 * CAM); view = rc.T @ CAM; g = np.random.default_rng(8)
for n, w in WINGS.items():
    for q, s_, kd in ((1, 'R', ('dawn', 'storm')), (-1, 'L', ('noon', 'star'))):
        m = V(q, 1, 1); bn = 'w' + n + s_; pn = 'puf' + kd[n == 'h']; fr = w['n'] * (np.sign(w['n'] @ (view * m)) or 1.); L_ = 1.30 if n == 'f' else 1.20      # one bank of cumulus, its heads swell out of the open edge
        for a, (c_, o_, r_, cnt, e_) in enumerate(((.70, .00, .150, 15, .30), (.86, .05, .150, 13, .42), (.97, .11, .120, 11, .60))):      # soft overlapping mist: each puff is nearly nothing, together they are a cloud that thins out
            sp = []
            for i in range(cnt): sv = lerp(.27 if n == 'h' else .36, .92, (i + g.uniform(.25, .75)) / cnt); big = (.30 + .70 * smooth(.16, .46, sv)) * (.55 + .45 * np.sin(PI * sv) ** .7); sp.append(((w['at'](np.array([sv]), np.array([c_]))[0] + (w['q'] + .35 * w['d']) * o_ * big * g.uniform(.6, 1.35) + fr * g.uniform(.0, .05)) * m, r_ * big * g.uniform(.8, 1.25)))
            if kd[n == 'h'] == 'storm': sp = [(o + (w['q'] * m) * g.uniform(-.05, .07), r * g.uniform(.55, 1.15)) for o, r in sp] + [(o + V(*g.normal(0, .035, 3)), r * .5) for o, r in sp[::3]]      # thunder cloud: ragged, heads of every size
            air.bank(sp, fr * m, bn, pn, seed=int(11 * a + q + 3), e0=e_, soft=.0, deep=.27, dark=-.05, own=.16, light=light, m=14, mirror=False)
dn = rc.T @ -Y_; w = WINGS['h']
for i in range(20): s = g.uniform(.30, .85); p = w['at'](np.array([s]), np.array([g.uniform(.92, 1.15)]))[0] + dn * g.uniform(.02, .34); l = g.uniform(.10, .20); K.yarn([p, p + dn * l * .5, p + dn * l], lambda t: 0.0066 * np.sin(PI * np.clip(t * .8 + .2, 0, 1)) + .0004, 'rain', 'whR', plies=1, m=5, seg=5)
for i in range(11): s = g.uniform(.3, .95); p = (w['at'](np.array([s]), np.array([1.05]))[0] + (w['q'] + .4 * w['d']) * g.uniform(.03, .34)) * V(-1, 1, 1); air.bead(p, g.uniform(.005, .012), 'spark', 'whL')
# ---- the soft tuft at the tip of the tail
TE = V(0, 1.515, TZ[-1] + .015); B('tuft', tb[-1], TE)
for i in range(6): a = 2 * PI * i / 6 + .3; r_ = V(np.sin(a), np.cos(a), 0); K.quill(TE + Z_ * .06 + r_ * .005, r_ * (.22 + .12 * (i % 2)) - Z_, r_, (.32, .23, .36, .25, .29, .21)[i], .030, 'vane', 'tuft', 'petal', bend=.14, camber=.4, mirror=False, m=14)
# ------------------------------------------------------------ skin
K.ball = K.ball_; LID = lid_line(K, '#232c7a', .004, .008, .6)
K.coat('#4f6fd0', '#5fa4e4', '#d6f0fb', 'fur', .030, marks=[K.m_fade('#6a4fc4', (0, 0, -1), .35, 1.75, amount=.95), K.m_region('#4a4aa8', (.12, 1.12, .08), (.12, .19, .30), .4), K.m_region('#2a3488', (0, 1.425, .43), (.24, .150, .25), .92), LID], tone=.12, gap=.2, mouthc='#3a2a6a')
K.shade = (.68, .74, 1.); K.alive = .05; K.lift = .35
dk.ready(); dk.extras([DOWN, FACE])
from wonder import wonder
wonder(K, ends=[air.fade], into='mist', trace='mist', colors=['#2c62b0', '#86a4ea', '#7f86da'], power='tuft', reach=.34)
K.texw = [(('paneh',), 2.4), (('panef',), 1.25), (('pufdawn', 'pufnoon', 'pufstorm', 'pufstar'), .70), (('ruff', 'ruff2', 'fur3', 'furf', 'rain'), .6)]
K.save(tris=26000)
