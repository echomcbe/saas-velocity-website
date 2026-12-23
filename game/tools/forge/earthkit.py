"""Stone, raw earth and broken ground for the earth class: chunks with chipped edges, clods with moss on top, stone picks, a floor that breaks open.
Every function hands finished parts to `add(v, f, paint, bone, mirror)`; paint(P, N) returns colour, relief, roughness, glow like all stone of the class.

    import earthkit as ek
    add = ek.adder(K, STONE)                                        # STONE: the list of paint functions behind material 7
    ek.rock(add, (.4, .5, 0), .09, 'veil5', seed=3)                 # a boulder;  kind='clod' = a slab of earth with moss on it
    ek.ground(add, feet=[(.15, .12), (-.15, .12)], R=.75)           # the floor opens; everything on bone `perch`, so only pictures show it
"""
import numpy as np
from plans import *
from scipy.spatial import cKDTree, ConvexHull, HalfspaceIntersection, Voronoi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
X = hexc; AMBER = '#ff9a22'
STONES = ['#1d2a26', '#3d5148', '#6b7f6c', '#a9b598']; SOIL = ['#2e1712', '#5a2f1e', '#8a5230', '#c08a56']; MOSS = ['#24400f', '#4f7a1c', '#8fae2e', '#d3dc6a']

def harden(v, f, ang=20.):
    """Splits a mesh along its sharp edges, so flat faces stay flat."""
    n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12; F = len(f); E = {}
    for t in range(F):
        for i in range(3): a, b = f[t, i], f[t, (i + 1) % 3]; E.setdefault((min(a, b), max(a, b)), []).append((t, i, (i + 1) % 3, a < b))
    r, c = [], []
    for q in E.values():
        if len(q) == 2 and n[q[0][0]] @ n[q[1][0]] > np.cos(np.radians(ang)): (t, i, j, s), (t2, i2, j2, s2) = q; a, b = (i, j) if s else (j, i); a2, b2 = (i2, j2) if s2 else (j2, i2); r += [t * 3 + a, t * 3 + b]; c += [t2 * 3 + a2, t2 * 3 + b2]
    m, lb = connected_components(coo_matrix((np.ones(len(r)), (r, c)), (F * 3, F * 3)), False); w = np.zeros((m, 3)); w[lb] = v[f.reshape(-1)]; return w, lb.reshape(-1, 3)
def adder(K, STONE): return lambda v, f, fn, bone, mirror=False: (STONE.append(fn), K.parts.append(((v, f, np.full(len(v), len(STONE) - 1.)), 7, bone, mirror)))
def outer(v, f, c=None): c = v.mean(0) if c is None else c; n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); w = (n * (v[f].mean(1) - c)).sum(1) < 0; f = f.copy(); f[w] = f[w][:, ::-1]; return f
def polyhedron(rng, n=11, bevel=.13):
    """A chunk of about unit size, cut by n random planes, its edges knocked off. Returns points, faces, plane normals, plane distances."""
    i = np.arange(n) + .5; y = 1 - 2 * i / n; a = i * 2.39996 + rng.uniform(0, 6.283); s = np.sqrt(1 - y * y); D = np.c_[np.cos(a) * s, y, np.sin(a) * s] + rng.normal(0, .24, (n, 3)); D /= np.linalg.norm(D, axis=1, keepdims=True); d = rng.uniform(.70, 1., n); P = HalfspaceIntersection(np.c_[D, -d], np.zeros(3)).intersections; P = P[np.linalg.norm(P, axis=1) < 2.2]
    if bevel: Q = [lerp(p, P[np.abs(P @ D[k] - d[k]) < 1e-6].mean(0), bevel) for k in range(n) for p in P[np.abs(P @ D[k] - d[k]) < 1e-6]]; P = np.array(Q)
    H = ConvexHull(P); u, iv = np.unique(H.simplices, return_inverse=True); v = P[u]; return v, outer(v, iv.reshape(-1, 3)), D, d
