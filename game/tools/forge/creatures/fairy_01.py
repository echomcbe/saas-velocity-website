"""FAIRY 1, leader. LAPELUNE, the Midsummer Dancer (lapin = rabbit, lune = moon).
One idea: hares really do rise tall and dance in dusk meadows, on the very grass where fairy rings of mushrooms grow; she is that dance. Where she stops to listen, a ring grows up behind her like a
rising moon, and whoever steps into it keeps dancing. Graceful, calm, clever and a little dangerous.
Real animal: the hare: tall broad ears (stretched, the last third runs out into a ribbon), long hind legs on long flat feet, forepaws held close to the chest, split lip, whiskers, white scut.
Habitat: fairy-ring mushrooms (the poisonous kind) and meadow blossom. The gown is a hanging fuchsia bloom, the ruff an opening peony; both grow out of the fur.
Her ring: her tail. Out of the white scut grows a twisted mushroom root that winds outwards into a full round behind her; toadstools swell and shrink along it like the moon through its phases.
Shape motif: the petal curve, all wound the same way round. Colour: 60 moon white, 30 rose to lilac to plum, 10 gold (light under the mushrooms, moon mark, claws)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
K = Beast('fairy_01'); GLOW = '#ffb3d0'; b = K.b; B = b.bone; TAU = 2 * np.pi; D = np.radians
GP = (('#eedbe8', '#fdf3f7', '#ffe6ee', '#ffffff', '#ffffff'), ('#fbe3ec', '#fbc9da', '#f194b8', '#ffeef4', '#fff0f3'), ('#e88fb5', '#df6ea6', '#b94a9b', '#ffc6de', '#ffdcea'), ('#b354a0', '#9a45a4', '#64318f', '#e29be0', '#f0bfe8'), ('#7a3a9a', '#54287f', '#2c1650', '#b97fd6', '#c993e0')); hx = lambda c: '#%02x%02x%02x' % tuple(int(q) for q in c); rgb_ = lambda c: V(*[int(c[i:i + 2], 16) for i in (1, 3, 5)])
for i in range(13): q = i / 3; j = min(3, int(q)); c = [hx(lerp(rgb_(GP[j][k]), rgb_(GP[j + 1][k]), q - j)) for k in range(5)]; K.pal(f'gown{i}', c[:3], rib=c[3], rim=c[4], rimw=.055)  # thirteen steps from fur white to night plum
K.pal('ruffA', ['#ffffff', '#fff4f8', '#ffc9dd'], rib='#ffffff', rimw=.10); K.pal('ruffB', ['#fbd3e2', '#ee86b2', '#b04a9c'], rib='#ffe6f0', rim='#ffe4f0', rimw=.07); K.pal('ruffC', ['#fdf0f5', '#fbd3e2', '#e58bb8'], rib='#ffffff', rim='#fff0f5', rimw=.07)
K.pal('cuff', ['#f7c4d8', '#fbdfe9', '#ffffff'], rib='#ffffff', rimw=.09); K.pal('fur', ['#f3eaf4', '#ffffff', '#ffffff']); K.pal('blush', ['#f7eef8', '#fdeaf2', '#f3a5c4']); K.pal('claw', ['#c98a34', '#ffe09a']); K.pal('lash', ['#2a0f33', '#4a1a55']); K.pal('whisk', ['#fff6fb', '#e8c9e6'])
K.pal('root', ['#cdb6e6', '#fff0d2', '#cdb6e6', '#fff0d2', '#cdb6e6'], glow=.10); K.pal('stem', ['#d9c3ea', '#fff6ea'], glow=(.0, .25)); K.pal('cap', ['#ffcf6a', '#ffd987', '#fff1dc', '#e8638f', '#cf3f78', '#a02a66'], glow=(.85, .0)); K.pal('wart', ['#fff3e0'], glow=.10); K.pal('drift', ['#b9489f', '#f27fae', '#ffd3e4'], rib='#ffe6f0', rimw=.08, glow=(.04, .30)); K.pal('bloom', ['#ff9cc4', '#ffd0e2', '#fff4f8'], rib='#ff86b4', rimw=.08, glow=(.55, .22)); K.pal('heart', ['#ffc24a', '#ffe9a8'], glow=.8)
# ---------------------------------------------------------------- body: a hare risen tall: narrow deep chest, strong haunches, long flat feet
K.S, K.L, K.H = 1.40, .3, 1.02; H = K.H; K.hc = V(0, 1.565, .165); h = K.h; K.alive = .05; K.shade = (.80, .62, .76)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .76, -.06]); B('spine', 'hips', [0, .92, -.03]); B('chest', 'spine', [0, 1.06, .01]); B('neck', 'chest', [0, 1.25, .050]); B('head', 'neck', h(0, -.12, -.06)); B('jaw', 'head', h(0, -.12, .02)); K.nk = [V(0, 1.25, .050), K.hc]; K.nb = K.nk[0]
b.ell('hips', [0, .72, -.105], [.170, .175, .190], .08); b.cap('spine', [0, .82, -.06], [0, 1.04, .010], .148, .134, .08); b.ell('chest', [0, 1.130, .048], [.132, .160, .158], .08, rot(-12)); b.cap('neck', [0, 1.24, .050], h(0, -.08, -.07), .108, .104, .07)
LEG = [(.110, .72, -.10), (.190, .450, .190), (.142, .078, -.175), (.148, .040, .075)]; ARM = [(.095, 1.175, .075), (.128, .985, .040), (.066, 1.055, .255)]
K.limb('b', 'hips', LEG, [.125, .086, .038, .035], None, bulge=(1.0, 1.0, 0)); K.limb('f', 'chest', ARM, [.050, .044, .024], None, bulge=(1.15, 1.10)); K.pair('fc', 'fb', ARM[-1])
b.ell('baR', [.180, .575, .020], [.124, .205, .262], .07, rot(36, 8, 0)); b.ell('bbR', [.172, .325, .070], [.046, .130, .062], .05, rot(44)); b.cap('bbR', V(.158, .24, -.035), V(.141, .105, -.190), .017, .015, .035); x, y, z = LEG[2]; b.ell('bcR', [x, .070, z - .002], [.036, .050, .044], .03); b.ell('bcR', [x + .003, .036, z + .235], [.046, .036, .115], .03)  # heel and the long flat sole
for i in range(4): a = (i - 1.5) / 1.5; p = V(x + .004 + a * .032, .027, z + .392 - .022 * abs(a) ** 1.5); b.cap('bcR', V(x + .004 + a * .025, .034, z + .285), p, .0225, .0180, .006); K.claws.append(('bcR', p + V(a * .003, -.002, .014), V(a * .20, -.10, 1.), 1.0))
wr = V(*ARM[-1]); pd = unit(V(-.06, -.90, .45)); R = align(pd); b.ell('fcR', wr + pd * .034, [.026, .052, .022], .025, R)
for i in range(4): a = (i - 1.5) / 1.5; p = wr + pd * (.098 - .012 * a * a) + R[:, 0] * a * .020; b.cap('fcR', wr + pd * .056 + R[:, 0] * a * .015, p, .0135, .0105, .005); K.claws.append(('fcR', p + pd * .007, pd, .52))
K.pair('sk', 'hips', (.10, .98, -.04)); B('train', 'hips', [0, .98, -.10]); B('tail0', 'hips', [0, .80, -.26]); RC = V(-.10, .84, -.58); B('ring', 'tail0', [0, .80, -.34])
# ---------------------------------------------------------------- head: slim hare wedge, soft bridge, high cheeks, small split muzzle
c_, e_ = K._c, K._e; e_('head', (0, .040, -.035), (.156, .160, .205), .06); e_('head', (0, .060, .085), (.108, .092, .125), .07); c_('head', (0, .034, .13), (0, -.036, .295), .076, .052, .06); e_('head', (.090, -.062, .085), (.080, .080, .120), .06); e_('head', (.029, -.064, .295), (.040, .036, .052), .030); e_('head', (0, -.033, .345), (.019, .013, .015), .012); e_('jaw', (0, -.110, .145), (.056, .036, .125), .05)
b.cut('head', h(.158, .036, .205), np.array([.050, .050, .080]) * H, .070 * H)  # the socket: gives the eye a brow above and a cheekbone below
K.nz = .34; b.cut('head', h(0, -.074, .345), np.array([.0025, .024, .018]) * H, .010 * H); K.mouth(-.101, .22, .40, .0030, .062, 4., bow=-.012); my_ = K.my; K.my = lambda P: my_(np.c_[np.clip(P[:, 0], -.095 * H, .095 * H), P[:, 1:]]); K.nos = []
# ---------------------------------------------------------------- ears: broad and upright from the skull, soft hollow inside; the last third folds over and runs back as a ribbon
NE = 11; al = 'abcdefghijklm'; EP = [(.056, 1.705, 0.130), (.078, 1.880, 0.130), (.112, 2.080, 0.113), (.155, 2.280, 0.070), (.212, 2.460, 0.000), (.300, 2.575, -0.095), (.390, 2.590, -0.220), (.455, 2.515, -0.355), (.500, 2.400, -0.490), (.545, 2.290, -0.640), (.600, 2.230, -0.805), (.665, 2.240, -0.970), (.720, 2.300, -1.095)]
EC = catmull([V(*p) for p in EP], NE * 3 + 1); et = np.linspace(0, 1, len(EC)); ER = PchipInterpolator([0, .05, .19, .31, .42, .54, .70, .84, .93, 1], [.042, .056, .098, .086, .058, .044, .046, .050, .035, .004])(et); ET = unit3(np.gradient(EC, axis=0))
W0 = V(1, 0, -.22); W0 = unit3(W0 - ET * (ET @ W0)[:, None]); E0 = np.cross(W0, ET); tw = .55 * smooth(.50, .95, et); EN = E0 * np.cos(tw)[:, None] + np.cross(ET, E0) * np.sin(tw)[:, None]; EF = np.interp(et, [0, .08, .3, .5, 1], [.62, .38, .23, .24, .27]); par = 'head'
for i in range(NE): K.pair('ea' + al[i], par, EC[i * 3]); par = 'ea' + al[i]
eb = lambda i: 'ea' + al[min(NE - 1, i // 3)] + 'R'
for i in range(len(EC) - 1): b.slab(eb(i), EC[i], EC[i + 1], ER[i], ER[i + 1], EN[i], EF[i], .030 if i == 0 else .004)
cu = smooth(.03, .12, et) * smooth(.50, .32, et)
for i in range(2, 20): b.slab(eb(i), EC[i] + EN[i] * ER[i] * EF[i] * 1.05, EC[i + 1] + EN[i + 1] * ER[i + 1] * EF[i + 1] * 1.05, ER[i] * .74 * cu[i] + .001, ER[i + 1] * .74 * cu[i + 1] + .001, EN[i], .25, .012, -1)
EYES['moon'] = [(-1.00, -.10), (-.76, .32), (-.22, .60), (.45, .64), (1.20, .48), (.98, .00), (.52, -.42), (-.10, -.56), (-.68, -.42)]
import hero; ep0 = hero.eye_paint
def eye_moon(x, y, shape, **k):
    """The usual painted eye, but the light in it is a crescent moon and one star."""
    c, e = ep0(x, y, shape, spark=0., **k); ix, iy, ir = k['iris']; u, v = (x - ix) / ir, (y - iy) / ir; m = np.maximum(smooth(.30, .27, np.hypot(u + .30, v - .30)) * smooth(.22, .25, np.hypot(u + .20, v - .23)), smooth(.085, .065, np.hypot(u - .30, v + .36))) * (c[..., 3] > .9); c[..., :3] = mix(c[..., :3], V(1, 1, 1), m); return c, mix(e, V(1, 1, 1), m)
hero.eye_paint = eye_moon; eyes0 = K._eyes
def eyes_up(iris, one, **k):
    """Lifts the outer top of the drawn eye by the few millimetres the brow bulges there, so the whole iris shows."""
    q = eyes0(iris, one, **k); X, Y = [a.ravel() for a in np.meshgrid(np.linspace(-1.5, 1.5, 49), np.linspace(-1.1, 1.1, 37))]; up = .0042 * smooth(.12, .40, Y) * smooth(1.05, .72, Y) * smooth(-.15, .45, X) * smooth(1.5, 1.2, X); up = up + .0032 * smooth(-.6, -.85, X) * smooth(-1.35, -1.1, X) * smooth(-.3, .0, Y); q['v'] = q['v'] + np.concatenate([up[:, None] * K.dec[0]['d'] * V(m, 1, 1) for m in (1, -1)]); return q
K._eyes = eyes_up
EA, EL, EZ, ET_ = (.120, .034, .150), (.74, .03, .67), .107, 5
ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); eu, ev = eu * np.cos(D(ET_)) + ev * np.sin(D(ET_)), ev * np.cos(D(ET_)) - eu * np.sin(D(ET_)); EZ_ = EZ * H
for x, y, dp, ru, rv, k in ((-1.02, .06, .0110, .022, .046, .022),):  # carve the socket so that no bone or bridge covers the eye
    q = K.drop(b.arrays(), [h(*EA) + (eu * x + ev * y) * EZ_], ed)[0]; b.ell('head', q + ed * (.022 - dp), [ru, rv, .022], k, np.stack([eu, ev, ed], 1), -1)
K.look('moon', at=EA, look=EL, size=EZ, top='#4a1690', low='#dd94f4', tilt=ET_, slit=.50, tall=.60, lid=.006, iris=(.06, .02, .68), lash='#2a0f33', pupil='#160820', glow=.30); K.freeze()
def face(pts):
    """Head points dropped onto the skin, for painted lines."""
    o = []
    for x, y, z in pts: p, n = K.hit(h(0, y * .2, 0), V(x, y * .8, z), .6 * H); o.append(tuple((p - K.hc) / H))
    return o
ey = K.dec[-1]; ey['paint']['edge'] = .09; eyep = lambda x, y: K.drop(K.base, [ey['o'] + (ey['u'] * x + ey['v'] * y) * ey['z']], ey['d'])[0]
for x, y, L, up in ((.80, .60, .042, .55), (1.00, .55, .060, .36), (1.18, .47, .076, .18)): p = eyep(x, y); d = unit(ey['u'] + ey['v'] * up - ey['d'] * .25); K.hard2([p - d * .006, p + d * L * .5 - ey['v'] * .004 + ey['d'] * .004, p + d * L + ey['v'] * L * .22], [.0048, .0040, .0005], 'lash', 'head', n=10, seg=7)
for y, z, L, dy in ((-.054, .295, .20, .10), (-.068, .285, .23, -.12), (-.082, .275, .19, -.36)): p, n = K.hit(h(0, y, z), V(1, 0, .25), .2); d = unit(V(1, dy, .10)); L *= H; K.hard2([p - d * .008, p + d * L * .4 + V(0, .012, 0), p + d * L * .8 + V(0, .004, -.02), p + d * L + V(0, -.012, -.04)], [.0024, .0019, .0012, .0004], 'whisk', 'head', n=12, seg=5)
# ---------------------------------------------------------------- petals
PW = dict(petal=([0, .18, .52, .78, .92, 1], [.42, .70, 1., .84, .46, .0]), long=([0, .15, .45, .75, .92, 1], [.50, .74, 1., .80, .40, .0]))
def grid(P, N, t, x, pal, bone, th=.0035, mirror=False):
    """Closed two-sided sheet from a grid of points [along, across]."""
    m, n = t.shape; o = N * (th * (1.08 - np.abs(x)))[..., None]; v = np.concatenate([(P + o).reshape(-1, 3), (P - o).reshape(-1, 3)]); i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ N[0, 0] > 0 else f[:, ::-1]; f = np.concatenate([f, f[:, ::-1] + m * n])
    K.parts.append(((v, f, np.c_[np.tile(t.ravel(), 2) + 2 * K.T(pal), np.tile(np.abs(x).ravel(), 2)]), 8, bone, mirror))
def petal(C, n, w, pal, bone, shape='petal', cup=.30, twist=0., curl=.0, m=14, q=9, mirror=False, th=.0035):
    """Curved petal along the points C, facing n. cup: edges rise towards n, curl: the last third rolls back."""
    C = catmull([V(*p) for p in C], m); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, m); nn = unit3(np.asarray(n, float) - T * (T @ np.asarray(n, float))[:, None]); sd = np.cross(T, nn); a = twist * t; nn, sd = nn * np.cos(a)[:, None] + sd * np.sin(a)[:, None], sd * np.cos(a)[:, None] - nn * np.sin(a)[:, None]
    W = PchipInterpolator(*PW[shape])(t) * w; X = np.linspace(-1, 1, q); cp = cup * (1 - 1.5 * smooth(.55, 1, t) * (curl > 0)); P = C[:, None] + sd[:, None] * (W[:, None] * X[None])[..., None] + nn[:, None] * ((cp * W)[:, None] * (X ** 2 - .35)[None] - .10 * W[:, None] * np.exp(-(X / .16) ** 2)[None])[..., None]; N = nn[:, None] - sd[:, None] * (2 * cp[:, None] * X[None])[..., None]
    grid(P, unit3(N), np.tile(t[:, None], (1, q)), np.tile(X, (m, 1)), pal, bone, th, mirror)
Y0, R0 = 1.030, .125; FR = 18; fall = lambda a: .5 - .5 * np.cos(a - D(FR))  # the hem is lifted a little to one side of the front, where she steps
def bell(a, s, off=0.):
    """The gown: over the round haunches, in under them, then out to the hem; the back runs out into a train that drifts to one side."""
    c = fall(a); L = lerp(.84, 1.13, c ** .9); F = lerp(.36, .43, c); bk = smooth(.0, -1., np.cos(a)); r = R0 + F * (.50 * np.sin(np.pi / 2 * np.clip(s * 1.9, 0, 1)) + .50 * np.abs(s) ** 3.2) + .055 * np.exp(-((s - .46) / .20) ** 2) * np.abs(np.sin(a)) + off
    return np.stack([np.sin(a) * r * .96 + bk * .16 * np.abs(s) ** 3, Y0 + .11 * bk - L * (s - .05 * np.abs(s) ** 5), -.045 + np.cos(a) * r * 1.02 - bk * .50 * np.abs(s) ** 2.6], -1)
def gown(a0, s0, ds, w, pal, swirl, off, flick, m=12, q=7):
    t = np.linspace(0, 1, m)[:, None]; X = np.linspace(-1, 1, q)[None]; W = PchipInterpolator(*PW['long'])(t) * w; S = s0 + ds * t; rad_ = np.linalg.norm((bell(a0, S[:, 0]) - bell(a0 + np.pi, S[:, 0]))[:, ::2], axis=1)[:, None] / 2
    G = lambda a, tt: bell(a, s0 + ds * tt, (off + X * .008 + .010 * tt) * smooth(0, .3, tt) + flick * tt ** 4 - .10 * W * np.exp(-(X / .16) ** 2) + .10 * W * X ** 2)
    a = a0 + swirl * (t ** 1.3 - .5) + X * W / rad_; t2 = t * np.ones_like(X); P = G(a, t2); N = unit3(np.cross(G(a + .01, t2) - G(a - .01, t2), G(a, t2 + .01) - G(a, t2 - .01))); k = q // 2; N = N if N[3, k] @ (P[3, k] - bell(a0 + np.pi, np.array(s0))) > 0 else -N; grid(P, N, t2, X * np.ones_like(t), pal, 'train' if np.cos(a0) < -.75 else 'skR' if np.sin(a0) > 0 else 'skL', .004)
for r, (s0, ds, n, w, sw, op) in enumerate(((.66, .35, 17, .106, .16, 112), (.48, .35, 16, .102, .17, 88), (.31, .34, 15, .096, .19, 0), (.15, .31, 14, .086, .22, 0), (.0, .29, 13, .072, .26, 0))):  # the lower rows open in front, over the haunches
    for i in range(n):
        a = (i + .5 * (r % 2)) / n * TAU; sh = (3.4 if r != 2 else 6.) * smooth((.35, .35, .10, .35, .35)[r], (1., 1., .62, 1., 1.)[r], np.cos(a - D(8)))
        if np.degrees(min(a, TAU - a)) >= op: gown(a, s0, ds * (lerp((.60, .74)[i % 2], 1., smooth(.85, .05, np.cos(a))) if r == 2 else 1.), w * lerp(.90, 1.18, fall(a)), f'gown{int(np.clip(round((4 - r) * 3 - sh * (r < 4)), 0, 12))}', sw, .006 * r, (.045, .030, .026, .022, .018)[r])
# ruff: a peony opening round the neck, standing up behind the head
for pal, n, L, w, r0, y, up_f, up_b, k, pz in (('ruffC', 13, .315, .092, .108, 1.250, -.26, -.20, 0., .052), ('ruffB', 11, .275, .088, .098, 1.298, -.15, .20, .5, .072), ('ruffA', 11, .195, .070, .092, 1.345, -.07, .15, 0., .086)):
    for i in range(n):
        a = (i + k) / n * TAU; d = V(np.sin(a), 0, np.cos(a)); tn = V(np.cos(a), 0, -np.sin(a)); c = .5 - .5 * np.cos(a); u = lerp(up_f, up_b, c); L_ = L * lerp(.90, 1.10, c); p = V(0, y, pz) + d * r0; ot = .74 if pal == 'ruffC' else .96
        if pal == 'ruffC' and c < .16: continue
        petal([p - V(0, .02, 0), p + d * L_ * .30 + V(0, .045 + u * .20, 0), p + d * L_ * (ot * .70) + V(0, .045 + u * .62, 0) + tn * .018, p + d * L_ * ot + V(0, u + .010, 0) + tn * .050], V(0, 1, 0) + d * .3, w, pal, 'chest' if pal != 'ruffA' else 'neck', cup=.30, curl=.2, m=11, q=7)
# ---------------------------------------------------------------- fur: forelock, cheeks, chest, scut
def furleaf(p, n, d, L, w, bone, lf=.10, pal='fur', hug=.45): d = unit(V(*d)); d = unit(d - n * (d @ n) * hug); petal([p - n * .012 - d * .02, p + d * L * .35 + n * L * lf, p + d * L * .70 + n * L * lf * 1.1, p + d * L + n * L * lf * 1.6], n, w, pal, bone, cup=-.30, m=10, q=7, mirror=True, th=.005)
for y, z, d, L, w, lf in ((-.030, -.060, (.34, -.02, -1.), .16, .052, .05), (-.072, -.030, (.38, -.26, -1.), .20, .056, .06), (-.112, .008, (.36, -.52, -.90), .20, .054, .06), (-.142, .050, (.28, -.80, -.65), .16, .046, .05)): p, n = K.hit(h(.02, y, z), V(1, -.1, 0)); furleaf(p, n, d, L * H, w * H, 'head', lf)  # cheek fur, layered like a wing
for u, L, w in ((-.80, .11, .0085), (-.58, .16, .0095), (-.36, .20, .0105), (-.13, .235, .011), (.13, .225, .011), (.36, .195, .0105), (.58, .155, .0095), (.80, .105, .0085)):  # fur roots: fine locks run from the skull up into each ear
    q = EC[3] + np.cross(ET[3], EN[3]) * u * ER[3] * 1.15; p, n = K.hit(q - ET[3] * .060 - EN[3] * .02, EN[3] + ET[3] * .2, .2); T = unit(ET[3] - np.cross(ET[3], EN[3]) * u * .10); petal([p - n * .016 - T * .030, p + T * L * .4 + n * .008, p + T * L * .75 + n * .006, p + T * L + n * .004], n, w, 'fur', 'eaaR', shape='long', cup=.25, m=8, q=5, mirror=True, th=.003)
for y, xs, L, w in ((1.235, (-.070, 0, .070), .150, .050), (1.170, (-.104, -.036, .036, .104), .160, .050), (1.095, (-.074, 0, .074), .160, .050)):  # the white chest bib between the forepaws
    for x in xs: p, n = K.hit(V(x * .5, y, .02), V(x * 6, 0, 1)); petal([p - n * .014 + V(0, .02, 0), p + n * .016 + V(x * .10, -L * .36, 0), p + n * .020 + V(x * .22, -L * .72, 0), p + n * .022 + V(x * .30, -L, .006)], n, w, 'fur', 'chest', cup=-.30, m=9, q=7, th=.005)
T0 = V(0, .800, -.375); b.ell('tail0', T0, [.100, .108, .092], .03); b.cap('tail0', V(0, .80, -.20), T0, .07, .08, .05)
for k_, (el_, n_, r_) in enumerate(((-.85, 2, .046), (-.25, 3, .052), (.35, 4, .054), (.90, 3, .052), (1.45, 1, .056))):  # a lobed cotton puff, fuller and lifted at the top
    for j in range(n_): a = np.pi * (j + .5 * (k_ % 2)) / max(1, n_ - .5); d = V(np.sin(a) * np.cos(el_), np.sin(el_), -np.cos(a) * np.cos(el_)); b.ell('tail0', T0 + d * V(.082, .094, .080) + V(0, .010, -.008) * k_, V(r_, r_ * 1.15, r_), .034, rot(-25))
for d_, L in (((.35, -.75, -.60), .15), ((.75, -.60, -.45), .14), ((.95, -.35, -.10), .13)): p, n = K.hit(V(.180, .50, -.02), V(*d_), .4); furleaf(p, n, (.10, -.75, -.75), L, .036, 'baR', .05, hug=.7)  # breeches behind the haunch
for t, L in ((.02, .11), (.30, .10), (.56, .08)): o = lerp(V(*ARM[1]), V(*ARM[2]), t); p, n = K.hit(o, V(1, -.35, -.1), .3); furleaf(p, n, (.10, -.55, -1.), L, .030, 'fbR', .05, hug=.7)  # elbow feathering
K.claw(.8)
# ---------------------------------------------------------------- her ring, rooted in the grass behind her
RR, RT = .78, rot(0, 20, 0) @ rot(-10, 0, 0); FW = RT @ V(0, 0, 1); rad = lambda a: RT @ V(np.sin(a), np.cos(a), 0); tan = lambda a: RT @ V(np.cos(a), -np.sin(a), 0); A0_, A1_ = D(-175), D(338); VR = PchipInterpolator(np.array([-175, -120, -60, 0, 45, 338]) , [.19, .31, .51, .72, RR, RR * .985])
def ring(a, off=0.): p = RC + rad(a) * (float(VR(np.degrees(a))) + off); k = smooth(D(-60), A0_, a); return p + (T0 + V(0, .0, -.03) - (RC + rad(A0_) * float(VR(-175)))) * k ** 1.5 + V(0, 0, -.62) * k ** 2 * (1 - k)
def tube(C, r, t, pal, bone, seg=7):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(FW, (n, 1)))); X = np.cross(T, O); a = np.arange(seg) / seg * TAU; v = (C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * np.asarray(r).reshape(-1, 1, 1)).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; p, q, s, u = i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg; f = np.concatenate([np.c_[p, q, s], np.c_[q, u, s]]); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ (v[f[0]].mean(0) - C[0]) > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(t, seg) + 2 * K.T(pal), np.zeros(n * seg)]), 8, bone, False))
aa = np.linspace(A0_, A1_, 210); big = lambda a: (.5 + .5 * np.cos(a - D(92))) ** 1.1  # largest low on the right, smallest high on the left, like the moon's phases
AX = np.array([ring(a) for a in aa]); AT = unit3(np.gradient(AX, axis=0)); AO = unit3(np.cross(AT, np.tile(FW, (len(aa), 1)))); AB = np.cross(AT, AO); u_ = np.linspace(0, 1, len(aa)); th_ = np.interp(u_, [0, .12, .45, .85, 1], [.032, .023, .016, .010, .002])
for s in (0, 1): ph = u_ * 118 + s * np.pi; tube(AX + (AO * np.cos(ph)[:, None] + AB * np.sin(ph)[:, None]) * (th_ * .62)[:, None], th_ * .66, .5 + .5 * np.sin(u_ * 26 + s * 2), 'root', 'ring')
def lathe(p, R, prof, ts, pal, bone, seg=16):
    n = len(prof); a = np.arange(seg) / seg * TAU; v = np.concatenate([p + (R[:, :1] * np.cos(a) * r + R[:, 1:2] * y + R[:, 2:] * np.sin(a) * r).T for r, y in prof]); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; k = (j + 1) % seg; A, Bq, C_, D_ = i * seg + j, i * seg + k, (i + 1) * seg + j, (i + 1) * seg + k; f = np.concatenate([np.c_[A, Bq, C_], np.c_[Bq, D_, C_]]); m = (n - 2) * seg; c = np.cross(v[f[m, 1]] - v[f[m, 0]], v[f[m, 2]] - v[f[m, 0]]); f = f if c @ R[:, 1] > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(ts, seg) + 2 * K.T(pal), np.zeros(n * seg)]), 8, bone, False))
def mushroom(p, d, s, bone, seed=0):
    R = align(unit(d)); up = R[:, 1]; lathe(p - up * .15 * s, R, [(.30 * s, 0), (.20 * s, .30 * s), (.15 * s, .75 * s), (.17 * s, 1.18 * s)], [0, .3, .7, 1.], 'stem', bone, 10); c = p + up * .92 * s
    prof = [(.14, .05), (.60, -.03), (.96, -.13), (1.03, -.08), (.99, .10), (.84, .33), (.58, .51), (.28, .61), (.001, .64)]; lathe(c, R, [(r * .80 * s, y * .95 * s) for r, y in prof], [0, .14, .33, .42, .56, .68, .8, .92, 1.], 'cap', bone, 18)
    for r, y, n, o in ((.90, .25, 6, seed), (.52, .54, 4, seed + .5), (.0, .64, 1, 0)):
        for i in range(n):
            a = i / n * TAU + o; q = R[:, 0] * np.cos(a) + R[:, 2] * np.sin(a); nn = unit(q * r * 1.1 + up * (.35 + y)); w = (.125 if n > 4 else .115) * s * (1 + .2 * np.sin(i * 2.4 + seed)); lathe(c + (q * r * .78 + up * y * .93) * s, align(nn), [(w, -.02 * s), (w * .82, .045 * s), (w * .40, .070 * s), (.0005, .075 * s)], [0, .3, .7, 1], 'wart', bone, 8)
N_ = 14
for i in range(N_):
    a = lerp(D(2), D(322), i / (N_ - 1)); s = lerp(.042, .140, big(a)) * (.80, 1., .88)[i % 3]; rd, tn = rad(a), tan(a); mushroom(ring(a), rd * .62 + FW * .55 + V(0, .30 + .70 * max(0., -rd[1]), 0) + tn * .12, s, 'ring', i)
    for da, sg in ((.12, 1), (.28, -1)): q = ring(a + da); L = s * 1.15 + .045; petal([q, q + tn * L * .4 + (FW * .24 + rd * .30 * sg) * L, q + tn * L + (FW * .30 + rd * .55 * sg) * L], FW + rd * sg * .3, L * .24, 'drift', 'ring', cup=.3, m=7, q=5)
    if i < N_ - 1:  # a blossom between every two toadstools
        a2 = a + D(320) / (N_ - 1) * .5; c0 = ring(a2) + FW * .016 - rad(a2) * .004; r = .020 + .034 * big(a2); X_, Y_ = rad(a2), tan(a2); nf = unit(FW - rad(a2) * .25)
        for j in range(5): d = X_ * np.cos(j / 5 * TAU + i) + Y_ * np.sin(j / 5 * TAU + i); petal([c0, c0 + d * r * .55 + nf * r * .18, c0 + d * r * 1.15 + nf * r * .30], nf, r * .42, 'bloom', 'ring', cup=.25, m=6, q=5, th=.002)
        lathe(c0, align(nf), [(r * .26, 0), (r * .24, r * .16), (r * .12, r * .26), (.0004, r * .28)], [0, .4, .8, 1], 'heart', 'ring', 8)
for a, sg in ((-.35, 1), (-.75, -1), (-1.15, 1), (-1.6, -1)): q = ring(a); L = .13; petal([q, q + tan(a) * L * .4 + rad(a) * sg * L * .3 + FW * .02, q + tan(a) * L + rad(a) * sg * L * .55], FW, L * .24, 'drift', 'ring', cup=.3, m=7, q=5)
# ---------------------------------------------------------------- the coat
D_ = catmull(EC, 400); DN = unit3(np.array([np.interp(np.linspace(0, 1, 400), et, EN[:, i]) for i in range(3)]).T); DX = np.cross(unit3(np.gradient(D_, axis=0)), DN); DW = np.interp(np.linspace(0, 1, 400), et, ER); DT = cKDTree(D_)
def m_ear(A, N, q, P):
    d, j = DT.query(A, workers=-1); t = j / 399.; on = smooth(1.35, 1.1, d / (DW[j] + .004)) * smooth(.03, .08, t); ins = smooth(-.12, .25, (N * np.c_[np.sign(P[:, 0]), np.ones((len(P), 2))] * DN[j]).sum(1)); x = np.abs(((A - D_[j]) * DX[j]).sum(1)) / (DW[j] + 1e-4)
    o_ = ramp(['#fdf6f8', '#fdf4f7', '#fbe6f0', '#dcaee4', '#8a4fb4', '#42226f'], t); i_ = ramp(['#f9b9cf', '#f59dbd', '#ee7dae', '#d65aa8', '#8a3f9f', '#42226f'], t); i_ = mix(i_, hexc('#d9528f'), .42 * smooth(.75, .05, x) * smooth(.02, .14, t) * smooth(.46, .22, t)); fr = np.abs(((t * 17 - x * 1.15) % 1) - .5); vein = smooth(.085, .030, fr) * smooth(.04, .16, x) * smooth(.80, .62, x) + np.exp(-(x / .045) ** 2); i_ = mix(i_, hexc('#ffe3ee'), np.clip(vein, 0, 1) * .62 * smooth(.05, .12, t) * smooth(.62, .40, t)); i_ = mix(i_, hexc('#fff6f9'), smooth(.20, .10, t + .02 * np.sin(x * 21) * (1 + x))); i_ = mix(i_, hexc('#fdeef5'), smooth(.76, .90, x) * smooth(.62, .45, t)); return on, mix(o_, i_, ins), 0.
def along(line, r, stops, cols):
    """Colours along a limb, e.g. gloves and boots, with a scalloped petal edge."""
    C = catmull([V(*p) for p in line], 200); Z = cKDTree(C)
    def fn(A, N, q, P): d, j = Z.query(A, workers=-1); t = j / 199.; return smooth(stops[0], stops[1], t + .035 * np.abs(((np.arctan2(A[:, 0] - C[j, 0], A[:, 2] - C[j, 2]) * 5 / 6.283) % 1) - .5) * 2 - .0175) * (d < r), ramp(cols, (t - stops[0]) / (1 - stops[0])), 0.
    return fn
def moonmark(A, N, q, P):
    """A thin crescent, horns up, between the brows."""
    d1, d2 = np.hypot(q[:, 0], q[:, 1] - .142), np.hypot(q[:, 0], q[:, 1] - .160); return smooth(.045, .041, d1) * smooth(.036, .040, d2) * (q[:, 2] > .05), '#f7b94a', .6
K.coat('#f1e3f0', '#fdf6f8', '#fffafa', 'fur', .036, .7, tone=.07, gap=.16, nose=None, mouthc='#efd2dc', marks=[K.m_fade('#d9c6e4', (0, .5, -1), .45, 1.35, amount=.8),
    along(LEG[1:] + [(.146, .030, .23)], .16, (.34, .40), ['#f6cbdd', '#b56bb4', '#5a2c86', '#3a1d62']), along(ARM[1:] + [tuple(wr + pd * .12)], .08, (.20, .50), ['#fbe6ef', '#d9a3cd', '#7f45a2', '#43206f']), m_ear,
    K.m_head('#f6c3d6', (.150, -.066, .11), (.070, .042, .085), .7), K.m_head('#f3c9da', (.150, .030, .100), (.080, .075, .110), .7), K.m_head('#fffafb', (.120, .040, .165), (.088, .074, .085), .25),
    K.m_line('#5a2470', face([(.15, .055, .100), (.17, .078, .045), (.17, .115, -.015), (.15, .155, -.06)]), .010, head=True), K.m_head('#e07f9f', (0, -.030, .362), (.024, .015, .022), .12), moonmark])
def step(dz, dy=0.):
    """Leg pitches that put the foot dz further forward, still flat on the ground."""
    a, c = V(*LEG[1])[1:] - V(*LEG[0])[1:], V(*LEG[2])[1:] - V(*LEG[1])[1:]; g = a + c + V(dy, dz); la, lc, lg = map(np.linalg.norm, (a, c, g)); A0 = np.arctan2(a[1], -a[0]); C0 = np.arctan2(c[1], -c[0]); G = np.arctan2(g[1], -g[0]); k = np.arccos(np.clip((la ** 2 + lg ** 2 - lc ** 2) / (2 * la * lg), -1, 1)); A1 = G + k; e = V(-np.cos(A1), np.sin(A1)) * la; r = g - e; C1 = np.arctan2(r[1], -r[0]); return A0 - A1, (C0 - C1) - (A0 - A1), -(C0 - C1)
R_, L_ = step(-.05), step(.15)
K.pose = dict(spine=[-.02, .05, -.03], chest=[-.03, .08, -.03], neck=[.05, .12, .02], head=[.03, .18, .05], faR=[.05, 0, 0], fcR=[-.10, 0, 0], faL=[-.12, 0, 0], fbL=[-.12, 0, 0], fcL=[.25, 0, 0], baR=[R_[0], 0, 0], bbR=[R_[1], 0, 0], bcR=[R_[2], 0, 0], baL=[L_[0], 0, 0], bbL=[L_[1], 0, 0], bcL=[L_[2], 0, 0])
for i in range(NE): t = i / (NE - 1); K.pose['ea' + al[i] + 'R'] = [0, .05 * (t > .4), -.035 * (t < .4)]; K.pose['ea' + al[i] + 'L'] = [-.02 * (t < .4), -.11 * (t > .4), .045 * (t < .4) - .03 * (t > .6)]
K.save(tris=58000)
