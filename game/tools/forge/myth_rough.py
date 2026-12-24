"""Free clay for rough bodies: nothing is mirrored unless asked, one closed skin, chunky locks, and openings that hold a real land with depth. For sheets of rough forms, not for finals."""
import os
import myth_form_kit as mf
from myth_form_kit import *
from skimage.measure import marching_cubes
def frame(fwd, up=(0, 1, 0)): f = unit(V(*fwd)); r = unit(np.cross(V(*up), f)); return np.stack([r, np.cross(f, r), f], 1)      # columns: right, up, forward
class Clay:
    def __init__(s, res): s.res, s.p = res, []; s.o, s.R, s.s, s.t = V(0, 0, 0), np.eye(3), 1., .62
    def at(s, o=(0, 0, 0), R=None, size=1.): s.o, s.R, s.s = V(*o), np.eye(3) if R is None else R, size; return s
    def tone(s, t): s.t = t; return s
    def w(s, P): return s.o + (np.atleast_2d(np.array(P, float)) * s.s) @ s.R.T
    def chain(s, P, r, k=.3, m=False, flat=1., nrm=None, n=None, cut=False):
        P = np.array(P, float)
        for q in ((V(1, 1, 1), V(-1, 1, 1)) if m else (V(1, 1, 1),)):
            C = s.w(P * q); n_ = n or max(8, 5 * len(P)); C = catmull(C, n_) if len(C) > 2 else np.linspace(C[0], C[-1], n_); R = np.interp(np.linspace(0, 1, n_), np.linspace(0, 1, len(r)), r) * s.s; N = None if nrm is None else unit(s.R @ (V(*nrm) * q)); s.p.append(('c', C, R, k * s.s, flat, N, s.t, cut))
        return s
    def ell(s, c, r, k=.3, m=False, rot_=None, cut=False):
        for q in ((V(1, 1, 1), V(-1, 1, 1)) if m else (V(1, 1, 1),)):
            M = np.eye(3) if rot_ is None else rot_; F = np.diag(q); s.p.append(('e', s.w(V(*c) * q)[0], V(*r) * s.s, k * s.s, s.R @ F @ M @ F, None, s.t, cut))
        return s
    def lock(s, p, d, out, L_, w, curl=.35, sag=.25, m=False, k=.10, flat=.45):      # one thick leaf of mane: rooted in the skin, lifts, falls, ends in a point
        p, d, out = V(*p), unit(V(*d)), unit(V(*out)); u = np.linspace(0, 1, 7)[:, None]; sd = np.cross(d, out); sw = np.sin(p @ V(3.1, 5.3, 2.7)) * .16; C = p - out * w * .4 + d * L_ * u + out * (L_ * curl * np.sin(np.pi * u * .85)) - V(0, 1, 0) * (sag * L_ * u ** 2) + sd * (L_ * sw * np.sin(TAU * u * .8)); s.chain(C, np.array([.60, .98, .95, .76, .52, .28, .03]) * w, k / s.s if s.s != 1 else k, m, flat, out, 12); C2 = p - out * w * .3 + d * L_ * .72 * u + out * (L_ * curl * 1.25 * np.sin(np.pi * u * .8)) - V(0, 1, 0) * (sag * L_ * .6 * u ** 2) + sd * (w * .75 * np.sign(sw + 1e-6) * u ** .6); return s.chain(C2, np.array([.40, .62, .60, .46, .30, .16, .03]) * w, k / s.s if s.s != 1 else k, m, flat, out, 10)
    def field(s):
        lo, hi = [], []
        for q in s.p:
            if q[0] == 'c': lo.append((q[1] - q[2][:, None]).min(0) - q[3]); hi.append((q[1] + q[2][:, None]).max(0) + q[3])
            else: r = q[2].max() + q[3]; lo.append(q[1] - r); hi.append(q[1] + r)
        s.lo = np.min(lo, 0) - 4 * s.res; n = np.ceil((np.max(hi, 0) + 4 * s.res - s.lo) / s.res).astype(int); F = np.full(n, 1.5, np.float32); T = np.full(n, .62, np.float32)
        for (ty, a, b_, k, e, N, t, cut), l, h_ in sorted(zip(s.p, lo, hi), key=lambda z: z[0][7]):
            i0 = np.maximum(((l - s.lo) / s.res).astype(int) - 2, 0); i1 = np.minimum(((h_ - s.lo) / s.res).astype(int) + 3, n); sl = tuple(slice(x, y) for x, y in zip(i0, i1)); g = np.stack(np.meshgrid(*[s.lo[j] + s.res * np.arange(i0[j], i1[j]) for j in range(3)], indexing='ij'), -1).astype(np.float32)
            if ty == 'c':
                d = np.full(g.shape[:3], 9e9, np.float32)
                for j in range(len(a) - 1):
                    A, D = a[j], a[j + 1] - a[j]; v = g - A.astype(np.float32); h = np.clip(v @ D.astype(np.float32) / max(1e-9, D @ D), 0, 1); v = v - h[..., None] * D.astype(np.float32); rr = b_[j] + (b_[j + 1] - b_[j]) * h
                    if N is None: d = np.minimum(d, np.sqrt((v * v).sum(-1)) - rr)
                    else: x = v @ N.astype(np.float32); y2 = (v * v).sum(-1) - x * x; d = np.minimum(d, (np.sqrt(np.maximum(y2, 0) + (x / e) ** 2) - rr) * (.5 + .5 * e))
            else: q = ((g - a.astype(np.float32)) @ e.astype(np.float32)); k0 = np.sqrt(((q / b_) ** 2).sum(-1)); k1 = np.sqrt(((q / b_ ** 2) ** 2).sum(-1)) + 1e-6; d = k0 * (k0 - 1) / k1
            f = F[sl]
            if cut: hh = np.maximum(k - np.abs(-d - f), 0) / k; F[sl] = np.maximum(f, -d) + hh * hh * k * .25; T[sl] = np.where(d < s.res * 1.5, .22, T[sl])
            else: hh = np.maximum(k - np.abs(d - f), 0) / k; T[sl] = np.where(d < f, t, T[sl]); F[sl] = np.minimum(f, d) - hh * hh * k * .25
        s.F, s.T = F, T; return s
    def mesh(s):
        from scipy.ndimage import map_coordinates, gaussian_filter
        s.field(); v, f, _, _ = marching_cubes(s.F, 0., gradient_direction='ascent'); at = lambda A, p: map_coordinates(A, p.T, order=1, mode='nearest'); g = np.stack([at(np.gradient(s.F, axis=j), v) for j in range(3)], 1); N = unit3(g); ao = np.ones(len(v))
        for h_, w_ in ((.5, .35), (1.3, .35)): ao -= w_ * np.clip(1 - at(s.F, v + N * h_ / s.res) / h_, 0, 1)
        t = at(gaussian_filter(s.T, .8), v); return v * s.res + s.lo, f, N, ao, t