def moss(P, N, amount, seed=0): w = noise3(P + seed, 8., 3) - .5; g = noise3(P, 60., 2) - .5; m = smooth(.34, .60, N[:, 1] * .72 + 1.0 * w + .30 * (amount - .5)) * (amount > 0); return m, ramp(MOSS, np.clip(.45 + 1.1 * g + .6 * w, 0, 1)), .003 + .006 * g
def rock(add, c, r, bone, seed=0, kind='stone', sq=(1, 1, 1), cols=None, green=.6, light=.9, mirror=False, n=None, bevel=None, crack=.0, turn=None, amber=('#ff9a22', '#ffb23c', '#ffc85a')):
    """A boulder ('stone') or a slab of raw earth ('clod': moss and grass on top, layers of soil, stones in it). light: amber on its underside; crack: amber in its cracks."""
    rng = np.random.default_rng(seed * 7 + 5); n = n or (12 if r > .03 else 8); v, f, D, d = polyhedron(rng, n, (.13 if r > .03 else 0) if bevel is None else bevel); sq = np.array(sq, float); R = rot(*rng.uniform(-180, 180, 3)) if kind == 'stone' else rot(rng.uniform(-14, 14), rng.uniform(-180, 180), rng.uniform(-14, 14)); R = R if turn is None else turn; c = V(*c); W = (v * sq * r) @ R.T + c; W, f = harden(W, f, 14.); cols = cols or (STONES if kind == 'stone' else SOIL); tone = rng.uniform(-.10, .10); off = rng.uniform(0, 40)
    def fn(P, N):
        if mirror: k = np.where(P[:, :1] < 0, -1., 1.); P = P * np.c_[k, k * 0 + 1, k * 0 + 1]; N = N * np.c_[k, k * 0 + 1, k * 0 + 1]
        q = ((P - c) @ R) / (sq * r); s = np.sort(q @ D.T / d, 1); ed = smooth(.80, .95, s[:, -2]); w = noise3(P + off, 5. / max(r, .02) * .22, 3) - .5; g = noise3(P + off, 46., 3) - .5; v_ = np.clip(.42 + tone + .55 * w + .40 * g + .10 * N[:, 1], 0, 1); co = ramp(cols, v_); h = .004 * g; ro = np.full(len(P), .82)
        if kind == 'clod': ly = np.sin((q[:, 1] + .5 * w) * 11); co = co * (1 + .16 * ly)[:, None]; pb = smooth(.74, .80, noise3(P + off, 42., 1)); co = mix(co, X('#c9a77a'), pb * .7); h = h + .003 * pb
        co = mix(co, X(cols[-1]), ed * (.25 + .9 * np.clip(g + .3, 0, 1)) * .8); dn = smooth(.10, -.85, N[:, 1]); e = X(amber[0]) * (light * dn * (.55 + .8 * np.clip(w + .4, 0, 1)))[:, None]; co = mix(co, X(amber[1]), dn * light * .75)
        if crack: l, _, _ = cracks(P + off, r * .75, seed, .5, .07); l = l * (1 - ed * .6); co = mix(co, X(amber[2]), l * min(1, crack)); e = np.maximum(e, X(amber[0]) * (l * crack)[:, None]); h = h - .003 * l
        if green > 0: m, cm, hm = moss(P + off, N, green if kind == 'stone' else 1.5); m = m if kind == 'stone' else np.maximum(m, smooth(.35, .62, N[:, 1] + .5 * w)); m = m * (1 - dn); co = mix(co, cm, m); h = h + m * hm; ro = ro + .12 * m
        return co, h, ro, e
    add(W, f, fn, bone, mirror)
