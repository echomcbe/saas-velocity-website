"""ELECTRIC, stage 3. VOLTARYN, the storm lynx. A proud deep-indigo lynx with a cream bib, a collar of frozen
lightning, forked ear tufts and a tail that bends round into a broken ring of lightning. Cocky, coiled, about to sprint."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from hero import *
out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
GLOW = '#8a6cf0'
S, L = 1.05, .40; K = Hero('electric')
K.body(S=S, L=L, H=.80, paw=1.55, limb=1.32, wide=1.22, deep=1.18, waist=1.24, neck=[(0, .99, .41), (0, 1.14, .50), (0, 1.25, .55)], head=(0, 1.36, .64), nr=(.225, .195, .165),
       tail=[(0, 1.00, -.62), (0, .98, -.80), (0, 1.02, -.95), (0, 1.11, -1.04), (0, 1.22, -1.08), (0, 1.31, -1.09)], tr=(.072, .062, .056, .052, .050, .048))
for q in ((.140, .78, -L + .02, .112, .200, .180), (.130, .86, L + .02, .090, .165, .130)): K.b.ell('baR' if q[2] < 0 else 'chest', V(*q[:3]), V(*q[3:]), .07, rot(-20))
K.feline(ml=.85, mw=1.02, cheek=1.12, mouth=.35, brow=.60); h = K.h
K.ear((.122, .125, -.030), (.232, .46, -.085), .102, face=(.28, .05, 1), flat=.40)
EYE = [(-1.05, -.22), (-.60, .14), (.10, .36), (.80, .48), (1.18, .62), (.94, .10), (.42, -.28), (-.24, -.40), (-.74, -.36)]
K.decal((.114, .030, .234), (.46, .04, .89), .094, EYE, tilt=10, lid=.014, paint=dict(top='#0b72e0', low='#aef4ff', slit=.28, tall=.50, iris=(.10, .03, .66), glow=.80, lash='#05041a', edge=.17))
K.freeze()
K.claw(.62)
for m in (.052,):
    p, n = K.hit(h(m, -.104, K.nz - .045), V(0, 0, 1)); K.hard([p + V(0, .008, -.014), p + V(0, -.006, -.005), p + V(0, -.022, -.004)], [.0062, .0052, .0006], 2, 'head', n=8, seg=8)
# ---- frozen lightning: flat faceted blades with hard kinks
def blade(pts, wid, face, bone, mirror=True, th=.016, mat=3, lo=0., hi=1., edge=None):
    """Flat zigzag blade along pts (mitred corners), `wid` half widths, `face` the way the flat side looks. s runs lo..hi from root to tip."""
    P = np.array(pts, float); n = len(P); f = unit(face); T = [unit(P[i + 1] - P[i]) for i in range(n - 1)]; A, B, C, Cb = [], [], [], []
    for i in range(n):
        a = unit(np.cross(f, T[max(0, i - 1)])); b = unit(np.cross(f, T[min(n - 2, i)])); m = unit(a + b); m = m * min(1.7, 1. / max(.3, np.dot(m, a))); N = unit(f - T[min(n - 2, i)] * np.dot(f, T[min(n - 2, i)]))
        e = m * wid[i] if edge is None else edge[i] * wid[i]; A.append(P[i] + e); B.append(P[i] - e); t = th * min(1., wid[i] / max(wid) * 1.6); C.append(P[i] + N * t); Cb.append(P[i] - N * t)
    u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; u = lo + (hi - lo) * u / u[-1]; v, s_ = [], []
    for i in range(n - 1):
        j = i + 1
        for half, (q, r) in enumerate(((A, C), (C, B), (B, Cb), (Cb, A))):
            for tri in (((q[i], u[i]), (r[i], u[i]), (r[j], u[j])), ((q[i], u[i]), (r[j], u[j]), (q[j], u[j]))):
                if np.linalg.norm(np.cross(tri[1][0] - tri[0][0], tri[2][0] - tri[0][0])) < 1e-9: continue
                for p, w in tri: v.append(p); s_.append(w + (10. if half in (1, 2) and mat == 3 else 0.))
    for tri in ((A[0], C[0], B[0]), (A[0], B[0], Cb[0])):
        for p in tri: v.append(p); s_.append(u[0])
    v, s_ = np.array(v), np.array(s_); fc = np.arange(len(v)).reshape(-1, 3)
    cen = v[fc].mean(1); nn = np.cross(v[fc[:, 1]] - v[fc[:, 0]], v[fc[:, 2]] - v[fc[:, 0]]); Q = catmull(P, 8) if False else np.vstack([lerp(P[i], P[i + 1], np.linspace(0, 1, 30)[:, None]) for i in range(n - 1)])
    flip = ((cen - Q[cKDTree(Q).query(cen)[1]]) * nn).sum(1) < 0; fc[flip] = fc[flip][:, ::-1]
    K.parts.append(((v, fc, s_), mat, bone, mirror))
def zig(p, d, side, L_, k=.16):
    """Lightning path: out along d, a hard kink across, then out again to the point."""
    d = unit(d); q = unit(side - d * np.dot(side, d)); return [p, p + d * L_ * .46 + q * L_ * k * .55, p + d * L_ * .50 - q * L_ * k * .55, p + d * L_]
def root(t, a):
    ax = catmull([V(0, .97, .36), V(0, 1.14, .48), V(0, 1.32, .58)], 40); j = int(t * 39); d = unit(np.gradient(ax, axis=0)[j]); u = unit(np.cross(d, V(1, 0, 0))); u = u if u[1] > 0 else -u
    n = u * np.cos(a) + V(1, 0, 0) * np.sin(a); p, sn = K.hit(ax[j], n); return p - n * .035
FACE = unit(V(.60, .08, .80))
def bolt(p, d, L_, w, bone, k=.17):
    d = unit(d); side = unit(np.cross(FACE, d)); side = side if side[1] > 0 else -side
    blade(zig(p, d, side, L_, k), [w * .85, w * 1.08, w * .78, .001], FACE - V(0, 0, 0), bone, True, th=.018)
# three big bolts a side, one flow, longest on top, each with a clear gap to the next
for t, a, d, L_, w, bone in ((.28, .46, (.34, .52, -1.), .94, .108, 'chest'), (.30, 1.35, (.70, .08, -1.), .80, .104, 'chest'), (.36, 2.22, (.80, -.44, -.72), .62, .090, 'chest')):
    bolt(root(t, a), V(*d), L_, w, bone, k=.15)
# the collar round the face: clean straight points in the gaps between the bolts
for a, d, L_, w in ((.62, (.62, .72, -.50), .42, .078), (1.30, (1., .22, -.42), .46, .086), (2.00, (1., -.34, -.34), .42, .080), (2.60, (.64, -.80, -.14), .28, .060)):
    p = root(.82, a); d = unit(V(*d)); blade([p, p + d * L_ * .50 + V(0, .012, -.012), p + d * L_], [w * .9, w * .82, .001], unit(V(.40, 0, .92)), 'neck', True, th=.018)
# cheek fur: two clean cream points a side
for y, d, L_, w in ((-.045, (.88, -.04, -.40), .19, .046), (-.115, (.72, -.42, -.34), .17, .040)):
    p, n = K.hit(h(.02, y, .02), V(1, -.1, .05)); d = unit(V(*d)); q = p - n * .035
    blade([q, q + d * L_ * .55 + V(0, .006, 0), q + d * L_], [w, w * .72, .001], V(.35, 0, .94), 'head', th=.014, mat=7)
# forked ear tufts
tip = h(.232, .45, -.085)
blade(zig(tip - V(.016, .068, .012), V(.20, 1, -.28), V(1, -.2, 0), .27, .17), [.030, .033, .022, .001], V(.2, 0, 1), 'head', th=.009)
blade(zig(tip - V(.014, .070, .012), V(.80, .70, -.35), V(.6, -1, 0), .18, .17), [.026, .027, .018, .001], V(.2, 0, 1), 'head', th=.008)
# ---- the ring tail: the tail bends round into one big broken ring of lightning, open at the front
E = unit(V(.78, 0, -.63)); NB = unit(V(.63, 0, .78)); RC = V(0, 1.74, -1.09)
# (angle from the bottom, radius). Nine short segments with a small step between them: a ring first, a bolt second
RG = [(0, .445)] + [q for i in range(8) for q in ((35.5 * (i + 1) - 2, .500), (35.5 * (i + 1) + 2, .440))] + [(322, .475)]
rad = [E * np.sin(np.radians(a)) + V(0, -np.cos(np.radians(a)), 0) for a, r in RG]; pts = [RC + r * d for d, (a, r) in zip(rad, RG)]
BW = [.105] + [w for i in range(8) for w in (.150 - .0072 * i, .150 - .0072 * i - .004)] + [.001]; n_ = len(pts)
blade(pts, BW, NB, 'tail4', False, th=.032, mat=4, edge=rad)
core = [lerp(pts[0], pts[1], .2)] + pts[1:-1] + [lerp(pts[-2], pts[-1], .70)]
for m in (1, -1): blade([p + NB * m * .034 for p in core], [.012] + [w * .21 for w in BW[1:-1]] + [.001], NB, 'tail4', False, th=.008, mat=5, edge=rad)
# ---- paint
X = hexc; NAVY, DEEP, CREAM, YEL, PALE, WHITE = X('#2b2b6a'), X('#141338'), X('#f3e6c6'), X('#f7bc00'), X('#ffee90'), X('#ffffff')
def tri(t): return np.abs((t % 1.) - .5) * 4 - 1
def skin_paint(P, N):
    q = K.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; ax, py, pz = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    c = mix(NAVY, NAVY * 1.2, smooth(.2, .9, N[:, 1])); c = mix(c, DEEP, smooth(.42, .08, py) * .95)
    hd = smooth(.36, .32, np.linalg.norm(q * V(1, 1, .62), axis=1) * .8)
    # cream: throat and chest bib, belly
    bib = smooth(-.006, .006, lerp(.050, .160, smooth(.72, 1.10, py)) + .030 * tri(py * 8.) - ax) * smooth(.05, .22, N[:, 2]) * smooth(.66, .72, py) * (pz > .25) * smooth(1.24, 1.18, py)
    belly = smooth(-.008, .008, .115 - ax) * smooth(-.30, -.55, N[:, 1]) * smooth(.60, .66, py) * (pz > -L + .02) * (pz < L + .25)
    cream = np.maximum(bib, belly) * (1 - hd)
    # one zigzag band on each upper leg
    zz = tri(pz * 8.5); leg = (ax > .06) * (1 - cream)
    front = smooth(.038, .030, np.abs(py - .60 - .030 * zz)) * (np.abs(pz - L) < .22) * leg
    rear = smooth(.044, .036, np.abs(py - .66 - .032 * zz)) * (np.abs(pz + L - .02) < .30) * leg
    c = mix(c, X('#f4f4ff'), np.maximum(front, rear))
    c = mix(c, CREAM, cream)
    # face: cream muzzle and chin with a clean edge, cream under the eyes, dark nose and lip line
    fr = smooth(-.02, .06, z) * hd
    edge = -.028 - .50 * np.maximum(x - .055, 0) + .40 * np.maximum(x - .17, 0)
    muz = smooth(-.008, .008, edge - y) * smooth(.06, .11, z) * fr
    c = mix(c, CREAM, muz)
    spot = smooth(.006, -.006, poly(x, y, [(.030, .085), (.062, .150), (.135, .175), (.095, .128)])) * fr * smooth(.15, .2, z); c = mix(c, CREAM, spot)
    nose = smooth(.006, -.006, poly(x, y, [(-.01, .014), (.052, .014), (.040, -.016), (.010, -.042), (-.01, -.044)])) * smooth(K.nz - .05, K.nz - .02, z); c = mix(c, X('#17123a'), nose)
    lip = smooth(.007, .003, np.abs(P[:, 1] - K.my(P)) / K.H) * smooth(.16, .2, z) * (x < .11); c = mix(c, X('#3a2350'), lip)
    for C, R in K.earc: D = np.min([seg_d(np.c_[ax, py, pz], C[i], C[i + 1])[1] - lerp(R[i], R[i + 1], .5) * .98 for i in range(len(C) - 1)], 0); c = mix(c, X('#5a48a8'), smooth(.006, -.006, D) * smooth(.0, .35, N[:, 2]))
    return c, c[:, 0] * 0, np.where(nose > .5, .34, .76), c * 0
def hard_paint(k, P, s, N, ed):
    o = np.zeros((len(P), 3)); r = np.full(len(P), .55)
    if k == 2: return np.tile(X('#eeeaf8'), (len(P), 1)), s * 0, s * 0 + .4, o
    if k == 7: return mix(np.broadcast_to(CREAM, (len(P), 3)), X('#fffaf0'), smooth(.4, 1., s)), s * 0, r + .2, o
    if k == 3:
        shade = np.where(s > 5, 1., 0.); s = s - 10 * shade
        c = mix(np.broadcast_to(X('#e87a00'), (len(P), 3)), YEL, smooth(.12, .48, s)); c = mix(c, PALE, smooth(.76, .97, s)); c = c * mix(V(1, 1, 1), V(.92, .66, .45), shade * (1 - .6 * smooth(.7, 1., s))); return c, s * 0, r + .15, PALE[None] * (smooth(.82, 1., s) * .28)[:, None]
    if k == 4: c = mix(np.broadcast_to(X('#ef8a00'), (len(P), 3)), YEL, smooth(.0, .3, s)); return c, s * 0, r + .1, c * (.04 + .18 * smooth(.82, 1., s))[:, None]
    c = np.tile(X('#fffbe0'), (len(P), 1)); return c, s * 0, r, c * .55
K.done(out, tex, skin_paint, hard_paint)
