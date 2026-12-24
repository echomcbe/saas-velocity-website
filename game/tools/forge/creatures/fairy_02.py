"""FAIRY 2. CHRYSALORA, the Rose Window Queen (chrysalis + aurora).
ONE IDEA: her wings are stained glass cut from pure light. When all four stand open they are one rose window, and without sun or wall the whole round window lies glowing on the ground below her.
BODY: a silk moth in long soft fur of cream and lilac, with a rich ruff, short furry arms and small dark gloves; from the fur of her belly hangs a gown of glass petals in three layers, lit from inside by the long drop of living glass.
CANNOT BE: glass that weighs nothing and shines by itself; a crown of three panes that floats above her head; the loose pieces the old glassmaker laid in the grass come free from her hem, grow wings and fly.
Power: her heart. Light runs from it through the leads into every pane and down into the gown; in her hands she holds a spark of it, there the next glass butterfly is born, and a river of light butterflies streams from the glass and circles her, Royal Passage and The Unbuilt Chapel.
BUTTERFLY: real wing veins are the leads, scaled hem spots are the roundels, swallowtails are the train, feathered feelers and three crystals the crown, four slender limbs (one pair holds the spark, one lifts the gown), velvet thorax, the slow opening and closing in the morning.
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
K.pal('fur', ['#5a2068', '#7a2e86', '#9a4a9c']); K.pal('claw', ['#c24a96', '#ffb58c']); K.pal('feel', ['#4a1a5e', '#8a3a9c', '#c24aa6', '#ff9e8a'], glow=(.0, .25)); [K.pal(q_, c_p, glow=(.13, .20)) for q_, c_p in (('pa', ['#f8dccf', '#fff0e2', '#fffaf2']), ('pb', ['#f0c2d4', '#ffdde6', '#fff2ee']), ('pc', ['#d09ade', '#efc2ea', '#fde0f2']), ('pd', ['#9a6cc8', '#c294e2', '#e6c2f2']))]; K.pal('pe', ['#ffc4cc', '#ffdcd8', '#fff0e6'], glow=(.42, .52)); K.pal('ph', ['#e6b0e0', '#f6cdea', '#ffe6f2'], glow=(.32, .42)); K.pal('ra', ['#ffd9c4', '#fff0e2', '#fffaf2'], glow=(.10, .16)); K.pal('rb', ['#f0b4cc', '#ffdce0', '#fff4ea'], glow=(.10, .18)); K.pal('rc', ['#c48ade', '#f0b8e2', '#ffe8ee'], glow=(.10, .20)); K.pal('rd', ['#8e62cc', '#c88ae0', '#ffd0ea'], glow=(.10, .24)); K.pal('pg', ['#ffc27a', '#ffe6b4', '#fffbea'], glow=(.35, .55)); K.pal('tongp', ['#a83a86', '#e06aa8', '#ff9cc0']); K.pal('curl', ['#ffb27a', '#ffd48a', '#fff2c4'], glow=(.20, .55)); K.pal('club', ['#ff9e7a', '#ffd9a0', '#fff6de'], glow=(.35, 1.)); K.pal('heartl', ['#ffb070', '#ffe0a8', '#fffbe8'], glow=(.7, 1.1))
K.pal('stem', ['#8d5cba', '#d99bd0'], glow=(.0, .2)); K.pal('fa', ['#8a2a86', '#d8329b', '#ff9ec4', '#ffe2ec'], rim='#fff0f4', rimw=.10, glow=(.15, .45)); K.pal('fb', ['#1a6f86', '#2cc4bd', '#a6f4e4', '#e8fff6'], rim='#f4fffa', rimw=.10, glow=(.15, .45)); K.pal('fc', ['#c24a7a', '#ff9e7a', '#ffd9a0', '#fff6de'], rim='#fff6e4', rimw=.10, glow=(.15, .45)); K.pal('seam', ['#3a1348', '#5a2068'])

# ================================================================ the body: slim and velvety, one S from the crown to the drop of glass
CC = V(0, 1.700, -.130); WS = .87; TILT = 80.; WY = V(0, np.sin(D(TILT)), np.cos(D(TILT))); WN = V(0, np.cos(D(TILT)), -np.sin(D(TILT)))      # heart of the window, up in the window, its back side
K.S, K.L, K.H = 1.34, .3, 1.20; H = K.H; h = K.h; K.alive = .04; K.shade = (1., .80, .93); HC = K.hc = V(0, 1.925, .225); TC = V(0, 1.605, .055); K.lift = .30; NB = V(0, 1.785, .125); K.nb = NB; K.nk = [NB]
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('neck', 'chest', NB); B('head', 'neck', h(0, -.10, -.06)); B('jaw', 'head', h(0, -.10, .10))
ax_ = unit(V(0, .95, .30)); b.ell('chest', TC, [.182, .180, .168], .06, align(ax_)); b.ell('chest', TC + V(0, .070, .050), [.140, .110, .120], .06, align(ax_)); b.cap('neck', V(0, 1.735, .100), h(0, -.05, -.040), .078, .074, .08)
AB = catmull([TC + V(0, -.10, -.010), V(0, 1.370, .042), V(0, 1.210, .066), V(0, 1.050, .088), V(0, .905, .082), V(0, .785, .058), V(0, .690, .104)], 41); AR = PchipInterpolator([0, .16, .34, .52, .70, .86, .95, 1], [.140, .122, .152, .140, .088, .040, .016, .006])(np.linspace(0, 1, 41)); par = 'chest'; NA = 4
for i in range(NA): B(f'tail{i}', par, AB[int(i * 40 / NA)]); par = f'tail{i}'
for i in range(40): b.cap(f'tail{min(NA - 1, int(i * NA / 40))}', AB[i], AB[i + 1], AR[i], AR[i + 1], .010 if i else .05)
LG = [[V(.135, 1.640, .108), V(.222, 1.552, .200), V(.140, 1.530, .312), V(.066, 1.560, .368)], [V(.142, 1.500, .088), V(.236, 1.418, .160), V(.182, 1.372, .266), V(.128, 1.392, .328)]]; ARM = ('hold', 'b')      # short furry arms: one pair holds the spark, the other is folded under it
for i, l in enumerate(LG):
    pr = 'chest'
    for q, p in zip('abc', l): K.pair(f'{ARM[i]}{q}', pr, p); pr = f'{ARM[i]}{q}'
    a, k_, w_, t_ = l; n_ = ARM[i]; b.cap(n_ + 'aR', a, k_, .046, .036, .045); b.cap(n_ + 'bR', k_, w_, .036, .0245, .025); hd = unit(t_ - w_); b.cap(n_ + 'cR', w_, lerp(w_, t_, .62), .0225, .0195, .012); b.cap(n_ + 'cR', lerp(w_, t_, .62), t_, .0195, .0085, .010)


K.claws = []; K.nos = []; K.nz = .30
# ================================================================ the head: a small heart-shaped face with a fine chin, big calm eyes that look forward
c_, e_ = K._c, K._e
e_('head', (0, .044, -.026), (.156, .152, .150), .06); e_('head', (0, .100, .000), (.104, .098, .104), .07); e_('head', (.076, -.034, .030), (.088, .074, .086), .07); c_('head', (0, -.004, .090), (0, -.038, .160), .064, .042, .06); e_('head', (0, -.020, .199), (.0170, .0125, .0110), .008)      # short snout, small velvet nose
e_('jaw', (0, -.070, .112), (.036, .024, .054), .05)
EA, EL = (.118, .016, .082), (.78, .06, .62); ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); t6 = D(7); eu, ev = eu * np.cos(t6) + ev * np.sin(t6), ev * np.cos(t6) - eu * np.sin(t6); ER_ = np.stack([eu, ev, ed], 1); ep = K.drop(b.arrays(), [h(*EA)], ed)[0]
b.ell('head', ep + (ed * .026 + ev * .002) * H, V(.092, .080, .022) * H, .040 * H, ER_, -1); b.ell('head', ep - ed * .0500 * H, V(.0890, .0790, .0520) * H, .010 * H, ER_)
K.my = lambda P: K.hc[1] + (-.068 + .008 * np.clip((K.hc[2] + .17 * K.H - P[:, 2]) / (.06 * K.H), 0, 2) ** 2) * K.H
EYES['queen'] = [(-1.00, -.10), (-.84, .36), (-.34, .64), (.34, .68), (.92, .48), (1.15, .14), (.88, -.32), (.36, -.66), (-.24, -.74), (-.76, -.52)]
K.look('queen', at=EA, look=EL, size=.0725, top='#0a3a5a', low='#4fe0d4', tilt=7, lid=0, iris=(.02, -.02, .60), lash='#2a0d3a')
def rose_eye(x, y, shape, **k):
    """Old, kind eyes: a little rose window of turquoise and gold round a wide dark pupil."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); dx, dy = x - .02, y + .02; r = np.hypot(dx, dy * .98) / .97; a = np.arctan2(dy, dx)
    c = ramp(['#e59ad6', '#a05ac0', '#6a2f92', '#3a1658'], np.clip((dy + .6) / 1.1, 0, 1).ravel()).reshape(*n, 3); e = c * .25; m = smooth(1.03, .97, r); g = ramp(['#d6ffe6', '#6cf0dc', '#34c4dc', '#2f80d4', '#3a3eb0', '#241260'], np.clip(.46 + .62 * dy, 0, 1).ravel()).reshape(*n, 3); n_ = 12; r1 = r * (1 - .06 * np.cos(a * n_)); k1 = np.floor(a / TAU * n_ + .5 * (r1 < .60)); ring_ = (r1 < .60) * 1. + (r1 < .36); f1 = np.modf(np.abs(np.sin(k1 * 12.9898 + ring_ * 78.233) * 43758.5453))[0]; g = g * (.88 + .26 * f1)[..., None]; g = mix(g, hexc('#e8fff8'), .16 * smooth(.72, .95, f1)); ln = np.minimum(np.abs(((a / TAU * n_ + .5 * (r1 < .60)) % 1) - 0.) , np.abs(((a / TAU * n_ + .5 * (r1 < .60)) % 1) - 1.)) * TAU / n_ * r1; ln = np.minimum(ln, np.minimum(np.abs(r1 - .60), np.abs(r1 - .36)) * 1.0); g = mix(g, hexc('#c8fff4'), smooth(.026, .008, ln) * .22); g = mix(g, hexc('#0a2848'), smooth(.90, 1.0, r)); c = mix(c, g, m); e = mix(e, g * (.75 - .25 * smooth(.6, 1., r))[..., None], m)
    p = smooth(1.12, .88, np.hypot(dx, dy * .94) / .47); c = mix(c, hexc('#10082a'), p); e = e * (1 - p)[..., None]; sh = smooth(-.20, .0, d) * smooth(.15, .6, y); c = c * (1 - .22 * sh)[..., None]; e = e * (1 - .50 * sh)[..., None]
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#2a0d3a'), c.shape), c, inn); e = e * inn[..., None]; up = .034 + .010 * smooth(.0, .5, y); c, e = gleam(*alive(c, e * .55, x, y, iris=(.02, -.02, .97), pupil=(.40, .47), calm=1, edge=.09, glint=0), x, y, k=.68); return np.dstack([c, smooth(.012, -.012, d - up)]), e
from eyes import alive
from fairykit import gleam
hero_.eye_paint = rose_eye
def lid(ks, off, r, d_, k):
    q = K.dec[0]; p = catmull([(*EYES['queen'][i], 0) for i in ks], 12)[:, :2]; o = ep + (q['u'] * (p[:, :1] * 1.03) + q['v'] * (p[:, 1:] + off)) * q['z']; o = K.drop(b.arrays(), o, ed) + ed * d_ * H; w = np.sin(np.pi * np.linspace(.10, .93, 12)) ** .9
    for i in range(11): b.cap('head', o[i], o[i + 1], r * H * w[i], r * H * w[i + 1], k * H)
