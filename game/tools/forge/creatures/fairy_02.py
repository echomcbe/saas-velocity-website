"""FAIRY 2. CHRYSALORA, the Rose Window Queen (chrysalis + aurora).
ONE IDEA: her wings are stained glass cut from pure light. When all four stand open they are one rose window, and without sun or wall the whole round window lies glowing on the ground below her.
BODY: a slim butterfly queen of violet velvet; her abdomen is one long drop of living glass in which the panes keep moving.
CANNOT BE: glass that weighs nothing and shines by itself; a crown of three panes that floats above her head; the loose pieces the old glassmaker laid in the grass come free from her hem, grow wings and fly.
Power: the light on her brow, lit by every colour of the window, a river of light butterflies streams from the glass and circles her, Royal Passage and The Unbuilt Chapel.
BUTTERFLY: real wing veins are the leads, scaled hem spots are the roundels, swallowtails are the train, clubbed feelers the crown, four slender legs trailing (the front pair of brush-footed butterflies stays folded in the ruff), velvet thorax, the slow opening and closing in the morning.
WHY FAIRY: she lives in flower meadows and wears every colour of them; where her window falls on the ground, flowers open in the colour of their pane.
SHAPE MOTIF: the pointed pane (lancets, crown, tails, petals). FLOW: from the heart out along the spokes, off the hem and round her with the butterflies.
COLOUR: magenta and violet above, turquoise below, apricot at the heart; dark violet leads hold it together."""
import sys, os, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from scipy.ndimage import gaussian_filter
TAU = 2 * np.pi; D = np.radians
class Queen(Beast):
    def _eyes(s, iris, one, S=512): q = super()._eyes(iris, one, S); q['rough'] = .85; q['v'] = q['v'] + q['n'] * .0012; return q
K = Queen('fairy_02'); b = K.b; B = b.bone
K.pal('fur', ['#5a2068', '#7a2e86', '#9a4a9c']); K.pal('claw', ['#c24a96', '#ffb58c']); K.pal('feel', ['#4a1a5e', '#8a3a9c', '#c24aa6', '#ff9e8a'], glow=(.0, .25)); K.pal('curl', ['#e0708a', '#ff9e8a', '#ffc890'], glow=(.10, .30)); K.pal('club', ['#ff9e7a', '#ffd9a0', '#fff6de'], glow=(.35, 1.)); K.pal('heartl', ['#ffb070', '#ffe0a8', '#fffbe8'], glow=(.7, 1.1))
K.pal('stem', ['#8d5cba', '#d99bd0'], glow=(.0, .2)); K.pal('fa', ['#8a2a86', '#d8329b', '#ff9ec4', '#ffe2ec'], rim='#fff0f4', rimw=.10, glow=(.15, .45)); K.pal('fb', ['#1a6f86', '#2cc4bd', '#a6f4e4', '#e8fff6'], rim='#f4fffa', rimw=.10, glow=(.15, .45)); K.pal('fc', ['#c24a7a', '#ff9e7a', '#ffd9a0', '#fff6de'], rim='#fff6e4', rimw=.10, glow=(.15, .45)); K.pal('seam', ['#3a1348', '#5a2068'])

# ================================================================ the body: slim and velvety, one S from the crown to the drop of glass
CC = V(0, 1.660, -.120); TILT = 80.; WY = V(0, np.sin(D(TILT)), np.cos(D(TILT))); WN = V(0, np.cos(D(TILT)), -np.sin(D(TILT)))      # heart of the window, up in the window, its back side
K.S, K.L, K.H = 1.34, .3, 1.06; H = K.H; h = K.h; K.alive = .04; K.shade = (1., .90, .97); HC = K.hc = V(0, 2.005, .255); TC = V(0, 1.640, .070); K.lift = 0.; NB = V(0, 1.785, .135); K.nb = NB; K.nk = [NB]
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('neck', 'chest', NB); B('head', 'neck', h(0, -.10, -.06)); B('jaw', 'head', h(0, -.10, .10))
ax_ = unit(V(0, .92, .38)); b.ell('chest', TC, [.112, .172, .122], .06, align(ax_)); b.ell('chest', TC + V(0, .090, .035), [.100, .098, .100], .06, align(ax_)); b.cap('neck', V(0, 1.770, .115), h(0, -.05, -.045), .070, .066, .08)
AB = catmull([TC + V(0, -.11, -.015), V(0, 1.430, .050), V(0, 1.260, .078), V(0, 1.090, .078), V(0, .940, .095), V(0, .820, .165)], 41); AR = PchipInterpolator([0, .10, .32, .56, .80, .95, 1], [.062, .074, .112, .100, .056, .022, .006])(np.linspace(0, 1, 41)); par = 'chest'; NA = 4
for i in range(NA): B(f'tail{i}', par, AB[int(i * 40 / NA)]); par = f'tail{i}'
for i in range(40): b.cap(f'tail{min(NA - 1, int(i * NA / 40))}', AB[i], AB[i + 1], AR[i], AR[i + 1], .010 if i else .05)
LG = [[V(.060, 1.540, .110), V(.124, 1.390, .190), V(.104, 1.170, .215), V(.074, 1.030, .262)], [V(.056, 1.480, .070), V(.138, 1.290, .060), V(.120, 1.020, .055), V(.088, .860, .110)]]
for i, l in enumerate(LG):
    pr = 'chest'
    for q, p in zip('abc', l): K.pair(f'l{i}{q}', pr, p); pr = f'l{i}{q}'
    a, k_, w_, t_ = l; m = lerp(a, k_, .5) + V(.004, .006, 0); b.cap(f'l{i}aR', a, m, .0200, .0180, .03); b.cap(f'l{i}aR', m, k_, .0180, .0112, .02); s1 = lerp(k_, w_, .35) + V(.005, 0, .005); b.cap(f'l{i}bR', k_, s1, .0108, .0122, .010); b.cap(f'l{i}bR', s1, w_, .0122, .0076, .010); f1 = lerp(w_, t_, .55); b.cap(f'l{i}cR', w_, f1, .0082, .0062, .008); b.cap(f'l{i}cR', f1, t_, .0062, .0040, .008)