SPILL = []      # (middle, normal, reach, day?)
def spill(P, N):
    a = np.zeros(len(P))
    for c, n, r, day in SPILL: d = c + n * r * .12 - P; l = np.linalg.norm(d, axis=1); k = np.clip(np.einsum('ij,ij->i', N, d) / (l + 1e-6) * .8 + .25, 0, 1) * np.exp(-(l / r) ** 2) * smooth(-.15 * r, .1 * r, (P - c) @ n); a += k * (1 if day else -1) * 1.15
    return np.clip(a, -1, 1)
def greyp(t, q, P):
    s_, g = t * 2 - 1, (q * .5 + .5); c = (np.array([.62, .60, .59]) * (g ** 1.35)[:, None]); d, n = np.clip(s_, 0, 1), np.clip(-s_, 0, 1); dc, nc = X('#ffc27a'), X('#5f8cff'); return mix(mix(c, c * .5 + dc * .45, d), c * .5 + nc * .40, n), 1., dc * d[:, None] * .28 + nc * n[:, None] * .34
def put(K, clay, name='solid', bone='body'):
    v, f, N, ao, t = clay.mesh(); K.W.blobs(v, f[:, ::1], np.c_[(spill(v, N) + 1) / 2 * .98 + .01, np.clip(t * ao, .02, .98)], greyp, bone, name, 220); print(name, len(f))