lid((1, 2, 3, 4, 5), .045, .0100, .0012, .012); K.freeze()

# ================================================================ thin things: one painted sheet of light glass, another of soft light
SHEETS = []; SZ = dict(glass=2048, glow=1024); BL = ('glass', 'glow'); CAM = V(.40, .08, .90); XW, YT = 1.0, 1.100; YB = YT - 2048 / 880. * XW
RECT = dict(wing=('glass', 0, 0, 880, 2048), pool=('glass', 880, 0, 2048, 1168), tail=('glass', 880, 1168, 1136, 2048), lancet=('glass', 1136, 1168, 1328, 1680), shard=('glass', 1136, 1680, 1328, 2048), flya=('glass', 1328, 1168, 1688, 1528), flyb=('glass', 1688, 1168, 2048, 1528), flyc=('glass', 1328, 1528, 1688, 1888), lead=('glass', 1688, 1528, 1752, 1784), gowna=('glass', 1756, 1532, 1850, 2044), gownb=('glass', 1854, 1532, 1948, 2044), gownc=('glass', 1952, 1532, 2046, 2044),
            river=('glow', 0, 0, 256, 1024), down=('glow', 256, 0, 384, 384), light=('glow', 384, 0, 640, 256), spark=('glow', 640, 0, 896, 256), downb=('glow', 896, 0, 1024, 384), downc=('glow', 384, 384, 512, 768), brow=('glow', 512, 384, 576, 640), plume=('glow', 640, 400, 768, 1000))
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
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(WN, (n, 1)))); X = np.cross(T, O); a = np.linspace(0, TAU, seg + 1); d = O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]; tl = np.clip(np.linalg.norm(C - CC, axis=1) / WS / 1.25, .01, .99); sheet('lead', C[:, None] + d * np.asarray(r * np.ones(n)).reshape(-1, 1, 1), d, np.tile(tl[:, None], (1, seg + 1)), np.full((n, seg + 1), .5), [(q, np.tile(np.broadcast_to(w, (n,))[:, None], (1, seg + 1))) for q, w in wt], True)
# ================================================================ the four wings
def wpoint(ph, r, hind):
    """A point of the wing: angle in the window (degrees, 0 = to the side, 90 = up) and distance from the heart. The wings wrap softly forward round her and ripple at the hem."""
    ph, r = np.asarray(ph, float), np.asarray(r, float) * WS; X, Y = r * np.cos(D(ph)), r * np.sin(D(ph)); dep = .05 * np.abs(X) - .26 * X ** 2 + .12 * np.clip(Y, 0, 2) ** 2 + .10 * np.clip(-Y - .4, 0, 2) ** 2 + .016 * np.sin(D(ph) * 9) * smooth(.60, 1.1, r); return CC + V(1, 0, 0) * X[..., None] + WY * Y[..., None] + WN * dep[..., None]
