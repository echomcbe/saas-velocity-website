"""Cut stone, clear salt and poses for the earth creatures 06 to 12, L1, L2. Import only: made from earthkit's rules (hard edges, worn rims, light from below).

    from earth_a_kit import *
    K = Rock('earth_09')                      # a Beast that also knows stone (kind 7) and clear glass
    p, n = K.seeds(lo, hi, gap, keep)         # places on the frozen skin, evenly spread
    K.mosaic(p, n, paint, bone, ...)          # one cut plate per place, like a dry stone wall: flat tops, bevels, open joints
    K.slab(...), K.chunk(...), K.shard(...)   # single stones
    K.glass(v, f, paint, bone)                # see-through part: paint(P, N, x) -> colour, relief, opacity, glow
    K.reach('f', (x, y, z)) ; K.fk()          # puts a foot on a place in the pose
"""
import os, sys, json, struct
import numpy as np
import kit, hero, forge, earthkit as ek
from plans import *
from eyes import alive
from scipy.optimize import least_squares
DR = bool(os.environ.get('DRAFT')); X = hexc
def h01(i, k=0): return (np.sin(np.asarray(i, float) * 127.1 + k * 311.7) * 43758.5453) % 1.
def absx(P): return np.c_[np.abs(P[:, 0]), P[:, 1:]]
def stone(cols, freq=5., grain=.45, tone=.5, edge=.55, rim=None, strata=None, moss=None, under=None, glow=None, top=None, rough=.86, seed=0, mirror=True, crack=None, spread=.34):
    """A painter for cut stone. cols dark to light. rim: colour of worn edges. strata: (direction, wavelength, colours, strength[, waviness]). moss: (colours, amount). under: (colour, strength[, axis]) light on faces that look down or along -axis.
    glow: (colour, f(P, N, x)) extra light. top: (colour, sharpness) snow, sand or salt on faces that look up. crack: (cell, colour, glow)."""
    rim = rim or cols[-1]
    def fn(P, N, x):
        A = absx(P) if mirror else P; i = np.floor(x / 2 + 1e-4); x = np.clip(x - 2 * i, 0, 1); w = noise3(A + seed, freq, 3) - .5; g = noise3(A + seed, freq * 9, 3) - .5; f = noise3(A + seed, 120., 2) - .5
        v = tone + spread * (h01(i, seed) - .5) + .55 * w + grain * g + .14 * N[:, 1]; c = ramp(cols, np.clip(v, 0, 1)); h = .0035 * g + .0016 * f; e = np.zeros((len(P), 3)); r = np.full(len(P), rough)
        if strata: d, wl, sc, k, *wb = strata; y = A @ unit(V(*d)) / wl + (wb[0] if wb else .5) * (noise3(A + seed, 2.2, 2) - .5) * 2; q = np.floor(y); u = y - q; m = len(sc); sc_ = np.array([X(z) for z in sc]); a = sc_[(h01(q, 3) * 997).astype(int) % m]; b = sc_[(h01(q + 1, 3) * 997).astype(int) % m]; s = mix(a, b, smooth(.86, 1., u)); c = mix(c, s * (1 + .7 * grain * g)[:, None], np.full(len(P), k)); h = h + .003 * (h01(q, 5) - .5) - .0028 * np.exp(-((u - .93) / .05) ** 2) * k
        if crack: l, _, _ = cracks(A + seed, crack[0], 3 + seed, .5, .05); c = mix(c, X(crack[1]), l); h = h - .003 * l; e = np.maximum(e, X(crack[1]) * (l * crack[2])[:, None])
        ed = smooth(.30, .02, x + .35 * g); c = mix(c, X(rim), ed * edge)
        if top: m = smooth(.5 - .2 * top[1], .5 + .2 * top[1], N[:, 1] + .5 * w + .35 * g); c = mix(c, X(top[0]) * (1 + .3 * g)[:, None], m); h = h + .002 * m
        if moss: m, cm, hm = ek.moss(A + seed, N, moss[1]); c = mix(c, ramp(moss[0], np.clip(.5 + 1.2 * (noise3(A + seed, 60., 2) - .5) + .6 * w, 0, 1)), m); h = h + m * hm * .6; r = r + .08 * m
        if under: a = unit(V(*(under[2] if len(under) > 2 else (0, 1, 0)))); s = smooth(.15, .95, -(N @ a) + .4 * w) * under[1]; c = mix(c, X(under[0]), np.clip(s, 0, 1) * .8); e = e + X(under[0]) * (s * .55)[:, None]
        if glow: s = glow[1](A, N, x); c = mix(c, X(glow[0]), np.clip(s, 0, 1) * .8); e = e + X(glow[0]) * s[:, None]
        return c, h, r, e
    return fn
import kit as kit__
_simp = kit__.fs.simplify      # small bodies can have fewer faces than the goal of the draft
class _FS:
    @staticmethod
    def simplify(v, f, *a, **q): return (v, f) if q.get('target_count', 0) >= len(f) - 2 else _simp(v, f, *a, **q)
