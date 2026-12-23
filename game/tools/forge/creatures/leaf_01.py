"""LEAF 1. SYLVARN, the oakwood king.

One idea: an old red-deer stag who has stood in the deep forest for so long that the forest crowned him. Calm, watchful, proud.

Why each part is there (real stag -> what it became)
  antlers      a stag's antlers grow like branches, and rutting stags really do wear greenery on them. Here they are two living trees: roots that
               grip the brow, a bark trunk, bare points low down, leaves half way, blossom at the crown, where the two trees have grown together.
  the ring     the two trees close into one wreath above his head (his ring); the jewel is the big blossom where they meet.
  rut mane     the shaggy dark neck of a red deer in autumn, long down the throat.
  leaf cloak   a king's cloak of leaves on the shoulders, open at the breast and pinned with one blossom on each side.
  moss, ferns  he lies on the forest floor all day: moss and a crest of ferns have grown along his back.
  bark legs    he stands so still among the trunks that his legs have turned to young trees.
  ivy          one stem of ivy climbs him from the hind foot over the haunch and along the flank up into the cloak.
  leaf dapples the spots of a forest deer (sunlight through leaves), each one drawn as a leaf, in rows along the ribs.
Motif: the pointed leaf, big (cloak), medium (ears, wreath, tail), small (dapples, ivy, brow mark).
Colour: 60 chestnut, 30 leaf green, 10 coral blossom, whose hearts are the only thing that glows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
K = Beast('leaf_01'); GLOW = '#9fdc8a'; b = K.b; X = hexc; pi = np.pi
S, L, H = 1.36, .50, .95
# ------------------------------------------------------------------ colours
K.pal('leaf', ['#0a4429', '#176d33', '#389a3a', '#9ad046'], rib='#cdea84', rim='#7cc642', rimw=.10, rough=.62); K.pal('young', ['#1f7a34', '#5cb83c', '#c4e85a'], rib='#e4f6a0', rough=.6); K.pal('ivy', ['#0a3f2a', '#14653a', '#2f8a45'], rib='#b9e08a', rough=.6); K.pal('fern', ['#1d5c26', '#3f9a34', '#9fd44c'], rough=.7)
K.pal('petal', ['#ffe6d2', '#ff9a83', '#ff6a63', '#f04a5c'], rim='#ffb3a2', rimw=.07, rough=.6); K.pal('heart', ['#ff9d1f', '#ffd24a', '#fff0a0'], glow=(.35, .75)); K.pal('bud', ['#2c8038', '#e8546a', '#ff9c8c'], rough=.6)
K.pal('trunk', ['#3d2618', '#5a3a22', '#7d5630', '#a57c49', '#e9d5a6'], rough=.75); K.pal('root', ['#4a3020', '#523420', '#5f3a22'], rough=.8); K.pal('point', ['#5a3a22', '#7d5630', '#b98f58', '#f0dfb4', '#fff4d6'], rough=.6); K.pal('vine', ['#3a5a24', '#4e7a2c', '#7fae3e'], rough=.7); K.pal('hoof', ['#2a1d14', '#1e1a16', '#33402a'], rings=3, rough=.42)
K.pal('mane', ['#35170b', '#5a2a12', '#86471f', '#b0713a', '#dfae6c'], rough=.75); K.pal('turn', ['#2a1209', '#4a260f', '#6a4a1c', '#6f8a30', '#a9cc4e'], rough=.75); K.pal('strand', ['#4a220f', '#7d421d', '#b0713a', '#e6bd80'], rough=.75); K.pal('tipm', ['#6a3216', '#9a5a2a', '#d09a5a', '#efcf98'], rough=.75); K.pal('tipt', ['#4a2c10', '#6a5a20', '#8fae3c', '#c6e070'], rough=.75); K.pal('slim', ['#3a3214', '#3c6424', '#63a336', '#b4dc58'], rib='#d6ee8e', rim='#8ccc48', rimw=.10, rough=.62); K.pal('brow', ['#3d2618', '#5a3a22', '#7d5630', '#c7a368', '#f3e2b8'], rough=.7); K.pal('barks', ['#4a3222', '#5f432c', '#86643e'], rough=.8)
KIND = dict(tipm='hair', tipt='hair', mane='hair', turn='hair', strand='hair', slim='leaf', brow='bark', leaf='leaf', young='leaf', ivy='leaf', trunk='bark', root='bark', point='bark', petal='petal', barks='bark2')
K.SHAPES = dict(K.SHAPES, king=([0, .10, .34, .62, .84, 1], [.16, .62, 1., .74, .30, .012]), ivy=([0, .06, .20, .33, .43, .56, .78, 1], [.34, .74, 1.0, .74, .52, .58, .30, .015]), blossom=([0, .22, .55, .78, .92, 1], [.14, .52, .96, 1., .78, .30]))
# ------------------------------------------------------------------ legs end in real cloven hooves
K.paw = lambda *a: None
def cloven(bone, j, k=1., g=1.):
    """Two toes, each a small lofted horn wedge, under a short sloping pastern; two dew claws behind."""
    x, z = j[0], j[2]; c = V(x, .088, z + .040); b.cap(bone, j, c, .046 * g, .050 * g, .03); b.ell(bone, c + V(0, -.004, .004), V(.062, .030, .060) * k, .02)
    a = np.linspace(0, 2 * pi, 19)[:-1]; m = len(a); prof = [(.112, .66, -.022), (.086, .84, -.012), (.050, .97, .0), (.016, 1.06, .008), (.0, 1.04, .008)]
    for sd in (-1, 1):
        lat = np.sin(a); fw = np.cos(a); o_x = np.where(lat > 0, lat * .046, lat * .024) * (1 - .52 * np.clip(fw, 0, 1) ** 2.2); o_z = np.where(fw > 0, fw * .096, fw * .058); v, t = [], []
        for i, (y, s_, dz) in enumerate(prof): v.append(np.c_[x + sd * (.027 + o_x * s_) * k, np.full(m, y * k ** .5), z + (.048 + dz + o_z * s_) * k]); t.append(np.full(m, i / 4.))
        v.append([[x + sd * .030 * k, 0, z + .06 * k]]); t.append([1.]); v = np.vstack(v); f = []
        for i in range(4):
            for q in range(m): r = (q + 1) % m; f += [[i * m + q, (i + 1) * m + q, i * m + r], [i * m + r, (i + 1) * m + q, (i + 1) * m + r]]
        f += [[4 * m + q, 5 * m, 4 * m + (q + 1) % m] for q in range(m)]; f = np.array(f); e = v[f[m * 2]]; nn = np.cross(e[1] - e[0], e[2] - e[0]); f = f if nn @ (e.mean(0) - v.mean(0)) > 0 else f[:, ::-1]
        K.parts.append(((v, f, np.c_[np.concatenate(t) * .98 + 2 * K.T('hoof'), np.zeros(len(v))]), 8, bone, True))
    for sd in (-1, 1): p = V(x + sd * .026, .118, z - .040); K.hard2([p, p + V(sd * .006, -.012, -.022), p + V(sd * .008, -.044, -.030)], [.014, .017, .005], 'hoof', bone, n=6, seg=8)
K.hoof = cloven
# ------------------------------------------------------------------ body: deep breast, strong neck, clean waist
TAIL = [(0, 1.24, -.69), (0, 1.25, -.75), (0, 1.265, -.80), (0, 1.285, -.85), (0, 1.31, -.89), (0, 1.33, -.92)]
K.quad(S=S, L=L, H=H, wide=1.38, deep=1.26, waist=1.36, limb=1.18, paw=1.24, hoof=True, stance=1.10, neck=[(0, 1.25, .49), (0, 1.54, .65), (0, 1.79, .73)], head=(0, 1.97, .85), nr=(.255, .190, .140), tail=TAIL, tr=(.058, .050, .044, .036, .026, .012))
f, r = K.fr, K.bk
b.ell('chest', [0, 1.09, .42], [.205, .270, .260], .09, rot(-10)); b.ell('chest', [.115, 1.12, .55], [.115, .180, .120], .06, rot(-12, 0, 8)); b.ell('chest', [.170, 1.16, .45], [.090, .250, .165], .06, rot(-18, 0, 9))   # breast and shoulder blades
b.cap('spine', [0, 1.115, .20], [0, 1.155, -.36], .200, .170, .10); b.ell('hips', [0, 1.20, -.52], [.180, .165, .235], .09); b.ell('hips', [.115, 1.11, -.54], [.115, .230, .205], .07, rot(-24, 0, 6))  # ribs and haunches
b.ell('faR', lerp(f[0], f[1], .55) + V(.012, 0, -.02), [.080, .165, .105], .05, rot(-30, 0, 4)); b.cap('fbR', f[1], f[2], .086, .048, .04); b.ell('fbR', lerp(f[1], f[2], .22) + V(.012, 0, .012), [.068, .130, .084], .04, rot(-6)); b.ell('fcR', f[2] + V(0, .002, .010), [.051, .054, .054], .03); b.cap('fcR', f[2], f[3], .043, .040, .03); b.ell('fcR', f[3], [.047, .042, .050], .02)
b.ell('baR', lerp(r[0], r[1], .55) + V(.012, 0, -.02), [.102, .220, .165], .06, rot(-26, 0, 5)); b.slab('bbR', r[1] + V(0, .01, -.01), r[2] + V(0, .01, 0), .098, .040, V(1, 0, 0), .74, .05); b.ell('bbR', lerp(r[1], r[2], .30) + V(.004, .01, -.026), [.056, .130, .078], .04, rot(42)); b.cap('bbR', lerp(r[1], r[2], .42) + V(0, -.02, -.062), r[2] + V(0, .035, -.036), .022, .017, .03); b.ell('bcR', r[2] + V(0, .010, -.016), [.036, .054, .046], .02, rot(-24)); b.cap('bcR', r[2], r[3], .044, .040, .03); b.ell('bcR', r[3], [.047, .042, .050], .02)
# ------------------------------------------------------------------ head: a long noble wedge, slightly dished, fine nose
h, c, e = K.h, K._c, K._e; K.nz = .60
e('head', (0, .030, -.035), (.150, .150, .200), .06); e('head', (0, .088, .075), (.106, .070, .140), .07); c('head', (0, .036, .12), (0, -.040, .465), .096, .060, .08); e('head', (.082, -.060, .020), (.068, .120, .150), .06)
e('head', (.032, -.074, .440), (.042, .044, .082), .035); e('head', (0, -.032, .516), (.058, .044, .036), .022); e('head', (.038, -.026, .516), (.024, .029, .030), .014)
c('head', (.040, .112, .190), (.132, .110, .056), .026, .033, .036); c('head', (.112, -.034, .170), (.060, -.050, .320), .028, .024, .075)
c('jaw', (0, -.112, .02), (0, -.124, .420), .080, .038, .05); e('jaw', (0, -.132, .450), (.043, .030, .046), .025)
b.cut('head', h(.040, -.022, .546), V(.011, .013, .022) * H, .007 * H, rot(0, 28, 24)); e('head', (.092, .030, .140), (.074, .068, .092), .040); K.nz = .56; K.mouth(-.1185, .35, .57, .0010, .2, -9.); b.p.pop(); my0 = K.my; K.my = lambda P: my0(P) - .007 * H * np.clip(np.abs(P[:, 0]) / H / .045, 0, 1.3) ** 2; K.nos = []  # a closed mouth: only the drawn lip line, no cut, corners at rest
K.ear((.112, .092, -.080), (.430, .175, -.175), .098, face=(.08, .02, 1), flat=.32, inner=.68)
K.decal((.138, .032, .205), (.66, .05, .75), .072, [(-1.08, -.22), (-.70, .06), (-.12, .22), (.46, .21), (1.04, -.02), (.84, -.24), (.40, -.42), (-.20, -.47), (-.74, -.40)], -9, .014, dict(top='#2c1207', low='#7a421c', pupil='#160803', lash='#43260f', slit=.54, tall=.42, iris=(-.13, -.10, .60), edge=.045, glow=.05))  # on the round orbit of a deer: large and brown, the heavy upper lid rests on the top quarter of the iris
import hero
def soft_eye(x, y, shape, base=hero.eye_paint, **k):  # a calm brown eye: warm iris, soft pupil, the shade of the lid above, one small soft light
    c, e = base(x, y, shape, **dict(k, spark=0., pupil=k['low'], slit=.01)); ins = smooth(.0, -.12, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape)); ix, iy, ir = k['iris']; r = np.hypot((x - ix) / ir, (y - iy) / ir)
    I = mix(hexc(k['low']), hexc(k['top']), smooth(-.36, .16, y)); I = I * (1 + .16 * np.sin(np.arctan2(y - iy, x - ix) * 34) * smooth(.45, .8, r) * smooth(1.1, .9, r))[..., None]; I = mix(I, hexc('#a8642c'), smooth(.45, .85, r) * smooth(-.02, -.34, y) * .55); I = mix(I, hexc('#38190a'), smooth(.88, 1.14, r) * .80)
    I = mix(I, hexc(k['pupil']), smooth(1.18, .72, np.hypot((x - ix) / (k['slit'] * ir), (y - iy) / (k['tall'] * ir)))); I = I * (1 - .48 * smooth(-.06, .16, y))[..., None]; rgb = mix(c[..., :3], I, ins)
    g = smooth(1.45, .35, np.hypot((x - ix) / .088, (y - iy - .115) / .066)) * .66 * ins; rgb = mix(rgb, V(1, .95, .86), g); return np.dstack([rgb, c[..., 3:]]), mix(e * .5, V(.55, .52, .47), g)
hero.eye_paint = soft_eye; eyes0 = K._eyes; K._eyes = lambda *a, **k: dict(eyes0(*a, **k), rough=.6)  # no hard blue sky in the pupil
K.freeze()
# moss cushions along the spine and a moss cuff on each knee (part of the solid, remembered so they can be painted)
MOSS = []
def moss(bone, p, rad, R=None, k=.016): b.ell(bone, p, rad, k, R); MOSS.append((V(*p), np.array(rad), np.eye(3) if R is None else R))
BK = catmull([V(0, 1.36, .34), V(0, 1.30, .10), V(0, 1.28, -.18), V(0, 1.30, -.46), V(0, 1.27, -.66)], 60)
bone_at = lambda z: 'chest' if z > .16 else 'spine' if z > -.26 else 'hips'
for i in range(9):
    q = BK[int((i + .3) / 9 * 59)]; k = np.sin(pi * (.18 + .72 * i / 8)) ** .6
    for a, m_ in ((0., 1.), (.55, .80)):
        o = V(0, q[1] - .16, q[2] - .035 * (a > .5) + .02 * (a > 1)); p, n = K.hit(o, V(np.sin(a), np.cos(a), 0), .5); p[0] = p[0] if a else 0; moss(bone_at(q[2]), p - n * .010, V(.080, .034, .068) * m_ * (.8 + .35 * k), align(n))
for bone, p, s_ in (('fbR', f[2] + V(.0, .035, .010), 1.), ('bbR', r[2] + V(.0, .045, .000), 1.)):
    for a, y_, k_ in ((.3, .0, 1.), (1.3, .012, .85), (-.7, -.010, .8), (.8, .036, .7)): q, n = K.hit(p + V(0, y_, 0), V(np.cos(a), 0, np.sin(a)), .3); moss(bone, q - n * .007, V(.032, .014, .026) * s_ * k_, align(n), .010)
for x, y, z, q_ in ((.0, .10, .085, .80), (.050, .10, .098, .85), (.096, .09, .066, .75), (.0, .10, .125, .45), (.026, .10, .118, .55), (.076, .10, .110, .5)): p, n = K.hit(h(x, .0, z), V(x * 1.5, 1, .05), .4); p[0] = p[0] if x else 0; moss('head', p - n * .004, V(.036, .017, .030) * q_, align(n), .008)
for y, z, q_ in ((-.075, -.030, .9), (-.110, .010, .85), (-.045, -.065, .75), (-.128, .055, .6), (-.085, .030, .5)): p, n = K.hit(h(.0, y, z), V(1, -.15, 0), .4); moss('head', p - n * .004, V(.030, .014, .026) * q_, align(n), .008)
# ------------------------------------------------------------------ small builders
def tube(pts, rad, pal, bone, n=36, seg=10, mirror=True, gnarl=0., tw=3., up=(0, 0, 1)):
    """A branch: round, knotty, twisting. Gives the painter the way along (t) and the way round (x)."""
    C = catmull(pts, n); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, n); R = np.interp(t, np.linspace(0, 1, len(rad)), rad); A = [unit(np.cross(T[0], V(*up)))]
    for i in range(1, n): A.append(unit(A[-1] - T[i] * np.dot(A[-1], T[i])))
    A = np.array(A); B = np.cross(A, T); a = np.linspace(0, 2 * pi, seg + 1); g = 1 + gnarl * (.6 * np.sin(3 * a[None] + tw * t[:, None] * 6) + .4 * np.sin(5 * a[None] - tw * 4 * t[:, None] + 1)); v = (C[:, None] + (A[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None]) * (R[:, None] * g)[..., None]).reshape(-1, 3); m = seg + 1; F = []
    for i in range(n - 1):
        for j in range(seg): F += [[i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1]]
    F = np.array(F); q = v[F[seg]]; F = F if np.cross(q[1] - q[0], q[2] - q[0]) @ (q.mean(0) - C[0]) > 0 else F[:, ::-1]; K.parts.append(((v, F, np.c_[np.repeat(t, m) * .985 + 2 * K.T(pal), np.tile(a / (2 * pi), n)]), 8, bone, mirror)); return C, T, R
def egg(c_, r_, pal, bone, mirror, ax):
    n, m = 8, 11; a, t = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; v = np.stack([np.outer(np.cos(a), np.cos(t)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(t))], 2).reshape(-1, 3) * r_ @ align(ax).T; f_ = [q for i in range(n - 1) for j in range(m) for q in ([i * m + j, (i + 1) * m + j, i * m + (j + 1) % m], [i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m])]; K.parts.append(((v + c_, np.array(f_), np.c_[np.repeat(np.linspace(0, .99, n), m) + 2 * K.T(pal), np.zeros(n * m)]), 8, bone, mirror))
def bead(p, R_, pal, bone, mirror): v = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [-1, 0, 0], [0, -1, 0], [0, 0, -1.]]) * R_ + p; K.parts.append(((v, np.array([[0, 1, 2], [1, 3, 2], [3, 4, 2], [4, 0, 2], [1, 0, 5], [3, 1, 5], [4, 3, 5], [0, 4, 5]]), np.c_[np.full(6, .9) + 2 * K.T(pal), np.zeros(6)]), 8, bone, mirror))
def blossom(p, face, R_, bone='head', mirror=True, double=False, spin=0., cup=.24):
    """Five cupped petals round a glowing heart."""
    n = unit(V(*face)); u = unit(np.cross(V(0, 1, 0), n)); w = np.cross(n, u); p = np.asarray(p, float)
    for lay in range(2 if double else 1):
        for i in range(5): a = spin + (i + .5 * lay) * 2 * pi / 5; d = u * np.cos(a) + w * np.sin(a); s_ = R_ * (1 - .32 * lay); K.leaf(p + d * R_ * .04 + n * (.02 + .10 * lay) * R_, d + n * (.12 + .25 * lay), n, s_, s_ * .47, 'petal', bone, 'blossom', cup + .12 * lay, 0., .16, mirror, thick=.003, m=8)
    egg(p + n * R_ * (.10 + .08 * double), V(1, .62, 1) * R_ * .20, 'heart', bone, mirror, n)
    for i in range(7): a = spin + i * .8976; d = u * np.cos(a) + w * np.sin(a); q = p + d * R_ * .27 + n * R_ * (.26 + .08 * double); bead(q, R_ * .050, 'heart', bone, mirror)
def frond(p, d, n, L_, w, bone, mirror=True, bend=-.45, pairs=11, pal='fern'):
    """A fern: arched rib with two rows of pointed leaflets that grow and shrink along it."""
    d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * np.dot(n, d)); s_ = np.cross(d, n); t = np.linspace(0, 1, 40); C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2.2)[:, None]; T = unit3(np.gradient(C, axis=0)); NN = unit3(np.cross(s_, T)); NN = NN * np.sign((NN @ n).mean()); vv, ff, tt, xx = [], [], [], []
    def flat_leaf(o, dd, nn, l, ww, t0):
        q = np.cross(dd, nn); k = sum(len(z) for z in vv); pts = np.array([o, o + dd * l * .38 + q * ww, o + dd * l * .42 + nn * ww * .35, o + dd * l * .38 - q * ww, o + dd * l - nn * l * .10]); vv.append(np.vstack([pts, pts - nn * .0022])); g = np.array([[0, 2, 1], [0, 3, 2], [1, 2, 4], [2, 3, 4]]); g2 = np.vstack([g, g[:, ::-1] + 5]); z = pts[g[0]]; g2 = g2 if np.cross(z[1] - z[0], z[2] - z[0]) @ nn > 0 else g2[:, ::-1]; ff.append(g2 + k); tt.append(np.tile([t0 * .5, t0 * .5 + .22, t0 * .5 + .2, t0 * .5 + .22, min(1., t0 * .5 + .5)], 2)); xx.append(np.tile([0, 1, 0, 1, 1.], 2))
    for i in range(pairs):
        ti = .10 + .84 * (i / (pairs - 1)) ** .92; j = int(ti * 39); l = w * np.interp(ti, [0, .28, .6, 1], [.55, 1., .74, .16])
        for sg in (-1, 1): flat_leaf(C[j], unit(s_ * sg + T[j] * (.45 + .5 * ti) - NN[j] * .12), NN[j], l, l * .20, ti)
    flat_leaf(C[36], T[36], NN[36], w * .30, w * .05, .95); K.parts.append(((np.vstack(vv), np.vstack(ff), np.c_[np.concatenate(tt) * .98 + 2 * K.T(pal), np.concatenate(xx)]), 8, bone, mirror)); K.hard2([C[0] - d * .02, C[12], C[25], C[38]], np.array([.010, .008, .005, .001]) * (L_ / .4) ** .5, 'vine', bone, mirror, n=12, seg=6)
# ------------------------------------------------------------------ rut mane: rows of heavy locks from the cheeks to the breast
rr = np.random.default_rng(11)
def hair(p, d, n, L_, w, bone, pal, lift=.08, sag=.1, curl=0., root=.60):
    """One slim wavy lock of long hair: root under the skin, a flat body, a long taper."""
    fl = unit(V(*d)); n = np.asarray(n, float); n = unit(n - fl * np.dot(n, fl)); sd = np.cross(fl, n); C = catmull([p - n * w * (1.7 - 1.83 * root) - fl * w * .6, p + fl * L_ * .30 + n * L_ * lift + sd * curl * L_ * .07, p + fl * L_ * .64 + n * L_ * lift * .9 - sd * curl * L_ * .05 - V(0, sag * .3 * L_, 0), p + fl * L_ + n * L_ * lift * .4 + sd * curl * L_ * .14 - V(0, sag * L_, 0)], 9); R = np.interp(np.linspace(0, 1, 9), [0, .16, .36, .60, .82, 1], [root, .5 + .75 * root, .92, .56, .25, .03]) * w; T = np.gradient(C, axis=0)
    for i in range(8): m = unit(n - unit(T[i]) * np.dot(n, unit(T[i]))); b.slab(bone, C[i], C[i + 1], R[i], R[i + 1], m, .50, .016 if i == 0 else .003, 1, 1)
    K.locks.append((catmull(C, 26), np.interp(np.linspace(0, 1, 26), np.linspace(0, 1, 9), R), sd, K.T(pal)))
    # the last half of every lock runs out into a fine wavy tip (a small mesh of its own, so the point stays hair-thin)
    Q = catmull(C, 26); g = unit(T[-1]); wv = rr.choice([-1, 1]) * rr.uniform(.6, 1.1) if abs(sd[0]) < .98 or p[0] > .01 else 0.
    STR.append((np.array([Q[11], Q[15], Q[19] + sd * wv * .10 * w, Q[23] - sd * wv * .25 * w, Q[25] + g * L_ * .10 + sd * wv * .15 * w, Q[25] + g * L_ * .24 + sd * wv * .70 * w]), np.array([.50, .68, .58, .40, .22, .008]) * w, n, 'tipm' if pal == 'mane' else 'tipt', bone, p[0] > .004))
def wisp(p, d, n, L_, w, bone, pal, lift=.10, sag=.1, curl=0., mirror=True):
    """A thin strand with a needle point that lies over the big locks."""
    fl = unit(V(*d)); n = np.asarray(n, float); n = unit(n - fl * np.dot(n, fl)); sd = np.cross(fl, n); m = 8; C = catmull([p - n * .012, p + fl * L_ * .30 + n * L_ * lift + sd * curl * L_ * .08, p + fl * L_ * .64 + n * L_ * lift * 1.05 - sd * curl * L_ * .06 - V(0, sag * .3 * L_, 0), p + fl * L_ + n * L_ * lift * .7 + sd * curl * L_ * .16 - V(0, sag * L_, 0)], m); STR.append((C, np.interp(np.linspace(0, 1, m), [0, .2, .45, .75, 1], [.55, 1., .85, .45, .01]) * w, n, pal, bone, mirror))
def lay_strands():
    """Every strand is its own small mesh, laid on the finished mane: it starts under the fur and its point always floats just above it, so no tip is cut off."""
    A = b.arrays()
    for E, r_, n, pal, bone, mir in STR:
        m = len(E); t = np.linspace(0, 1, m); want = lerp(-.006, .009, smooth(.0, .45, t)) + r_ * .20 * smooth(0, .3, t); E = E.copy()
        for _ in range(8): gp = want - field(A, E); G_ = unit3(grads(A, E) * .5 + n); E = E + G_ * np.where(gp > 0, gp, gp * .6 * (t > .3) * (gp < -.012))[:, None] * .7; E[1:-1] = E[1:-1] * .8 + (E[:-2] + E[2:]) * .1
        if not mir: E[:, 0] = 0
        T_ = unit3(np.gradient(E, axis=0)); N_ = unit3(n - T_ * (T_ @ n)[:, None]); B_ = np.cross(T_, N_); v = np.stack([E - B_ * r_[:, None], E + N_ * r_[:, None] * .40, E + B_ * r_[:, None], E - N_ * r_[:, None] * .34], 1).reshape(-1, 3)
        f_ = np.array([[i * 4 + a, i * 4 + (a + 1) % 4, (i + 1) * 4 + a] for i in range(m - 1) for a in range(4)] + [[i * 4 + (a + 1) % 4, (i + 1) * 4 + (a + 1) % 4, (i + 1) * 4 + a] for i in range(m - 1) for a in range(4)]); z = v[f_[0]]; f_ = f_ if np.cross(z[1] - z[0], z[2] - z[0]) @ (N_[0] - B_[0]) > 0 else f_[:, ::-1]
        K.parts.append(((v, f_, np.c_[np.repeat(t, 4) * .98 + 2 * K.T(pal), np.tile([1., 0., 1., .6], m)]), 8, bone, mir))
STR = []
CLUMP = np.array([.26, .74, 1.02, 1.66, 1.94, 2.52, 2.95])
def flow_neck(t, a, T, mid):
    fr_ = smooth(1.5, 2.9, a); fl = -T + V(0, -.20 - .60 * fr_, -.42 * (1 - fr_)); wv = .16 * np.sin(t * 11 + a * 1.7); e_a = V(np.cos(a), 0, np.sin(a)); ac = CLUMP[np.argmin(np.abs(CLUMP + .10 * np.sin(t * 9) - a))]; fl = fl + e_a * (wv + np.clip(ac - a, -.4, .4) * lerp(1.15, .85, smooth(.5, .85, t)))  # neighbours lean together, so the mane parts between the clumps
    if mid: fl[0] = 0
    return fl, fr_
for i, t0 in enumerate(np.linspace(.90, .40, 8)):  # big soft locks, never in brick order
    m = 11; bn = 'neck' if t0 > .47 else 'chest'
    for k in range(m):
        a = (k + .5 * (i % 2)) * pi / (m - 1); mid = a < .02 or abs(a - pi) < .02
        if a > pi + .01: continue
        a = a if mid else np.clip(a + rr.uniform(-.09, .09), .10, 3.05); t = np.clip(t0 + (0 if mid else rr.uniform(-.022, .022)), .3, .92); p, T, n = K.aim(K.nline, t, a); fl, fr_ = flow_neck(t, a, T, mid); l = lerp(.23, .40, smooth(.90, .55, t)) * (1 + .22 * fr_) * (1. if mid else rr.choice([.58, .82, 1.04, 1.34], p=[.20, .30, .32, .18]) * rr.uniform(.92, 1.08)); th_ = 1. if mid else rr.choice([.50, .74, .98, 1.26], p=[.26, .32, .26, .16]) * rr.uniform(.92, 1.08)
        hair(p, fl, n, l, lerp(.024, .032, smooth(.90, .55, t)) * th_, bn, 'mane' if t > .47 else 'turn', .018 if i == 0 else .075 + rr.uniform(-.030, .035), .10, 0. if mid else rr.uniform(.3, 1.2) * rr.choice([-1, 1]), .22 if i < 2 else .5)
for i, t in enumerate(np.linspace(.88, .43, 10)):  # fine strands over them
    for a in np.linspace(.25, 3.0, 11) + .13 * (i % 2):
        if a > 3.1: continue
        a = a + rr.uniform(-.08, .08); p, T, n = K.aim(K.nline, t, a); fl, fr_ = flow_neck(t, a, T, False); wisp(p + n * .024, fl, n, lerp(.16, .27, smooth(.9, .55, t)) * rr.uniform(.55, 1.45), rr.uniform(.006, .015), 'neck' if t > .47 else 'chest', 'strand' if t > .52 else 'turn', .07, .10, rr.uniform(-.8, .8))
lay_strands()
# lower down the fur has turned into slim leaves; they fall over the breast in a long point
for i, (t, L_, n_) in enumerate(((.42, .20, 6), (.33, .22, 5), (.25, .21, 3))):
    for k in range(n_):
        a = pi - (k + .5 * (i % 2)) * .235; mid = a > 3.13; p, T, n = K.aim(K.nline, t, a, .9); d = V(0 if mid else .10 - .05 * k * 0, -1., .02) + n * .30; K.leaf(p + n * .012 + V(0, .02, 0), d, n, L_ * (1 - .05 * k), .046, 'slim' if i % 2 == 0 else 'leaf', 'chest', 'king', -.12, 0 if mid else .05 * (-1) ** k, .24, not mid, thick=.004, m=7)
# ------------------------------------------------------------------ the cloak: three rows of leaves, open at the breast
def cloak(t, angs, L_, w, out, lift, bend, bone='chest'):
    for i, a in enumerate(angs):
        p, T, n = K.aim(K.nline, t, a, .9); bk = smooth(2.5, .9, a); fl = unit(lerp(V(.05, -1., -.15), V(.10, -.34, -1.), bk)); m = np.sin(a) > .03
        if not m: fl[0] = 0
        k = L_(a) if callable(L_) else L_; K.leaf(p - fl * .03 + n * .008, fl + n * out, n, k, w * (k / .4) ** .5, 'leaf', bone, 'king', bend, .05 * np.sin(a * 3), .22, m, thick=.006, m=9)
cloak(.14, np.linspace(.25, 1.95, 6), lambda a: .50 - .09 * abs(a - 1.0), .108, .26, .1, -.16)
cloak(.27, np.linspace(.0, 2.15, 7), lambda a: .42 - .07 * abs(a - 1.1), .100, .34, .1, -.18)
cloak(.39, np.linspace(.18, 2.25, 7), .32, .088, .40, .1, -.20)
p, T, n = K.aim(K.nline, .27, 2.26, .9); fn = unit(n + V(0, .1, .35))
for a in (.5, 2.4, 4.4): u_ = unit(np.cross(V(0, 1, 0), fn)); d = u_ * np.cos(a) + np.cross(fn, u_) * np.sin(a); K.leaf(p + n * .035, d + fn * .12, fn, .165, .048, 'young', 'chest', 'king', .05, 0., .2, True, thick=.004, m=7)
blossom(p + n * .055, fn, .105, 'chest', True, False, .3)
# ------------------------------------------------------------------ ferns on the back and the leafy tail
for i in range(6):
    q = BK[int((.10 + i * .165) * 59)]; k = np.interp(i, [0, 1, 3, 5], [.80, 1., .86, .55]); p, n = K.hit(q - V(0, .16, 0), V(0, 1, 0), .5); p[0] = 0; frond(p + V(0, .010, 0), V(0, 1.05, -1.), V(0, 1, .7), .42 * k, .125 * k, bone_at(q[2]), False)
    if i < 5: p, n = K.hit(q - V(0, .16, .05), V(.55, 1, 0), .5); frond(p + n * .010, V(.75, .72, -1.), n, .33 * k, .105 * k, bone_at(q[2]), True)
for a, x, L_, w in ((62, .0, .40, .088), (28, .0, .36, .082), (-8, .0, .30, .072), (48, .42, .35, .076), (12, .50, .31, .070), (-22, .40, .25, .060)): d = V(x, np.sin(np.radians(a)), -np.cos(np.radians(a))); K.leaf(V(x * .05, 1.275, -.80), d, V(x * .5, np.cos(np.radians(a)), np.sin(np.radians(a))), L_, w, 'leaf', 'tail1', 'king', -.14, 0., .2, x > 0, thick=.005, m=9)
blossom(V(0, 1.345, -.735), V(0, 1, -.55), .080, 'tail0', False, False, .2)
# ------------------------------------------------------------------ antlers: two living trees that close into one wreath
LEAN = .50; EX, EY, EZ = V(1, 0, 0), V(0, np.cos(LEAN), -np.sin(LEAN)), V(0, np.sin(LEAN), np.cos(LEAN)); B0 = h(.070, .150, -.030); RX, RY = .55, .58; CC = V(0, B0[1], B0[2]) + EY * (RY + .10)
def ring(deg, dr=0., dz=0.): a = np.radians(deg); return CC + EX * (RX + dr) * np.sin(a) - EY * (RY + dr) * np.cos(a) + EZ * (dz - .13 * np.sin(a) ** 2)
def rad_(deg): a = np.radians(deg); return EX * np.sin(a) - EY * np.cos(a)
def tan_(deg): a = np.radians(deg); return EX * np.cos(a) + EY * np.sin(a)
beam = [B0 - EY * .045 + EX * -.004, B0 + EX * .020 + EY * .030, B0 + EX * .075 + EY * .062 - EZ * .02] + [ring(q) for q in (24, 42, 60, 78, 96, 114, 132, 150, 165, 178)]
BC, BT, BR = tube(beam, [.084, .072, .066, .068, .066, .062, .056, .050, .044, .036, .027, .018, .008], 'trunk', 'head', 70, 12, gnarl=.10, tw=2.2)
# roots of the tree grip the brow
for a, l in ((.80, .080), (1.35, .115), (1.95, .110), (2.65, .085), (4.3, .12)):
    d = V(np.cos(a), 0, np.sin(a)); pts = [B0 + EY * .040 + d * .030]
    for s_ in (.35, .7, 1.): o = B0 + d * (.045 + l * s_ * .62) + V(0, .12, 0); g = np.linspace(0, .5, 200); fz = field(K.base, o - V(0, 1, 0) * g[:, None]); i_ = np.nonzero(fz < 0)[0]; pts.append(o - V(0, g[i_[0]] if len(i_) else .1, 0) + V(0, .008 * (1 - s_) - .004, 0))
    tube(pts, [.032, .024, .015, .003], 'root', 'head', 12, 8, gnarl=.06)
for a, l in ((.0, .11), (.42, .085)):  # the two trees share one root ridge over the crown of the head
    tube([B0 + EY * .045 - EX * .02 + EZ * (.02 - .06 * (a > .2)), h(.030, .185, .01 - .10 * (a > .2)), h(.0, .186, .02 - .10 * (a > .2))], [.034, .026, .024], 'root', 'head', 10, 9, gnarl=.06)
for x, dy, dz, l, w in ((.0, .42, 1., .150, .046), (.0, 1., -.25, .185, .050), (.55, .75, .45, .140, .042), (.62, .9, -.4, .150, .042)): K.leaf(h(x * .02, .185, .0), V(x, dy, dz), V(0, 1, -.6) if dz > .8 else V(-x * .2, .35, 1), l, w, 'young', 'head', 'king', -.16 if dz > .8 else -.06, 0., .22, x > 0, thick=.004, m=8)
def tine(p, d0, d1, l, r0, pal='point', n=20, seg=9): d0, d1 = unit(d0), unit(d1); return tube([p - d0 * r0 * .6, p + d0 * l * .30, p + d0 * l * .52 + d1 * l * .18, p + d0 * l * .62 + d1 * l * .52], [r0 * 1.10, r0 * .80, r0 * .52, .004], pal, 'head', n, seg, gnarl=.05)
C, T, _ = tine(BC[6] + EZ * .03, EZ * .85 + EX * .62 + EY * .10, EY * .9 + EX * .40 + EZ * .15, .27, .036, 'brow'); K.leaf(C[5], T[5] * .5 + EX * .5 + EY * .5, EZ, .105, .032, 'young', 'head', 'king', .10, 0., .2, True, thick=.0035, m=7)     # brow point
def near(deg): j = int(np.argmin(np.linalg.norm(BC - ring(deg), axis=1))); return BC[j], BR[j]
SPR = []
for deg, l, k in ((34, .42, 1.), (60, .46, 1.), (86, .42, .9), (110, .34, .8), (132, .26, .66), (152, .19, .5)):
    p, r0 = near(deg); C, T, _ = tine(p, rad_(deg) + tan_(deg) * .15 + EZ * .15, tan_(deg) * .9 + rad_(deg) * .55 + EY * .25, l, r0 * .72); SPR.append((deg, C, T, k))
    if l > .3: C2, T2, _ = tine(C[9], T[9] * .5 + rad_(deg) * .2 - tan_(deg) * .75 + EZ * .3, rad_(deg) + EY * .2, l * .36, r0 * .34, n=12, seg=7)
# a green runner winds up each trunk
j = np.linspace(4, 65, 40).astype(int); A_ = [unit(np.cross(BT[4], EZ))]
for q in j[1:]: A_.append(unit(A_[-1] - BT[q] * np.dot(A_[-1], BT[q])))
tw = np.linspace(0, 2 * pi * 5, 40); W_ = np.array([BC[q] + (A_[i] * np.cos(tw[i]) + np.cross(A_[i], BT[q]) * np.sin(tw[i])) * BR[q] * 1.10 for i, q in enumerate(j)]); tube(W_, [.013, .013, .011, .008, .004], 'vine', 'head', 66, 5)
for i in (5, 9, 13, 18, 23): n = unit(W_[i] - BC[j[i]]); K.leaf(W_[i] + n * .004, n * .7 + BT[j[i]] * .6 + EZ * .3, n + EZ * .4, .085, .042, 'ivy', 'head', 'ivy', -.10, 0., .18, True, thick=.003, m=9)
# leaves: none on the old wood, more and more towards the crown
def wreath(deg, side, l, w, z, pal='leaf', f_=.55): p, r0 = near(deg); d = tan_(deg) + rad_(deg) * f_ * side + EZ * z * .35; n = EZ + rad_(deg) * .25 * side + tan_(deg) * -.1; n = n if z > -.5 else -EZ; K.leaf(p + (rad_(deg) * side * .7 + EZ * z) * r0 * .9, d, n, l, w, pal, 'head', 'king', .10, .10 * side, .20, True, thick=.004, m=8)
for i, deg in enumerate(np.linspace(42, 175, 16)):
    l = np.interp(deg, [40, 90, 140, 176], [.19, .23, .21, .14]); s_ = 1 if i % 2 else -1; pal = 'leaf' if deg < 112 else 'young' if i % 3 == 0 else 'leaf'; wreath(deg, s_, l, l * .33, .8, pal)
    if deg > 56: wreath(deg + 3, -s_, l * .92, l * .31, .3, pal, .8)
    if deg > 78: wreath(deg + 1, s_, l * .95, l * .31, -.8, 'leaf', .9); wreath(deg + 5, s_, l * .8, l * .30, .1, 'young', 1.2)
for deg, C, T, k in SPR:  # sprigs of young leaves on the points, their pale tips stay bare
    for q, sg in ((8, 1), (11, -1), (13, 1)): K.leaf(C[q], T[q] * .8 + tan_(deg) * sg * .7 + EZ * .25, EZ, .165 * k ** .5, .050 * k ** .5, 'young', 'head', 'king', .12, 0., .2, True, thick=.0035, m=7)
for deg, R_, dr, sp in ((151, .100, .0, .2), (121, .086, .02, .9), (92, .074, -.02, .5), (50, .092, .01, .1)):
    p, r0 = near(deg); blossom(p + EZ * (r0 + .030) + rad_(deg) * dr, EZ + rad_(deg) * .25, R_, 'head', True, False, sp)
    d = tan_(deg - 14); q, r1 = near(deg - 11); egg(q + EZ * (r1 + .012) + rad_(deg) * .03, V(.8, 1.25, .8) * R_ * .26, 'bud', 'head', True, EZ + d)
blossom(ring(180, .0, .055), EZ, .150, 'head', False, True, pi / 2)
# ------------------------------------------------------------------ ivy: one stem from the hind foot over the haunch and along the flank into the cloak
IV = []
for y, z, bn in ((.40, -.735, 'bcR'), (.47, -.690, 'bbR'), (.56, -.560, 'bbR'), (.66, -.450, 'bbR'), (.76, -.420, 'baR'), (.88, -.440, 'baR'), (1.01, -.420, 'baR'), (1.08, -.330, 'hips'), (1.06, -.20, 'spine'), (1.00, -.08, 'spine'), (.985, .04, 'spine'), (1.03, .16, 'chest'), (1.11, .26, 'chest')):
    xs_ = np.linspace(.50, 0, 300); fs_ = field(K.base, np.c_[xs_, xs_ * 0 + y, xs_ * 0 + z]); in_ = np.nonzero(fs_ < 0)[0]; IV.append((V(xs_[in_[0]] if len(in_) else xs_[np.argmin(fs_)], y, z), None, bn))  # laid on from the outside
IC = catmull([q[0] for q in IV], 90)
for _ in range(14): IC = IC - np.clip(field(K.base, IC) - .003, -.02, .02)[:, None] * grads(K.base, IC); IC[1:-1] = IC[1:-1] * .7 + (IC[:-2] + IC[2:]) * .15 if _ < 11 else IC[1:-1]  # every step of the stem hugs the skin
IN = grads(K.base, IC); IB = [IV[min(len(IV) - 1, int(i / 89 * (len(IV) - 1) + .5))][2] for i in range(90)]
for i in range(89): b.cap(IB[i], IC[i] + IN[i] * .004, IC[i + 1] + IN[i + 1] * .004, .0125, .0125, .004)
for i in range(17):
    q = int(3 + i * 5.1); T = unit(IC[min(89, q + 2)] - IC[max(0, q - 2)]); n = IN[q]; s_ = np.cross(T, n) * (1 if i % 2 else -1); l = .098 * np.interp(i, [0, 5, 12, 16], [.75, 1.05, 1.1, .9]); K.leaf(IC[q] + n * .014, s_ + T * .55 + n * .16, n, l, l * .50, 'ivy', IB[q], 'ivy', -.10, 0., .18, True, thick=.0035, m=10)
# ------------------------------------------------------------------ bark: thin root strips climb the cannon bones and fade out in points above the joint; small shoots at the ankles
for bn, up, a_, c_, cnt in (('fcR', 'fbR', f[3], f[2], 6), ('bcR', 'bbR', r[3], r[2], 6)):
    e_ = f[1] if bn == 'fcR' else r[1]
    for i in range(cnt):
        a = i * 2 * pi / cnt + .3; d = V(np.cos(a), 0, np.sin(a)); P = []; top = (.94, .70, .86)[i % 3]
        for t in (.0, .34, .66, 1.): o = lerp(a_, c_, t * top + .02); p, n = K.hit(o, d, .2); P.append(p + n * .001)
        K.blade(P, [.016, .017, .013, .003], n, .46, bn, 'barks', 7, .005, False)
    for i in range(4):
        a = (i + .5) * 2 * pi / 4; d = V(np.cos(a), 0, np.sin(a)); P = []; l = (.40, .28, .46, .32)[i]
        for t in (.10, .10 + l * .5, .10 + l): o = lerp(c_, e_, t); p, n = K.hit(o, d, .25); P.append(p - n * .002)
        K.blade(P, [.015, .013, .008, .0015], n, .44, up, 'barks', 7, .008, False)
    for a, up_, l in ((.15, 1.3, .090), (-.9, 1.5, .115), (-2.0, 1.4, .100)): d = V(np.cos(a), 0, np.sin(a)); p, n = K.hit(a_ + V(0, .012, 0), d, .2); K.leaf(p - n * .008, d + V(0, up_, 0), V(0, 1, 0) - d * .3, l, l * .30, 'young', bn, 'king', -.22, 0., .2, True, thick=.0035, m=7)
# ------------------------------------------------------------------ paint
CHEST, DEEP, CREAM = '#97522a', '#612c14', '#e8bf86'
SP = []  # leaf dapples: staggered rows that follow the ribs, biggest in the middle of the flank, every leaf points back and a little down
for k, (y0, y1, z0, z1, m, l) in enumerate(((1.275, 1.262, .03, -.62, 7, .050), (1.205, 1.175, .06, -.66, 8, .056), (1.120, 1.070, .02, -.66, 7, .050))):
    for i in range(m):
        t = i / (m - 1.); y = lerp(y0, y1, t) - .018 * np.sin(pi * t); z = lerp(z0, z1, t); p, n = K.hit(V(0, y - .10, z), V(1, .50, 0) if k == 0 else V(1, .10, 0), .6); d = V(0, -.42 - .25 * t, -1); d = unit(d - n * np.dot(d, n)); SP.append((p, d, np.cross(d, n), l * np.sin(pi * (.20 + .60 * t)) ** .7))
def dapple(A, N, q, P):
    o = np.zeros(len(A))
    for p, d, s_, l in SP: v = A - p; t = (v @ d) / l * .5 + .5; x = np.abs(v @ s_) / l; w = .42 * np.sin(pi * np.clip(t, 0, 1) ** .8); o = np.maximum(o, smooth(.03, -.03, x - w) * (t > 0) * (t < 1) * (np.abs(v @ np.cross(d, s_)) < .10))
    return o * .92, '#f3d9a0', 0.
def rump(A, N, q, P): d = np.hypot((A[:, 0]) / .125, (A[:, 1] - 1.08) / .210); return smooth(1.04, .96, d) * smooth(-.58, -.64, A[:, 2]), CREAM, 0.
def rumpe(A, N, q, P): d = np.hypot((A[:, 0]) / .125, (A[:, 1] - 1.08) / .210); return smooth(1.50, 1.05, d) * smooth(-.54, -.64, A[:, 2]) * .85, '#4a2110', 0.
def bark_mask(P): zz = P[:, 2]; y = P[:, 1] - .12 * smooth(-.35, -.65, zz); return smooth(.0, .16, smooth(.56, .26, y) + (noise3(P * V(1, .16, 1), 34., 2) - .5) * .9 * smooth(.24, .34, y) - .42)
def moss_d(P): A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; return np.min([np.linalg.norm(((A - p) @ R) / q, axis=1) for p, q, R in MOSS], 0)
ear_in = lambda q: np.min([seg_d(q, (C[i] - K.hc) / H, (C[i + 1] - K.hc) / H)[1] - lerp(R[i], R[i + 1], .5) / H * .94 for C, R in K.earc for i in range(len(C) - 1)], 0)
hq = lambda q: np.c_[np.abs(q[:, 0]), q[:, 1:]]
def skinline(yz, w, col='#2a1208'):  # a tapering dark line that lies exactly on the skin of the face. yz in head units
    C = catmull([(K.hit(h(0, y, z), V(1, 0, 0), .4)[0] - K.hc) / H for y, z in yz], 200); T_ = cKDTree(C)
    def fn(A, N, q, P): d, i = T_.query(hq(q), workers=-1); t = i / 199.; return smooth(1.12, .88, d / (w * (1 - .80 * t) * smooth(-.15, .12, t))), col, 0.
    return fn
def star(A, N, q, P):  # the white star of a deer, drawn as a leaf: the same leaf as the dapples on his flank, with fine veins
    x, z = np.abs(q[:, 0]), q[:, 2]; t = (z - .115) / .235; ok = smooth(.1, .3, N[:, 1]) * (q[:, 1] > .0) * (t > 0) * (t < 1); w = .036 * np.interp(t, [0, .06, .20, .38, .62, .84, 1], [.05, .42, .92, 1., .66, .26, .0]); u = x / np.maximum(w, 1e-4); m = smooth(.0025, -.0025, x - w) * ok
    rb = smooth(1.3, .6, x / (.0038 * (1.15 - t))); v = (t * 6.4 - u * .95 * (1 - .30 * u)) % 1; vn = smooth(.13, .04, np.abs(v - .5)) * smooth(.92, .45, u) * smooth(.92, .75, t) * smooth(.03, .12, t); return m, mix(mix(X('#f2dca6'), X('#e6bd7c'), smooth(.4, 1., t)), X('#9a5a2c'), np.maximum(rb, vn * .75)), 0.
def lid_line(A, N, q, P):  # the modelled eyelid carries the same dark line as the rim of the eye, so both meet as one clean edge
    e = K.dec[0]; r = (A - e['o']) / e['z']; x, y = r @ e['u'], r @ e['v']; near = np.linalg.norm(r, axis=1) < 2.2; d = np.full(len(A), 9.); sh = catmull(np.c_[np.vstack([e['shape'], e['shape'][:1]]), np.zeros(len(e['shape']) + 1)], 90)[:-1, :2]
    if near.any(): d[near] = poly(x[near], y[near], sh)
    up = smooth(-.24, .06, y) * smooth(1.35, .85, np.abs(x)); w = .030 + .062 * up; m = np.maximum(smooth(.04, -.03, d - w), smooth(.10, -.06, d - .42) * up); return m, mix(X('#6a381c'), X('#3b1e0e'), smooth(.04, -.03, d - w)), 0.
def low_lid(A, N, q, P):  # the soft lower lid: a pale moist rim and one quiet fold under it
    e = K.dec[0]; r = (A - e['o']) / e['z']; x, y = r @ e['u'], r @ e['v']; near = np.linalg.norm(r, axis=1) < 2.2; d = np.full(len(A), 9.); sh = catmull(np.c_[np.vstack([e['shape'], e['shape'][:1]]), np.zeros(len(e['shape']) + 1)], 90)[:-1, :2]
    if near.any(): d[near] = poly(x[near], y[near], sh)
    lo = smooth(-.10, -.34, y) * smooth(1.05, .70, np.abs(x)); rim = smooth(.18, .12, d) * smooth(.02, .06, d); fold = smooth(.06, .0, np.abs(d - .27)) * .55; return np.maximum(rim * .8, fold) * lo, mix(X('#8a5026'), X('#dcae78'), smooth(.24, .18, d)), 0.
D_ = K.dec[0]; crn = lambda x, y, dx=0., dy=0., dz=0.: tuple((D_['o'] + (D_['u'] * x + D_['v'] * y) * D_['z'] - K.hc) / H + V(dx, dy, dz))[1:]; ic, oc = crn(-1.06, -.27), crn(1.02, .24)
M_ = [lambda A, N, q, P: (smooth(1.13, .90, A[:, 1]) * smooth(.55, .75, A[:, 1]) * smooth(.3, -.3, N[:, 1]) * (np.linalg.norm(q, axis=1) > .7) * .55, '#bd7a42', 0.), lambda A, N, q, P: (smooth(1.12, 1.34, A[:, 1] + .10 * N[:, 1]) * (A[:, 2] < .45) * .8, DEEP, 0.), rumpe, rump, dapple,
    lambda A, N, q, P: (smooth(.40, .0, np.abs(A[:, 0]) / .12) * smooth(.2, .6, N[:, 1]) * (A[:, 2] < .4) * .7, DEEP, 0.),
    # face: dark blaze down the bridge, soft light eye ring, pale throat and chin, a thin closed lip line, the dark tear line of a deer
    lambda A, N, q, P: (smooth(1.40, .70, np.linalg.norm((hq(q) - V(.070, -.060, .400)) / V(.075, .055, .170), axis=1)) * .75, '#cf9a62', 0.),
    lambda A, N, q, P: (smooth(1.40, .70, np.linalg.norm((hq(q) - V(.110, -.060, .060)) / V(.080, .070, .120), axis=1)) * .45, '#c07c42', 0.),
    lambda A, N, q, P: (smooth(.024, -.024, np.abs(q[:, 0]) - np.interp(q[:, 2], [.02, .16, .26, .42, .52], [.070, .044, .036, .038, .046])) * smooth(.15, .55, N[:, 1]) * smooth(.0, .10, q[:, 2]) * (np.abs(q[:, 0]) < .2) * (q[:, 1] > -.1) * .95, '#471f0d', 0.),
    lambda A, N, q, P: (smooth(1.25, .92, np.hypot(((A - K.dec[0]['o']) @ K.dec[0]['u']) / (K.dec[0]['z'] * 1.38), ((A - K.dec[0]['o']) @ K.dec[0]['v'] + .10 * K.dec[0]['z']) / (K.dec[0]['z'] * .74))) * (np.linalg.norm(A - K.dec[0]['o'], axis=1) < .2) * .72, '#d3a066', 0.),
    lambda A, N, q, P: (smooth(-.05, -.75, N[:, 1]) * smooth(-.105, -.150, q[:, 1]) * smooth(-.12, .02, q[:, 2]) * (np.linalg.norm(q * V(1, 1, .7), axis=1) < .5) * (q[:, 1] > -.4), '#e3ba82', 0.),
    lambda A, N, q, P: (smooth(1.25, .75, np.linalg.norm((hq(q) - V(.0, -.150, .465)) / V(.062, .044, .075), axis=1)) * .75, '#d3a068', 0.),
    lambda A, N, q, P: (smooth(1.3, .7, np.linalg.norm((hq(q) - V(.040, -.080, .490)) / V(.040, .026, .050), axis=1)) * .5, '#c9925c', 0.),
    lambda A, N, q, P: (smooth(.0066, .0022, np.abs(P[:, 1] - K.my(P)) / H) * smooth(.30, .36, q[:, 2]) * (np.abs(q[:, 0]) < .2) * (q[:, 2] < .7), '#3a1b0e', 0.),
    skinline([ic, (ic[0] - .008, ic[1] + .022), (ic[0] - .017, ic[1] + .042), (ic[0] - .025, ic[1] + .060)], .0062, '#5e3219'), skinline([oc, (oc[0] + .005, oc[1] - .028), (oc[0] + .002, oc[1] - .048)], .0062, '#5e3219'), low_lid, lid_line, star,
    lambda A, N, q, P: (smooth(.004, -.004, ear_in(hq(q))) * smooth(.0, .3, N[:, 2]), mix(X('#f2d2a4'), X('#a8623e'), smooth(-.008, -.050, ear_in(hq(q)))) * (.82 + .36 * noise3(hq(q) @ align((.86, .24, -.26)) * V(1, .12, 1), 60., 2))[:, None], 0.),
    lambda A, N, q, P: (smooth(.30, .36, hq(q)[:, 0]) * (q[:, 2] < 0) * (q[:, 1] > .05) * smooth(.5, .1, N[:, 2]), '#3a1a0c', 0.)]
def nose(A, N, q, P): a = hq(q); d = np.linalg.norm((a - V(0, -.022, .546)) / V(.070, .044, .046), axis=1); return smooth(1.04, .96, d), '#20120d', 0.
def nostril(A, N, q, P): a = hq(q); return smooth(1.1, .8, np.linalg.norm((a - V(.041, -.023, .550)) / V(.013, .015, .026), axis=1)), '#060302', 0.
def ivy_stem(A, N, q, P): d = cKDTree(IC + IN * .004).query(A, workers=-1)[0]; return smooth(.018, .0145, d), '#4c6a2a', 0.
def bark(A, N, q, P): m = bark_mask(P); _, i, e_ = cracks(P * V(1, .30, 1), .030, 4, .35); g = noise3(P * V(1, .2, 1), 60., 3); col = mix(X('#4a3222'), X('#8a6a44'), .35 * i + .65 * smooth(.3, .7, g)); col = col * (1 - .62 * smooth(.22, .03, e_))[:, None]; return m, mix(col, X('#6f8a3a'), smooth(.60, .72, noise3(P, 13., 3)) * .55), 0.
def mossy(A, N, q, P): d = moss_d(P); g = noise3(P, 70., 3); return smooth(1.16, 1.06, d), mix(X('#33601f'), X('#a4c846'), np.clip(smooth(.25, .8, g) * .7 + .35 * smooth(.2, .9, N[:, 1]) * smooth(1., .4, d), 0, 1)), 0.
K.coat(DEEP, CHEST, CREAM, 'fur', .034, .55, tone=.16, gap=.30, under=lambda A, N: smooth(.50, .78, -N[:, 1]) * (np.linalg.norm((A - K.hc) * V(1, 1, .7), axis=1) > .5 * H) * smooth(.55, .80, A[:, 1]), nose=None, mouthc='#3a1b0e', marks=M_ + [nose, nostril, bark, ivy_stem, mossy], legs='#5a3017', sizef=lambda p: .034 * np.where(np.linalg.norm(p - K.hc, axis=1) < .60 * H, .60, 1.) * np.where(p[:, 1] < .45, .7, 1.))
skin0, pal0 = K._skin, K._pal
def furmap(P):
    """The library map, but the way along each lock is continuous, so the colour has no bands."""
    m = Hero.furmap(K, P); Q = np.stack([l[0] for l in K.locks]); i = m['id']; A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; j = np.clip(np.round(m['t'] * 25).astype(int), 0, 25); a = Q[i, np.maximum(j - 1, 0)]; d = Q[i, np.minimum(j + 1, 25)] - a; m['t'] = np.clip(m['t'] + ((A - Q[i, j]) * d).sum(1) / ((d * d).sum(1) + 1e-9) * (np.minimum(j + 1, 25) - np.maximum(j - 1, 0)) / 25., 0, 1); return m
K.furmap = furmap
FL = align((0, -.50, -1.)); FH = align((0, .22, -1.))
def skin(P, N):
    c_, hm, ro, em = skin0(P, N); on = K.furmap(P)['on'] if K.locks else 0.; mm = smooth(1.16, 1.06, moss_d(P)) * (1 - on); bk = bark_mask(P) * (1 - mm); _, i, e_ = cracks(P * V(1, .30, 1), .030, 4, .35); g = noise3(P * V(1, .2, 1), 60., 3); bh = -.0050 * smooth(.25, .02, e_) + .0030 * (g - .5); mh = (noise3(P, 95., 3) - .5) * .009
    q = K.hp(P); hd = smooth(.62, .52, np.linalg.norm(q * V(1, 1, .8), axis=1)); lg = smooth(.80, .60, P[:, 1]); st = noise3(P @ FL * V(1, .10, 1), 95., 3) * (1 - lg) + noise3(P * V(1, .10, 1), 95., 3) * lg; st = lerp(st, noise3(P @ FH * V(1, .12, 1), 150., 3), hd) - .5; nk = smooth(1.05, .95, np.linalg.norm((hq(q) - V(0, -.022, .546)) / V(.070, .044, .046), axis=1)); fr = (1 - on) * (1 - bk) * (1 - mm) * (1 - nk); c_ = c_ * (1 + .55 * st * fr)[:, None]; hm = hm + .0032 * st * fr
    hm = lerp(lerp(hm, bh, bk * (1 - .6 * on)), mh, mm); return c_, hm, lerp(lerp(ro, .82, bk), .9, mm), em
def pal(p, t, x, P, N, wob=0.):
    c_, hm, ro, em = pal0(p, t, x, P, N, wob); kind = KIND.get(next(k for k, v in K.pals.items() if v is p))
    if kind == 'leaf': v = (t * 8 - x * 1.5) % 1; ln = smooth(.16, .05, np.abs(v - .5)) * smooth(1., .75, x) * smooth(.03, .12, t) * smooth(.97, .75, t); c_ = mix(c_ * (1 - .16 * smooth(.35, .0, v) * (1 - ln))[:, None], X(p['rib']), ln * .26); hm = hm + ln * .0010
    elif kind == 'petal': ln = .5 + .5 * np.sin(x * 22); c_ = mix(c_, X('#d93a52'), ln * smooth(.75, .1, t) * smooth(.05, .2, t) * .22); hm = hm + ln * .0005
    elif kind == 'bark':
        a = x * 2 * pi; Q = np.c_[np.cos(a) * 1.1, np.sin(a) * 1.1, t * 9.]; g = noise3(Q, 2.4, 3); q = np.abs(noise3(Q * V(1, 1, .45) + 9, 3.4, 2) - .5); cr = smooth(.055, .010, q); fade = smooth(.95, .55, t); c_ = c_ * (.80 + .40 * smooth(.3, .7, g) * fade + .20 * (1 - fade))[:, None] * (1 - .55 * cr * fade)[:, None]; hm = hm - .0040 * cr * fade + .0020 * (g - .5) * fade
        if p is K.pals['trunk'] or p is K.pals['brow']: ms = smooth(.35, .75, N @ EY) * smooth(.46, .60, noise3(P, 11., 3) + .06) * smooth(.75, .45, t); c_ = mix(c_, mix(X('#3f7226'), X('#a4c846'), noise3(P, 80., 2)), ms); hm = hm + ms * (.002 + .005 * (noise3(P, 95., 2) - .5))
    elif kind == 'hair': Q = np.c_[x * 7 + wob * 160, t * 1.6, wob * 90 + x]; st = .6 * noise3(Q, 1.7, 3) + .4 * noise3(Q, 4.5, 2); st = smooth(.28, .72, st); c_ = c_ * (.64 + .66 * st)[:, None]; hm = hm + .0034 * st
    elif kind == 'bark2': _, i, e_ = cracks(P * V(1, .30, 1), .030, 4, .35); g = noise3(P * V(1, .2, 1), 60., 3); c_ = c_ * (.78 + .44 * smooth(.3, .7, g))[:, None] * (1 - .5 * smooth(.2, .03, e_))[:, None]; hm = hm - .004 * smooth(.25, .02, e_)
    return c_, hm, ro, em
K._skin, K._pal = skin, pal; K.shade = (.56, .50, .50); K.alive = .10
# ------------------------------------------------------------------ pose: he has just heard something. Weight on three legs, one forefoot lifted in mid step, head up and turned
PO = {}
def leg(side, J, names, knee, cannon=0.):
    """Bend a leg so its knee (or hock) sits at `knee` (dy, dz from rest) and the cannon bone leans `cannon`. With cannon 0 the hoof stays flat on the ground."""
    A, B, C = [V(0, q[1], q[2]) for q in J[:3]]; T = C + V(0, *knee); l1, l2 = np.linalg.norm(B - A), np.linalg.norm(C - B); D = min(np.linalg.norm(T - A), (l1 + l2) * .999); u = unit(T - A); a = np.arccos(np.clip((l1 * l1 + D * D - l2 * l2) / (2 * l1 * D), -1, 1)); th = lambda v: np.arctan2(v[2], -v[1]); sg = np.sign(np.cross(C - A, B - A)[0]); q = th(u); best = None
    for s_ in (1, -1):
        g = q + s_ * a; E = A + l1 * V(0, -np.cos(g), np.sin(g))
        if np.sign(np.cross(T - A, E - A)[0]) == sg: best = E
    r1 = th(B - A) - th(best - A); r2 = th(C - B) - th(T - best) - r1; PO[names[0] + side] = [r1, 0, 0]; PO[names[1] + side] = [r2, 0, 0]; PO[names[2] + side] = [cannon - r1 - r2, 0, 0]
F_, B_ = ('fa', 'fb', 'fc'), ('ba', 'bb', 'bc')
leg('R', f, F_, (.18, .13), .95); leg('L', f, F_, (.0, -.03)); leg('R', r, B_, (.0, -.10)); leg('L', r, B_, (.0, .12))
K.pose = dict(neck=[-.02, .30, 0], head=[.38, .60, .05], tail0=[.1, -.1, 0], **PO, root=[0, -.40, 0])
if os.environ.get("COUNT"):
    from collections import Counter
    C_ = Counter()
    for (q, g, sl), mt, bn, mi in K.parts: C_[list(K.pi)[int(np.asarray(sl)[0, 0] // 2)]] += len(g) * (2 if mi else 1)
    print(C_, sum(C_.values()), len(b.p))
K.save(res=.0068, tris=39000, head_tex=2.0)