FO = PchipInterpolator([-3, 0, 12, 25, 38, 47, 54, 63, 74, 84, 90.6], [.790, .800, .930, 1.085, 1.250, 1.340, 1.290, 1.110, .965, .890, .870]); HO = PchipInterpolator([-90.6, -79, -69, -60, -48, -34, -20, -9, 0, 3], [.830, 1.020, 1.230, 1.120, 1.040, 1.030, .970, .880, .800, .790])
SC = lambda ph: 1 - .024 * np.abs(np.cos(np.pi * ph / 15.)) ** 3; OUT = lambda ph: np.where(ph >= 0, FO(np.clip(ph, -3, 90.6)), HO(np.clip(ph, -90.6, 3))) * SC(ph)
for n_, a in (('wa', 40), ('wb', -45)): K.pair(n_, 'chest', wpoint(a, .06, n_ == 'wb')); K.pair(n_ + '1', n_, wpoint(a, .55, n_ == 'wb'))
ww = lambda n_, r: [(n_ + 'R', smooth(.78, .40, r)), (n_ + '1R', 1 - smooth(.78, .40, r))]
def wing(a0, a1, hind, nph, nr=22):
    ph = np.tile(np.linspace(a0, a1, nph)[None], (nr, 1)); u = np.linspace(0, 1, nr)[:, None]; R = .045 + ((FO if not hind else HO)(ph) * SC(ph) - .045) * u; P = wpoint(ph, R, hind); N = unit3(np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))); N = N * -np.sign((N @ WN).mean()); X, Y = R * np.cos(D(ph)), R * np.sin(D(ph)); sheet('wing', P, N, (YT - Y) / (YT - YB), np.maximum(X, .0016) / XW, ww('wb' if hind else 'wa', R), True)
# the window she throws on the ground: complete, round and glowing (a picture of light only; in the game her steps leave light)

wing(-90.5, .35, True, 74); wing(0., 90.5, False, 76)
for hind, O_, angs in ((0, FO, (0, 15, 30, 45, 60, 75)), (1, HO, (-75, -60, -45, -30, -15))):  # leads stand out on both sides, strong at the root, hair-thin at the hem
    for a in angs:
        for r0_, r1_, ok in ((.05, .372, False), (.437, .735, a % 30 != 0 and abs(a) < 60), (.748, float(O_(a) * SC(a * 1.)) - .004, True)):
            if ok: u = np.linspace(0, 1, 8); r = r0_ + (r1_ - r0_) * u; rod(wpoint(a + 0 * u, r, hind) - WN * .007, lerp(.0088, .0040, smooth(.05, 1.1, r)), ww('wb' if hind else 'wa', r))
    a = np.linspace(-.3, 90.3, 60) if not hind else np.linspace(-90.3, .6, 60); r = O_(a) * SC(a); rod(wpoint(a, r, hind), .0050, ww('wb' if hind else 'wa', r)); 

# the train: two chains of lancet panes hang from each hind wing and swing like a gown
for k, (a0, w, L, pts) in enumerate(((-69., .078, .0, [(.050, -.16, .03), (.075, -.36, .06), (.200, -.55, .02), (.420, -.62, -.10), (.640, -.52, -.22), (.700, -.38, -.26)]), (-49., .058, .0, [(.110, -.11, .02), (.240, -.24, .02), (.420, -.32, -.03), (.610, -.26, -.12), (.670, -.14, -.16)]))):
    E0, E1_ = wpoint(a0, HO(a0) * .90, 1), wpoint(a0, HO(a0) * .97, 1); C = catmull([E0, E1_] + [E1_ + V(*q) for q in pts], 34); u = np.linspace(0, 1, 34); K.pair(f'veil{k}a', 'wb1', C[2]); K.pair(f'veil{k}b', f'veil{k}a', C[17]); T = unit3(np.gradient(C, axis=0)); f_ = unit3(np.stack([-.45 * u, .55 * u, 1. - .3 * u], 1)); Nn = unit3(f_ - T * (T * f_).sum(1)[:, None]); Sd = np.cross(T, Nn); wd = PchipInterpolator([0, .12, .32, .62, .82, .94, 1], [.78, .66, .52, .46, .40, .24, .02])(u) * w; X_ = np.tile(np.linspace(-1, 1, 5)[None], (34, 1)); U_ = np.tile(u[:, None], (1, 5)); P = C[:, None] + Sd[:, None] * (wd[:, None] * X_)[..., None] + Nn[:, None] * (.18 * wd[:, None] * X_ ** 2)[..., None]; sheet('tail', P, np.tile(Nn[:, None], (1, 5, 1)), U_, X_ * .5 + .5, [(f'veil{k}aR', smooth(.65, .35, U_)), (f'veil{k}bR', 1 - smooth(.65, .35, U_))], True)
# ================================================================ crown: three panes float in an arch above her, feelers with a bud of light, a drop of light at the end of the abdomen

AN = catmull([h(.046, .104, .070), h(.098, .200, .104), h(.186, .285, .088), h(.258, .375, .044), h(.268, .468, .000), h(.214, .540, -.030)], 36); B('crown0', 'head', h(0, .10, -.03)); K.pair('ana', 'head', AN[0]); K.pair('anb', 'ana', AN[14]); u = np.linspace(0, 1, 36)
tube = None
def rope(C, r, t, pal, bone, fw, seg=7):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(fw, (n, 1)))); X = np.cross(T, O); a = np.arange(seg) / seg * TAU; v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * np.asarray(r).reshape(-1, 1, 1)).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; p, q, s, w = i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg; f = np.concatenate([np.c_[p, q, s], np.c_[q, w, s]]); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.asarray(t), seg) + 2 * K.T(pal), np.zeros(n * seg)]), 8, bone, bone[-1] == 'R'))
rr = np.interp(u, [0, .1, 1], [.0110, .0078, .0030]); rope(AN[:16], rr[:16], u[:16], 'feel', 'anaR', V(1, 0, 0)); rope(AN[14:], rr[14:], u[14:], 'feel', 'anbR', V(1, 0, 0))
Ta = unit3(np.gradient(AN, axis=0)); Np = np.tile(V(.12, .10, 1.), (36, 1)); Np = unit3(Np - Ta * (Ta * Np).sum(1)[:, None]); Sa = np.cross(Ta, Np); wa_ = PchipInterpolator([0, .10, .38, .72, .93, 1], [.006, .034, .064, .050, .022, .004])(u) * H; X_ = np.tile(np.linspace(-1, 1, 5)[None], (36, 1))
sheet('plume', AN[:, None] + Sa[:, None] * (wa_[:, None] * X_)[..., None] + Np[:, None] * (.38 * wa_[:, None] * X_ ** 2)[..., None], unit3(Np[:, None] - Sa[:, None] * (.5 * X_)[..., None]), np.tile(u[:, None], (1, 5)), X_ * .5 + .5, hats(['anaR', 'anbR'], np.tile(u[:, None], (1, 5)), [0, .42]), True)
ca_ = np.linspace(0, TAU, 49); CT = lambda a: h(0, .140, -.012) + V(np.sin(a) * .1080, .014 * np.cos(a), np.cos(a) * .1160) * H; rope(np.array([CT(a) for a in ca_]), np.full(49, .0042), np.linspace(.2, .8, 49), 'club', 'crown0', V(0, 1, 0), 6)
for a, L in ((0, .165), (50, .110), (-50, .110)):
    d = unit(V(np.sin(D(a)), np.cos(D(a)), -.02)); p = CT(D(a)) + V(0, .004, 0); d = unit(V(.55 * np.sin(D(a)), 1, .10 * np.cos(D(a)))); s_ = unit(np.cross(d, V(0, 0, 1))); n_ = unit(np.cross(s_, d)); n_ = n_ * np.sign(n_[2]); t, x = np.mgrid[0:9, 0:5] / V(8, 4)[:, None, None]; bu = .085 * L * H * np.sin(np.pi * np.clip(t, 0, 1)) ** .7 * (1 - np.abs(x * 2 - 1))
    for sg in (-1, 1): sheet('lancet', p + d * (L * H * (1 - t))[..., None] + s_ * (.215 * L * H * (x * 2 - 1))[..., None] + n_ * (sg * bu)[..., None], unit3(np.tile(n_ * sg, (9, 5, 1)) + s_ * (.6 * np.sign(x * 2 - 1))[..., None]), t, x, [('crown0', np.ones_like(t))])

