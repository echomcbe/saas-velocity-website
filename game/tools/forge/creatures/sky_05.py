"""SKY 5. PLUMARADE, the bird-of-paradise that has rehearsed for seven years.

One idea: the dancer in the instant the curtain is up. The skirt is still turning, the plumes are thrown open like a sunrise behind the stage, and it holds the pose and looks to see if anybody is sitting at the back.
Real animal: birds-of-paradise dance on a branch they have swept clean. Parotia opens a skirt of flank feathers and steps like a ballerina; the superb bird turns into a black oval with a shining blue smile; the greater bird-of-paradise throws up a fountain of golden flank plumes; Wilson's bird ends its two tail wires in curled discs. Exaggerated: the plume fountain and the skirt.
Habitat in the design: velvet black that swallows the light, as in the real birds, so that a single sunbeam through the canopy is enough to light the throat; the plumes have the colours of the sun that comes in over the treetops.
Its ring: the two tail wires. They grow out of the middle of the tail, swing down past the skirt and curl right round, and each ends in a small shining teal disc.
Motif: the curl. Big: the wires and the fall of the plumes. Medium: hem of the skirt, horns of the shield. Small: the crest, the discs.
Colour: 60 % velvet black, 30 % sunset (plumes, hem, nape), 10 % teal (throat shield and discs, the only things that glow)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
GLOW = '#5fe8dc'
PI = np.pi; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); rad = np.radians
PROF = {k: pch(*v) for k, v in dict(
    prim=([0, .08, .30, .55, .80, .94, .985, 1], [.30, .62, .98, 1., .74, .42, .22, .02]),
    cov=([0, .12, .45, .75, .92, 1], [.55, .84, 1., .88, .48, .02]),
    petal=([0, .15, .45, .72, .90, .97, 1], [.40, .74, 1., .98, .66, .34, .03]),
    drop=([0, .15, .40, .66, .88, 1], [.30, .66, 1., .82, .34, .01]),
    lance=([0, .15, .40, .75, 1], [.50, .90, 1., .52, .01]),
    tail=([0, .12, .50, .80, .93, .98, 1], [.32, .52, .86, 1., .74, .40, .04]),
    plume=([0, .06, .30, .60, .82, .94, 1], [.24, .40, .72, 1., .84, .42, .02])).items()}
def along(m): return np.r_[np.linspace(0, .84, m - 3), .92, .97, 1.]

class Plume(Beast):
    """Feathers as fine sheets: free ones for wing and tail, hugging ones that lie on the body. And a real eyeball in a socket."""
    hugs = []
    def eyeball(s, at, d, tilt, z, k, lid, sink=.0, hollow=(1.5, 1.3, .72), lift=.36, rim=(.0060, .0105), paint=None):
        """at: point on the head, d: where the eye looks, z: half width of the opening, k: ball radius / z, lid: outline of the opening, all in head units."""
        b, H = s.b, s.H; d = unit(V(*d)); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); c, n = np.cos(rad(tilt)), np.sin(rad(tilt)); u, v = u * c + v * n, v * c - u * n; z = z * H; R = k * z; L = catmull(np.array([(x, y, 0) for x, y in lid + lid[:1]]), 30)[:-1, :2]
        o = s.drop(b.arrays(), s.h(*at)[None], d)[0]; c0 = o - d * (R + sink * H); b.cut('head', o + d * lift * z, np.array(hollow) * z, .020 * H, np.stack([u, v, d], 1)); b.ell('head', c0, [R - .003] * 3, .012 * H)
        s.ball = dict(c=c0, R=R, z=z, u=u, v=v, d=d, shape=L); s.eyepaint = paint; P = np.array([c0 + u * x * z + v * y * z + d * np.sqrt(R * R - (x * x + y * y) * z * z) for x, y in L]); r = lambda y: lerp(*rim, float(smooth(-.35, .45, y))) * H
        for i in range(len(P)): j = (i + 1) % len(P); b.cap('head', P[i], P[j], r(L[i, 1]), r(L[j, 1]), .009 * H)
        s.dec.append(dict(o=c0 + d * R, d=d, u=u, v=v, z=z * 1.15, shape=L, paint=None, bone='head'))
    def m_lid(s, col, w0=.0035, w1=.013, low=.25):
        """Dark lid line, exactly where the skin meets the ball: full on the upper lid, a breath on the lower one."""
        def fn(A, N, q, P): e = s.ball; D = A - e['c']; g = np.linalg.norm(D, axis=1) - e['R']; up = smooth(-.75, .30, D @ e['v'] / e['z']); w = lerp(w0, w1, up) * s.H; near = smooth(1.75, 1.35, np.hypot(D @ e['u'], D @ e['v']) / e['z']) * (D @ e['d'] > 0); return smooth(1.12, .82, g / w) * near * lerp(low, 1., up), col, 0.
        return fn
    def _eyes(s, iris, one, S=1024):
        e = s.ball; nx, ny = 61, 45; X, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; k = e['R'] / e['z']; Z = np.sqrt(np.clip(k * k - X * X - Y * Y, .02, None)); D = e['u'] * X[:, None] + e['v'] * Y[:, None] + e['d'] * Z[:, None]; p = e['c'] + D * e['z']; n = unit3(D)
        ok = poly(X, Y, e['shape']) < .10; g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].any(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[X[ix] / 3 + .5, .5 - Y[ix] / 2.2]
        q = np.cross(p[g[:, 1]] - p[g[:, 0]], p[g[:, 2]] - p[g[:, 0]]).sum(0); g = g if q @ e['d'] > 0 else g[:, ::-1]; m = V(-1, 1, 1); y, x = np.mgrid[0:S, 0:S] / (S - 1); C, E = s.eyepaint((x - .5) * 3, (.5 - y) * 2.2)
        col = Image.fromarray((np.dstack([srgb(C.clip(0, 1)), np.ones((S, S))]) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.30)
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('vane'): k = np.floor((t - x * .26) * p['vane']); q = np.sin(k * 12.9898 + 4.1) * 43758.5453; q = q - np.floor(q); c = c * (1 + .16 * (q - .5))[:, None]
        if p.get('edgec'): c = mix(c, hexc(p['edgec']), np.clip(smooth(.35, .95, x) * .85 + smooth(.72, 1., t) * .8, 0, 1) * smooth(.15, .45, t))   # the colour that shifts when light turns
        if p.get('tip'): c = mix(c, hexc(p['tip'][0]), smooth(p['tip'][1], p['tip'][1] + .04, t + .06 * x * x))
        if p.get('bars'):
            col, at, wd = p['bars']
            for a in at: c = mix(c, hexc(col), smooth(wd, wd * .55, np.abs(t - a - .035 * (1 - x))) * .55)
        if p.get('under'): c = c * (1 - p['under'] * smooth(.45, .05, t))[:, None]
        if p['rim'] and p.get('lead'): r_ = np.maximum(smooth(.60, .74, x) * smooth(.20, .45, t), smooth(.80, .88, t + .08 * x * x)); c = mix(c, hexc(p['rim']), r_ * p['lead']); e = e * (1 - r_ * p['lead'])[:, None]
        return c, h, r, e
    def _skin(s, P, N):
        hd = (np.linalg.norm(P - s.hc, axis=1) < .30); out = [np.zeros((len(P), 3)), np.zeros(len(P)), np.zeros(len(P)), np.zeros((len(P), 3))]
        for m, tex in ((hd, 'fur'), (~hd, 'feather')):
            if m.any(): s.coatf['tex'] = tex; [o.__setitem__(m, q) for o, q in zip(out, super()._skin(P[m], N[m]))]
        return tuple(out)
    def grid(s, G, S, X, n, pal, bone, mirror=True, back=True, th=.003):
        a, m = G.shape[:2]; du = np.gradient(G, axis=1); dv = np.gradient(G, axis=0); nn = unit3(np.cross(dv, du)); sg = np.sign((nn * n).sum()) or 1.; nn = nn * sg; o = (th * (1.02 - np.abs(X) ** 2))[:, None, None]
        f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = (G + nn * o).reshape(-1, 3); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0); f = f if q @ (nn.reshape(-1, 3).sum(0)) > 0 else f[:, ::-1]
        sv, xv = np.tile(S, a), np.repeat(np.abs(X), m)
        if back: v = np.vstack([v, (G - nn * o).reshape(-1, 3)]); f = np.vstack([f, f[:, ::-1] + a * m]); sv, xv = np.r_[sv, sv], np.r_[xv, xv]
        s.parts.append(((v, f, np.c_[sv * .9995 + 2 * s.T(pal), xv]), 8, bone, mirror))
    def quill(s, p, d, n, L_, w, pal, bone, prof='cov', bend=0., side=0., camber=.12, twist=0., lead=1., trail=1., mirror=True, back=True, m=12, nx=5, th=.003):
        """A free feather. bend: tip towards n, side: sideways sweep, twist: one edge up like a louvre, lead / trail: width of the two halves."""
        t = along(m); X = np.linspace(-1, 1, nx); d = unit(V(*d)); n = unit(V(*n) - d * np.dot(V(*n), d)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]
        T = unit3(np.gradient(C, axis=0)); N_ = unit3(n - T * (T * n).sum(1)[:, None]); n = N_.mean(0); Q = np.cross(T, N_); W = PROF[prof](t) * w
        G = np.stack([C + Q * (W * x * (lead if x < 0 else trail))[:, None] + N_ * (camber * W * (.5 - x * x) + twist * W * x)[:, None] for x in X]); s.grid(G, t, X, n, pal, bone, mirror, back, th)
    def hug(s, p, d, n, L_, w, pal, bone, prof='cov', off=.004, lift=.014, camber=.10, side=0., mirror=True, m=7, nx=5):
        """A feather that lies on the body and only lifts at its tip. Laid down all together in lay()."""
        t = along(m); X = np.linspace(-1, 1, nx); n = unit(n); d = unit(V(*d) - n * np.dot(V(*d), n)); q = np.cross(d, n); C = np.asarray(p, float) + d * (t * L_)[:, None] + q * (side * L_ * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); Q = np.cross(T, n)
        W = PROF[prof](t) * w; G = np.stack([C + Q * (W * x)[:, None] for x in X]); O = np.stack([off + lift * t ** 1.6 + camber * W * (1 - x * x) - .014 * (1 - smooth(0, .30, t)) for x in X]); s.hugs.append((G, O, t, X, pal, bone, mirror, s.base))
    def curl(s, p, a0, turn, L_, w, pal, bone, e1, e2, lean=0., pw=1.5, prof='plume', camber=.3, mirror=True, m=14, nx=3, th=.0025):
        """A plume that starts at angle a0 (degrees, from e2 towards e1) and turns further and further over as it gets thinner."""
        t = along(m); q = np.linspace(0, 1, 121); an = rad(a0 + turn * q ** pw); e3 = unit(np.cross(e1, e2)); dv = e1 * np.sin(an)[:, None] + e2 * np.cos(an)[:, None]; P = np.asarray(p, float) + (np.cumsum(dv, 0) - dv[0]) * L_ / 120 + e3 * (lean * L_ * q ** 1.4)[:, None]; C = np.stack([np.interp(t, q, P[:, k]) for k in range(3)], 1)
        T = unit3(np.gradient(C, axis=0)); N_ = unit3(e3 - T * (T @ e3)[:, None]); Q = np.cross(T, N_); W = PROF[prof](t) * w; X = np.linspace(-1, 1, nx); s.grid(np.stack([C + Q * (W * x)[:, None] + N_ * (camber * W * (.5 - x * x))[:, None] for x in X]), t, X, N_.mean(0), pal, bone, mirror, True, th)
    def loft(s, top, low, wid, pal, bone, n=26, seg=22, ridge=.30):
        """Beak half between an upper and a lower outline (y, z in head units). The section is an egg with a keel on top."""
        t = np.linspace(0, 1, n); A_, B_ = [catmull([(0, *q) for q in c], n) for c in (top, low)]; w = pch(np.linspace(0, 1, len(wid)), wid)(t); a = np.arange(seg) / seg * 2 * PI; c, sn = np.cos(a), np.sin(a); M_, U = (A_ + B_) / 2, (A_ - B_) / 2; vv = (c + 1) / 2 if ridge > 0 else (1 - c) / 2; wx = np.sign(sn) * np.clip(1 - vv ** (1.9 - ridge), 0, 1) ** .72 * np.clip(vv / .10, 0, 1) ** .5
        v = s.hc + s.H * (M_[:, None] + U[:, None] * c[None, :, None] + V(1, 0, 0) * (w[:, None] * wx[None])[..., None]); v = np.vstack([v.reshape(-1, 3), s.hc + s.H * M_[0], s.hc + s.H * M_[-1]]); f = []
        for i in range(n - 1):
            for j in range(seg): k = (j + 1) % seg; f += [[i * seg + j, i * seg + k, (i + 1) * seg + j], [i * seg + k, (i + 1) * seg + k, (i + 1) * seg + j]]
        f += [[n * seg, (k + 1) % seg, k] for k in range(seg)] + [[n * seg + 1, (n - 1) * seg + k, (n - 1) * seg + (k + 1) % seg] for k in range(seg)]; f = np.array(f); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f].mean(1) - v.mean(0))).sum() > 0 else f[:, ::-1]
        s.parts.append(((v, f, np.c_[np.r_[np.repeat(t, seg), 0, 1] * .9995 + 2 * s.T(pal), np.zeros(len(v))]), 8, bone, False))
    def lay(s):
        for A in {id(g[-1]): g[-1] for g in s.hugs}.values():
            H_ = [g for g in s.hugs if g[-1] is A]; P = np.concatenate([g[0].reshape(-1, 3) for g in H_]); O = np.concatenate([g[1].ravel() for g in H_]); i = 0
            for _ in range(4): P = P - grads(A, P, .004) * np.clip(field(A, P), -.05, .05)[:, None]
            P = P + grads(A, P, .006) * O[:, None]
            for G, _, t, X, pal, bone, mir, _ in H_: k = G.shape[0] * G.shape[1]; g = P[i:i + k].reshape(G.shape); i += k; nn = grads(A, g[len(X) // 2, len(t) // 2][None])[0]; s.grid(g, t, X, nn, pal, bone, mir, False, 0.)
        s.hugs = []
K = Plume('sky_05'); b = K.b; B = b.bone
INK, TEAL, SUN, GOLD, ROSE = '#15131c', '#17b8b0', '#ff8a3c', '#f7d36b', '#d8465e'
def pal(n, c, bars=None, under=0., tip=None, vane=20, edgec=None, lead=0., **k): K.pal(n, c, **k); K.pals[n].update(bars=bars, under=under, tip=tip, vane=vane, edgec=edgec, lead=lead)
pal('velvet', ['#09080d', INK, '#1d1926'], barbs=.5, under=.2, edgec='#2c2540', vane=40); pal('head', ['#09080d', '#15121c', '#1f1a29'], barbs=.3, under=.2, edgec='#332a4c', vane=30); pal('breast', ['#0f0c14', '#2a1a28', '#47283a'], barbs=.5, under=.2, edgec='#6a3a4c', vane=40)
pal('nape', ['#a8481c', '#f2a03c', GOLD], barbs=.35, under=.35, vane=30); pal('crest', ['#120f18', '#17141f', '#241c2e', '#a8481c', SUN, GOLD], barbs=.25, vane=0)
pal('prim', ['#0b0a10', '#17141f', '#221d2c', '#262032'], barbs=.45, under=.2, rib='#3c3352', edgec='#352c50', vane=44); pal('wcov', ['#0b0a10', '#1b1724', '#241f30'], barbs=.35, under=.3, edgec='#3a3056', vane=30); pal('tail', ['#0b0a10', '#17141f', '#241f30'], barbs=.45, rib='#4a3f63', edgec='#4a3d6e', vane=44)
for i, C in enumerate(([GOLD, '#fbbd52', SUN, '#f0663e', ROSE], [GOLD, SUN, '#f0663e', ROSE, '#8e2f5c'], ['#f2a03c', '#f0663e', ROSE, '#8e2f5c', '#4a2150'])): pal(f'plume{i}', C, barbs=.55, rib='#ffe6a8', vane=70, rough=.6)
pal('skirt0', ['#0b0a10', INK, '#211c2b', '#2a2236'], barbs=.45, rib='#332b48', edgec='#352c50', vane=40); pal('skirt1', ['#0b0a10', INK, '#1d1722', '#4a1f30', '#c2503a'], barbs=.45, rib='#40365a', vane=44); pal('skirt2', ['#0b0a10', '#1a1520', '#6a2636', '#d85a38', '#ee8a40', '#f0ac54'], barbs=.45, rib='#5a3a4a', vane=44)
for i, (a, m_, z) in enumerate((('#05363e', '#12a59c', '#6cf0dc'), ('#042f3c', '#0f8f94', '#4fdcd4'), ('#042a40', '#0f6f92', '#3fbbd6'), ('#08213f', '#17508c', '#4a9fe0'))): pal(f'gem{i}', [a, m_, z], barbs=.2, under=.30, vane=0, rim='#03141a', rimw=.02, lead=.92, glow=(.0, .10), rough=.34)
pal('beak', ['#2c4450', '#55788a', '#8fb0ba', '#bfd2d2'], vane=0, rough=.55); pal('claw', ['#4a4450', '#24202a'], vane=0, rough=.5); pal('wire', ['#15131c', '#1c2530', '#15606a', TEAL], vane=0, rough=.45); pal('disc', ['#053f48', TEAL, '#8cf8e6'], vane=0, rim='#03141a', rimw=.02, lead=.9, glow=(.04, .22), rough=.34)

# ---- body: drawn up tall, chest out, the way it stands on its branch
X_ = V(1, 0, 0); PIT = 66; R_ = rot(-PIT); fw, up = R_ @ V(0, 0, 1), R_ @ V(0, 1, 0); c = V(0, 1.10, 0); H = 1.14; hc = V(0, 1.715, .225); N0 = c + fw * .33 + up * .01; T0 = c - fw * .40 + up * .03
K.H, K.hc, K.S, K.L = H, hc, 1.4, .4; K.nk, K.nb, K.tail = [N0, hc], N0, [T0, T0 - fw * .3]
B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * .22); B('spine', 'hips', c - fw * .02); B('chest', 'spine', c + fw * .14); B('neck', 'chest', N0); B('head', 'neck', hc + V(0, -.10, -.05) * H); B('jaw', 'head', hc + V(0, -.05, .08) * H); B('tail0', 'hips', T0)
b.ell('spine', c - fw * .02, [.178, .172, .330], .08, R_); b.ell('chest', c + fw * .15 - up * .040, [.186, .182, .210], .09, R_); b.ell('hips', c - fw * .24, [.150, .150, .200], .08, R_); b.cap('neck', N0 - fw * .04, hc + V(0, -.05, -.04), .132, .108, .10)
# ---- head: small round skull, slim bill
e, cc = K._e, K._c; h = K.h; K.nz = .4
e('head', (0, .012, -.030), (.132, .120, .165), .05); e('head', (.050, -.035, .030), (.076, .078, .108), .05); cc('head', (0, .010, .080), (0, .000, .200), .080, .042, .05); e('jaw', (0, -.046, .110), (.046, .030, .100), .035)
def eyepaint(x, y):
    """Bright gold with a wide dark pupil: the one warm lamp in a black face."""
    S = x.shape; dx, dy = x + .05, y; r = np.hypot(dx, dy) / .96; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), r * .1], 2).reshape(-1, 3); st = (noise3(un, 10., 3) - .5).reshape(S) + .5 * (noise3(un + 5, 26., 2) - .5).reshape(S)
    C = ramp(['#fff3b8', '#ffd75a', '#f7a52c', '#a4501a', '#2a120c'], np.clip((r.ravel() - .48) / .50 + .10 * st.ravel(), 0, 1)).reshape(*S, 3) * (1 + .8 * st * smooth(.5, .62, r))[..., None]; C = C * (1.05 - .55 * smooth(-.05, .70, y))[..., None]
    C = mix(C, hexc('#08060c'), smooth(.565, .505, r + .012 * st)); C = mix(C, hexc('#0b0910'), smooth(.94, 1.01, r)); C = C + hexc('#3fa8b0') * (.20 * np.exp(-((x - .20) ** 2 / .10 + (y + .34) ** 2 / .05)))[..., None]; g = np.hypot((x + .27) / .150, (y - .30) / .165); C = mix(C, hexc('#ffffff'), .95 * smooth(1.25, .55, g)); return C, C * .10
K.eyeball((.118, .012, .066), (.90, .05, .43), 8, .062, 1.42, [(-1.04, -.10), (-.80, .38), (-.32, .60), (.24, .64), (.74, .48), (1.02, .08), (.86, -.44), (.40, -.78), (-.18, -.82), (-.74, -.54)], sink=-.004, hollow=(1.55, 1.45, .75), lift=.42, rim=(.0060, .0100), paint=eyepaint)
b.cap('head', h(.050, .078, .150), h(.112, .088, .065), .006 * H, .009 * H, .045 * H); b.cap('head', h(.112, .088, .065), h(.128, .070, -.040), .009 * H, .005 * H, .045 * H)
# ---- legs: feathered to the heel, slender slate shanks, long toes that know every branch
LEG = [c - fw * .20 - up * .02 + X_ * .095, V(.140, .640, .110), V(.124, .335, -.045), V(.114, .046, .040)]
for q, s_ in ((-1, 'L'), (1, 'R')):
    par = 'hips'
    for nm_, p in zip(('ba', 'bb', 'bc', 'bd'), LEG): par = B(nm_ + s_, par, p * V(q, 1, 1))
b.cap('baR', LEG[0], LEG[1], .122, .092, .06); b.cap('bbR', LEG[1], lerp(LEG[1], LEG[2], .60), .094, .038, .04); b.cap('bbR', lerp(LEG[1], LEG[2], .55), LEG[2], .032, .024, .03); b.ell('bcR', LEG[2], [.031, .038, .035], .018); b.cap('bcR', LEG[2], lerp(LEG[2], LEG[3], .5), .0250, .0200, .014); b.cap('bcR', lerp(LEG[2], LEG[3], .5), LEG[3], .0200, .0250, .014)
CL = []; b.ell('bdR', LEG[3] + V(0, -.012, .004), [.034, .026, .038], .016)
for a, l, r in ((-30, .165, .0175), (3, .200, .0190), (36, .160, .0175), (180, .120, .0185)):
    d = V(np.sin(rad(a)), 0, np.cos(rad(a))); g = lambda t, y: V(LEG[3][0], y, LEG[3][2]) + d * l * t; J = [g(.08, .036), g(.40, .031), g(.72, .021), g(1., .017)]
    for i in range(3): b.cap('bdR', J[i], J[i + 1], r * (1.08 - .12 * i), r * (.98 - .12 * i), .010)
    CL.append((J[3], d, l))
K.freeze()
for p, d, l in CL: K.hard2([p - d * .012, p + d * .022 + V(0, .006, 0), p + d * .046 + V(0, -.002, 0), p + d * .060 + V(0, -.015, 0)], [.0125, .0110, .0070, .0008], 'claw', 'bdR', n=14, seg=8)
# ---- bill: slim, a little curved, pale against the velvet
K.loft([(.034, .140), (.031, .225), (.020, .320), (-.004, .415), (-.042, .492)], [(-.010, .140), (-.010, .225), (-.015, .320), (-.029, .412), (-.046, .490)], [.044, .034, .023, .013, .0015], 'beak', 'head', ridge=.22, seg=18)
K.loft([(-.012, .140), (-.012, .220), (-.017, .310), (-.031, .405)], [(-.042, .140), (-.039, .220), (-.036, .310), (-.036, .403)], [.036, .027, .017, .0015], 'beak', 'jaw', n=16, seg=14, ridge=-.22)
K.hard2([h(.0285, .0165, .205), h(.0275, .0150, .222), h(.0255, .0125, .245)], [.0035, .0062, .0010], 'claw', 'head', n=12, seg=8)
# ---- small velvet feathers in even rows over head, body and thighs
for r_ in range(15):
    q = r_ / 14; z = lerp(.205, -.150, q); sz = lerp(.42, 1.10, smooth(0, .75, q)); da = lerp(.40, .235, smooth(0, .4, q))
    for j in range(13):
        a = da * (j + .5 * (r_ % 2))
        if a > 2.75: continue
        p, n = K.hit(h(0, -.005 - .012 * (z > .1), z), V(np.sin(a), np.cos(a), 0), .4); mid = a < .02; p[0] *= not mid; D_ = p - K.ball['c'] - K.ball['d'] * K.ball['R']; e_ = np.linalg.norm(D_) / H
        if e_ < (.084 if p[2] > K.ball['c'][2] + .02 else .060): continue
        k = sz * lerp(.62, 1., float(smooth(.07, .16, e_))); K.hug(p, (n[0] * .30, -.25 * q, -1), n, .074 * k ** .8 * H, .0225 * k ** .7 * H, 'nape' if q > .62 and a < np.interp(q, [.62, .80, .90, 1.], [1.30, 1.55, 2.30, 3.2]) else 'head', 'head', 'petal', .0015, .0040, .13, mirror=not mid, m=7, nx=3)
P0, P1 = c + fw * .52, c - fw * .36; jit = np.random.default_rng(5)
for i in range(19):
    q = i / 18; o = lerp(P0, P1, q); m_ = 15 if q > .12 else 12
    for j in range(m_ + 1):
        a = PI * (j + .5 * (i % 2)) / m_
        if a > PI + .01: continue
        dr = up * np.cos(a) + X_ * np.sin(a); mid = a < .02 or a > PI - .02; p, n = K.hit(o, dr, .5); p[0] *= not mid
        if np.linalg.norm(p - hc) < .15: continue
        K.hug(p, -fw + X_ * jit.uniform(-.10, .10), n, .118 * jit.uniform(.9, 1.12), .0350 * jit.uniform(.92, 1.08), 'nape' if a < np.interp(q, [0, .12, .26, .40], [1.45, 1.12, .62, 0]) else 'velvet' if a < 1.9 or q < .2 else 'breast', 'neck' if q < .22 else 'chest' if q < .50 else 'spine' if q < .74 else 'hips', 'cov', .004, .008 + jit.uniform(0, .004), .20, mirror=not mid, m=7, nx=3)
for i in range(9):
    t = i / 8; o = lerp(LEG[0], LEG[1], t * 1.6) if t < .625 else lerp(LEG[1], LEG[2], (t - .625) * 1.35); bn = 'baR' if t < .56 else 'bbR'; ld = unit(LEG[1] - LEG[0]) if t < .6 else unit(LEG[2] - LEG[1])
    for j in range(9): a = 2 * PI * (j + .5 * (i % 2)) / 9; d = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(o, d, .3); K.hug(p, ld, n, lerp(.120, .080, t), lerp(.034, .020, t), 'velvet', bn, 'cov', .002, .005, .16, m=6, nx=3)
# ---- crest: three curls combed back from the forehead
for i, (z, x, a0, tr, L_) in enumerate(((.040, 0, -62, 62, .36), (.030, .022, -68, 66, .33), (-.005, .040, -76, 72, .30), (-.010, 0, -80, 78, .40), (-.045, .026, -88, 84, .34), (-.060, 0, -98, 92, .32))):
    p, n = K.hit(h(0, 0, z), V(x * 9, 1, 0), .3); p[0] *= x > 0; K.curl(p - n * .012 + V(0, 0, .02), a0, tr, L_ * H, .0150 * H, 'crest', 'head', unit(V(-x * 9, 0, 1)), V(0, 1, 0), lean=.0, pw=2.2, mirror=x > 0, m=14, prof='drop')
# ---- throat shield: under a black throat one wide shining smile, its rows open like a fan and end in two horns
A0, A1 = hc + V(0, -.200, .040) * H, c + fw * .10 - up * .02; ax = unit(A1 - A0); F_ = unit(np.cross(X_, ax)); F_ = F_ if F_[2] > 0 else -F_; wide = pch([0, .25, .55, .80, 1.], [.42, .86, 1.30, 1.62, 1.62]); NR = 7
for r_ in range(NR):
    q = r_ / (NR - 1); o = lerp(A0, A1, q * .80); am = float(wide(q)); sz = lerp(.66, 1.16, q); n_ = max(2, int(round(am / (.175 * sz ** .4)))); da = am / n_
    for j in range(n_ + 1):
        a = (j + .5 * (r_ % 2)) * da
        if a > am + .02: continue
        p, n = K.hit(o, F_ * np.cos(a) + X_ * np.sin(a), .5); mid = a < .02; p[0] *= not mid; g = min(3, int(3.2 * a / 1.72 + .3 * (1 - q))); K.hug(p, ax + X_ * 1.1 * np.sin(a) * (not mid), n, .118 * sz, .0345 * sz, f'gem{g}', 'neck' if q < .45 else 'chest', 'petal', .006, .010, .30, mirror=not mid, m=8, nx=5)
for r_, (q, n_, k) in enumerate(((1.0, 12, 1.), (.90, 11, .80), (.80, 10, .60))):
    for j in range(n_):
        a = 1.66 * (j + (.5 if r_ % 2 else 0)) / (n_ - .5); u = a / 1.66; mid = a < .02; p, n = K.hit(lerp(A0, A1, q * .80), F_ * np.cos(a) + X_ * np.sin(a), .5); p[0] *= not mid
        d = ax * lerp(.95, -.50, u ** 1.3) + X_ * (1.20 * np.sin(a)) * (not mid) + F_ * lerp(.36, .16, u); sd = 1. if np.cross(unit(d), n)[1] > 0 else -1.; K.quill(p - n * .014, d, n + V(0, .20, .35 * u), k * lerp(.165, .400, u ** 1.35), lerp(.040, .046, u), f'gem{min(3, int(3.6 * u))}', 'chest', 'petal' if u < .62 else 'cov', bend=.10, side=sd * .22 * u * (not mid), camber=.30, mirror=not mid, m=11, nx=3)
# ---- wings: short round velvet wings, opened like a dancer's arms
for q, s_ in ((-1, 'L'), (1, 'R')): m_ = V(q, 1, 1); B('wa' + s_, 'chest', (c + fw * .20 + up * .07 + X_ * .14) * m_)
def wing(bone, S, an, dz, k):
    D = unit(V(np.cos(rad(an)), np.sin(rad(an)), dz)); n = V(-.22, .06, 1); n = unit(n - D * (n @ D)); q = np.cross(D, n); q = q if q[1] < 0 else -q; W_ = S + D * .24 * k; sd = 1. if np.cross(D, n) @ q > 0 else -1.
    b.slab(bone, S - D * .05, W_, .066 * k, .030 * k, n, .55, .05); at = lambda a: D * np.cos(rad(a)) + q * np.sin(rad(a))
    for i in range(10): t = i / 9; K.quill(W_ - D * .016 * i * k - n * .0045 * i, at(-26 + 84 * t ** 1.05), n, (.60, .66, .69, .69, .66, .61, .56, .51, .46, .42)[i] * k, .052 * k, 'prim', bone, 'cov', bend=-.05, side=-sd * .16, camber=.18, twist=-sd * .16, m=12)
    for i in range(6): t = i / 5; K.quill(lerp(W_ - D * .14 * k, S + D * .01, t) - n * (.044 + .004 * i), at(62 + 34 * t), n, (.40, .38, .36, .33, .30, .28)[i] * k, .048 * k, 'prim', bone, 'cov', side=sd * .05, camber=.16, twist=-sd * .16, m=9)
    for sg in (1, -1):
        for r, (cnt, L0, L1, w, a0, a1) in enumerate(((10, .34, .22, .036, -22, 84), (9, .22, .15, .033, -16, 88), (7, .14, .11, .030, -8, 90))):
            for i in range(cnt): t = i / (cnt - 1); K.quill(lerp(W_ + D * .010 * k, S + D * .02, t ** .9) + n * sg * (.012 + .009 * r + .016 * t) * k, at(lerp(a0, a1, t)), n * sg, lerp(L0, L1, t) * k, w * k, 'wcov', bone, 'petal', bend=-.03, camber=.22, m=8, back=False, nx=3)
wing('waR', c + fw * .20 + up * .07 + X_ * .14, 20, -.33, .92)
# ---- the skirt: flank feathers opened into a turning disc, black on top, sunset along the hem
SC = c - fw * .13; sn = unit(V(0, .955, .295)); s1 = unit(np.cross(X_, sn)); s1 = s1 if s1[2] > 0 else -s1
for r, (cnt, r0, L_, w, dr, pn, bd, off) in enumerate(((34, .10, .60, .052, 9, 'skirt2', .16, -.030), (32, .11, .49, .050, 5, 'skirt1', .14, .000), (28, .11, .36, .046, 0, 'skirt0', .10, .028), (24, .12, .23, .040, -10, 'skirt0', .04, .052))):
    for i in range(cnt):
        a = 2 * PI * (i + .5 * (r % 2)) / cnt; ea = s1 * np.cos(a) + X_ * np.sin(a); k = 1 + .045 * (-1) ** i; K.quill(SC + ea * r0 + sn * (off + .006 * (-1) ** i), ea * np.cos(rad(dr)) - sn * np.sin(rad(dr)), sn, L_ * k, w, pn, 'hips', 'tail', bend=bd, side=.20, camber=.26, twist=.22, mirror=False, m=11)
# ---- the sunrise: long flank plumes thrown up behind, falling over in one great curl
rp = np.random.default_rng(8); E2 = unit(V(0, 1, -.38)); BZ = V(0, 0, -1)
for r, (cnt, L0, L1, w, z, pn, u0, u1) in enumerate(((15, 1.50, 1.04, .030, .215, 'plume2', .0, 1.), (15, 1.30, .92, .028, .190, 'plume1', .03, .97), (13, 1.06, .74, .026, .165, 'plume0', .0, .94))):
    for i in range(cnt):
        u = lerp(u0, u1, (i + rp.uniform(-.2, .2) * (i > 0)) / (cnt - 1)); a0 = lerp(2, 84, u ** .9) + rp.uniform(-2, 2); tr = lerp(74, 62, u) * rp.uniform(.8, 1.2); L_ = lerp(L0, L1, u ** 1.3) * rp.uniform(.93, 1.06); p = c + fw * (.04 - .12 * u) + up * z + X_ * (.014 + .080 * u); ln = rp.uniform(-.06, .05)
        K.curl(p, a0, tr, L_, w * rp.uniform(.9, 1.1), pn, 'spine', X_, E2, lean=ln, m=14)
        for sg, k in ((1, .97), (-1, 1.05)): K.curl(p, a0 + sg * 2.2, tr * (1 + sg * .16) + sg * 5, L_ * k, w * .30, pn, 'spine', X_, E2, lean=ln + .02 * sg, camber=0., m=12, nx=2)
# ---- tail: a short dark fan that holds the wires
td = unit(-fw * .62 + V(0, -.10, -.75)); tn = unit(np.cross(X_, td)); tn = tn if tn[1] > 0 else -tn
for i, a in enumerate((6, 17, 28, 39, 50)): a_ = rad(a); K.quill(T0 + fw * .05 + X_ * .010 * i - tn * .006 * i, td * np.cos(a_) + X_ * np.sin(a_), tn, (.46, .455, .44, .42, .39)[i], .052, 'tail', 'tail0', 'tail', bend=.06, side=.02 * i, camber=.20, twist=-.10, m=11)
# ---- the ring: two wires, each curled right round, a teal disc hanging in the last curl
CW, RW = V(.660, .400, -.120), .250; w1 = unit(V(.93, 0, -.14)); w2 = V(0, 1, 0); wn = unit(np.cross(w1, w2)); wn = wn if wn[2] > 0 else -wn
th = np.linspace(rad(165), rad(165 + 515), 64); rw = np.interp(np.linspace(0, 1, 64), [0, .10, .68, 1.], [RW * 1.05, RW, RW * .97, RW * .42]); curl = CW + w1 * (np.cos(th) * rw)[:, None] + w2 * (np.sin(th) * rw)[:, None] + wn * np.linspace(-.030, .030, 64)[:, None]
g0, g1 = T0 + td * .12 + X_ * .016 + tn * .012, curl[0]; t0, t1 = (td + X_ * .30) * .95, unit(curl[1] - curl[0]) * .75; u_ = np.linspace(0, 1, 40)[:, None]; lead = ((2 * u_ ** 3 - 3 * u_ ** 2 + 1) * g0 + (u_ ** 3 - 2 * u_ ** 2 + u_) * t0 + (3 * u_ ** 2 - 2 * u_ ** 3) * g1 + (u_ ** 3 - u_ ** 2) * t1)[:-1]
wire = catmull(list(lead[::4]) + list(curl[::3]) + [curl[-1]], 150); K.hard2(list(wire[::3]), np.interp(np.linspace(0, 1, len(wire[::3])), [0, .2, .8, 1], [.0175, .0140, .0118, .0090]), 'wire', 'tail0', n=130, seg=8)
E_ = curl[-1]; dc = E_ + unit(curl[-1] - curl[-2]) * .050
for r, (cnt, L_, w, off) in enumerate(((12, .076, .0225, 0.), (9, .050, .0190, .010), (6, .027, .0130, .017))):
    for sg in (1, -1):
        for i in range(cnt): a = 2 * PI * (i + .5 * (r % 2)) / cnt; ea = w1 * np.cos(a) + w2 * np.sin(a); K.quill(dc + wn * sg * off + ea * .004, ea, wn * sg, L_, w, 'disc', 'tail0', 'petal', bend=-.22, side=.35, camber=.30, m=8, nx=3, back=False)
K.lay()
# ---- skin under the feathers
def legs(A, N, q, P): return smooth(.47, .42, A[:, 1]) * (np.abs(A[:, 0]) < .40) * (A[:, 2] > -.30), mix(hexc('#3a4350'), hexc('#8496a4'), smooth(-.2, .8, N[:, 2])), 0.
NL = cKDTree(catmull([K.hit(h(0, .02, z_), V(0, y_, d_), .5)[0] for z_, y_, d_ in ((-.03, 1, -.2), (-.05, .6, -.8), (-.05, -.1, -1))] + [K.hit(c + fw * t_, up + V(0, 0, -.2), .5)[0] for t_ in (.44, .34, .22)], 120).copy())
def napeg(A, N, q, P): d, j = NL.query(P, workers=-1); return smooth(1.1, .8, d / (np.interp(j, [0, 60, 119], [.110, .095, .035]))) * 1., '#d8892e', 0.
def eyering(A, N, q, P): e_ = K.ball; D = A - e_['c']; x, y = D @ e_['u'] / e_['z'], D @ e_['v'] / e_['z']; d = np.hypot(x * .92, y * 1.06); return smooth(1.30, 1.16, d + .10 * np.maximum(y, 0)) * (D @ e_['d'] > 0) * .95, mix(hexc('#0c5f66'), hexc('#24bdb2'), smooth(.4, -.9, y)), 0.
def rings(A, N, q, P): y = A[:, 1]; return .55 * smooth(.35, .0, np.abs((y / .028) % 1 - .5)) * smooth(-.1, .5, N[:, 2]) * (y < .42) * (y > .05), '#1c222b', 0.
K.coat(INK, '#1c1826', '#2a1c2a', 'feather', .045, marks=[napeg, eyering, K.m_lid('#050408', .003, .010, .8), legs, rings], sizef=lambda p: np.where(p[:, 1] < .45, .020, np.where(np.linalg.norm(p - hc, axis=1) < .24, .018, .036)), tone=.10, gap=.25)
K.lift = 0.; K.pose = dict(spine=[0, -.05, .03], chest=[-.02, -.06, .04], neck=[.04, .04, .02], head=[.04, .10, .10], baR=[-0.002, 0, 0.230], bbR=[-0.213, 0, 0], bcR=[0.181, 0, 0], bdR=[0.146, 0.305, 0.031], baL=[.02, 0, .09], bdL=[0, 0, -.09]); K.alive = .05; K.save(tris=36000)