# ------------------------------------------------ the head: one noble skull for all three. z forward, one unit from nape to nose
def head(K, C, B, o, R, S, horn=1., jaw=0., tuft=True, hs=None):
    C.at(o, R, S).tone(.62)
    C.ell((0, .07, -.02), (.165, .150, .23), .08).chain([(0, .12, .06), (0, .085, .28), (0, .040, .54), (0, .008, .74)], [.120, .094, .074, .056], .07)
    C.ell((.036, -.006, .66), (.052, .050, .125), .04, True).chain([(.035, .125, .33), (.105, .155, .20), (.160, .175, .02)], [.022, .040, .040], .03, True)      # muzzle, one calm brow that climbs to the horn
    C.ell((.095, -.055, .0), (.085, .125, .155), .07, True).chain([(.060, .020, .36), (.120, .010, .18), (.150, .030, .02)], [.028, .042, .045], .05, True)
    C.chain([(0, -.086 - .3 * jaw, .70), (.024, -.110 - .2 * jaw, .48), (.078, -.125, .10)], [.040, .047, .066], .025, True)
    C.tone(.3).chain([(0, -.044, .82), (.056, -.050, .72), (.074, -.060, .52), (.098, -.070, .33), (.112, -.092, .25)], [.008, .010, .011, .010, .004], .010, True, cut=True); C.ell((.056, .030, .752), (.006, .009, .030), .010, True, rot(0, 24), True); C.ell((.128, .078, .190), (.030, .036, .058), .02, True, rot(0, -24), True); C.tone(.62)
    C.chain([(.082, .098, .282), (.140, .110, .208), (.160, .086, .112)], [.017, .023, .014], .02, True).ell((.146, .096, .088), (.020, .026, .036), .02, True, None, True).chain([(.138, .124, .130), (.160, .122, .080), (.158, .100, .040)], [.010, .012, .008], .015, True).chain([(.096, .046, .270), (.134, .036, .195), (.152, .070, .112)], [.010, .013, .010], .02, True)      # lids, nothing hanging below
    C.tone(.55).lock((.150, .09, -.10), (.72, .18, -.66), (.1, 1, .2), .30, .062, .10, .05, True, .02)      # ear
    B.at(o, R, S).tone(.93); H_ = horn
    B.chain([(.095, .165, .04), (.150, .30, -.09), (.150 + .11 * H_, .24 + .36 * H_, -.09 - .20 * H_), (.150 + .15 * H_, .24 + .68 * H_, -.09 - .20 * H_), (.150 + .07 * H_, .24 + .93 * H_, -.09 + .04 * H_)], [.058, .062, .050, .032, .003], .02, True, n=30) if hs is None else B.chain(hs, [.066, .066, .058, .046, .030, .003], .02, True, n=36)
    C.tone(.62).chain([(.105, .135, .16), tuple(V(*(hs or [(.095, .165, .04)])[0]) - V(0, .02, 0)), tuple(lerp(V(*(hs or [(.095, .165, .04)])[0]), V(*(hs or [0, (.150, .30, -.09)])[1]), .55))], [.040, .090, .058], .05, True); [C.lock((.02 * q, -.13, .60 - .09 * q), (0, -.8, -.55), (0, -.6, .8), .16 + .03 * q, .030, .1, .1, q > 0, .015) for q in range(3)]
    if tuft:
        C.tone(.48)
        for i, (x, y, z, L_) in enumerate(((0, .20, .02, .42), (.06, .19, -.06, .46), (.12, .13, -.16, .48), (.13, .02, -.18, .46), (.12, -.10, -.14, .42), (.06, -.16, -.02, .30))): C.lock((x, y, z), (x * 2.6, .25 if y > .1 else -.15, -1.), (x * 5, 1. if y > 0 else -.4, .2), L_, .075, .16, .22, x > 0, .03)
    for sg, c, lk, er in ((1, V(.104, .076, .188), V(.66, -.04, .75), .047), (-1, V(-.104, .076, .188), V(-.66, -.04, .75), .047), (1, V(.134, .094, .092), V(.86, 0, .52), .026), (-1, V(-.134, .094, .092), V(-.86, 0, .52), .026)):      # four eyes, calm and awake: dark, a grave iris, one small glint
        lk = unit(lk); v, f, uu = orb((0, 0, 0), 1., 24, 36); a = np.arccos(np.clip(unit3(v) @ lk, -1, 1)) / np.pi
        K.W.blobs(C.w(v * er + c), f, np.c_[a, .5 + 0 * a], lambda t, q, P: (ramp(['#0a090d', '#0a090d', '#a89c84', '#6e6454', '#16141a', '#16141a', '#16141a', '#16141a'], np.clip(np.interp(t, [0, .13, .16, .25, .28, 1], [0, .14, .29, .43, .57, 1]), 0, 1)), 1., np.zeros((len(t), 3)) + .03 * ((t > .15) & (t < .26))[:, None]), 'body', 'eyes', 24)
        g_ = c + unit(lk + V(-.25 * sg, .34, .1)) * er * .98; v, f, uu = orb((0, 0, 0), 1., 8, 10); K.W.blobs(C.w(v * er * .13 + g_), f, uu, lambda t, q, P: (np.ones((len(t), 3)), 1., np.ones((len(t), 3)) * .9), 'body', 'eyes', 8)
    C.at(); B.at()
