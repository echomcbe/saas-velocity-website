# Builds the blue boat plank by plank: six overlapping strakes a side, stem, ribs, thwarts, rudder, spars, rigging, lantern and cargo.
# Everything is drawn with one material. How dark each point sits in its corner is worked out here, once, with rays.
# python boat.py <raw.glb> <js/hull.js>, then node boat.mjs <raw.glb> <assets/boat/boat.glb>
import bpy, sys, json, struct, numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
OUT = sys.argv[1]; R = np.random.default_rng(7); lerp = lambda a, b, k: a + (b - a) * k
def nrm(v): v = np.asarray(v, float); return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
# ---------- colours (as they look in daylight) and what a surface is made of: paint 0..1, metal 0..1, kind
BLUE, CREAM, TAR, OIL, PALE, GREY, HEMP, TARRED, BRASS, IRON, CLOTH, CORK, WAX, TIN = (.125, .25, .345), (.74, .69, .56), (.10, .085, .08), (.45, .29, .17), (.62, .47, .31), (.42, .36, .30), (.58, .47, .31), (.17, .13, .10), (.62, .44, .17), (.17, .15, .14), (.74, .68, .56), (.55, .40, .26), (.78, .62, .33), (.48, .49, .50)
WOOD, PLANK, ROPE, WEAVE, MET, FLOAT, LABEL, PLAIN = [i / 8 for i in range(8)]
class Part:
    def __init__(s): s.P, s.N, s.U, s.C, s.M, s.I, s.n = [], [], [], [], [], [], 0
    def add(s, P, N, U, I, tint, paint=0., metal=0., kind=WOOD, wear=.5):
        P = np.asarray(P, float).reshape(-1, 3); k = len(P); s.P.append(P); s.N.append(nrm(np.asarray(N, float).reshape(-1, 3))); s.U.append(np.asarray(U, float).reshape(-1, 2)); t = np.asarray(tint, float); t = np.broadcast_to(t if t.ndim > 1 else t[None], (k, 3)); s.C.append(t.copy()); w = np.broadcast_to(np.asarray(wear, float), (k,)); p = np.broadcast_to(np.asarray(paint, float), (k,)); s.M.append(np.stack([p, np.full(k, metal), np.full(k, kind), w], 1)); s.I.append(np.asarray(I, int).reshape(-1, 3) + s.n); s.n += k
    def done(s): return [np.concatenate(q) for q in (s.P, s.N, s.U, s.C, s.M, s.I)]
def strip(nu, nv): # triangles for a grid of nu by nv points
    i, j = np.meshgrid(np.arange(nu - 1), np.arange(nv - 1), indexing='ij'); a = (i * nv + j).ravel(); b = a + nv; return np.stack([a, b, a + 1, a + 1, b, b + 1], 1).reshape(-1, 3)
def boxy(w, h, r=.006): # outline of a beam with its edges taken off
    w, h = w / 2, h / 2; r = min(r, w * .8, h * .8); pts = []
    for sx, sy, n0, n1 in ((1, 1, (0, 1), (1, 0)), (1, -1, (1, 0), (0, -1)), (-1, -1, (0, -1), (-1, 0)), (-1, 1, (-1, 0), (0, 1))):
        a = (sx * (w - r), sy * h) if n0[0] == 0 else (sx * w, sy * (h - r)); b = (sx * w, sy * (h - r)) if n1[0] != 0 else (sx * (w - r), sy * h); pts += [(a, n0), (b, n1)]
    return pts
def round_(r, n): return [((np.cos(a) * r, np.sin(a) * r), (np.cos(a), np.sin(a))) for a in -np.arange(n) / n * 2 * np.pi]
def sweep(part, path, prof, tint, up=(0, 1, 0), size=None, caps=True, off=None, **k): # pushes an outline along a line
    P = np.asarray(path, float); n = len(P); T_ = np.gradient(P, axis=0) if n > 2 else np.repeat((P[1] - P[0])[None], 2, 0); T_ = nrm(T_); U_ = np.asarray(up, float); U_ = np.broadcast_to(U_ if U_.ndim > 1 else U_[None], (n, 3)); S_ = nrm(np.cross(U_, T_)); U_ = np.cross(T_, S_); size = np.ones((n, 2)) if size is None else np.broadcast_to(np.asarray(size, float).reshape(len(size), -1), (n, 2)); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); xy = np.array([p[0] for p in prof] + [prof[0][0]]); nn = np.array([p[1] for p in prof] + [prof[0][1]]); g = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(xy, axis=0), axis=1))]); m = len(xy); o = R.random() * 7 if off is None else off
    V_ = P[:, None] + S_[:, None] * (xy[None, :, :1] * size[:, None, :1]) + U_[:, None] * (xy[None, :, 1:] * size[:, None, 1:]); N_ = S_[:, None] * nn[None, :, :1] + U_[:, None] * nn[None, :, 1:]; uv = np.stack(np.broadcast_arrays(L[:, None] + o, g[None] + o * .37), -1); I = strip(n, m); t = np.asarray(tint, float); t = np.repeat(t, m, 0) if t.ndim > 1 else t
    part.add(V_, N_, uv, I, t, **k)
    if caps:
        for e, d in ((0, -1), (n - 1, 1)):
            c = V_[e][:-1]; q = np.vstack([c, P[e][None]]); K = m - 1; tri = [(K, (i + 1) % K, i) if d > 0 else (K, i, (i + 1) % K) for i in range(K)]; tt = np.asarray(tint, float); tt = tt[e] if tt.ndim > 1 else tt; part.add(q, np.repeat(T_[e][None] * d, K + 1, 0), np.concatenate([xy[:-1] * size[e], [[0, 0]]]) + o, tri, tt, **{**k, 'kind': k.get('kind', WOOD)})
