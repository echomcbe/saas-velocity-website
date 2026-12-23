"""EARTH. The Walking Ruin: a knuckle-walking bull-gorilla mountain with a shrine on its back and a crown of floating monoliths.
earth.py out.glb [tex]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
from scipy.spatial import ConvexHull
name = 'earth'; out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init(name); X = hexc; R_ = np.random.default_rng(7)
GLOW = '#b39270'  # backdrop light
M_PLATE, M_SKULL, M_MONO, M_HORN, M_TUSK, M_GLOW, M_LEAF, M_DARK, M_BARK = 6, 7, 8, 1, 2, 3, 4, 5, 9
# ================================================================ skeleton
b = K.b; B = b.bone
SH = V(.60, 1.60, .10); EL = V(.88, 1.06, .02); WR = V(.90, .52, .30); HD = V(.91, .27, .41)
HP = V(.25, .98, -.62); KN = V(.40, .64, -.32); HK = V(.40, .32, -.72); FT = V(.42, .06, -.56)
NB = V(0, 1.72, .36); HC = V(0, 1.66, .90); K.H = .81; K.hc = HC; K.nb = NB
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.00, -.55]); B('spine', 'hips', [0, 1.20, -.35]); B('chest', 'spine', [0, 1.45, -.05]); B('neck', 'chest', NB); B('head', 'neck', HC + V(0, -.05, -.14)); B('jaw', 'head', HC + V(0, -.11, -.01))
tail = [V(0, .98, -.82), V(0, .84, -1.02), V(0, .68, -1.16), V(0, .52, -1.28), V(0, .42, -1.40), V(0, .40, -1.54)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, tail[i])
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1); B('fa' + c, 'chest', SH * m); B('fb' + c, 'fa' + c, EL * m); B('fc' + c, 'fb' + c, WR * m); B('ba' + c, 'hips', HP * m); B('bb' + c, 'ba' + c, KN * m); B('bc' + c, 'bb' + c, HK * m)
B('halo', 'chest', V(0, 1.95, -.45))
# ================================================================ muscles
# trunk: huge ribcage, mountain trapezius, tucked waist, small hips
b.ell('chest', [0, 1.45, .02], [.50, .45, .43], .10); b.ell('chest', [.23, 1.46, .28], [.27, .22, .17], .045, rot(12, 22, -8)); b.ell('chest', [0, 1.80, -.12], [.43, .31, .36], .12); b.ell('chest', [.28, 1.78, -.02], [.24, .22, .27], .08, rot(0, 0, -22))
b.ell('chest', [.36, 1.33, -.05], [.19, .30, .26], .08, rot(0, 0, 14))
b.ell('spine', [0, 1.14, -.27], [.27, .26, .27], .10); [b.ell('spine', [.085, 1.27 - i * .12, .03 - i * .10], [.10, .065, .08], .025) for i in range(3)]; b.ell('spine', [.24, 1.17, -.25], [.10, .20, .16], .04, rot(30, 0, 10))
b.ell('hips', [0, .99, -.58], [.29, .24, .28], .09); b.ell('spine', [0, 1.40, -.38], [.24, .22, .34], .12)
b.chain(['neck', 'neck'], [V(0, 1.60, .20), NB + V(0, .00, .10), HC + V(0, -.02, -.22)], [.30, .25, .19], .08)
b.cap('neck', [.16, 1.86, .02], [.10, 1.66, .50], .14, .10, .05)
# arm: ball of a deltoid, bicep, tricep, a forearm that swells toward the wrist
b.ell('faR', SH + V(.05, .02, 0), [.29, .30, .29], .07, rot(0, 0, -18)); b.ell('faR', SH + V(.14, -.12, .10), [.14, .23, .15], .035, rot(-10, 0, -28)); b.cap('faR', SH, EL, .20, .14, .05)
b.ell('faR', lerp(SH, EL, .60) + V(.01, 0, .11), [.14, .22, .13], .035, rot(8, 0, -28)); b.ell('faR', lerp(SH, EL, .52) + V(.02, .0, -.13), [.14, .28, .13], .035, rot(10, 0, -26)); b.ell('fbR', EL + V(.02, 0, -.06), [.12, .12, .12], .04)
b.cap('fbR', EL, WR + V(0, .08, -.02), .135, .165, .04); b.ell('fbR', lerp(EL, WR, .42) + V(.05, 0, .03), [.19, .27, .18], .04, rot(-28, 0, -4)); b.ell('fbR', lerp(EL, WR, .55) + V(-.05, 0, .06), [.14, .24, .14], .035, rot(-28, 0, 0)); b.ell('fbR', lerp(EL, WR, .70) + V(.03, 0, -.05), [.16, .22, .16], .04, rot(-28, 0, 0))
b.cap('fcR', WR + V(0, .02, 0), HD, .135, .14, .04); b.ell('fcR', HD + V(0, .03, -.02), [.20, .17, .18], .05)
FING = []
for i in range(4):
    x = (i - 1.5) * .105; a = HD + V(x * .95, .03, .08); e = V(HD[0] + x * 1.12, .085, HD[2] + .22 - abs(i - 1.5) * .025); g = V(e[0], .055, e[2] - .14); b.cap('fcR', a, e, .072, .066, .014); b.cap('fcR', e, g, .060, .048, .010); FING.append((a, e))
b.cap('fcR', HD + V(-.15, 0, -.02), V(HD[0] - .23, .08, HD[2] + .08), .085, .060, .02)
# hind leg: thigh, forward knee, high hock, cannon, hoof
b.ell('baR', lerp(HP, KN, .35) + V(.02, 0, -.02), [.20, .31, .25], .06, rot(-38, 0, 12)); b.ell('baR', lerp(HP, KN, .55) + V(.02, .02, .07), [.12, .22, .11], .03, rot(-42, 0, 8)); b.cap('baR', HP, KN, .18, .125, .05); b.ell('bbR', KN + V(0, 0, .02), [.09, .095, .09], .02)
b.cap('bbR', KN, HK, .135, .078, .035); b.ell('bbR', lerp(KN, HK, .28) + V(.01, -.03, -.04), [.10, .10, .18], .03, rot(-38, 0, 0)); b.ell('bcR', HK + V(0, .02, -.02), [.070, .085, .085], .02); b.cap('bcR', HK, FT + V(0, .08, 0), .085, .10, .02); b.ell('bcR', FT + V(0, .09, .02), [.105, .07, .12], .02)
b.chain([f'tail{min(i, 4)}' for i in range(6)], [V(0, 1.0, -.66)] + tail[1:], [.17, .13, .10, .08, .06, .045], .06)
b.cap('neck', HC + V(0, -.26, -.12), V(0, 1.38, .42), .085, .10, .07)                        # dewlap
b.cap('neck', HC + V(.13, -.10, -.22), V(.10, 1.50, .43), .055, .075, .03)                       # throat cords
for z_, y_, r_ in ((.66, 1.36, .14), (.55, 1.34, .16)): b.cut('neck', V(0, y_ - .02, z_), [r_, .012, .06], .025, rot(38, 0, 0))
for p0, p1 in ((V(.34, 1.62, .34), V(.14, 1.42, .50)), (V(.42, 1.50, .28), V(.24, 1.36, .46))): b.cap('chest', p0, p1, .035, .025, .03)
# chest wound that holds the core
CORE = V(0, 1.19, .47); b.cut('chest', CORE + V(0, 0, .06), [.135, .20, .17], .03); b.cut('chest', CORE + V(.0, -.23, .03), [.055, .11, .11], .03); b.cut('chest', CORE + V(.13, .12, .05), [.11, .035, .10], .02, rot(0, 0, 35))
A = b.arrays()
# ================================================================ rock tools
def creased(v, f, ang=34.):
    """Split vertices wherever faces meet at more than ang degrees, so stone keeps hard planes."""
    fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); ar = np.linalg.norm(fn, axis=1); fn = fn / (ar[:, None] + 1e-12); c = math.cos(math.radians(ang)); inc = [[] for _ in range(len(v))]
    for i, t in enumerate(f):
        for j in range(3): inc[t[j]].append((i, j))
    nv, nf = [], np.zeros_like(f)
    for vi, q in enumerate(inc):
        groups = []
        for i, j in sorted(q, key=lambda z: -ar[z[0]]):
            for g in groups:
                if fn[i] @ fn[g[0]] > c: nf[i, j] = g[1]; break
            else: groups.append((i, len(nv))); nf[i, j] = len(nv); nv.append(v[vi])
    return np.array(nv), nf
def edges_of(v, f, mirror, ang=28.):
    fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fn = fn / (np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12); E = {}
    for i, t in enumerate(f):
        for a, c in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): E.setdefault((min(a, c), max(a, c)), []).append(i)
    for (a, c), q in E.items():
        if len(q) == 2 and fn[q[0]] @ fn[q[1]] < math.cos(math.radians(ang)):
            p = lerp(v[a], v[c], np.linspace(0, 1, max(2, int(np.linalg.norm(v[a] - v[c]) / .007)))[:, None]); K.fil.append(p); mirror and K.fil.append(p * V(-1, 1, 1))
def outward(v, f):
    if np.einsum('ij,ij->i', v[f[:, 0]] - v.mean(0), np.cross(v[f[:, 1]] - v.mean(0), v[f[:, 2]] - v.mean(0))).sum() < 0: f = f[:, ::-1]
    return f
def subdiv(v, f, maxe, cap=5):
    for _ in range(cap):
        e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), axis=1); u, inv = np.unique(e, axis=0, return_inverse=True); inv = inv.ravel(); ln = np.linalg.norm(v[u[:, 0]] - v[u[:, 1]], axis=1); split = ln > maxe
        if not split.any(): break
        mid = np.full(len(u), -1); mid[split] = len(v) + np.arange(split.sum()); v = np.vstack([v, (v[u[split, 0]] + v[u[split, 1]]) / 2]); n = len(f); me = np.stack([mid[inv[:n]], mid[inv[n:2 * n]], mid[inv[2 * n:]]], 1); nf = []
        for t, m in zip(f, me):
            a, b_, c = t; ab, bc, ca = m; k = (ab >= 0) + (bc >= 0) + (ca >= 0)
            if k == 0: nf.append((a, b_, c)); continue
            if k == 3: nf += [(a, ab, ca), (ab, b_, bc), (ca, bc, c), (ab, bc, ca)]; continue
            for _r in range(3):
                if (k == 1 and ab >= 0) or (k == 2 and ab >= 0 and bc >= 0): break
                a, b_, c, ab, bc, ca = b_, c, a, bc, ca, ab
            if k == 1: nf += [(a, ab, c), (ab, b_, c)]
            else: nf += [(ab, b_, bc), (a, ab, bc), (a, bc, c)]
        f = np.array(nf)
    return v, f
def weather(v, f, amp, chip, freq=9.):
    """Roughen and chip a closed solid along its own normals."""
    n = normals(v, f); d = (noise3(v, freq, 3) - .5) * 2 * amp - smooth(.60, .74, noise3(v + 5.3, freq * 1.3, 2)) * chip; return v + n * d[:, None]
def emit(v, f, mat, bone, mirror=False, s=None, ang=34., edge=True):
    f = outward(v, f); edge and edges_of(v, f, mirror); v, f = creased(v, f, ang); K.parts.append(((v, f, np.zeros(len(v)) if s is None else np.full(len(v), s)), mat, bone, mirror)); return v
def chamfer(p, r):
    h = ConvexHull(p); nb = {}
    for t in h.simplices:
        for a, c in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): nb.setdefault(a, set()).add(c); nb.setdefault(c, set()).add(a)
    return np.array([p[a] + (p[c] - p[a]) * min(.3, r / (np.linalg.norm(p[c] - p[a]) + 1e-9)) for a in nb for c in nb[a]])
def rock(pts, bone, mat=M_PLATE, mirror=False, sym=False, sub=0, amp=.006, chip=.012, s=0., ang=26., edge=True, freq=9., bev=0.):
    p = np.asarray(pts, float); p = np.vstack([p, p * V(-1, 1, 1)]) if sym else p; p = chamfer(p, bev) if bev else p; h = ConvexHull(p); idx = np.unique(h.simplices); rm = np.zeros(len(p), int); rm[idx] = np.arange(len(idx)); v = p[idx]; f = rm[h.simplices]
    c = v.mean(0); fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = ((v[f].mean(1) - c) * fn).sum(1) < 0; f[fl] = f[fl][:, ::-1]
    if sub: v, f = subdiv(v, f, sub); v = weather(v, f, amp, chip, freq)
    return emit(v, f, mat, bone, mirror, s, ang, edge)
def blob(c, r, bone, mat=M_PLATE, mirror=False, n=14, R=None, sq=.7, **k):
    d = R_.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); d = np.sign(d) * np.abs(d) ** sq; p = d * np.asarray(r, float); return rock(np.asarray(c, float) + (p if R is None else p @ np.asarray(R).T), bone, mat, mirror, **k)
def tube(pts, rad, bone, mat, mirror=False, n=40, seg=14, amp=0., chip=0., ridge=0., rn=9, flat=1., up=(0, 0, 1), ang=50., s_=True):
    v, f, s = sweep(pts, np.array(rad, float), n=n, seg=seg, ridge=ridge, rn=rn, up=up, flat=flat); c = len(v); v = np.vstack([v, catmull(pts, n)[0]]); s = np.append(s, 0.); f = np.vstack([f, [[c, (j + 1) % seg, j] for j in range(seg)]])
    vol = np.einsum('ij,ij->i', v[f[:, 0]] - v.mean(0), np.cross(v[f[:, 1]] - v.mean(0), v[f[:, 2]] - v.mean(0))).sum(); f = f[:, ::-1] if vol < 0 else f
    if amp or chip: v = weather(v, f, amp, chip, 14.)
    if ang < 90:
        v2, f2 = creased(v, f, ang); s2 = s[cKDTree(v).query(v2)[1]]; v, f, s = v2, f2, s2
    K.parts.append(((v, f, s if s_ else s * 0), mat, bone, mirror))
# ================================================================ cracked basalt hide: real plates seated on the muscles
lo, hi = V(-1.5, 0, -1.8), V(1.5, 2.3, 1.1); mv, mf = polygonise(A, lo, hi, .022); mv = mv.astype(float)
def psize(P):
    y = P[:, 1]; x = np.abs(P[:, 0]); s = np.full(len(P), .15)
    s = np.where((x > .48) & (y > 1.35), .23, s); s = np.where((y > 1.75), .22, s); s = np.where((x > .65) & (y < 1.1) & (y > .45), .17, s); s = np.where((x > .6) & (y < .4), .16, s); s = np.where((x < .65) & (y < .9), .17, s); s = np.where((y < 1.35) & (x < .34), .11, s); s = np.where((x > .40) & (y > 1.45), .30, s); return s * np.where((y < 1.0), 1., (.50 + 1.35 * smooth(.34, .68, noise3(P + 2.2, 2.6, 2))))
sd, ss = scatter(mv, mf, psize, 11)
sd = sd[sd[:, 0] > -.005]; ss = psize(sd); mid = sd[:, 0] < .36 * ss; sd[mid, 0] = 0.
_o = np.argsort(~mid); sd, ss, mid = sd[_o], ss[_o], mid[_o]; keep = []
for i in range(len(sd)):
    if not keep or np.min(np.linalg.norm(sd[keep] - sd[i], axis=1) / (ss[keep] + ss[i])) > .38: keep.append(i)
sd, ss, mid = sd[keep], ss[keep], mid[keep]; sd = K.proj(sd); sd[mid, 0] = 0.
ALL = np.vstack([sd, sd[~mid] * V(-1, 1, 1)]); ST = cKDTree(ALL); SN = grads(A, sd)
bn_ = [q[0] for q in b.bones]; bi_ = {q: i for i, q in enumerate(bn_)}; pair_ = lambda q, c: bi_[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in bi_ else bi_[q]; W_ = skin(A, sd + V(1e-4, 0, 0), len(bn_), np.array([[pair_(q, 'L'), pair_(q, 'R')] for q in bn_]))
def skip(p):
    x, y, z = abs(p[0]), p[1], p[2]
    if np.linalg.norm((p - CORE) / V(.16, .24, .24)) < 1.: return True
    if x > .66 and y < .20: return True                                  # fingers
    if y < .16: return True                                              # hooves
    if x < .34 and y < 1.18 and z > -.30 and y > .7: return True          # soft belly
    if np.linalg.norm((p - HC - V(0, 0, -.06)) / V(.34, .33, .42)) < 1.: return True
    return False
def soft(p, n):
    x, y, z = abs(p[0]), p[1], p[2]; q = V(x, y, z); nx = n[0] * (1 if p[0] >= 0 else -1)
    if y < 1.36 and x < .42 and y > .66: return True                      # belly and waist
    if z > .16 and x < .36 and y < 1.92: return True                      # throat and breast
    if x > .40 and nx < -.30 and y > .45: return True                     # inner arms
    if x < .5 and nx < -.35 and y < .95: return True                      # inner thighs
    if n[1] < -.45 and y > .3: return True                                # undersides
    for c_, r_ in ((EL, .17), (KN, .13), (V(.45, 1.28, .08), .24), (WR + V(0, -.03, .02), .13), (HK, .10), (V(.36, 1.02, -.50), .15)):
        if np.linalg.norm(q - c_) < r_: return True
    return False
cells = []
for i, (p, n, s) in enumerate(zip(sd, SN, ss)):
    if skip(p) or soft(p, n): continue
    if mid[i]: n = unit(n * V(0, 1, 1)); a = V(1, 0, 0)
    else: a = unit(np.cross(n, V(.3, .2, 1) if abs(n[2]) < .8 else V(0, 1, 0)))
    c = np.cross(n, a)
    poly_ = [np.array([np.cos(t), np.sin(t)]) * s * .78 for t in np.linspace(0, 2 * np.pi, 7)[:-1] + .39]
    for j in ST.query_ball_point(p, s * 1.9):
        d = ALL[j] - p; dist = np.linalg.norm(d)
        if dist < 1e-3: continue
        d2 = np.array([d @ a, d @ c]); l = np.linalg.norm(d2)
        if l < 1e-4: continue
        u = d2 / l; lim = dist / 2 - .011; new = []
        for k in range(len(poly_)):
            P0, P1 = poly_[k], poly_[(k + 1) % len(poly_)]; h0, h1 = P0 @ u - lim, P1 @ u - lim
            if h0 <= 0: new.append(P0)
            if h0 * h1 < 0: new.append(P0 + (P1 - P0) * h0 / (h0 - h1))
        poly_ = new
        if len(poly_) < 3: break
    if len(poly_) < 3: continue
    cells.append((i, p, n, s, a, c, np.array(poly_)))
rim_, own = [], []
for i, p, n, s, a, c, poly_ in cells:
    w = p + np.outer(poly_[:, 0], a) + np.outer(poly_[:, 1], c); rim_.append(w); own.append(len(w))
onskin = K.proj(np.vstack(rim_)); nn = grads(A, onskin); k0 = 0
for (i, p, n, s, a, c, poly_), m in zip(cells, own):
    w, wn = onskin[k0:k0 + m], nn[k0:k0 + m]; k0 += m
    if np.max(np.linalg.norm(w - p, axis=1)) > s * 1.25: continue
    th = min(.075, s * .27) * R_.uniform(.65, 1.35); tilt = a * R_.uniform(-.35, .35) + c * R_.uniform(-.35, .35)
    inner = lerp(w, p, .20); top = inner + n * th + n * ((inner - p) @ tilt)[:, None] * .22
    pts = np.vstack([w - wn * .022, w + wn * th * .45, top, p + n * th * 1.18]); bone = bn_[int(np.argmax(W_[i]))]
    rock(pts, bone, M_PLATE, not mid[i], bool(mid[i]), s=R_.uniform(0, 1), ang=48.)
PL = np.array([c_[1] for c_ in cells]); PL = np.vstack([PL, PL * V(-1, 1, 1)]); PT = cKDTree(PL)
K.say('plates', len(cells))
# ================================================================ big layered slabs
def slab(at, out_, along, L_, w, th, bone, mirror=True, lift=.3, bow=.35, sink=.05, **k):
    """A rock shelf seated on the skin: long axis along `along`, outer end lifted so it overlaps like layers."""
    p, n = K.on(at, out_); a = unit(np.asarray(along, float) - n * np.dot(along, n)); q = np.cross(n, a); j = lambda: R_.uniform(.88, 1.12); pts = []
    for x, y in ((-.55, -.30), (-.55, .30), (-.20, -.55), (-.20, .55), (.28, -.50), (.28, .50), (.62, -.15), (.56, .22)):
        base = p + a * L_ * x * j() + q * w * y * j() - n * (bow * th * (abs(y) * 2) ** 2)
        pts += [base - n * sink, base + n * (th * .35 + lift * th * max(x, 0))]
        pts += [p + a * L_ * x * .72 + q * w * y * .70 + n * th * (1. + lift * x) - n * (bow * th * (abs(y) * 1.4) ** 2)]
    pts += [p + n * th * 1.35 - a * L_ * .05]
    return rock(np.array(pts), bone, M_PLATE, mirror, sub=.15, amp=.006, chip=.030, bev=.022, s=R_.uniform(0, 1), ang=44., **k)
S_ = V(.62, 1.62, .08)
slab(S_, (.45, 1, -.05), (.9, -.25, -.1), .56, .52, .12, 'faR', lift=.55)          # shoulder mountain: big, medium, small
slab(S_, (1, .48, .02), (.45, -1, 0), .46, .46, .09, 'faR', lift=.5)
slab(S_ + V(.04, -.12, 0), (1, -.02, .08), (.25, -1, .05), .32, .36, .065, 'faR', lift=.5)
slab(S_, (.25, .7, .75), (.55, -.6, .3), .34, .28, .07, 'faR', lift=.4)
slab(S_, (.3, .75, -.75), (.6, -.3, -.6), .40, .34, .085, 'faR', lift=.6)
slab(lerp(EL, WR, .30), (1, .15, -.05), (.1, -1, .4), .44, .30, .085, 'fbR')          # gauntlet
slab(lerp(EL, WR, .58), (.75, .2, .65), (.05, -1, .5), .34, .24, .07, 'fbR')
slab(lerp(EL, WR, .72), (.95, .05, -.2), (0, -1, .45), .28, .26, .075, 'fbR', lift=.6)
slab(EL + V(0, -.02, 0), (.45, -.05, -.9), (.15, .7, -.7), .30, .22, .08, 'fbR', lift=1.0)   # elbow spur
slab(lerp(HP, KN, .4), (1, .25, .1), (.25, -.8, .55), .34, .27, .06, 'baR')
slab(V(.14, 1.52, .0), (.35, .28, 1), (1, -.1, 0), .36, .26, .05, 'chest', lift=.2)      # pectoral shields
slab(V(.20, 1.34, .0), (.62, .0, 1), (.8, -.5, 0), .26, .19, .045, 'chest', lift=.3)
for i, (a_, e) in enumerate(FING):      # knuckle stones
    m = lerp(a_, e, .62); sc_ = (1.0, 1.15, 1.1, .9)[i]; d = unit(e - a_); u = unit(np.cross(V(1, 0, 0), d)); u = u if u[1] > 0 else -u
    rock([m + V(x * .048, 0, 0) * sc_ + d * y + u * z * sc_ for x, y, z in ((-1, -.07, .02), (1, -.07, .02), (-1, .06, .02), (1, .06, .02), (-.75, -.05, .11), (.75, -.05, .11), (-.6, .05, .105), (.6, .05, .105), (0, .02, .15))], 'fcR', M_PLATE, True, bev=.012, s=.8)
slab(HD + V(0, .05, -.02), (.55, .8, .1), (.1, -.5, .85), .24, .28, .065, 'fcR', lift=.3)
# hooves: two heavy stone toes
for dx in (-1, 1):
    c = FT + V(dx * .055, 0, .06); rock([c + V(x * .055, y, z) for x, y, z in ((-1, -.06, -.11), (1, -.06, -.11), (-.95, -.06, .09), (.95, -.06, .09), (0, -.06, .15), (-.85, .07, -.09), (.85, .07, -.09), (-.6, .07, .03), (.6, .07, .03))], 'bcR', M_DARK, True, bev=.012, s=1.)
# ridge of standing shards down the spine
for i, (z, h, w) in enumerate(((-.42, .24, .10), (-.56, .18, .085), (-.70, .13, .07), (-.80, .10, .055))):
    p = K.top(V(0, 1.1, z), V(0, 1, -.55), .8); u = unit(V(0, .8, -.75)); rock([p + V(x * w, 0, y * w) - u * .05 for x, y in ((-1, 0), (1, 0), (0, 1.3), (0, -1.3))] + [p + u * h + V(.02, 0, 0), p + u * h * .9 - V(.02, 0, .02), p + u * h * .5 + V(w * .6, 0, 0), p + u * h * .5 - V(w * .6, 0, 0)], 'chest' if i < 2 else 'spine', M_PLATE, bev=.012, s=.5)
# tail ends in a boulder
blob(tail[5] + V(0, 0, -.04), [.13, .11, .15], 'tail4', n=20, bev=.02, s=.6)
for i in range(4):
    p = lerp(tail[i], tail[i + 1], .5); blob(p + V(0, .10 - i * .012, -.02), [.075 - i * .008, .06, .09], f'tail{i}', n=10, sub=0, s=.3)
# ================================================================ emerald core
def crystal(base, d, L_, w, bone, mirror=False, s=1.):
    d = unit(d); base = np.asarray(base, float); a = unit(np.cross(d, V(0, 0, 1) if abs(d[2]) < .9 else V(1, 0, 0))); c = np.cross(d, a)
    pts = [base - d * w]; pts += [base + d * L_ * .22 + (a * np.cos(t) + c * np.sin(t)) * w for t in np.arange(6) * 1.047]; pts += [base + d * L_ * .62 + (a * np.cos(t) + c * np.sin(t)) * w * .72 for t in np.arange(6) * 1.047 + .4]; pts += [base + d * L_]
    rock(pts, bone, M_GLOW, mirror, sub=0, s=s, ang=20.)
cz = CORE + V(0, 0, -.08)
crystal(cz + V(0, -.07, .02), (0, .72, .62), .28, .078, 'chest', s=1.)
crystal(cz + V(.055, -.05, -.01), (.45, .55, .65), .15, .036, 'chest', True, .8)
crystal(cz + V(.04, -.09, .0), (.35, -.60, .6), .13, .032, 'chest', True, .7)
crystal(cz + V(0, -.12, .0), (0, -.8, .55), .16, .035, 'chest', s=.55)
for ang_, ln, wd in ((28, .20, .085), (72, .16, .075), (118, .15, .07), (158, .14, .07)):   # stone ribs prised open round the light
    t = np.radians(ang_); o_ = V(np.sin(t) * .17, np.cos(t) * .235, 0); tg = unit(V(np.cos(t) * .17, -np.sin(t) * .235, 0))
    p, n = K.on(CORE + o_ * 1.1 + V(0, 0, -.25), (0, 0, 1)); rock([p + tg * x * ln * .55 + unit(o_) * y * wd + V(0, 0, z) for x, y, z in ((-1, -.2, -.03), (1, -.2, -.03), (-1, .8, -.05), (1, .8, -.05), (-.8, -.15, .055), (.7, -.15, .06), (-.6, .6, .045), (.6, .6, .035), (0, -.45, .05))], 'chest', M_PLATE, True, bev=.016, s=.2)
# ================================================================ the skull mask
H = K.H
def hd(*a): return HC + H * V(*a)
def piece(pts, mat=M_SKULL, bone='head', mirror=False, sym=False, sub=0, s=.5, bev=.014, **k):
    return rock([hd(*q) for q in pts], bone, mat, mirror, sym, sub=0, s=s, bev=0 if mat != M_SKULL else bev, ang=k.pop('ang', 24.), **k)
piece([(.17, .14, -.22), (.20, .12, .08), (.10, .19, .14), (.16, -.12, -.20), (.17, -.08, .12), (.09, -.10, .40), (.07, -.02, .46), (.06, .05, .30)], M_DARK, sym=True, sub=0, s=0.)
piece([(.20, .17, -.20), (.14, .26, -.05), (.05, .29, -.12), (.22, .14, .06), (.17, .22, .10), (.19, .02, -.24), (.23, .04, -.06), (.10, .24, -.24), (0, .31, -.04)], sym=True, s=.2)
piece([(0, .055, .415), (.055, .12, .375), (.135, .215, .22), (.085, .315, .12), (0, .385, .10), (0, .24, .34), (.05, .25, .285), (.09, .20, .18), (0, .28, .08)], sym=True, s=.75)
piece([(0, .29, .24), (.045, .33, .12), (0, .50, -.04), (.02, .34, .0), (0, .30, .06), (0, .37, .21)], sym=True, s=.95)
piece([(.018, .040, .430), (.030, .115, .420), (.130, .145, .400), (.262, .200, .235), (.300, .178, .16), (.255, .128, .235), (.155, .072, .392), (.060, .030, .430), (.06, .15, .28), (.22, .22, .12), (.13, .10, .24)], mirror=True, s=.65)
piece([(.10, .150, .33), (.20, .215, .25), (.33, .27, .08), (.27, .19, .14), (.22, .17, .22), (.14, .20, .18)], mirror=True, s=.95)
piece([(0, .045, .42), (.042, .035, .40), (.052, -.055, .56), (0, -.020, .575), (0, -.085, .665), (.060, -.100, .635), (.045, -.02, .42), (0, -.06, .42)], sym=True, s=.8)
piece([(.040, .020, .39), (.125, -.010, .36), (.150, -.075, .40), (.135, -.145, .43), (.085, -.150, .60), (.080, -.080, .615), (.045, -.030, .52), (.07, -.02, .34)], mirror=True, s=.45)
piece([(0, -.090, .655), (.062, -.103, .640), (.095, -.150, .620), (.050, -.175, .655), (0, -.170, .690), (0, -.11, .58), (.07, -.16, .56)], sym=True, s=.6)
piece([(.028, -.108, .666), (.058, -.118, .652), (.048, -.150, .668), (.026, -.135, .682), (.04, -.13, .62)], M_DARK, mirror=True, sub=0, s=0.)
piece([(.145, -.130, .41), (.150, -.175, .40), (.095, -.140, .59), (.095, -.180, .59), (.06, -.13, .50), (.07, -.19, .50)], mirror=True, s=.3)
piece([(.175, .010, .33), (.245, .055, .225), (.330, .005, .09), (.345, -.075, .04), (.285, -.215, .07), (.215, -.125, .26), (.155, -.060, .375), (.20, -.04, .20), (.27, -.02, .10)], mirror=True, s=.55)
piece([(.255, .085, .14), (.345, .075, .00), (.415, .02, -.13), (.335, -.035, -.02), (.32, -.11, -.02), (.27, -.03, .08), (.22, .03, .06)], mirror=True, s=.85)
piece([(.285, -.035, .03), (.375, -.11, -.10), (.36, -.245, -.09), (.26, -.19, .0), (.23, -.10, .06), (.25, -.08, -.08)], mirror=True, s=.35)
piece([(.030, .050, .360), (.240, .125, .285), (.262, .030, .265), (.160, -.052, .355), (.045, -.020, .385), (.12, .04, .22)], M_DARK, mirror=True, sub=0, s=0.)
piece([(.066, .006, .400), (.100, .030, .402), (.232, .096, .322), (.185, .048, .360), (.112, -.004, .400), (.12, .025, .34)], M_GLOW, mirror=True, sub=0, s=2., ang=20., edge=False)
piece([(.138, .058, .402), (.149, .062, .398), (.133, -.004, .404), (.145, -.002, .400), (.140, .028, .385)], M_DARK, mirror=True, sub=0, s=0., edge=False)
piece([(.11, -.165, .38), (.09, -.185, .56), (.05, -.20, .60), (.10, -.24, .36), (.05, -.23, .55)], M_GLOW, sym=True, sub=0, s=-1., edge=False)
jw = lambda pts, **k: piece(pts, bone='jaw', **k)
jw([(0, -.215, .715), (.085, -.215, .680), (.155, -.200, .50), (.205, -.165, .22), (.215, -.245, .18), (.160, -.320, .46), (.085, -.345, .66), (0, -.355, .70), (0, -.28, .20), (.13, -.19, .40)], sym=True, s=.5)
jw([(0, -.270, .735), (.070, -.290, .690), (.055, -.385, .665), (0, -.440, .655), (0, -.34, .58), (.08, -.33, .56)], sym=True, s=.8)
jw([(.150, -.180, .36), (.232, -.150, .20), (.275, -.095, .08), (.255, -.240, .10), (.205, -.330, .25), (.175, -.300, .42), (.16, -.20, .22)], mirror=True, s=.7)
jw([(.195, -.245, .24), (.300, -.33, .10), (.215, -.31, .12), (.17, -.33, .30), (.18, -.27, .14)], mirror=True, s=.9)
for x, z, h, w in ((.030, .678, .052, .020), (.140, .50, .040, .017), (.156, .43, .032, .016)):
    jw([(x - w, -.215, z), (x + w, -.215, z), (x, -.215, z + w), (x, -.215, z - w), (x, -.215 + h, z + .004), (x + w * .4, -.215 + h * .8, z)], mat=M_TUSK, mirror=True, sub=0, s=.6)
tube([hd(.110, -.245, .615), hd(.178, -.200, .665), hd(.212, -.095, .665), hd(.212, -.005, .630)], [.052 * H, .050 * H, .036 * H, .012 * H], 'jaw', M_TUSK, True, n=18, seg=7, amp=.002, chip=.004, ang=30.)
HN = [hd(.17, .15, -.06), hd(.42, .17, -.11), hd(.74, .14, -.07), hd(1.00, .25, .08), hd(1.10, .50, .25), hd(1.02, .76, .34), hd(.88, .93, .30)]
tube(HN, [.108 * H, .106 * H, .094 * H, .078 * H, .056 * H, .032 * H, .003], 'head', M_HORN, True, n=84, seg=12, amp=.0035, chip=.011, ridge=.055, rn=17, ang=38.)
for t_, r_ in ((.04, .132), (.11, .122)):
    C = catmull(HN, 200); i = int(t_ * 199); tube([C[i - 5], C[i], C[i + 5]], [r_ * H * .9, r_ * H, r_ * H * .82], 'head', M_SKULL, True, n=6, seg=10, amp=.004, chip=.008, ang=30.)
tube([hd(.20, .23, -.14), hd(.30, .34, -.24), hd(.34, .44, -.36), hd(.32, .55, -.42)], [.055 * H, .045 * H, .026 * H, .002], 'head', M_HORN, True, n=18, seg=8, amp=.002, chip=.004, ridge=.06, rn=7, ang=38.)
for x, y, z, ln, w in ((.21, -.24, .0, .24, .07), (.27, -.14, -.14, .28, .085), (.09, -.34, .06, .17, .05)):
    p = hd(x, y, z); u = unit(V(x * .5, -1, -.12)); rock([p + V(w, .03, 0), p - V(w, -.03, 0), p + V(0, .03, w), p + V(0, .03, -w * .7), p + u * ln, p + u * ln * .45 + V(0, 0, w * .8), p + u * ln * .45 + V(w * .8, 0, 0)], 'neck', M_PLATE, True, bev=.012, s=.4)
for pts, r_ in ((((.055, .008, .408), (.098, .046, .418), (.168, .082, .388), (.244, .108, .316)), (.008, .018, .016, .006)),
                (((.060, -.004, .408), (.112, -.022, .414), (.176, .020, .388), (.238, .092, .320)), (.008, .016, .013, .006)),
                (((.075, -.048, .404), (.135, -.056, .398), (.200, -.020, .366), (.245, .030, .318)), (.004, .009, .008, .003)),
                (((.100, -.078, .412), (.155, -.078, .392), (.212, -.048, .350)), (.003, .007, .002))):
    tube([hd(*q) for q in pts], [v_ * H for v_ in r_], 'head', M_DARK, True, n=20, seg=7, ang=100., s_=False); v_, f_, s_ = K.parts[-1][0]; K.parts[-1] = ((v_, f_, np.full(len(v_), 2.)), *K.parts[-1][1:])
def wet(c, r, bone='head', mirror=False, n=40):
    d = R_.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); rock(hd(*c) + d * V(*r) * H, bone, M_GLOW, mirror, s=-2., sub=0, ang=75., edge=False)
wet((0, -.118, .652), (.088, .034, .034), n=90)                        # nose pad
wet((.042, -.116, .668), (.038, .024, .022), mirror=True)
piece([(.030, -.104, .702), (.052, -.110, .700), (.050, -.140, .702), (.028, -.128, .706), (.038, -.122, .68)], M_DARK, mirror=True, sub=0, s=0.)
for pts, bone_ in ((((0, -.212, .712), (.082, -.212, .678), (.152, -.198, .50), (.202, -.166, .26)), 'jaw'), (((0, -.178, .668), (.070, -.176, .640), (.142, -.170, .45), (.170, -.150, .28)), 'head')):
    tube([hd(q[0] * .88, q[1], q[2] - .028) for q in pts], [.006 * H, .008 * H, .011 * H, .010 * H], bone_, M_GLOW, True, n=24, seg=7, ang=100., amp=.002); v_, f_, s_ = K.parts[-1][0]; K.parts[-1] = ((v_, f_, np.full(len(v_), -3.)), *K.parts[-1][1:])
K.say('skull')
# ================================================================ crown of standing stones
MONO = []
def monolith(c, tilt, leanz, hgt, w, dp, broken, bone='halo'):
    """Weathered standing stone: tapering, chipped, with a broken or gabled top."""
    R = rot(leanz, 0, tilt); seg = 8; rings = 13; shape = np.array([(1, .15), (.78, .95), (-.05, 1.12), (-.82, .90), (-1.02, -.05), (-.75, -.98), (.10, -1.1), (.85, -.80)], float)
    j = R_.uniform(.86, 1.12, (seg, 2)); cut_ = R_.uniform(-1, 1, seg); slope = R_.uniform(-.14, .14); v = []
    for i in range(rings):
        t = i / (rings - 1); taper = (.82 + .18 * np.sin(np.pi * min(1., t * 1.25) * .72 + .5)) * (1 if i else .6)
        for k in range(seg):
            x, z = shape[k] * j[k]; y = (t - .5) * hgt
            if t > .72:
                u = (t - .72) / .28; y += u * (slope * x * hgt + (cut_[k] * .10 * hgt if broken else (-abs(x) * .16 * hgt + .05 * hgt))); taper *= (1 - .04 * u) if broken else (1 - .22 * u)
            if i == 0: y += .04 * hgt * cut_[(k + 3) % seg]
            v.append((x * w * taper * R_.uniform(.95, 1.05), y, z * dp * taper))
    f = []
    for i in range(rings - 1):
        for k in range(seg): q = (k + 1) % seg; a, c_, d, e = i * seg + k, i * seg + q, (i + 1) * seg + k, (i + 1) * seg + q; f += [[a, d, c_], [c_, d, e]]
    n = len(v); v += [(0, -.5 * hgt - .02, 0), (w * .2 * slope, .5 * hgt + (-.07 * hgt if broken else .09 * hgt), 0)]
    f += [[n, k, (k + 1) % seg] for k in range(seg)] + [[n + 1, (rings - 1) * seg + (k + 1) % seg, (rings - 1) * seg + k] for k in range(seg)]
    v = np.array(v, float) @ R.T + c; f = np.array(f); vol = np.einsum('ij,ij->i', v[f[:, 0]] - c, np.cross(v[f[:, 1]] - c, v[f[:, 2]] - c)).sum(); f = f[:, ::-1] if vol < 0 else f
    v, f = subdiv(v, f, .11, 1); v = weather(v, f, .014, .045, 6.); emit(v, f, M_MONO, bone, False, R_.uniform(0, 1), 36.)
    glyphs = []; ny = max(2, int(hgt / .26))
    for gi in range(ny):
        cy = (gi - (ny - 1) / 2) * hgt * .60 / ny - hgt * .03; gw, gh = w * .34, hgt * .56 / ny * .34
        pts = np.array([(x * gw, cy + y * gh) for x in (-1, 0, 1) for y in (-1, 0, 1)]); path = [R_.integers(9)]
        for _ in range(3):
            near = [q for q in range(9) if q not in path and np.abs(pts[q] - pts[path[-1]])[0] <= gw * 1.01 and np.abs(pts[q] - pts[path[-1]])[1] <= gh * 1.01]
            if not near: break
            path.append(near[R_.integers(len(near))])
        glyphs += [(pts[path[q]], pts[path[q + 1]]) for q in range(len(path) - 1)]
    MONO.append((np.asarray(c, float), R, hgt, w, dp, glyphs))
CV = V(0, 1.72, -.66)
for ang_, dist, hgt, w, brk in ((3, 1.24, 1.50, .270, True), (37, 1.14, .94, .175, False), (-35, 1.16, 1.02, .185, True), (64, 1.18, .50, .115, True), (-62, 1.14, .42, .105, False), (84, 1.20, .36, .090, True), (-86, 1.20, .50, .105, True)):
    t = np.radians(ang_); c = CV + V(np.sin(t) * dist, np.cos(t) * dist * .92, -.10 - .10 * np.cos(t) + R_.uniform(-.05, .05))
    monolith(c, -ang_ * .62 + R_.uniform(-7, 7), -8 + R_.uniform(-5, 5), hgt, w, w * .52, brk)
for x_, y_, r in ((-.60, 1.00, .075), (.80, .86, .055)):
    blob(CV + V(x_, y_, -.05), [r, r * 1.5, r], 'halo', M_MONO, n=9, sub=0, s=.5, sq=1.)
K.say('monoliths')
def leaf_at(p, r, bone, mirror=False, s=None):
    d = R_.normal(size=(4, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); v = p + d * r * V(1, .65, 1); f = np.array([[0, 1, 2], [0, 3, 1], [0, 2, 3], [1, 3, 2]]); f = outward(v, f); K.parts.append(((v, f, np.full(len(v), R_.uniform(0, 1) if s is None else s)), M_LEAF, bone, mirror))
def clump(c, r, n, bone, size=.030, mirror=False, flat=.55):
    for i in range(int(n * .45)):
        d = unit(R_.normal(size=3)); d[1] *= flat; leaf_at(c + d * r * R_.uniform(.45, 1.), size * 1.4 * R_.uniform(.7, 1.3), bone, mirror, np.clip(.5 + d[1], 0, 1))
def vine(a_, drop, bone, mirror=False, r=.008, out_=(0, 0, .03), leaves=True):
    a_ = np.asarray(a_, float); o = np.asarray(out_, float); pts = [a_, a_ + o + V(0, -drop * .25, 0), a_ + o * 1.6 + V(R_.uniform(-.03, .03), -drop * .65, R_.uniform(-.02, .02)), a_ + o * 1.2 + V(R_.uniform(-.04, .04), -drop, 0)]
    tube(pts, [r, r * .9, r * .65, r * .2], bone, M_BARK, mirror, n=10, seg=4, s_=False)
    if leaves:
        for q in catmull(pts, int(drop / .050) + 3)[1:]: leaf_at(q + R_.normal(size=3) * .014, .030 * R_.uniform(.7, 1.3), bone, mirror)
# ================================================================ the ruin it carries
def block(c, w, h, d, bone, yaw=0, roll=0, pitch=0, amp=.004, chip=.014, mat=M_SKULL, s=.15):
    R = rot(pitch, yaw, roll); return rock([np.asarray(c, float) + R @ V(x * w / 2 * R_.uniform(.9, 1.05), y * h / 2, z * d / 2 * R_.uniform(.9, 1.05)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], bone, mat, bev=.014, s=s)
def column(base, h, r, bone, drums, lean=(0, 0)):
    y = 0.
    for i in range(drums):
        hh = h / drums; c = np.asarray(base, float) + V(lean[0] * y, y + hh / 2, lean[1] * y); ang_ = np.arange(8) * .785 + R_.uniform(0, .5); rr = r * (1 - .10 * i / drums) * R_.uniform(.92, 1.06)
        rock([c + V(np.cos(a) * rr, yy * (hh * .46), np.sin(a) * rr) for a in ang_ for yy in (-1, 1)], bone, M_SKULL, bev=.014, s=.15); y += hh
    return np.asarray(base, float) + V(lean[0] * h, h, lean[1] * h)
top_at = lambda x, z: K.top(V(x, 1.5, z), V(0, 1, 0), 1.0)
base = top_at(-.10, -.26) + V(0, -.02, 0); Q = 1.55
_bl, _co = block, column
def block(c, w, h, d, *a_, **k): return _bl(base + (np.asarray(c, float) - base) * Q, w * Q, h * Q, d * Q, *a_, **k)
def column(c, h, r, bone, drums, lean=(0, 0)):
    t = _co(base + (np.asarray(c, float) - base) * Q, h * Q, r * Q, bone, drums, lean); return base + (t - base) / Q
block(base + V(0, .03, 0), .56, .09, .30, 'chest', 0, 0, -12, s=.1); block(base + V(.02, .10, -.01), .46, .06, .24, 'chest', 3, -2, -10)
pa = column(base + V(-.22, .10, -.02), .46, .052, 'chest', 5, (-.02, -.05)); pb = column(base + V(.05, .10, -.06), .46, .050, 'chest', 5, (.01, -.05))
block(pa + V(0, .025, 0), .15, .05, .14, 'chest'); block(pb + V(0, .025, 0), .14, .05, .13, 'chest', 6, 3)
for i, (ang_, x_, y_) in enumerate(((58, -.19, .075), (90, -.085, .115), (118, .02, .085))):   # what is left of the arch
    block(lerp(pa, pb, .5) + V(x_ + .085, y_, 0), .115, .065, .11, 'chest', 0, 90 - ang_)
pc = column(base + V(.24, .08, .01), .17, .050, 'chest', 2, (.07, -.02))
block(base + V(.36, .10, .06), .30, .085, .085, 'chest', 25, -48, 10); block(base + V(.30, .05, .14), .11, .08, .09, 'chest', 40, 20, 30)
column(base + V(-.34, .02, .10), .16, .040, 'chest', 2, (-.2, .1))
for dx, dz, s_ in ((.16, .10, .08), (-.10, .14, .06), (-.02, -.14, .08), (-.30, -.14, .075), (.40, -.08, .055), (.46, .06, .04)):
    block(base + V(dx, s_ * .25 + .03, dz), s_, s_ * .65, s_ * .8, 'chest', R_.uniform(0, 90), R_.uniform(-25, 25), R_.uniform(-25, 25))
for q_c in (pa + V(0, .06, 0), pb + V(0, .06, 0), pc + V(0, .03, 0), base + V(0, .13, .12), base + V(-.26, .12, .02)):
    clump(q_c, .060, 30, 'chest', .019, False, .35) 
vine(base + (pa - base) * Q + V(.02, .03, .07), .46, 'chest', False, .006); vine(base + (pb - base) * Q + V(.05, .02, .07), .30, 'chest', False, .005); vine(base + V(-.30, .12, .20), .42, 'chest', False, .007); vine(base + V(.22, .10, .22), .30, 'chest', False, .007)
# ================================================================ life: moss, tiny trees, hanging vines
def tree(base, h, bone, lean=(.1, 0, 0), mirror=False, pine=False):
    base = np.asarray(base, float); l = np.asarray(lean, float); m = base + V(0, h * .45, 0) + l * h * .1; top = base + V(0, h, 0) + l * h * .35
    tube([base - V(0, .04, 0), m, top], [h * .075, h * .048, h * .016], bone, M_BARK, mirror, n=10, seg=7)
    if pine:
        for i in range(5): t = i / 5; clump(lerp(m, top + V(0, .02, 0), t), h * .24 * (1 - t * .75), int(26 - i * 3), bone, h * .075, mirror, .25)
    else:
        for d_ in ((-.42, .02, .05), (.40, -.10, -.08), (.02, .24, 0)):
            e = top + V(*d_) * h * .75; tube([m + V(0, h * .12, 0), lerp(m, e, .6) + V(0, h * .08, 0), e], [h * .03, h * .02, h * .008], bone, M_BARK, mirror, n=8, seg=5); clump(e, h * .24, 36, bone, h * .068, mirror)
tree(top_at(-.06, -.46) - V(0, .01, 0), .60, 'chest', (-.2, 0, -.3))
tree(top_at(.33, -.30) - V(0, .02, 0), .40, 'chest', (.35, 0, -.1), pine=True)
tree(top_at(-.40, -.20) - V(0, .02, 0), .32, 'chest', (-.4, 0, -.1), pine=True)
p = top_at(.80, -.06); tree(p - V(0, .03, 0), .34, 'faR', (.35, 0, -.2), pine=True)
p = top_at(.67, -.17); tree(p - V(0, .02, 0), .23, 'faR', (-.1, 0, -.2), pine=True)
for i in range(34):
    x = R_.uniform(-.45, .45); z = R_.uniform(-.55, -.12); p = top_at(x, z); clump(p + V(0, .012, 0), .055, 14, 'chest', .017, False, .3)
for x, z in ((.55, -.05), (.72, .12), (.86, -.08), (.62, -.22)):
    p = top_at(x, z); clump(p, .07, 26, 'faR', .018, True, .3)
for dr, ln in (((1, .25, .5), .38), ((1, .15, -.25), .50), ((.8, .1, .75), .24), ((.7, .35, -.7), .42)):
    p, n = K.on(SH + V(.04, 0, 0), dr, 1.2); vine(p + n * .075, ln, 'faR', False if dr[2] > .6 else True, .009, n * .05)
for x, ln in ((-.40, .34), (-.12, .5), (.30, .28), (.46, .4)):
    p, n = K.on(V(x, 1.75, -.15), (0, .1, -1), 1.0); vine(p + n * .05, ln, 'chest', False, .009, n * .06)
p, n = K.on(lerp(EL, WR, .35), (1, 0, .25)); vine(p + n * .07, .24, 'fbR', True, .007, n * .03)
def beard(p0, p1, n, drop, bone, mirror=False, out_=(0, 0, .02)):
    for i in range(n):
        t = (i + R_.uniform(.1, .9)) / n; q = lerp(np.asarray(p0, float), np.asarray(p1, float), t); ln = drop * R_.uniform(.35, 1.) * (.55 + .45 * np.sin(np.pi * t))
        pts = [q, q + V(R_.uniform(-.012, .012), -ln * .5, R_.uniform(-.012, .012)) + V(*out_), q + V(R_.uniform(-.025, .025), -ln, R_.uniform(-.02, .02)) + V(*out_)]
        tube(pts, [.009, .006, .0015], bone, M_LEAF, mirror, n=6, seg=4, ang=100.)
        for z_ in catmull(pts, max(3, int(ln / .055)))[1:]: leaf_at(z_ + R_.normal(size=3) * .012, .027 * R_.uniform(.7, 1.3), bone, mirror, R_.uniform(.2, .8))
def under_skin(o, d, off=.07):
    p, n = K.on(o, d, 1.2); return p + n * off
beard(under_skin(SH, (1, -.15, .65), .09), under_skin(SH, (1, -.2, -.35), .09), 17, .46, 'faR', True, (.03, 0, 0))          # shoulder curtain
beard(under_skin(EL, (.6, -.2, -1), .08), under_skin(EL + V(0, -.06, 0), (1, -.3, -.2), .08), 9, .30, 'fbR', True)             # elbow
beard(hd(.02, -.43, .64), hd(.13, -.37, .50), 8, .22, 'jaw', True)                                                              # chin roots
beard(hd(.17, -.32, .32), hd(.24, -.28, .14), 7, .26, 'jaw', True)
beard(hd(.62, .10, -.08), hd(.90, .14, -.02), 6, .20, 'head', True, (0, 0, 0))                                                 # moss off the horns
beard(under_skin(V(0, 1.2, -.5), (1, .2, 0), .05), under_skin(V(0, 1.2, -.3), (1, .3, 0), .05), 6, .22, 'spine', True)
def blade_leaf(p, d, side, L_, w, bone, mirror, t_):
    up = unit(np.cross(side, d)); v = np.array([p, p + d * L_ * .45 + side * w * 1.25, p + d * L_, p + d * L_ * .45 - side * w * 1.25 + up * w * .6]); f = outward(v, np.array([[0, 1, 2], [0, 3, 1], [0, 2, 3], [1, 3, 2]])); K.parts.append(((v, f, np.full(4, t_)), M_LEAF, bone, mirror))
def fern(base, d, L_, bone, mirror=False, droop=.55):
    base = np.asarray(base, float); d = unit(d); h_ = unit(np.cross(d, V(0, 1, 0)) if abs(d[1]) < .95 else V(1, 0, 0))
    pts = [base, base + d * L_ * .4 + V(0, L_ * .12, 0), base + d * L_ * .75 + V(0, L_ * (.10 - droop * .25), 0), base + d * L_ + V(0, -L_ * droop * .5, 0)]
    tube(pts, [.007, .005, .003, .001], bone, M_BARK, mirror, n=10, seg=4, ang=100., s_=False); C = catmull(pts, 11)
    for i in range(1, 10, 2):
        t = i / 10; fw = unit(C[i + 1] - C[i]); ln = L_ * .36 * (1 - .7 * t) + .018
        for sg in (-1, 1): blade_leaf(C[i], unit(fw * .55 + h_ * sg - V(0, .22, 0)), fw, ln, ln * .22, bone, mirror, .35 + .6 * t)
def tuft_of_ferns(o, d, bone, n=5, L_=.20, mirror=False):
    p, nn_ = K.on(o, d, 1.3); p = p + nn_ * .055
    for i in range(n):
        u = unit(nn_ + R_.normal(size=3) * .85 + V(0, .35, 0)); fern(p, u, L_ * R_.uniform(.65, 1.2), bone, mirror)
for o, d, bone, n, ln, mir in ((SH, (.35, 1, .35), 'faR', 6, .24, False), (SH * V(-1, 1, 1), (-.8, .9, .2), 'faL', 5, .22, False), (SH, (.8, .6, -.6), 'faR', 4, .20, True),
        (V(.16, 1.7, 0), (.1, 1, .45), 'chest', 6, .22, True), (V(0, 1.6, -.35), (0, .5, -1), 'chest', 7, .28, False), (lerp(EL, WR, .25), (.6, .5, -.6), 'fbR', 4, .18, True), (V(0, 1.1, -.55), (.6, 1, -.3), 'hips', 4, .16, True)):
    tuft_of_ferns(o, d, bone, n, ln, mir)
for q_c in (pa + V(-.04, -.16, .05), base + V(.20, .12, .18)):
    for i in range(5): fern(q_c, unit(R_.normal(size=3) + V(0, .5, .8)), .20, 'chest')
def root(path, r0, bone, mirror=False, lift=.055, hang=0.):
    pts = K.proj(catmull([np.asarray(q, float) for q in path], 9), lift); pts = pts + R_.normal(size=pts.shape) * .014
    if hang: pts = np.vstack([pts, pts[-1] + V(.02, -hang * .5, .02), pts[-1] + V(-.01, -hang, .01)])
    tube(pts, [r0, r0 * .8, r0 * .55, r0 * .12], bone, M_BARK, mirror, n=22, seg=5, amp=.004, ang=100., s_=False)
    for i in (3, 6): tube([pts[i], pts[i] + V(R_.uniform(-.08, .08), -.09, R_.uniform(-.05, .08)), pts[i] + V(R_.uniform(-.1, .1), -.22, R_.uniform(-.05, .08))], [r0 * .4, r0 * .25, .001], bone, M_BARK, mirror, n=6, seg=4, ang=100., s_=False)
for path, r0, bone, mir, hg in (([(.30, 2.05, -.1), (.62, 2.02, .12), (.95, 1.75, .22), (1.0, 1.45, .25)], .030, 'faR', False, .30), ([(.35, 2.0, -.3), (.75, 1.95, -.28), (1.05, 1.6, -.15), (1.0, 1.3, -.05)], .022, 'faR', True, .25),
        ([(0, 2.1, -.28), (.22, 2.08, .02), (.40, 1.88, .30), (.44, 1.62, .42)], .026, 'chest', True, .28), ([(.95, 1.15, -.1), (1.08, .95, .10), (1.02, .75, .34)], .018, 'fbR', True, .16)):
    root(path, r0, bone, mir, .07, hg)
for o, d in ((SH, (1, -.1, .15)), (V(.3, 1.9, .05), (.2, .4, 1))):
    p, nn_ = K.on(o, d, 1.3); beard(p + nn_ * .08 + V(0, .02, -.08), p + nn_ * .08 + V(0, .02, .10), 7, .34, 'faR' if d[0] > .5 else 'chest', True, nn_ * .03)
K.say('life')
# ================================================================ paint
q_ = lambda P: np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1)
EM = X('#19e07a'); EMH = X('#9dffc4'); EMD = X('#067a45')
def heat(P):  # light from the core: brightest at the chest, gone by the hands
    d = np.linalg.norm((P - CORE) * V(1, 1.05, .9), axis=1); return np.clip(np.exp(-(d / .52) ** 2) + .50 * np.exp(-(d / 1.15) ** 2), 0, 1)
def veins(P, f, w):
    wob = np.stack([noise3(P + o, f * .6, 2) for o in (0., 4.1, 9.7)], 1) - .5; v = np.abs(noise3(P + wob * .35 / f * 3, f, 2) - .5); return smooth(w, w * .25, v)
JOINTS = [(EL, .24), (KN, .18), (WR, .17), (V(.46, 1.30, .08), .28), (HK, .14), (V(.12, 1.42, .50), .20), (V(.30, 1.02, -.46), .20)]
def skin_paint(P, N):
    n1, n2, n3 = noise3(P, 3.5, 3), noise3(P, 38., 3), noise3(P, 11., 3); q = np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1)
    d, ix = PT.query(P, k=2, workers=-1); plated = smooth(.26, .14, d[:, 0]); gap = smooth(.050, .006, d[:, 1] - d[:, 0]) * plated
    # folds gather round every joint; long wrinkles elsewhere
    fold = np.zeros(len(P))
    for c_, r_ in JOINTS:
        dv = q - c_; rr = np.linalg.norm(dv, axis=1); ph = (dv @ unit(V(.25, 1, .35))) * 120 + (n3 - .5) * 9; fold = np.maximum(fold, smooth(.45, .95, np.sin(ph)) * smooth(r_, r_ * .35, rr))
    throat = smooth(.30, .10, np.abs(q[:, 0])) * smooth(.20, .40, q[:, 2]) * smooth(1.75, 1.55, q[:, 1]); fold = np.maximum(fold, smooth(.5, .95, np.sin(q[:, 1] * 95 + q[:, 2] * 40 + (n3 - .5) * 8)) * throat)
    wr = veins(P * V(1, 2.6, 1) + 2, 8., .035) * (1 - plated); fine = veins(P + 5, 24., .05) * (1 - plated)
    c = mix(X('#26272a'), X('#57534e'), smooth(.32, .72, n1)); c = mix(c, X('#44322e'), smooth(.45, .75, noise3(P + 6, 6., 3)) * .7); c = mix(c, X('#5d5a50'), smooth(.55, .8, n3) * smooth(-.2, .6, N[:, 1]) * .5)
    c = c * (.82 + .36 * noise3(P, 62., 2))[:, None]
    c = mix(c, X('#2a100e'), np.clip(fold * .8 + wr * .5, 0, 1)); c = mix(c, X('#0c0909'), fine * .4)
    c = mix(c, X('#141519'), plated * .8)
    h = heat(P) * smooth(.20, .42, np.linalg.norm(P - HC, axis=1))
    dv = (P - CORE) * V(1, 1, .7); rr = np.linalg.norm(dv, axis=1); th_ = np.arctan2(dv[:, 1], np.abs(dv[:, 0])) + (noise3(P, 7., 3) - .5) * 1.5 + (noise3(P, 21., 2) - .5) * .5
    ray = np.abs(((th_ * 2.55 + .3) % 1.) - .5); ray = smooth(.085, .014, ray * np.clip(rr * 2.2, .25, 1.2)) * smooth(.80, .18, rr + (n1 - .5) * .3)
    g = np.clip(np.maximum(gap * np.clip(h * 1.5 - .72, 0, 1) * 1.4, ray * (.20 + .9 * smooth(.58, .1, rr))), 0, 1)
    cav = np.linalg.norm((P - CORE) / V(.17, .25, .26), axis=1); g = np.maximum(g, smooth(1.15, .45, cav) * (.40 + .6 * n3))
    warm = np.clip(h * 1.1 - .2, 0, 1) * (1 - plated); c = mix(c, X('#123b27'), warm * .35)
    col = mix(c, EMD, smooth(.0, .5, g)); col = mix(col, EM, smooth(.45, .9, g)); col = mix(col, EMH, smooth(.88, 1.05, g) * h)
    relief = (n2 - .5) * .004 + (noise3(P, 85., 2) - .5) * .003 - gap * .010 - fold * .012 - wr * .006 - fine * .002
    return col, relief, np.clip(.74 + (n2 - .5) * .3 - g * .3 + fold * .1, .2, .95), col * (smooth(.08, .9, g) * .95)[:, None]
def stone(P, N, ed, base_lo, base_hi, s, moss=1., edge_c='#77756f', strata=0.):
    n1, n2, n3 = noise3(P, 5., 4), noise3(P, 55., 3), noise3(P, 17., 3)
    c = mix(X(base_lo), X(base_hi), np.clip(smooth(.30, .70, n1) * .75 + (s - .5) * .35 + .12, 0, 1))
    c = c * (.87 + .28 * n3)[:, None]; c = mix(c, c * .55, smooth(.62, .72, noise3(P + 2, 34., 2)) * .8)
    if strata: st_ = np.sin((P[:, 1] + (n1 - .5) * .10 + P[:, 2] * .2) * 62); c = c * (1 - .16 * strata * smooth(.45, .95, st_))[:, None]
    wear = smooth(.014, .002, ed + (n2 - .5) * .018); c = mix(c, X(edge_c), wear * (.30 + .5 * smooth(.4, .65, n3)))
    c = mix(c, X('#453a2c'), smooth(.55, .75, noise3(P + 12, 7., 3)) * .25); c = mix(c, c * .5, smooth(.1, -.7, N[:, 1]) * .6)
    lich = smooth(.63, .70, noise3(P + 8, 13., 4)) * smooth(-.2, .5, N[:, 1]); c = mix(c, X('#7d8674'), lich * .25 * moss)
    ms = smooth(.66, .96, N[:, 1] + (n1 - .5) * 1.1 + (n3 - .5) * .6 + (n2 - .5) * .35) * moss
    mc = mix(X('#1f2c0c'), X('#5a6c1e'), smooth(.35, .7, n2 * .6 + n3 * .4)); mc = mix(mc, X('#6b6026'), smooth(.62, .75, noise3(P + 1, 23., 2)) * .6)
    c = mix(c, mc, ms)
    ck = veins(P + 3, 6.5, .016) * smooth(.45, .60, noise3(P + 9, 3., 2)) * (1 - ms)
    c = mix(c, X('#050608'), ck * .8)
    relief = (n3 - .5) * .006 + (n2 - .5) * .0035 - ck * .006 + ms * n2 * .006
    return c, relief, np.clip(.78 + (n2 - .5) * .3 + ms * .2 - wear * .15, .3, .97), ck, ms
def hard_paint(k, P, s, N, ed):
    Z = np.zeros((len(P), 3)); n1, n2 = noise3(P, 9., 3), noise3(P, 60., 3); h = heat(P)
    if k == M_PLATE:
        c, rl, ro, ck, ms = stone(P, N, ed, '#222429', '#434240', s, 1., '#77716a')
        g = ck * np.clip(h * 1.5 - .5, 0, 1) * .9
        c = c * (1 - .42 * np.exp(-(np.linalg.norm(P - HC - V(0, .05, -.30), axis=1) / .52) ** 4))[:, None]
        tc = CORE - P; up = np.clip((tc / (np.linalg.norm(tc, axis=1, keepdims=True) + 1e-9) * N).sum(1), 0, 1)
        sp = np.exp(-(np.linalg.norm(tc, axis=1) / .36) ** 2) * (.25 + up)
        c = mix(c, EM, g); return c, rl, ro, EM * (g * .8 + sp * .16)[:, None]
    if k == M_SKULL:
        hq = (q_(P) - HC) / H; face = (np.linalg.norm(hq * V(1, 1, .8), axis=1) < .60)
        c, rl, ro, ck, ms = stone(P, N, ed, '#57534a', '#aaa18d', s, .22, '#e6ddc2', .7); ck2 = veins(P + 11, 11., .022) * smooth(.4, .6, noise3(P, 6., 2)); c = mix(c, X('#14130f'), ck2 * .7); c = c * (.72 + .5 * smooth(.35, .65, noise3(P + 4, 8., 4)))[:, None]; rl = rl - ck2 * .005
        g = ck * (.35 * (~face) * np.clip(h, 0, 1))
        x, y, z = hq[:, 0], hq[:, 1], hq[:, 2]; front = face & (z > .0)
        def seg(a_, b_, w):
            a_, b_ = np.array(a_), np.array(b_); pp = np.c_[x, y]; d_ = b_ - a_; t = np.clip(((pp - a_) @ d_) / (d_ @ d_), 0, 1); return smooth(w, w * .5, np.linalg.norm(pp - a_ - t[:, None] * d_, axis=1) + (n2 - .5) * .003)
        rn = np.zeros(len(P))
        for a_, b_, w in (((0, .10), (0, .30), .010), ((0, .175), (.055, .225), .008), ((.055, .225), (.0, .275), .008)): rn = np.maximum(rn, seg(a_, b_, w) * front * (z > .25))
        c = mix(c, X('#101412'), smooth(.02, .3, rn) * smooth(.7, .3, rn) * .8); c = mix(c, EM, smooth(.35, .8, rn)); c = mix(c, EMH, smooth(.85, 1., rn) * .6); g = np.maximum(g, rn)
        c = mix(c, X('#08090b'), np.exp(-((x - .13) / .12) ** 2 - ((y - .035) / .07) ** 2) * front * .75 * (rn < .2))
        return c, rl - rn * .004, ro, EM * (g * .85)[:, None]
    if k == M_MONO:
        c, rl, ro, ck, ms = stone(P, N, ed, '#23262a', '#55544f', s, 1., '#a29d8c', 1.)
        rn = np.zeros(len(P)); halo = np.zeros(len(P))
        for c_, R, hg, w, dp, gl in MONO:
            lc = (P - c_) @ R; m_ = (np.abs(lc[:, 0]) < w * 1.5) & (np.abs(lc[:, 1]) < hg * .62) & (np.abs(lc[:, 2]) < dp * 1.8)
            if not m_.any(): continue
            pp = lc[m_, :2] + (np.c_[n1[m_], n2[m_]] - .5) * .006; dm = np.full(m_.sum(), 9.)
            for a_, b_ in gl: d_ = b_ - a_; t = np.clip(((pp - a_) @ d_) / (d_ @ d_ + 1e-12), 0, 1); dm = np.minimum(dm, np.linalg.norm(pp - a_ - t[:, None] * d_, axis=1))
            fz = smooth(.45, .8, np.abs((N[m_] @ R)[:, 2])); rn[m_] = np.maximum(rn[m_], smooth(.011, .005, dm) * fz); halo[m_] = np.maximum(halo[m_], smooth(.036, .006, dm) * fz)
        c = mix(c, X('#0b2016'), halo * .55); c = mix(c, EM, rn); c = mix(c, EMH, smooth(.8, 1., rn) * .45); g = np.maximum(rn, ck * .25)
        return c, rl - rn * .006, ro, EM * (g * .9 + halo * .10)[:, None]
    if k == M_HORN:
        n3 = noise3(P, 20., 3); t = np.clip(s + (n1 - .5) * .15, 0, 1); c = mix(X('#211d19'), X('#6b6050'), smooth(.0, .55, t)); c = mix(c, X('#d8ceae'), smooth(.55, .95, t)); c = c * (.78 + .44 * n3)[:, None]
        ring = np.sin(s * 17 * 6.283 + (n1 - .5) * 4); c = c * (1 - .35 * smooth(.6, 1., -ring) * smooth(.95, .5, s))[:, None]; fib = noise3(P * V(3, 3, 3), 14., 2); c = c * (.85 + .3 * fib)[:, None]
        vein = veins(P + 1, 8., .02) * smooth(.75, .2, s) * smooth(.45, .6, noise3(P, 4., 2)); band_ = smooth(.006, .002, np.abs(s - .27)) * .8
        g = vein * 0; c = mix(c, X('#0a0c0a'), vein * .5); c = mix(c, EM, g); return c, (n3 - .5) * .004 + (fib - .5) * .002 - vein * .003, np.clip(.45 - .25 * t + (n2 - .5) * .2, .12, .8), EM * (g * .7)[:, None]
    if k == M_TUSK:
        c = mix(X('#6e6248'), X('#e6dcbc'), smooth(.1, .9, s + (n1 - .5) * .4)); c = c * (.8 + .4 * noise3(P * V(2, 1, 2), 30., 3))[:, None]; ck = veins(P * V(3, .8, 3), 7., .03); c = mix(c, X('#2a2112'), ck * .75); c = mix(c, X('#3a3320'), smooth(.45, .05, s) * .6 + smooth(.6, .72, noise3(P, 40., 3)) * .5); ring = smooth(.7, 1., np.sin(s * 60 + n1 * 5)) * smooth(.6, .2, s); c = c * (1 - .3 * ring)[:, None]; return c, (n2 - .5) * .004 - ck * .004 - ring * .003, .45 + .25 * n1, Z
    if k == M_GLOW and (s < -1.5).any():
        wetm = s < -1.5
    else: wetm = np.zeros(len(P), bool)
    if k == M_GLOW:
        dim = s < 0; eye = s > 1.5; f = noise3(P, 26., 3)
        c = mix(EMD, EM, smooth(.3, .7, f)); c = mix(c, EMH, smooth(.55, .8, noise3(P, 14., 3)) * .8); hot = smooth(.14, .02, np.linalg.norm(P - CORE - V(0, 0, -.02), axis=1)); c = mix(c, X('#e9fff0'), hot * .8)
        e = c * (.55 + .5 * np.clip(s, 0, 1) + .2 * hot)[:, None]
        hq = (q_(P[eye]) - HC) / H; ht = np.exp(-(np.linalg.norm((hq[:, :2] - V(.135, .035)[:2] if False else hq[:, :2] - np.array([.125, .032])) / np.array([.06, .035]), axis=1)) ** 2); ec = mix(X('#0a8f4d'), X('#35f08c'), smooth(.0, .5, ht)); ec = mix(ec, X('#e4ffd8'), smooth(.55, .95, ht)); c[eye] = ec; e[eye] = ec * (.75 + .4 * ht)[:, None]
        c[dim] = X('#021a0f'); e[dim] = X('#0c9a55') * .10
        ro_ = np.full(len(P), .15); rl = Z[:, 0].copy()
        if wetm.any():
            pore = noise3(P, 90., 2); gum = s < -2.5; wc = mix(X('#0e0d0c'), X('#2b2624'), smooth(.35, .7, noise3(P, 30., 3))); wc[gum] = mix(X('#120b0b'), X('#2c1a1a'), smooth(.3, .7, noise3(P, 26., 3)))[gum]
            c[wetm] = wc[wetm]; e[wetm] = 0.; ro_[wetm] = (.42 + .3 * smooth(.45, .7, pore))[wetm]; rl[wetm] = ((pore - .5) * .006)[wetm]
        return c, rl, ro_, e
    if k == M_LEAF:
        c = mix(X('#16300d'), X('#4f7a1c'), smooth(.1, .8, s)); c = mix(c, X('#96a830'), smooth(.7, 1., noise3(P, 9., 2))); return c * (.75 + .5 * n2)[:, None], Z[:, 0], np.full(len(P), .65), c * .03
    if k == M_DARK:
        if (s > 1.5).all():
            cr = veins(P * V(1, 3, 1), 30., .05); c = mix(X('#241c19'), X('#514239'), smooth(.3, .7, noise3(P, 24., 3))); c = mix(c, X('#160c0b'), cr * .7); return c, (n2 - .5) * .003 - cr * .004, np.full(len(P), .62), Z
        lid = s > 1.5
        c = mix(X('#07080a'), X('#2a2824'), np.clip(s, 0, 1) * smooth(.3, .7, n1)); c = mix(c, X('#6b675e'), smooth(.008, .001, ed) * np.clip(s, 0, 1)); c[lid] = mix(X('#241c19'), X('#514239'), smooth(.3, .7, noise3(P, 24., 3)))[lid]; return c, (n2 - .5) * .002, np.where(lid, .62, .5), Z
    c = mix(X('#1c130c'), X('#4c3a26'), smooth(.3, .7, noise3(P * V(3, .6, 3), 22., 3))); c = mix(c, X('#3a5516'), smooth(.55, .7, n1) * .7); return c, (n2 - .5) * .003, np.full(len(P), .8), Z
L.finish(out, skin_paint, hard_paint, None, None, tex, res=.0125, tris=15000)