def pick(add, pts, rad, bone, mirror=True, cols=('#0f1a18', '#26362f', '#4d6354', '#8ea58a'), seg=7, rows=9, flat=.72, glow=1., seed=0):
    """A digging claw as a hewn stone pick: long flat cuts from root to point, amber light in its cracks, strongest at the root."""
    C = catmull(np.array(pts, float), rows); T = unit3(np.gradient(C, axis=0)); u = unit3(np.cross(T, V(1, 0, .02))); w = np.cross(u, T); rr = np.interp(np.linspace(0, 1, rows), np.linspace(0, 1, len(rad)), rad); rng = np.random.default_rng(seed + 11); a = (np.arange(seg) + .25) / seg * 6.283; J = 1 + rng.uniform(-.13, .13, (rows, seg)) * np.linspace(1, .4, rows)[:, None]; v = (C[:, None] + (u[:, None] * np.cos(a)[None, :, None] + w[:, None] * np.sin(a)[None, :, None] * flat) * (rr[:, None] * J)[..., None]).reshape(-1, 3); f = []
    for i in range(rows - 1):
        for j in range(seg): m = (j + 1) % seg; f += [[i * seg + j, i * seg + m, (i + 1) * seg + j], [i * seg + m, (i + 1) * seg + m, (i + 1) * seg + j]]
    f = np.array(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - C[f[:, 0] // seg])).sum() > 0 else f[:, ::-1]; v2, f2 = harden(v, f, 16.); kt = cKDTree(C); L_ = np.linalg.norm(np.diff(C, axis=0), axis=1).sum()
    def fn(P, N):
        P = np.c_[np.abs(P[:, 0]), P[:, 1:]] if mirror else P; i = kt.query(P)[1]; t = np.clip((i + np.clip(((P - C[i]) * T[i]).sum(1) / (L_ / (rows - 1)), -.5, .5)) / (rows - 1), 0, 1); g = noise3(P + seed, 40., 3) - .5; w_ = noise3(P + seed, 9., 3) - .5; c = ramp(list(cols), np.clip(.30 + .5 * w_ + .5 * g + .30 * t, 0, 1)); l, _, _ = cracks(P * V(1, .8, .8) + seed, rad[1] * 1.25, 3 + seed, .55, .050); l2, _, _ = cracks(P + 7, rad[1] * .55, 5 + seed, .5, .030); k = np.clip(l * smooth(1.02, .55, t) + .6 * l2 * smooth(.55, .1, t), 0, 1); hot = smooth(.10, .0, t); c = mix(c, X('#ffb03a'), np.clip(k + .8 * hot, 0, 1)); c = mix(c, X('#fff0b8'), smooth(.7, 1., k) * smooth(.8, .1, t) * .6); return c, .004 * g - .004 * l, np.full(len(P), .55), X('#ff9c28') * ((k * 1.5 + hot * 1.0) * glow)[:, None]
    add(v2, f2, fn, bone, mirror)
def ground(add, feet, R=.75, centre=(0., 0.), n=54, lift=.085, ring=.62, cols=None, green=.5, seed=1, bone='perch', width=.030, foot=.13, light=1., colors=('#3a1608', '#c8541a', '#ffab35', '#ffe9a8'), amber=AMBER):
    """The floor breaks open round the feet: plates of earth pushed up and tipped outwards, amber light in the gaps."""
    rng = np.random.default_rng(seed); cols = cols or SOIL; O = np.array(centre, float); pts = [np.zeros(2)]
    while len(pts) < n: q = rng.uniform(-1.15, 1.15, (12, 2)); q = q[np.linalg.norm(q, axis=1) < 1.15]; dd = np.linalg.norm(q[:, None] - np.array(pts)[None], axis=2).min(1) * (1.25 - .5 * np.linalg.norm(q, axis=1)) if len(q) else []; pts += [q[int(np.argmax(dd))]] if len(q) else []
    a = np.arange(40) / 40 * 6.283; PT = np.vstack([np.array(pts), np.c_[np.cos(a), np.sin(a)] * 1.75]) * R; vo = Voronoi(PT)
    for i in range(n):
        g_ = vo.regions[vo.point_region[i]]
        if -1 in g_ or len(g_) < 3: continue
        q = vo.vertices[g_]; o_ = np.linalg.norm(q.mean(0)) / R; q = q * np.minimum(1, R * 1.04 / (np.linalg.norm(q, axis=1) + 1e-9))[:, None]; c = q.mean(0); rn = np.linalg.norm(c) / R; q = q[np.argsort(np.arctan2(*(q - c).T))]
        if o_ > .93 or (o_ > .72 and rng.random() < .30) or len(np.unique(q.round(4), axis=0)) < 3: continue
        sz = np.linalg.norm(q - c, axis=1).mean(); gp = width * lerp(1.2, .20, smooth(.25, 1., rn)) * rng.uniform(.7, 1.4); q = c + (q - c) * max(.45, 1 - gp / sz); C = c + O; df = min([np.linalg.norm(C - np.array(p_)) for p_ in feet] + [9.]); hh = .004 + lift * np.exp(-((rn - ring) / .24) ** 2) * rng.uniform(.25, 1.) * smooth(foot * .9, foot * 1.9, df); sl = hh * rng.uniform(.35, .95) / sz; di = unit(np.r_[c, 0])[:2] if rn > .05 else np.zeros(2); y = lambda p: np.maximum(.002, hh - ((p - c) @ di) * sl); k = len(q); q1 = c + (q - c) * .90; bv = min(.010, hh * .5)
        v = np.vstack([np.c_[q[:, 0] + O[0], np.full(k, -.012), q[:, 1] + O[1]], np.c_[q[:, 0] + O[0], y(q) - bv, q[:, 1] + O[1]], np.c_[q1[:, 0] + O[0], y(q1), q1[:, 1] + O[1]]]); f = [[l * k + j, l * k + (j + 1) % k, (l + 1) * k + j] for l in (0, 1) for j in range(k)] + [[l * k + (j + 1) % k, (l + 1) * k + (j + 1) % k, (l + 1) * k + j] for l in (0, 1) for j in range(k)] + [[2 * k, 2 * k + j, 2 * k + j + 1] for j in range(1, k - 1)]; v = v.astype(float); v2, f2 = harden(v, outer(v, np.array(f), V(C[0], -.10, C[1])), 14.); tone = rng.uniform(-.14, .14); rng_m = rng.random()
        def fn(P, N, hh=hh, rn=rn, tone=tone, rng_m=rng_m):
            w = noise3(P, 9., 3) - .5; g = noise3(P, 55., 3) - .5; c_ = ramp(cols, np.clip(.45 + tone + .5 * w + .5 * g, 0, 1)); up = smooth(.3, .8, N[:, 1]); m, cm, hm = moss(P, N, green); m = m * up * smooth(.10, .45, rn) * (rng_m > .45); c_ = mix(c_, cm, m); inw = np.clip(-(N[:, 0] * (P[:, 0] - O[0]) + N[:, 2] * (P[:, 2] - O[1])) / R * 2.2 + .35, 0, 1); s = (1 - up) * smooth(hh * 1.1 + .006, -.004, P[:, 1]) * smooth(.88, .45, rn) * inw * light; s = np.maximum(s, up * .07 * smooth(.55, .1, rn) * light); c_ = mix(c_, X(amber), np.clip(s, 0, 1) * .85); return c_, .004 * g + m * hm, np.full(len(P), .9), X(amber) * s[:, None]
        add(v2, f2, fn, bone)
    m = 48; rr = np.array([0, .18, .36, .54, .74]) * R; ab = np.arange(m) / m * 6.283; v = np.vstack([np.c_[np.sin(ab) * r_ + O[0], ab * 0 + .0016 - .00005 * r_, np.cos(ab) * r_ + O[1]] for r_ in rr]); f = np.array([x for l in range(4) for j in range(m) for x in ([l * m + j, (l + 1) * m + j, l * m + (j + 1) % m], [l * m + (j + 1) % m, (l + 1) * m + j, (l + 1) * m + (j + 1) % m])]); f = f[np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1) > 1e-9]; f = f if np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])[:, 1].sum() > 0 else f[:, ::-1]
    def glow(P, N): k = np.clip(1.08 - np.hypot(P[:, 0] - O[0], P[:, 2] - O[1]) / (R * .74) + .5 * (noise3(P, 7., 3) - .5), 0, 1); c_ = ramp(list(colors), k); return c_, 0 * k, np.full(len(P), .7), c_ * (1.5 * light * smooth(.02, .6, k))[:, None]
    add(v, f, glow, bone)
