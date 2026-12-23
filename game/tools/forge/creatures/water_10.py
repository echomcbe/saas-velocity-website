"""WATER 10. PELAGALE the pelican, the Storm Sail: it carries a piece of the sea in its beak and the weather on its shoulders.

ONE IDEA: its wings are two storm fronts, cloud on top, and what hangs from them instead of feathers is rain. In its pouch lies a whole small bay with the harbour lights still lit.
IMPOSSIBLE BODY: wings of cloud and rain; a beak with a bay in it, clear as glass, that has its own water line and its own evening.
INVENTED OUTLINE: a great wedge of a beak with a glowing belly under it, held low, between two short broad ragged fronts that hang down like curtains.
FACE: long serious bird face, a dark clear eye in a slate mask, amber bill.
RING: none; lights from the bay drift after it in one line.
MOTIF: the hanging curve. Big: the pouch, the two fronts. Medium: cloud heads. Small: strokes of rain, harbour lights.
DIFFERENT from the class: the only bird; weather, not sea, is its cloth; magic is a lit bay in a clear pouch.
Power: the bay in the pouch, it feeds the rain and the lights, Life-Ring, Bucket Brigade and A Whole Bay.
COLOUR: 40 white and pearl, 35 slate violet, 15 amber, 10 bright aqua.
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from water_a_kit import *
GLOW = '#59e0e0'
K = Sea('water_10'); K.lift = 0.; W = K.W; b = K.b; B = b.bone; K.shade = (.56, .54, .72); K.alive = .08
WHITE, SLATE, VIO, AMBER, AQUA, NIGHT = [X(q) for q in ('#f5f7f8', '#7c8b99', '#5a5478', '#f0a13a', '#59e0e0', '#2b2a44')]
K.H = H = .56; K.hc = V(0, 1.72, .44); K.S, K.L = 1., .3; K.nk = [V(0, 1.1, .2)]; K.nb = V(0, 1.1, .2); K.tail = [V(0, .9, -.45)] * 2; h = K.h
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .86, -.16]); B('chest', 'hips', [0, .96, .06]); B('neck0', 'chest', [0, 1.10, .24]); B('neck1', 'neck0', [0, 1.34, .36]); B('neck', 'neck1', [0, 1.54, .28]); B('head', 'neck', [0, 1.70, .36]); B('jaw', 'head', [0, 1.67, .52]); B('tail0', 'hips', [0, .90, -.42])
# ------------------------------------------------ a deep boat of a body, a neck folded in an S
b.ell('chest', (0, .96, .08), (.180, .205, .26), .10); b.ell('hips', (0, .90, -.18), (.150, .150, .28), .12); b.cap('tail0', (0, .90, -.34), (0, .92, -.58), .110, .030, .08); b.slab('tail0', V(0, .92, -.46), V(0, .95, -.78), .10, .13, V(0, 1, 0), .16, .05)
N = catmull(np.array([(0, 1.02, .18), (0, 1.16, .34), (0, 1.34, .37), (0, 1.50, .27), (0, 1.64, .28), (0, 1.72, .38)]), 18); NR = np.interp(np.linspace(0, 1, 18), [0, .25, .6, 1], [.165, .115, .078, .082])
for i in range(17): b.cap('neck0' if i < 6 else 'neck1' if i < 11 else 'neck', N[i], N[i + 1], NR[i], NR[i + 1], .05)
# head: flat crown, cheek, a short crest at the nape; the upper bill grows out of the brow
e_, c_ = K._e, K._c; e_('head', (0, .015, -.02), (.150, .150, .210), .08); e_('head', (.075, -.035, .06), (.085, .095, .140), .06); c_('head', (.085, .085, .150), (.120, .070, -.03), .022, .028, .04)
BA, BE = V(0, 1.715, .54), V(0, 1.42, 1.72)      # the bill: from the brow to the hooked tip, held a little down
BD = unit(BE - BA); BU = unit(np.cross(BD, V(1, 0, 0))); BU = BU if BU[1] > 0 else -BU; bl = np.linalg.norm(BE - BA)
for i in range(9): s0, s1 = i / 9, (i + 1) / 9; w_ = lambda s: np.interp(s, [0, .25, .8, 1], [.078, .056, .058, .034]); b.slab('head', BA + BD * bl * s0 + BU * .035 * (1 - s0), BA + BD * bl * s1 + BU * .035 * (1 - s1), w_(s0), w_(s1), BU, .40, .04 if i < 2 else .012)
b.cap('head', BE - BD * .02, BE + BD * .025 - BU * .060, .022, .008, .02); b.cap('head', BA + BU * .055, BA + BD * bl * .85 + BU * .018, .020, .010, .02)
K.nos = []; K.nz = .3
K.look('calm', at=(.128, .055, .115), look=(.86, .10, .50), size=.122, top='#3a78a8', low='#8ff0ee', tilt=2, lid=0, slit=0, lash='#1c1a30')
def eye(x, y, shape, **k):
    c, e = hero._ep(x, y, shape, top='#4a94c0', low='#9ff4f0', pupil='#0a0c18', lash='#1c1a30', slit=0, iris=(.0, -.05, .56), glow=.35, spark=0); return pupil(alive(c, e, x, y, iris=(.0, -.05, .56), pupil=None), x, y, (.0, -.04), (.26, .22))
hero._ep = hero.eye_paint; hero.eye_paint = eye
K.fold(.006, .007, .09)
# legs: short, strong, broad webbed feet
K.limb('b', 'hips', [(.115, .82, -.10), (.190, .52, .03), (.200, .30, -.05)], [.105, .046, .030], None, bulge=(1.1, 1.0))
for i in range(3): a = (i - 1) * .52 + .16; q = V(.205 + np.sin(a) * .24, .218, -.03 + np.cos(a) * .32); q[0] = .205 + np.sin(a) * .32; m_ = lerp(V(.202, .27, -.04), q, .55) + V(0, .022, 0); b.cap('bbR', V(.202, .27, -.04), m_, .030, .024, .02); b.cap('bbR', m_, q, .024, .019, .012); b.cap('bbR', q, q + unit(q - m_) * .034 - V(0, .006, 0), .012, .003, .006)
b.slab('bbR', V(.205, .240, -.02), V(.245, .216, .155), .040, .135, V(0, 1, .1), .13, .012); b.cap('bbR', V(.202, .27, -.05), V(.195, .222, -.15), .018, .010, .015)      # the web between the toes and a short hind toe
# ------------------------------------------------ the wings: two fronts of cloud. Heads of cloud on an arm, heavy at the shoulder, torn at the end
ARM = catmull(np.array([(.14, 1.12, .04), (.44, 1.44, .06), (.80, 1.62, .0), (1.14, 1.54, -.12), (1.42, 1.26, -.30)]), 40); K.pair('wa', 'chest', ARM[0]); K.pair('wb', 'wa', ARM[17]); K.pair('wc', 'wb', ARM[29]); wb_ = lambda t: 'waR' if t < .42 else 'wbR' if t < .72 else 'wcR'
rg = np.random.default_rng(10); arm = lambda t: np.array([np.interp(t, np.linspace(0, 1, 40), ARM[:, i]) for i in range(3)])
for t in np.linspace(.04, .98, 15):
    r = float(np.interp(t, [0, .25, .6, 1], [.150, .215, .185, .085])); p = arm(t); b.ell(wb_(t), p, (r * .95, r * .80, r * 1.15), .07)
    for j in range(3): a = rg.uniform(-.2, 1.) * 1.5 + (j - 1) * .5; rr = r * rg.uniform(.45, .72); b.ell(wb_(t), p + V(rg.uniform(-.04, .04), np.cos(a) * r * .75, np.sin(a) * r * 1.0 - (.10 if j == 2 else 0)), (rr, rr * .92, rr), .030)
for i, z in enumerate(np.linspace(.27, -.40, 8)):      # breast and flanks: soft heads of cloud, small to the front
    for a in np.linspace(.12, 2.5, 6) + (i % 2) * .2: r = rg.uniform(.048, .078); s_ = np.sqrt(max(.1, 1 - ((z + .05) / .46) ** 2)); b.ell('chest' if z > -.05 else 'hips', V(np.sin(a) * .172 * s_, .945 - np.cos(a) * .190 * s_, z), (r, r * .85, r * 1.15), .045)
K.freeze(); A0 = K.base; K.eyeout = .004
# ------------------------------------------------ cloud feathers: soft plumes on neck, breast and flanks, each laid over the next, every edge dissolves like mist
def plume(p, n, fl, L_, w, cu):
    n = unit(n); f = unit(fl - n * (fl @ n)); sd = np.cross(n, f); s = np.linspace(0, 1, 5)[:, None]; x = np.linspace(-1, 1, 5)[None]; wd = w * np.interp(s, [0, .3, .7, 1], [.55, 1., .95, .55]); up = -.010 + .085 * L_ * 3 * s ** 1.3 * (1 - .35 * s) - wd * .38 * x ** 2; G = p + f * (s * L_)[..., None] + sd * (x * wd + cu * L_ * s ** 2)[..., None] + n * up[..., None]
    i, j = np.meshgrid(np.arange(4), np.arange(4), indexing='ij'); a = (i * 5 + j).ravel(); F_ = np.concatenate([np.c_[a, a + 5, a + 1], np.c_[a + 5, a + 6, a + 1]]); u = np.stack(np.broadcast_arrays(s, x * .5 + .5), 2).reshape(-1, 2); F_ = F_ if np.cross(f, sd) @ n > 0 else F_[:, ::-1]; return G.reshape(-1, 3), F_, u.copy()
def plumep(t, q, P):
    n = noise3(np.c_[q * 2.2, t * 3., 0 * t], 1., 3); fi = noise3(np.c_[q * 13 * (1 - .3 * t), t * 1.6, 0 * t + 5], 1., 2); c = ramp(['#a9b0cc', '#d9dfec', '#ffffff', '#fffaf0'], np.clip(t * 1.25 + .5 * (n - .5) + .25 * (fi - .5), 0, 1)); r = np.maximum(np.abs(q), 0) ** 2.2 + np.clip((t - .55) / .45, 0, 1) ** 2; return c, smooth(1.02, .30, r + .55 * (n - .5) + .45 * (fi - .5)) * smooth(-.02, .16, t), c * .06
pq, bs_ = [], []; rp = np.random.default_rng(4)
def grow(o, d, fl, L_, w): p, nn = K.hit(o, d, .5); pq.append(plume(p, nn, fl, L_ * rp.uniform(.85, 1.15), w, rp.uniform(-.12, .12))); bs_.append(np.tile(p, (25, 1)))
for k, i in enumerate(np.linspace(1, 14, 10)):      # down the neck, a collar at its foot
    c = np.array([np.interp(i, np.arange(18), N[:, j]) for j in range(3)]); t_ = unit(N[min(17, int(i) + 1)] - N[int(i)]); m = 9 if i < 5 else 7; g_ = np.interp(i, [1, 6, 14], [1., .62, .42])
    for a in (np.arange(m) + .5 * (k % 2)) / m * TAU: s_ = unit(np.cross(t_, V(1, 0, 0))); grow(c, V(1, 0, 0) * np.sin(a) + s_ * np.cos(a), -t_, .190 * g_, .070 * g_)
for i, z in enumerate(np.linspace(.26, -.44, 8)):      # breast and flanks
    for a in np.linspace(-2.2, 2.2, 13) + (i % 2) * .18: grow(V(0, .94, z), V(np.sin(a), -np.cos(a), .15 if z > .15 else 0), V(0, -.25, -1), .20, .078)
W.blobs(*shoal(pq), plumep, dict(at=np.vstack(bs_)), 'plume', 200, solid=False)
# ------------------------------------------------ rain for feathers: three hanging curtains on each wing, all driven by one wind
def rain(t0, t1, L_, back, n=26, m=30, ph=0.):
    s, w = np.linspace(0, 1, n), np.linspace(t0, t1, m); G = np.zeros((n, m, 3))
    for j, t in enumerate(w): p = arm(t) - V(0, .05, back); l = L_ * (.80 + .22 * np.sin(t * 9 + ph)) * np.interp(t, [0, .5, 1], [.78, 1.05, .80]); G[:, j] = p + np.stack([.16 * s ** 1.4 * t + .02 * np.sin(t * 40 + ph) * s, -l * s, -.40 * l * s ** 1.5 + .05 * np.sin(t * 17 + ph) * s], 1)
    return G
def rainpaint(sd):
    def fn(t, q, P):
        u = q * .5 + .5; n = noise3(np.c_[u * 4 + sd, t * 1.2, 0 * t], 1., 3); f1 = noise3(np.c_[u * 60 + sd * 7, t * 2.2 - u * 3, 0 * t], 1., 2); f2 = noise3(np.c_[u * 130 + sd, t * 3.5, 0 * t + 8], 1., 2); st_ = smooth(.42, .62, f1); fi = smooth(.55, .72, f2); end = .62 + .42 * (f1 - .3) + .22 * (n - .5)
        c = ramp(['#56507a', '#6f7a9c', '#a4bccc', '#dff2f6'], np.clip(t * .9 + .5 * (n - .5) + .25 * st_, 0, 1)); c = mix(c, X('#f4feff'), fi * .55 * smooth(.1, .5, t)); al = lerp(.97, .20 + .75 * np.maximum(st_ * .8, fi), smooth(.02, .45, t)) * smooth(end + .10, end - .14, t) * smooth(1., .93, np.abs(q)); return c, al, c * .10 + AQUA * (fi * .12 * t)[:, None]
    return fn
for i, (t0, t1, L_, bk) in enumerate(((.10, .98, 1.12, .02), (.05, .88, .98, .12), (.12, .80, .76, -.08))): G = rain(t0, t1, L_, bk, ph=i * 2.); W.sheet(G, rainpaint(i * 3.), 'root', 'rain', 260, mirror=True)
# ------------------------------------------------ the pouch: a clear bay with its own water line
def rim(u): return BA + BD * bl * (.02 + .95 * u) + BU * (.035 * (1 - np.clip(.02 + .95 * u, 0, 1)) - .024)
def half(u): return np.interp(u, [0, .15, .5, .85, 1.], [.070, .050, .050, .046, .012])      # the lower bill lies right under the upper one; the pouch swells out below it
def deep(u): return .56 * np.sin(np.pi * np.clip(u, 0, 1) ** .72) ** .85 + .004
def sac(n=44, m=25): u = np.linspace(0, 1, n); a = np.linspace(-np.pi / 2, np.pi / 2, m); R_ = np.array([rim(q) for q in u]); G = np.zeros((n, m, 3)); G[..., 0] = np.sin(a)[None] * (half(u)[:, None] + .20 * np.sin(np.pi * u)[:, None] * np.sqrt(np.clip(np.cos(a), 0, 1))[None]); G[..., 1] = R_[:, 1:2] - deep(u)[:, None] * np.cos(a)[None] ** .9; G[..., 2] = R_[:, 2:3] - .10 * (np.cos(a)[None] * np.sin(np.pi * u)[:, None]); return G
LV = 1.435
def sacpaint(t, q, P):
    y = P[:, 1]; n = noise3(P, 9., 3) - .5; w = smooth(LV + .012, LV - .004, y + .012 * np.sin(P[:, 2] * 24)); d = np.clip((LV - y) / .30, 0, 1); c = ramp(['#c8fffa', '#59e0e0', '#1aa0bc', '#0f5a86'], np.clip(d * .95 + .3 * n, 0, 1)); clear = X('#ffe0b0'); c = mix(np.tile(clear, (len(t), 1)), c, w); line = gauss(y - LV, .010); rimz = smooth(.80, .97, np.abs(q)); fold = smooth(.70, .95, np.abs(((q * .5 + .5) * 11 + .3 * n) % 1 - .5) * 2) * (1 - w); c = mix(c, WHITE, line * .8); c = mix(c, AMBER, np.maximum(rimz, fold * .35)); caus = smooth(.62, .76, noise3(P * V(1, 1.6, 1), 26., 2)) * w * (1 - d); c = mix(c, WHITE, caus * .5); al = lerp(.30, .66, w); al = np.maximum(np.maximum(al, rimz), line * .9) + .15 * fold; return c, np.clip(al, 0, 1), c * (.10 + .55 * w * (1 - .4 * d) + .4 * line)[:, None]
W.sheet(sac(), sacpaint, 'jaw', 'water', 260)
def level(n=34, m=9):
    u = np.linspace(.05, .97, 300); R_ = np.array([rim(q) for q in u]); ok = (R_[:, 1] - deep(u) < LV - .004) & (R_[:, 1] > LV - .0); u = np.linspace(u[ok][0], u[ok][-1], n); R_ = np.array([rim(q) for q in u]); k = np.clip((R_[:, 1] - LV) / deep(u), 0, 1); ca = k ** (1 / .9); wd = (half(u) + .20 * np.sin(np.pi * u) * np.sqrt(ca)) * np.sqrt(1 - ca ** 2) * .97; x = np.linspace(-1, 1, m); G = np.zeros((n, m, 3)); G[..., 0] = x[None] * wd[:, None]; G[..., 1] = LV + .008 * np.sin(u * 40)[:, None] * np.cos(x * 5)[None]; G[..., 2] = R_[:, 2:3] - .10 * k[:, None] * np.sin(np.pi * u)[:, None]; return G
W.sheet(level(), lambda t, q, P: (mix(ramp(['#8ff4ee', '#d8fffb'], smooth(.45, .7, noise3(P, 30., 2))), WHITE, smooth(.85, 1., np.abs(q))), .72, ramp(['#4fd0d0', '#c0fff8'], smooth(.45, .7, noise3(P, 30., 2))) * .55), 'jaw', 'water', 60)
for sx in (1, -1): W.tube([rim(u) * V(1, 1, 1) + V(sx * half(u) * .98, 0, 0) for u in np.linspace(0, 1, 9)], [.013, .014, .013, .011, .010], lambda t, q, P: (ramp(['#c8741c', '#f0a13a', '#ffd27a'], np.clip(t + .2 * q, 0, 1)), 1, 0 * P), 'jaw', 'solid', 8, 26, 20)
# harbour lights: four still at anchor in the bay, five drift after it in one line
def lamp(k, p, r, par, boat=True):
    B(f'orb{k}', par, p); W.blobs(*orb(V(*p) + V(0, r * 1.5, 0), r, 8, 10), lambda t, q, P: (ramp(['#ffb347', '#fff0c0'], .5 + .5 * q), 1, ramp(['#ff9a2a', '#ffe0a0'], .5 + .5 * q) * 1.5), f'orb{k}', 'lamp', 20)
    if boat: v, f, u = orb((0, 0, 0), 1., 7, 12); v = v * V(1.1, .7, 2.2) * r; v[:, 1] = np.where(v[:, 1] > 0, v[:, 1] * .1, v[:, 1]); W.blobs(v + V(*p), f, u, lambda t, q, P: (ramp(['#4a2c18', '#a8703a'], .5 + .5 * q), 1, 0 * P), f'orb{k}', 'solid', 12)
for k, (u, x, dy, r) in enumerate(((.36, .02, .10, .030), (.54, .05, .20, .026), (.66, -.02, .07, .022))): R_ = rim(u); lamp(k, (x, LV - dy, R_[2] - .06), r, 'jaw', False)      # three lamps swim in the bay
# ------------------------------------------------ plumage: white body with soft vanes, a slate mask, cloud on the wings
def coat(A, N, q, P, Na):
    x, y, z = A.T; w1, w2, w3 = noise3(P, 4., 3) - .5, noise3(P + 5, 14., 3) - .5, noise3(P + 9, 60., 2) - .5; up = Na[:, 1]; da, ja = AT.query(A); wing = smooth(.24, .34, x) * smooth(.62, .74, y); bill = smooth(.10, .16, (A - BA) @ BD) * (np.abs((A - BA) @ BU) < .14) * (z > .5); leg = smooth(.64, .58, y) * (1 - wing) * (y < .66)
    an_ = np.arctan2(x, 1.05 * (y - .95)); ph = (y * .75 - z * .55 + .02 * w1) * 17; rw = np.floor(ph); cx_ = np.abs((an_ * 5.5 + .5 * (rw % 2)) % 1 - .5) * 2; vane = np.clip((1 - ph % 1) * .75 + .55 * cx_ ** 2 - .12, 0, 1); body = 1 - np.maximum(np.maximum(wing, bill), leg); c = mix(X('#dfe6ec'), WHITE, smooth(-.3, .5, up + .5 * w1)); c = mix(c, X('#aeb6cc'), smooth(.1, -.8, up + .4 * w1) * .8); c = c * (1 - .03 * body * smooth(.70, .98, vane) + .10 * w2)[:, None]
    cl = ramp(['#3d3a5e', '#6a6890', '#a9b2c8', '#f0f3f8', '#ffffff'], np.clip(.42 + .48 * up + .45 * w1 + .30 * w2, 0, 1)); cl = mix(cl, X('#ffc888'), smooth(.45, .85, Na @ unit(V(.6, .35, .7)) + .4 * w2) * .40); c = mix(c, cl, wing)
    mask = np.exp(-(np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.125, .050, .130)) / V(.09, .085, .150), axis=1)) ** 3); c = mix(c, X('#f6c67e'), mask * .85); s = np.clip((A - BA) @ BD / bl, 0, 1); bc = ramp(['#b8621a', '#f0a13a', '#ffc766', '#e8862a'], np.clip(s + .25 * w1, 0, 1)); bc = mix(bc, X('#7c4a2a'), smooth(.55, .8, noise3(P * V(3, 3, .5), 9., 3)) * .30); c = mix(c, bc, bill); c = mix(c, ramp(['#c8741c', '#f0a13a'], np.clip(.5 + 1.4 * w2, 0, 1)) * (1 + .25 * w3)[:, None], leg); nape = np.exp(-(np.linalg.norm((q - V(0, .10, -.24)) / V(.10, .10, .12), axis=1)) ** 2); c = mix(c, X('#f3c98a'), nape * .6)
    return c, -.0022 * body * smooth(.70, .98, vane) + .0008 * w3 * body + .006 * wing * w2, cl * (wing * .06)[:, None]
AT = KD(ARM); K.paint(coat, mouthc='#c8741c', rough=.85)
K.pose = dict(root=[.04, 0, 0], chest=[-.03, .08, .02], neck0=[.06, .10, 0], neck1=[-.05, .10, 0], neck=[.04, .10, 0], head=[.0, .02, -.04], waR=[0, .10, -.06], waL=[0, .20, -.10], wbR=[0, .16, -.16], wbL=[0, .10, .10], wcR=[0, .16, -.20], wcL=[0, .10, .16], baR=[-.06, 0, .04], baL=[.06, 0, -.04], bbR=[.04, 0, 0], bbL=[-.04, 0, 0])
W.rough = dict(rain=.9, plume=.9, solid=.7); W.done()
from wonder import wonder
wonder(K, trace='ripples', power=(0, 1.40, .95), reach=.26)
from solid import solid; solid(K)
K.save(res=.0066, tris=30000)