def lathe(part, prof, tint, M=None, n=20, **k): # turned things: tins, blocks, wheels of cheese. prof: (radius, height, hard edge?)
    prof = [p if len(p) > 2 else (*p, 0) for p in prof]; rows = []; q = np.array([(p[0], p[1]) for p in prof], float); d = np.diff(q, axis=0); dn = nrm(np.stack([d[:, 1], -d[:, 0]], 1)); L = np.concatenate([[0], np.cumsum(np.linalg.norm(d, axis=1))])
    for i, p in enumerate(prof):
        a = dn[max(0, i - 1)]; b = dn[min(len(dn) - 1, i)]
        if p[2]: rows += [(p, a, L[i]), (p, b, L[i])]
        else: rows.append((p, a + b, L[i]))
    A = np.arange(n + 1) / n * 2 * np.pi; r = np.array([w[0][0] for w in rows]); y = np.array([w[0][1] for w in rows]); nr = nrm(np.array([w[1] for w in rows])); V_ = np.stack([np.cos(A)[:, None] * r[None], np.broadcast_to(y[None], (n + 1, len(r))), np.sin(A)[:, None] * r[None]], -1); N_ = np.stack([np.cos(A)[:, None] * nr[None, :, 0], np.broadcast_to(nr[None, :, 1], (n + 1, len(r))), np.sin(A)[:, None] * nr[None, :, 0]], -1); uv = np.stack(np.broadcast_arrays(A[:, None] * max(r.max(), .01), np.array([w[2] for w in rows])[None]), -1)
    if 'uv' in k: uv = k.pop('uv')(V_, uv)
    if 'bend' in k: V_ = k.pop('bend')(V_)
    if M is not None: M = np.asarray(M, float); V_ = V_ @ M[:3, :3].T + M[:3, 3]; N_ = N_ @ M[:3, :3].T
    part.add(V_, N_, uv, strip(n + 1, len(rows))[:, ::-1], tint, **k)
def mat(p=(0, 0, 0), y=0., x=0., z=0., s=1.):
    cx, sx, cy, sy, cz, sz = np.cos(x), np.sin(x), np.cos(y), np.sin(y), np.cos(z), np.sin(z); m = np.eye(4); m[:3, :3] = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) * s; m[:3, 3] = p; return m
def curve(P, n): # a smooth line through points
    P = np.asarray(P, float); q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); t = np.linspace(0, len(P) - 1 - 1e-9, n); i = t.astype(int); f = (t - i)[:, None]; a, b, c, d = q[i], q[i + 1], q[i + 2], q[i + 3]; return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
def rope(part, P, r=.007, n=None, tint=HEMP, smooth=True, sides=6, **k): P = np.asarray(P, float); P = curve(P, n or max(4, len(P) * 5)) if smooth else P; sweep(part, P, round_(r, sides), tint, up=(.13, .97, .21), kind=ROPE, caps=False, **k)
def coil(part, c, r=.13, turns=5, tint=HEMP, th=.008, tilt=0., squash=1.): A = np.linspace(0, turns * 2 * np.pi, turns * 14); rr = r * (1 + .1 * np.sin(A * 1.7) + R.normal(0, .02, len(A))); q = np.stack([np.cos(A) * rr, .008 + th * 1.7 * (A / (2 * np.pi)) * .8 + np.sin(A * 2.3) * .004, np.sin(A) * rr * squash], -1); M = mat(c, R.random() * 6, tilt); rope(part, q @ M[:3, :3].T + M[:3, 3], th, len(q), tint, False)

# ---------- the lines of the hull. x is to the left, y up, z to the bow. The water at rest is y = 0.
XM = np.array([.040, .37, .655, .845, .945, .99, 1.01]); YM = np.array([-.33, -.262, -.13, .075, .30, .52, .72])                       # the middle section, one point per plank edge
ZB, YB = np.array([2.30, 2.72, 2.94, 3.09, 3.20, 3.28, 3.35]), np.array([-.31, -.13, .09, .32, .56, .80, 1.05])                      # where the planks meet the stem
ZS, YS = np.array([-2.35, -2.70, -2.89, -3.01, -3.10, -3.17, -3.23]), np.array([-.30, -.13, .07, .28, .50, .72, .94])               # and the sternpost
K = len(XM); PB, PS, QB, QS = np.linspace(1.75, 2.35, K), np.linspace(1.85, 2.6, K), np.linspace(1.05, .80, K), np.linspace(1., .74, K)
def hull(t, u): # t: -1 stern to 1 bow. u: 0 keel to 6 rail
    t, u = np.broadcast_arrays(np.asarray(t, float), np.asarray(u, float)); f = lambda A: np.interp(u, np.arange(K), A); a = np.abs(t); b = t > 0; e = np.where(b, a ** 2.5, a ** 2.7); ze = np.where(b, f(ZB), f(ZS)); y = lerp(f(YM), np.where(b, f(YB), f(YS)), e); x = .034 + (f(XM) - .034) * np.maximum(0, 1 - a ** np.where(b, f(PB), f(PS))) ** np.where(b, f(QB), f(QS)); return np.stack([x, y, ze * a], -1)
def out_(t, u): e = 1e-3; a = hull(np.clip(t + e, -1, 1), u) - hull(np.clip(t - e, -1, 1), u); b = hull(t, np.minimum(u + .02, 6)) - hull(t, np.maximum(u - .02, 0)); return nrm(np.cross(b, a))
def wide(z, y): # how wide the boat is inside at this height
    t = np.linspace(-1, 1, 161); u = np.linspace(0, 6, 61); H = hull(t[:, None], u[None]); best = 0
    for i in range(len(t) - 1):
        a, b = H[i], H[i + 1]; za, zb = np.interp(y, a[:, 1], a[:, 2]), np.interp(y, b[:, 1], b[:, 2])
        if (za - z) * (zb - z) <= 0: k = (z - za) / (zb - za + 1e-12); best = max(best, lerp(np.interp(y, a[:, 1], a[:, 0]), np.interp(y, b[:, 1], b[:, 0]), k))
    return best