def pebbles(add, n, R=(.30, .75), y=(.03, .60), size=(.010, .030), centre=(0., 0.), seed=4, bone='perch', cols=None, keepout=lambda p: False, green=.3, **kw):
    """Small stones that have lost their weight: they rise from the cracks, the smaller the higher."""
    rng = np.random.default_rng(seed); k = 0
    for _ in range(n * 30):
        if k >= n: break
        a, r_, u = rng.uniform(0, 6.283), rng.uniform(*R), rng.random() ** 1.5; p = V(np.sin(a) * r_ + centre[0], lerp(y[0], y[1], u), np.cos(a) * r_ + centre[1])
        if keepout(p): continue
        rock(add, p, lerp(size[1], size[0], u) * rng.uniform(.7, 1.25), bone, seed=int(rng.integers(1 << 20)), sq=(1, rng.uniform(.6, 1.), rng.uniform(.7, 1.)), cols=cols, green=green, light=.9 * (1 - .6 * u), **kw); k += 1
def eyeskin(c, h, r, A, N, q, EO, ED, on, cell, inner, outer, line, size=(.150, .140, .150), folds=(1.06, 1.27, 1.49), deep=.0050, reach=(1.60, 1.20), rough=.92, seed=19, fold_w=.038, u0=(.128, .118)):
    """Lids that are skin and not plastic: matt scales, dark at the lash and paler with every row until single ones lie between the scales of the face, and folds above the eye. q, EO, ED: places on the head in head heights."""
    EO, ED = np.array(EO, float), np.array(ED, float); xa = unit(np.cross(V(0, 1, 0), ED)); ya = np.cross(ED, xa); w = q - EO; lu, lv = w @ xa, w @ ya; dd = np.hypot(lu / u0[0], (lv - .010) / u0[1]); l, i, d = cracks(A * V(1., 1.45, .9), cell, seed, .20, .14); dl = smooth(.02, .55, d); near = np.linalg.norm(w / np.array(size), axis=1); far = near + .62 * (i - .5) + .30 * (noise3(A, 14., 2) - .5); ld = on * smooth(reach[0], reach[1], far); tn = smooth(.75, 1.70, near)
    fo = sum(k * np.exp(-((dd - t - .05 * np.sin(lu * 40 + t * 9)) / fold_w) ** 2) for t, k in zip(folds, (1., .85, .55))) * smooth(-.010, .055, lv) * on * smooth(2., 1.7, near); lc = mix(mix(X(inner[0]), X(inner[1]), i), mix(X(outer[0]), X(outer[1]), i), tn); c = mix(c, lc * (.78 + .30 * dl)[:, None], ld * .92); c = mix(c, X(line), np.clip(l * ld * (.55 - .30 * tn) + fo * .60, 0, .85)); return c, h + ld * .14 * cell * dl - deep * fo, np.maximum(r, lerp(np.full(len(A), .42), rough, np.maximum(ld, on * smooth(2.0, 1.4, near))))
