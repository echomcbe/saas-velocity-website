"""Leaf class toolbox for leaf_06 to leaf_12, L1, L2: real leaves with fold, veins and thickness, palm fans and fronds, lobed oak leaves, trees, tubes, sprouts, flowers.

    from leaf_a_kit import *
    class Me(Leafy): pass
    K = Me('leaf_07'); K.paint('palm', ['#..', ...], art=veined(...)); K.blade(...); K.fanleaf(...); K.tree(...)
A colour made with K.paint may have art = f(P, N, t, x, c, e) -> (colour, relief, glow): t from root to tip, x from the midrib (0) to the edge (1)."""
from plans import *
import os, json
PI = np.pi; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); rad = np.radians
LEAFS = {k: pch(*v) for k, v in dict(
    mango=([0, .10, .30, .60, .85, 1], [.10, .52, .95, .92, .42, .02]), broad=([0, .08, .28, .55, .82, .95, 1], [.18, .62, 1., .92, .46, .13, .01]), lance=([0, .15, .40, .75, 1], [.22, .80, 1., .55, .01]),
    petal=([0, .20, .55, .80, .93, 1], [.22, .62, 1., .92, .55, .10]), round=([0, .10, .35, .65, .90, 1], [.25, .75, 1., .96, .55, .05]), drop=([0, .15, .40, .66, .88, 1], [.30, .66, 1., .82, .34, .01]),
    wedge=([0, .20, .50, .62, .80, .92, 1], [.02, .36, .88, 1., .74, .36, .01]), oak=([0, .10, .40, .68, .90, 1], [.12, .40, .80, 1., .62, .10]), grass=([0, .10, .5, .8, 1], [.75, 1., .80, .42, .01])).items()}
def veined(vein, n=9, w=.10, slant=.32, rim=None, rimw=.12, amt=.75, glow=0., net=.18, rg=0.):
    """Paints midrib, side veins that run to the edge, a fine net between them, and a rim."""
    v_ = hexc(vein)
    def art(P, N, t, x, c, e):
        y = (t - slant * x * .5) * n; d = np.abs(y - np.round(y)) / n; side = smooth(w * .13, w * .05, d) * smooth(1., .82, x) * smooth(.02, .06, t); mid = smooth(w, w * .45, x * (.6 + t)); m = np.maximum(mid, side * .75); nt = noise3(P, 60., 2) - .5
        c = c * (1 + net * 2 * nt)[:, None]; c = c * (1 - .16 * smooth(.35, .05, np.abs(y - np.round(y) - .22)) * (1 - m))[:, None]; c = mix(c, v_, m * amt); g = c * (glow * m)[:, None]; h = .0012 * m
        if rim: r = np.maximum(smooth(1 - rimw, 1 - rimw * .4, x), smooth(.95, 1., t)); c = mix(c, hexc(rim), r * .9); g = g + c * (r * rg)[:, None]
        return c, h, e * (1 - m)[:, None] + g
    return art
def calm(path):
    """Leaves made of two thin sheets (blades with a back) must not be moved by wonder's flow: the game pushes every corner along its normal, the two sheets have opposite normals, so they pass through each
    other and both turn their unseen side to the eye: the tips vanish. The leaf keeps its bones, only this shiver is taken out. Also:  python leaf_a_kit.py model.glb"""
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components; from scipy.spatial import cKDTree as KD; from wonder import load, store, arr
    g, V_ = load(path); hit = 0
    for p in g['meshes'][0]['primitives']:
        if '_WONDER' not in p['attributes']: continue
        P, N = [arr(g, V_, p['attributes'][q]).astype(float) for q in ('POSITION', 'NORMAL')]; f = arr(g, V_, p['indices']).reshape(-1, 3).astype(np.int64); a = arr(g, V_, p['attributes']['_WONDER']).astype(np.float32).copy()
        _, ix = np.unique(np.round(P * 20000).astype(np.int64), axis=0, return_inverse=True); ix = ix.ravel(); T = ix[f]; n = int(ix.max()) + 1; _, lab = connected_components(sp.coo_matrix((np.ones(2 * len(T)), (np.r_[T[:, 0], T[:, 1]], np.r_[T[:, 1], T[:, 2]])), (n, n)), False); lab = lab[ix]; m = int(lab.max()) + 1
        q = np.where(a[:, 1] > .002)[0]
        if not len(q): continue
        size = np.ptp(P, 0).max(); e, o = KD(P).query(P[q], k=min(64, len(P)), workers=-1); e = np.where((N[o] * N[q][:, None]).sum(2) < -.4, e, np.inf).min(1)          # how thick the leaf is here: the way to the nearest corner that looks the other way
        for c in np.unique(lab[q]):
            z = lab[q] == c; th = e[z]; th = np.median(th[np.isfinite(th)]) if np.isfinite(th).mean() > .3 else np.inf; top = np.sqrt(.33 * th / (.045 * size)); v = q[z]
            if a[v, 1].max() > top: hit += len(v); a[v, 1] *= (top / a[v, 1].max()) if top > .05 else 0.
        i = g['accessors'][p['attributes']['_WONDER']]; V_[i['bufferView']] = a.tobytes(); i.pop('byteOffset', None)
    if hit: store(path, g, V_)
    print(f'calm: {hit} corners of thin leaves no longer shiver apart', flush=True)