flip = np.array([-1, 1, 1.])
boat = Part(); parts = {'boat': boat}
def piece(name): parts[name] = Part(); return parts[name]
NS = 46; ts = np.sin(np.linspace(-1, 1, NS) * np.pi / 2) * .55 + np.linspace(-1, 1, NS) * .45; TH = .017; LAP = .024; EARLY = np.minimum(1, (1 - np.abs(ts)) / .1)
for side in (1, -1):
    S_ = np.array([1, 1, 1.]) if side > 0 else flip
    for j in range(6):
        lo, hi = hull(ts, j), hull(ts, j + 1); nl, nh = out_(ts, j + .5), out_(ts, j + .5); d = nrm(lo - hi); g = np.linalg.norm(hi - lo, axis=1); lap = (LAP if j else 0) * EARLY[:, None]; push = TH * EARLY[:, None] if j else 0 * EARLY[:, None]; A = lo + d * lap + nl * (push + .001); B = hi + nh * .001; ch = .005 * EARLY[:, None]
        X = np.cumsum(np.concatenate([[0], np.linalg.norm(np.diff(lerp(lo, hi, .5), axis=0), axis=1)])) + j * 1.7 + (3.1 if side < 0 else 0); ga = g + lap[:, 0]; tone = 1 + R.normal(0, .035)
        col = lambda yy: np.repeat((np.array(CREAM if j == 5 else BLUE) * tone)[None], len(yy), 0)
        tk = np.clip((LAP + .007) / np.maximum(g, .03), 0, .45)[:, None]; rows = [A + (-d) * ch, lerp(A, B, .45), lerp(B, A, tk), B]; Rw = np.stack(rows, 1); Nw = np.repeat(nrm(np.cross(np.gradient(Rw[:, 1], axis=0), B - A))[:, None], 4, 1); Nw *= np.sign(np.sum(Nw[:, 0] * nl, -1))[:, None, None]; vv = np.stack([ch[:, 0], ga * .45, ga * (1 - tk[:, 0]), ga], 1); uv = np.stack([np.repeat(X[:, None], 4, 1), vv], -1); I = strip(NS, 4); I = I if side > 0 else I[:, ::-1]
        boat.add(Rw * S_, Nw * S_, uv, I[:, ::-1], np.concatenate([col(Rw[:, q, 1])[:, None] for q in range(4)], 1).reshape(-1, 3), paint=1., kind=PLANK, wear=.5)
        E0 = A - nl * TH; E1 = A - nl * ch; rows = [E0, E1, A + (-d) * ch]; Rw = np.stack(rows, 1); Nw = np.stack([d, d * .8 + nl * .2, nl], 1); uv = np.stack([np.repeat(X[:, None], 3, 1), np.repeat(np.array([[0, .001, .004]]), NS, 0)], -1); I = strip(NS, 3); I = I if side > 0 else I[:, ::-1]; boat.add(Rw * S_, Nw * S_, uv, I[:, ::-1], np.repeat(col(Rw[:, 1, 1]) * .8, 3, 0), paint=.75, kind=PLANK, wear=1.)
        Ai, Bi = lo + nl * (push - TH), hi + d * 0 - nh * TH; rows = [Ai, lerp(Ai, Bi, np.clip(.010 / np.maximum(g, .03), 0, .4)[:, None]), Bi, Bi + nh * TH * .9]; Rw = np.stack(rows, 1); Nw = np.stack([-nl, -nl, -nl, -d], 1); uv = np.stack([np.repeat(X[:, None] + 5.3, 4, 1), np.stack([0 * g, 0 * g + .01, g, g + .01], 1)], -1); I = strip(NS, 4); I = I if side > 0 else I[:, ::-1]; boat.add(Rw * S_, Nw * S_, uv, I, np.array(OIL) * (.86 + .1 * R.random()), paint=0, kind=PLANK, wear=.4)
    rail = hull(np.linspace(-1, 1, 60), 6); o = out_(np.linspace(-1, 1, 60), 5.7); o[:, 1] *= .3; o = nrm(o); sweep(boat, (rail + o * .022 + [0, -.012, 0]) * S_, boxy(.044, .056, .012), OIL, off=side + 2., wear=.9); sweep(boat, (rail - o * .032 + [0, -.006, 0])[4:-4] * S_, boxy(.03, .046, .008), np.array(OIL) * 1.05, wear=.8)
    tr = np.linspace(-.80, .82, 40); q = hull(tr, 0); u = np.array([np.interp(.40, hull(a, np.linspace(0, 6, 60))[:, 1], np.linspace(0, 6, 60)) for a in tr]); q = hull(tr, u) - out_(tr, u) * .032; sweep(boat, q * S_, boxy(.022, .055, .005), np.array(OIL) * .9, wear=.4)
# ribs, one behind the other, bent to the planks
for t in (-.86, -.70, -.54, -.38, -.22, -.07, .08, .23, .38, .53, .68, .84):
    u = np.array([.12, .6, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 5.86]); q = hull(np.full(len(u), t), u) - out_(np.full(len(u), t), u) * .036; w = np.interp(u, [0, 6], [1.15, .85])
    for S_ in (np.ones(3), flip): sweep(boat, q * S_, boxy(.036, .04, .006), np.array(PALE) * (.72 + .1 * R.random()), up=nrm(np.gradient(hull(np.linspace(t - .01, t + .01, 3), 3), axis=0)[1] * S_ * [0, 0, 1]), size=np.stack([w, w], 1), wear=.6)
    c = hull(t, .12); h = .075; W_ = wide(c[2], c[1] + .085) * .9; sweep(boat, [[-W_, c[1] + .10, c[2]], [-W_ * .4, c[1] + .055, c[2]], [0, c[1] + .05, c[2]], [W_ * .4, c[1] + .055, c[2]], [W_, c[1] + .10, c[2]]], boxy(.045, h, .008), np.array(PALE) * .7, wear=.4)
