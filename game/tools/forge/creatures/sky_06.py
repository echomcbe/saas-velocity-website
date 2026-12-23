"""SKY 6. ODONAUT, the pilot that wears four panes of sky. Size 1.8 m.
Power: the three soft vanes at the tip of its tail; they wind up the air, and the weather in its wings runs out behind it as cloud and rain, Rotor Tail / The One That Got Away.

One idea: it pulled four wet pieces of sky out of its own back, and each kept its weather: sunrise, noon, thunderstorm, stars. The panes have no lower edge, there the weather simply runs out into the air.
Real animal, still readable at once: a dragonfly, by the four long wings, the great eyes that fill the head and the long thin body.
What cannot be: rain falls out of the third wing, stars drift out of the fourth.
Motif: the long drop. Big: wings. Medium: tail vanes, eyes. Small: fur of the collar.
Colour: ice blue to storm violet body, lime only in seams and eyes; the skies carry the colour."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from skykit2 import *
GLOW = '#8fd0ff'
K = Sky('sky_06'); b = K.b; B = b.bone; H = 1.0; hc = V(0, 1.50, .375); TC = V(0, 1.50, 0); K.H, K.hc, K.S, K.L = H, hc, 1.5, .4; K.headtex, K.bodytex, K.headr = 'fur', 'fur', .22
h = K.h; col = lambda q, n: np.tile(hexc(q), (n, 1))
# ------------------------------------------------------------ the four skies. s: root 0 to tip 1, c: front edge 0 to open edge 1, u and y: the same in metres, y upwards
WINGS = dict(f=dict(root=V(.10, 1.665, .085), d=unit(V(1, .10, .40)), L=1.72, lead=pch([0, .2, .5, .8, 1], [.02, .035, .045, .015, -.075]), wd=pch([0, .06, .30, .62, .86, .96, 1], [.08, .19, .45, .55, .44, .24, .02])),
             h=dict(root=V(.10, 1.650, -.095), d=unit(V(1, .04, -.42)), L=1.56, lead=pch([0, .2, .5, .8, 1], [.02, .035, .045, .010, -.085]), wd=pch([0, .06, .22, .55, .84, .96, 1], [.12, .36, .66, .64, .47, .25, .02])))
for w in WINGS.values(): w['n'] = unit(Y_ - w['d'] * (Y_ @ w['d'])); w['q'] = np.cross(w['d'], w['n']); w['q'] = w['q'] if w['q'][2] < 0 else -w['q']
def heap(u, y, y0, r0, seed, L=1.8, n=11):
    """Cumulus as a painter does it: round heads side by side. Returns how much cloud, and how lit it is."""
    g = np.random.default_rng(seed); X = np.linspace(0, L, n) + g.uniform(-.05, .05, n); R = r0 * g.uniform(.6, 1.35, n); m, lit = np.zeros(len(u)), np.zeros(len(u))
    for x, r in [(x + dx * r, r * k, dy * r) for x, r in zip(X, R) for dx, dy, k in ((0, 0, 1.), (.7, .35, .5), (-.7, .25, .55), (.1, .75, .55))] and [((x + dx * r, y0 + dy * r), r * k) for x, r in zip(X, R) for dx, dy, k in ((0, 0, 1.), (.7, .35, .5), (-.7, .25, .55), (.1, .75, .55))]:
        d = np.hypot(u - x[0], y - x[1]) / r; a = smooth(1.03, .90, d); l = np.clip(.52 + .50 * ((y - x[1]) * .85 + (x[0] - u) * .40) / r, 0, 1); lit = lerp(lit, l, a); m = np.maximum(m, a)
    m = np.maximum(m, smooth(.02, -.04, y - y0)); return m, lit
def bolt(a, z, seed, n=9, j=.05):
    g = np.random.default_rng(seed); P = np.linspace(0, 1, n)[:, None] * (np.array(z) - a) + a; P[1:-1] += g.normal(0, j, (n - 2, 2)); return P
def bdist(u, y, P): return np.min([seg_d(np.c_[u, y, 0 * u], (*p, 0), (*q, 0))[1] for p, q in zip(P[:-1], P[1:])], 0)
def weather(kind, u, y, s, c):
    n = len(u); fb = noise3(np.c_[u * 1.0, y * 2.2, np.full(n, 3.)], 3., 4) - .5
    if kind == 'dawn':
        o = ramp(['#5a4cb8', '#a35cc0', '#f0719a', '#ff9d6e', '#ffd079', '#ffeaa8'], np.clip(c * 1.0 + .10 * fb, 0, 1)); d = np.hypot(u - .95, y + .36); g = np.exp(-(d / .30) ** 2); o = mix(o, hexc('#ffe39a'), .75 * g); sun = smooth(.115, .105, d); o = mix(o, hexc('#fff6d2'), sun); e = .16 + .40 * g + .30 * sun
        bar = smooth(.10, .20, fb + .10 * np.sin(y * 34 + 5 * fb)) * smooth(.1, .3, c); o = mix(o, hexc('#ff8f9e'), .55 * bar); m, l = heap(u, y, -.50, .10, 5); o = mix(o, ramp(['#c45a9a', '#ff8f8a', '#ffd9b0'], l), m)
    elif kind == 'noon':
        o = ramp(['#1560c8', '#2f8fe8', '#6cc4f8', '#c4ecff'], np.clip(c * 1.05 + .05 * fb, 0, 1)); m0, l0 = heap(u, y, -.32, .085, 11); o = mix(o, ramp(['#8cc6f0', '#d8f0ff'], l0), .75 * m0); m, l = heap(u, y, -.45, .14, 12); o = mix(o, ramp(['#8fb8ea', '#dcecff', '#ffffff'], l), m); e = .13 + .10 * m
    elif kind == 'storm':
        o = ramp(['#1a1440', '#33246e', '#5a3f9e', '#7f68b8'], np.clip(c * .9 + .5 * fb, 0, 1)); m0, l0 = heap(u, -y, .085, .095, 21); o = mix(o, ramp(['#191338', '#4a3a86', '#8574c0'], 1 - l0), .85 * m0); e = np.full(n, .05)
        for a, z, sd, w in (((.74, -.06), (.90, -.62), 2, 1.), ((.80, -.30), (.58, -.58), 3, .55), ((1.16, -.10), (1.12, -.42), 8, .5)):
            d = bdist(u, y, bolt(a, z, sd)); k = np.exp(-(d / (.050 * w)) ** 2); o = mix(o, hexc('#b79cff'), .60 * k); l = smooth(.0085 * w, .0045 * w, d); o = mix(o, hexc('#fdf6d8'), l); e = e + .35 * k + .8 * l
    else:
        o = ramp(['#0a1040', '#152068', '#2a3a9c', '#5a62c4'], np.clip(c * .95 + .1 * fb, 0, 1)); mw = np.exp(-((y + .24 - .13 * np.sin(u * 2.2 + .4)) / .085) ** 2) * (.7 + 1.5 * fb); o = mix(o, hexc('#a58af0'), np.clip(.60 * mw, 0, 1)); e = .06 + .12 * np.clip(mw, 0, 1); g = np.random.default_rng(4); S_ = np.c_[g.uniform(.08, 1.6, 190), g.uniform(-.56, .03, 190)]; R = .0035 + .0085 * g.random(190) ** 4; d, j = cKDTree(S_).query(np.c_[u, y]); k = smooth(1.1, .5, d / R[j]); o = mix(o, hexc('#fff8e0'), k); e = e + .9 * k
        mo = smooth(.078, .072, np.hypot(u - 1.12, y + .15)) * smooth(.066, .072, np.hypot(u - 1.155, y + .130)); o = mix(o, hexc('#fff2c4'), mo); e = e + .6 * mo + .25 * np.exp(-(np.hypot(u - 1.12, y + .15) / .16) ** 2); m, l = heap(u, y, -.58, .10, 31); o = mix(o, ramp(['#2a348c', '#5c66cc', '#a9b4f4'], l), .9 * m)
    return o, e
def pane(w, kinds):
    def art(P, t, x, c0, e0):
        A = np.c_[np.abs(P[:, 0]), P[:, 1:]] - w['root']; u = A @ w['d']; s = np.clip(u / w['L'], 0, 1); y = -(A @ w['q']); ld = w['lead'](s); wd = np.maximum(w['wd'](s), .02); c = np.clip((-y + ld) / wd, 0, 1); R = P[:, 0] > 0; o, e = np.zeros((len(P), 3)), np.zeros(len(P))
        for q, k in ((R, kinds[0]), (~R, kinds[1])):
            if q.any(): o[q], e[q] = weather(k, u[q], y[q], s[q], c[q])
        return o, np.clip(o * e[:, None], 0, 1)
    return art
K.colour('panef', ['#8fd0ff'], art=pane(WINGS['f'], ('dawn', 'noon')), rough=.55); K.colour('paneh', ['#8fd0ff'], art=pane(WINGS['h'], ('storm', 'star')), rough=.55)
K.colour('strut', ['#2c2a6a', '#4a6fc0', '#9fe0f4', '#e4fbd0'], rough=.7); K.colour('vein', ['#5a6fd0', '#bfe4fa', '#f2fcff'], glow=(0, .12), rough=.7); K.colour('ruff', ['#7f9fd8', '#cfe6fa', '#ffffff'], rough=.8); K.colour('ruff2', ['#5a5cb8', '#8f9ae0', '#cfe0ff'], rough=.8); K.colour('vane', ['#5a4ac0', '#4fb4e8', '#b8f0ff', '#d8f77a'], glow=(.05, .40), rough=.6); K.colour('feel', ['#2c2a6a', '#6f7fe0', '#c9f04a'], glow=(0, .5)); K.colour('leg', ['#6fb4e8', '#5f78d4', '#4a3fa8'], rough=.8); K.colour('leg2', ['#4a3fa8', '#3a3090', '#8fa8f0'], rough=.8)
for n, q in dict(pufdawn=['#fff0d8', '#ffc0a0', '#e8709e'], pufnoon=['#ffffff', '#e4f3ff', '#9cc6f2'], pufstorm=['#a596dc', '#64509c', '#2f2260'], pufstar=['#a9b8ff', '#5666cc', '#26307e']).items(): K.colour(n, q, glow=.14, rough=.85)
K.colour('rain', ['#cfd8ff', '#a9b8ff'], glow=.35, rough=.5); K.colour('spark', ['#fff8e0', '#ffe9a8'], glow=.9)
# ------------------------------------------------------------ body: a deep furry chest, a waist, a long tapering tail
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('neck', 'chest', V(0, 1.50, .20)); B('head', 'neck', V(0, 1.50, .28)); B('jaw', 'head', h(0, -.08, .02)); K.nk, K.nb = [V(0, 1.5, .2), hc], V(0, 1.5, .2)
b.ell('chest', TC + V(0, .02, .02), [.158, .178, .225], .08, rot(-8)); b.ell('chest', TC + V(0, .10, -.02), [.115, .095, .190], .07); b.ell('chest', TC + V(0, -.06, .06), [.120, .120, .150], .06); b.cap('neck', V(0, 1.50, .16), V(0, 1.50, .30), .080, .070, .05)
NT = 9; TZ = np.linspace(-.17, -1.72, NT + 1); tb = [f'tail{i}' for i in range(NT)]
for i in range(NT): B(tb[i], 'chest' if i == 0 else tb[i - 1], V(0, 1.515, TZ[i]))
TR = pch([0, .10, .30, .60, .82, .93, 1], [.098, .080, .062, .052, .060, .050, .022]); K.tail = [V(0, 1.515, z) for z in TZ[:6]]
for i in range(NT):
    for k in range(3): q0, q1 = (i + k / 3) / NT, (i + (k + 1) / 3) / NT; f = [(.86, 1.06), (1.06, 1.05), (1.05, .86)][k]; b.cap(tb[i], V(0, 1.515, lerp(TZ[0], TZ[-1], q0)), V(0, 1.515, lerp(TZ[0], TZ[-1], q1)), float(TR(q0)) * f[0], float(TR(q1)) * f[1], .012 if i or k else .06)
# ---- head: two deep pools of eyes in a small soft face
e_, cc = K._e, K._c; e_('head', (0, .010, -.040), (.135, .120, .115), .05); e_('head', (0, -.045, .065), (.082, .078, .085), .06); e_('head', (0, -.070, .118), (.050, .042, .046), .04); e_('head', (.066, -.085, .040), (.058, .048, .070), .05); K.nz = .18; K.eyerim = .03
def eyepaint(x, y):
    """Looking down into clear water: bright shallows below, darkness above, slow rings from one drop."""
    S = x.shape; dx, dy = x + .14, y - .04; r = np.hypot(dx, dy) / .98; rr = np.hypot(x, y); w = noise3(np.c_[x.ravel() * 1.6, y.ravel() * 1.6, np.zeros(x.size)], 2.2, 3).reshape(S) - .5; q = np.clip(.52 - .46 * y + .26 * w, 0, 1); C = ramp(['#0e1a5c', '#15489c', '#1f9ac0', '#5fd8b4', '#d4f56a'], q.ravel()).reshape(*S, 3)
    ca = 1 - np.abs(noise3(np.c_[x.ravel(), y.ravel(), np.full(x.size, 7.)], 4.2, 2).reshape(S) - .5) * 14; C = mix(C, hexc('#d8fff0'), .30 * np.clip(ca, 0, 1) * smooth(.3, -.6, y)); ring = np.maximum(smooth(.030, .010, np.abs(r - .66)), .7 * smooth(.024, .008, np.abs(r - .86))); C = mix(C, hexc('#c8fff4'), .45 * ring * smooth(.7, -.3, y)); C = mix(C, hexc('#071034'), smooth(.46, .37, r)); C = mix(C, hexc('#0a1448'), smooth(1.05, 1.35, rr)); E = C * (.34 * smooth(.42, .6, r) * smooth(.3, -.7, y))[..., None]
    return alive(C, C * .04 + E, x, y, iris=(-.14, .04, .98), pupil=(.42, .42), calm=.55, glow=.6, top=.72, light=(-.22, .34))
K.eyeball((.100, .030, .050), (.74, .20, .64), -12, .138, 1.12, [(-.94, -.20), (-.76, .10), (-.32, .30), (.22, .45), (.72, .46), (.98, .16), (.84, -.32), (.42, -.64), (-.10, -.74), (-.66, -.58)], sink=-.050, hollow=(1.05, 1.0, .34), lift=.95, rim=(.0115, .0150), paint=eyepaint)
# ---- six legs folded to a basket
LEGS = []
for i, (z, zk, zf, l) in enumerate(((.13, .27, .30, .9), (.03, .08, .13, 1.), (-.07, -.13, -.04, 1.1))):
    J = [V(.080, 1.40, z), V(.215 * l, 1.29, zk), V(.120, 1.105 - .02 * i, zf), V(.050, 1.040 - .02 * i, zf + .05)]; K.pair(f'l{i}a', 'chest', J[0]); K.pair(f'l{i}b', f'l{i}a', J[1]); LEGS.append(J)
K.freeze()
for i, (a, k, f, t_) in enumerate(LEGS):
    K.yarn([a, lerp(a, k, .5) + V(.01, .012, 0), k], lambda t: .021 * pch([0, .3, .8, 1.], [.95, 1.15, .62, .60])(t), 'leg', f'l{i}aR', plies=1, m=18, seg=9, mirror=True); K.yarn([k + (k - f) * .02, lerp(k, f, .4) + V(.012, 0, 0), f, t_], lambda t: .0135 * pch([0, .06, .3, .75, 1.], [.75, 1., 1.05, .50, .16])(t), 'leg2', f'l{i}bR', plies=1, m=26, seg=9, mirror=True)
    for j in range(0): p = lerp(k, f, .25 + .2 * j); K.quill(p, unit(f - k) * .7 + V(-.7, 0, 0), Z_, .050 - .005 * j, .0045, 'leg2', f'l{i}bR', 'lance', m=6, nx=3)
# ---- collar of fur
for r_ in range(9):
    q = r_ / 8; z = lerp(-.12, .225, q); m_ = 17 if r_ < 7 else 14; pn = 'ruff2' if r_ < 3 else 'ruff'
    for j in range(m_ + 1):
        a = PI * (j + .5 * (r_ % 2)) / m_
        if a > PI + .01 or (r_ < 4 and a > 1.9 + .25 * r_): continue
        mid = a < .02 or a > PI - .02; p, n = K.hit(V(0, 1.50, z), V(np.sin(a), np.cos(a), 0), .5); p[0] *= not mid; n[0] *= not mid; K.quill(p - n * .014, V(n[0] * .50, n[1] * .50, -1.), n, lerp(.09, .125, np.sin(PI * q)) * K.r.uniform(.8, 1.15), .027, pn, 'chest', 'petal', bend=-.22, side=0 if mid else K.r.uniform(-.14, .14), camber=.6, mirror=not mid, m=7, nx=3)
for i, (x, L_) in enumerate(((.034, .30),)): p, _ = K.hit(h(x, .02, .05), V(.10, 1, .3), .4); K.quill(p - Y_ * .01, V(.30 + .3 * i, .62, -.35), V(0, .4, 1), L_, .015, 'feel', 'head', 'lance', bend=-.35, camber=.5, m=12)
# ---- the panes
for n, w in WINGS.items():
    for q, s_ in ((-1, 'L'), (1, 'R')): B('w' + n + s_, 'chest', w['root'] * V(q, 1, 1))
    S, C = np.linspace(0, 1, 46), np.linspace(0, 1, 20); w['at'] = at = lambda s, c, w=w: w['root'] + w['d'] * (s * w['L'])[..., None] + w['q'] * (-w['lead'](s) + c * w['wd'](s))[..., None] + w['n'] * (.05 * np.sin(PI * s) - .10 * s ** 2.5 + .035 * np.sin(PI * c) * smooth(0, .3, s) + .006 * np.cos(c * 22) * (1 - c))[..., None]
    G = np.stack([at(S, np.full(46, c)) for c in C]); w['pal'] = 'pane' + n; w['G'] = G
    K.yarn(at(np.linspace(0, .985, 14), np.zeros(14)), lambda t: .0135 * (1 - .72 * t) + .010 * smooth(.12, .0, t), 'strut', 'w' + n + 'R', plies=1, m=60, seg=8, mirror=True)
for n, w in WINGS.items():      # a few long veins fan out of the root and hold the pane
    for a, e1, r in ((.13, .93, .0062), (.32, .88, .0054), (.55, .80, .0048), (.78, .62, .0042)): q = np.linspace(.015, e1, 16); K.yarn(w['at'](q, a * smooth(-.05, .28, q)) + w['n'] * .002, lambda t, r=r: r * (1 - .75 * t), 'vein', 'w' + n + 'R', plies=1, m=40, seg=6, mirror=True)
air = Air(K)
for n, w in WINGS.items():
    K.grid(w['G'], np.linspace(0, 1, 46), np.linspace(-1, 1, 20), w['n'], w['pal'], 'w' + n + 'R', th=.0022)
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
        air.cloud(w['at'](np.array([.55]), np.array([.56]))[0] * m, w['d'] * m, fr * m, L_, .46, bn, pn, n=8, seed=int(3 + 2 * q + (n == 'h')), thick=.40, e0=.02, rim=.20, foot=.20, nu=62, nv=34, mirror=False, light=light, up=w['q'] * m)
dn = rc.T @ -Y_; w = WINGS['h']
for i in range(34): s = g.uniform(.18, .85); p = w['at'](np.array([s]), np.array([g.uniform(.92, 1.15)]))[0] + dn * g.uniform(.02, .34); l = g.uniform(.10, .20); K.yarn([p, p + dn * l * .5, p + dn * l], lambda t: 0.0066 * np.sin(PI * np.clip(t * .8 + .2, 0, 1)) + .0004, 'rain', 'whR', plies=1, m=5, seg=5)
for i in range(16): s = g.uniform(.2, .95); p = (w['at'](np.array([s]), np.array([1.05]))[0] + (w['q'] + .4 * w['d']) * g.uniform(.03, .34)) * V(-1, 1, 1); air.bead(p, g.uniform(.005, .012), 'spark', 'whL')
# ---- the three vanes at the tip of the tail and the ring of air they turn
TE = V(0, 1.515, TZ[-1] + .015); B('ringT', tb[-1], TE)
for i in range(3): a = 2 * PI * i / 3 + .3; r_ = V(np.sin(a), np.cos(a), 0); K.quill(TE - r_ * .006, r_ + V(0, 0, -.30), np.cross(r_, Z_) * .35 + Z_, 0.34, .078, 'vane', 'ringT', 'drop', bend=-.16, side=.10, camber=.35, mirror=False, m=14)
air.ring(TE - Z_ * .10, Z_, .315, .030, 'ringT', tb[-1], flare=.2, e0=.18, e1=.55, streaks=2, m=70, nx=7)
# ------------------------------------------------------------ skin
seam = lambda A, N, q, P: (smooth(.0075, .0035, np.min([np.abs(A[:, 2] - z) for z in TZ[1:-1]], 0)) * (A[:, 2] < -.2), '#a8ecd0', .35)
def spine_(A, N, q, P): t = np.clip((-.17 - A[:, 2]) / 1.55, 0, 1); z = ((t * NT) % 1.); wv = .012 + .020 * np.sin(PI * z); return smooth(1.15, .85, np.abs(P[:, 0]) / wv) * (N[:, 1] > .1) * (A[:, 2] < -.17), '#38308c', 0.
K.coat('#4f6fd0', '#5fa4e4', '#d6f0fb', 'fur', .030, marks=[K.m_fade('#6a4fc4', (0, 0, -1), .35, 1.75, amount=.95), spine_, seam, K.m_head('#e6f6ff', (0, -.07, .13), (.085, .055, .085)), K.m_head('#3a3a94', (0, .13, -.03), (.10, .07, .12), .4), K.m_region('#4a4aa8', (.12, 1.12, .08), (.12, .19, .30), .4), K.m_line('#2f3f94', [(0, -.092, .160), (.030, -.092, .155), (.060, -.082, .130), (.084, -.066, .098)], .0052, head=True), K.m_lid('#141a50', .004, .014, .8)], tone=.12, gap=.2, mouthc='#3a2a6a')
K.shade = (.68, .74, 1.); K.alive = .05; K.lift = .35
from wonder import wonder
wonder(K, ends=[air.fade], into='mist', trace='mist', colors=['#2c62b0', '#bcdcf8', '#fff4dc'], power='ringT', reach=.34)
K.save(tris=46000)