TA = unit(AB[-1] - AB[-4]); K.hard2([AB[-1] - TA * .02, AB[-1] + TA * .030, AB[-1] + TA * .075, AB[-1] + TA * .150], [.0080, .0230, .0250, .0012], 'club', 'tail3', mirror=False, n=16, seg=10)
# ================================================================ the gown: a flower of glass hangs from her waist and opens round the abdomen
def gown(a, i0, i1, F, hw, name, m=13, n=5):
    u = np.linspace(0, 1, m)[:, None]; ix = lerp(i0, i1, u[:, 0]); C = np.stack([np.interp(ix, np.arange(41), AB[:, k]) for k in range(3)], 1); X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1)); R = np.interp(ix, np.arange(41), AR)[:, None] + .009 + .024 * np.sin(np.pi * u) + F * u ** 1.75; R_ = R * (1 + .09 * X_ ** 2 * u); an = a + X_ * hw * (.62 + .38 * smooth(0, .5, u)) / R
    P = C[:, None] + np.stack([np.sin(an) * R_, .30 * F * smooth(.55, 1.05, u) ** 2 * np.ones_like(an), np.cos(an) * R_], -1); N = unit3(np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))); N = N * np.sign((N * np.stack([np.sin(an), 0 * an, np.cos(an)], -1)).sum()); sheet(name, P, N, np.tile(u, (1, n)), X_ * .5 + .5, hats([f'tail{q}' for q in range(NA)], np.tile(ix[:, None], (1, n)) / 40., [0, .25, .5, .75]))
GW = [(tier, a) for tier, (nn_, of) in enumerate(((7, .5), (8, 0.), (9, .5))) for a in (np.arange(nn_) + of) / nn_ * TAU]
for tier, a in sorted(GW, key=lambda q: (np.cos(q[1] - .4) > 0, q[0] if np.cos(q[1] - .4) > 0 else -q[0])): i0, i1, F, hw, nm = ((15, 39, .250, .104, 'gownb'), (12, 33, .285, .104, 'gownc'), (8, 24, .270, .096, 'gowna'))[tier]; gown(a, i0, i1, F, hw, nm)
sprite(AB[27] + V(0, 0, .02), .300, 'tail2', 'light')
# ================================================================ the source: her heart, a drop of light in the breast
HP, HN = K.hit(V(0, 1.610, .05), V(0, .10, 1.), .4); HP = HP + HN * .050; K.hard2([HP - HN * .012 + V(0, .046, 0) * H, HP + V(0, .020, 0) * H + HN * .009, HP - V(0, .006, 0) * H + HN * .011, HP - HN * .006 - V(0, .046, 0) * H], [.0020, .0190, .0195, .0016], 'heartl', 'chest', mirror=False, n=18, seg=6); sprite(HP + HN * .026, .046, 'chest', 'light')


# the ruff: cream and apricot down round the throat
def down(q, T, L, w, bone, lift_, mirror, m=13, n=5, name='down'):
    x, C, G = q, [], []; g = grads(K.base, q[None])[0]
    for i in range(m): u = i / (m - 1); C.append(x + g * (.007 + lift_ * L * u ** 1.7)); G.append(g); x = x + unit(T - g * (T @ g)) * L / (m - 1); g = grads(K.base, x[None])[0]; x = x - g * field(K.base, x[None])[0]
    C, G = np.array(C), np.array(G); u = np.linspace(0, 1, m); sd = unit3(np.cross(np.gradient(C, axis=0), G)); wd = PchipInterpolator([0, .2, .5, .8, 1], [.55, .92, 1., .66, .10])(u) * w; X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1)); P = C[:, None] + sd[:, None] * (wd[:, None] * X_)[..., None] - G[:, None] * (.25 * wd[:, None] * X_ ** 2 * (1 - u[:, None]))[..., None]; sheet(name, P, unit3(G[:, None] + sd[:, None] * (.35 * X_)[..., None]), np.tile(u[:, None], (1, n)), X_ * .5 + .5, [(bone, np.ones_like(X_))], mirror)

def tuft(q, d0, d1, L, w, bone, name, mirror, m=11, n=5):
    u = np.linspace(0, 1, m)[:, None]; C = q + L * (unit(d0) * u + (unit(d1) - unit(d0)) * u ** 2 * .5) * H; T = unit3(np.gradient(C, axis=0)); Nn = np.tile(V(.10, .15, 1.), (m, 1)); Nn = unit3(Nn - T * (T * Nn).sum(1)[:, None]); sd = np.cross(T, Nn); wd = PchipInterpolator([0, .25, .6, .85, 1], [.60, .95, 1., .72, .20])(u[:, 0]) * w * H; X_ = np.tile(np.linspace(-1, 1, n)[None], (m, 1))
    P = C[:, None] + sd[:, None] * (wd[:, None] * X_)[..., None] - Nn[:, None] * (.30 * wd[:, None] * X_ ** 2)[..., None]; sheet(name, P, unit3(Nn[:, None] + sd[:, None] * (.4 * X_)[..., None]), np.tile(.24 + .76 * u, (1, n)), X_ * .5 + .5, [(bone, np.ones_like(X_))], mirror)
KU, KV, KZ = K.dec[0]['u'], K.dec[0]['v'], K.dec[0]['z']
for i in range(0):
    x_ = -.78 + .195 * i; y_ = 1.36 - .26 * (x_ - .10) ** 2; q = K.drop(b.arrays(), [ep + (KU * x_ + KV * y_) * KZ], ed)[0]; down(q, KU * 1. + KV * (.30 - .42 * x_), (.034 + .014 * np.sin(np.pi * i / 10)) * H, .0070 * H, 'head', .20, True, m=7, n=3, name='brow')