# keel, stem and sternpost, with heads
keel = np.array([[0, -.385, z] for z in np.linspace(-2.36, 2.3, 16)]); keel[:, 1] += .03 * (keel[:, 2] / 2.3) ** 2; sweep(boat, keel, boxy(.07, .13, .01), np.array(TAR) * 1.3, paint=.8, wear=1.)
def post(z, y, dz, head, hz): P = curve([[0, -.37, z[0] - dz * .32], [0, y[0] - .02, z[0] + dz * .02]] + [[0, b, a + dz * .028] for a, b in zip(z[1:], y[1:])] + [[0, y[-1] + head * .55, z[-1] + hz * .5], [0, y[-1] + head, z[-1] + hz]], 30); c = np.where((P[:, 1] < .02)[:, None], np.array(TAR) * 1.3, np.array(OIL) * 1.05); s = np.interp(P[:, 1], [-.3, y[-1], y[-1] + head * .7, y[-1] + head], [1, 1, .92, .6]); sweep(boat, P, boxy(.062, .125, .014), c, up=(0, 0, 1.) if dz > 0 else (0, 0, -1.), size=np.stack([np.ones(30), s], 1), wear=1.)
post(ZB, YB, 1, .30, .10); post(ZS, YS, -1, .15, -.03)
for z, y, s in ((3.05, 1.0, -1), (-2.95, .90, 1)): w = wide(z, y - .05) ; sweep(boat, [[0, y, z - s * .16], [0, y, z], [0, y, z + s * .2]], boxy(1, .035, .01), np.array(OIL) * .95, size=np.array([[.12, 1], [w * 1.7, 1], [wide(z + s * .2, y - .05) * 1.5, 1]]), wear=.7)
# thwarts on their knees, and floorboards
SEAT = .455; THW = [(-1.88, .30), (-.95, .23), (.10, .24), (1.0, .27)]
for z, w in THW:
    W_ = wide(z, SEAT - .02) - .03; x = np.linspace(-W_, W_, 11); q = np.stack([x, SEAT - .016 - .012 * (1 - (x / W_) ** 2) * 0, np.full(11, z)], 1); sweep(boat, q, boxy(w, .034, .009), np.array(OIL) * (1.02 + .12 * R.random()), up=(0, 1, 0), wear=.95)
    for s in (1, -1):
        for e in (-1, 1): zz = z + e * w * .36; wa, wb = wide(zz, SEAT + .01) - .018, wide(zz, SEAT + .21) - .022; P = curve([[s * (wa - .20), SEAT + .018, zz], [s * (wa - .10), SEAT + .028, zz], [s * (wa - .035), SEAT + .065, zz], [s * (lerp(wa, wb, .6) - .022), SEAT + .13, zz], [s * (wb - .012), SEAT + .21, zz]], 9); sweep(boat, P, boxy(.026, .05, .007), np.array(PALE) * .8, up=(0, 0, 1.), size=np.interp(np.arange(9), [0, 4, 8], [.4, 1.25, .5])[:, None] * [0, 1] + [1, 0], wear=.7)
for i, x in enumerate((-.42, -.21, 0, .21, .42)):
    e = 2.05 - abs(x) * 1.75; z = np.linspace(-e, e + .05, 15); q = np.stack([np.full(15, x), .012 + R.normal(0, .002, 15), z], 1); sweep(boat, q, boxy(.188, .02, .005), np.array(GREY) * (.9 + .2 * R.random()), wear=1.)
for z in (-1.5, -.5, .55, 1.5): sweep(boat, [[-.5 + abs(z) * .1, -.008, z], [.5 - abs(z) * .1, -.008, z]], boxy(.05, .024), np.array(GREY) * .8)
# thole pins, cleats, ring bolts
for z in (-.45, .62):
    for s in (1, -1):
        t = z / (3.35 if z > 0 else 3.23); q = hull(t, 6); c = np.array([s * q[0], q[1], z]); sweep(boat, [[c[0], c[1] + .022, z - .16], [c[0], c[1] + .03, z], [c[0], c[1] + .022, z + .16]], boxy(.05, .035, .01), np.array(PALE) * .9, wear=.8)
        for d in (-.05, .05): sweep(boat, [[c[0], c[1], z + d], [c[0], c[1] + .15, z + d * 1.1]], round_(.013, 7), np.array(PALE) * .85, up=(0, 0, 1), wear=1.)
        A = np.linspace(0, 6.6 * np.pi, 40); rope(boat, np.stack([c[0] + np.cos(A) * .035, c[1] + .06 + A * .0016, z + np.sin(A) * .05], -1), .006, 40, np.array(HEMP) * .85, False)
# ---------- mast and rigging, in a piece of its own: Marta's rowing boat is the same boat without it
rig = piece('mast'); MZ, MT = 1.0, 4.75; mast = np.array([[0, y, MZ - .02 * (y / 4.7)] for y in np.linspace(-.3, MT, 16)]); sweep(rig, mast, round_(.05, 14), np.array(PALE) * .86, up=(0, 0, 1), size=np.interp(mast[:, 1], [-.3, .5, 3, MT], [1.05, 1, .85, .58])[:, None], wear=.75)
for y, r, h in ((SEAT + .012, .064, .03), (4.35, .043, .05), (4.62, .036, .03)): lathe(rig, [(r, -h / 2, 1), (r, h / 2, 1), (.02, h / 2)], IRON, mat((0, y, MZ - .02 * y / 4.7)), 14, metal=.8, kind=MET, wear=.8)
lathe(rig, [(.0, .045), (.03, .035), (.038, .01), (.03, -.012), (0, -.012)], np.array(OIL) * .8, mat((0, MT, MZ - .02)), 12)
def block(part, p, y=0., x=0., s=1.): # a wooden pulley
    lathe(part, [(0, .026), (.03, .023), (.043, .012), (.046, 0), (.043, -.012), (.03, -.023), (0, -.026)], np.array(OIL) * .8, mat(p, y, x + np.pi / 2, 0, s) @ np.diag([1, 1, 1.25, 1]), 14, wear=.8); lathe(part, [(.05, .004), (.05, -.004)], IRON, mat(p, y, x + np.pi / 2, 0, s) @ np.diag([1, 1, 1.25, 1]), 14, metal=.7, kind=MET)
for s in (1, -1):
    for z, top in ((.66, 4.32), (.22, 4.28)):
        t = z / 3.35; q = hull(t, 6); a = np.array([s * (q[0] - .012), q[1] - .02, z]); b = np.array([s * .035, top, MZ - .03]); d = nrm(b - a); p1, p2 = a + d * .06, a + d * .36; rope(rig, [p2, lerp(p2, b, .5) + [0, -.012, 0], b], .0075, 8, TARRED)
        for p in (p1, p2): lathe(rig, [(0, .017), (.026, .016), (.036, .006), (.036, -.006), (.026, -.016), (0, -.017)], np.array(OIL) * .55, mat(p, 0, 0, np.pi / 2), 12, wear=.6)
        for e in (-.016, 0, .016): rope(rig, [p1 + [0, 0, e], p2 + [0, 0, e * 1.2]], .004, 2, HEMP, False, 5)