def sink(K, p, n, R, sz, off=0., most=1.5, part=.85):
    """How far along n the middle of a stone has to lie so that its underside is in the skin nearly everywhere (R columns: along, up, out)."""
    g = np.array([(a, b) for a in (-.8, -.4, 0, .4, .8) for b in (-.8, 0, .8)]); sz = np.array(sz, float)
    for k in np.linspace(1. + off, 1. - most, 26):
        c = p + n * sz[2] * k; q = c + g[:, :1] * sz[0] * R[:, 0] + g[:, 1:] * sz[1] * R[:, 1] - R[:, 2] * sz[2] * .9
        if (field(K.base, q) < 0).mean() >= part: break
    return c
def seat(c, h, r, e, A, N, boxes, w=.032, dark='#070614', cols=MOSS, mortar=None, green=1.):
    """Skin round stones that grow out of it: a dark joint, mortar if there is any, moss that creeps out of it. boxes: (middle, R, half sizes) at x >= 0."""
    sd = np.full(len(A), 9.)
    for m, R, z in boxes: q = np.abs((A - m) @ R) - np.array(z) * .94; sd = np.minimum(sd, np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0))
    n = noise3(A, 17., 3) - .5; g = noise3(A, 62., 2) - .5
    if mortar: t = smooth(w * 1.15, w * .70, sd + w * .9 * n); c = mix(c, X(mortar) * (1 + .5 * g)[:, None], t); h = h + t * (.006 + .004 * g); r = lerp(r, .93, t); e = e * (1 - t)[:, None]
    k = smooth(w * .55, 0, sd); c = mix(c, X(dark), k * .78); e = e * (1 - k)[:, None]; m = smooth(w * 1.9, w * .35, sd + w * 3.6 * n) * smooth(-.55, .25, N[:, 1] + .5 * n) * green; c = mix(c, ramp(cols, np.clip(.46 + 1. * g + .7 * n - .45 * k, 0, 1)), m); return c, h + m * (.004 + .007 * g), lerp(r, .95, m), e * (1 - m)[:, None]
