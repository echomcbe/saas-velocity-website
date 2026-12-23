"""SKY 1. STRATALON, the king who has two cloudbanks for arms.
Power: the space between his open wings, there he holds back the wind until it stands over his head like a full sail, with storms charging under the wing tips, Crown Wind.

One idea: he is weather in the shape of an eagle. Near the body his wings are feathers; further out nobody could say where the feather ends and the cloud begins, and the long fingers fray into white mist.
Real animal, still readable at once: a sea eagle, by the hooked beak, the shelf of a brow, the plank-broad wings and the great feet. Everything else is invented.
Habitat in the design: he nests on the highest cliffs, where weather is made. So his colours climb like the sky there: night blue at the shoulder, noon blue along the arm, white cloud outside, and a rose light on the undersides, because up there the sun is always about to rise.
His story in his body: in the worst storm of the century the lighthouse went dark, and eleven boats steered home by his shape in the lightning. Since then the lamp burns in him: his eyes are lighthouse lenses in real sockets, a beam falls from each of them back over his crest, and the eleven lights of those boats still ride round his neck.
His ring: a collar of cloud, held by five white feathers with golden tips.
What cannot be: arms of cloud, and small storms that form under the wing tips and follow him with their own lightning.
Motif: the billow. Big in the wings, medium in the collar, small in the storms.
Colour: night blue, noon blue, white, rose on the edges; lamp gold is the one accent and it is all light."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from skywind import Air
GLOW = '#8fc4ff'
PI = np.pi; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))
PROF = {k: pch(*v) for k, v in dict(
    prim=([0, .06, .22, .46, .60, .74, .90, .96, .988, 1], [.34, .62, .96, 1., .82, .66, .60, .47, .27, .04]),   # finger feather: broad, then stepped in, like a real eagle's
    sec=([0, .08, .35, .78, .91, .975, 1], [.42, .76, 1., 1., .80, .36, .02]),
    cov=([0, .12, .45, .75, .92, 1], [.55, .84, 1., .88, .48, .02]),
    hackle=([0, .18, .45, .78, 1], [.22, .74, 1., .56, .01]),
    lance=([0, .15, .40, .75, 1], [.50, .90, 1., .52, .01]),
    sickle=([0, .10, .32, .62, .86, 1], [.36, .72, 1., .78, .34, .01]),
    tail=([0, .10, .45, .84, .94, .98, 1], [.34, .60, .94, 1., .80, .46, .05]),
    ribbon=([0, .20, .50, .76, .90, 1], [.18, .42, 1., .84, .46, .01])).items()}

def along(m): return np.r_[np.linspace(0, .84, m - 3), .92, .97, 1.]   # finer steps at the tip, so feathers end round and soft
class Eagle(Beast):
    """Feathers as fine sheets: free ones for wing and tail, hugging ones that lie on the body."""
    hugs = []
    def _eyes(s, iris, one, S=1024):
        """A real eyeball: a dome that sits in the socket behind the sculpted lids. Same picture layout as the library (x -1.5..1.5, y 1.1..-1.1), so blinking works."""
        e = s.ball; nx, ny = 61, 45; X, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; k = e['R'] / e['z']; Z = np.sqrt(np.clip(k * k - X * X - Y * Y, .02, None)); D = e['u'] * X[:, None] + e['v'] * Y[:, None] + e['d'] * Z[:, None]; p = e['c'] + D * e['z']; n = unit3(D)
        ok = poly(X, Y, e['shape']) < .10; g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].any(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[X[ix] / 3 + .5, .5 - Y[ix] / 2.2]
        q = np.cross(p[g[:, 1]] - p[g[:, 0]], p[g[:, 2]] - p[g[:, 0]]).sum(0); g = g if q @ e['d'] > 0 else g[:, ::-1]; m = V(-1, 1, 1)
        y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) * 3, (.5 - y) * 2.2; dx, dy = x + .09, y + .08; ro = np.hypot(dx, dy) / .84; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), ro * .10], 2).reshape(-1, 3)
        st = (noise3(un, 9., 3) - .5).reshape(S, S)   # a lighthouse lens: rings of glass round the lamp
        C = ramp(['#fffbe0', '#ffe98e', '#ffc63a', '#f2901c', '#a8481a', '#4a1c2c'], np.clip((ro.ravel() - .36) / .62 + .06 * st.ravel(), 0, 1)).reshape(S, S, 3); k = (ro - .36) / .105; f_ = k - np.floor(k); C = C * (1 + .30 * (.55 - f_) - .42 * smooth(.84, .96, f_) * smooth(.40, .46, ro))[..., None]; C = C * (1 + .16 * np.cos(an * 14) * smooth(.40, .60, ro))[..., None]
        C = C * (1.06 - .40 * smooth(-.10, .66, y))[..., None]; C = mix(C, hexc('#1c1038'), smooth(.93, 1.02, ro)); pu = smooth(.375, .345, ro); C = mix(C, hexc('#120d30'), pu); C = mix(C, hexc('#ffd877'), .75 * pu * np.exp(-((dx - .04) ** 2 / .012 + (dy + .21) ** 2 / .004)))
        E = C * (.50 * (1 - pu) * smooth(1., .90, ro) * smooth(.75, -.1, y))[..., None]; C = mix(C, hexc('#ffffff'), .95 * smooth(1.25, .55, np.hypot((x + .33) / .125, (y - .16) / .135)))
        col = Image.fromarray((np.dstack([srgb(C.clip(0, 1)), np.ones((S, S))]) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.34)
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('vane'): k = np.floor((t - x * .26) * p['vane']); q = np.sin(k * 12.9898 + 4.1) * 43758.5453; c = c * (1 + .20 * (q - np.floor(q) - .5))[:, None]; hm = .0006 * (q - np.floor(q)); h = h + hm * (p['vane'] > 40)
        if p.get('soft'): c = mix(c, c * V(.70, .80, .95), smooth(.55, 1., x) * p['soft'])
        if p.get('bars'):
            col, at, wd = p['bars']
            for a in at: c = mix(c, hexc(col), smooth(wd, wd * .55, np.abs(t - a - .035 * (1 - x))) * .62)
        if p.get('under'): c = c * (1 - p['under'] * smooth(.45, .05, t))[:, None]
        if p.get('tip'): c = mix(c, hexc(p['tip'][0]), smooth(p['tip'][1], p['tip'][1] + .05, t + (p['tip'][2] if len(p['tip']) > 2 else .05) * x * x))
        if p.get('horn'):  # beak: soft yellow cere, a darker hook, a dark nostril slit
            q = s.hp(P); ax = np.abs(q[:, 0]); y, z = q[:, 1], q[:, 2]; up_ = y > -.050 - .10 * np.maximum(z - .24, 0); cz = z - .262 + .16 * (y - .02); ce = smooth(.004, -.004, cz) * up_; tp = np.clip((z - .262) / .145 + np.maximum(.03 - y, 0) * 3.2 * smooth(.300, .365, z), 0, 1.6)
            c = ramp(['#f9ac28', '#ee9420', '#b9641a', '#4f2d17', '#20140e'], tp / 1.25) * (1 + .10 * np.sin(z * 230 + y * 90) * smooth(.2, .5, tp))[:, None]; c = mix(c, hexc('#ffdc7c'), ce); c = c * (1 - .68 * np.exp(-(cz / .0045) ** 2) * up_)[:, None]; h = h - .0022 * np.exp(-(cz / .004) ** 2) + .0018 * ce
            n_ = np.hypot((z - .236 - .45 * (y - .038)) / .0085, (y - .038) / .020); c = mix(c, hexc('#2c1406'), smooth(1.15, .80, n_) * (ax > .008)); c = c * (1 - .5 * smooth(-.048, -.060, y) * (z < .335) * up_)[:, None]
        return c, h, r, e
    def _skin(s, P, N):
        hd = (np.linalg.norm(P - s.hc, axis=1) < .33) & (P[:, 1] > s.hc[1] - .20); out = [np.zeros((len(P), 3)), np.zeros(len(P)), np.zeros(len(P)), np.zeros((len(P), 3))]
        for m, tex in ((hd, 'fur'), (~hd, 'feather')):
            if m.any(): s.coatf['tex'] = tex; [o.__setitem__(m, q) for o, q in zip(out, super()._skin(P[m], N[m]))]
        return tuple(out)
    def grid(s, G, S, X, n, pal, bone, mirror=True, back=True, th=.004):
        """G: (across, along, 3) points of a sheet, n: the way its good side looks."""
        a, m = G.shape[:2]; du = np.gradient(G, axis=1); dv = np.gradient(G, axis=0); nn = unit3(np.cross(dv, du)); sg = np.sign((nn * n).sum()) or 1.; nn = nn * sg; o = (th * (1.02 - np.abs(X) ** 2))[:, None, None]
        f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = (G + nn * o).reshape(-1, 3); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0); f = f if q @ (nn.reshape(-1, 3).sum(0)) > 0 else f[:, ::-1]
        sv, xv = np.tile(S, a), np.repeat(np.abs(X), m)
        if back: v = np.vstack([v, (G - nn * o).reshape(-1, 3)]); f = np.vstack([f, f[:, ::-1] + a * m]); sv, xv = np.r_[sv, sv], np.r_[xv, xv]
        s.parts.append(((v, f, np.c_[sv * .9995 + 2 * s.T(pal), xv]), 8, bone, mirror))
    def quill(s, p, d, n, L_, w, pal, bone, prof='cov', bend=0., side=0., camber=.12, twist=0., lead=1., trail=1., mirror=True, back=True, m=12, nx=5, th=.004, path=None):
        """A free feather. bend: tip towards n, side: sideways sweep, twist: one edge up like a louvre, lead / trail: width of the two halves."""
        t = along(m); X = np.linspace(-1, 1, nx)
        if path is None: d = unit(V(*d)); n = unit(V(*n) - d * np.dot(V(*n), d)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]
        else: C = bez(path, t); n = np.array([lerp(V(*n[0]), V(*n[1]), q) for q in smooth(.1, .6, t)])
        T = unit3(np.gradient(C, axis=0)); N_ = unit3(n - T * (T * n).sum(1)[:, None]); n = N_.mean(0); Q = np.cross(T, N_); W = PROF[prof](t) * w
        G = np.stack([C + Q * (W * x * (lead if x < 0 else trail))[:, None] + N_ * (camber * W * (.5 - x * x) + twist * W * x)[:, None] for x in X]); s.grid(G, t, X, n, pal, bone, mirror, back, th)
    def hug(s, p, d, n, L_, w, pal, bone, prof='cov', off=.004, lift=.014, camber=.10, side=0., mirror=True, m=7, nx=5, path=None):
        """A feather that lies on the body and only lifts at its tip. Laid down all together in lay()."""
        t = along(m); X = np.linspace(-1, 1, nx)
        if path is None: n = unit(n); d = unit(V(*d) - n * np.dot(V(*d), n)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + q * (side * L_ * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); Q = np.cross(T, n)
        else: C = path(t); T = unit3(np.gradient(C, axis=0)); Q = unit3(np.cross(T, np.array([n(q) for q in C])))
        W = PROF[prof](t) * w; G = np.stack([C + Q * (W * x)[:, None] for x in X]); O = np.stack([off + lift * t ** 1.6 + camber * W * (1 - x * x) - .016 * (1 - smooth(0, .30, t)) for x in X]); s.hugs.append((G, O, t, X, pal, bone, mirror, s.base))
    def lay(s):
        for A in {id(g[-1]): g[-1] for g in s.hugs}.values():
            H_ = [g for g in s.hugs if g[-1] is A]; P = np.concatenate([g[0].reshape(-1, 3) for g in H_]); O = np.concatenate([g[1].ravel() for g in H_]); i = 0
            for _ in range(4): P = P - grads(A, P, .004) * np.clip(field(A, P), -.05, .05)[:, None]
            P = P + grads(A, P, .006) * O[:, None]
            for G, _, t, X, pal, bone, mir, _ in H_: k = G.shape[0] * G.shape[1]; g = P[i:i + k].reshape(G.shape); i += k; nn = grads(A, g[len(X) // 2, len(t) // 2][None])[0]; s.grid(g, t, X, nn, pal, bone, mir, False, 0.)
        s.hugs = []
    def loft(s, top, low, wid, pal, bone, n=26, seg=22, ridge=.30):
        """Beak half between an upper and a lower outline (y, z in head units). The section is an egg with a keel on top."""
        t = np.linspace(0, 1, n); A_, B_ = [catmull([(0, *q) for q in c], n) for c in (top, low)]; w = pch(np.linspace(0, 1, len(wid)), wid)(t); a = np.arange(seg) / seg * 2 * PI; c, sn = np.cos(a), np.sin(a); M_, U = (A_ + B_) / 2, (A_ - B_) / 2; vv = (c + 1) / 2 if ridge > 0 else (1 - c) / 2; wx = np.sign(sn) * np.clip(1 - vv ** (1.9 - ridge), 0, 1) ** .72 * np.clip(vv / .10, 0, 1) ** .5
        v = s.hc + s.H * (M_[:, None] + U[:, None] * c[None, :, None] + V(1, 0, 0) * (w[:, None] * wx[None])[..., None]); v = np.vstack([v.reshape(-1, 3), s.hc + s.H * M_[0], s.hc + s.H * M_[-1]]); f = []
        for i in range(n - 1):
            for j in range(seg): k = (j + 1) % seg; f += [[i * seg + j, i * seg + k, (i + 1) * seg + j], [i * seg + k, (i + 1) * seg + k, (i + 1) * seg + j]]
        f += [[n * seg, (k + 1) % seg, k] for k in range(seg)] + [[n * seg + 1, (n - 1) * seg + k, (n - 1) * seg + (k + 1) % seg] for k in range(seg)]; f = np.array(f); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f].mean(1) - v.mean(0))).sum() > 0 else f[:, ::-1]
        s.parts.append(((v, f, np.c_[np.r_[np.repeat(t, seg), 0, 1] * .9995 + 2 * s.T(pal), np.zeros(len(v))]), 8, bone, False))

class Sky(Eagle):
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('horn'):   # the beak: glass of a lamp, light at the root and dusk at the hook
            q = s.hp(P); y, z = q[:, 1], q[:, 2]; k = np.clip((z - .10) / .30 + np.maximum(-.02 - y, 0) * 2.6 * smooth(.27, .36, z), 0, 1); c = ramp(['#ffeab0', '#ffcf5a', '#ffab30', '#ee6f2c', '#9a3352', '#3c1f5c'], k); n_ = np.hypot((z - .200 - .45 * (y - .038)) / .0085, (y - .038) / .020); c = mix(c, hexc('#5a2418'), smooth(1.15, .80, n_) * (np.abs(q[:, 0]) > .008)); e = c * (.24 * smooth(.75, .0, k))[:, None]; h = h * 0
        if p.get('cloud'):
            li = .5 + .5 * (N @ unit(V(.15, .88, .45))); n = noise3(P, 8., 3) - .5; f_ = noise3(P + 3, 24., 3) - .5; k = np.clip(li * 1.10 - .04 + .26 * n + .10 * f_, 0, 1); h = h + .0045 * f_
            c = ramp(['#5f8ae0', '#97bdf8', '#d8e8ff', '#ffffff', '#ffffff'], k); ro_ = smooth(.46, .10, li) * smooth(-.16, .20, n + .10); c = mix(c, hexc('#ff9fa6'), .78 * ro_); c = mix(c, hexc('#ffd9cf'), .55 * smooth(.62, .40, li) * smooth(.22, .42, li)); e = c * (.05 + .16 * ro_)[:, None]
        if p.get('storm'):   # a thunderhead no bigger than a cushion, lit from inside
            A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; li = .5 + .5 * (N @ unit(V(.15, .88, .45))); n = noise3(P, 13., 3) - .5; f_ = noise3(P + 3, 30., 3) - .5; k = np.clip(li * 1.05 + .30 * n, 0, 1); h = h + .0040 * f_; c = ramp(['#1b1d55', '#33368c', '#5f62c8', '#a4a6f0', '#e6e4ff'], k); d = BOLT.query(A_, workers=-1)[0]; gl = np.exp(-(d / .060) ** 2) * np.clip(.60 + 2.0 * n, 0, 1.2); c = mix(c, hexc('#dcd8ff'), np.clip(gl * .8, 0, 1)); e = hexc('#b4b6ff') * (gl * .60)[:, None]
        return c, h, r, e
K = Sky('sky_01'); b = K.b; B = b.bone
NIGHT, ROYAL, DAY, SKY, PALE, WHITE, GOLD = '#0e2158', '#1c49a4', '#3a80da', '#8cc4f7', '#d3e9ff', '#ffffff', '#ffbe3a'
def pal(n, c, bars=None, under=0., tip=None, horn=False, vane=0, soft=0., **k): K.pal(n, c, **k); K.pals[n].update(bars=bars, under=under, tip=tip, horn=horn, vane=vane or (0 if horn or not k.get('barbs') else 46 if n in ('prim', 'sec', 'tail', 'stream') else 20), soft=soft)
pal('prim', [ROYAL, DAY, SKY, WHITE, WHITE], rib='#ffffff', barbs=.35, bars=(ROYAL, (.40, .54), .022)); pal('sec', [ROYAL, DAY, SKY, WHITE], rib='#eaf5ff', barbs=.35, bars=(ROYAL, (.52, .68), .026))
pal('gcov', [ROYAL, '#2f6bcb', DAY, SKY], rib='#bfe0ff', barbs=.3, under=.35, tip=(PALE, .90)); pal('mcov', [NIGHT, ROYAL, '#2c66c8'], barbs=.3, under=.4, rim='#5f9fea', rimw=.10); pal('gilt', ['#b06a10', '#e79a20', '#ffc244'], barbs=.2, rim='#ffe294', rimw=.10); pal('lcov', [NIGHT, '#1a3f90', ROYAL], barbs=.25, under=.4, rim='#5f9fea', rimw=.10); pal('marg', [NIGHT, '#1b4296', '#2a5fc0'], barbs=.2, under=.3, rim='#7db8f5', rimw=.12)
pal('body', [NIGHT, '#1a4094', ROYAL], barbs=.25, under=.45, rim='#5a9ae8', rimw=.12); pal('front', [ROYAL, DAY, '#6fb0f0'], barbs=.25, under=.45, rim='#cfe7ff', rimw=.13); pal('leg', [NIGHT, '#173784', '#2356b2'], barbs=.25, under=.30, rib='#3f78cc', rim='#4f8edb', rimw=.10)
pal('hack', ['#b9d2ee', '#f2f8ff', WHITE], rib='#ffffff', barbs=.2, under=.25, soft=.55); pal('face', ['#e4eefb', WHITE, WHITE], barbs=.15, under=.12); pal('dark', ['#0d1c48', NIGHT, '#1c3c86'], barbs=.2, under=.2); pal('hack1', [SKY, PALE, WHITE], rib='#ffffff', barbs=.2, under=.30, soft=.5); pal('hack2', [NIGHT, ROYAL, DAY, SKY], rib='#bfe0ff', barbs=.2, under=.30); pal('wind', ['#5f9fe6', '#c4e0fb', WHITE, WHITE], rib='#ffffff', barbs=.3, under=.35, soft=.6, tip=(GOLD, .90)); pal('crest', ['#e8f1fc', WHITE, WHITE, '#ffe7a8', '#ffb428'], rib='#ffffff', barbs=.25, under=.20, soft=.5, glow=(0, .10)); pal('crown', ['#dfeafa', WHITE, WHITE], rib='#ffffff', barbs=.15, under=.10, soft=.40); pal('brow', ['#0a1742', '#10235e', '#1b3f8f', '#2a5fc0'], barbs=.2, rib='#2f5fb4', rim='#3f74c8', rimw=.10)
pal('tail', [SKY, WHITE, WHITE, WHITE], rib='#e9f4ff', barbs=.35, soft=.4, bars=(ROYAL, (.80,), .055), under=.2); pal('stream', [WHITE, PALE, SKY, DAY, ROYAL], rib='#ffffff', barbs=.3, rim='#e8f4ff', rimw=.14, tip=(GOLD, .93)); pal('beak', ['#ffd55a', '#ffc13a', '#f59a1c', '#8a4a12', '#3c2210'], horn=True, rough=.42); pal('claw', ['#5a4326', '#2a2018', '#0f0c0c'], rough=.4); pal('gape', ['#f0a426', '#ffc04a', '#ffd98c'], rough=.45); pal('dusk0', ['#2a4682', '#456bab', '#7f9fcf'], barbs=.3, under=.15); pal('dusk1', ['#5f82b8', '#8eaed8', '#c3d6ee'], barbs=.3, under=.15); pal('dusk2', ['#a9c1e0', '#d2e0f2', WHITE], barbs=.3, under=.12); pal('tongue', ['#a83844', '#e2707a'])

for n_, q, rim in (('prim', ['#3f8cec', '#9ccbff', WHITE, WHITE], '#ffffff'), ('sec', ['#3f8cec', '#9ccbff', WHITE, WHITE], '#ffffff'), ('gcov', ['#2660c4', '#4a98f0', '#a9d6ff'], '#d9efff'), ('mcov', ['#1a357e', '#2a62c4', '#4f9cf0'], '#8cc8ff'), ('lcov', ['#101a4e', '#1a2f7c', '#2a55b4'], '#5a9ae8'), ('marg', ['#0c1340', '#152566', '#234698'], '#5a9ae8'),
    ('body', ['#101a4e', '#1c3888', '#2f68c8'], '#5a9ae8'), ('front', ['#2a62c4', '#6db4f8', '#e2f2ff'], '#ffffff'), ('leg', ['#101a4e', '#1c3888', '#3a78d8'], '#6db4f8'), ('hack1', [SKY, PALE, WHITE], None), ('hack2', ['#1c3888', '#3a80e0', '#a9d6ff'], '#d9efff'), ('tail', ['#2a62c4', '#7dbcf8', WHITE, WHITE], '#ffffff'), ('stream', ['#3a80e0', '#9ccbff', WHITE, '#ffd3cb', '#ffb0b2'], '#ffffff')): K.pals[n_].update(c=q, bars=None, tip=None, rim=rim)
K.pals['wind'].update(c=['#dfeaff', WHITE, WHITE, WHITE], tip=(GOLD, .84)); K.pals['crest'].update(c=[WHITE, WHITE, '#fff0c0', '#ffd468', '#ffb42e'], glow=(0, .55)); K.pals['claw'].update(c=['#ffb42e', '#ffd468', '#fff0c0'], glow=(.15, .55)); K.pals['gape'].update(c=['#ee8f2c', '#ffb648', '#ffd98c']); K.pals['brow'].update(c=['#0c1340', '#152566', '#234698', '#3a78d8'])
for n_, q, g in (('dusk0', ['#ff9d2e', '#ffc23a', '#ffe27a'], .55), ('dusk1', ['#ffc23a', '#ffe27a', '#fff3c4'], .35), ('dusk2', ['#ffe3a0', '#fff6dc', WHITE], .14)): K.pals[n_].update(c=q, glow=g)
pal('cloud', [WHITE], rough=.8); K.pals['cloud']['cloud'] = 1; pal('collar', [WHITE], rough=.8); K.pals['collar']['cloud'] = 1; pal('storm', ['#33368c'], rough=.8); K.pals['storm']['storm'] = 1; pal('lamp', ['#fff3c0', '#ffd468'], glow=1., rough=.4); pal('bolt', ['#ffffff', '#ffffff', '#c9c4ff'], glow=1., rough=.4)
AIR = Air(K, ('#ffffff', '#e2eeff', '#bcd4fb', '#ffc9cf'), glow=.12)
# ---- body: broad keel chest, short back, strong hips. Leaning back on the air, wings braking
PIT = 27; c = V(0, 1.05, 0); R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); H = .97; hc = V(0, 1.69, .635); K.H, K.hc, K.S, K.L = H, hc, 1.2, .5
N0, N1 = c + fw * .33 + up * .10, V(0, 1.475, .455); T0 = c - fw * .54 + up * .03; K.nk, K.nb, K.tail = [N0, N1], N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .22); B('spine', 'hips', c); B('chest', 'spine', c + fw * .14); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.12, -.08) * H); B('jaw', 'head', hc + V(0, -.075, .06) * H); B('tail0', 'hips', T0)
b.ell('chest', c + fw * .17, [.325, .295, .340], .08, R_); b.ell('chest', c + fw * .13 - up * .13, [.230, .205, .300], .10, R_); b.ell('spine', c - fw * .14, [.265, .245, .330], .10, R_); b.cap('hips', c - fw * .30, T0, .175, .075, .12)
b.chain(['neck', 'neck', 'head'], [N0 - fw * .05, N1, hc + V(0, -.03, -.05)], [.235, .175, .125], .12)
TRUNK = b.arrays()   # body and neck alone: collar and body rows are laid on this, so they pass cleanly under wing and thigh
# ---- wing skeleton. u runs along the wing: 0 shoulder, .28 elbow, .58 wrist, 1 tip of the hand
Ukey = [0, .28, .58, 1.]; ARM = [V(.235, 1.27, .06), V(.62, 1.56, -.20), V(1.12, 2.16, .10), V(1.50, 2.46, .06)]; ROOT = [pch(Ukey, [p[i] for p in ARM]) for i in range(3)]; root = lambda u: np.array([float(r(u)) for r in ROOT])
PHI = pch([0, .14, .28, .46, .58, .70, .80, .90, 1.], [-86, -77, -67, -53, -40, -14, 14, 40, 63]); DZ = pch([0, .3, .6, 1.], [-.62, -.52, -.34, -.16]); LEN = pch([0, .15, .40, .58, .75, .90, 1.], [.54, .70, .84, .92, 1.10, 1.10, .94]); RAD = pch(Ukey, [.140, .098, .066, .028]); THK = pch(Ukey, [.105, .068, .044, .020]); FACE = V(-.34, .10, 1)
wdir = lambda u: unit(V(np.cos(np.radians(PHI(u))), np.sin(np.radians(PHI(u))), DZ(u))); wb = lambda u: 'waR' if u < .28 else 'wbR' if u < .58 else 'wcR'
def wn(u): d = wdir(u); return unit(FACE - d * (FACE @ d))
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', ARM[0] * m_); B('wb' + s_, 'wa' + s_, ARM[1] * m_); B('wc' + s_, 'wb' + s_, ARM[2] * m_)
b.ell('chest', ARM[0] + V(-.03, -.05, .02), [.120, .165, .165], .10, rot(-20, 0, -30))
for i in range(12): a, e = i / 12, (i + 1) / 12; b.slab(wb((a + e) / 2), root(a), root(e), float(RAD(a)), float(RAD(e)), wn((a + e) / 2), float(THK((a + e) / 2) / RAD((a + e) / 2)), .07 if i < 2 else .02)
# ---- legs: feathered drumstick, bare golden shank, a foot that can hold a mountain goat
LEG = [c - fw * .06 - up * .08 + V(.172, 0, 0), V(.282, .66, .20), V(.276, .355, -.030), V(.292, .085, .065)]
for q, s_ in ((-1, 'L'), (1, 'R')):
    par = 'hips'
    for n_, p in zip(('ba', 'bb', 'bc', 'bd'), LEG): par = B(n_ + s_, par, p * V(q, 1, 1))
b.cap('baR', LEG[0], LEG[1], .158, .112, .07); b.ell('bbR', lerp(LEG[1], LEG[2], .20), [.106, .160, .138], .05, align(LEG[2] - LEG[1])); b.cap('bbR', LEG[1], LEG[2], .108, .044, .05); b.ell('bcR', LEG[2], [.050, .054, .054], .03); b.cap('bcR', LEG[2], lerp(LEG[2], LEG[3], .55), .042, .034, .03); b.cap('bcR', lerp(LEG[2], LEG[3], .55), LEG[3], .034, .046, .03)
CLAW = []
def foot(j, k=1.):
    b.ell('bdR', j + V(0, -.028, .006), V(.056, .040, .060) * k, .025)
    for a, l, r in ((-34, .225, .030), (2, .262, .033), (38, .215, .030), (178, .165, .032)):
        d = V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))); g = lambda t, y: V(j[0], y, j[2]) + d * l * t * k; J = [g(.12, .058), g(.42, .062), g(.74, .040), g(1., .036)]
        for i in range(3): b.cap('bdR', J[i], J[i + 1], (r * (1.08 - .10 * i)) * k, (r * (.98 - .10 * i)) * k, .014)
        for t in (.42, .74): b.ell('bdR', g(t, .064 - .026 * (t > .5)), V(.030, .021, .026) * k * (1.05 - .2 * (t > .5)), .010, rot(0, a)); b.ell('bdR', g(t - .10, .022), V(.026, .020, .036) * k, .012, rot(0, a))
        CLAW.append((J[3], d, l * k))
foot(LEG[3], 1.12)
# ---- head: flat crown, shelf of a brow, deep eye, cheeks that run into the neck
e, cc = K._e, K._c
e('head', (0, .006, -.030), (.150, .124, .195), .05); e('head', (0, .040, .070), (.108, .092, .120), .06); e('head', (.070, -.055, .010), (.085, .085, .120), .06); cc('head', (0, .012, .10), (0, .004, .160), .086, .066, .05); e('jaw', (0, -.072, .090), (.068, .038, .120), .04); cc('head', (.034, -.040, .175), (.100, -.052, .030), .036, .046, .05); h = K.h
# the eye: a hollow under the brow, a round ball lying in it, lids drawn over the ball. It looks level and far away
ED = unit(V(.82, .0, .57)); EU = unit(np.cross(V(0, 1, 0), ED)); EV = np.cross(ED, EU); ca, sa = np.cos(np.radians(8)), np.sin(np.radians(8)); EU, EV = EU * ca + EV * sa, EV * ca - EU * sa; EZ = .076 * H; ER = 1.70 * EZ
LID = catmull(np.array([(x, y, 0) for x, y in ((-1.08, -.16), (-.80, .26), (-.34, .52), (.20, .60), (.70, .47), (1.00, .10), (.92, -.34), (.55, -.68), (.0, -.82), (-.52, -.70), (-.88, -.44), (-1.08, -.16))]), 34)[:-1, :2]
S0 = K.drop(b.arrays(), h(.108, .020, .116)[None], ED)[0]; EC = S0 - ED * (ER - .002 * H); b.cut('head', S0 + (ED * .030 - EU * .002) * H, np.array([.116, .098, .056]) * H, .022 * H, np.stack([EU, EV, ED], 1)); b.ell('head', EC, [ER - .003] * 3, .012 * H)
K.ball = dict(c=EC, R=ER, z=EZ, u=EU, v=EV, d=ED, shape=LID); RIM = np.array([EC + EU * x * EZ + EV * y * EZ + ED * np.sqrt(ER ** 2 - (x * x + y * y) * EZ ** 2) for x, y in LID]); lr = lambda y: (.0066 + .0060 * float(smooth(-.35, .45, y))) * H
for i in range(len(RIM)): j = (i + 1) % len(RIM); b.cap('head', RIM[i], RIM[j], lr(LID[i, 1]), lr(LID[j, 1]), .009 * H)
K.dec.append(dict(o=EC + ED * ER, d=ED, u=EU, v=EV, z=EZ * 1.25, shape=LID, paint=None, bone='head')); K.nz = .4
# the brow: a heavy ridge that hangs over the eye and throws its shadow on it
BROW = [h(.020, .066, .226), h(.096, .072, .150), h(.150, .082, .054), h(.170, .108, -.075)]
for (p, q), (r0, r1) in zip(zip(BROW, BROW[1:]), ((.010, .026), (.026, .027), (.027, .010))): b.cap('head', p, q, r0 * H, r1 * H, .022 * H)
K.freeze()
# ---- beak: long straight cere, then the hook
K.loft([(.074, .110), (.086, .190), (.088, .255), (.071, .318), (.028, .372), (-.042, .400), (-.126, .387)], [(-.048, .110), (-.054, .190), (-.055, .258), (-.057, .304), (-.074, .337), (-.098, .359), (-.130, .382)], [.050, .064, .055, .046, .035, .020, .003], 'beak', 'head', ridge=.30, seg=24)
K.loft([(-.044, .100), (-.049, .185), (-.050, .250), (-.055, .295), (-.072, .325)], [(-.080, .100), (-.088, .185), (-.089, .250), (-.084, .295), (-.078, .327)], [.030, .050, .042, .026, .003], 'beak', 'jaw', n=18, seg=16, ridge=-.30)
# ---- storm marking: one dark sickle of a brow over the eye, its point streaming into the crest; under it the mark splits like a gust, one arm back, one hooked down the cheek
on = lambda *yz: [tuple((K.hit(h(0, y, z), V(1, 0, 0), .4)[0] - hc) / H) for y, z in yz]   # points on the cheek, given height and depth
def gust(pts, w0, w1, fade, col='#13265f'):
    """A painted sweep that starts full and dark and dissolves into single feathers."""
    C = catmull([V(*p) for p in pts], 300); T_ = cKDTree(C)
    def fn(A, N, q, P): d, j = T_.query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=-1); t = j / 299.; n = noise3(P * V(1, 1, .22), 95., 2) - .5; w = lerp(w0, w1, t ** .8) * (1 + (.25 + 1.5 * t) * n); s_ = .10 + .55 * t; return smooth(1 + s_, 1 - s_, d / np.maximum(w, 1e-5)) * smooth(1.02, fade, t + .35 * n * t), col, 0.
    return fn
STR = on((.004, .070), (-.004, .030), (-.004, -.030), (.010, -.105)); MOU = on((-.060, .180), (-.062, .135), (-.068, .085), (-.080, .042))
for y0, y1, y2, y3, sg in ((-.0560, -.0570, -.0605, -.0720, 1), (-.0700, -.0705, -.0720, -.0775, -1)):   # the corner of the mouth: a soft lip, half sunk in the cheek, closes from the beak back under the eye
    sk = on((y1, .165), (y2, .115), (y3, .066)); k = np.array([.0070, .0105, .0120, .0110, .0078, .0016]) * (1. if sg > 0 else .88); K.hard2([h(.020, y0, .262), h(.046, y0, .212)] + [h(x - kk * .52, y, z) for (x, y, z), kk in zip(sk[:1], k[2:])] + [h(x - kk * .50, y, z) for (x, y, z), kk in zip(sk[1:], k[3:])] + [h(sk[2][0] - .003, y3 - .0045, .036)], k * H, 'gape', 'head', n=34, seg=12, up=(0, 1, 0))
C_ = catmull([V(*p) for p in STR], 60)
for i in range(9):   # behind the eye the white turns to dusk and back again, feather by feather, laid like roof tiles
    t = .12 + .100 * i
    for row in range(6):
        dy = .030 - .0165 * (row + .5 * (i % 2)); q = C_[min(59, int(t * 59))]; p, n = K.hit(h(0, q[1] + dy * (1 + .35 * t), q[2]), V(1, 0, 0), .4)
        if np.linalg.norm(p - EC - ED * ER) < 1.34 * EZ: continue
        k = abs(dy + .008) / .036 + 1.1 * max(0, t - .50) + .5 * max(0, .42 - t); K.hug(p, (.10, .10 * (t - .2) + dy * 1.6, -1), n, lerp(.058, .088, t) * H, lerp(.0115, .0150, t) * H, 'dusk0' if k < .34 else 'dusk1' if k < .72 else 'dusk2', 'head', 'lance', .0005, .012, .20, m=7, nx=3)
def lids(A, N, q, P):
    """The dark lid line sits exactly where the skin meets the ball: full along the upper lid, a breath along the lower one."""
    D = A - EC; g = np.linalg.norm(D, axis=1) - ER; up = smooth(-.75, .30, D @ EV / EZ); w = (.0035 + .0125 * up) * H * lerp(.45, 1., smooth(-1.15, -.35, D @ EU / EZ)); near = smooth(1.75, 1.35, np.hypot(D @ EU, D @ EV) / EZ) * (D @ ED > 0); return smooth(1.12, .82, g / w) * near * (.25 + .75 * up), '#0b0f2a', 0.
def ridge(A, N, q, P): R_ = catmull(BROW, 200); d, j = cKDTree(R_).query(A, workers=-1); t = j / 199.; lo_ = smooth(.010, -.004, (A - R_[j])[:, 1] / H); return smooth(1.12, .88, d / (lerp(.34, 1., lo_) * (.024 + .018 * np.sin(PI * np.clip(t * .8 + .1, 0, 1))) * H)) * smooth(1.0, .86, t), '#121d56', 0.
def cap_(A, N, q, P): g = np.array([(p - hc) / H for p in BROW]); bx = np.interp(q[:, 2], g[::-1, 2], g[::-1, 0]); return smooth(-.010, -.022, np.abs(q[:, 0]) - bx) * smooth(.045, .065, q[:, 1]) * smooth(-.22, -.16, q[:, 2]) * smooth(.26, .22, q[:, 2]), '#eef4fc', 0.
# brow feathers, laid like roof tiles along the ridge; the last ones stream off into the crest
bl = lambda t: catmull(BROW, 60)[int(round(np.clip(t, 0, 1) * 59))]
for row, (up_, n_, L0, L1, w0, w1) in enumerate(((-.35, 9, .070, .125, .0105, .0150), (.35, 10, .070, .135, .0110, .0155), (.95, 10, .060, .125, .0110, .0150))):
    for i in range(n_):
        t = (i + .5 * (row % 2)) / n_ * (.70 if row == 0 else .84); p0 = bl(t); dr = unit(bl(t + .06) - bl(t - .06)); o_ = unit(np.cross(dr, V(0, 1, 0))); o_ = o_ if o_[0] > 0 else -o_; p, n = K.hit(p0, o_ * np.cos(up_) + V(0, 1, 0) * np.sin(up_), .2)
        K.hug(p, dr + V(.10, .10, 0) * t, n, lerp(L0, L1, t) * H, lerp(w0, w1, t) * H, 'brow', 'head', 'lance', .0025, .004 + .010 * t, .22, m=8, nx=3)
for i, (dy, L_, w) in enumerate(((.30, .20, .016), (.17, .235, .017), (.04, .20, .015))): p = bl(.90 - .03 * i) + V(.004, .006 - .008 * i, 0) * H; K.quill(p, (.34, dy, -1.), (.6, .9, .1), L_ * H, w * H, 'brow', 'head', 'hackle', bend=.10, camber=.35, m=11, nx=3)
# ---- crown: hackles lie flat on the forehead, then rise into a swept-back crest on the nape, as on an eagle facing the wind
for r_ in range(9):
    q = r_ / 8; z = lerp(.165, -.075, q)
    for j in range(5):
        a = .27 * (j + .5 * (r_ % 2))
        if a > (.42 if z > .10 else .60 if z > .02 else .62): continue
        p, n = K.hit(h(0, 0, z), V(np.sin(a), np.cos(a), 0), .3); mid = a < .03; p[0] *= not mid; K.hug(p, (n[0] * .4, 0, -1), n, lerp(.085, .125, q) * H, lerp(.020, .030, q) * H, 'crown', 'head', 'lance', .003, (.006 + .014 * q) * float(smooth(.62, .20, a) * .75 + .25), .15, mirror=not mid, m=7, nx=3)
for i in range(22):   # the white of the forehead laps over the upper edge of the brow, so it grows out of the head
    t = (i % 13) / 12 if i < 13 else (i - 12.5) / 9; p0 = bl(t * .74 + .06); p, n = K.hit(p0 + V(-.030 - .010 * t - .026 * (i > 12), 0, .004) * H, (-.12, 1, 0), .2); K.hug(p, (.42, 0, -1), n, lerp(.050, .085, t) * H, lerp(.0095, .0135, t) * H, 'crown', 'head', 'lance', .004, .005, .22, m=7, nx=3)
for r_, (z, L_, dy, bd) in enumerate(((-.040, .32, .10, .18), (-.080, .38, .02, .18), (-.115, .41, -.12, .16), (-.145, .38, -.26, .10), (-.168, .32, -.52, .04))):
    for j in range(5):
        a = .27 * (j + .5 * (r_ % 2))
        if a > 1.25: continue
        p, n = K.hit(h(0, 0, z), V(np.sin(a), np.cos(a), -.10 * r_), .3); mid = a < .03; p[0] *= not mid; n = n if not mid else unit(n * V(0, 1, 1)); K.quill(p - n * (.012 + .020 * a), (n[0] * .42, dy - .10 * a, -1.), n + V(0, .4, 0), L_ * H * (1.06, .88)[(j + r_) % 2] * (1 - .20 * a), .036 * H, 'crest', 'head', 'hackle', bend=bd, side=.05 * (not mid), camber=.45, mirror=not mid, m=10, nx=3)
# ---- neck hackles, then the whirl of wind
nl = catmull([N0 - fw * .02, N1, hc + V(0, .0, -.02)], 60); K.nline = nl
for i, t in enumerate(np.linspace(.93, .28, 10)):
    for j in range(12):
        a = PI * (j + .5 * (i % 2)) / 11
        if a > PI + .01 or (t > .80 and a < 1.45) or (t > .88 and a > 2.5): continue
        p, T, n = K.aim(nl, t, a); mid = np.sin(a) < .03; p[0] *= not mid; K.hug(p, -T + V(0, -.15, 0), n, lerp(.215, .150, t), lerp(.040, .029, t), 'hack' if t > .60 else 'hack1' if t > .44 else 'hack2', 'head' if t > .72 else 'neck', 'lance', .003, .016, .30, side=.10 * np.cos(a), mirror=not mid, m=8, nx=3)
ax = unit(N1 - N0 + V(0, .06, .03)); fr = unit(V(0, 0, 1) - ax * ax[2]); O_ = N0 + ax * .02
def whirl(count, th0, s0, s1, turn, w, off, lift, rad=.26):
    for i in range(count):
        a0 = th0 + 2 * PI * i / count
        def path(t, a0=a0): a = a0 + turn * t ** .95; s_ = s0 + (s1 * lerp(.45, 1., smooth(-.5, .7, np.cos(a))) - s0) * t ** 1.5; r = rad * (1 + .10 * t); return O_ - ax * s_[:, None] + (V(1, 0, 0) * np.sin(a)[:, None] + fr * np.cos(a)[:, None]) * r[:, None]
        K.hug(None, None, lambda q: unit(q - O_ - ax * ((q - O_) @ ax)) + ax * .5, 1., w, 'wind', 'chest', 'sickle', off, lift, .22, mirror=False, m=13, path=path)
FULL = K.base; K.base = TRUNK
whirl(5, .55, .02, .30, 1.5, .070, .050, .120)
RO = N0 + ax * .085; sx = V(1, 0, 0); round_ = lambda a, R: RO + (sx * np.sin(a) + fr * np.cos(a)) * R
# ---- body feathers in even rows from the collar to the tail
bl = np.array([lerp(c + fw * .34, T0, t) for t in np.linspace(0, 1, 60)]); K.bline = bl; ROWS = 12
for i in range(ROWS):
    t = .06 + .86 * i / (ROWS - 1); r = float(np.interp(t, [0, .3, .7, 1], [.31, .32, .26, .11])); k = max(3, int(PI * r / .092 + .5)); L_ = lerp(.19, .16, t)
    for j in range(k + 1):
        a = PI * (j + .5 * (i % 2)) / k
        if a > PI + .01: continue
        o = bl[int(t * 59)]; mid = np.sin(a) < .03; p, n = K.hit(o, up * np.cos(a) + V(np.sin(a), 0, 0), .6); p[0] *= not mid
        K.hug(p, -fw + V(0, -.1, 0), n, L_, .060, 'front' if a > 2.0 and t < .85 else 'body', 'chest' if t < .33 else 'spine' if t < .62 else 'hips', 'cov', .004 + .002 * (j % 2), .016, .16, mirror=not mid, nx=5 if a > 1.6 else 3)
K.base = FULL
# ---- wing feathers. Everything is drawn in one wing map (u along the arm, s away from the front edge), so rows can never jump
def air(s_, u): r, k = float(RAD(u)), float(THK(u)); return k * np.where(s_ < 0, np.sqrt(np.clip(1 - (s_ / r) ** 2, 0, 1)), 1 / (1 + (np.maximum(s_, 0) / .11) ** 2))
def out(G, n, want):
    """Near the shoulder the muscle is thicker than the wing map: lift the feathers until they lie on it."""
    for _ in range(3): G = G + n * np.clip(want[None] - field(FULL, G.reshape(-1, 3)).reshape(G.shape[:2]), 0, .12)[..., None]
    return G
RISE = pch([0, .48, .66, 1.], [0, 0, .010, .012])   # the rows lift clear of each other over the wrist
def cover(count, s0, l, w, layer, name, lift=.008, u0=.0, u1=.985, m=8, shift=0., prof='cov'):
    for i in range(count):
        u = lerp(u0, u1, (i + shift) / (count - 1 + shift)); d, n = wdir(u), wn(u); t = along(m); X = np.linspace(-1, 1, 5 if layer < 3 else 3); q = np.cross(d, n); L_ = float(l(u)); a0 = float(s0(u)); W = PROF[prof](t) * w
        for sg in (1, -1): s_ = a0 + L_ * t; C = root(u) + d * s_[:, None]; o = air(s_, u) + .009 * layer * smooth(-1.05, -.2, s_ / float(RAD(u))) + lift * t ** 1.5 - .014 * (1 - smooth(0, .3, t)) * (layer < 5) + float(RISE(u)) * (layer > 2); G = np.stack([C + q * (W * x)[:, None] + n * (sg * (o + .10 * W * (1 - x * x)))[:, None] for x in X]); G = out(G, n * sg, o - air(s_, u)) if u < .4 else G; K.grid(G, t, X, n * sg, name, wb(u), True, False, 0.)
NP, NS = 10, 13
for i in range(NP): t = i / (NP - 1); u = .600 + .395 * t; K.quill(root(u) - wn(u) * .002 * i, wdir(u), wn(u), float(LEN(u)) * .72, .092 - .010 * t, 'prim', 'wcR', 'prim', bend=-.10, side=-.06, camber=.16, twist=.16, lead=.80, trail=1.12, m=14)
for i in range(NS): t = i / NS; u = .02 + .575 * t; K.quill(root(u), wdir(u), wn(u), float(LEN(u)) * .80, .094, 'sec', wb(u), 'sec', bend=-.07, side=-.03, camber=.16, twist=.16, m=10)
cover(23, lambda u: .02, lambda u: .47 * LEN(u), .074, 1, 'gcov'); cover(24, lambda u: -.01, lambda u: .30 * LEN(u), .068, 2, 'mcov', shift=.5); END = lambda u: -.45 * RAD(u) + .175 * LEN(u) + .02; GILT = pch([0, .55, 1.], [.032, .037, .024])
cover(26, lambda u: -.45 * RAD(u), lambda u: .175 * LEN(u) + .02, .060, 4, 'lcov'); cover(28, lambda u: -1. * RAD(u), lambda u: .10 * LEN(u) + .65 * RAD(u), .052, 5, 'marg', shift=.5, lift=.004)
# ---- the clouds. Round billows, one net per wing part; the long fingers fray at their ends
def billow(prims, bone, pal_, tris, res=.012, rng=None, bumps=4, mirror=True, flat=.86):
    """prims: (centre, radius, place from root 0 to end 1)."""
    rng = rng or np.random.default_rng(5); q_ = []
    for o, r_, f in prims:
        q_.append((o, r_))
        if r_ > .042:
            for _ in range(bumps): d = unit(rng.normal(size=3) + V(0, .5, 0)); q_.append((o + d * r_ * .72, r_ * rng.uniform(.42, .60)))
    def fn(B_): [B_.ell('x', o, [r_, r_, r_ * flat], .022) for o, r_ in q_]
    K.shell(fn, bone, mat=8, res=res, gap=-9., tris=tris); v, g = K.parts.pop()[0][:2]; w = 1 / (np.linalg.norm(v[:, None] - np.array([o for o, _, _ in prims])[None], axis=2) + 1e-3) ** 4; t = (w @ np.array([f for _, _, f in prims])) / w.sum(1); K.parts.append(((v, g, np.c_[t.clip(0, 1) * .9995 + 2 * K.T(pal_), np.zeros(len(v))]), 8, bone, mirror))
rng = np.random.default_rng(7); parts_ = {'waR': [], 'wbR': [], 'wcR': []}
for i in range(10):
    t = i / 9; u = .600 + .395 * t; d, n = wdir(u), wn(u); q = np.cross(d, n); L_ = float(LEN(u)); sw = rng.uniform(-.02, .02); top = 1.20 + .12 * (i % 2)
    for k in range(7): f = k / 6; parts_['wcR'].append((root(u) + d * L_ * lerp(.58, top, f ** .92) + q * (.055 * np.sin(f * 2.8) * L_ + sw) + n * rng.uniform(-.02, .03), lerp(.098, .020, f ** 1.15) * rng.uniform(.90, 1.10), f))
for i in range(12):
    t = i / 12; u = .03 + .565 * t; d, n = wdir(u), wn(u); L_ = float(LEN(u)); g = 1.0 + .09 * (i % 3)
    for k in range(3): f = k / 2; parts_['waR' if u < .28 else 'wbR'].append((root(u) + d * L_ * lerp(.68, g, f) + n * rng.uniform(-.02, .03), lerp(.098, .056, f) * rng.uniform(.9, 1.12), f * .7))
for bn_, q_ in parts_.items(): billow(q_, bn_, 'cloud', 6000 if bn_ == 'wcR' else 2600, .012, rng)
# small storms under the wing tips, each with its own lightning
def bolt(p, d, L_, rng, n=9, wide=.9): d = unit(d); a = unit(np.cross(d, V(-.34, .10, 1))); t = np.linspace(0, 1, n); z = np.r_[0, [(-1) ** i * rng.uniform(.4, 1.) for i in range(n - 2)], 0]; return p + d * (t * L_)[:, None] + a * (z * wide * L_ / n)[:, None]
PB = []; ST = []
for i, (o, k) in enumerate(((V(1.86, 1.62, .02), 1.), (V(1.36, 1.02, -.12), .78))):
    q_ = [(o + V(x, y, z) * k, r_ * k, .3) for x, y, z, r_ in ((0, 0, 0, .092), (.105, -.010, .01, .074), (-.105, -.012, 0, .078), (.185, -.030, 0, .048), (-.190, -.030, .01, .050), (.045, .066, 0, .066), (-.055, .058, .01, .060))]; bn_ = B(f'veil{i + 1}R', 'chest', o); B(f'veil{i + 1}L', 'chest', o * V(-1, 1, 1)); ST.append((q_, bn_, k)); m_ = bolt(o + V(.02, -.05, .02) * k, V(-.10, -1, .05), .46 * k, rb := np.random.default_rng(31 + i), 8, 1.1); PB += [m_, bolt(o + V(-.17, -.01, .05) * k, V(1, .05, 0), .34 * k, rb, 7, .8)]
    K.hard2(list(m_), np.linspace(.0110, .0016, 8) * k, 'bolt', bn_, n=32, seg=6); j = m_[4]; K.hard2(list(bolt(j, V(.55, -1, .1), .17 * k, rb, 5, 1.)), np.linspace(.0060, .0012, 5) * k, 'bolt', bn_, n=18, seg=5)
BOLT = cKDTree(np.vstack([np.vstack([lerp(q[i], q[i + 1], t) for i in range(len(q) - 1) for t in np.linspace(0, 1, 20)]) for q in PB]))
for q_, bn_, k in ST: billow(q_, bn_, 'storm', 1500, .009, np.random.default_rng(3), 5)
# ---- tail: a wide braking fan and two wind streamers
td = unit(V(0, -.70, -.71)); tn = unit(V(0, .71, -.70)); tx = V(1, 0, 0)
for i, a in enumerate((0, 12, 24, 36, 48, 59)): a_ = np.radians(a); K.quill(T0 + td * -.06 + tx * .012 * i - tn * .004 * i, td * np.cos(a_) + tx * np.sin(a_), tn, .90 - .014 * i, .108, 'tail', 'tail0', 'tail', bend=.04, camber=.12, twist=0. if i == 0 else -.09, mirror=i > 0, m=12)
for r, (L_, w) in enumerate(((.36, .075), (.24, .066))):
    for sg in (1, -1):
        for i in range(5): a = (i + .5 * (r % 2)) * 13; a_ = np.radians(a); mid = a == 0; K.quill(T0 - td * .05 + tx * .010 * i + tn * sg * (.018 + .012 * r), td * np.cos(a_) + tx * np.sin(a_), tn * sg, L_, w, 'gcov' if r == 0 else 'body', 'tail0', 'cov', bend=-.03, mirror=not mid, m=7, back=False)
K.quill(None, None, ((.0, .75, -.65), (-.2, .60, .80)), 1., .066, 'stream', 'tail0', 'ribbon', camber=.35, m=34, path=[T0 + V(.04, -.05, .02), V(.34, .46, -.78), V(.68, .20, -1.10), V(1.02, .13, -1.30), V(1.36, .24, -1.36), V(1.68, .48, -1.26)])
# ---- shoulder: small feathers run from the chest over the joint onto the arm, front and back, so the wing grows out of the body
for sg in (1, -1):
    for i, s_ in enumerate((-.45, -.15, .15, .45, .75)):
        for v in (-.10, -.035, .03, .095, .16): o = root(0) + (root(.2) - root(0)) * s_ + wdir(.05) * (v + .03 * (i % 2)); p, n = K.hit(o, wn(.05) * sg, .45); K.hug(p, wdir(.06) + V(.15, 0, 0), n, .135, .046, 'lcov', 'chest' if s_ < .1 else 'waR', 'cov', .008, .012, .16, nx=3)
B('ring1', 'chest', RO); billow([(round_(PI * i / 9, .285) + ax * .012 * np.sin(i), (.080, .064, .074, .068)[i % 4], .0) for i in range(10)], 'ring1', 'collar', 3000, .010, np.random.default_rng(11), 5)
for i in range(11): a = 2 * PI * (i + .25) / 11; o = round_(a, .43) + ax * (.030 * np.sin(2 * a) + .02); AIR.bead(o, .0135 if i % 3 else .0175, 'lamp', B(f'orb{i}', 'chest', o))
# ---- the wind he holds back: it stands between the open wings like a full sail, three broad arches over his head, ready for Crown Wind
WO = V(0, 1.52, -.20)
for i, (R, sp, w, z_, e_) in enumerate(((.86, 50, .115, .10, .06), (1.16, 47, .130, .02, .08), (1.47, 42, .135, -.10, .12))):
    a_ = np.radians(np.linspace(-sp, sp, 90)); rd = np.stack([np.sin(a_), np.cos(a_), 0 * a_], 1); bulge = np.cos(a_ / np.radians(sp) * PI / 2); AIR.bone('veilW', 'chest', WO); AIR.band(WO + rd * (R * np.array([1.06, .92, 1.]))  + V(0, 0, 1) * (z_ + .34 * bulge ** 1.2)[:, None], rd * .75 + V(0, 0, -.65), np.array([.02, .60, .92, 1., .92, .60, .02]) * w, 'veilW', e0=e_, e1=.42 + .03 * i, edge=.55, streaks=3., sway=.06, fold=.10, arc=.36, ends=(.05, .05), nx=11, m=100, seed=.5)
# ---- trousers and talons
for A_, B_, bn, rows, k, L_, w, bk in ((LEG[0], LEG[1], 'baR', (.05, .26, .47, .68, .88, 1.05), 12, .185, .043, -.22), (LEG[1], LEG[2], 'bbR', (.12, .25, .38, .51, .64, .77), 11, .175, .034, -.50)):
    for i, t in enumerate(rows):
        for j in range(k): a = 2 * PI * (j + .5 * (i % 2)) / k; o = lerp(A_, B_, t); p, n = K.hit(o, V(np.cos(a), .05, np.sin(a)), .35); K.hug(p, (.02, -1, bk), n, L_ * (1 + .25 * max(0, -np.sin(a))), w, 'leg', bn, 'lance', .004 + .002 * (j % 2), .022, .26, m=6, nx=3)
K.lay()
for p, d, l in CLAW: k = l * .60; K.hard2([p - d * .020, p + d * k * .30 + V(0, .018, 0), p + d * k * .72 + V(0, .004, 0), p + d * k * .98 - V(0, .032, 0)], [.026, .025, .015, .0012], 'claw', 'bdR', n=13, seg=10, up=(0, 1, 0))
def scutes(A, N, q, P):  # horny plates across the front of the shank and along each toe
    j = LEG[3]; low = A[:, 1] < .115; v = np.where(low, np.hypot(A[:, 0] - j[0], A[:, 2] - j[2]), A[:, 1]) / .0235; g = np.abs((v % 1) - .5) * 2; f_ = np.where(low, smooth(.15, .6, N[:, 1]) * (np.hypot(A[:, 0] - j[0], A[:, 2] - j[2]) > .05), smooth(-.1, .5, N[:, 2])); return smooth(.74, .97, g) * f_ * (A[:, 1] < .42) * .45, '#f2f8ff', 0.
def warm(A, N, q, P): return smooth(.40, -.55, N[:, 1]) * (A[:, 1] < .42) * .55, '#c9780f', 0.
def feet(A, N, q, P): g = smooth(.10, .30, np.hypot(A[:, 0] - LEG[3][0], A[:, 2] - LEG[3][2])) * (A[:, 1] < .12); c_ = mix(ramp(['#6db4f8', '#3a78d8', '#1c3888'], np.clip(A[:, 1] / .43, 0, 1)), hexc('#ffc23a'), g); return smooth(.43, .40, A[:, 1]), c_ * (1 - .35 * smooth(.3, -.6, N[:, 1]))[:, None], .10 * g
def white(A, N, q, P): t = (P - N0) @ ax; return smooth(.10, .20, t) * (np.linalg.norm(P - N0 - t[:, None] * ax, axis=1) < .28), WHITE, 0.
DUSK, LIP = gust(STR, .030, .040, .30, '#ffcf6a'), gust(MOU, .0050, .0035, .97, '#4a200c')
K.shade = (.72, .76, 1.); K.coat('#1c3888', '#182f78', '#2f68c8', 'feather', .055, marks=[white, feet, scutes, DUSK, LIP, ridge, cap_, lids], sizef=lambda p: np.where(p[:, 1] < .46, .030, np.where(np.linalg.norm(p - hc, axis=1) < .30, .026, .050)), tone=.12, gap=.35)
# ---- pose: just landed. Left foot half a step ahead, both flat on the ground, weight forward, head already on you
def step(sw):
    """Swing the thigh, then bend knee and heel until the sole is flat on the ground again."""
    def y(k): a = np.cumsum([sw, k, -.6 * k]); p = LEG[0]; return (p + sum(rot(np.degrees(q)) @ (LEG[i + 1] - LEG[i]) for i, q in enumerate(a)))[1] - LEG[3][1]
    k = min(np.linspace(-.7, .7, 1401), key=lambda k: abs(y(k)) + .002 * abs(k)); return [sw, 0, 0], [k, 0, 0], [-.6 * k, 0, 0], [-(sw + .4 * k), 0, 0]
K.pose = dict(spine=[.04, .0, 0], neck=[.02, .08, 0], head=[.05, .12, .03], **dict(zip(('baR', 'bbR', 'bcR', 'bdR'), step(.12))), **dict(zip(('baL', 'bbL', 'bcL', 'bdL'), step(-.30))))
K.alive = .05; 
from wonder import wonder
wonder(K, ends=[('cloud', .72), ('stream', .74), ('tail', .80), AIR.fade], into='mist', shed=['collar'], trace='mist', colors=['#2c62b0', '#ffc2bd', '#ffffff'])
K.save(tris=42000)