rope(rig, [[0, 4.42, MZ + .02], [0, 2.95, 2.13], [0, 1.30, 3.44]], .0085, 9, TARRED); A = np.linspace(0, 4 * 2 * np.pi, 48); rope(rig, np.stack([np.cos(A) * .05, 1.21 + A * .0022, 3.43 + np.sin(A) * .075], -1), .0085, 48, TARRED, False)
rope(rig, [[.05, 4.52, MZ - .07], [.062, 2.6, MZ - .07], [.058, .92, MZ - .07]], .0075, 8, HEMP); rope(rig, [[-.05, 4.52, MZ - .06], [-.066, 2.4, MZ - .08], [-.06, .78, MZ - .05]], .0075, 8, HEMP)
for y in (.92, .78): sweep(rig, [[-.11, y, MZ - .075], [.11, y, MZ - .075]], round_(.013, 8), np.array(OIL) * .75, wear=.9)
A = np.linspace(0, 7 * 2 * np.pi, 90); rope(rig, np.stack([.058 + np.sin(A) * .05 + R.normal(0, .003, 90), .80 + np.cos(A) * .15 - .02 * np.sin(A * .5), MZ - .105 - A * .0011], -1), .0075, 90, HEMP, False)
# ---------- things lying about in the boat
def crate(part, p, y, w=.52, h=.30, d=.38, tint=PALE):
    M = mat(p, y); q = lambda L: np.asarray(L, float) @ M[:3, :3].T + M[:3, 3]; up = M[:3, 1]
    for k in range(3):
        yy = .05 + k * h * .36; g = np.array(tint) * (.8 + .25 * R.random())
        for s in (1, -1): sweep(part, q([[-w / 2, yy, s * d / 2], [0, yy, s * d / 2], [w / 2, yy, s * d / 2]]), boxy(.014, h * .29, .003), g, wear=1.); sweep(part, q([[s * w / 2, yy, -d / 2], [s * w / 2, yy, d / 2]]), boxy(.014, h * .29, .003), g * .95, wear=1.)
    for a in (-1, 1):
        for b in (-1, 1): sweep(part, q([[a * (w / 2 - .02), 0, b * (d / 2 - .02)], [a * (w / 2 - .02), h + .01, b * (d / 2 - .02)]]), boxy(.03, .03, .003), np.array(tint) * .75, up=M[:3, 2])
    for x in np.linspace(-w / 2 + .05, w / 2 - .05, 5): sweep(part, q([[x, .008, -d / 2], [x, .008, d / 2]]), boxy(.085, .012, .002), np.array(tint) * .7)
def cheese(part, M, r=.15, h=.105): # a wheel tied up in cloth, folds gathered to a knot, a paper label on the side
    f = lambda V_: V_ * np.stack([1 + .018 * np.sin(np.arctan2(V_[..., 2], V_[..., 0]) * 9) * (np.hypot(V_[..., 0], V_[..., 2]) / r)] * 3, -1) + np.stack([0 * V_[..., 0], .006 * np.sin(np.arctan2(V_[..., 2], V_[..., 0]) * 11 + 1) * np.sin(np.clip(np.hypot(V_[..., 0], V_[..., 2]) / r, 0, 1) * np.pi) * (V_[..., 1] > h * .5), 0 * V_[..., 0]], -1)
    lathe(part, [(0, 0), (r * .8, 0), (r * .95, .007), (r, .025), (r * 1.01, h * .5), (r, h - .025), (r * .95, h - .006), (r * .7, h + .002), (r * .35, h + .008), (r * .13, h + .02), (.0, h + .024)], CLOTH, M, 30, kind=WEAVE, bend=f, wear=.5)
    for a in range(5): b = a * 1.256 + .3; q = np.array([[0, h + .015, 0], [np.cos(b) * .02, h + .045, np.sin(b) * .02], [np.cos(b + .4) * .05, h + .05 - .012 * (a % 2), np.sin(b + .4) * .05]]); q = q @ M[:3, :3].T + M[:3, 3]; sweep(part, curve(q, 5), boxy(1, .006, .002), np.array(CLOTH) * .92, size=np.array([[.012, 1], [.02, 1], [.03, 1.], [.036, 1.], [.03, .8]]), kind=WEAVE, caps=False)
    A = np.linspace(0, 6 * np.pi, 26); q = np.stack([np.cos(A) * .017, h + .02 + A * .0006, np.sin(A) * .017], -1); rope(part, q @ M[:3, :3].T + M[:3, 3], .0035, 26, HEMP, False, 5)
def tin(part, M, tint, r=.083, h=.185):
    lathe(part, [(0, 0), (r, 0, 1), (r + .003, .004), (r + .003, .012, 1), (r, .014), (r, h - .014, 1), (r + .004, h - .012), (r + .004, h, 1), (r - .008, h, 1), (r - .010, h - .008, 1), (r - .02, h - .007), (0, h - .007)], TIN, M, 22, metal=.75, kind=MET, wear=.7)
    A = np.linspace(-.5, 2.3, 16); lab = lambda a, b: np.stack([np.cos(A) * (r + .0012), np.where(np.arange(16) >= 0, a, b), np.sin(A) * (r + .0012)], -1); P = np.stack([np.stack([np.cos(A) * (r + .0012), np.full(16, yy), np.sin(A) * (r + .0012)], -1) for yy in (.045, h - .035)], 1); N_ = np.stack([np.stack([np.cos(A), 0 * A, np.sin(A)], -1)] * 2, 1); part.add(P @ M[:3, :3].T + M[:3, 3], N_ @ M[:3, :3].T, np.stack(np.broadcast_arrays(A[:, None] * .1, np.array([[0, .1]])), -1), strip(16, 2)[:, ::-1], tint, kind=PLAIN, paint=.4)
    for a, l in ((.9, .11), (1.15, .06), (.7, .035)): q = np.array([[np.cos(a) * (r + .001), h - .002, np.sin(a) * (r + .001)], [np.cos(a) * (r + .002), h - l, np.sin(a) * (r + .002)]]); sweep(part, q @ M[:3, :3].T + M[:3, 3], round_(.005, 6), tint, kind=PLAIN, paint=.4)
    A = np.linspace(0, np.pi, 14); q = np.stack([np.cos(A) * (r + .004), h - .02 + np.sin(A) * .09 * .35, np.sin(A) * .085], -1); sweep(part, q @ M[:3, :3].T + M[:3, 3], round_(.0018, 5), IRON, metal=.8, kind=MET, caps=False)