class Leafy(Beast):
    joint = .022        # how wide the skin passes from one bone to the next, in metres; giants need more, or single triangles turn over at the shoulder
    def save(s, *a, **k):
        import kit, sys; skin0 = kit.skin
        cnt = {}          # triangles per paint: shows where the budget goes
        for q in s.parts:
            try: (v_, f_, u_), bn_, mi_ = q[0], q[2], q[3]; k_ = int(np.median(u_[:, 0]) // 2); cnt[k_] = cnt.get(k_, 0) + len(f_) * (2 if mi_ else 1)
            except Exception: pass
        nm = {k: q for q, k in s.pi.items()}; print('triangles by paint:', sorted(((nm.get(k, k), n) for k, n in cnt.items()), key=lambda q: -q[1]))
        def skin(A, P, nb, side):
            W = skin0(A, P, nb, side)
            hd = [i for i, b in enumerate(s.b.bones) if b[0] in ('head', 'jaw')]; m = smooth(.30, .05, W[:, hd].sum(1))[:, None]; U = W.astype(float) ** (.022 / s.joint); U /= U.sum(1, keepdims=True); o = np.argsort(-U, axis=1)[:, 4:]; np.put_along_axis(U, o, 0., 1); U /= U.sum(1, keepdims=True); return (W * (1 - m) + U * m).astype(np.float32)
        if s.joint > .022: kit.skin = skin          # else the shared width, which kit.finish fits to the triangles
        try: super().save(*a, **k)
        finally: kit.skin = skin0
        # calm(sys.argv[1]) is no longer needed: since 23 Dec wonder.js moves the leaves only across the wave
    def done(s, out, tex, skin, hard, sheet=None, res=.0066, tris=88000, head_tex=2.8):      # as in hero.py, but the draft of a giant keeps a grid that fits its size
        if not os.environ.get('DRAFT') or res <= .012: return super().done(out, tex, skin, hard, sheet, res=res, tris=tris, head_tex=head_tex)
        s.eyes = [1] if s.dec else []; s.finish(out, skin, hard, sheet, {}, tex, res=res * 1.25, tris=44000, head_tex=head_tex); json.dump(dict(H=float(s.H), hc=[float(q) for q in s.hc]), open(out + '.json', 'w'))
    def paint(s, name, c, art=None, **k): s.pal(name, c, **k); s.pals[name]['art'] = art; return name
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if callable(p.get('art')): c, h2, e = p['art'](P, N, t, x, c, e); h = h + h2
        return c, h, r, e
    def mesh(s, v, f, t, x, pal, bone, mirror=False): s.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.clip(t, 0, 1) * .9995 + 2 * s.T(pal), np.clip(x, 0, 1)]), 8, bone, mirror))
    def glassy(s, rough=.6):
        """Allows K.glass(v, f, x, paint, bone): veils that thin out (paint returns colour, height, alpha, light). Call once before the first veil."""
        import types, struct, kit, json as js, earth_a_kit as EK
        s.GL = []; s.glass_rough = rough; s.glass = types.MethodType(EK.Rock.glass, s); s._glass = types.MethodType(EK.Rock._glass, s); W0 = kit.write_glb
        def write(path, bones, parts, **q):
            W0(path, bones, parts + ([s._glass(bones)] if s.GL else []), **q)
            if not s.GL: return
            d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = js.loads(d[20:20 + n]); [(m.update(alphaMode='BLEND'), m.pop('alphaCutoff', None)) for m in J['materials'] if m['name'] == 'water']; j = js.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
        kit.write_glb = write
    def leaflets(s, items, pal, bone, fold=.3, curl=.12, back=True, mirror=False):
        """Lean leaves for crowns: 6 triangles in front and 4 behind, so that the pack has nothing to melt. items as in blades: (root, direction, face, length, half width[, bend])."""
        TT = np.array([0, .30, .66, 1, .66, .30, .45]); XX = np.array([0, .86, .80, 0, -.80, -.86, 0]); UP = np.array([0, 0, -.02, -.05, -.02, 0, 1.]); F1 = np.array([[6, i, (i + 1) % 6] for i in range(6)]); F2 = np.array([[0, 5, 1], [1, 5, 4], [1, 4, 2], [2, 4, 3]]); VV, FF = [], []
        for k, it in enumerate(items):
            o, d, n, L, w = it[:5]; bend = it[5] if len(it) > 5 else 0.; d = unit(V(*d)); n = V(*n) - d * np.dot(V(*n), d); n = unit(n if np.linalg.norm(n) > 1e-3 else np.cross(d, V(.3, .8, .5))); q = np.cross(n, d)
            v = V(*o) + d * (TT * L)[:, None] + q * (XX * w)[:, None] + n * (UP * fold * w + (bend + curl) * L * TT ** 2 - curl * L * TT)[:, None]; g = np.cross(v[F1[0, 1]] - v[6], v[F1[0, 2]] - v[6]) @ n > 0; VV.append(v); FF.append((F1 if g else F1[:, ::-1]) + 14 * k); VV.append(v - n * .02 * w); FF.append((F2 if g else F2[:, ::-1]) + 14 * k + 7) if back else None
            if back: b0 = FF[-1] - 14 * k - 7; b0 = b0 if np.cross(v[b0[0, 1]] - v[b0[0, 0]], v[b0[0, 2]] - v[b0[0, 0]]) @ n < 0 else b0[:, ::-1]; FF[-1] = b0 + 14 * k + 7
        if items: s.mesh(np.vstack(VV), np.vstack(FF), np.tile(TT, 2 * len(items)), np.tile(np.abs(XX), 2 * len(items)), pal, bone, mirror)
    def ridges(s, items, pal, bone, high=.55, mirror=False):
        """Lean bark: a folded ridge of 6 triangles, open towards the wood. items: (root, direction, face, length, half width[, bend])."""
        TT = np.array([0, .16, .78, 1, .78, .16, .20, .72]); XX = np.array([0, 1, .72, 0, -.72, -1, 0, 0]); UP = np.array([0, 0, 0, 0, 0, 0, 1., .85]); F1 = np.array([[0, 1, 6], [1, 2, 7], [1, 7, 6], [2, 3, 7], [3, 4, 7], [4, 5, 6], [4, 6, 7], [5, 0, 6]]); VV, FF = [], []
        for k, it in enumerate(items):
            o, d, n, L, w = it[:5]; bend = it[5] if len(it) > 5 else 0.; d = unit(V(*d)); n = V(*n) - d * np.dot(V(*n), d); n = unit(n); q = np.cross(n, d); v = V(*o) + d * (TT * L)[:, None] + q * (XX * w)[:, None] + n * (UP * high * w + bend * L * TT ** 2)[:, None]; g = np.cross(v[2] - v[1], v[7] - v[1]) @ n > 0; VV.append(v); FF.append((F1 if g else F1[:, ::-1]) + 8 * k)
        if items: s.mesh(np.vstack(VV), np.vstack(FF), np.tile(TT, len(items)), np.tile(np.abs(XX), len(items)), pal, bone, mirror)
    def tube(s, pts, r, pal, bone, n=24, seg=9, mirror=False, gnarl=0., tw=3., flat=1., up=(0, 0, 1), closed=False, t0=0., t1=1., raw=False):
        C = np.asarray(pts, float) if raw else catmull([V(*p) for p in pts], n); n = len(C); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, n); R = np.interp(t, np.linspace(0, 1, len(r)), r); u = V(*up); u = u if np.linalg.norm(np.cross(T[0], u)) > .1 else V(1, .1, .2); A = [unit(np.cross(T[0], u))]
        for i in range(1, n): A.append(unit(A[-1] - T[i] * np.dot(A[-1], T[i])))
        A = np.array(A); Q = np.cross(A, T) * flat; a = np.linspace(0, 2 * PI, seg + 1); g = 1 + gnarl * (.6 * np.sin(3 * a[None] + tw * t[:, None] * 6) + .4 * np.sin(5 * a[None] - tw * 4 * t[:, None] + 1)); v = (C[:, None] + (A[:, None] * np.cos(a)[None, :, None] + Q[:, None] * np.sin(a)[None, :, None]) * (R[:, None] * g)[..., None]).reshape(-1, 3); m = seg + 1
        i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; F = np.concatenate([np.c_[i * m + j, (i + 1) * m + j, i * m + j + 1], np.c_[i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1]]); q = np.cross(v[F[:, 1]] - v[F[:, 0]], v[F[:, 2]] - v[F[:, 0]]); F = F if (q * (v[F[:, 0]] - np.repeat(C, m, 0)[F[:, 0]])).sum() > 0 else F[:, ::-1]
        s.mesh(v, F, np.repeat(lerp(t0, t1, t), m), np.tile(np.abs(np.sin(a)), n), pal, bone, mirror); return C
    def orb(s, o, r, pal, bone, ax=(0, 1, 0), n=9, m=13, mirror=False, bump=0., freq=6., prof=None):
        """Ball, egg or fruit. t runs from bottom to top."""
        a, b = np.linspace(-PI / 2, PI / 2, n), np.linspace(0, 2 * PI, m + 1); z = np.sin(a); w = np.cos(a) if prof is None else np.interp((z + 1) / 2, np.linspace(0, 1, len(prof)), prof) * np.sqrt(np.maximum(0, 1 - np.abs(z) ** 7)); v = np.stack([np.outer(w, np.cos(b)), np.outer(z, np.ones(m + 1)), np.outer(w, np.sin(b))], 2).reshape(-1, 3); r = np.broadcast_to(np.asarray(r, float), (3,))
        if bump: v = v * (1 + bump * 2 * (noise3(v + V(*o) * 3 + 5, freq / 3, 3) - .5))[:, None]
        v = (v * r) @ align(ax).T + V(*o); M = m + 1; F = np.array([q for i in range(n - 1) for j in range(m) for q in ([i * M + j, (i + 1) * M + j, i * M + j + 1], [i * M + j + 1, (i + 1) * M + j, (i + 1) * M + j + 1])]); s.mesh(v, F, np.repeat((z + 1) / 2, M), np.tile(np.abs(np.sin(b / 2)), n), pal, bone, mirror)
    def blades(s, items, pal, bone, prof='broad', m=8, nx=5, fold=.25, cup=0., wave=0., waves=3, lobes=0, lobe=.32, thick=.02, mirror=False, back=True, t0=0., t1=1., serr=0.):
        """Leaves in one go. items: (root, direction, face, length, half width[, bend, side, twist]). bend > 0: the tip turns towards the face, side: sweeps sideways. lobes: number of round lobes on each side, thick: part of the half width."""
        if not len(items): return
        t = np.linspace(0, 1, m) ** .93; X = np.linspace(-1, 1, nx); W0 = LEAFS[prof](t); VV, base = [], 0
        if lobes: ph = np.clip((t - .10) / .90, 0, 1) * lobes; W0 = W0 * (1 - lobe * (.5 + .5 * np.cos(2 * PI * ph)) ** 1.3 * (t > .05) * (t < .985))
        if serr: W0 = W0 * (1 - serr * (np.arange(m) % 2) * (t > .08) * (t < .95))
        i, j = [q.ravel() for q in np.meshgrid(np.arange(nx - 1), np.arange(m - 1), indexing='ij')]; F0 = np.concatenate([np.c_[i * m + j, i * m + j + 1, (i + 1) * m + j], np.c_[(i + 1) * m + j, i * m + j + 1, (i + 1) * m + j + 1]])
        for it in items:
            o, d, n, L, w = it[:5]; bend, side, twist = (list(it[5:]) + [0., 0., 0.])[:3]; d = unit(V(*d)); n = V(*n) - d * np.dot(V(*n), d); n = unit(n if np.linalg.norm(n) > 1e-3 else np.cross(d, V(.3, .8, .5))); q = np.cross(d, n); C = V(*o) + d * (t * L)[:, None] + n * (bend * L * t ** 2)[:, None] + q * (side * L * t ** 2)[:, None]; T = unit3(np.gradient(C, axis=0)); N_ = unit3(n - T * (T @ n)[:, None]); Q = np.cross(T, N_); W = W0 * w
            if twist: a = twist * t; N_, Q = N_ * np.cos(a)[:, None] + Q * np.sin(a)[:, None], Q * np.cos(a)[:, None] - N_ * np.sin(a)[:, None]
            swp = (.32 * lobe * L / max(lobes, 1) if lobes else 0.)
            G = np.stack([C + Q * (W * x)[:, None] + T * (swp * abs(x) * smooth(0, .2, t) * (1 - t))[:, None] + N_ * (fold * W * abs(x) + cup * W * x * x + wave * w * np.sin(2 * PI * waves * t + (2. if x > 0 else 0)) * abs(x) ** 2 * smooth(0, .2, t) * (1 - t ** 4))[:, None] for x in X]); th = (thick * w * (1.02 - np.abs(X) ** 2.5))[:, None, None] * N_[None]; VV.append((G + th).reshape(-1, 3)); back and VV.append((G - th).reshape(-1, 3))
        k = len(items); M = m * nx; v = np.vstack(VV); q = np.cross(VV[0][F0[:, 1]] - VV[0][F0[:, 0]], VV[0][F0[:, 2]] - VV[0][F0[:, 0]]).sum(0); F0 = F0 if q @ (G * 0 + N_[None]).reshape(-1, 3).sum(0) * 1 > 0 or k > 1 and True else F0[:, ::-1]
        fr = unit(V(*items[0][2])); d0 = unit(V(*items[0][1])); fr = fr - d0 * (fr @ d0); F0 = F0 if q @ fr > 0 else F0[:, ::-1]; sets = 2 if back else 1; F = np.vstack([(F0 if z % sets == 0 else F0[:, ::-1]) + z * M for z in range(k * sets)]); s.mesh(v, F, np.tile(lerp(t0, t1, t), nx * k * sets), np.tile(np.repeat(np.abs(X), m), k * sets), pal, bone, mirror)
    def blade(s, o, d, n, L, w, pal, bone, bend=0., side=0., twist=0., m=16, nx=7, **k): s.blades([(o, d, n, L, w, bend, side, twist)], pal, bone, m=m, nx=nx, **k)
    def fanleaf(s, hub, mid, n, R, a0, a1, k, pal, bone, fold=.42, bend=-.10, short=.80, mirror=False, m=16, tipbend=0., wid=1.25, cone=.12, order=None):
        """A pleated palm fan: k folded segments grow from one hub, joined up to half their length, then each has its own point. Angles in degrees in the plane across n, 0 = mid."""
        mid = unit(V(*mid)); n = V(*n); n = unit(n - mid * (n @ mid)); q = np.cross(n, mid); A = np.linspace(a0, a1, k); da = abs(rad(a1 - a0)) / max(1, k - 1); it = []
        for i, a in enumerate(A):
            u = (i / max(1, k - 1) - .5) * 2; L = R * (1 - (1 - short) * abs(u) ** 1.7) * (1 + .03 * np.sin(i * 2.4)); d = mid * np.cos(rad(a)) + q * np.sin(rad(a)); it.append((V(*hub) + n * (.0015 * i), d + n * cone, n - d * cone, L, np.tan(da / 2) * L * .62 * wid, bend, tipbend * u))
        s.blades(it, pal, bone, 'wedge', m, 5, fold=fold, thick=.03, mirror=mirror)
    def frond(s, C, L, w, pal, stem, bone, n, k=14, r=.010, droop=.25, mirror=False, m=7, sweep_=.75, prof='grass', t0=.06):
        """A feather palm frond: a curved rib with pairs of narrow leaflets. bone: a name or f(t)."""
        C = catmull([V(*p) for p in C], 80); T = unit3(np.gradient(C, axis=0)); s.tube(C[::4], [r, r * .8, r * .5, r * .15], stem, bone if isinstance(bone, str) else bone(.3), seg=7, raw=True, mirror=mirror); n = V(*n); G = {}
        for i in range(k):
            t = lerp(t0, .97, i / (k - 1)); j = int(t * 79); N_ = unit(n - T[j] * (n @ T[j])); Q = np.cross(T[j], N_); l = L * np.interp(t, [0, .15, .45, .8, 1], [.45, .85, 1., .72, .34])
            for sg in (-1, 1): G.setdefault(bone if isinstance(bone, str) else bone(t), []).append((C[j] - N_ * r * .3, Q * sg + T[j] * lerp(sweep_, 2.2, t ** 3) + N_ * .22, N_, l, w * (.7 + .4 * np.sin(PI * t)), -droop, 0.))
        for b, it in G.items(): s.blades(it, pal, b, prof, m, 3, fold=.35, thick=.05, mirror=mirror)
    def crown(s, o, r, pal, leafpal, bone, up=(0, 1, 0), n=60, L=.05, lobes=0, bump=.22, seed=1, prof='broad', ball=(9, 13), mirror=False, low=-.35, lift=.55, w=.36):
        """The crown of a tree: a lumpy cushion, covered by leaves that overlap like tiles from the top down."""
        o, up = V(*o), unit(V(*up)); r = np.broadcast_to(np.asarray(r, float), (3,)); s.orb(o, r * .90, pal, bone, up, *ball, mirror=mirror, bump=bump, freq=7.); R = align(up); g = np.random.default_rng(seed); it = []
        for i in range(n):
            y = lerp(low, 1., (i + .5) / n); a = i * 2.39996 + g.uniform(-.25, .25); q = np.sqrt(max(0, 1 - y * y)); nl = V(q * np.cos(a), y, q * np.sin(a)); p = o + R @ (nl * r); nn = unit(R @ (nl / r)); d = unit(-up + nn * nn.dot(up) + 1e-3 * R[:, 0]) if y < .93 else unit(np.cross(nn, R[:, 0])); k = g.uniform(.75, 1.2); it.append((p - d * L * .45 * k, d + nn * lift + g.normal(size=3) * .22, nn, L * k, L * w * k, -.18, g.uniform(-.1, .1)))
        s.blades(it, leafpal, bone, prof, 6 if not lobes else 9, 3, fold=.30, thick=.05, lobes=lobes, mirror=mirror, back=False)
    def column(s, n, parent, pts, rad, paw=0., toes=4, k=.5, swell=1.12):
        """Leg or arm of a big creature: one smooth column, the joints melt in proportion to the thickness."""
        P = [V(*p) for p in pts]; par = parent; nm = [n + c for c in 'abcd'[:len(P) - 1]]
        for q, p in zip(nm, P): s.pair(q, par, p); par = q
        for i in range(len(P) - 1):
            m, r = lerp(P[i], P[i + 1], .45), lerp(rad[i], rad[i + 1], .40) * swell; s.b.cap(nm[i] + 'R', P[i], m, rad[i], r, rad[i] * k * (1.3 if i == 0 else 1)); s.b.cap(nm[i] + 'R', m, P[i + 1], r, rad[i + 1], rad[i + 1] * k)
        if paw: s.paw(nm[-1] + 'R', P[-1], paw, toes)
        return P
    def flower(s, o, n, r, pal, heart, bone, k=5, cup=.35, prof='round', mirror=False, spin=0., w=.52, m=7, bend=.18):
        o, n = V(*o), unit(V(*n)); u = unit(np.cross(n, V(.3, .2, 1.))); q = np.cross(n, u); s.blades([(o + n * r * .02 * (i % 2), u * np.cos(a) + q * np.sin(a) + n * cup, n - (u * np.cos(a) + q * np.sin(a)) * cup, r, r * w, bend) for i, a in enumerate(np.arange(k) / k * 2 * PI + spin)], pal, bone, prof, m, 5, fold=.10, cup=.12, wave=.10, thick=.03, mirror=mirror); s.orb(o + n * r * .08, r * .17, heart, bone, n, 5, 8, mirror=mirror)
    def sprout(s, x, z, h, pal, stem, bone, face=0., k=2, w=.30, y=0., prof='mango', bend=-.25, r=.010):
        """A seedling: a bent stalk and a pair (or whorl) of leaves."""
        f = V(np.sin(face), 0, np.cos(face)); C = s.tube([V(x, y - .01, z), V(x, y + h * .4, z) + f * h * .04, V(x, y + h, z) + f * h * .16], [r, r * .8, r * .6], stem, bone, 8, 6); t = C[-1]; it = []
        for i in range(k): a = face + i / k * 2 * PI + (.5 if k > 2 else PI / 2); d = V(np.sin(a), 0, np.cos(a)); it.append((t - V(0, h * .02, 0), d + V(0, .65, 0), V(0, 1, 0) - d * .4, h * .72, h * .72 * w, bend))
        s.blades(it, pal, bone, prof, 8, 5, fold=.25, thick=.04)
if __name__ == '__main__':
    for q_ in sys.argv[1:]: calm(q_)