def ruff(C, P, r, L_, w, n, m_, a0=-180, a1=180, lift=.35, up=(0, 1, 0), sag=.25, seed=1, back=1.):      # mane round a neck, every leaf over the next, flowing back towards the body
    rg = np.random.default_rng(seed); Q = catmull(np.array(P, float), 60); T = unit3(np.gradient(Q, axis=0)); C.tone(.50)
    for i in range(n):
        j = int(59 * (i + .5) / n); t = T[j]; R = frame(t, up if abs(t @ V(*up)) < .95 else (0, 0, 1)); rr = np.interp(j / 59, np.linspace(0, 1, len(r)), r)
        for q in range(m_): a = np.radians(lerp(a0, a1, (q + .5 * (i % 2) + .25) / m_) + rg.uniform(-6, 6)); o = R @ V(np.sin(a), np.cos(a), 0); C.lock(Q[j] + o * rr * .9, -t * back + o * lift, o, L_ * rg.uniform(.82, 1.18), w * rg.uniform(.85, 1.12), .16, sag)
    C.tone(.62)
def paw(C, B, p, fwd, s_, lift=0.):      # a foot that carries: ball, four toes with high knuckles, pads down, claws
    R = frame(fwd) @ rot(lift, 0); C.at(p, R, s_); B.at(p, R, s_).tone(.93); C.ell((0, .62, .10), (.78, .58, .85), .3)
    for x in (-.62, -.22, .22, .62): z = 1.0 - .35 * x * x; C.chain([(x * .85, .75, .25), (x * 1.12, .82, z), (x * 1.22, .36, z + .52)], [.36, .35, .27], .12).ell((x * 1.22, .24, z + .50), (.27, .22, .34), .08); B.chain([(x * 1.23, .42, z + .68), (x * 1.26, .40, z + 1.0), (x * 1.28, .05, z + 1.28)], [.15, .12, .01], .02)
    C.at(); B.at()