def cork(part, M): lathe(part, [(.018, -.028), (.05, -.026), (.062, -.012), (.062, .012), (.05, .026), (.018, .028)], CORK, M, 18, kind=FLOAT, uv=lambda V_, uv: np.stack([V_[..., 0] / .124 + .5, V_[..., 2] / .124 + .5], -1), wear=.5)
crate(boat, (-.22, .024, 1.72), .12); crate(boat, (.33, .024, 1.62), -.2, .42, .26, .36)
for p, y in (((-.33, .042, 1.72), .3), ((-.10, .042, 1.73), 1.4), ((-.33, .165, 1.73), 2.2), ((-.10, .162, 1.70), .7), ((-.22, .285, 1.71), 1.1), ((.33, .042, 1.62), 2.6), ((.33, .162, 1.63), .4)): cheese(boat, mat(p, y))
coil(boat, (.33, .29, 1.62), .12, 5); coil(boat, (-.52, .025, -1.30), .14, 6, np.array(HEMP) * .9); coil(boat, (.0, .02, 2.12), .16, 6, TARRED, .011)
fl = [mat((.47, .66 - i * .098, .49 - i * .012 + .01 * (i % 2)), .1 * i, .15, np.pi / 2 - .12 + .2 * (i % 2)) for i in range(5)]; q0 = wide(.49, .66) - .055
for i, m_ in enumerate(fl): m_[0, 3] = wide(.49, m_[1, 3]) - .062; cork(boat, m_)
rope(boat, [[q0 + .02, .72, .49]] + [[m_[0, 3], m_[1, 3], m_[2, 3]] for m_ in fl] + [[fl[-1][0, 3] - .06, .12, .46], [fl[-1][0, 3] - .16, .03, .40]], .004, 24, HEMP)
def oar(part, M):
    q = lambda L: np.asarray(L, float) @ M[:3, :3].T + M[:3, 3]; z = np.linspace(-1.55, 1.55, 18); sweep(part, q(np.stack([0 * z, 0 * z, z], -1)), round_(.02, 9), np.array(PALE) * .95, size=np.interp(z, [-1.55, -1.42, -1.4, -.7, .8, 1.55], [.8, .8, 1.15, 1.2, .85, .6])[:, None], up=M[:3, 1], wear=1.); z = np.linspace(.72, 1.6, 9); sweep(part, q(np.stack([0 * z, 0 * z, z], -1)), boxy(1, .02, .006), np.array(PALE) * .97, up=M[:3, 1], size=np.stack([np.interp(z, [.72, .9, 1.3, 1.6], [.02, .085, .125, .12]), np.interp(z, [.72, 1.6], [1., .5])], 1), wear=1.); lathe(part, [(.026, -.09), (.027, 0), (.026, .09)], np.array(TARRED) * 1.2, M @ mat((0, 0, -.55), 0, np.pi / 2), 10, kind=WEAVE)
# ---------- pieces that move by themselves
rud = piece('rudder'); O = np.array([[0, 1.14, -3.30], [0, .98, -3.33], [0, .55, -3.20], [0, .10, -3.00], [0, -.28, -2.62], [0, -.44, -2.50]]); L_ = curve(O, 18); wd = np.interp(L_[:, 1], [-.44, -.2, .15, .6, 1.14], [.46, .44, .30, .17, .13]); sweep(rud, L_ + np.stack([0 * wd, -wd * .12, -wd * .42], -1), boxy(.03, 1, .008), np.where((L_[:, 1] < .02)[:, None], np.array(TAR) * 1.25, np.array(BLUE)), up=(0, .25, -1.), size=np.stack([np.ones(18), wd], 1), paint=1., wear=1.)
for y, z in ((.80, -3.235), (.18, -3.02)): sweep(rud, [[0, y, z + .02], [0, y - .02, z - .2]], boxy(.046, .03, .004), IRON, metal=.8, kind=MET, wear=.9)
TL = curve([[0, 1.10, -3.44], [0, 1.135, -3.25], [0, 1.13, -2.95], [0, 1.04, -2.55], [0, .945, -2.18], [0, .925, -2.02]], 16); sweep(rud, TL, boxy(.034, .04, .012), np.array(OIL) * 1.05, size=np.interp(np.arange(16), [0, 3, 13, 15], [1.15, 1.15, .85, 1.])[:, None], wear=1.)
yard = piece('yard'); Y0, Y1 = np.array([0, 3.35, 1.75]), np.array([0, 4.95, -.72]); yp = np.array([lerp(Y0, Y1, k) for k in np.linspace(-.02, 1.02, 14)]); sweep(yard, yp, round_(.032, 11), np.array(PALE) * .88, up=(1, 0, 0), size=np.interp(np.linspace(0, 1, 14), [0, .35, 1], [.75, 1.05, .62])[:, None], wear=.8); c = lerp(Y0, Y1, .32); A = np.linspace(0, 5 * 2 * np.pi, 50); ax = nrm(Y1 - Y0); s1 = np.array([1., 0, 0]); s2 = np.cross(ax, s1); rope(yard, c + s1 * np.cos(A)[:, None] * .042 + s2 * np.sin(A)[:, None] * .042 + ax * ((A / A[-1] - .5) * .09)[:, None], .007, 50, HEMP, False)
lan = piece('lantern') # hangs from its ring at 0, 0, 0
w = .066; T0, B0 = -.135, -.315; brass = dict(metal=.95, kind=MET, wear=.6)
for a in (-1, 1):
    for b in (-1, 1): sweep(lan, [[a * w, B0, b * w], [a * w, T0, b * w]], boxy(.012, .012, .003), BRASS, up=(0, 0, 1), **brass)