def tone(P):
    """Where the fur stands between cream (0, breast and face) and violet (1, back and hem)."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = (P - K.hc) / H; hd = np.linalg.norm(q, axis=1) < .26; n1 = noise3(P, 9., 3) - .5
    return np.clip(np.where(hd, .06 + 2.6 * np.clip(-.02 - q[:, 2], 0, 1) + .50 * smooth(-.030, -.110, q[:, 1]), .30 + 2.2 * np.clip(.06 - P[:, 2], 0, 1) + 1.4 * np.clip(A[:, 0] - .06, 0, 1) + .9 * np.clip(1.46 - P[:, 1], 0, 1)) + .30 * n1, 0, 1)
QO_ = catmull([(*z, 0) for z in EYES['queen'] + EYES['queen'][:1]], 60)[:-1, :2]
def rimd(x, y): o = np.full(len(x), 9.); z = (np.abs(x) < 1.8) & (np.abs(y) < 1.5); o[z] = poly(x[z], y[z], QO_); return o      # distance to the outline of the eye
def pelt(n0=110000, m=4):
    """Moth fur over the whole creature: blades spread evenly, each lies along the skin and lets go at its point."""
    g = np.random.default_rng(77); P = np.c_[g.uniform(0, .30, n0), g.uniform(1.20, 2.16, n0), g.uniform(-.20, .46, n0)]; P = P[np.abs(field(K.base, P)) < .030]
    for _ in range(9): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .9
    P = P[(np.abs(field(K.base, P)) < .002) & (P[:, 0] > .004)]; N = grads(K.base, P); q = (P - K.hc) / H; hd = np.linalg.norm(q, axis=1) < .27
    ld = []; 
    for l in LG: C = np.vstack([lerp(l[i], l[i + 1], np.linspace(0, 1, 20)[:, None]) for i in range(3)]); d, j = cKDTree(C).query(P); ld.append((d, j))
    arm = np.stack([np.where((d < .052) & (j > 5) & ~hd, d, 9.) for d, j in ld]); which = arm.argmin(0); on = arm.min(0) < 1; aj = np.choose(which, [ld[0][1], ld[1][1]]); x, y = eyexy(P); tipz = np.linalg.norm(q - V(0, -.046, .195), axis=1)
    ok = ~(hd & (rimd(x, y) < .055)) & ~(hd & (tipz < .019)) & ~(on & (aj > 47)) & ((P[:, 1] > 1.235) | on); P, N, q, hd, on, which, aj, tipz = [z[ok] for z in (P, N, q, hd, on, which, aj, tipz)]
    need = np.where(on, .0165, np.where(hd, lerp(.0072, .0160, smooth(.03, .20, tipz)), .0225)); T_ = cKDTree(P); dead = np.zeros(len(P), bool); keep = []
    for k in range(len(P)):
        if dead[k]: continue
        keep.append(k); dead[T_.query_ball_point(P[k], need[k])] = True
    P, N, q, hd, on, which, aj, tipz = [z[keep] for z in (P, N, q, hd, on, which, aj, tipz)]; ax_d = np.zeros((len(P), 3))
    for i, l in enumerate(LG): z = on & (which == i); ax_d[z] = np.array([unit(l[1] - l[0]), unit(l[2] - l[1]), unit(l[3] - l[2])])[np.minimum(aj[z] // 20, 2)]
    d = np.where(on[:, None], ax_d + V(0, -.35, 0), np.where(hd[:, None], unit3(q - V(0, -.05, .20)) + V(0, -.25, 0) * smooth(.02, -.10, q[:, 1])[:, None] + V(0, .20, -.2) * smooth(.04, .12, q[:, 1])[:, None], V(0, -1, 0) + .25 * N)); d = unit3(d - N * (d * N).sum(1, keepdims=True)); d = unit3(d + np.cross(N, d) * g.normal(0, .10, (len(P), 1)))
    L = np.where(on, .042, np.where(hd, lerp(.013, .066, smooth(.03, .24, tipz)), .090)) * g.uniform(.80, 1.25, len(P)); w = L * np.where(hd, .125, .125) * g.uniform(.85, 1.15, len(P)); lift = np.where(hd, .13, .17); t = np.linspace(0, 1, m); W = np.interp(t, [0, .3, .7, 1], [.75, 1., .62, 0.]); X3 = np.array([-1, 0, 1.]); Bn = np.cross(d, N); vv = np.zeros((len(P), m, 3, 3))
    for k in range(m):
        c = P - N * .004 + d * (L * t[k])[:, None] + N * (.004 + L * lift * t[k] ** 1.8)[:, None] - V(0, 1, 0) * (L * .10 * t[k] ** 2)[:, None]; fl = field(K.base, c); c = c - grads(K.base, c) * np.minimum(fl - (.002 + L * .05 * t[k]), 0)[:, None]
        for x_ in range(3): vv[:, k, x_] = c + Bn * (w * W[k] * X3[x_])[:, None] + N * (w * W[k] * (.14 if x_ == 1 else 0.))[:, None]
    F = np.array([z for k in range(m - 1) for x_ in range(2) for z in ([k * 3 + x_, k * 3 + x_ + 1, k * 3 + x_ + 3], [k * 3 + x_ + 1, k * 3 + x_ + 4, k * 3 + x_ + 3])]); a0 = vv[0].reshape(-1, 3)[F[0]]; F = F if np.cross(a0[1] - a0[0], a0[2] - a0[0]) @ N[0] > 0 else F[:, ::-1]
    ai = cKDTree(AB).query(P)[1]; bone = np.array([f"{ARM[wh_]}{'abc'[min(j // 20, 2)]}R" if o else 'head' if hh else 'neck' if y_ > 1.80 else 'chest' if y_ > 1.45 else f'tail{min(3, a_ // 10)}' for o, wh_, j, hh, y_, a_ in zip(on, which, aj, hd, P[:, 1], ai)]); s_ = tone(P) + g.normal(0, .05, len(P)); pal = np.where(np.linalg.norm(P - HP, axis=1) < .085, 'pg', np.where(hd & (N[:, 1] < -.12), 'pe', np.where((N[:, 1] < -.35) & (s_ < .75), 'ph', np.array(['pa', 'pb', 'pc', 'pd'])[np.clip((s_ * 4).astype(int), 0, 3)]))); print('pelt', len(P), 'blades', len(P) * len(F) * 2, 'tris')
    for bn_ in np.unique(bone):
        for pl in np.unique(pal[bone == bn_]): z = (bone == bn_) & (pal == pl); k = z.sum(); K.parts.append(((vv[z].reshape(-1, 3), (F[None] + np.arange(k)[:, None, None] * m * 3).reshape(-1, 3), np.c_[np.tile(np.repeat(t, 3), k) * .999 + 2 * K.T(pl), np.tile(np.abs(X3), k * m)]), 8, str(bn_), True))
    K.fur_ = getattr(K, 'fur_', []) + [(vv.reshape(len(P), -1, 3), P)]
KP = K.dec[0]; eyexy = lambda A: (((np.c_[np.abs(A[:, 0]), A[:, 1:]] - ep) @ KP['u']) / KP['z'], ((np.c_[np.abs(A[:, 0]), A[:, 1:]] - ep) @ KP['v']) / KP['z'])
pelt()
for x_, z_, L, nm in ((0, -.075, .185, 'downc'), (.034, -.075, .165, 'downc'), (.062, -.060, .140, 'downc'), (.018, -.045, .175, 'down'), (0, -.015, .160, 'down'), (.034, -.015, .140, 'down'), (.016, .015, .125, 'down'), (0, .045, .105, 'down'), (.030, .035, .095, 'down')):      # the fur crown between the feelers
    q, n0 = K.hit(h(x_, .03, z_), V(x_ * 2, 1, .05), .4); tuft(q - n0 * .014, V(x_ * 7, 1, .16), V(x_ * 15, .62, -.40), L * .86, .034, 'head', nm, x_ > 0)
NAX = [V(0, 1.690, .085), NB, V(0, 1.900, .185)]
def frond(q, T, L, w, bone, lift_, pal, m=7):
    """One long pointed tuft: it follows the skin, lets go of it and ends in a clean point."""
    x, C, G = q, [], []; g = grads(K.base, q[None])[0]
    for i in range(m): u = i / (m - 1); C.append(x + g * (.003 + lift_ * L * u ** 1.6)); G.append(g); x = x + unit(T - g * (T @ g)) * L / (m - 1); g = grads(K.base, x[None])[0]; x = x - g * field(K.base, x[None])[0]
    C, G = np.array(C), np.array(G); u = np.linspace(0, 1, m); sd = unit3(np.cross(np.gradient(C, axis=0), G)); wd = PchipInterpolator([0, .25, .55, .85, 1], [.60, .96, 1., .46, 0.])(u) * w; X3 = np.array([-1, 0, 1.]); v = (C[:, None] + sd[:, None] * (wd[:, None] * X3)[..., None] + G[:, None] * (wd[:, None] * np.array([0, .30, 0]))[..., None]).reshape(-1, 3)
    f = np.array([z for k in range(m - 1) for x_ in range(2) for z in ([k * 3 + x_, k * 3 + x_ + 1, k * 3 + x_ + 3], [k * 3 + x_ + 1, k * 3 + x_ + 4, k * 3 + x_ + 3])]); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ G[0] > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(u, 3) * .999 + 2 * K.T(pal), np.tile(np.abs(X3), m)]), 8, bone, True))
rg = np.random.default_rng(31); NT = unit(NAX[1] - NAX[0])
for row, (k, L, w, n_, lift_, pl) in enumerate(((-.62, .150, .0165, 19, .34, 'rd'), (-.34, .165, .0165, 19, .36, 'rc'), (-.06, .165, .0160, 19, .38, 'rc'), (.22, .155, .0150, 18, .42, 'rb'), (.48, .140, .0140, 17, .48, 'rb'), (.74, .122, .0130, 16, .54, 'ra'), (.98, .104, .0118, 15, .60, 'ra'), (1.20, .088, .0108, 14, .66, 'ra'))):      # the ruff: eight tiers, lilac at the breast, cream at the throat
    c = lerp(NAX[0], NAX[1], k)
    for i in range(n_):
        a = np.pi * (i + .5 * (row % 2) + .25 + rg.uniform(-.18, .18)) / n_ * .99; u_ = V(0, -NT[2], NT[1]) * np.cos(a) + V(1, 0, 0) * np.sin(a); q, n0 = K.hit(c + NT * rg.uniform(-.012, .012), u_, .4); near = smooth(.11, .05, np.linalg.norm((q - HP) * V(1, .7, 1)))
        frond(q, -NT + V(rg.normal(0, .10), -.35, 0), L * rg.uniform(.86, 1.16), w * rg.uniform(.9, 1.1), 'neck' if k > .6 else 'chest', lerp(lift_, .10, near), pl)
for row, (ix, L, w, n_, lift_, pl) in enumerate(((7.0, .150, .0215, 15, .62, 'rd'), (5.2, .125, .0195, 15, .54, 'rc'), (3.6, .098, .0170, 15, .46, 'rb'))):      # the waist: three tiers of petal fur flare over the root of the gown
    c = np.array([np.interp(ix, np.arange(41), AB[:, z]) for z in range(3)])
    for i in range(n_): a = np.pi * (i + .5 * (row % 2) + .25 + rg.uniform(-.12, .12)) / n_ * .99; q, n0 = K.hit(c, V(np.sin(a), 0, np.cos(a)), .4); frond(q, V(rg.normal(0, .06), -1, 0), L * rg.uniform(.9, 1.12), w, 'tail0', lift_, pl)
# her tongue is rolled up out of sight
# ================================================================ her power: loose panes come free from the hem, grow wings and stream round her, a river of light butterflies
RV = catmull([V(.80, 1.12, -.02), V(1.10, .86, .26), V(1.02, .62, .74), V(.46, .48, 1.10), V(-.28, .56, 1.12), V(-.92, .84, .80), V(-1.26, 1.32, .38), V(-1.30, 1.86, .06), V(-1.06, 2.34, -.10)], 120); RT = unit3(np.gradient(RV, axis=0)); B('veil3a', 'chest', RV[60]); u = np.linspace(0, 1, 120)
OR = RV - V(0, 0, .05); OR[:, 1] = 0; N0 = unit3(unit3(OR) * .5 + CAM * .6 + V(0, .35, 0)); N0 = unit3(N0 - RT * (RT * N0).sum(1)[:, None]); S0 = np.cross(RT, N0)
for off, w0, ph in ((0., .115, 0.), (.075, .030, 2.), (-.085, .026, 4.)): fz = .5 * np.sin(u * 9 + ph); Sd = S0 * np.cos(fz)[:, None] + N0 * np.sin(fz)[:, None]; C = RV + S0 * (off * np.sin(np.pi * u) + .02 * np.sin(u * 11 + ph))[:, None]; wd = w0 * PchipInterpolator([0, .15, .5, .85, 1], [.25, .7, 1., .7, .15])(u); X_ = np.tile(np.linspace(-1, 1, 5)[None], (120, 1)); U_ = np.tile(u[:, None], (1, 5)); sheet('river', C[:, None] + Sd[:, None] * (wd[:, None] * X_)[..., None], np.tile(np.cross(RT, Sd)[:, None], (1, 5, 1)) * -1, U_, X_ * .5 + .5, [('veil3a', np.ones_like(U_))])
def fly(p, f, up, s, fold, name, bone):
    f = unit(f); up = unit(up - f * (up @ f)); sd = np.cross(up, f)
    for sg in (1, -1): o = sd * sg * np.cos(fold) + up * np.sin(fold); t, x = np.mgrid[0:4, 0:4] / 3.; P = p + o * (x * s)[..., None] + f * ((.46 - t) * s * 1.02)[..., None] + up * (.05 * s * np.sin(x * 2.6))[..., None]; n_ = np.cross(f, o) * sg; sheet(name, P, np.tile(n_, (4, 4, 1)), t, x, [(bone, np.ones_like(t))])
RG = np.random.default_rng(21); NF = 11
for i in range(NF):
    q = .02 + .96 * (i / (NF - 1)) ** .92; j = int(q * 119); sz = PchipInterpolator([0, .12, .35, .62, .85, 1], [.055, .090, .180, .235, .160, .075])(q) * RG.uniform(.80, 1.12); p = RV[j] + S0[j] * (.105 * (-1) ** i + RG.uniform(-.04, .04)) + N0[j] * RG.uniform(-.06, .06); B(f'orb{i}', 'chest', p)
    if i < 2: f = unit(RT[j] + RG.normal(0, .3, 3)); o = unit(np.cross(f, unit(CAM + RG.normal(0, .3, 3)))); t, x = np.mgrid[0:3, 0:3] / 2.; sheet('shard', p + f * ((.5 - t) * sz * 1.5)[..., None] + o * ((x - .5) * sz * .8)[..., None], np.tile(np.cross(o, f), (3, 3, 1)), t, x, [(f'orb{i}', np.ones_like(t))])
    else: fly(p, RT[j] + V(0, .25, 0) + RG.normal(0, .22, 3), unit(V(0, 1, 0) * .5 + CAM * .55 + unit(OR[j]) * .3 + RG.normal(0, .22, 3)), sz, D(RG.uniform(12, 52)), ('flya', 'flyb', 'flyc')[(i * 2 + i // 3) % 3], f'orb{i}')
SPK = V(0, 1.622, .394); B('lume0', 'chest', SPK); sprite(SPK, .060, 'lume0', 'light'); fly(SPK, V(.25, .55, .5), V(.15, .75, .55), .095, D(34), 'flyc', 'lume0')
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


# ================================================================ painting: the rose window, drawn in circles around the heart
def put(M, name, c, a, e): mat, x0, y0, x1, y1 = RECT[name]; M[mat][0][y0:y1, x0:x1, :3] = c; M[mat][0][y0:y1, x0:x1, 3] = a; M[mat][1][y0:y1, x0:x1] = e
def axes(name): _, x0, y0, x1, y1 = RECT[name]; t, x = np.mgrid[0:y1 - y0, 0:x1 - x0]; return (t + .5) / (y1 - y0), (x + .5) / (x1 - x0) * 2 - 1
def nz(t, x, ft, fx, seed=0., o=4): return noise3(np.c_[(x * fx).ravel(), (t * ft).ravel(), np.full(t.size, seed * 7.31)], 1., o).reshape(t.shape)
R3 = lambda cs, t: ramp(cs, np.clip(t, 0, 1).ravel()).reshape(*t.shape, 3)
LEAD = '#43196a'
def window(X, Y, out, vein=False):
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
    pane(np.where(dI < 0, np.minimum(dA, -dI) - L * .5, -1), A_, ka + 160, .8, .035); pane(np.minimum(dI, dA) - L * .5, I_, ka + 200, 1., .05); us = ua - np.sign(ua) * .5; pane(np.where((r > top) & (r < .7365), np.minimum(r - top - L * .6, .7365 - r), -1), np.broadcast_to(hexc('#35d6c8'), (*sh, 3)), ka + 240, .9, .02)      # arches with a flame in each, sea-green between them
    ug, kg, sg = cell(15.); zo = (r - .7430) / np.maximum(out - .7430, .02); arch = out - .062 - .035 * (np.abs(ug) * 2) ** 2; mid = .7430 + (out - .7430) * .46; dG = np.minimum(sg - L * .8, r - .7430 - L * .3); od = (kg % 2 == 0)[..., None]
    G1 = np.where(up[..., None], np.where(od, P(['#ffb08a', '#f4569a', '#c21f92'], zo * 2), P(['#ff86b4', '#d8329b', '#8f2aa4'], zo * 2)), np.where(od, P(['#6fe8d8', '#2cb4c4', '#2a7ac0'], zo * 2), P(['#8fd0ff', '#4a86dc', '#4a4ac4'], zo * 2))); G2 = np.where(up[..., None], np.where(od, P(['#b03aa8', '#7a35b8', '#5a2aa0'], zo * 2 - 1), P(['#e0569e', '#a83ab0', '#6a30ae'], zo * 2 - 1)), np.where(od, P(['#3a6ad0', '#6a3ac0', '#a83ab0'], zo * 2 - 1), P(['#5a4ad0', '#8a3ab8', '#d8329b'], zo * 2 - 1)))
    bow = mid + .030 * (np.abs(ug) * 2) ** 2; pane(np.minimum(dG, bow - r - L * .4), G1, kg + 280, .9, .05); pane(np.minimum(np.minimum(dG, r - bow - L * .4), arch - r - L * .4), G2, kg + 340, .8, .05); dh = np.hypot(r - (out - .034), ug * r * D(15.)); pane(np.where(r > .80, .0205 - dh, -1), np.where(od, hexc('#ffe0a0'), np.where(up[..., None], hexc('#ff9ec4'), hexc('#a6fff0'))), kg + 400, 1., .02)
    hb = np.minimum(np.minimum(r - arch - L * .8, out - r - .004), np.where(r > .80, dh - .026, -1)); pane(np.minimum(hb, sg - L * .5), np.where(up[..., None], hexc('#7a2aa6'), hexc('#4a34b8')) * np.ones((*sh, 1)), kg + 460, .55, .02)
    q = smooth(.66, .36, np.hypot(X, (Y - .14) / 1.30)); calm = R3(['#fff2d8', '#ffd9c8', '#f7b6da', '#c99af0'], np.clip((r - .05) / .60, 0, 1)); w_ = q * (.62 * gl + .80 * (1 - gl)); c = mix(c, np.where((gl > .5)[..., None], calm, hexc('#a06fd0') * np.ones((*r.shape, 3))), w_); e = mix(e, calm * .34, w_ * gl)
    if vein:      # light leaves her heart along the leads, in rings that grow fainter
        lit = np.clip((1 - gl) * (.78 * smooth(.62, .16, r) + .62 * np.exp(-((r - .60) / .040) ** 2) + .50 * np.exp(-((r - .86) / .034) ** 2) + .34 * np.exp(-((r - 1.08) / .030) ** 2) + .85 * np.exp(-((r - .740) / .012) ** 2)), 0, 1); hot = R3(['#fff6d6', '#ffe09a', '#ffbe78', '#ff9ea0'], r); c = mix(c, hot, lit); e = mix(e, hot * .52, lit)
    return c, e, al, gl
def paint():
    M = {m: (np.zeros((z, z, 4)), np.zeros((z, z, 3))) for m, z in SZ.items()}
    t, x = axes('wing'); X, Y = (x * .5 + .5) * XW, YT - t * (YT - YB); ph = np.degrees(np.arctan2(Y, X)); c, e, al, gl = window(X, Y, OUT(ph), True); put(M, 'wing', c, al, e)
    t, x = axes('lead'); r = t * 1.25; lit = np.clip(.78 * smooth(.62, .16, r) + .62 * np.exp(-((r - .60) / .040) ** 2) + .50 * np.exp(-((r - .86) / .034) ** 2) + .34 * np.exp(-((r - 1.08) / .030) ** 2) + .80 * np.exp(-((r - .76) / .050) ** 2), 0, 1); hot = R3(['#fff6d6', '#ffe09a', '#ffbe78', '#ff9ea0'], r); put(M, 'lead', mix(np.broadcast_to(hexc(LEAD), hot.shape), hot, lit), 1., hot * .55 * lit[..., None] + hexc('#4a1a6e') * .10)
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
    t, x = axes('brow'); c = R3(['#8a3aa6', '#d070cc', '#ffb4d4', '#fff0e0'], t); put(M, 'brow', c, np.clip(smooth(1., .45, np.abs(x)) * smooth(0, .15, t) * smooth(1., .75, t), 0, 1), c * .22)
    t, x = axes('plume'); ax = np.abs(x); c = R3(['#7a2e9c', '#c24ab4', '#ff8ac0', '#ffc49a', '#fff0c4'], t * .85 + .22 * ax); v = (t * 24 - ax * 2.6) % 1; ba = smooth(.50, .30, np.abs(v - .5) * (1 + .25 * ax)); edge = smooth(1., .86, ax + .10 * np.sin(t * 150)); put(M, 'plume', mix(c, hexc('#fff6e0'), smooth(.55, 1., ax) * .45), np.clip(np.maximum(ba * edge, smooth(.10, .05, ax)), 0, 1), c * (.24 + .40 * ax + .25 * t)[..., None])
    for name, cs, k in (('gowna', ['#ffd9b0', '#ff8fb0', '#e84a9e', '#c4288f', '#ff9ec0'], 3), ('gownc', ['#ffd0c8', '#e08ae0', '#a058d8', '#7a48d0', '#c8a4ff'], 6), ('gownb', ['#e8d0ff', '#8a9cf4', '#36aede', '#2ccabc', '#c4fff0'], 9)):      # petals of the gown: the middle vein and its branches carry the light down
        t, x = axes(name); ax = np.abs(x); d = np.minimum(PchipInterpolator([0, .12, .45, .74, .92, 1], [.70, .74, .95, .88, .46, .03])(t) - ax, (1 - t) * 3.6); v = (t * 4.2 - ax * .80) % 1; vv = np.minimum(v, 1 - v) * 1.74; g = smooth(.055, .10, d) * smooth(.030, .062, ax) * (1 - .75 * smooth(.050, .018, vv)); core = smooth(.04, .34, np.minimum(np.minimum(d, ax), vv)); col = R3(cs, t) * (.82 + .30 * core + .22 * (nz(t, x, 8, 3, k) - .5))[..., None]; col = mix(col, hexc('#fff6e6'), .16 * core ** 1.6 + .16 * smooth(.62, .8, nz(t, x, 5, 2, k + 1))); li = smooth(1., .15, t) * smooth(.05, .12, d) * np.maximum(smooth(.10, .03, ax), .7 * smooth(.6, .1, ax)); lc = mix(np.broadcast_to(hexc(LEAD), col.shape), hexc('#ffe09a'), li); put(M, name, mix(lc, col, g), smooth(0., .045, d) * (1 - g * (.02 + .08 * core)), mix(lc * li[..., None] * .9, col * ((.20 + .20 * core) * (1 + 1.1 * smooth(.65, .0, t)))[..., None], g))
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
al_ = cKDTree(AB); TB = unit3(np.gradient(AB, axis=0)); BL_ = np.linalg.norm(np.diff(AB, axis=0), axis=1).sum(); FW = np.cross(np.gradient(AB, axis=0), V(1, 0, 0)); FW = unit3(FW * np.sign(FW[:, 2:3])); GLT, GLB = 1.230, .70
def m_glassdrop(A, N, q, P):
    """The whole abdomen below the waist: here you look into living glass."""
    m, u, ld = belly(A, P); c = ramp(['#ff4fae', '#d05cf0', '#7a6cf4', '#3fc8e0', '#66ecc8', '#ffe08a'], np.clip((np.floor(u * 8.) + .5) / 8. * .75 + .25 * u, 0, 1)); return m * ld, c * (.80 + .35 * np.sin(np.pi * ((u * 8.) % 1)))[:, None], .70
def belly(A, P):
    d, j = al_.query(A, workers=-1); u = j / (len(AB) - 1.); an = np.arctan2(A[:, 0], np.maximum(-1, (A - AB[j]) @ V(0, 0, 1))); m = smooth(.190, .170, d) * smooth(GLT + .010, GLT - .010, A[:, 1] + .010 * np.cos(an * 8)) * (np.linalg.norm(P - AB[j], axis=1) < AR[j] + .014)
    dv = (A - AB[j]); u = np.clip(u + (dv * TB[j]).sum(1) / BL_, 0, 1); rw = u * 8. + .16 * np.cos(an * 6); w_ = np.minimum(rw % 1, 1 - rw % 1) / 8. * BL_; sh = np.abs(((an / TAU * 6 + .5) % 1) - .5) * TAU / 6 * np.maximum(AR[j], .010); return m, np.clip(rw / 8., 0, .999), smooth(.0030, .0062, np.minimum(w_, np.where(u > .86, 1., TAU / 12 * AR[j] - sh)))
def m_lead(A, N, q, P): m, u, ld = belly(A, P); return m, '#32104a', 0.
def m_toes(A, N, q, P):
    m = np.zeros(len(A))
    for l in LG: w_, t_ = l[2], l[3]; X = t_ - w_; u = np.clip(((A - w_) @ X) / (X @ X), -.6, 1); d = np.linalg.norm(A - (w_ + X * u[:, None]), axis=1); m = np.maximum(m, smooth(.046, .036, d) * smooth(-.30, -.05, u))
    return m, '#3e1a66', .02
def m_brow(A, N, q, P): d = HP + HN * .05 - P; r = np.linalg.norm(d, axis=1); return smooth(.17, .02, r) ** 1.3 * np.clip((N * d).sum(1) / r + .35, 0, 1) * .55, '#ff9ed2', .40      # the light of the source on her forehead
def m_hood(A, N, q, P): return smooth(.40, .36, np.linalg.norm(q, axis=1)) * smooth(-.24, -.20, q[:, 1]), ramp(['#e9a0d4', '#b06ad8', '#7a3aae'], np.clip((.10 - q[:, 2]) / .24, 0, 1)), .10
def m_velvet(A, N, q, P): return np.ones(len(A)), ramp(['#fff0e2', '#ffd9e0', '#ecb4e2', '#b684da', '#8454b4'], tone(P)), .08
def m_rim(A, N, q, P): return smooth(.30, -.25, N @ V(.10, .10, .98)) * .85, '#ffd2f0', .75
def m_window(A, N, q, P):
    """The colours of the window shine on the velvet of breast, back, hood and legs."""
    c = 0; g = 0
    for a in np.arange(7) / 7. * TAU: X, Y = P[:, 0] * 2.3 + .22 * P[:, 2] + .085 * np.cos(a), (P[:, 1] - CC[1]) * 1.25 + .10 + .085 * np.sin(a); c_, e_2, al, gl = window(X[:, None], Y[:, None], np.full((len(P), 1), .985)); c = c + c_[:, 0] * gl; g = g + gl[:, 0]
    return smooth(.5, 3.5, g) * .85 * smooth(1.40, 1.50, P[:, 1]) * smooth(.20, .15, np.abs(P[:, 0])) * smooth(1.93, 1.84, P[:, 1]), c / np.maximum(g, .05)[:, None], .26

def m_eye(A, N, q, P):
    x, y = eyexy(A); return smooth(.085, .055, rimd(x, y)) * .92 * (np.linalg.norm(q, axis=1) < .40) * smooth(-.02, .02, q[:, 2]), '#2e1c44', .0
_G = [HP, V(.045, 1.690, .150), V(.085, 1.690, .080), V(.075, 1.680, .0), V(.045, 1.675, -.07)], [HP, V(.040, 1.610, .150), V(.075, 1.590, .08), V(.065, 1.590, .0), V(.04, 1.61, -.06)], [HP, V(0, 1.58, .17), V(0, 1.50, .13), V(0, 1.42, .08), V(0, 1.36, .12)], [V(.045, 1.690, .150)] + [q + V(0, .012, .022) for q in LG[0]], [V(.075, 1.590, .08)] + [q + V(.010, 0, .022) for q in LG[1]]
VN = []; VF = []
for k, g_ in enumerate(_G):
    c = catmull(g_, 120)
    for _ in range(5): g0 = grads(K.base, c); c = c - g0 * field(K.base, c)[:, None]
    VN.append(c); VF.append(np.linspace(1., .55, 120) if k < 3 else np.interp(np.linspace(0, 1, 120), [0, .50, .66, 1], [.75, .60, 0, 0]))
VT = cKDTree(np.vstack(VN)); VF = np.concatenate(VF)
def m_veins(A, N, q, P):
    """Light runs from her heart to the roots of the wings, down to the gown and along the arms."""
    d, j = VT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]], workers=-1); return np.clip((np.exp(-(d / .0034) ** 2) + .14 * np.exp(-(d / .010) ** 2)) * VF[j], 0, 1) * (P[:, 1] < 1.80), '#ffe2a0', 1.0
WF = PchipInterpolator([-.18, -.145, -.115, -.085, -.050, -.010, .03, .08, .13], [0., .022, .056, .086, .112, .124, .122, .104, .074])
def m_face(A, N, q, P):
    """Velvet, not a mask: cream only along the ridge and the chin, then rose, then lilac, and so into the coat."""
    return smooth(.24, .08, np.linalg.norm(q - V(0, -.045, .125), axis=1) + .05 * (noise3(P, 40., 2) - .5)), '#ffeede', .03
LIP = [tuple((K.hit(h(0, np.interp(a, [0, 12, 26, 40], [-.0625, -.0655, -.0630, -.0580]), .110), V(np.sin(D(a)), 0, np.cos(D(a))), .4)[0] - K.hc) / H) for a in np.linspace(.5, 25, 9)]; LT = cKDTree(catmull(LIP, 200))
def m_lip(A, N, q, P): d, j = LT.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); return .95 * np.exp(-(d / .0034) ** 2) * (1 - .4 * j / 199.) * smooth(199, 160, j), '#5e3a58', 0.
eq = lambda x, y: tuple((ep + (K.dec[0]['u'] * x + K.dec[0]['v'] * y) * K.dec[0]['z'] - K.hc) / H)
K.coat('#5a2478', '#7a3496', '#9a4aac', 'fur', .022, .22, tone=.06, gap=.06, nose=None, mouthc='#f3cfd8', marks=[
    K.m_fade('#9a4ab0', 1.95, 1.60) if hasattr(K, 'm_fade') and False else m_velvet, m_toes, m_lead, m_glassdrop, m_face, m_eye,
    K.m_head('#7a3a9a', (0, -.018, .2060), (.0190, .0135, .0160), .10), K.m_line('#5e3a58', [(0, -.032, .206), (0, -.046, .205), (0, -.060, .200)], .0030, head=True, taper=False), m_rim])
# ================================================================ the pose: she opens all four wings, very slowly, so that the old man can see every colour. One hand leads the river
K.pose = dict(chest=[D(-3), .06, D(6)], neck=[D(3), .10, D(-3)], head=[D(3), .20, D(-9)], waR=[0, D(-4), 0], waL=[0, D(3), 0], wbR=[0, D(-4), 0], wbL=[0, D(3), 0], anaR=[.02, 0, -.04], anaL=[-.02, .05, .03], tail0=[D(2), 0, D(-6)], tail1=[D(-2), .05, D(-7)], tail2=[0, 0, D(-2)], tail3=[D(-6), .08, D(14)], baR=[0, 0, D(3)], baL=[0, 0, D(-2)], veil0aL=[D(2), 0, D(3)], veil1aR=[D(-2), 0, D(2)])
from fairykit import follow; follow(K)      # the fur bends with the skin
from wonder import wonder
wonder(K, sky='facets', window=[m_glassdrop], colors=['#4a1a6e', '#d8329b', '#ffd9a0'], heart=tuple(HP), trace='light', power=tuple(HP + HN * .06), reach=.24)
K.save(tris=40000)