# ------------------------------------------------ an opening: rim of hide, and behind it a land in the round
def opening(K, C, c, nrm, out, D, day, rim=.42, seed=1., bone='body', hz=-.12, reach=None, tip=1.):
    """out: closed outline, (u, v) pairs in metres, v upright in the world; D: how deep the land goes"""
    n_ = unit(V(*nrm)); u_ = unit(np.cross(V(0, 1, 0), n_)); v_ = np.cross(n_, u_); O = np.array(out, float); O = np.vstack([catmull(np.vstack([O[-1:], O, O[:2]]), (len(O) + 2) * 12)])[12:-12]; g0 = np.random.default_rng(int(seed * 100)); k_ = np.linspace(0, 1, len(O), endpoint=False); tri = lambda f_: 1 - 2 * np.abs(((k_ * f_ + .22 * np.sin(TAU * (k_ * 3 + g0.uniform())) + g0.uniform()) % 1) - .5); g1 = np.roll(O, -2, 0) - np.roll(O, 2, 0); no = np.c_[g1[:, 1], -g1[:, 0]]; no /= np.linalg.norm(no, axis=1)[:, None] + 1e-9; no *= np.sign(((O - O.mean(0)) * no).sum(1).mean()); sz = np.sqrt(np.ptp(O[:, 0]) * np.ptp(O[:, 1])); O = O + no * (sz * (.115 * tri(7) ** 1.5 + .060 * tri(17) + .025 * tri(41) - .09))[:, None]; W = K.W; c = V(*c); at = lambda a, b, w: c + np.multiply.outer(a, u_) + np.multiply.outer(b, v_) - np.multiply.outer(w, n_); m0 = O.mean(0); hh = np.ptp(O[:, 1]) / 2; ww = np.ptp(O[:, 0]) / 2; vm = (O[:, 1].max() + O[:, 1].min()) / 2
    Q = np.vstack([O, O[:1]]); lim = lambda v: np.array([(lambda x: (x.min(), x.max()) if len(x) else (m0[0], m0[0]))(np.array([Q[i, 0] + (Q[i + 1, 0] - Q[i, 0]) * (y - Q[i, 1]) / (Q[i + 1, 1] - Q[i, 1] + 1e-9) for i in range(len(Q) - 1) if (Q[i, 1] - y) * (Q[i + 1, 1] - y) <= 0])) for y in np.atleast_1d(v)])
    s_ = np.linspace(0, 1, 26)[:, None] ** .8; a, b_ = m0[0] + (Q[None, :, 0] - m0[0]) * s_, m0[1] + (Q[None, :, 1] - m0[1]) * s_; w = D * np.sqrt(np.clip(1 - s_ ** 2.4, 0, 1)) * np.ones_like(a)
    def loc(P): p = P - c; return p @ u_, (p @ v_ - vm) / hh, -(p @ n_) / D
    def sky(t, q, P):
        x, y, z = loc(P); X3 = np.c_[x / ww * 1.6, y * 2.6, z * 1.2] + seed; cl = noise3(X3 * V(1., 1.7, 1.), 1.5, 5); up = np.clip((y - hz) / (1 - hz), 0, 1)
        if day: col = ramp(['#ffe2ae', '#ffc68c', '#a8cdf0', '#5aa0ea', '#2f6fd0'], up ** .8); k = smooth(.50, .66, cl) * smooth(.02, .3, up); col = mix(col, ramp(['#e8b8a8', '#fff2e0', '#ffffff'], np.clip((cl - .5) * 5, 0, 1)), k * .9); sn = np.hypot((x - .30 * ww) / ww, (y - hz - .34) * hh / ww); col = mix(col, X('#fffbe8'), np.clip(smooth(.13, .10, sn) + .6 * np.exp(-(sn / .30) ** 2), 0, 1)); return col, 1., col * .62
        col = ramp(['#3a5fb8', '#24408f', '#131f5c', '#0a0e34'], up ** .7); au = np.exp(-((y - hz - .42 - .14 * np.sin(x / ww * 4 + seed)) / .16) ** 2) * smooth(.35, .7, noise3(np.c_[x / ww * 14, 0 * x, z * 3], 1., 3)); col = mix(col, X('#58f0c0'), au * .7); st = cracks(P, .55 * hh / 6, 7, .5); col = mix(col, X('#ffffff'), smooth(.86, .95, st[2]) * (st[1] > .55) * smooth(.05, .2, up)); mo = np.hypot((x + .25 * ww) / ww, (y - hz - .62) * hh / ww); col = mix(col, X('#f4f6ff'), np.clip(smooth(.15, .13, mo) + .5 * np.exp(-(mo / .26) ** 2), 0, 1)); return col, 1., col * .75
    W.sheet(at(a, b_, w)[:, ::-1], sky, bone, 'gate', 520)
    # the ground: a true relief from the sill to the far mountains
    nf, nu = 90, 80; f = np.linspace(0, .97, nf); base = vm + hh * (-.97 + (hz + .97) * f ** .55); L = lim(base); r_ = np.sqrt(np.clip(1 - f ** 2, 0, 1)) ** .85; U = np.linspace(-1, 1, nu); mu, hu = (L[:, 0] + L[:, 1]) / 2, (L[:, 1] - L[:, 0]) / 2; mu = m0[0] + (mu - m0[0]) * r_; A_ = mu[:, None] + hu[:, None] * r_[:, None] * U[None] * .985; F_ = f[:, None] * np.ones_like(A_)
    pt = np.stack([A_ / ww * 1.7, F_ * 3.2, 0 * A_ + seed * 3.1], -1).reshape(-1, 3); rn = 1 - 2 * np.abs(noise3(pt * 1.25, 1., 5) - .5); lo_ = noise3(pt * 2.2 + 7, 1., 4) - .5; rv = np.abs(A_ / ww - .30 * np.sin(F_ * 5.5 + seed)).ravel(); val = smooth(.10, .55, rv); ff = F_.ravel(); hgt = hh * (val * (.10 + .20 * lo_) * (1 - ff * .5) + val * smooth(.38, .86, ff) * (.62 * rn ** 2.4)); hgt = hgt * smooth(0, .10, 1 - np.abs(np.tile(U, nf)) * (.0 + 1.) + .02); lev = (hgt / hh).reshape(nf, nu); G_ = base[:, None] + hgt.reshape(nf, nu)
    def ground(t, q, P):
        x, y, z = loc(P); z = np.clip(z, 0, 1); lv = y - (np.interp(z, f, base) - vm) / hh; n1 = noise3(P * 3.2 / hh * 2, 1., 4); river = smooth(.022, .012, lv + .02 * (n1 - .5)) * smooth(.12, .07, np.abs(x / ww - .30 * np.sin(z * 5.5 + seed)))
        if day: col = ramp(['#4f8f3a', '#3a7a3c', '#2f6a44', '#6f7f78', '#a8a4b4', '#ffffff', '#ffffff'], np.clip(lv * 2.1 + .35 * (n1 - .5), 0, 1)) * (.55 + .9 * n1)[:, None]; col = mix(col, X('#dff2ff'), river); col = mix(col, X('#c8d4f0'), (z ** 2.2 * .62)); return col, 1., col * .40 + X('#ffd8a0') * .05
        col = ramp(['#16305c', '#1c3a6c', '#2a4a88', '#5f7fc0', '#c8dcff'], np.clip(lv * 1.7 + .35 * (n1 - .5), 0, 1)) * (.5 + 1. * n1)[:, None]; col = mix(col, X('#d8e8ff'), river * .9); wn = smooth(.80, .93, cracks(P, .22 * hh / 6, 3, .4)[2]) * (cracks(P, .22 * hh / 6, 3, .4)[1] > .72) * smooth(.65, .2, z) * smooth(.12, .02, lv); col = mix(col, X('#ffc870'), wn); col = mix(col, X('#5f80cc'), z ** 2.2 * .5); return col, 1., col * .5 + X('#ffb860') * wn[:, None] * .8
    W.sheet(at(A_, G_, F_ * D), ground, bone, 'land', 520)
    rg = np.random.default_rng(int(seed * 10)); it, cl_ = [], []      # firs in the foreground, smaller and smaller; clouds that float inside and roll over the sill
    for k in range(70):
        i = int(nf * rg.uniform(.02, .55) ** 1.3); j = rg.integers(5, nu - 5)
        if lev[i, j] < .05: continue
        p = at(np.array([A_[i, j]]), np.array([G_[i, j]]), np.array([F_[i, j] * D]))[0]; hT = hh * .26 * (1 - f[i] * 1.2) * rg.uniform(.6, 1.2)
        for q in range(3): an = np.linspace(0, TAU, 8)[:-1]; y0 = hT * (.12 + .26 * q); rr = hT * (.24 - .06 * q); ring = p + np.c_[np.cos(an) * rr, 0 * an + y0, np.sin(an) * rr]; it.append((np.vstack([ring, p + V(0, y0 + hT * .42, 0)]), np.array([[e, 7, (e + 1) % 7] for e in range(7)]), np.c_[np.r_[0 * an, 1.], np.r_[0 * an + .5, .5]]))
    cone = lambda t, q, P: (ramp(['#1f4a30', '#4f8a48'] if day else ['#0a1a3c', '#2f5290'], t), 1., ramp(['#1f4a30', '#4f8a48'] if day else ['#0a1a3c', '#2f5290'], t) * .3)
    if it: o_ = np.cumsum([0] + [len(z[0]) for z in it[:-1]]); W.blobs(np.vstack([z[0] for z in it]), np.vstack([z[1] + o for z, o in zip(it, o_)]), np.vstack([z[2] for z in it]), cone, bone, 'land', 16)
    CL = Clay(max(.10, hh * .022)).tone(.98)
    for k in range(5):
        i0 = rg.uniform(.08, .9); fz = rg.uniform(.15, .6); vv = vm + hh * rg.uniform(-.05, .45); l_, r2 = lim(vv)[0]; q0 = np.sqrt(1 - fz ** 2) * .75; x0 = lerp(l_, r2, .5) + (r2 - l_) / 2 * q0 * (2 * i0 - 1)
        for z in range(6): CL.ell(tuple(at(np.array([x0 + (z - 2.5) * hh * .055]), np.array([vv + hh * .025 * np.sin(z * 1.3)]), np.array([fz * D]))[0]), V(1.2, .75, 1) * hh * rg.uniform(.035, .075), hh * .03)
    vS = np.linspace(.0, 1., 14); lw = O[np.argsort(O[:, 1])][: max(8, len(O) // 5)]; lw = lw[np.argsort(lw[:, 0])]      # the cloud that comes out over the sill
    for k in range(0): e = lw[rg.integers(0, len(lw))]; CL.ell(tuple(at(np.array([e[0] + rg.uniform(-.2, .2)]), np.array([e[1] + hh * rg.uniform(.02, .16)]), np.array([-rg.uniform(-.10, .10) * D]))[0]), V(1.2, .8, 1) * hh * rg.uniform(.05, .11), hh * .05)
    v, fc, N, ao, t = CL.mesh(); cp = ['#e8b48c', '#fff0dc', '#ffffff'] if day else ['#3a5ab0', '#8fb0f0', '#e4eeff']; W.blobs(v, fc, np.c_[np.clip(.5 + .5 * N[:, 1], 0, 1), .5 + 0 * ao], lambda t, q, P: (ramp(cp, t), 1., ramp(cp, t) * .35), bone, 'cloud', 24)
    # the border: the sky itself is torn. A bright raw edge, and rags of it curl outwards, each of another length
    Oc, oc = np.r_[O, O[:1]], np.r_[no, no[:1]]; kk = np.linspace(0, 1, len(Oc)); g2 = np.random.default_rng(int(seed * 77)); ph = g2.uniform(0, 1, 3); saw = lambda f_, p_: ((kk * f_ + p_ + .1 * np.sin(TAU * (kk * 2 + p_))) % 1); wd = sz * (.035 + .20 * np.clip(1 - np.abs(saw(13, ph[0]) - .7) / .32, 0, 1) ** 1.6 * (.35 + .65 * np.abs(np.sin(TAU * (kk * 2.5 + ph[1])))) + .06 * np.clip(1 - np.abs(saw(37, ph[2]) - .5) * 2.4, 0, 1)); wd[-1] = wd[0]
    x_ = np.linspace(0, 1, 9)[None]; ax = Oc[:, :1] + oc[:, :1] * wd[:, None] * (x_ - .30 * x_ ** 2); ay = Oc[:, 1:] + oc[:, 1:] * wd[:, None] * (x_ - .30 * x_ ** 2) + .10 * wd[:, None] * x_ ** 2; aw = -wd[:, None] * (.75 * x_ ** 1.7)
    ca = ['#fffbe8', '#ffd49a', '#8fc0f2', '#3f7fd8'] if day else ['#eef4ff', '#8fb4ff', '#3a5cc0', '#141c56']; W.sheet(at(ax, ay, aw), lambda t, q, P: (ramp(ca, np.clip(q * .5 + .5, 0, 1) ** .8), 1., ramp(ca, np.clip(q * .5 + .5, 0, 1) ** .8) * (.75 * (1 - np.clip(q * .5 + .5, 0, 1)) + .12)[:, None]), bone, 'torn', 260)
    SPILL.append((c + u_ * m0[0] + v_ * m0[1], n_, reach or hh * 1.7, day)); return at, vm, hh
def tearline(hw, hh, bow=0., n=9):      # a tall tear, pointed above and below
    v = np.linspace(-1, 1, n); w = np.cos(np.pi / 2 * v) ** .72; b_ = bow * (1 - v ** 2); return [(b_[i] + hw * w[i], hh * v[i]) for i in range(n)] + [(b_[i] - hw * w[i], hh * v[i]) for i in range(n - 2, 0, -1)]
def ring(K, p, d, r, col=''): return      # no wheel, no circle
def ring_(K, p, d, r, col='#fff4dc'):      # light where the skin passes the border
    R = frame(d); a = np.linspace(0, TAU, 60)
    for k, w_ in ((1.05, .10), (1.35, .05), (1.70, .03)): K.W.tube(V(*p) + (np.c_[np.cos(a), np.sin(a), 0 * a] * r * k) @ R.T, [w_ * r * .6] * 3, lambda t, q, P: (np.tile(X(col), (len(t), 1)), 1., np.tile(X(col), (len(t), 1)) * 1.1), 'body', 'light', 8, 70, 8)
def base(ID, at_):      # a grain of the usual body, hidden inside the chest: the shared build asks for one
    K = begin(ID, 1., at_); K.b.bone('body', 'root', K.h(0, 0, 0)); K.b.bone('head', 'body', K.h(0, 0, 0)); K.b.bone('jaw', 'head', K.h(0, -.1, 0)); K.nb = K.h(0, -.2, -.1); K.nk = [K.h(0, -.1, -.1)]; K._e('head', (0, 0, 0), (.3, .3, .3), .05); K._e('jaw', (0, -.2, 0), (.1, .1, .1), .05); K.nz = .33; K.mz = (.1, .3); K.eyeout = .01; K.nos = []; stern(K, at=(.12, .05, .25), size=.05); K.freeze(); SPILL.clear(); return K
def close(K): velvet(K); K.pose = {}; K.W.rough = dict(torn=.7, gate=1., land=1., cloud=.95, solid=.78, bonew=.45, light=.5, eyes=.12); K.W.done(); K.save(res=.03, tris=1500)