for y, h, e in ((B0 - .012, .024, .008), (T0 + .006, .014, .006)):
    for a in (-1, 1): sweep(lan, [[a * w, y, -w - e], [a * w, y, w + e]], boxy(.018, h, .004), BRASS, **brass); sweep(lan, [[-w - e, y, a * w], [w + e, y, a * w]], boxy(.018, h, .004), BRASS, **brass)
sweep(lan, [[0, B0 - .02, -w], [0, B0 - .02, w]], boxy(2 * w, .01, .003), np.array(BRASS) * .8, **brass)
def sq(part, rows, tint, **k): # a square roof
    for q in range(4):
        a = q * np.pi / 2; M = mat((0, 0, 0), a); P = np.array([[[-r, y, r], [r, y, r]] for r, y in rows], float); n = nrm(np.cross(P[1, 0] - P[0, 0], P[0, 1] - P[0, 0])); n *= np.sign(n[2]) or 1; part.add(P @ M[:3, :3].T, np.repeat((M[:3, :3] @ n)[None], len(rows) * 2, 0), P[:, :, [0, 1]], strip(len(rows), 2)[:, ::-1], tint, **k)
sq(lan, [(w + .016, T0 + .012), (.036, T0 + .062)], BRASS, **brass); lathe(lan, [(.034, T0 + .058), (.034, T0 + .085, 1), (.042, T0 + .087), (.042, T0 + .095, 1), (.028, T0 + .108), (.008, T0 + .113), (0, T0 + .113)], BRASS, None, 18, **brass)
A = np.linspace(-.35, np.pi + .35, 18); sweep(lan, np.stack([np.cos(A) * .062, T0 + .075 + np.sin(A) * .062, 0 * A], -1), round_(.0032, 6), BRASS, caps=False, up=(0, 0, 1), **brass); A = np.linspace(0, 2 * np.pi, 14); sweep(lan, np.stack([np.cos(A) * .013, np.sin(A) * .013 + .012, 0 * A], -1), round_(.0028, 5), BRASS, caps=False, up=(0, 0, 1), **brass)
lathe(lan, [(0, B0 - .01), (.034, B0 - .01), (.036, B0 + .02), (.026, B0 + .032), (.010, B0 + .036), (.009, B0 + .046, 1), (0, B0 + .046)], np.array(BRASS) * .9, None, 16, **brass)
for r_, z_ in ((1, 0),): pass
for a in (0, np.pi, np.pi * 1.5): # thin bars in front of the clear glass
    M = mat((0, 0, 0), a)
    for x in (-.022, .022): sweep(lan, np.array([[x, B0, w + .008], [x, T0, w + .008]]) @ M[:3, :3].T, round_(.0022, 5), BRASS, up=M[:3, 2], caps=False, **brass)
pan = piece('panes')
for q, a in enumerate((0, np.pi / 2, np.pi, np.pi * 1.5)): # the second one, facing +x, is the green one
    M = mat((0, 0, 0), a); n = 5; g = np.linspace(-1, 1, n); P = np.array([[[x * (w - .004), lerp(B0, T0, (y + 1) / 2), w - .001] for y in g] for x in g]); pan.add(P @ M[:3, :3].T, np.repeat((M[:3, 2])[None], n * n, 0), np.array([[[x, y] for y in g] for x in g]), strip(n, n), (.2, 1., .3) if q == 1 else (1., .85, .6), kind=PLAIN)
ch = piece('cheese'); cheese(ch, mat((0, -.052, 0))); t1 = piece('tin'); tin(t1, mat((0, -.0925, 0)), np.array(BLUE) * 1.2)
oa = piece('oar'); oar(oa, mat())
flo = piece('float'); cork(flo, mat())
toy = piece('toy') # Mina's boat, whittled
P = np.array([[0, 0, z] for z in np.linspace(-.13, .14, 9)]); sweep(toy, P, boxy(.075, .042, .014), np.array(PALE) * 1.15, size=np.stack([np.interp(P[:, 2], [-.13, -.09, 0, .09, .14], [.62, .9, 1, .72, .05]), np.interp(P[:, 2], [-.13, 0, .14], [1.1, 1, 1.25])], 1), wear=.4); sweep(toy, [[0, .02, .02], [0, .19, .015]], round_(.004, 6), PALE, up=(0, 0, 1)); q = np.array([[0, .04, .012], [0, .18, .012], [0, .045, -.11]]); 
for s in (1, -1): toy.add(q + [.001 * s, 0, 0], np.repeat([[s, 0, 0]], 3, 0), q[:, 1:], [(0, 1, 2)] if s < 0 else [(0, 2, 1)], (.72, .16, .12), kind=WEAVE)
ha = piece('hatch') # the board he floats ashore on
for i, z in enumerate(np.linspace(-.36, .36, 5)): sweep(ha, [[-.55, 0, z], [-.2, 0, z], [.2, 0, z], [.55, 0, z]], boxy(.172, .026, .006), np.array(BLUE) * (.95 + .1 * R.random()), paint=1., wear=1.)
for x in (-.42, .42): sweep(ha, [[x, .026, -.43], [x, .026, .43]], boxy(.07, .026, .006), np.array(BLUE) * .9, paint=1., wear=1.)
A = np.linspace(0, 2 * np.pi, 16); rope(ha, np.stack([np.cos(A) * .07, .045 + np.sin(A) * .02 * 0, np.sin(A) * .05], -1), .009, 16, HEMP, False)