def lichen(c, h, r, e, A, spots, cols, glow=None, seed=0.):
    """Lichen: flat rosettes with a soft ragged edge, a pale rim and an older, darker middle. spots: (place, radius)."""
    n = noise3(A + seed, 26., 3) - .5; g = noise3(A + seed, 80., 2) - .5
    for p, z in spots: t = np.linalg.norm(A - p, axis=1) / z + 1.1 * n + .25 * g; m = smooth(1.12, .72, t); c = mix(c, ramp(cols, np.clip(.15 + .75 * smooth(.15, .85, t) + .5 * g, 0, 1)), m * .85); h = h + m * (.0012 + .002 * g); r = lerp(r, .95, m); e = e if glow is None else e + X(glow) * (m * smooth(.3, .8, t) * .30)[:, None]
    return c, h, r, e
def hairlines(K, paths, d=(1, -.02, .12), seed=3, rough=.012):
    """Thin cracks over the head, drawn as (y, z) in head heights and laid on the skin. Returns points and the width along them."""
    rng = np.random.default_rng(seed); Q, W = [], []
    for path in paths:
        pt = np.array(path, float)
        for k in range(2): m = (pt[1:] + pt[:-1]) / 2 + rng.normal(0, rough / (k + 1), (len(pt) - 1, 2)); o = np.empty((len(pt) * 2 - 1, 2)); o[::2], o[1::2] = pt, m; pt = o
        s = np.array([K.hit(K.h(0, y, z), V(*d), .7)[0] for y, z in pt]); L = np.linspace(0, len(s) - 1, len(s) * 16); Q.append(np.stack([np.interp(L, np.arange(len(s)), s[:, i]) for i in range(3)], 1)); W.append(np.interp(L / L[-1], [0, .12, .7, 1], [.6, 1., .7, .15]))
    return np.vstack(Q), np.concatenate(W)
def hair_paint(c, h, e, A, N, lines, w=.0030, dark='#0a0a20', light='#ffb23c', glow='#ff9a22'):
    d, j = cKDTree(lines[0]).query(A); t = d / (w * lines[1][j]); k = smooth(3., 1.3, t); g = smooth(1.35, .55, t); hz = np.exp(-(d / .016) ** 2) * lines[1][j]; c = mix(c, X(dark), k * .75); c = mix(c, X(light), g); return c, h - .0022 * k, e + X(glow) * (g * 1.25 + .10 * hz)[:, None]
def blob(rng, sub=1):
    """A soft lump of leaves of about unit size: a ball with a few hollows."""
    t = (1 + 5 ** .5) / 2; v = [unit(V(*q)) for q in ((-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1))]; f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    for _ in range(sub):
        E, g = {}, []
        def mid(a, b):
            k = (min(a, b), max(a, b))
            if k not in E: v.append(unit(v[a] + v[b])); E[k] = len(v) - 1
            return E[k]
        for a, b, c in f: x, y, z = mid(a, b), mid(b, c), mid(c, a); g += [(a, x, z), (b, y, x), (c, z, y), (x, y, z)]
        f = g
    v = np.array(v); return v * (1 + .55 * (noise3(v + rng.uniform(0, 40), 1.7, 2) - .5))[:, None], np.array(f)
def tree(K, add, p, sz, bone, seed=0, lean=(0, 0), cols=MOSS, bark=('#2a1a16', '#6b4630', '#a87c50'), lumps=5, sub=1, mirror=False):
    """A tiny old tree, sz tall, bent by the wind: a trunk with roots and a few round clouds of leaves. add: v, f, paint, bone, mirror."""
    rng = np.random.default_rng(seed + 77); p = V(*p); L = V(lean[0], 0, lean[1]); q = [p - V(0, .06, 0) * sz, p + V(0, .16, 0) * sz + L * sz * .05, p + V(.05 * rng.normal(), .36, .05 * rng.normal()) * sz + L * sz * .22, p + V(.05 * rng.normal(), .62, .05 * rng.normal()) * sz + L * sz * .52]
    if 'bark' not in K.pals: K.pal('bark', list(bark), rough=.9)
    K.hard2(q, [.085 * sz, .050 * sz, .038 * sz, .016 * sz], 'bark', bone, mirror, n=8, seg=6)
    for i in range(3): a = i * 2.1 + rng.uniform(0, 1); d = V(np.sin(a), 0, np.cos(a)); K.hard2([p + V(0, .11, 0) * sz, p + d * .085 * sz + V(0, .035, 0) * sz, p + d * .17 * sz - V(0, .05, 0) * sz], [.034 * sz, .026 * sz, .010 * sz], 'bark', bone, mirror, n=4, seg=4)
    for i in range(lumps):
        a = i * 2.4 + rng.uniform(0, .8); o = V(np.sin(a), 0, np.cos(a)) * (.21 if i else 0.) * sz; c = p + L * sz * (.50 + .12 * i / lumps) + o + V(0, (.80 if i == 0 else .60 + .10 * (i % 3)), 0) * sz; r = sz * (.235 if i == 0 else rng.uniform(.15, .20)); v, f = blob(rng, sub); off = rng.uniform(0, 30)
        if i % 2: K.hard2([q[2], (q[2] + c) / 2 - V(0, .02, 0) * sz, c], [.022 * sz, .016 * sz, .008 * sz], 'bark', bone, mirror, n=4, seg=4)
        def fn(P, N, c=c, r=r, off=off, **_): A = P if not mirror else np.c_[np.abs(P[:, 0]), P[:, 1:]]; g = noise3(A + off, 1.9 / r, 2) - .5; w = noise3(A + off, .8 / r, 2) - .5; t = .40 + .30 * N[:, 1] + .20 * (A[:, 1] - c[1]) / r + 1.05 * g + .35 * w; return ramp(cols, np.clip(t, 0, 1)), .10 * r * g, np.full(len(P), .92), np.zeros((len(P), 3))
        add(v * r * V(1.18, .78, 1.18) + c, f, fn, bone, mirror)