kit__.fs = _FS
def _locks(_c=[]):
    """fairykit.pelt, but every lock is narrow at the root too, so no cut ends show where fur lies towards the eye."""
    if not _c:
        import fairykit, inspect; q = inspect.getsource(fairykit.pelt); a = '[.75, 1., .62, 0.]'; assert a in q; ns = dict(vars(fairykit)); b_ = '    F = np.array([z for k'; assert b_ in q; q = q.replace(b_, '    Z = vv[:, 1:].reshape(-1, 3); fl = field(K.base, Z); Z = Z - grads(K.base, Z) * np.minimum(fl - .0065, 0)[:, None]; vv[:, 1:] = Z.reshape(vv[:, 1:].shape)      # no corner of a lock may dip into the skin: that is what looks cut off\n' + b_, 1); exec(q.replace(a, '[.10, 1., .58, 0.]'), ns); _c.append(ns['pelt'])
    return _c[0]
class Rock(Beast):
    def __init__(s, name): super().__init__(name); s.STONE, s.GL = [], []; s.nid = 0
    _jw = .022
    @property
    def joint(s): return s._jw
    @joint.setter
    def joint(s, w):
        # A giant: the skin passes softly from bone to bone, and slopes are read from the exact distance (the fast one works in cells, gives single wrong directions there, and belly colour lands on the hip).
        s._jw = w; forge.field = lambda A, P, cell=.045: forge._field_all(A, np.ascontiguousarray(P, np.float64))
    # ------------------------------------------------------------ painting
    def _hard(s, k, P, sv, N, ed):
        if k != 7: return super()._hard(k, P, sv, N, ed)
        n = len(P); c, h, r, e = np.zeros((n, 3)), np.zeros(n), np.full(n, .7), np.zeros((n, 3)); i = np.round(sv).astype(int); x = s.sidev
        for j in np.unique(i): z = i == j; c[z], h[z], r[z], e[z] = s.STONE[j](P[z], N[z], x[z])
        return c, h, r, e
    def _pid(s, fn): s.STONE.append(fn) if not any(q is fn for q in s.STONE) else None; return next(i for i, q in enumerate(s.STONE) if q is fn)
    def put(s, v, f, x, paint, bone, mirror=False, ang=16., hard=True):
        """A finished mesh as stone. x: 0 at an edge, 1 in the middle of a face."""
        v = np.asarray(v, float); f = np.asarray(f); x = np.clip(np.broadcast_to(np.asarray(x, float), (len(v),)), 0, 1); s.nid += 1
        if hard: k = np.arange(len(f) * 3); v0 = v; v, f2 = harden(v, f, ang); m = np.zeros(len(v)); m[f2.reshape(-1)] = x[f.reshape(-1)]; x, f = m, f2
        s.parts.append(((v, f, np.c_[np.full(len(v), float(s._pid(paint))), x * .999 + 2 * s.nid]), 7, bone, mirror))
    # ------------------------------------------------------------ stones
    def poly_slab(s, q, y0, y1, paint, bone, mirror=False, frame=None, o=(0, 0, 0), bevel=.10, taper=.0, tilt=(0, 0), mid=0., jag=.0, seed=0):
        """A flat stone with the outline q (points x, z) from y0 to y1, in a frame (columns: across, up, out)."""
        q = np.asarray(q, float); c = q.mean(0); k = len(q); sz = np.linalg.norm(q - c, axis=1).mean(); bv = min(bevel * sz, (y1 - y0) * .45); yt = lambda p: y1 + (p - c) @ V(*tilt); rg = np.random.default_rng(seed); q0 = c + (q - c) * (1 - taper); q1 = c + (q - c) * max(.3, 1 - bv / sz * 1.2)
        L = [np.c_[q0[:, 0], np.full(k, y0) - rg.uniform(0, jag, k), q0[:, 1]], np.c_[q[:, 0], yt(q) - bv, q[:, 1]], np.c_[q1[:, 0], yt(q1), q1[:, 1]], [[c[0], yt(c) + mid, c[1]]], [[c[0], y0 - jag * 1.2, c[1]]]]; v = np.vstack(L); f = []
        for l in (0, 1): f += [t for j in range(k) for t in ([l * k + j, l * k + (j + 1) % k, (l + 1) * k + j], [l * k + (j + 1) % k, (l + 1) * k + (j + 1) % k, (l + 1) * k + j])]
        f += [[3 * k, 2 * k + j, 2 * k + (j + 1) % k] for j in range(k)] + [[3 * k + 1, (j + 1) % k, j] for j in range(k)]; f = np.array(f); x = np.r_[np.full(k, .5), np.zeros(k), np.full(k, .12), 1., 1.]
        w = v if frame is None else v @ np.asarray(frame).T; f = ek.outer(w, f, w[:2 * k].mean(0)); s.put(w + V(*o), f, x, paint, bone, mirror)
    def chunk(s, c, r, paint, bone, seed=0, sq=(1, 1, 1), n=12, R=None, mirror=False, bevel=.13):
        """A boulder cut by flat planes."""
        rg = np.random.default_rng(seed * 13 + 5); v, f, D, d = ek.polyhedron(rg, n, bevel); q = np.sort(v @ D.T / d, 1)[:, -2]; R = rot(*rg.uniform(-180, 180, 3)) if R is None else R; s.put((v * np.array(sq) * r) @ np.asarray(R).T + V(*c), f, smooth(1.0, .9, q) * 0 + .25, paint, bone, mirror)
    def shard(s, p, d, L_, r, paint, bone, mirror=False, sides=6, point=.36, seed=0, flat=1., base=.75, up=(0, 0, 1)):
        """A crystal: flat sides, a slanted cut tip."""
        rg = np.random.default_rng(seed + 3); d = unit(V(*d)); R = align(d, up); a = (np.arange(sides) + rg.uniform(0, 1)) / sides * 6.283; j = rg.uniform(.84, 1.14, sides); off = R[:, 0] * rg.uniform(-.35, .35) * r + R[:, 2] * rg.uniform(-.35, .35) * r; ring = lambda t, k: V(*p) + d * t * L_ + (np.outer(np.cos(a), R[:, 0]) + np.outer(np.sin(a), R[:, 2]) * flat) * (r * k * j)[:, None]; t2 = 1 - point * rg.uniform(.75, 1.2, sides)
        v = np.vstack([ring(-.05, base), V(*p) + d * (t2 * L_)[:, None] + (np.outer(np.cos(a), R[:, 0]) + np.outer(np.sin(a), R[:, 2]) * flat) * (r * j)[:, None], [V(*p) + d * L_ + off], [V(*p) - d * L_ * .05]]); k = sides; f = [t for q in range(k) for t in ([q, (q + 1) % k, k + q], [(q + 1) % k, k + (q + 1) % k, k + q], [k + q, k + (q + 1) % k, 2 * k], [2 * k + 1, (q + 1) % k, q])]; f = ek.outer(v, np.array(f), V(*p) + d * L_ * .4); x = np.r_[np.full(k, .3), np.full(k, .10), 0., .5]; s.put(v, f, x, paint, bone, mirror)
    def seeds(s, lo, hi, gap, keep=None, seed=1, n0=26000, proj=None, half=True):
        """Evenly spread places on the frozen skin (x > 0 when half). gap: number or f(P)."""
        g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n0, 3)); P = P[np.abs(field(s.base, P)) < .05]
        for _ in range(8): P = P - grads(s.base, P) * field(s.base, P)[:, None] * .9
        P = P[(np.abs(field(s.base, P)) < .003) & ((P[:, 0] > 0) if half else True)]; N = grads(s.base, P)
        if keep is not None: ok = keep(P, N); P, N = P[ok], N[ok]
        r = gap(P) if callable(gap) else np.full(len(P), gap); T = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
        if half: dead |= P[:, 0] < r * .45
        for k in range(len(P)):
            if dead[k]: continue
            kp.append(k); dead[T.query_ball_point(P[k], r[k])] = True
        P, N, r = P[kp], N[kp], r[kp]
        for _ in range(3):      # even them out
            Q = np.vstack([P, P * V(-1, 1, 1)]) if half else P; T = cKDTree(Q); d, j = T.query(P, k=7); P = P + ((P[:, None] - Q[j[:, 1:]]) * np.clip(1.25 * r[:, None] / (d[:, 1:] + 1e-6) - 1, 0, .4)[..., None]).mean(1) * .8
            for _ in range(3): P = P - grads(s.base, P) * field(s.base, P)[:, None] * .9
            N = grads(s.base, P)
        return P, N, r
    def skinpoint(s, q, far=.10):
        for _ in range(5): q = q - grads(s.base, q) * np.clip(field(s.base, q), -far, far)[:, None] * .9
        return q
    def mosaic(s, P, N, r, paint, bone, thick=.03, gap=.010, bevel=.16, tilt=.10, sink=.012, mirror=True, proj=None, seed=0, flow=None, lift=0., most=1.15, dome=.0, half=True):
        """One cut stone for every place, each bordering its neighbours with an open joint. thick, lift: number or f(P, N). bone: name or f(point). paint: painter or f(point) -> painter. Returns a list of (middle, normal, outline)."""
        rg = np.random.default_rng(seed + 21); val = lambda z, i: float(z(P[i:i + 1], N[i:i + 1])[0]) if callable(z) else z; Q = np.vstack([P, P * V(-1, 1, 1)]) if half else P; Q = Q if half is False else Q[np.r_[np.ones(len(P), bool), P[:, 0] > 1e-3]]; T = cKDTree(Q); out = []; r = np.broadcast_to(r, (len(P),))
        for i in range(len(P)):
            p, n = P[i], unit(N[i]); u = unit(np.cross(n, V(0, 1, 0) if abs(n[1]) < .9 else V(0, 0, 1))); w = np.cross(u, n); R = r[i] * most; a = np.arange(10) / 10 * 6.283 + rg.uniform(0, 1); pg = np.c_[np.cos(a), np.sin(a)] * R
            for j in T.query_ball_point(p, r[i] * 3.0):
                d = Q[j] - p; l = np.linalg.norm(d)
                if l < 1e-5: continue
                t = np.array([d @ u, d @ w]); tl = np.linalg.norm(t)
                if tl < 1e-6: continue
                m = t / tl; k = tl * .5 - val(gap, i) * .5; sd = pg @ m - k; q = []      # cut by the middle plane
                for a0 in range(len(pg)):
                    b0 = (a0 + 1) % len(pg)
                    if sd[a0] <= 0: q.append(pg[a0])
                    if (sd[a0] < 0) != (sd[b0] < 0): q.append(pg[a0] + (pg[b0] - pg[a0]) * (sd[a0] / (sd[a0] - sd[b0])))
                pg = np.array(q)
                if len(pg) < 3: break
            if len(pg) < 3: continue
            keep = np.linalg.norm(pg - np.roll(pg, 1, 0), axis=1) > r[i] * .10; pg = pg[keep] if keep.sum() >= 3 else pg; k = len(pg); c0 = pg.mean(0); B0 = p + pg[:, :1] * u + pg[:, 1:] * w; B0 = (proj or s.skinpoint)(B0) if proj is not False else B0; c = B0.mean(0); th, lf = val(thick, i), val(lift, i); tv = (u * rg.uniform(-1, 1) + w * rg.uniform(-1, 1)) * tilt
            if flow is not None: fl = flow(p[None], n[None])[0]; tv = tv - fl * tilt * 1.6
            hh = th * rg.uniform(.75, 1.25) + (B0 - c) @ tv + np.clip((B0 - c) @ n * -.35, -.5 * th, .5 * th); hh = np.maximum(hh, th * .3); bv = min(bevel * np.linalg.norm(B0 - c, axis=1).mean(), th * .5); lo_ = B0 - n * sink + n * lf; md = B0 + n * (hh + lf - bv)[:, None]; tp = c + (md - c) + n * bv - unit3((B0 - c) - np.outer((B0 - c) @ n, n)) * bv * 1.25; ce = tp.mean(0) + n * dome * th
            v = np.vstack([lo_, md, tp, [ce]]); f = [t for l in (0, 1) for j in range(k) for t in ([l * k + j, l * k + (j + 1) % k, (l + 1) * k + j], [l * k + (j + 1) % k, (l + 1) * k + (j + 1) % k, (l + 1) * k + j])] + [[3 * k, 2 * k + j, 2 * k + (j + 1) % k] for j in range(k)]
            if lf > 0: v = np.vstack([v, [lo_.mean(0) - n * th * .3]]); f += [[3 * k + 1, (j + 1) % k, j] for j in range(k)]
            f = ek.outer(v, np.array(f), c + n * (lf + th * .2)); x = np.r_[np.full(k, .6), np.zeros(k), np.full(k, .15), 1., .6][:len(v)]; bn = bone(p) if callable(bone) else bone; pt = paint(p) if getattr(paint, 'pick', 0) else paint; s.put(v, f, x, pt, bn, mirror and (p[0] > 1e-3 or half)); out.append((c + n * (lf + th), n, B0))
        return out
    def onsurf(s, S, gap, seed=1, n=140, out=None, box=((0, 1), (-1, 1))):
        """Places on a free surface S(u, v) -> points (arrays in, n x 3 out), evenly spread. gap: number or f(u, v). out: a point the faces look away from. Returns places, normals, gaps, (u, v)."""
        g = np.random.default_rng(seed); u, v = g.uniform(*box[0], n * 60), g.uniform(*box[1], n * 60); P = S(u, v); r = gap(u, v) if callable(gap) else np.full(len(u), float(gap)); T = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
        for k in range(len(P)):
            if dead[k]: continue
            kp.append(k); dead[T.query_ball_point(P[k], r[k])] = True
        u, v, r = u[kp], v[kp], r[kp]; e = 2e-3; N = unit3(np.cross(S(u + e, v) - S(u - e, v), S(u, v + e) - S(u, v - e))); P = S(u, v)
        if out is not None: N = N * np.where(((P - V(*out)) * N).sum(1) < 0, -1., 1.)[:, None]
        return P, N, r, (u, v)
    def ringstone(s, c, axis, r0, r1, w, paint, bone, n=8, gap=.10, mirror=True, jit=.08, seed=0, a0=0., a1=360., bevel=.22, up=(0, 0, 1)):
        """A ring of fitted stones around `axis`: inner radius r0, outer r1, width w."""
        rg = np.random.default_rng(seed + 9); R = align(axis, up); st_ = np.radians(a1 - a0) / n
        for i in range(n):
            a = np.radians(a0) + st_ * (i + .5 * gap); b = a + st_ * (1 - gap); q = rg.uniform(1 - jit, 1 + jit); W = w * .5 * rg.uniform(1 - jit, 1 + jit); bv = bevel * min(w, r1 - r0); rr = r1 * q; da = bv / r1; pt = lambda an, r, y: V(*c) + R[:, 0] * np.cos(an) * r + R[:, 2] * np.sin(an) * r + R[:, 1] * y; m = (a + b) / 2
            lo = [pt(a, r0, -W), pt(m, r0, -W), pt(b, r0, -W), pt(b, r0, W), pt(m, r0, W), pt(a, r0, W)]; md = [pt(a, rr - bv, -W), pt(m, rr - bv, -W), pt(b, rr - bv, -W), pt(b, rr - bv, W), pt(m, rr - bv, W), pt(a, rr - bv, W)]; hi = [pt(a + da, rr, -W + bv), pt(m, rr, -W + bv), pt(b - da, rr, -W + bv), pt(b - da, rr, W - bv), pt(m, rr, W - bv), pt(a + da, rr, W - bv)]; v = np.array(lo + md + hi + [pt(m, rr, 0)]); k = 6
            f = [t for l in (0, 1) for j in range(k) for t in ([l * k + j, l * k + (j + 1) % k, (l + 1) * k + j], [l * k + (j + 1) % k, (l + 1) * k + (j + 1) % k, (l + 1) * k + j])] + [[18, 12 + j, 12 + (j + 1) % 6] for j in range(6)] + [[0, j, j + 1] for j in range(1, 5)]; s.put(v, ek.outer(v, np.array(f), pt(m, (r0 + r1) / 2, 0)), np.r_[np.full(6, .5), np.zeros(6), np.full(6, .12), 1.], paint, bone, mirror)
    def crag(s, o, prof, k, seed, paint, bone, sq=(1, 1), lean=(0, 0), tw=.0, up=(0, 1, 0)):
        """A tower of rock with flat sides: prof = [(height, radius)], k corners that wander from level to level. Returns the triangles (n, 3, 3)."""
        rg = np.random.default_rng(seed); j = rg.uniform(.80, 1.20, k); an = (np.arange(k) + rg.uniform(-.25, .25, k)) / k * 6.283; rows = []; R = align(up); ht = prof[-1][0] - prof[0][0]
        for i, (y, r_) in enumerate(prof): j = np.clip(j + rg.uniform(-.12, .12, k), .72, 1.28); rows.append(np.c_[np.cos(an + tw * i) * r_ * j * sq[0] + lean[0] * y, np.full(k, y) + rg.uniform(-.5, .5, k) * ht * (.03 if 0 < i < len(prof) - 1 else .006), np.sin(an + tw * i) * r_ * j * sq[1] + lean[1] * y] @ R.T + V(*o))
        n = len(rows); v = [np.vstack(rows)]; f = []; m = n * k; x = [np.full(m, .08)]
        for l in range(n - 1):
            for q in range(k): q4 = [l * k + q, l * k + (q + 1) % k, (l + 1) * k + (q + 1) % k, (l + 1) * k + q]; mid = v[0][q4].mean(0); ctr = (rows[l].mean(0) + rows[l + 1].mean(0)) * .5; v.append((mid + unit(mid - ctr + 1e-9) * rg.uniform(-.02, .035) * ht * .6)[None]); x.append([.95]); f += [[q4[z], q4[(z + 1) % 4], m] for z in range(4)]; m += 1
        for l in (0, n - 1): v.append(rows[l].mean(0)[None]); x.append([.6]); f += [[l * k + q, l * k + (q + 1) % k, m] for q in range(k)]; m += 1
        v = np.vstack(v); f = np.array(f); C = catmull([r_.mean(0) for r_ in rows], 60); mc = v[f].mean(1); near = C[cKDTree(C).query(mc)[1]]; nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); q = (nn * (mc - near)).sum(1) < 0; f[q] = f[q][:, ::-1]; s.put(v, f, np.concatenate(x), paint, bone); return v[f]
    def fir(s, p, s_, bone, seed, paint, mirror=False):
        """A small fir: three cones of six sides, 36 triangles."""
        rg = np.random.default_rng(seed); p = V(*p); k = 6; v, f, u = [], [], []; m = 0
        for t0, t1, r_ in ((.10, .52, .30), (.36, .78, .23), (.62, 1.0, .15)):
            a_ = np.arange(k) / k * 6.283 + rg.uniform(0, 1); v += [p + V(np.cos(q) * r_ * s_, t0 * s_, np.sin(q) * r_ * s_) for q in a_] + [p + V(0, t1 * s_, 0), p + V(0, (t0 + .06) * s_, 0)]
            for q in range(k): f += [[m + q, m + (q + 1) % k, m + k], [m + (q + 1) % k, m + q, m + k + 1]]; u += [True, False]
            m += k + 2
        v = np.array(v); f = np.array(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); bad = (nn[:, 1] < 0) == np.array(u); f[bad] = f[bad][:, ::-1]; s.put(v, f, .6, paint, bone, mirror)
    def wood(s, TRI, n, bone, size, gap, seed, paint, ok=None):
        """Firs on the flat places of triangles (n, 3, 3). ok: f(P, N) -> mask. bone: name or f(p)."""
        rg = np.random.default_rng(seed); N = np.cross(TRI[:, 1] - TRI[:, 0], TRI[:, 2] - TRI[:, 0]); A = np.linalg.norm(N, axis=1); N = N / (A[:, None] + 1e-12); P = TRI.mean(1); m = N[:, 1] > .45
        if ok is not None: m &= ok(P, N)
        i = np.nonzero(m)[0]; pts = []
        if not len(i): return 0
        for j in rg.choice(i, n * 4, p=A[i] / A[i].sum()):
            q = rg.dirichlet([1, 1, 1]) @ TRI[j]
            if len(pts) < n and all(np.linalg.norm(q - z) > gap for z in pts): pts.append(q); s.fir(q - V(0, size * .08, 0), size * rg.uniform(.7, 1.25), bone(q) if callable(bone) else bone, seed * 100 + len(pts), paint)
        return len(pts)
    def grass(s, P, N, bone, size, paint, seed=0, n=5, lean=(0, 0, 0), spare=False):
        """Clumps of flat matt blades at points P (all on one bone): n blades of 2 faces, both sides."""
        rg = np.random.default_rng(seed); v, f, x = [], [], []; m = 0
        for p, nn in zip(P, N):
            for _ in range(n):
                a = rg.uniform(0, 6.283); d = V(np.cos(a), 0, np.sin(a)); L = size * rg.uniform(.55, 1.3); r = p + d * size * rg.uniform(0, .35) - nn * size * .12; up = unit(unit(nn + V(0, .8, 0)) + d * rg.uniform(.15, .8) + V(*lean)); w = np.cross(up, d); w = unit(w) * L * .095
                if spare: tip = r + up * L * .95 + d * L * .22 - V(0, L * .08, 0); v += [r - w * 1.25, r + w * 1.25, tip, r - w * 1.25, r + w * 1.25, tip]; x += [.15, .15, .95] * 2; f += [[m, m + 1, m + 2], [m + 4, m + 3, m + 5]]; m += 6; continue      # one face to each side, with corners of its own
                v += [r - w, r + w, r + up * L * .55 + w * .75, r + up * L * .55 - w * .75, r + up * L * .95 + d * L * .22 - V(0, L * .08, 0)]; x += [.1, .1, .5, .5, .95]
                q = [[m, m + 1, m + 2], [m, m + 2, m + 3], [m + 3, m + 2, m + 4]]; f += q + [z[::-1] for z in q]; m += 5
        s.put(np.array(v), np.array(f), np.array(x), paint, bone, hard=False)
    def nearbone(s, P):
        """The bone (right side) that moves the skin at each place."""
        bn = [q[0] for q in s.b.bones]; bi = {q: i for i, q in enumerate(bn)}; pr = lambda q, c: bi[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in bi else bi[q]; W = forge.skin(s.base, P, len(bn), np.array([[pr(q, 'L'), pr(q, 'R')] for q in bn])); return np.array(bn)[W.argmax(1)]
    def pelt(s, lo, hi, keep, flow, length, gap, pal, **k):
        """fairykit.pelt with the bones found by itself. pal: one name or f(P, N)."""
        return _locks()(s, lo, hi, keep, flow, length, gap, lambda P, N: s.nearbone(P), pal if callable(pal) else (lambda P, N: np.full(len(P), pal)), **k)
    # ------------------------------------------------------------ clear parts
    def glass(s, v, f, x, paint, bone, mirror=False, hard=True, ang=14.):
        v = np.asarray(v, float); f = np.asarray(f); x = np.broadcast_to(np.asarray(x, float), (len(v),))
        if hard: v2, f2 = harden(v, f, ang); m = np.zeros(len(v2)); m[f2.reshape(-1)] = x[f.reshape(-1)]; v, x, f = v2, m, f2
        s.GL.append((v, f, x, paint, bone)); mirror and s.GL.append((v * V(-1, 1, 1), f[:, ::-1], x, paint, bone[:-1] + 'L' if bone[-1] == 'R' else bone))
    def _glass(s, bones):
        bn = [q[0] for q in bones]; VV, FF, W, AT, n = [], [], [], [], 0; ps = []
        for v, f, x, fn, bone in s.GL:
            i = next((i for i, q in enumerate(ps) if q is fn), None)
            if i is None: ps.append(fn); i = len(ps) - 1
            w = np.zeros((len(v), len(bn)), np.float32); w[:, bn.index(bone)] = 1; VV.append(v); FF.append(f + n); W.append(w); AT.append(np.c_[x, np.full(len(v), i)]); n += len(v)
        v, f, w, at_ = np.vstack(VV), np.concatenate(FF), np.vstack(W), np.vstack(AT); n = forge.normals(v, f); S = 1024; mi, f2, uv = forge.unwrap(v, f, n, S); v, n, w, at_ = v[mi], n[mi], w[mi], at_[mi]; O, MK = forge.raster(uv, np.asarray(f2).astype(np.int64), np.concatenate([v, n, at_], 1).astype(np.float32), S); m = MK.astype(bool); P, N = O[m][:, :3].astype(float), unit3(O[m][:, 3:6].astype(float) + 1e-9); x, k = O[m][:, 6].astype(float), np.round(O[m][:, 7]).astype(int); c, hh, al, e = np.zeros((len(P), 3)), np.zeros(len(P)), np.zeros(len(P)), np.zeros((len(P), 3))
        for i in np.unique(k): z = k == i; c[z], hh[z], al[z], e[z] = ps[i](P[z], N[z], x[z])
        def img(a, lin=False): q = np.zeros((S, S, a.shape[1])); q[m] = a; q = forge.bleed(q, MK); return ((q if lin else srgb(q)).clip(0, 1) * 255 + .5).astype(np.uint8)
        H_ = np.zeros((S, S)); H_[m] = hh; nm = Image.fromarray(((forge.bleed(forge.height_normal(H_, O[..., :3], O[..., 3:6], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8)); return dict(name='water', v=v, n=n, uv=np.asarray(uv), f=np.asarray(f2).reshape(-1, 3), w=w, color=Image.fromarray(np.dstack([img(c), img(al[:, None], True)]), 'RGBA'), emit=Image.fromarray(img(e)), normal=nm, rough=getattr(s, 'glass_rough', .30), double=False)
    def save(s, *a, **k):
        up = getattr(s, 'up', 0.)
        if up:      # everything stands `up` metres higher: room for stones that hover under the feet
            W1 = kit.write_glb; kit.write_glb = lambda path, bones, parts, **q: W1(path, [(n, p_, V(*x) + V(0, up if p_ else 0, 0)) for n, p_, x in bones], [dict(p_, v=p_['v'] + V(0, up, 0)) for p_ in parts], **q)
        if s.GL:
            W0 = kit.write_glb
            def write(path, bones, parts, **q):
                W0(path, bones, parts + [s._glass(bones)], **q); d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); [(m.update(alphaMode='BLEND'), m.pop('alphaCutoff', None)) for m in J['materials'] if m['name'] == 'water']; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); d = d[:8] + struct.pack('<I', 12 + 8 + len(j) + len(d) - 20 - n) + struct.pack('<I', len(j)) + b'JSON' + j + d[20 + n:]; open(path, 'wb').write(d)
            kit.write_glb = write
        skin0 = kit.skin; jw = s.joint      # jw: how wide the skin passes from bone to bone, in metres (giants need more; as in leaf_a_kit)
        def skin(A, P, nb, side):
            W = skin0(A, P, nb, side)
            if jw <= .022: return W
            hd = [i for i, b_ in enumerate(s.b.bones) if b_[0] in ('head', 'jaw')]; m = smooth(.30, .05, W[:, hd].sum(1))[:, None]; U = W.astype(float) ** (.022 / jw); U /= U.sum(1, keepdims=True); o = np.argsort(-U, axis=1)[:, 4:]; np.put_along_axis(U, o, 0., 1); U /= U.sum(1, keepdims=True); return (W * (1 - m) + U * m).astype(np.float32)
        kit.skin = skin
        try: super().save(*a, **k)
        finally: kit.skin = skin0
        from leaf_a_kit import calm; calm(sys.argv[1])
        J = json.load(open(sys.argv[1] + '.json'))
        if up: J['hc'][1] += up
        if s.joint > .022: J['points'] = False      # cut stones are not blades: the pack would hold every facet and starve the body
        json.dump(J, open(sys.argv[1] + '.json', 'w'))
    # ------------------------------------------------------------ pose
    def fk(s, pose=None):
        """Where every bone is in the pose: {name: (turn, place)}. A rest point p of bone n moves to turn @ (p - rest) + place."""
        pose = s.pose if pose is None else pose; G, J, at_ = {}, {}, {n: V(*p) for n, _, p in s.b.bones}
        for n, q, p in s.b.bones: a = pose.get(n, (0, 0, 0)); R = euler(*a); G[n] = R @ (G[q] if q else np.eye(3)); J[n] = at_[n] if not q else J[q] + G[q] @ (at_[n] - at_[q])
        s.G_, s.J_, s.A_ = G, J, at_; return G, J
    def posed(s, bone, p): G, J = s.fk(); return J[bone] + G[bone] @ (V(*p) - s.A_[bone])
    def reach(s, chain, tip, target, last=None, rest=.02, swing=(1., .35, .35), start=None):
        """Turns the bones of `chain` (names, body to foot) so that the rest point `tip` of the last one comes to `target`. last: turn of the last bone in the world (degrees pitch, yaw, roll), default flat."""
        m = chain[:-1]; x0 = np.array(start if start is not None else [s.pose.get(q, (0, 0, 0)) for q in m], float).reshape(-1); T = V(*target); W = np.tile(1 / np.array(swing), len(m)) * rest; Rl = rot(*(last or (0, 0, 0)))
        def setx(x):
            for i, q in enumerate(m): s.pose[q] = [float(z) for z in x[i * 3:i * 3 + 3]]
            s.pose.pop(chain[-1], None); G, J = s.fk(); par = next(q for n, q, p in s.b.bones if n == chain[-1]); s.pose[chain[-1]] = deuler(Rl @ G[par].T); s.fk(); return s.J_[chain[-1]] + s.G_[chain[-1]] @ (V(*tip) - s.A_[chain[-1]])
        r = least_squares(lambda x: np.r_[(setx(x) - T) * 10, (x - x0) * W], x0, max_nfev=60); e = np.linalg.norm(setx(r.x) - T)
        if e > .02: print(f'reach {chain[0]}: misses by {e:.3f} m')
        return e
def needles(P, N, x): i = np.floor(x / 2 + 1e-4); g = noise3(P, 60., 2) - .5; c = ramp(['#0f3a34', '#1f6a4a', '#4fa858', '#b8e070'], np.clip(.42 + .35 * N[:, 1] + .7 * g + .5 * (h01(i, 3) - .5), 0, 1)); return c, .002 * g, np.full(len(P), .85), 0 * c
def meadow(P, N, x): x = np.clip(x - 2 * np.floor(x / 2 + 1e-4), 0, 1); g = noise3(P, 9., 2) - .5; c = ramp(['#1a3d26', '#3f7434', '#8fae48', '#dcd878'], np.clip(x * .85 + .5 * g, 0, 1)); return c, 0 * x, np.full(len(P), .95), 0 * c
def euler(a, b, c): r = lambda i, t: rot(*[np.degrees(t) if k == i else 0 for k in range(3)]); return r(2, c) @ r(1, b) @ r(0, a)
def deuler(R): return [float(np.arctan2(R[2, 1], R[2, 2])), float(np.arcsin(np.clip(-R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]
def harden(v, f, ang=16.):
    """Same as earthkit's, all in one go."""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12; F = len(f); e = np.concatenate([np.c_[f[:, i], f[:, (i + 1) % 3]] for i in range(3)]); c0 = np.concatenate([np.arange(F) * 3 + i for i in range(3)]); c1 = np.concatenate([np.arange(F) * 3 + (i + 1) % 3 for i in range(3)]); fl = e[:, 0] > e[:, 1]; a, b = np.where(fl, e[:, 1], e[:, 0]), np.where(fl, e[:, 0], e[:, 1]); ca, cb = np.where(fl, c1, c0), np.where(fl, c0, c1)
    k = a.astype(np.int64) * len(v) + b; o = np.argsort(k, kind='stable'); k = k[o]; m = np.nonzero(k[1:] == k[:-1])[0]; i, j = o[m], o[m + 1]; sm = (n[i % F] * n[j % F]).sum(1) > np.cos(np.radians(ang)); i, j = i[sm], j[sm]; r = np.r_[ca[i], cb[i]]; c = np.r_[ca[j], cb[j]]
    N, lb = connected_components(coo_matrix((np.ones(len(r)), (r, c)), (F * 3, F * 3)), False); w = np.zeros((N, 3)); w[lb] = v[f.reshape(-1)]; return w, lb.reshape(-1, 3)
def irregular(n, r, seed=0, jit=.22, sq=(1, 1)):
    """An irregular outline with n corners (points x, z)."""
    g = np.random.default_rng(seed); a = (np.arange(n) + g.uniform(-.28, .28, n)) / n * 6.283; return np.c_[np.cos(a) * sq[0], np.sin(a) * sq[1]] * (r * g.uniform(1 - jit, 1 + jit, n))[:, None]
def eyes_with(iris=(.0, -.04, .72), pupil=(.2, .7), edge=.07, tint=None, **q):
    """All eyes of this creature: the drawn iris, then eyes.alive. tint(x, y, c, e) may repaint the iris first."""
    base = hero.eye_paint
    def f(x, y, shape, **k):
        k['spark'] = 0.; k['iris'] = iris; k['edge'] = edge; k['slit'], k['tall'] = pupil; r = base(x, y, shape, **k); c, e = r
        if tint: c, e = tint(x, y, c, e)
        return alive(c, e, x, y, iris=iris, pupil=pupil, edge=edge, **q)
    hero.eye_paint = f