fu = piece('furl') # the sail rolled up on its yard and tied, lying along the boat
z = np.linspace(-1.42, 1.42, 40); sweep(fu, np.stack([0 * z, 0 * z + .05, np.linspace(-1.55, 1.55, 40)], -1), round_(.03, 10), np.array(PALE) * .88, wear=.8)
tie = np.linspace(-1.2, 1.2, 7); pin = 1 - .42 * np.exp(-((z[:, None] - tie[None]) / .045) ** 2).sum(1); A = np.arange(21) / 20 * 2 * np.pi; P = np.zeros((40, 21, 3))
for i in range(40): r = (.085 + .02 * np.sin(z[i] * 2.1 + 1) + .012 * np.sin(z[i] * 5.3)) * pin[i] * (1 + .13 * np.sin(A * 3 + z[i] * 3.1) + .09 * np.sin(A * 7 - z[i] * 5) + .05 * np.sin(A * 12 + z[i] * 9)) * np.interp(abs(z[i]), [1.3, 1.42], [1, .25]); P[i] = np.stack([np.cos(A) * r * 1.25, np.sin(A) * r * .95 - .01 * np.sin(z[i] * 1.7), np.full(21, z[i])], -1)
P[:, -1] = P[:, 0]; du, dv = np.gradient(P, axis=0), np.gradient(P, axis=1); n_ = nrm(np.cross(dv, du)); n_[:, 0] = n_[:, -1] = nrm(n_[:, 0] + n_[:, -1]); n_ *= np.sign((n_ * (P * [1, 1, 0])).sum(-1).mean()); fu.add(P, n_, np.stack([np.repeat(z[:, None], 21, 1), np.repeat(A[None] * .1, 40, 0)], -1), strip(40, 21), np.array((.60, .47, .31)) ** 1.05, kind=WEAVE, wear=.8)
for t in tie: B = np.linspace(0, 4 * np.pi, 22); r = .062; rope(fu, np.stack([np.cos(B) * r * 1.2, np.sin(B) * r, t + B * .0016 - .01], -1), .005, 22, HEMP, False, 5)

# ---------- shade: from every point, how much of the sky and the room around it can be seen
def shade(P, N, tree, reach=.75, rays=56):
    g = (np.arange(rays) + .5) / rays; th = np.arccos(np.sqrt(1 - g)); ph = np.arange(rays) * 2.399963; D = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1); out = np.ones(len(P)); seen = {}
    for i in range(len(P)):
        key = tuple(np.round(np.concatenate([P[i] * 400, N[i] * 8])).astype(int))
        if key in seen: out[i] = seen[key]; continue
        n = N[i]; a = np.array([0, 1., 0]) if abs(n[1]) < .9 else np.array([1., 0, 0]); s = np.cross(a, n); s /= np.linalg.norm(s); t = np.cross(n, s); o = P[i] + n * .004; k = 0.; dd = D[:, :1] * s + D[:, 1:2] * t + D[:, 2:] * n; v = Vector(o)
        for d in dd:
            h = tree.ray_cast(v, Vector(d), reach)[3]
            k += 1 if h is None else (h / reach) ** .7
        out[i] = seen[key] = k / rays
    return out
G = {k: p.done() for k, p in parts.items()}; B, K_ = G['boat'], G['mast']; tree = BVHTree.FromPolygons([Vector(p) for p in np.vstack([B[0], K_[0]])], [tuple(int(j) for j in q) for q in np.vstack([B[5], K_[5] + len(B[0])])], all_triangles=True); tot = 0; doc = {'asset': {'version': '2.0', 'generator': 'boat.py'}, 'scene': 0, 'scenes': [{'nodes': []}], 'nodes': [], 'meshes': [], 'accessors': [], 'bufferViews': [], 'buffers': []}; blob = b''
def put(a, typ, comp, tgt, norm=False, mm=False):
    global blob
    raw = a.tobytes(); blob += b'\0' * (-len(blob) % 4); doc['bufferViews'].append({'buffer': 0, 'byteOffset': len(blob), 'byteLength': len(raw), 'target': tgt}); blob += raw; q = {'bufferView': len(doc['bufferViews']) - 1, 'componentType': comp, 'count': len(a), 'type': typ}
    if norm: q['normalized'] = True
    if mm: q['min'], q['max'] = a.min(0).tolist(), a.max(0).tolist()
    doc['accessors'].append(q); return len(doc['accessors']) - 1
for k, (P, N, U_, C, M, I) in G.items():
    own = tree if k in ('boat', 'mast') else BVHTree.FromPolygons([Vector(p) for p in P], [tuple(int(j) for j in q) for q in I], all_triangles=True); ao = shade(P, N, own, .75 if k in ('boat', 'mast') else .25) if k != 'panes' else np.ones(len(P)); c = np.concatenate([np.sqrt(np.clip(C, 0, 1)), ao[:, None]], 1); at = {'POSITION': put(P.astype(np.float32), 'VEC3', 5126, 34962, mm=True), 'NORMAL': put(N.astype(np.float32), 'VEC3', 5126, 34962), 'TEXCOORD_0': put(U_.astype(np.float32), 'VEC2', 5126, 34962), 'COLOR_0': put((c * 255 + .5).astype(np.uint8), 'VEC4', 5121, 34962, True), '_MAT': put((np.clip(M, 0, 1) * 255 + .5).astype(np.uint8), 'VEC4', 5121, 34962, True)}; doc['meshes'].append({'name': k, 'primitives': [{'attributes': at, 'indices': put(I.astype(np.uint32).ravel(), 'SCALAR', 5125, 34963)}]}); doc['nodes'].append({'name': k, 'mesh': len(doc['meshes']) - 1}); doc['scenes'][0]['nodes'].append(len(doc['nodes']) - 1); tot += len(I); print(k, len(P), 'points', len(I), 'triangles', 'shade %.2f' % ao.mean())
doc['buffers'] = [{'byteLength': len(blob)}]; js = json.dumps(doc).encode(); js += b' ' * (-len(js) % 4); blob += b'\0' * (-len(blob) % 4); open(OUT, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(js) + len(blob)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(blob), 0x004E4942) + blob); print('all', tot, 'triangles', len(blob) // 1000, 'KB')
# The outline of the hull for the water: how wide it is, for each length and height. Read by js/boat.js.
zz, yy = np.linspace(-3.4, 3.6, 48), np.linspace(-.45, 1.15, 16); g = np.array([[wide(z, y) for z in zz] for y in yy]); open(sys.argv[2], 'w').write('// Half the width of the boat inside, in half centimetres: 48 steps from z -3.4 to 3.6, 16 steps from y -.45 to 1.15. Made by tools/boat.py.\nexport default ' + json.dumps([int(round(v * 200)) for v in g.ravel()], separators=(',', ':')) + ';\n')