K.claws = []; K.nos = []; K.nz = .30
# ================================================================ the head: a small heart-shaped face with a fine chin, big calm eyes that look forward
c_, e_ = K._c, K._e
e_('head', (0, .004, -.020), (.150, .146, .150), .06); e_('head', (0, -.022, .050), (.112, .104, .086), .08); e_('head', (.050, -.060, .062), (.056, .046, .060), .06)
e_('head', (0, -.070, .118), (.026, .022, .026), .045); e_('jaw', (0, -.100, .078), (.034, .024, .040), .055)
EA, EL = (.100, .006, .088), (.68, .05, .73); ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); t6 = D(-3); eu, ev = eu * np.cos(t6) + ev * np.sin(t6), ev * np.cos(t6) - eu * np.sin(t6); ER_ = np.stack([eu, ev, ed], 1); ep = K.drop(b.arrays(), [h(*EA)], ed)[0]
b.ell('head', ep + (ed * .036 + ev * .004) * H, V(.086, .090, .028) * H, .050 * H, ER_, -1); b.ell('head', ep - ed * .0580 * H, V(.083, .087, .061) * H, .010 * H, ER_)
K.my = lambda P: K.hc[1] + (-.098 + .008 * np.clip((K.hc[2] + .20 * K.H - P[:, 2]) / (.06 * K.H), 0, 2) ** 2) * K.H
EYES['queen'] = [(-.99, -.06), (-.84, .42), (-.34, .68), (.34, .74), (1.02, .56), (1.03, -.04), (.70, -.66), (.04, -.93), (-.66, -.68)]
K.look('queen', at=EA, look=EL, size=.0765, top='#0a3a5a', low='#4fe0d4', tilt=-3, lid=0, iris=(.02, -.02, .60), lash='#2a0d3a')
def rose_eye(x, y, shape, **k):
    """Old, kind eyes: a little rose window of turquoise and gold round a wide dark pupil."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); dx, dy = x - .02, y + .02; r = np.hypot(dx, dy * .98) / .97; a = np.arctan2(dy, dx)
    c = ramp(['#e59ad6', '#a05ac0', '#6a2f92', '#3a1658'], np.clip((dy + .6) / 1.1, 0, 1).ravel()).reshape(*n, 3); e = c * .25; m = smooth(1.03, .97, r); g = ramp(['#d6ffe6', '#6cf0dc', '#34c4dc', '#2f80d4', '#3a3eb0', '#241260'], np.clip(.46 + .62 * dy, 0, 1).ravel()).reshape(*n, 3); n_ = 12; r1 = r * (1 - .06 * np.cos(a * n_)); k1 = np.floor(a / TAU * n_ + .5 * (r1 < .60)); ring_ = (r1 < .60) * 1. + (r1 < .36); f1 = np.modf(np.abs(np.sin(k1 * 12.9898 + ring_ * 78.233) * 43758.5453))[0]; g = g * (.88 + .26 * f1)[..., None]; g = mix(g, hexc('#e8fff8'), .16 * smooth(.72, .95, f1)); ln = np.minimum(np.abs(((a / TAU * n_ + .5 * (r1 < .60)) % 1) - 0.) , np.abs(((a / TAU * n_ + .5 * (r1 < .60)) % 1) - 1.)) * TAU / n_ * r1; ln = np.minimum(ln, np.minimum(np.abs(r1 - .60), np.abs(r1 - .36)) * 1.0); g = mix(g, hexc('#c8fff4'), smooth(.026, .008, ln) * .22); g = mix(g, hexc('#0a2848'), smooth(.90, 1.0, r)); c = mix(c, g, m); e = mix(e, g * (.75 - .25 * smooth(.6, 1., r))[..., None], m)
    p = smooth(1.12, .88, np.hypot(dx, dy * .94) / .47); c = mix(c, hexc('#10082a'), p); e = e * (1 - p)[..., None]; sh = smooth(-.20, .0, d) * smooth(.15, .6, y); c = c * (1 - .22 * sh)[..., None]; e = e * (1 - .50 * sh)[..., None]
    for hx_, hy_, a_, b_ in ((-.20, .30, .185, .160), (.27, -.27, .085, .074), (-.34, -.10, .040, .036)): q = smooth(1.08, .80, np.hypot((dx - hx_) / a_, (dy - hy_) / b_)); c = mix(c, V(1, 1, 1), q); e = mix(e, V(1, 1, 1) * .9, q)
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#2a0d3a'), c.shape), c, inn); e = e * inn[..., None]; up = .046 + .026 * smooth(.0, .5, y) + .040 * smooth(.35, 1.0, x) * smooth(-.15, .2, y); return np.dstack([c, smooth(.012, -.012, d - up)]), e
hero_.eye_paint = rose_eye
def lid(ks, off, r, d_, k):
    q = K.dec[0]; p = catmull([(*EYES['queen'][i], 0) for i in ks], 12)[:, :2]; o = ep + (q['u'] * (p[:, :1] * 1.03) + q['v'] * (p[:, 1:] + off)) * q['z']; o = K.drop(b.arrays(), o, ed) + ed * d_ * H; w = np.sin(np.pi * np.linspace(.10, .93, 12)) ** .9
    for i in range(11): b.cap('head', o[i], o[i + 1], r * H * w[i], r * H * w[i + 1], k * H)
K.freeze()

# ================================================================ thin things: one painted sheet of light glass, another of soft light
SHEETS = []; SZ = dict(glass=2048, glow=1024); BL = ('glass', 'glow'); CAM = V(.40, .08, .90); XW, YT = 1.0, 1.100; YB = YT - 2048 / 880. * XW
RECT = dict(wing=('glass', 0, 0, 880, 2048), pool=('glass', 880, 0, 2048, 1168), tail=('glass', 880, 1168, 1136, 2048), lancet=('glass', 1136, 1168, 1328, 1680), shard=('glass', 1136, 1680, 1328, 2048), flya=('glass', 1328, 1168, 1688, 1528), flyb=('glass', 1688, 1168, 2048, 1528), flyc=('glass', 1328, 1528, 1688, 1888), lead=('glass', 1688, 1528, 1752, 1592),
            river=('glow', 0, 0, 256, 1024), down=('glow', 256, 0, 384, 384), light=('glow', 384, 0, 640, 256), spark=('glow', 640, 0, 896, 256), downb=('glow', 896, 0, 1024, 384), downc=('glow', 384, 384, 512, 768), lash=('glow', 512, 384, 576, 640))
def sheet(name, P, N, t, x, wt, mirror=False):
    """P, N: (m, n, 3); t, x: texture place 0..1 down and across; wt: [(bone, weight array)]."""
    mat, x0, y0, x1, y1 = RECT[name]; m, n = t.shape; i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); v = P.reshape(-1, 3); nn = unit3(N.reshape(-1, 3)); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (g * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]; Z = SZ[mat]; pad = 1.5 / Z
    uv = np.c_[lerp(x0 / Z + pad, x1 / Z - pad, x.ravel()), lerp(y0 / Z + pad, y1 / Z - pad, t.ravel())]; W = [(q, np.broadcast_to(w, t.shape).ravel()) for q, w in wt]; SHEETS.append((mat, v, nn, uv, f, W))
    if mirror: SHEETS.append((mat, v * V(-1, 1, 1), nn * V(-1, 1, 1), uv, f[:, ::-1], [(q[:-1] + 'L' if q[-1] == 'R' else q, w) for q, w in W]))
def hats(names, t, knots):
    """Soft hand-over from bone to bone along t."""
    k = np.asarray(knots, float); o = []
    for i, q in enumerate(names): a = np.ones_like(t) if i == 0 else smooth(k[i] - .10, k[i] + .10, t); c = np.zeros_like(t) if i == len(names) - 1 else smooth(k[i + 1] - .10, k[i + 1] + .10, t); o.append((q, a * (1 - c)))
    return o
def disc(name, c, nrm, r, wt, k=3, seg=28):
    R = align(unit(V(*nrm))); a = np.linspace(0, TAU, seg + 1); q = np.linspace(0, 1, k)[:, None]; P = c + (R[:, 0] * np.cos(a)[None, :, None] + R[:, 2] * np.sin(a)[None, :, None]) * (q * r)[..., None]; sheet(name, P, np.tile(R[:, 1], (k, seg + 1, 1)), .5 + .5 * q * np.sin(a)[None], .5 + .5 * q * np.cos(a)[None], wt)

def sprite(p, r, wt, name='spark'):
    for d in (unit(CAM), unit(np.cross(CAM, V(0, 1, 0)))): e1 = unit(np.cross(V(0, 1, 0), d)); e2 = np.cross(d, e1); t, x = np.mgrid[0:3, 0:3] / 2.; sheet(name, p + (e1 * (x[..., None] * 2 - 1) + e2 * (1 - 2 * t[..., None])) * r, np.tile(d, (3, 3, 1)), t, x, [(wt, np.ones_like(t))])
def rod(C, r, wt, seg=5):
    """A lead: thin dark violet rod that bends with the wing."""
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(WN, (n, 1)))); X = np.cross(T, O); a = np.linspace(0, TAU, seg + 1); d = O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]; sheet('lead', C[:, None] + d * np.asarray(r * np.ones(n)).reshape(-1, 1, 1), d, np.full((n, seg + 1), .5), np.full((n, seg + 1), .5), [(q, np.tile(np.broadcast_to(w, (n,))[:, None], (1, seg + 1))) for q, w in wt], True)
# ================================================================ the four wings
def wpoint(ph, r, hind):
    """A point of the wing: angle in the window (degrees, 0 = to the side, 90 = up) and distance from the heart. The wings wrap softly forward round her and ripple at the hem."""
    ph, r = np.asarray(ph, float), np.asarray(r, float); X, Y = r * np.cos(D(ph)), r * np.sin(D(ph)); dep = .05 * np.abs(X) - .26 * X ** 2 + .12 * np.clip(Y, 0, 2) ** 2 + .10 * np.clip(-Y - .4, 0, 2) ** 2 + .016 * np.sin(D(ph) * 9) * smooth(.60, 1.1, r); return CC + V(1, 0, 0) * X[..., None] + WY * Y[..., None] + WN * dep[..., None]
FO = PchipInterpolator([-3, 0, 12, 25, 38, 47, 54, 63, 74, 84], [.790, .800, .930, 1.085, 1.250, 1.340, 1.290, 1.090, .930, .800]); HO = PchipInterpolator([-87, -79, -69, -60, -48, -34, -20, -9, 0, 3], [.830, 1.020, 1.230, 1.120, 1.040, 1.030, .970, .880, .800, .790])
SC = lambda ph: 1 - .024 * np.abs(np.cos(np.pi * ph / 15.)) ** 3; OUT = lambda ph: np.where(ph >= 0, FO(np.clip(ph, -3, 84)), HO(np.clip(ph, -87, 3))) * SC(ph)
for n_, a in (('wa', 40), ('wb', -45)): K.pair(n_, 'chest', wpoint(a, .06, n_ == 'wb')); K.pair(n_ + '1', n_, wpoint(a, .55, n_ == 'wb'))
ww = lambda n_, r: [(n_ + 'R', smooth(.78, .40, r)), (n_ + '1R', 1 - smooth(.78, .40, r))]
def wing(a0, a1, hind, nph, nr=22):
    ph = np.tile(np.linspace(a0, a1, nph)[None], (nr, 1)); u = np.linspace(0, 1, nr)[:, None]; R = .045 + ((FO if not hind else HO)(ph) * SC(ph) - .045) * u; P = wpoint(ph, R, hind); N = unit3(np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))); N = N * -np.sign((N @ WN).mean()); X, Y = R * np.cos(D(ph)), R * np.sin(D(ph)); sheet('wing', P, N, (YT - Y) / (YT - YB), X / XW, ww('wb' if hind else 'wa', R), True)
# the window she throws on the ground: complete, round and glowing (a picture of light only; in the game her steps leave light)
B('perch', 'root', V(0, 0, .30)); disc('pool', V(.06, .008, .34), V(0, 1, 0), 1.12, [('perch', np.ones(1))], k=4, seg=48)
wing(-87, 0., True, 72); wing(0., 84, False, 72)
for hind, O_, angs in ((0, FO, (0, 15, 30, 45, 60, 75)), (1, HO, (-75, -60, -45, -30, -15))):  # leads stand out on both sides, strong at the root, hair-thin at the hem
    for a in angs:
        for r0_, r1_, ok in ((.05, .372, False), (.437, .735, a % 30 != 0 and abs(a) < 60), (.748, float(O_(a) * SC(a * 1.)) - .004, True)):
            if ok: u = np.linspace(0, 1, 8); r = r0_ + (r1_ - r0_) * u; rod(wpoint(a + 0 * u, r, hind) - WN * .007, lerp(.0088, .0040, smooth(.05, 1.1, r)), ww('wb' if hind else 'wa', r))
    a = np.linspace(-.3, 84, 56) if not hind else np.linspace(-87, .6, 56); r = O_(a) * SC(a); rod(wpoint(a, r, hind), .0050, ww('wb' if hind else 'wa', r)); r = np.full(40, .74); a = np.linspace(-.3, 84, 40) if not hind else np.linspace(-87, .6, 40); rod(wpoint(a, r, hind), .0062, ww('wb' if hind else 'wa', r))
u = np.linspace(0, 1, 20); r = .05 + (FO(84) - .05) * u; rod(wpoint(lerp(60, 84, smooth(0, .8, u)), r, 0), lerp(.017, .005, u), ww('wa', r), 6)
# the train: two chains of lancet panes hang from each hind wing and swing like a gown
for k, (a0, w, L, pts) in enumerate(((-69., .118, .0, [(.050, -.16, .03), (.075, -.36, .06), (.200, -.55, .02), (.420, -.62, -.10), (.640, -.52, -.22), (.700, -.38, -.26)]), (-49., .088, .0, [(.110, -.11, .02), (.240, -.24, .02), (.420, -.32, -.03), (.610, -.26, -.12), (.670, -.14, -.16)]))):
    E0, E1_ = wpoint(a0, HO(a0) * .90, 1), wpoint(a0, HO(a0) * .97, 1); C = catmull([E0, E1_] + [E1_ + V(*q) for q in pts], 34); u = np.linspace(0, 1, 34); K.pair(f'veil{k}a', 'wb1', C[2]); K.pair(f'veil{k}b', f'veil{k}a', C[17]); T = unit3(np.gradient(C, axis=0)); f_ = unit3(np.stack([-.45 * u, .55 * u, 1. - .3 * u], 1)); Nn = unit3(f_ - T * (T * f_).sum(1)[:, None]); Sd = np.cross(T, Nn); wd = PchipInterpolator([0, .12, .32, .62, .82, .94, 1], [.78, .66, .52, .46, .40, .24, .02])(u) * w; X_ = np.tile(np.linspace(-1, 1, 5)[None], (34, 1)); U_ = np.tile(u[:, None], (1, 5)); P = C[:, None] + Sd[:, None] * (wd[:, None] * X_)[..., None] + Nn[:, None] * (.18 * wd[:, None] * X_ ** 2)[..., None]; sheet('tail', P, np.tile(Nn[:, None], (1, 5, 1)), U_, X_ * .5 + .5, [(f'veil{k}aR', smooth(.65, .35, U_)), (f'veil{k}bR', 1 - smooth(.65, .35, U_))], True)
# ================================================================ crown: three panes float in an arch above her, feelers with a bud of light, a drop of light at the end of the abdomen
B('crown0', 'head', h(0, .24, -.02))
for a, L, r in ((0, .235, .385), (25, .175, .372), (-25, .175, .372)): d = V(np.sin(D(a)), np.cos(D(a)), -.10); p = h(0, .015, -.02) + unit(d) * r * H; s_ = unit(np.cross(unit(d), V(0, 0, 1))); t, x = np.mgrid[0:7, 0:3] / V(6, 2)[:, None, None]; n_ = unit(np.cross(s_, unit(d))); n_ = n_ * np.sign(n_[2]); sheet('lancet', p + unit(d) * (L * H * (1 - t))[..., None] + s_ * (.215 * L * H * (x * 2 - 1))[..., None] + n_ * (.02 * (x * 2 - 1) ** 2 * -1)[..., None], np.tile(n_, (7, 3, 1)), t, x, [('crown0', np.ones_like(t))])
AN = catmull([h(.080, .140, .070), h(.190, .300, .150), h(.380, .480, .190), h(.620, .590, .110), h(.850, .600, -.040), h(.980, .510, -.160)], 36); K.pair('ana', 'head', AN[0]); K.pair('anb', 'ana', AN[14]); u = np.linspace(0, 1, 36)
tube = None
def rope(C, r, t, pal, bone, fw, seg=7):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(fw, (n, 1)))); X = np.cross(T, O); a = np.arange(seg) / seg * TAU; v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * np.asarray(r).reshape(-1, 1, 1)).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; p, q, s, w = i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg; f = np.concatenate([np.c_[p, q, s], np.c_[q, w, s]]); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.asarray(t), seg) + 2 * K.T(pal), np.zeros(n * seg)]), 8, bone, bone[-1] == 'R'))
rr = np.interp(u, [0, .1, 1], [.0125, .0088, .0052]); rope(AN[:16], rr[:16], u[:16], 'feel', 'anaR', V(1, 0, 0)); rope(AN[14:], rr[14:], u[14:], 'feel', 'anbR', V(1, 0, 0)); Ta = unit(AN[-1] - AN[-2]); K.hard2([AN[-1] - Ta * .02, AN[-1] + Ta * .020, AN[-1] + Ta * .055, AN[-1] + Ta * .100], [.0055, .0190, .0215, .0020], 'club', 'anbR', n=14, seg=10)
TA = unit(AB[-1] - AB[-4]); K.hard2([AB[-1] - TA * .02, AB[-1] + TA * .030, AB[-1] + TA * .075, AB[-1] + TA * .150], [.0080, .0230, .0250, .0012], 'club', 'tail3', mirror=False, n=16, seg=10)
# ================================================================ the source: the light on her brow
HP, HN = K.hit(h(0, .088, 0), V(0, .12, 1.), .4); K.hard2([HP - HN * .012 + V(0, .046, 0) * H, HP + V(0, .020, 0) * H + HN * .009, HP - V(0, .006, 0) * H + HN * .011, HP - HN * .006 - V(0, .046, 0) * H], [.0020, .0190, .0195, .0016], 'heartl', 'head', mirror=False, n=18, seg=6); sprite(HP + HN * .026, .240, 'head', 'light')
TG = np.linspace(0, 1, 44); TT_ = D(90) - TG * D(690); tr = (.0225 - .0175 * TG) * H; TNn = unit(V(np.sin(D(30)), .10, np.cos(D(30)))); TE1 = unit(np.cross(V(0, 1, 0), TNn)); TE2 = np.cross(TNn, TE1); TC0 = h(0, -.108, .150)      # the tongue of a butterfly, a little golden spring
TP = TC0 + TE1 * (tr * np.cos(TT_))[:, None] + TE2 * (tr * np.sin(TT_))[:, None]; TP = np.vstack([h(0, -.074, .118), h(0, -.078, .136), TP]); TP = catmull(TP, 90); rope(TP, np.linspace(.0050, .0026, 90), np.linspace(.0, .55, 90), 'curl', 'jaw', TNn, 7)
# the ruff: cream and apricot down round the throat
def down(q, T, L, w, bone, lift_, mirror, m=13, n=5, name='down'):
    x, C, G = q, [], []; g = grads(K.base, q[None])[0]
    for i in range(m): u = i / (m - 1); C.append(x + g * (.007 + lift_ * L * u ** 1.7)); G.append(g); x = x + unit(T - g * (T @ g)) * L / (m - 1); g = grads(K.base, x[None])[0]; x = x - g * field(K.base, x[None])[0]
    C, G = np.array(C), np.array(G); u = np.linspace(0, 1, m); sd = unit3(np.cross(np.gradient(C, axis=0), G)); wd = PchipInterpolator([0, .2, .5, .8, 1], [.55, .92, 1., .66, .10])(u) * w; X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1)); P = C[:, None] + sd[:, None] * (wd[:, None] * X_)[..., None] - G[:, None] * (.25 * wd[:, None] * X_ ** 2 * (1 - u[:, None]))[..., None]; sheet(name, P, unit3(G[:, None] + sd[:, None] * (.35 * X_)[..., None]), np.tile(u[:, None], (1, n)), X_ * .5 + .5, [(bone, np.ones_like(X_))], mirror)

def tuft(q, d0, d1, L, w, bone, name, mirror, m=11, n=5):
    u = np.linspace(0, 1, m)[:, None]; C = q + L * (unit(d0) * u + (unit(d1) - unit(d0)) * u ** 2 * .5) * H; T = unit3(np.gradient(C, axis=0)); Nn = np.tile(V(.10, .15, 1.), (m, 1)); Nn = unit3(Nn - T * (T * Nn).sum(1)[:, None]); sd = np.cross(T, Nn); wd = PchipInterpolator([0, .25, .6, .85, 1], [.60, .95, 1., .72, .20])(u[:, 0]) * w * H; X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1))
    P = C[:, None] + sd[:, None] * (wd[:, None] * X_)[..., None] - Nn[:, None] * (.30 * wd[:, None] * X_ ** 2)[..., None]; sheet(name, P, unit3(Nn[:, None] + sd[:, None] * (.4 * X_)[..., None]), np.tile(u, (1, n)), X_ * .5 + .5, [(bone, np.ones_like(X_))], mirror)
for k, (z0, L0, w, nm, n_, fz) in enumerate(((-.085, .260, .050, 'downb', 15, -.25), (-.030, .205, .044, 'downb', 15, .0), (.030, .150, .038, 'downc', 14, .25))):  # her mane of down: three rings round the face, longest at the crown
    for i in range(n_):
        a = (i + (.5 if k % 2 else 0.)) / (n_ - 1) * 180
        if a > 181: continue
        z = z0 - .075 * np.exp(-((a - 84) / 34) ** 2) * (k == 2); R_ = V(np.sin(D(a)), np.cos(D(a)), 0); q, n0 = K.hit(h(0, -.005, z), R_, .4); L = L0 * (.70 + .40 * np.cos(D(a) / 2) ** 2) * (1 + .10 * np.sin(i * 2.7 + k)); tuft(q - n0 * .012, R_ + V(.10 * np.sin(i * 1.9 + k), 0, fz), R_ * .8 + V(0, -.15, -.95), L, w, 'head', nm, 2 < a < 178)
for e_l, As, L, li, nm in ((74, (0, 34, 68, 102), .120, .30, 'downc'), (60, (12, 32, 54, 78), .110, .24, 'downc'), (47, (10, 27, 46, 66, 86), .092, .18, 'down'), (31, (9, 19), .070, .14, 'down'), (-34, (34, 50, 68, 86), .085, .22, 'down'), (-48, (24, 46, 70), .080, .28, 'downc')):  # fine silk over brow and cheeks, away from the eyes
    for a in As: d = V(np.sin(D(a)) * np.cos(D(e_l)), np.sin(D(e_l)), np.cos(D(a)) * np.cos(D(e_l))); q, n0 = K.hit(h(0, -.005, 0), d, .4); down(q, V(.75 * np.sin(D(a)), np.sign(e_l), -.45), L * H, .020 * H, 'head', li, a > 1, m=8, n=3, name=nm)
KU, KV, KZ = K.dec[0]['u'], K.dec[0]['v'], K.dec[0]['z']
for x_, y_, L in ((-.30, .74, .046), (.02, .82, .060), (.34, .82, .074), (.66, .76, .086), (.94, .66, .094)): d = unit(KU * (.25 + .95 * x_) + KV * .95 + ed * .35); tuft(ep + (KU * x_ + KV * y_) * KZ - ed * .002, d, unit(d + KU * .55 + V(0, -.05, -.45)), L, .0085, 'head', 'lash', True, m=8, n=3)      # feathered lashes
NAX = [V(0, 1.735, .100), NB, V(0, 1.900, .185)]
for row, (k, L, w, n_, lift_) in enumerate(((.0, .165, .048, 10, .32), (.36, .160, .046, 10, .42), (.70, .140, .042, 10, .52), (1.02, .110, .034, 9, .60))):
    c = lerp(NAX[0], NAX[1], k); T = unit(NAX[1] - NAX[0])
    for i in range(n_): a = np.pi * (i + (.5 if row % 2 else 0.)) / (n_ - (0 if row % 2 else 1)) * .98; u_ = V(0, -T[2], T[1]) * np.cos(a) + V(1, 0, 0) * np.sin(a); q, n0 = K.hit(c, u_, .4); fr = .5 + .5 * np.cos(a); down(q, -T + V(.12 * np.sin(i * 2.3 + row), 0, 0), L * (.78 + .30 * fr), w * (.85 + .2 * fr), 'neck' if k > .5 else 'chest', lift_, bool(np.sin(a) > .06))
# ================================================================ her power: loose panes come free from the hem, grow wings and stream round her, a river of light butterflies
RV = catmull([V(.80, 1.12, -.02), V(1.10, .86, .26), V(1.02, .62, .74), V(.46, .48, 1.10), V(-.28, .56, 1.12), V(-.92, .84, .80), V(-1.26, 1.32, .38), V(-1.30, 1.86, .06), V(-1.06, 2.34, -.10)], 120); RT = unit3(np.gradient(RV, axis=0)); B('veil3a', 'chest', RV[60]); u = np.linspace(0, 1, 120)
OR = RV - V(0, 0, .05); OR[:, 1] = 0; N0 = unit3(unit3(OR) * .5 + CAM * .6 + V(0, .35, 0)); N0 = unit3(N0 - RT * (RT * N0).sum(1)[:, None]); S0 = np.cross(RT, N0)
for off, w0, ph in ((0., .115, 0.), (.075, .030, 2.), (-.085, .026, 4.)): fz = .5 * np.sin(u * 9 + ph); Sd = S0 * np.cos(fz)[:, None] + N0 * np.sin(fz)[:, None]; C = RV + S0 * (off * np.sin(np.pi * u) + .02 * np.sin(u * 11 + ph))[:, None]; wd = w0 * PchipInterpolator([0, .15, .5, .85, 1], [.25, .7, 1., .7, .15])(u); X_ = np.tile(np.linspace(-1, 1, 5)[None], (120, 1)); U_ = np.tile(u[:, None], (1, 5)); sheet('river', C[:, None] + Sd[:, None] * (wd[:, None] * X_)[..., None], np.tile(np.cross(RT, Sd)[:, None], (1, 5, 1)) * -1, U_, X_ * .5 + .5, [('veil3a', np.ones_like(U_))])
def fly(p, f, up, s, fold, name, bone):
    f = unit(f); up = unit(up - f * (up @ f)); sd = np.cross(up, f)
    for sg in (1, -1): o = sd * sg * np.cos(fold) + up * np.sin(fold); t, x = np.mgrid[0:4, 0:4] / 3.; P = p + o * (x * s)[..., None] + f * ((.46 - t) * s * 1.02)[..., None] + up * (.05 * s * np.sin(x * 2.6))[..., None]; n_ = np.cross(f, o) * sg; sheet(name, P, np.tile(n_, (4, 4, 1)), t, x, [(bone, np.ones_like(t))])
RG = np.random.default_rng(21); NF = 21
for i in range(NF):
    q = .02 + .96 * (i / (NF - 1)) ** .92; j = int(q * 119); sz = PchipInterpolator([0, .12, .35, .62, .85, 1], [.100, .130, .215, .250, .205, .135])(q) * RG.uniform(.80, 1.12); p = RV[j] + S0[j] * (.105 * (-1) ** i + RG.uniform(-.04, .04)) + N0[j] * RG.uniform(-.06, .06); B(f'orb{i}', 'chest', p)
    if i < 3: f = unit(RT[j] + RG.normal(0, .3, 3)); o = unit(np.cross(f, unit(CAM + RG.normal(0, .3, 3)))); t, x = np.mgrid[0:3, 0:3] / 2.; sheet('shard', p + f * ((.5 - t) * sz * 1.5)[..., None] + o * ((x - .5) * sz * .8)[..., None], np.tile(np.cross(o, f), (3, 3, 1)), t, x, [(f'orb{i}', np.ones_like(t))])
    else: fly(p, RT[j] + V(0, .25, 0) + RG.normal(0, .22, 3), unit(V(0, 1, 0) * .5 + CAM * .55 + unit(OR[j]) * .3 + RG.normal(0, .22, 3)), sz, D(RG.uniform(12, 52)), ('flya', 'flyb', 'flyc')[(i * 2 + i // 3) % 3], f'orb{i}')
def grid(P, N, t, x, pal, bone, th=.0035, mirror=False):
    """Closed two-sided sheet from a grid of points [along, across]."""
    m, n = t.shape; P = P * 1.; P[..., 1] = np.maximum(P[..., 1], .024); o = N * (th * (1.08 - np.abs(x)))[..., None]; v = np.concatenate([(P + o).reshape(-1, 3), (P - o).reshape(-1, 3)]); i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); k = len(f) // 4; c = np.cross(v[f[k, 1]] - v[f[k, 0]], v[f[k, 2]] - v[f[k, 0]]); f = f if c @ N[i[k], j[k]] > 0 else f[:, ::-1]; f = np.concatenate([f, f[:, ::-1] + m * n])
    K.parts.append(((v, f, np.c_[np.tile(t.ravel(), 2) + 2 * K.T(pal), np.tile(np.abs(x).ravel(), 2)]), 8, bone, mirror))
PW = dict(fur=([0, .18, .42, .70, .88, 1], [.55, .95, 1., .60, .26, .02]), leaf=([0, .15, .45, .70, .88, .96, 1], [.30, .56, .95, .94, .56, .26, 0]), veil=([0, .14, .42, .70, .87, .955, 1], [.26, .50, .86, 1., .80, .46, .0]), long=([0, .12, .40, .68, .88, .96, 1], [.34, .56, .92, 1., .58, .24, .0]), round=([0, .20, .55, .80, .92, .98, 1], [.30, .62, 1., .95, .70, .36, .06]))
def petal(C, n, w, pal, bone, shape='long', cup=.28, twist=0., wave=0., ph=0., m=14, q=7, mirror=False, th=.003):
    """Curved petal along the points C (or a ready line with m points), facing n (one normal or one per point). wave: silk ripples toward the tip."""
    C = catmull([V(*p) for p in C], m) if len(C) != m else np.asarray(C); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, m); n = np.asarray(n, float); n = np.tile(n, (m, 1)) if n.ndim == 1 else n; nn = unit3(n - T * (T * n).sum(1)[:, None]); sd = np.cross(T, nn); a = (twist * t)[:, None]; nn, sd = nn * np.cos(a) + sd * np.sin(a), sd * np.cos(a) - nn * np.sin(a)
    W = PchipInterpolator(*PW[shape])(t) * w; X = np.linspace(-1, 1, q); rp = wave * w * (smooth(.15, 1., t) * smooth(1.02, .85, t))[:, None] * np.sin(ph + 9 * t[:, None] + 1.3 * X[None]) * np.abs(X)[None] ** 1.5
    P = C[:, None] + sd[:, None] * (W[:, None] * X[None])[..., None] + nn[:, None] * ((cup * W)[:, None] * (X ** 2 - .35)[None] - .07 * W[:, None] * np.exp(-(X / .16) ** 2)[None] + rp)[..., None]; N = nn[:, None] - sd[:, None] * (2 * cup * X)[None, :, None]; grid(P, unit3(N), np.tile(t[:, None], (1, q)), np.tile(X, (m, 1)), pal, bone, th, mirror)

# where the window falls on the grass, flowers of glass open in the colour of their pane
for i, (a, r, s_, pal) in enumerate(((18, .92, 1., 'fa'), (52, 1.02, .72, 'fb'), (84, .95, .9, 'fc'), (128, 1.0, .7, 'fa'), (165, .96, .8, 'fb'), (212, 1.0, .75, 'fc'), (250, .98, .85, 'fa'), (296, 1.0, .95, 'fb'), (322, .92, .66, 'fc'), (345, 1.04, .78, 'fa'))):
    p = V(.06 + np.sin(D(a)) * r, 0, .34 + np.cos(D(a)) * r); o = unit(p - V(.06, 0, .34)); hh = .105 * s_ * (1 + .3 * np.sin(i * 2.1)); q = p + V(0, hh, 0) + o * .015; rope(catmull([p + V(0, .004, 0), lerp(p, q, .5) - o * .012, q], 6), np.linspace(.0050, .0036, 6), np.linspace(0, 1, 6), 'stem', 'perch', V(1, 0, 0), 5); up = unit(V(0, 1, 0) + o * .25 + CAM * .25); R = align(up)
    for j in range(6): a_ = j / 6 * TAU + i; d = R[:, 0] * np.cos(a_) + R[:, 2] * np.sin(a_); L_ = .072 * s_; petal([q - up * L_ * .1, q + d * L_ * .42 + up * L_ * .42, q + d * L_ * 1.0 + up * L_ * .62], up - d * .7, L_ * .30, pal, 'perch', 'leaf', cup=.40, m=9, q=5, th=.0014)
    K.hard2([q, q + up * .012 * s_, q + up * .024 * s_], [.006 * s_, .011 * s_, .002], 'heartl', 'perch', mirror=False, n=8, seg=8)

# ================================================================ painting: the rose window, drawn in circles around the heart
def put(M, name, c, a, e): mat, x0, y0, x1, y1 = RECT[name]; M[mat][0][y0:y1, x0:x1, :3] = c; M[mat][0][y0:y1, x0:x1, 3] = a; M[mat][1][y0:y1, x0:x1] = e
def axes(name): _, x0, y0, x1, y1 = RECT[name]; t, x = np.mgrid[0:y1 - y0, 0:x1 - x0]; return (t + .5) / (y1 - y0), (x + .5) / (x1 - x0) * 2 - 1
def nz(t, x, ft, fx, seed=0., o=4): return noise3(np.c_[(x * fx).ravel(), (t * ft).ravel(), np.full(t.size, seed * 7.31)], 1., o).reshape(t.shape)
R3 = lambda cs, t: ramp(cs, np.clip(t, 0, 1).ravel()).reshape(*t.shape, 3)
LEAD = '#371453'
def window(X, Y, out):
    """The whole design in metres round the heart. out: distance of the hem from the heart in every direction. Returns colour, light, opacity, and how much is glass."""
    r = np.hypot(X, Y); ph = np.degrees(np.arctan2(Y, X)); up = Y >= 0; sh = r.shape; c = np.broadcast_to(hexc(LEAD), (*sh, 3)).copy(); e = np.zeros((*sh, 3)); al = np.ones(sh); gl = np.zeros(sh); n1, n2 = nz(Y * .5 + .5, X, 7, 7, 3), nz(Y * .5 + .5, X, 30, 30, 5, 3); L = .0062
    def cell(step, off=0.): z = (ph - off) / step; k = np.floor(z); u = z - k - .5; return u, k, r * D(step) * (.5 - np.abs(u))
    def pane(dist, col, k, light=1., size=.05):
        """Light glass: saturated along the lead, a clear lit heart, one slanting sheen, every pane a little different."""
        nonlocal c, e, al, gl
        g = smooth(0., .0035, dist); hh = np.modf(np.abs(np.sin(k * 12.9898 + 4.1) * 43758.5453))[0]; core = smooth(0, size, dist); sheen = smooth(.80, .98, np.sin((X * .8 + Y) * 30 + hh * 9)) * core; col = col * (.72 + .30 * hh + .30 * core + .20 * (n1 - .5) + .14 * (n2 - .5))[..., None]; hot = mix(col, hexc('#fff6e6'), np.clip((.20 * core ** 1.6 + .20 * sheen) * light, 0, 1)); c = mix(c, hot, g); e = mix(e, hot * (.40 + .34 * core * light)[..., None], g); al = al * (1 - g) + g * (.94 - .16 * core); gl = np.maximum(gl, g)
    P = lambda cs, z: R3(cs, z)
    u, k, s = cell(30.); z = (r - .070) / .275; w = r * D(30.) * .5; half = np.clip(np.sin(np.pi * np.clip(z, 0, 1) ** .80), 0, 1) ** .60; pane(np.where((z > 0) & (z < 1), np.minimum(w * half - np.abs(u) * 2 * w, .16 * np.minimum(z, 1 - z)) - L * .6, -1), P(['#fff0c0', '#ffc27e', '#ff8f7a', '#f0529a'], z), k)      # heart petals
    u2 = u - np.sign(u) * .5; ze = (r - .205) / .150; pane(np.where((ze > 0) & (ze < 1), np.minimum(w * np.clip(1 - half, 0, 1) * .92 - np.abs(u2) * w * 2, .09 * (1 - ze)) - L * .55, -1), P(['#a6fff0', '#2cd0c4', '#1a93b8'], ze), k + 40, .9, .03)      # turquoise darts
    u3, k3, s3 = cell(15.); d = np.hypot(r - .405, u3 * r * D(15.)); pane(.0235 - d, np.where(((k3 % 2) == 0)[..., None], hexc('#ffd37a'), hexc('#ff8fb8')), k3 + 80, 1., .02); q = np.hypot(r - .405, (u3 - np.sign(u3) * .5) * r * D(15.)); pane(np.where(np.abs(r - .405) < .030, np.minimum(q - .012, np.minimum(d - .030, .030 - np.abs(r - .405))), -1), np.broadcast_to(hexc('#6a3ac0'), (*sh, 3)), k3 + 120, .5, .02)      # string of beads
    ua, ka, sa = cell(30., 15.); top = .715 - .10 * (np.abs(ua) * 2) ** 1.7; dA = np.minimum(np.minimum(sa - L, r - .450), top - r); al2 = np.clip(1 - ((r - .575) / .125) ** 2, 0, 1) ** .7 * .40 * r * D(30.); dI = al2 - np.abs(ua) * r * D(30.); odd = (ka % 2 == 0)[..., None]; zz = (r - .45) / .27
    upa = ka >= 0; A_ = np.where(upa[..., None], np.where(odd, P(['#ff9ab4', '#e23f9c', '#a81f94'], zz), P(['#c58af0', '#8a4ad6', '#5a2aae'], zz)), np.where(odd, P(['#8ff0e0', '#2cc4bd', '#1a86a8'], zz), P(['#9ab0ff', '#5a6ae0', '#4a35b0'], zz))); I_ = np.where(upa[..., None], np.where(odd, P(['#ffe6b8', '#ffb27e', '#ff7f8e'], zz), P(['#ffd6ea', '#f58ad0', '#d8329b'], zz)), np.where(odd, P(['#fff3c4', '#ffd07a', '#ff9e7a'], zz), P(['#d8fff4', '#6fe8d8', '#2cb4c4'], zz)))
    pane(np.where(dI < 0, np.minimum(dA, -dI) - L * .5, -1), A_, ka + 160, .8, .035); pane(np.minimum(dI, dA) - L * .5, I_, ka + 200, 1., .05); us = ua - np.sign(ua) * .5; pane(np.where((r > top) & (r < .728), np.minimum(r - top - L * .6, .728 - r), -1), np.broadcast_to(hexc('#35d6c8'), (*sh, 3)), ka + 240, .9, .02)      # arches with a flame in each, sea-green between them
    ug, kg, sg = cell(15.); zo = (r - .752) / np.maximum(out - .752, .02); arch = out - .062 - .035 * (np.abs(ug) * 2) ** 2; mid = .752 + (out - .752) * .46; dG = np.minimum(sg - L * .8, r - .752 - L * .3); od = (kg % 2 == 0)[..., None]
    G1 = np.where(up[..., None], np.where(od, P(['#ffb08a', '#f4569a', '#c21f92'], zo * 2), P(['#ff86b4', '#d8329b', '#8f2aa4'], zo * 2)), np.where(od, P(['#6fe8d8', '#2cb4c4', '#2a7ac0'], zo * 2), P(['#8fd0ff', '#4a86dc', '#4a4ac4'], zo * 2))); G2 = np.where(up[..., None], np.where(od, P(['#b03aa8', '#7a35b8', '#5a2aa0'], zo * 2 - 1), P(['#e0569e', '#a83ab0', '#6a30ae'], zo * 2 - 1)), np.where(od, P(['#3a6ad0', '#6a3ac0', '#a83ab0'], zo * 2 - 1), P(['#5a4ad0', '#8a3ab8', '#d8329b'], zo * 2 - 1)))
    bow = mid + .030 * (np.abs(ug) * 2) ** 2; pane(np.minimum(dG, bow - r - L * .4), G1, kg + 280, .9, .05); pane(np.minimum(np.minimum(dG, r - bow - L * .4), arch - r - L * .4), G2, kg + 340, .8, .05); dh = np.hypot(r - (out - .034), ug * r * D(15.)); pane(np.where(r > .80, .0205 - dh, -1), np.where(od, hexc('#ffe0a0'), np.where(up[..., None], hexc('#ff9ec4'), hexc('#a6fff0'))), kg + 400, 1., .02)
    hb = np.minimum(np.minimum(r - arch - L * .8, out - r - .004), np.where(r > .80, dh - .026, -1)); pane(np.minimum(hb, sg - L * .5), np.where(up[..., None], hexc('#7a2aa6'), hexc('#4a34b8')) * np.ones((*sh, 1)), kg + 460, .55, .02)
    q = smooth(.66, .36, np.hypot(X, (Y - .14) / 1.30)); calm = R3(['#fff2d8', '#ffd9c8', '#f7b6da', '#c99af0'], np.clip((r - .05) / .60, 0, 1)); w_ = (q * (.62 * gl + .55 * (1 - gl)))[..., None]; c = mix(c, calm * (1 - .28 * (1 - gl))[..., None], w_); e = mix(e, calm * .62, w_ * gl[..., None])
    return c, e, al, gl
def paint():
    M = {m: (np.zeros((z, z, 4)), np.zeros((z, z, 3))) for m, z in SZ.items()}
    t, x = axes('wing'); X, Y = (x * .5 + .5) * XW, YT - t * (YT - YB); ph = np.degrees(np.arctan2(Y, X)); c, e, al, gl = window(X, Y, OUT(ph)); put(M, 'wing', c, al, e)
    put(M, 'lead', hexc(LEAD) * np.ones((64, 64, 1)), 1., np.zeros((64, 64, 3)) + hexc('#4a1a6e') * .10)
    # the window on the ground: only its light, soft as it is after a long way
    t, x = axes('pool'); X, Y = x, 1 - 2 * t; r = np.hypot(X, Y); c, e, al, gl = window(X * 1.0, Y * 1.0, np.full(r.shape, .985)); I = np.dstack([c * gl[..., None], gl]); bl = lambda a, s_: gaussian_filter(a.astype(np.float32), (s_, s_, 0)); I = .75 * bl(I, 5) + .35 * bl(I, 16); g = np.clip(I[..., 3], .02, 9); c = np.clip(I[..., :3] / g[..., None], 0, 1); c = c * 1.10 / np.maximum(1, (c * 1.1).max(-1, keepdims=True)); fall = smooth(1.0, .86, r) * (1 - .25 * smooth(.2, 1., r)); put(M, 'pool', c, np.clip(g * .86, 0, .92) * fall, c * .95)
    # panes with a lead frame: tail, crown, loose pieces
    def framed(name, half, cs, bars=(), lw=.10, k=0.):
        t, x = axes(name); m_, x0, y0, x1, y1 = RECT[name]; hw = half(t); d = hw - np.abs(x); dt = np.minimum(t, 1 - t) * (y1 - y0) / (x1 - x0) * 2; d = np.minimum(d, dt)
        for b_ in bars: d = np.minimum(d, np.abs(t - b_ + .012 * (1 - np.abs(x) ** 2)) * (y1 - y0) / (x1 - x0) * 2 + lw * .45)
        g = smooth(lw * .8, lw * 1.25, d); core = smooth(lw, lw + .5, d); col = R3(cs, t) * (.80 + .35 * core + .2 * (nz(t, x, 9, 3, k) - .5))[..., None]; col = mix(col, hexc('#fff6e6'), .42 * core ** 1.5); c = mix(np.broadcast_to(hexc(LEAD), col.shape), col, g); put(M, name, c, smooth(0., .05, d) * (1 - g * (.10 + .26 * core)), col * (g * (.50 + .4 * core))[..., None])
    t, x = axes('tail'); ax = np.abs(x); d = np.minimum(1 - ax, ax * 1.0 + .0); vein = np.abs(((t * 9 - ax * 1.4) % 1) - .5) * 2; g = smooth(.10, .20, 1 - ax) * smooth(.045, .085, ax) * (1 - .55 * smooth(.90, .99, vein) * smooth(1., .7, t)); g = np.where(t > .93, np.maximum(g, smooth(.10, .3, 1 - ax)), g); sl = nz(t, x, 5, 3, 13); col = R3(['#5a4ad0', '#4a86dc', '#2cc4bd', '#8ff0e0', '#c9a6ff', '#f58ad0', '#ffb8a0', '#fff0c8'], t) * (.86 + .3 * sl)[..., None]; col = mix(col, hexc('#fff6e6'), .30 * smooth(.1, .6, np.minimum(1 - ax, ax)) + .3 * smooth(.62, .8, sl)); fade = smooth(1., .72, t); put(M, 'tail', mix(np.broadcast_to(mix(hexc(LEAD), hexc('#f58ad0'), .0), col.shape), col, np.maximum(g, smooth(.55, .95, t))), fade * (1 - g * .22), col * (np.maximum(g, smooth(.55, .95, t)) * .72)[..., None])
    framed('lancet', lambda t: np.clip(np.interp(t, [0, .10, .30, .60, .86, 1], [.0, .36, .80, .94, .70, .10]), 0, 1), ['#fff3c4', '#ffc27e', '#ff7f9e', '#d8329b', '#8a3ac0'], (.62,), .13, 5)
    framed('shard', lambda t: np.interp(t, [0, .25, .7, 1], [.30, .94, .80, .12]), ['#ffd6ea', '#f58ad0', '#a83ab0'], (), .10, 7)
    for name, cs in (('flya', ['#fff0d0', '#ffb08a', '#f4569a', '#c21f92', '#7a35b8']), ('flyb', ['#f0fff4', '#8ff0e0', '#2cc4bd', '#2a86c8', '#5a4ad0']), ('flyc', ['#fffbe0', '#ffe0a0', '#ffb27e', '#ff7f8e', '#d8329b'])):
        t, x = axes(name); X, Y = x * .5 + .5, (t - .46) * 1.02; r = np.hypot(X, Y); a = np.degrees(np.arctan2(Y, X)); R_ = PchipInterpolator([-91, -72, -50, -32, -12, 6, 20, 42, 62, 80, 91], [.10, .42, .70, .93, .80, .58, .66, .76, .66, .40, .12])(np.clip(a, -91, 91)); d = R_ - r; z = (a + 90) / 22.; ve = np.abs(z - np.round(z)) * 22 * np.pi / 180 * r; d2 = np.minimum(d, np.minimum(np.where(r > .10, ve, 1.) + .022, np.abs(r - .52 * R_) + .022)); g = smooth(.028, .046, d2); core = smooth(.03, .16, d2); col = R3(cs, r / .95) * (.85 + .3 * core)[..., None]; col = mix(col, hexc('#fff6e6'), .40 * core); c = mix(np.broadcast_to(hexc(LEAD), col.shape), col, g); bd = np.exp(-(X / .035) ** 2) * (np.abs(Y) < .20); put(M, name, mix(c, hexc(LEAD), bd), np.maximum(smooth(0, .016, d), bd) * (1 - .22 * g * core), col * (g * (.78 + .35 * core) * (1 - bd))[..., None])
    # soft light
    t, x = axes('river'); ax = np.abs(x); sl = nz(t, x, 3., 6., 31, 4); c = R3(['#8ff0e0', '#9ab0ff', '#e59ad6', '#ff9ec4', '#ffc8a0', '#fff0c8'], t); al = smooth(1., .1, ax) * (.44 + .62 * smooth(.42, .70, sl)) * smooth(0, .08, t) * smooth(1., .82, t); put(M, 'river', mix(c, hexc('#fffaf0'), smooth(.6, .8, sl) * .6), np.clip(al, 0, 1) * .85, c * .85)
    t, x = axes('down'); ax = np.abs(x); sl = nz(t, x, 2.2, 6.5, 41, 3); c = R3(['#ffd9c0', '#ffe8d6', '#fff3e6', '#fff8f0'], t) * (.92 + .14 * sl)[..., None]; al = smooth(1., .35, ax) * smooth(.0, .25, t) * smooth(1., .70, t) * (.80 + .6 * (sl - .5) * smooth(.3, .8, t) * 2); put(M, 'down', c, np.clip(al, 0, 1), c * .12)
    c2 = R3(['#ffe2e2', '#ffc4dc', '#f79ad2', '#cf86e4', '#a47cf0'], t) * (.92 + .16 * sl)[..., None]; put(M, 'downb', c2, np.clip(al, 0, 1), c2 * (.12 + .16 * t)[..., None])
    c3 = R3(['#fff0ea', '#ffe6e6', '#ffd0dc', '#ffb4d4'], t) * (.94 + .12 * sl)[..., None]; put(M, 'downc', c3, np.clip(al, 0, 1), c3 * .16)
    t, x = axes('lash'); put(M, 'lash', R3(['#3a1458', '#6a2a92', '#c45ac0', '#ff9ecb'], t), np.clip(smooth(1., .5, np.abs(x)) * smooth(1., .85, t), 0, 1), R3(['#3a1458', '#6a2a92', '#c45ac0', '#ff9ecb'], t) * .15)
    t, x = axes('light'); r = np.hypot(x, 2 * t - 1); g = .55 * np.exp(-(r / .16) ** 2) + .36 * np.exp(-(r / .40) ** 2); c = R3(['#fffdf0', '#ffe6b0', '#ffb89a', '#f58ac0'], r * 1.4); put(M, 'light', c, np.clip(g, 0, 1) * smooth(1., .75, r), c)
    U8 = lambda a: (srgb(np.clip(a, 0, 1)) * 255 + .5).astype(np.uint8); return {m: (Image.fromarray(np.dstack([U8(q[0][..., :3]), (np.clip(q[0][..., 3], 0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), Image.fromarray(U8(q[1]))) for m, q in M.items()}
def extra(bn, bi, one, S=512):
    im = paint(); out = []
    for mat in ('glass', 'glow'):
        z = [q for q in SHEETS if q[0] == mat]; z = z if mat != 'veil' else z; o, f = 0, []; W = []
        for _, v, nn, uv, g, wt in z:
            f.append(g + o); o += len(v); w = np.zeros((len(v), len(bn)), np.float32)
            for q, k in wt: w[:, bi[q]] += k
            W.append(w / np.maximum(w.sum(1, keepdims=True), 1e-6))
        out.append(dict(name=mat, v=np.vstack([q[1] for q in z]), n=np.vstack([q[2] for q in z]), uv=np.vstack([q[3] for q in z]), f=np.vstack(f), w=np.vstack(W), color=im[mat][0], emit=im[mat][1], rough=.22 if mat == 'glass' else .6, double=True, blend=mat in BL))
    return out
K.extra = [extra]; _wg = kit_.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; ex = extra(bn, bi, None); print('sheets', sum(len(q['f']) for q in ex), 'tris'); _wg(path, bones, parts + ex, quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in BL: m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit_.write_glb = write_glb

# ================================================================ the coat: violet velvet, a pale heart for a face
al_ = cKDTree(AB); TB = unit3(np.gradient(AB, axis=0)); BL_ = np.linalg.norm(np.diff(AB, axis=0), axis=1).sum(); FW = np.cross(np.gradient(AB, axis=0), V(1, 0, 0)); FW = unit3(FW * np.sign(FW[:, 2:3])); GLT, GLB = 1.455, .80
def m_glassdrop(A, N, q, P):
    """The whole abdomen below the waist: here you look into living glass."""
    m, u, ld = belly(A, P); c = ramp(['#ff4fae', '#d05cf0', '#7a6cf4', '#3fc8e0', '#66ecc8', '#ffe08a'], np.clip((np.floor(u * 8.) + .5) / 8. * .75 + .25 * u, 0, 1)); return m * ld, c * (.80 + .35 * np.sin(np.pi * ((u * 8.) % 1)))[:, None], .40
def belly(A, P):
    d, j = al_.query(A, workers=-1); u = j / (len(AB) - 1.); an = np.arctan2(A[:, 0], np.maximum(-1, (A - AB[j]) @ V(0, 0, 1))); m = smooth(.142, .128, d) * smooth(GLT + .010, GLT - .010, A[:, 1] + .010 * np.cos(an * 8)) * (np.linalg.norm(P - AB[j], axis=1) < AR[j] + .014)
    dv = (A - AB[j]); u = np.clip(u + (dv * TB[j]).sum(1) / BL_, 0, 1); rw = u * 8. + .16 * np.cos(an * 6); w_ = np.minimum(rw % 1, 1 - rw % 1) / 8. * BL_; sh = np.abs(((an / TAU * 6 + .5) % 1) - .5) * TAU / 6 * np.maximum(AR[j], .010); return m, np.clip(rw / 8., 0, .999), smooth(.0030, .0062, np.minimum(w_, np.where(u > .86, 1., TAU / 12 * AR[j] - sh)))
def m_lead(A, N, q, P): m, u, ld = belly(A, P); return m, '#32104a', 0.
def m_toes(A, N, q, P):
    m = np.zeros(len(A))
    for l in LG: w_, t_ = l[2], l[3]; X = t_ - w_; u = np.clip(((A - w_) @ X) / (X @ X), -.6, 1); d = np.linalg.norm(A - (w_ + X * u[:, None]), axis=1); m = np.maximum(m, smooth(.020, .015, d) * smooth(.0, .9, u))
    return m, '#ff9ec4', .30
def m_brow(A, N, q, P): d = HP + HN * .05 - P; r = np.linalg.norm(d, axis=1); return smooth(.17, .02, r) ** 1.3 * np.clip((N * d).sum(1) / r + .35, 0, 1) * .75, '#ffc4e4', .50      # the light of the source on her forehead
def m_hood(A, N, q, P): return smooth(.40, .36, np.linalg.norm(q, axis=1)) * smooth(-.16, -.10, q[:, 1]), '#c678dc', .10
def m_rim(A, N, q, P): return smooth(.30, -.25, N @ V(.10, .10, .98)) * .85, '#ffd2f0', .75
def m_window(A, N, q, P):
    """The colours of the window shine on the velvet of breast, back, hood and legs."""
    c = 0; g = 0
    for a in np.arange(7) / 7. * TAU: X, Y = P[:, 0] * 2.3 + .22 * P[:, 2] + .085 * np.cos(a), (P[:, 1] - CC[1]) * 1.25 + .10 + .085 * np.sin(a); c_, e_2, al, gl = window(X[:, None], Y[:, None], np.full((len(P), 1), .985)); c = c + c_[:, 0] * gl; g = g + gl[:, 0]
    return smooth(.5, 3.5, g) * .85 * smooth(1.40, 1.50, P[:, 1]) * smooth(.20, .15, np.abs(P[:, 0])) * smooth(1.93, 1.84, P[:, 1]), c / np.maximum(g, .05)[:, None], .26
FACE = PchipInterpolator([-.20, -.158, -.128, -.095, -.055, -.015, .025, .060, .100, .130, .16], [0., .034, .074, .108, .130, .136, .134, .128, .116, .100, .080])
def m_face(A, N, q, P):
    x, y = np.abs(q[:, 0]), q[:, 1]; w = .010 * (noise3(P * V(1, .5, 1), 90., 2) - .5); top = .052 + .046 * np.sin(np.pi * np.clip(x / .150, 0, 1)) ** .8; ok = (y > -.2) * (y < .20) * (np.linalg.norm(q, axis=1) < .40); return smooth(-.040, .034, FACE(np.clip(y, -.2, .16)) - x + w) * smooth(-.040, .034, top - y + w) * smooth(-.02, .030, q[:, 2]) * ok, '#fff0ec', .16 + .24 * smooth(.03, -.10, y)
LIP = [tuple((K.hit(h(0, np.interp(a, [0, 25, 50, 75], [-.098, -.099, -.093, -.084]), .12), V(np.sin(D(a)), 0, np.cos(D(a))), .4)[0] - K.hc) / H) for a in range(1, 60, 6)]; LT = cKDTree(catmull(LIP, 200))
def m_lip(A, N, q, P): d, j = LT.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); return .70 * np.exp(-(d / .0044) ** 2) * (1 - .4 * j / 199.) * smooth(199, 160, j), '#c2608e', 0.
eq = lambda x, y: tuple((ep + (K.dec[0]['u'] * x + K.dec[0]['v'] * y) * K.dec[0]['z'] - K.hc) / H)
K.coat('#5a2478', '#7a3496', '#9a4aac', 'fur', .022, .22, tone=.06, gap=.06, nose=None, mouthc='#f3cfd8', marks=[
    K.m_fade('#9a4ab0', 1.95, 1.60) if hasattr(K, 'm_fade') and False else m_window, m_toes, m_lead, m_glassdrop, m_hood, m_face, K.m_head('#ff9fbe', (.074, -.088, .090), (.040, .028, .060), .85),
    K.m_dots('#ffd07a', [eq(-.26, -1.16), eq(.14, -1.22), eq(.54, -1.10)], [.0050, .0066, .0050], .8, head=True),
    m_brow, m_rim])
# ================================================================ the pose: she opens all four wings, very slowly, so that the old man can see every colour. One hand leads the river
K.pose = dict(chest=[0, .05, D(6)], neck=[D(1), .10, D(-3)], head=[D(2), .20, D(-8)], waR=[0, D(-4), 0], waL=[0, D(3), 0], wbR=[0, D(-4), 0], wbL=[0, D(3), 0], anaR=[.02, 0, -.04], anaL=[-.02, .05, .03], tail0=[0, 0, D(-4)], tail1=[D(-3), .05, D(-9)], tail2=[0, 0, D(-10)], tail3=[D(-6), .08, D(-10)], l0aL=[D(5), 0, 0], l1aR=[D(-5), 0, 0], l1bR=[D(6), 0, 0], veil0aL=[D(2), 0, D(3)], veil1aR=[D(-2), 0, D(2)])
from wonder import wonder
wonder(K, sky='facets', window=[m_glassdrop], colors=['#4a1a6e', '#d8329b', '#ffd9a0'], heart=(0, 1.62, .12), trace='light', power=tuple(HP + HN * .06), reach=.24)
K.save(tris=40000)