def tuft(K, p, sz, bone, seed=0, n=5, cols=('#35561a', '#7da32a', '#d9ea6a'), wind=(0, 0), mirror=False):
    """A tuft of grass, blades bent by the wind."""
    rng = np.random.default_rng(seed + 31); p = V(*p)
    if 'grass' not in K.pals: K.pal('grass', list(cols), rough=.85)
    for i in range(n): a = i / n * 6.283 + rng.uniform(0, .8); d = V(np.sin(a), 0, np.cos(a)); L = sz * rng.uniform(.65, 1.1); w = V(wind[0], 0, wind[1]); K.hard2([p + d * .10 * sz - V(0, .06, 0) * sz, p + d * .20 * sz + V(0, .52, 0) * L + w * L * .14, p + d * .42 * sz + V(0, .86, 0) * L + w * L * .46], [.060 * sz, .050 * sz, .004 * sz], 'grass', bone, mirror, flat=.35, n=4, seg=4)
def top_of(K, x, z, bones=None):
    """The highest point of all hard parts so far over (x, z): point, bone. For things that stand on hovering stones."""
    best = (-9., None)
    for part in K.parts:
        (v, f, _), kind, bone, mir = part[0], part[1], part[2], part[3]
        if bones and not any(bone.startswith(b) for b in bones): continue
        for sx in ((1, -1) if mir else (1,)):
            a, b, c = v[f[:, 0]] * (sx, 1, 1), v[f[:, 1]] * (sx, 1, 1), v[f[:, 2]] * (sx, 1, 1); D = (b[:, 0] - a[:, 0]) * (c[:, 2] - a[:, 2]) - (b[:, 2] - a[:, 2]) * (c[:, 0] - a[:, 0]); D = np.where(np.abs(D) < 1e-12, 1e9, D); s = ((x - a[:, 0]) * (c[:, 2] - a[:, 2]) - (z - a[:, 2]) * (c[:, 0] - a[:, 0])) / D; t = ((b[:, 0] - a[:, 0]) * (z - a[:, 2]) - (b[:, 2] - a[:, 2]) * (x - a[:, 0])) / D; k = (s >= 0) & (t >= 0) & (s + t <= 1)
            if k.any(): y = (a[:, 1] + s * (b[:, 1] - a[:, 1]) + t * (c[:, 1] - a[:, 1]))[k].max(); best = max(best, (y, bone + ('' if not mir else '')), key=lambda q: q[0])
    return V(x, best[0], z), best[1]
def bone_at(K, P):
    """The bone the skin hangs on at each point (right-hand names), from the body itself: for hair, moss and scales laid over a frozen body."""
    from forge import skin
    bn = [q[0] for q in K.b.bones]; bi = {q: i for i, q in enumerate(bn)}; pair = lambda q, c: bi[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in bi else bi[q]; side = np.array([[pair(q, 'L'), pair(q, 'R')] for q in bn]); return np.array(bn)[skin(K.base, np.ascontiguousarray(P, np.float64), len(bn), side).argmax(1)]
