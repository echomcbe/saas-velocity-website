"""DARK 5. ANGLOOM, the One Who Caught the Moon.
Power: the drowned reflection of the moon in the drop on its rod; where its light falls, skin and air turn into rippling night sea, and the torn sails run out into black water that spreads below it, Where No Colour Is.
One idea: what hangs there is no lamp and no moon, it is the moon's reflection, still broken into slices by waves that are long gone. It caught it very carefully in its mouth once and always meant to give it back.
Impossible body: the skin near the drop is the surface of a sea at night. Rings run over it, and on its great chin lies the mirror picture of a moon that stands in no sky.
What cannot be: when it opens its mouth there is no throat, only the deep, and a few stars drift in it.
Outline: a jaw like a harbour, torn sails, one bright drop on a long bent rod.
Face: shy. Eyes like two wells with rings running outwards; the jaw is shut so carefully that no tooth touches.
The world answers: ripples spread where it passes, on water and on dry ground, and small fish of light have followed the drop for so long that nobody can say who is being lured.
Habitat: a deep-sea angler. The deep, where sunlight never reaches: ink blue skin, a living light on a fin ray, fins that hardly swim.
Colour: 60 ink blue, 30 ultraviolet, 10 moon green."""
import sys, os, re; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, struct, json, hero
from scipy.ndimage import gaussian_filter
GLOW = '#6fae8a'
X = hexc
def clean_unwrap(v, f, n, size, _lib=kit.unwrap):
    """The library atlas, plus an honest overlap check by position: a triangle whose own middle texel was painted from more than 2 cm away gets its own clean spot."""
    m, i, uv = _lib(v, f, n, size)
    if os.environ.get('DRAFT'): return m, i, uv
    P = v[m]; O, _ = kit.raster(uv[i].reshape(-1, 2), np.arange(len(i) * 3).reshape(-1, 3), P[i].reshape(-1, 3).astype(np.float32), size)
    c = np.clip((uv[i].mean(1) * size).astype(int), 0, size - 1); far = np.linalg.norm(O[c[:, 1], c[:, 0]] - P[i].mean(1), axis=1); ar = np.linalg.norm(np.cross(P[i[:, 1]] - P[i[:, 0]], P[i[:, 2]] - P[i[:, 0]]), axis=1) / 2; bad = (far > .02) & (ar > 1e-7)
    k = int(bad.sum()); print('overlap', k, 'tris', round(ar[bad].sum() / ar.sum() * 100, 4), '%, moved to clean texels'); CE, ST = 11, 77
    if not k or k > (ST // CE) * (size // CE): return m, i, uv
    uv = uv * (1 - ST / size); T = P[i[bad]]; X_ = unit3(T[:, 1] - T[:, 0]); Y = unit3(np.cross(np.cross(X_, T[:, 2] - T[:, 0]), X_)); q = np.stack([np.stack([((T[:, j] - T[:, 0]) * A).sum(1) for A in (X_, Y)], 1) for j in range(3)], 1)
    q -= q.min(1, keepdims=True); e1, e2 = uv[i[:, 1]] - uv[i[:, 0]], uv[i[:, 2]] - uv[i[:, 0]]; den = np.sqrt((np.abs(e1[:, 0] * e2[:, 1] - e2[:, 0] * e1[:, 1]).sum() / 2) / ar.sum()) * size; q *= np.minimum(den, (CE - 5) / np.maximum(q.max((1, 2)), 1e-9))[:, None, None]
    o = np.stack([np.arange(k) % (size // CE) * CE + 2.5, size - ST + np.arange(k) // (size // CE) * CE + 2.5], 1); nu = ((q + o[:, None]) / size).reshape(-1, 2).astype(uv.dtype)
    i = i.copy(); mb = m[i[bad]].reshape(-1); i[bad] = (len(m) + np.arange(k * 3)).reshape(-1, 3).astype(i.dtype); return np.r_[m, mb], i, np.r_[uv, nu]
kit.unwrap = clean_unwrap
YC = 1.0; MOON, MR = V(0, 1.330, 1.270), .150          # the drop and its radius
WL = MOON[1] - .205  # the water line in the air under it
GREEN, PALE = X('#c5f0b8'), X('#e9f7dc')
def rings(P):
    """the rings that run outwards from the drop, over air and skin alike"""
    r = np.linalg.norm(P - (MOON - V(0, .10, 0)), axis=1); return .5 + .5 * np.cos(2 * np.pi * (r / .088 + .55 * (noise3(P, 3., 2) - .5))), np.clip(np.exp(-np.maximum(r - .30, 0) / .50) * 1.25, 0, 1)
def mirror_moon(x, y, r, k=1., cut=.30):
    """a moon in moving water: a disc cut into lying slices that slide apart, more so further down"""
    lo = np.clip(-y / r, -1, 1.6); w = .16 * r * np.sin(y / r * 9.5 + 1.) * (.4 + .6 * np.clip(lo + .6, 0, 2)) * k; hw = np.sqrt(np.clip(1 - np.clip(y / r, -1, 1) ** 2, 0, 1)); hw = np.where(y < -.15 * r, hw * (1 + .35 * np.sin(y / r * 21)) + .10, hw); gap = smooth(-.72, -.35, np.sin(y / r * 13. - .9 * np.clip(lo, 0, 2))); return smooth(.05, -.05, np.abs((x - w) / r) - hw) * np.where(y > cut * r, 1, gap) * smooth(-1.5, -1.2, y / r) * smooth(1.02, .97, y / r)
def softly(fn, x, y, sx, sy):
    """the same light, spread: soft ends along the stroke, a breath across it"""
    o, w = 0., 0.
    for a in np.linspace(-1.6, 1.6, 7):
        for b_ in np.linspace(-1.4, 1.4, 5): k = np.exp(-(a * a + b_ * b_) / 1.1); o = o + k * fn(x + a * sx, y + b_ * sy); w += k
    return o / w
def glitter(x, y):
    """the path of the moon on the water: short lying strokes, wider and looser towards the one who looks"""
    k = np.floor(y * 58); hsh = lambda a: np.sin(k * a + a) * 43758.5453 % 1; f = y * 58 - k; dn = np.clip((.06 - y) / .24, 0, 1); hw = (.022 + .085 * dn) * (.45 + .75 * hsh(12.99)); cx = (hsh(78.23) - .5) * (.03 + .13 * dn); th = np.sqrt(np.clip(1 - (np.abs(x - cx) / hw) ** 2, 0, 1)); return smooth(.10, -.10, np.abs(f - .5) - .36 * th) * (th > 0) * (hsh(37.7) > .22) * smooth(1., .80, dn) * (y < .02)
def moonlight(P, N, k=1.):
    """What the little moon throws on a surface: soft, close, and only on what faces it."""
    d = MOON - P; r = np.linalg.norm(d, axis=1); l = np.clip(((d / r[:, None]) * N).sum(1) * .85 + .15, 0, 1); return k * l * np.clip(1.25 / (1 + (r / .36) ** 2.2), 0, 1)
# ============================================================ fins like old sails: two faces, bent rays, a hem that the sea has torn into arcs
class Angler(Beast):
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e  # the highlight is painted; a glossy shell would lay a grey patch over the dark part of the eye
    silks = []
    def sail(s, curves, bones, out, cols=17, rows=15, seed=3, sag=.05, mid=False, deep=1., ray=.0135):
        C = [catmull(np.array(q, float), 60) for q in curves]; r = np.random.default_rng(seed); V_, U_, T_, H_, W_, F_ = [], [], [], [], [], []; base = 0; tt = np.linspace(0, 1, 60); t = np.linspace(0, 1, rows) ** .85
        at_ = lambda c, q: np.stack([np.interp(q, tt, c[:, a]) for a in range(3)], -1)
        D_ = []; X0 = np.array([0, .45, .80, 1.12])
        for i in range(len(C) - 1):
            k0 = np.r_[0, .03, .06, .10, np.linspace(.10, .90, cols - 5)[1:-1], .90, .94, .97, 1]; nc = len(k0) - 1; dp = deep * (r.uniform(.12, .20) if r.random() > .3 else r.uniform(.26, .36)); c0 = r.uniform(.38, .62); x = np.where(k0 < c0, k0 / c0 * .5, .5 + (k0 - c0) / (1 - c0) * .5); e = 1 - dp * (1 - np.abs(2 * x - 1) ** 2.2) - .012 * np.sin(k0 * 17 + i) * np.sin(np.pi * k0)
            wd = np.linalg.norm(C[i] - C[i + 1], axis=1); o = unit(V(*out)); fold = r.uniform(0, 6.28)
            for a in range(nc + 1):
                q = t * e[a]; w0 = np.interp(q, tt, wd); rq = ray * np.interp(q, [0, .5, 1], [1., .55, .10]); k = np.full(rows, k0[a])
                if a < 4: k = np.minimum(X0[a] * rq / w0, k0[a] + .0)
                if a > nc - 4: k = 1 - np.minimum(X0[nc - a] * rq / w0, 1 - k0[a])
                A0, B0 = at_(C[i], q), at_(C[i + 1], q); p = A0 + (B0 - A0) * k[:, None]; sn = np.sin(np.pi * k); p = p - o * (sag * w0 * sn * smooth(0, .5, q))[:, None] + o * (.012 * np.sin(k * 9 + fold + q * 3.) * sn ** .5 * smooth(.25, 1., q) * np.minimum(1, w0 / .2))[:, None]
                D_.append(np.maximum(.0055 * (1 - .55 * t ** 3), rq * np.sqrt(np.clip(1 - (np.minimum(k, 1 - k) * w0 / rq) ** 2, 0, 1)))); V_.append(p); U_.append(i + k); T_.append(q); H_.append(t); W_.append((bones[i], bones[i + 1], k0[a]))
            for a in range(nc):
                for g in range(rows - 1): z = base + a * rows + g; F_ += [[z, z + rows, z + 1], [z + rows, z + rows + 1, z + 1]]
            base += (nc + 1) * rows
        v = np.vstack(V_); f = np.array(F_); inv = np.unique(np.round(v, 5), axis=0, return_inverse=True)[1].ravel(); weld = lambda n: unit3(np.stack([np.bincount(inv, n[:, i]) for i in range(3)], 1)[inv]); n = weld(normals(v, f)); n = n if np.mean((n * o).sum(1)) > 0 else -n; d = np.concatenate(D_)[:, None]; NS = []
        for sd in (1, -1): q = weld(normals(v + n * d * sd, f)); NS.append(q if ((q * n).sum(1) * sd).mean() > 0 else -q)
        s.silks.append(dict(v=v, n=n, ns=NS, d=d, f=f, u=np.concatenate(U_), t=np.concatenate(T_), h=np.concatenate(H_), w=W_, rows=rows, K=len(C) - 1, mid=mid)); s.sheets = s.silks
    def _sheets(s, paint, bn, bi, pair, S):
        S = S * 2 if S > 600 else S; out, base, ks = [], 0, len(s.silks); AT, UU, FF, VV, NN, WW, MD = [], [], [], [], [], [], []
        for j, q in enumerate(s.silks):
            for i, side in enumerate((1, -1)):
                v = q['v'] + q['n'] * q['d'] * side; f = q['f']; fl = (np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]) * q['n'][f].mean(1)).sum() * side < 0; f = f[:, ::-1] if fl else f; w = np.zeros((len(v), len(bn)), np.float32)
                for c, (b0, b1, k) in enumerate(q['w']):
                    z = slice(c * q['rows'], (c + 1) * q['rows']); tz = q['t'][z]
                    for b_, kk in ((b0, 1 - k), (b1, k)):
                        for n_, prof_ in (b_ if isinstance(b_, list) else [(b_, ((0, 1), (1, 1)))]): w[z, bi[n_]] += kk * np.interp(tz, *np.array(prof_, float).T)
                uv = np.stack([(i + .01 + q['u'] / q['K'] * .98) / 2, (j + .02 + q['h'] * .96) / ks], 1); AT.append(np.c_[v, q['ns'][i], q['u'], q['t'], q['h'], np.full(len(v), j), np.full(len(v), side)]); VV.append(v); NN.append(q['ns'][i]); UU.append(uv); FF.append(f + base); WW.append(w); MD.append(np.full(len(f), q['mid'])); base += len(v)
        v, n, uv, f, w, a, md = np.vstack(VV), np.vstack(NN), np.vstack(UU), np.vstack(FF), np.vstack(WW), np.vstack(AT), np.concatenate(MD); O, MK = kit.raster(uv, f.astype(np.int64), a.astype(np.float32), S); m = MK.astype(bool); col, hm, ro, em = fin_paint(O[m].astype(float)); H_ = np.zeros((S, S)); H_[m] = hm
        def img(a_, lin=False): z = np.zeros((S, S, 3)); z[m] = a_; z = kit.bleed(z, MK); return Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
        wl = np.zeros_like(w)
        for i, b_ in enumerate(bn): wl[:, pair(b_, 'L')] += w[:, i]
        nm = Image.fromarray(((kit.bleed(kit.height_normal(H_, O[..., :3], O[..., 3:6], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8)); return dict(name='membrane', v=np.vstack([v, v * V(-1, 1, 1)]), n=np.vstack([n, n * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[~md][:, ::-1] + len(v)]), w=np.vstack([w, wl]), color=img(col), orm=img(np.stack([np.ones(len(ro)), ro, np.zeros(len(ro))], 1), True), normal=nm, emit=img(em), double=True)
    def _hard(s, k, P, sv, N, ed):
        c, h, r, e = super()._hard(k, P, sv, N, ed)
        if k == 8:
            nm = np.floor(sv / 2 + 1e-4).astype(int); z = (P[:, 2] < 1.02) & (nm != s.pi['rod']); l = moonlight(P[z], N[z], .30); e[z] += l[:, None] * GREEN * (.35 + c[z])
        return c, h, r, e
    def _skin(s, P, N):
        c, h, r, e = super()._skin(P, N); q = P - V(0, YC, .22); A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; fold = noise3(P * V(1, 1.6, 1) + 3, 7., 3) - .5; wart = smooth(.62, .74, noise3(P + 11, 24., 2)) * smooth(.75, 1.0, P[:, 1]); g_ = pleat(P); h = h + .0060 * fold + .0040 * wart - .0085 * smooth(.45, 1., g_[0]) * g_[1]; c = c * (1 + .55 * fold)[:, None]; c = mix(c, c * 1.5, wart * .5)
        R_, D_ = rings(P); l = np.clip(moonlight(P, N) * 1.25, 0, 1); rr = np.linalg.norm(P - (MOON - V(0, .10, 0)), axis=1); toward = smooth(-.45, .35, ((MOON - P) * N).sum(1) / np.linalg.norm(MOON - P, axis=1)); D_ = D_ * (.20 + .80 * toward); far = smooth(.50, .68, rr)
        wp = P + .05 * np.stack([noise3(P * 4 + o, 1., 2) - .5 for o in (1, 5, 9)], 1); rg = lambda k, o: 1 - np.abs(2 * noise3(wp * V(k, k * 3.4, k) + o, 1., 2) - 1); w1, w2 = rg(3.6, 2.), rg(8., 7.); net = smooth(.80, .985, w1) * .75 + smooth(.82, .985, w2) * .45; crest = smooth(.80, .99, R_) * far * .55
        path = np.exp(-(P[:, 0] / (.085 + .20 * smooth(.95, .55, P[:, 1]))) ** 2) * smooth(.45, .75, P[:, 2]); gl = smooth(.66, .76, noise3(P * V(3.5, 34., 3.5) + 7, 1., 2)) * path * smooth(.05, .30, N[:, 2]) * 0; h = h * (1 - .7 * D_) + (.0050 * w1 + .0022 * w2 + .0045 * R_ * far) * D_
        c = mix(c, ramp(['#040720', '#0f0d48', '#2f1fa0', '#4a58d8'], np.clip(.10 + .34 * w1 * D_ + .60 * l + .10 * R_ * far, 0, 1)), np.clip(D_ * 1.2, 0, .95)); li = np.clip(net * D_ * (.18 + 1.1 * l) + crest * D_ * (.15 + .8 * l), 0, 1); c = mix(c, ramp(['#5a48e0', '#7fd8c8', '#d4f8cc'], np.clip(l * 1.5, 0, 1)), li * .85); c = mix(c, GREEN, np.clip(gl, 0, 1) * .75)
        e = e * (1 - D_)[:, None] + (li * (.12 + .55 * l))[:, None] * X('#9ff0c8') + (gl * .35)[:, None] * GREEN + (D_ * .07)[:, None] * X('#3a25c8') + (l * .10)[:, None] * GREEN; r = lerp(r, .20, np.clip(D_ * 1.2, 0, 1))
        q3 = P - V(0, .775, .90); mm = np.maximum(softly(glitter, q3[:, 0], q3[:, 1], .034, .0085), .80 * softly(lambda a, b_: mirror_moon(a, b_ - .055, .046), q3[:, 0], q3[:, 1], .026, .0085)) * smooth(.45, .60, P[:, 2]) * smooth(.0, .35, N[:, 2]) * (P[:, 1] < .885); hal = np.exp(-(np.hypot(q3[:, 0], q3[:, 1] * .8) / .17) ** 2) * smooth(.45, .60, P[:, 2]); c = mix(c, X('#2f5f9a'), hal * .40); c = mix(c, X('#9fdcd8'), mm * .62); e = e + X('#8fd8dc') * (mm * .20)[:, None] + GREEN * (hal * .06)[:, None]
        jw = smooth(1.06, .92, P[:, 1]) * smooth(-.55, -.15, P[:, 2]); cl = noise3(P + 4, 3.4, 3) - .5; c = mix(c, ramp(['#0b0a30', '#1c1560', '#3a2a92'], np.clip(.42 + 1.5 * cl + .35 * smooth(.95, .62, P[:, 1]), 0, 1)), jw * .82)   # the great chin: blotched, never one clean blue
        po = np.zeros(len(P))
        for k_, (cs, th_) in enumerate(((.030, .30), (.019, .42))): g0 = np.floor(P / cs); hs = lambda m_: (np.sin(g0 @ V(12.9898, 78.233, 37.719) + m_ * 17.17 + k_) * 43758.5453) % 1; ce = (g0 + .5 + (np.stack([hs(1), hs(2), hs(3)], 1) - .5) * .5) * cs; po = np.maximum(po, smooth(.34, .10, np.linalg.norm(P - ce, axis=1) / cs) * (hs(4) > th_) * (.6 + .4 * hs(5)))
        wear = (.35 + .65 * jw) * (1 - .8 * D_); h = h - .0050 * po * wear + .0050 * cl * jw + .0030 * (noise3(P * V(1, 2.2, 1), 26., 2) - .5) * jw; c = c * (1 - .50 * po * wear)[:, None]; sp = smooth(.70, .82, noise3(P + 21, 15., 2)) * jw; c = mix(c, X('#6a62c0'), sp * .40); r = lerp(r, .62, jw * .8)
        sa, se = scars(P); h = h - .0060 * sa + .0035 * se; c = mix(c, X('#8f98cc'), np.clip(sa * .72 + se * .16, 0, 1)); e = e * (1 - sa)[:, None]
        if BC: dB = cKDTree(np.array(BC)).query(P)[0]; c = mix(c, c * .55, smooth(.070, .025, dB) * .7)
        A9 = np.c_[np.abs(P[:, 0]), P[:, 1:]]; mo = mouth_(A9, N, q, P)[0]; dp = np.clip((np.interp(deg_(A9, P), FD, np.minimum(RU, RL)) - np.hypot(A9[:, 0], P[:, 2] - ZC_)) / .13, 0, 1); n9 = noise3(P + 2, 6., 3) - .5; din = ramp(['#04040f', '#0a0c36', '#1c2f86', '#3f9fb0', '#a8f0cc'], np.clip(dp * 1.02 + .34 * n9 - .06, 0, 1)); c = mix(c, din, mo); e = e * (1 - mo)[:, None] + din * (mo * (.10 + .75 * dp))[:, None]; h = h * (1 - mo); r = lerp(r, .9, mo)
        cs = .040; g0 = np.floor(P / cs); hs = lambda m_: (np.sin(g0 @ V(39.346, 11.135, 83.155) + m_ * 9.7) * 24634.6345) % 1; ce = (g0 + .5 + (np.stack([hs(1), hs(2), hs(3)], 1) - .5) * .4) * cs; ds = np.linalg.norm(P - ce, axis=1); st = smooth(1.2, .4, ds / (.0030 + .0045 * hs(4) ** 2)) * (hs(5) > .62) * mo * smooth(.05, .30, dp); c = mix(c, X('#f0ffe8'), st); e = e + X('#e8ffe8') * (st * .9)[:, None]; return c, h, r, e
def pleat(P):
    """Folds of a throat that has to stretch: they start under the jaw and run back over the belly."""
    a = np.arctan2(np.abs(P[:, 0]), 1.02 - P[:, 1]); return .5 + .5 * np.cos(a * 17 + .8 * np.sin(P[:, 2] * 3.)), smooth(1.28, 1.05, a) * smooth(.62, .50, P[:, 2]) * smooth(-.62, -.30, P[:, 2]) * smooth(.93, .86, P[:, 1])
def fin_paint(q):
    P, N, u, t, h, j, side = q[:, :3], q[:, 3:6], q[:, 6], q[:, 7], q[:, 8], q[:, 9], q[:, 10]; n = len(u); k = u % 1; rib = np.minimum(k, 1 - k); n3 = lambda *z, o=2: noise3(np.stack(z, 1), 1., o) - .5; thr = n3(u * 30, t * 2.4, j); cl = n3(u * 2.2, t * 3.2, j * 3, o=3)
    c = ramp(['#070a26', '#151250', '#33209a', '#5a3fd8'], np.clip(t * 1.05 + .5 * cl, 0, 1)); c = c * (1 + .5 * thr)[:, None] * (1 - .40 * smooth(.20, .06, rib))[:, None]; c = mix(c, ramp(['#1a1458', '#4a34c0', '#8f86f4'], t), smooth(.060, .030, rib) * .85); wr = smooth(.35, .5, np.sin(t * 34 + 6 * cl + 2 * k)) * smooth(.15, .4, t); c = mix(c, c * .72, wr * .45)
    a = np.abs(n3(u * 4 + .3 * np.sin(t * 9), t * 4.6, j * 5 + 2, o=3)) * 2; vein = smooth(.07, .015, a) * smooth(.95, .7, h); c = mix(c, X('#8f86f4'), vein * .20); edge = smooth(.955, .985, h); c = mix(c, X('#8fd8d0'), edge * .80); c = mix(c, X('#0c0d20'), smooth(.88, .95, h) * smooth(.975, .955, h) * .5)
    i_, f_ = np.floor(t * 9), t * 9 % 1; dot = smooth(.16, .06, np.hypot((rib - .0) * 6.0, (f_ - .5) * 1.0)) * (np.sin(i_ * 12.9 + np.round(u) * 78.2 + j) > .25) * smooth(.2, .4, t) * smooth(.98, .9, h); return c, .0012 * thr + .0018 * wr, np.full(n, .55), dot[:, None] * GREEN * .30 + c * (.10 + .30 * smooth(.3, 1., t))[:, None] + X('#8fe0c8') * (edge * .22)[:, None]
def eye_paint(x, y, shape, **k):
    """a well at night: rings of light run outwards from the dark middle, and a small broken moon lies in it"""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = k['iris']; u, v = (x - ix) / ir, (y - iy) / ir; r = np.hypot(u, v); rg = .5 + .5 * np.cos(2 * np.pi * (r / .205 - .25)); c = ramp(['#0a1030', '#1c2a7a', '#3f7fb0', '#a4ecc8', '#dcf8d8'], np.clip(.10 + .62 * smooth(.42, .95, r) * (.35 + .65 * rg) + .35 * smooth(.3, -.9, v) * smooth(.45, .8, r), 0, 1).ravel()).reshape(n + (3,)); W = mix(c, X('#0c1030'), smooth(.98, 1.06, r)); e = c * (.55 * smooth(.42, .7, r) * smooth(1.06, .96, r) * (.3 + .7 * rg))[..., None]; pu = smooth(.52, .47, r); W = mix(W, X('#04061a'), pu); e = e * (1 - pu)[..., None]
    m = mirror_moon((u + .13).ravel(), (v - .17).ravel(), .22, .8).reshape(n); W = mix(W, X('#f4ffe8'), m); e = mix(e, X('#f0ffe0') * .9, m); sh = smooth(-.30, .02, d) * smooth(-.05, .30, y); W = W * (1 - .5 * sh)[..., None]; inn = smooth(.012, -.012, d + .02); up = .055 + .10 * smooth(-.10, .35, y); return np.dstack([mix(np.broadcast_to(X('#120e4a'), W.shape), W, inn), smooth(.012, -.012, d - up)]), e * inn[..., None]
from eyes import alive
_ep5 = eye_paint
def eye_paint(x, y, shape, **k):
    global mirror_moon
    mm = mirror_moon; mirror_moon = lambda a, *r: np.zeros(len(a)); c, e = _ep5(x, y, shape, **k); mirror_moon = mm; q = c[..., :3]; ix, iy, ir = k['iris']; u, v = (x - ix) / ir, (y - iy) / ir; r = np.hypot(u, v); q = q * (.80 - .28 * smooth(.70, .98, r) * smooth(.4, -.5, v))[..., None]; c, e = alive(np.dstack([q, c[..., 3]]), e * .7, x, y, iris=k['iris'], pupil=(.50, .50), calm=.55, fibre=.9, glow=.7, edge=.055, glint=.30, light=(-.44, .30))
    m = gaussian_filter(np.clip(mm((u + .06).ravel(), (v + .02).ravel(), .15, .7).reshape(x.shape), 0, 1), 3.); q = c[..., :3]; q = mix(q, X('#bfe0dc'), m * .72); e = mix(e, X('#bfe0dc') * .40, m); return np.dstack([q, c[..., 3]]), e
hero.eye_paint = eye_paint
K = Angler('dark_05'); b = K.b; K.alive = .30; K.shade = (.50, .50, .72); K.lift = 0.
# ============================================================ body: a round, soft giant that runs out into a small tail
H = .90; K.H = H; K.hc = V(0, YC, .42); K.S, K.L = 1.6, 1.; h = K.h; B = b.bone; e, c_ = K._e, K._c
ST = np.array([(.40, 1.08, .43, .40), (.14, 1.03, .505, .53), (-.14, 1.03, .49, .53), (-.42, 1.07, .375, .43), (-.68, 1.11, .235, .30), (-.90, 1.14, .135, .205), (-1.08, 1.16, .075, .150)])
CENT = [.30, .02, -.28, -.55, -.78, -1.0]; Cz = lambda z: float(np.interp(-z, -ST[:, 0], ST[:, 1]))
B('root', None, [0, 0, 0]); B('body1', 'root', V(0, YC, .02)); B('body0', 'body1', V(0, YC, .10))
for i in range(2, 6): B(f'body{i}', f'body{i-1}', V(0, Cz(CENT[i]), CENT[i] + .13))
B('head', 'body0', V(0, 1.02, .20)); B('jaw', 'head', V(0, .99, .12)); K.nk = [V(0, YC, .3)]; K.nb = V(0, YC, .1); K.tail = [V(0, 1.1, -1.1)] * 2; K.bline = catmull([V(0, y, z) for z, y, _, _ in ST], 40); K.nline = K.bline[:8]
Q_ = catmull(ST[:, [0, 1, 2]], 22); G_ = np.interp(np.linspace(0, 1, 22), np.linspace(0, 1, len(ST)), ST[:, 3])
for i in range(21): z = (Q_[i, 0] + Q_[i + 1, 0]) / 2; bn = 'head' if z > .33 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'; b.slab(bn, V(0, Q_[i, 1], Q_[i, 0]), V(0, Q_[i + 1, 1], Q_[i + 1, 0]), Q_[i, 2], Q_[i + 1, 2], V(0, 1, 0), float((G_[i] + G_[i + 1]) / (Q_[i, 2] + Q_[i + 1, 2])), .10)
# the face: high soft forehead with a mound for the rod, heavy brows, round cheeks, and a lower jaw like a boat that comes out in front
b.ell('head', V(0, 1.30, .40), V(.36, .26, .33), .12); b.ell('head', V(0, 1.425, .330), V(.115, .085, .13), .09); b.ell('head', V(0, 1.060, .67), V(.30, .130, .20), .09); b.ell('head', V(.300, 1.115, .50), V(.185, .125, .20), .09)
b.ell('jaw', V(0, .785, .43), V(.510, .170, .450), .09); b.ell('jaw', V(0, .795, .74), V(.33, .100, .180), .09); b.ell('jaw', V(.470, .965, .130), V(.090, .120, .130), .08); b.ell('body1', V(0, .72, -.04), V(.36, .21, .34), .14); b.ell('body0', V(0, .735, .34), V(.42, .145, .34), .16)
b.ell('head', V(.302, 1.257, .727) - unit(V(.50, .22, .84)) * .165, V(.168, .150, .175), .075); b.ell('head', V(.262, 1.372, .668), V(.170, .050, .092), .045, rot(-26, 27, -12)); b.ell('head', V(.372, 1.300, .610), V(.060, .062, .085), .05); b.ell('head', V(.322, 1.168, .735), V(.105, .034, .060), .045, rot(10, 24, -6))  # a brow like the edge of a rock, high inside, low outside, and a heavy pouch under the eye
b.cut('head', V(.070, 1.165, .880), V(.011, .008, .030), .012); b.cut('body1', V(.505, .960, -.045), V(.055, .115, .010), .022, rot(0, 22, 14)); b.ell('body1', V(.505, .960, -.010), V(.030, .120, .020), .03, rot(0, 22, 14))  # nostril; gill slit with its soft edge
ZC_ = .18; PHI = [0, 16, 36, 58, 80, 98, 180]; YM = PchipInterpolator(PHI, [.900, .903, .922, .960, 1.025, 1.105, 1.12]); K.my = lambda P: YM(np.degrees(np.arctan2(np.abs(P[:, 0]), P[:, 2] - ZC_)))
K.freeze(); FM = 100; FD = np.linspace(0, FM, 26); RU, RL = [np.array([np.linalg.norm((K.hit(V(0, float(YM(f)) + o, ZC_), V(np.sin(np.radians(f)), 0, np.cos(np.radians(f))), 1.2)[0] - V(0, 0, ZC_)) * V(1, 0, 1)) for f in FD]) for o in (.055, -.055)]; at_ = lambda f, R_, o, y: V((np.interp(f, FD, R_) + o) * np.sin(np.radians(f)), float(YM(f)) + y, ZC_ + (np.interp(f, FD, R_) + o) * np.cos(np.radians(f)))
r_ = np.random.default_rng(11)
for z, a, q in ((.46, .30, .020), (.36, .62, .026), (.24, .22, .024), (.16, .50, .030), (.10, .85, .020), (.02, .28, .028), (-.06, .62, .024), (-.18, .40, .030), (-.26, .80, .020), (-.34, .22, .022), (-.44, .55, .024), (-.60, .35, .020), (.54, .55, .018), (.30, .95, .018)):
    y = Cz(z); p, n = K.hit(V(0, y, z), V(np.sin(a), np.cos(a), 0), 1.); bn = 'head' if z > .33 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'; b.ell(bn, p - n * q * .1, V(q, q, q) * r_.uniform(.8, 1.15), .030)
for f0, f1 in zip(np.linspace(0, FM, 17)[:-1], np.linspace(0, FM, 17)[1:]):
    r0, r1 = [.050 * (1 - .50 * q / FM) for q in (f0, f1)]; b.cap('jaw', at_(f0, RL, .012, -.050), at_(f1, RL, .012 * (1 - f1 / FM), -.050), r0, r1, .035); b.cap('head', at_(f0, RU, -.022, .050), at_(f1, RU, -.022, .050), r0 * .90, r1 * .90, .035)
for f in np.linspace(0, FM, 21): op = .034 * (1 - .85 * smooth(35, 98, f)); R_ = max(np.interp(f, FD, RU), np.interp(f, FD, RL)); b.cut('jaw', V((R_ - .12) * np.sin(np.radians(f)), float(YM(f)), ZC_ + (R_ - .12) * np.cos(np.radians(f))), V(.070, op, .26), .012, rot(0, f))
EYES['shy'] = [(-1.02, .02), (-.74, .36), (-.18, .54), (.42, .50), (.90, .26), (1.04, -.12), (.72, -.60), (.12, -.82), (-.48, -.70), (-.90, -.32)]
_sh = np.array(EYES['shy'], float); _u = smooth(-.05, .30, _sh[:, 1]); _sh[:, 1] = _sh[:, 1] * (1 - .30 * _u) - .13 * _sh[:, 0] * _u; EYES['pensive'] = [tuple(q) for q in _sh]
K.look('pensive', at=(.335, .272, .330), look=(.50, .16, .84), size=.100, top='#3a5f6a', low='#c5f0b8', tilt=-10, slit=.56, tall=.84, iris=(-.12, .06, .88), glow=.50, white='#10142a', lid=.026, lash='#1b2766', pupil='#05070f')
K.freeze()
# ============================================================ colours of the added parts
K.pal('tooth', ['#5f8f86', '#b9dcc0', '#f2fbe8'], rough=.25, glow=(.0, .10)); K.pal('ray', ['#0a0c2a', '#241a70', '#4a34c0', '#8f86f4'], rough=.5); K.pal('rod', ['#0a0c2a', '#1c1660', '#3a25a8', '#8fd8d0'], rings=0, rough=.5); 
# ============================================================ the rod, the hoop and the moon
RP = [V(0, 1.44, .36), V(0, 1.66, .34), V(0, 1.90, .46), V(0, 2.02, .74), V(0, 1.94, 1.04), V(0, 1.74, 1.23), V(0, 1.640, MOON[2])]; RC = catmull(RP, 61); NJ, JS = 7, [2, 10, 18, 26, 34, 43, 52, 60]; B('lure0', 'head', RC[2]); [B(f'lure{i}', f'lure{i-1}', RC[JS[i]]) for i in range(1, NJ)]; B('orb', f'lure{NJ-1}', RC[-1])
rr = np.interp(np.linspace(0, 1, 61), [0, .06, .30, .75, 1], [.056, .040, .024, .0155, .011]) * (1 + .10 * np.cos(np.linspace(0, 1, 61) ** .8 * 2 * np.pi * 9))
for i in range(NJ): a, z = (JS[i] - 1 if i else 0), min(60, JS[i + 1] + 1); v, f, q = sweep(list(RC[a:z + 1]), rr[a:z + 1], n=(z - a) * 2, seg=12, up=(1, 0, 0)); K.parts.append(((v, f, np.c_[np.clip((a + q * (z - a)) / 60, 0, 1) + 2 * K.T('rod'), np.zeros(len(q))]), 8, f'lure{i}', False))
# ============================================================ what a hundred years of deep sea leave on a head: barnacles round the root of the rod, scars
K.pal('barn', ['#2a2f66', '#6f7cb4', '#c3cdea', '#eef2f4', '#8a92c4', '#141238', '#05061a'], rough=.8)
def barnacle(p, n, r, bone, seed):
    q = np.random.default_rng(seed); n = unit(n + q.normal(0, .14, 3)); u = unit(np.cross(n, V(.3, .2, 1))); w = np.cross(n, u); m = 18; a = np.linspace(0, 2 * np.pi, m + 1)[:-1]; pr = [(1.42, -.30, 0.), (1.22, .16, .14), (1.02, .58, .30), (.80, .98, .46), (.68, 1.10, .54), (.55, 1.02, .66), (.46, .62, .82), (.30, .40, .94), (.0, .34, 1.)]; ph = q.uniform(0, 6.28); rb = 1 + .10 * np.cos(a * 6 + ph) + .04 * np.cos(a * 13 + ph * 2)
    v = np.array([p + n * (r * z * 1.05) + (u * np.cos(x) + w * np.sin(x)) * r * rr_ * (k if i < 6 else 1.) for i, (rr_, z, _) in enumerate(pr) for x, k in zip(a, rb)]); f = np.array([t for i in range(len(pr) - 1) for j in range(m) for t in ([i * m + j, i * m + (j + 1) % m, (i + 1) * m + j], [i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j])]); g = v[f[2 * m]]; f = f if np.cross(g[1] - g[0], g[2] - g[0]) @ (g.mean(0) - p - n * r * .3) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.repeat([t for _, _, t in pr], m) + 2 * K.T('barn'), np.tile((np.cos(a * 6 + ph) * .5 + .5), len(pr))]), 8, bone, False))
RQ = np.random.default_rng(31); BC = []
for x, z, r in ((.105, .52, .036), (.040, .575, .027), (-.055, .555, .038), (-.125, .47, .029), (.160, .43, .026), (.010, .640, .020), (-.100, .615, .018), (.085, .610, .017), (-.170, .36, .034), (.150, .33, .030), (-.205, .50, .019), (.205, .515, .018), (-.030, .700, .014), (.235, .36, .021), (-.245, .28, .024), (.060, .735, .012), (.20, .22, .026), (-.14, .20, .022), (.10, .14, .030), (.27, .13, .017), (-.26, .08, .020), (.055, .02, .021)):
    p, n = K.hit(V(x, 1.10, z), V(x * .5, 1, 0), 1.); BC.append(p); barnacle(p, n, r * RQ.uniform(.92, 1.12), 'head' if z > .33 else 'body1', len(BC))
SC = [([K.hit(V(*o), V(*d), 1.)[0] for o, d in q], w) for q, w in (   # old scars: something with four claws once let go; one long one over the chin
    ([((0, 1.1, .3), (.95, .52, .22)), ((0, 1.1, .3), (.95, .36, .30)), ((0, 1.1, .3), (.95, .18, .34)), ((0, 1.1, .3), (.95, .04, .34))], .0100), ([((0, 1.1, .3), (.95, .62, .09)), ((0, 1.1, .3), (.95, .46, .10)), ((0, 1.1, .3), (.95, .37, .19)), ((0, 1.1, .3), (.95, .18, .15)), ((0, 1.1, .3), (.95, -.08, .20))], .0140), ([((0, 1.1, .3), (.95, .44, -.05)), ((0, 1.1, .3), (.95, .36, -.01)), ((0, 1.1, .3), (.95, .27, .0))], .0075),
    ([((0, .80, .40), (.30, -.10, .95)), ((0, .80, .40), (.46, -.20, .85)), ((0, .80, .40), (.60, -.34, .72)), ((0, .80, .40), (.80, -.42, .60))], .0105), ([((0, 1.2, .35), (-.60, .50, .62)), ((0, 1.2, .35), (-.80, .42, .44)), ((0, 1.2, .35), (-.95, .25, .28))], .0110))]
SC = [(catmull(q, 60), w) for q, w in SC]
def scars(P):   # 0..1 in the groove, 0..1 on its swollen rim
    a, e_ = np.zeros(len(P)), np.zeros(len(P))
    for C, w in SC: d, i = cKDTree(C).query(P); w_ = w * (.25 + np.sin(np.pi * np.clip(i / 59., .02, .98)) ** .6) * (1 + .35 * np.sin(i * .9)); a = np.maximum(a, smooth(w_, w_ * .35, d)); e_ = np.maximum(e_, np.exp(-((d - w_ * 1.5) / (w_ * .7)) ** 2) * (i > 1) * (i < 58))
    return a, e_
# ============================================================ teeth: thin glass, rooted in the lip, every one with its own length and lean, as they grew
def tooth(f, L_, r, up, lean=0., out=0.):
    e_ = V(np.cos(np.radians(f)), 0, -np.sin(np.radians(f))) * lean; d = V(np.sin(np.radians(f)), 0, np.cos(np.radians(f))); s_ = 1 if up else -1; q = at_(f, RL if up else RU, .016 if up else -.034, -.038 if up else .040); L_ = L_ + .035 if up else .042 + .75 * .034 * (1 - .85 * smooth(35, 98, f)) * L_ / .065; K.hard2([q - V(0, s_ * .022, 0) - d * .012, q + V(0, s_ * L_ * .35, 0) + d * (.012 + out * .2) + e_ * L_ * .10, q + V(0, s_ * L_ * .75, 0) + d * (.010 + out * .6) + e_ * L_ * .42, q + V(0, s_ * L_, 0) + d * (out - .012) + e_ * L_ * .78], [r, r * .90, r * .50, r * .05], 'tooth', 'jaw' if up else 'head', n=14, seg=9)
for f, L_, r_, le, ou in ((3.6, .118, .0140, .16, .010), (11.5, .050, .0105, -.42, .004), (22.0, .158, .0158, .24, .022), (30.0, .072, .0115, -.20, -.004), (42.5, .108, .0135, .46, .014), (50.0, .040, .0095, -.30, .0), (59.5, .136, .0145, -.14, .020), (70.0, .056, .0110, .40, .004), (78.5, .078, .0115, .10, .010)): tooth(f, L_, r_, True, le, ou)
# ============================================================ fins
def fan(base, tips, bow, pal_r, bones, out, seed, mid=False, sag=.05, deep=1., r=.0135):
    CV = []
    for (p, q) in zip(base, tips): p, q = V(*p), V(*q); CV.append(catmull([p, lerp(p, q, .35) + V(*bow) * .7, lerp(p, q, .72) + V(*bow), q], 37))
    K.sail(CV, bones, out, seed=seed, mid=mid, sag=sag, deep=deep, ray=r)
two = lambda a_, b_: [(a_, ((0, 1), (.28, 1), (.42, 0), (1, 0))), (b_, ((0, 0), (.28, 0), (.42, 1), (1, 1)))]
# tail: a great torn sail
B('cfin', 'body5', V(0, 1.16, -1.34)); n_ = 8; A_ = np.radians(np.linspace(62, -58, n_)); LT = [1.30, 1.46, 1.22, .98, .92, 1.10, 1.34, 1.16]
fan([(0, 1.16 + .125 * np.sin(a), -1.03 - .05 * np.cos(a)) for a in A_], [(0, 1.16 + L_ * np.sin(a), -1.06 - L_ * np.cos(a) * 1.05) for a, L_ in zip(A_, LT)], (0, 0, 0), 'ray', [two('body5', 'cfin')] * n_, (1, 0, 0), 5, True, .06, .9)
# back sail and keel sail
B('dfin', 'body3', V(0, 1.44, -.50)); zz = np.linspace(-.12, -.80, 6); topy = lambda z: float(np.interp(-z, -ST[:, 0], ST[:, 1] + ST[:, 3])); boty = lambda z: float(np.interp(-z, -ST[:, 0], ST[:, 1] - ST[:, 3])); LD = [.86, 1.18, 1.22, 1.02, .76, .50]
fan([(0, topy(z) - .035, z) for z in zz], [(0, topy(z) + L_ * .93, z - L_ * .62) for z, L_ in zip(zz, LD)], (0, .03, .02), 'ray', [two('body3', 'dfin')] * 6, (1, 0, 0), 9, True, .05, .8)
B('kfin', 'body4', V(0, .82, -.70)); zk = np.linspace(-.50, -.86, 4); LK_ = [.42, .58, .52, .34]
fan([(0, boty(z) + .035, z) for z in zk], [(0, boty(z) - L_ * .8, z - L_ * .75) for z, L_ in zip(zk, LK_)], (0, -.02, .02), 'ray', [two('body4', 'kfin')] * 4, (1, 0, 0), 13, True, .05, .8)
ii = [3, 7, 11, 15, 19, 23]; LW = [.16, .21, .20, .17, .12, .06]; TR = np.gradient(RC, axis=0)
fan([RC[i] for i in ii], [RC[i] + unit(np.cross(V(1, 0, 0), unit(TR[i])) * -1 + unit(TR[i]) * .75) * L_ for i, L_ in zip(ii, LW)], (0, 0, 0), 'ray', [two('lure0', 'lure0') if i < 9 else two('lure1', 'lure1') if i < 17 else two('lure2', 'lure2') for i in ii], (1, 0, 0), 17, True, .05, .8, .0085)
# paddles: small hands of a very large animal
PB = V(.470, .900, -.080); K.pair('pfa', 'body1', PB); K.pair('pfb', 'pfaR', PB + V(.20, -.03, -.15)); n_ = 7; aa = np.radians(np.linspace(38, -62, n_)); LP_ = [.48, .64, .74, .76, .70, .60, .46]; bx = unit(V(.80, 0, -.62))
fan([PB + bx * .02 + V(0, .105 * np.sin(a), 0) - bx * .03 for a in aa], [PB + bx * L_ * np.cos(a) + V(0, L_ * np.sin(a), 0) for a, L_ in zip(aa, LP_)], tuple(np.cross(bx, V(0, 1, 0)) * .04), 'ray', [two('pfaR', 'pfbR')] * n_, tuple(np.cross(V(0, 1, 0), bx) * -1), 21, False, .05, .8, .0115)
# ============================================================ the coat: ink above, ultraviolet below
deg_ = lambda A_, P: np.degrees(np.arctan2(A_[:, 0], P[:, 2] - ZC_)); lip_ = lambda A_, N, q, P: (smooth(.075, .045, np.abs(P[:, 1] - K.my(P))) * smooth(104, 92, deg_(A_, P)) * .60, '#4a34b8', 0.); mouth_ = lambda A_, N, q, P: (np.clip(smooth(.012, .040, np.interp(deg_(A_, P), FD, np.minimum(RU, RL)) - np.hypot(A_[:, 0], P[:, 2] - ZC_)) * smooth(.050, .036, np.abs(P[:, 1] - K.my(P))) * smooth(102, 98, deg_(A_, P)), 0, 1), '#150b22', 0.)
def folds_(A_, N, q, P): g = pleat(P); return smooth(.50, .95, g[0]) * g[1] * .75, '#0a0830', 0.
sock = K.m_head('#0c0e22', (.335, .290, .330), (.150, .120, .18), .55); under = K.m_head('#4a34b8', (.320, .165, .36), (.12, .028, .14), .5)
K.coat('#070b28', '#11103e', '#38229a', 'hide', .028, 1.1, bellyw=.40, tone=.2, gap=.3, rough=.5, mouthc='#1a0f2a', marks=[folds_, lip_, sock, under, mouth_])
# ============================================================ the drop with the drowned moon, the rings in the air, the black water
img_ = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); rgba_ = lambda c, a: Image.fromarray(np.dstack([np.asarray(img_(c)), (a.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA')
def drop(bn, bi, one, S):
    n_, m = 40, 48; t = np.linspace(0, 1, n_); yy = np.where(t < .62, -np.cos(t / .62 * np.pi * .62), 0); y1 = -np.cos(np.pi * .62); r1 = np.sin(np.pi * .62); yy = np.where(t < .62, yy, y1 + (t - .62) / .38 * (2.02 - y1)); rr_ = np.where(t < .62, np.sin(np.clip(t / .62, 0, 1) * np.pi * .62), np.maximum(r1 * (1 - np.clip((t - .62) / .38, 0, 1)) ** 1.45, .066 * (t < .999))); th = np.linspace(0, 2 * np.pi, m + 1); v = np.stack([np.outer(rr_, np.sin(th)), np.outer(yy, np.ones(m + 1)), np.outer(rr_, np.cos(th))], 2); dv, du = np.gradient(v, axis=0), np.gradient(v, axis=1); nn = np.cross(du, dv).reshape(-1, 3); v = v.reshape(-1, 3); nn = np.where(np.linalg.norm(nn, axis=1, keepdims=True) < 1e-9, V(0, 1, 0) * np.sign(v[:, 1:2]), nn); nn = unit3(nn); nn = nn * np.where((nn * v).sum(1, keepdims=True) < 0, -1, 1); uv = np.stack([np.tile(np.linspace(0, 1, m + 1), n_), np.repeat(t, m + 1)], 1); f = np.array([z for i in range(n_ - 1) for j in range(m) for z in ([i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j], [i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j])]); a0 = v[f[m * 30]]; f = f if np.cross(a0[1] - a0[0], a0[2] - a0[0]) @ a0.mean(0) > 0 else f[:, ::-1]
    Z = 512; gy, gx = np.mgrid[0:Z, 0:Z]; T, A = (gy + .5) / Z, (gx + .5) / Z * 2 * np.pi; y = np.interp(T, t, yy); r = np.interp(T, t, rr_); A2 = np.stack([(A - a_ + np.pi) % (2 * np.pi) - np.pi for a_ in (np.radians(50), np.radians(-62), np.radians(175))]); A2 = np.take_along_axis(A2, np.abs(A2).argmin(0)[None], 0)[0]; x = r * np.sin(A2); mo = mirror_moon(x.ravel(), (y - .16).ravel(), .56, .7, -.20).reshape(Z, Z) * (np.abs(A2) < 1.35); hal = np.exp(-(np.hypot(x, y - .05) / .85) ** 2); nz = noise3(np.stack([x * 2, y * 9, np.cos(A)], -1).reshape(-1, 3), 1., 3).reshape(Z, Z); c = ramp(['#0c1258', '#2636b8', '#3f8ec8', '#a8ecd0'], np.clip(.10 + .55 * hal + .5 * (nz - .5) + .35 * smooth(-.5, -1., y), 0, 1).ravel()).reshape(Z, Z, 3); mu, mv = x / .56, (y - .16) / .56; mr_ = np.hypot(mu, mv); seas = smooth(.50, .62, noise3(np.stack([mu * 1.5 + 3.1, mv * 1.5, 0 * mu + 1.7], -1).reshape(-1, 3), 1.2, 3)).reshape(Z, Z); face = mix(np.tile(X('#f1f3dc'), (Z, Z, 1)), X('#b9bda6'), seas * .60) * (1 - .52 * np.clip(mr_, 0, 1) ** 2.6)[..., None]
    for cx_, cy_, cr_ in ((-.40, .06, .30), (.30, -.44, .15), (.12, .46, .09)): q_ = np.hypot(mu - cx_, mv - cy_) / cr_; face = mix(face, X('#9fa594'), smooth(1., .6, q_) * .60); face = mix(face, X('#fbfceb'), np.exp(-((q_ - 1.10) / .20) ** 2) * .35)      # craters of three sizes, never two alike side by side (they would look like eyes)
    c = mix(c, face, mo); hi = smooth(.10, .05, np.abs(np.hypot(x + .02, y - .02) - .84)) * smooth(-.2, -.55, x) * smooth(-.1, .3, y) * (np.cos(A) > 0); c = mix(c, V(1, 1, 1), hi * .9); e = mix(c * (.45 + .35 * hal)[..., None], face * .46, mo); e = mix(e, V(1, 1, 1), hi * .6); return dict(name='drop', v=v * MR + MOON, n=nn, uv=uv, f=f, w=one(len(v), 'orb'), color=img_(c), emit=img_(e), rough=.18)
FISH = []
for i, (a_, R_, y_, L_) in enumerate(((58, .33, .150, .105), (118, .40, -.030, .088), (176, .36, -.170, .078), (232, .46, .060, .070))): t_ = np.radians(a_); o_ = V(np.sin(t_), 0, np.cos(t_)); FISH.append((MOON + o_ * R_ + V(0, y_, 0), unit(V(-np.cos(t_), .10 * (-1) ** i, np.sin(t_)) - o_ * .35), L_)); B(f'orb{i + 1}', 'orb', FISH[-1][0])
def lightfish(bn, bi, one, S):
    """small fish made of the same drowned light: a glass body, a thin forked tail, one dark eye"""
    v, n, uv, f, w, o = [], [], [], [], [], 0; t = np.linspace(0, 1, 12); hh = np.interp(t, [0, .08, .30, .62, .86, 1], [.02, .42, 1., .62, .20, .13]); m = 10; a = np.linspace(0, 2 * np.pi, m + 1)
    for i, (p, d, L_) in enumerate(FISH):
        up = unit(V(0, 1, 0) - d * d[1]); s_ = np.cross(up, d); C = p + np.outer(.5 - t, d) * L_ + np.outer(.05 * np.sin(t * 5 + i), s_) * L_; P = C[:, None] + up * (hh[:, None] * np.cos(a) * .17 * L_)[..., None] + s_ * (hh[:, None] * np.sin(a) * .085 * L_)[..., None]; nn = up * (np.ones((12, 1)) * np.cos(a) * .5)[..., None] + s_ * (np.ones((12, 1)) * np.sin(a))[..., None]
        v.append(P.reshape(-1, 3)); n.append(unit3(nn.reshape(-1, 3))); uv.append(np.stack([np.repeat(t * .60 + .01, m + 1), np.tile(np.abs(np.linspace(-1, 1, m + 1)) * .96 + .02, 12)], 1)); q = np.array([z for r_ in range(11) for k in range(m) for z in ([r_ * (m + 1) + k, r_ * (m + 1) + k + 1, (r_ + 1) * (m + 1) + k], [r_ * (m + 1) + k + 1, (r_ + 1) * (m + 1) + k + 1, (r_ + 1) * (m + 1) + k])]) + o; f.append(q); o += 12 * (m + 1)
        e_ = C[-1]; T = np.array([e_ + d * .03 * L_, e_ - d * .30 * L_ + up * .20 * L_, e_ - d * .15 * L_, e_ - d * .27 * L_ - up * .18 * L_, C[4] + up * .15 * L_, C[7] + up * .26 * L_, C[8] + up * .06 * L_]); v.append(T); n.append(np.tile(s_, (7, 1))); uv.append(np.array([(.66, .5), (.98, .05), (.84, .5), (.98, .95), (.66, .3), (.95, .2), (.70, .5)])); f.append(np.array([[0, 1, 2], [0, 2, 3], [4, 5, 6]]) + o); o += 7; w.append(one(12 * (m + 1) + 7, f'orb{i + 1}'))
    Z = 128; y, x = np.mgrid[0:Z, 0:Z] / (Z - 1.); c = ramp(['#f4ffe8', '#c5f0b8', '#6fc8c0', '#3a62c8'], np.clip(np.where(x < .62, .15 + .9 * (1 - y) * .7 + .25 * x, .25 + 1.6 * (x - .62)), 0, 1).ravel()).reshape(Z, Z, 3); ey = smooth(.030, .018, np.hypot(x - .085, (y - .42) * .30)); c = mix(c, X('#0a1030'), ey * (x < .3)); e_ = c * np.where(x < .62, .62, .40)[..., None] * (1 - ey)[..., None]
    v, f = np.vstack(v), np.vstack(f); nn = np.vstack(n); a0 = v[f]; fl = (np.cross(a0[:, 1] - a0[:, 0], a0[:, 2] - a0[:, 0]) * nn[f].mean(1)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; return dict(name='lightfish', v=v, n=nn, uv=np.vstack(uv), f=f, w=np.vstack(w), color=img_(c), emit=img_(e_), rough=.5, double=True)
def halo(bn, bi, one, S):
    """the light that stands round the drop: four upright discs that fade out to nothing, soft from every side"""
    Z = 256; gy, gx = np.mgrid[0:Z, 0:Z]; r = np.hypot((gx + .5) / Z * 2 - 1, (gy + .5) / Z * 2 - 1); a = (.26 * np.exp(-(r / .34) ** 2) + .12 * np.exp(-(r / .60) ** 2)) * smooth(1., .45, r); c = np.ones((Z, Z, 1)) * X('#8fe8c8'); R_ = MR * 2.9; v, n, uv, f, gr = [], [], [], [], []
    for i in range(4): th = np.radians(11 + 45 * i); s_ = V(np.cos(th), 0, -np.sin(th)); m = V(np.sin(th), 0, np.cos(th)); gr.append((i * 2, i * 2 + 2)); v += [MOON + s_ * R_ * p + V(0, R_ * q, 0) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; n += [m] * 4; uv += [(0, 1), (1, 1), (1, 0), (0, 0)]; f += [[4 * i, 4 * i + 1, 4 * i + 2], [4 * i, 4 * i + 2, 4 * i + 3]]
    return dict(name='halo', v=np.array(v), n=np.array(n), uv=np.array(uv, float), f=np.array(f), w=one(16, 'orb'), color=rgba_(c, a), emit=img_(c * .8), rough=1., double=True, blend=True, groups=gr)
SM = []; NC = 6
def wisp(p, d, n, L_, w, bone, turn, seed, mirror=True, m=18, tilt=0., wave=.35, col=None):
    """a ribbon of shadow that thins out into smoke; `turn`: how far it curls in the plane whose normal is n"""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(n, d); t = np.linspace(0, 1, m); an = turn * t ** 1.8 + wave * np.sin(t * 5.5 + seed) * t; T = d * np.cos(an)[:, None] + s_ * np.sin(an)[:, None]; C = V(*p) + np.r_[np.zeros((1, 3)), np.cumsum(T[:-1], 0)] * L_ / (m - 1) + n * (.05 * L_ * np.sin(4.2 * t + seed * 1.7) * t)[:, None]; S_ = np.cross(n, T); S_ = S_ * np.cos(tilt) + n * np.sin(tilt); w_ = w * np.interp(t, [0, .25, .6, 1], [.55, .95, 1.15, .55]); M_ = np.cross(T, S_); v = np.stack([C - S_ * w_[:, None], C + M_ * (w_ * .28)[:, None], C + S_ * w_[:, None]], 1).reshape(-1, 3); nn = unit3(np.stack([M_ - S_ * .5, M_, M_ + S_ * .5], 1).reshape(-1, 3)); j = len(SM) % 6 if col is None else col; uv = np.stack([np.tile((j + np.array([.03, .5, .97])) / NC, m), np.repeat(t * .996 + .002, 3)], 1); f = np.array([z for r in range(m - 1) for k in range(2) for a in [r * 3 + k] for z in ([a, a + 1, a + 3], [a + 1, a + 4, a + 3])]); SM.append((v, nn, uv, f, bone, mirror))
RB = np.random.default_rng(17)
def off_sail(j, us, L_, w, bn, sg=1, n_=2):
    q = K.silks[j]
    for u in us:
        k = np.where(np.abs(q['u'] - u) < .04)[0]; tip = k[np.argmax(q['h'][k])]; low = k[np.argmin(np.abs(q['h'][k] - .5))]; p, d = q['v'][tip], unit(q['v'][tip] - q['v'][low])
        for i in range(n_): sd = (-1) ** i; wisp(p - d * .34 + q['n'][tip] * .014 * (-1) ** int(u * 2), d + V(0, -.30, -.75), q['n'][tip] + V(.12 * sd, 0, 0), L_ * RB.uniform(.8, 1.2) * (1. - .35 * i), w * RB.uniform(.85, 1.2), bn, sg * RB.uniform(-.40, .40), u * 1.9 + i * 2.6, not q['mid'], tilt=.30 * (-1) ** int(u * 2), wave=.50)
off_sail(0, np.arange(.5, 6.6, .5), 1.30, .150, 'cfin', n_=2); off_sail(1, np.arange(.5, 4.6, .5), 1.10, .140, 'dfin', n_=2); off_sail(2, np.arange(.5, 2.6, .5), .74, .115, 'kfin', n_=1); off_sail(4, np.arange(.5, 6.1, .5), .68, .110, 'pfbR', n_=1)
for i, (f_, k_, L_, w_) in enumerate(((8, .60, .46, .026), (24, .78, .62, .030), (41, .66, .40, .024), (56, .86, .56, .028), (74, .74, .44, .024), (-15, .84, .58, .028), (-34, .64, .42, .024))):
    d_ = V(np.sin(np.radians(f_)), 0, np.cos(np.radians(f_))); o_ = V(0, 1.0, .30) + d_ * .52 * k_; p, n = K.hit(V(0, .80, .36), unit(o_ + V(0, -.42, 0) - V(0, .80, .36)), 1.); wisp(p - n * .012, V(0, -1, -.22) + d_ * .10, V(np.cos(np.radians(f_)), 0, -np.sin(np.radians(f_))), L_, w_, 'jaw', .55 * (-1) ** i, i * 1.7, False, tilt=.4 * (-1) ** i, wave=.55)
def night(bn, bi, one, S):
    pr = lambda q: q[:-1] + 'L' if q[-1] == 'R' and q[:-1] + 'L' in bi else q; v, n, uv, f, w, gr, o = [], [], [], [], [], [], 0
    for a, b_, c_, d, q, m in SM:
        for k in range(2 if m else 1): e_ = V(-1, 1, 1) if k else 1.; gr.append((sum(len(z) for z in f), sum(len(z) for z in f) + len(d))); v.append(a * e_); n.append(b_ * e_); uv.append(c_); f.append((d[:, ::-1] if k else d) + o); w.append(one(len(a), pr(q) if k else q) if isinstance(q, str) else (lambda g: one(len(a), q[0]) * (1 - g) + one(len(a), q[1]) * g)(smooth(q[2], q[3], c_[:, 1])[:, None].astype(np.float32))); o += len(a)
    cw = S // 4; Wd = cw * NC; y, x = np.mgrid[0:S, 0:Wd]; j = x // cw; u = (x % cw + .5) / cw * 2 - 1; t = (y + .5) / S; P3 = np.stack([u * 1.4 + j * 7.1 + .5 * np.sin(t * 6 + j), t * 3.2, j * 3.3 + t * .6], -1).reshape(-1, 3); n1 = noise3(P3, 1.3, 4).reshape(S, Wd); n2 = noise3(np.stack([u * 2.6 + j * 5.3 + .9 * np.sin(t * 7 + j * 2), t * 1.6, j * 1.7 + 0 * t], -1).reshape(-1, 3), 1., 3).reshape(S, Wd)
    ed = smooth(1.0, .45, np.abs(u + .35 * (n1 - .5))); a = ed * smooth(.0, .10, t) * smooth(1.02, .45, t + .30 * (n1 - .5)); a = a * (1 - smooth(.40, 1., t) * smooth(.60, .36, n2) * .80); a = np.clip(a * .95, 0, 1); a[:, :] *= (np.abs(u) < .97); ua = np.abs(u + .35 * (n1 - .5)); c = ramp(['#2a1a96', '#1a1470', '#0b0b38', '#04051c', '#02030f'], np.clip(t * 1.25 + .5 * (n2 - .5), 0, 1).ravel()).reshape(S, Wd, 3); rm = smooth(.40, .62, ua) * smooth(.98, .70, ua) * (1 - .55 * t); th = smooth(.945, .995, 1 - np.abs(2 * n1 - 1)) * smooth(.10, .35, t) * smooth(.60, .30, t) * .28; c = mix(c, X('#5a4ae0'), np.clip(rm, 0, 1) * .80); c = mix(c, X('#8fdcd0'), th * .42); em = c * (.05 + .42 * rm + .55 * th)[..., None]
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='nightwater', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray(np.dstack([np.asarray(im(c)), (a * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(em), rough=.60, double=True, blend=True, groups=gr)
K.extra = [drop, night, halo, lightfish]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one, 512) for g in K.extra], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('nightwater', 'airrings', 'pool', 'halo'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
        if m['name'].startswith('eye'): m['pbrMetallicRoughness']['roughnessFactor'] = .85
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ============================================================ pose
K.pose = dict(body1=[-.13, 0, .03], body0=[-.03, .06, 0], head=[-.05, .08, 0], jaw=[.0, 0, 0], body2=[0, -.04, 0], body3=[.04, -.08, 0], body4=[.08, -.12, 0], body5=[.10, -.14, 0], cfin=[.06, -.12, 0], dfin=[0, .06, .06], lure0=[.04, -.06, 0], lure1=[.03, -.06, 0], lure2=[.03, -.07, 0], lure3=[.03, -.07, 0], lure4=[.03, -.07, 0], lure5=[.02, -.06, 0], lure6=[.02, -.05, 0], orb=[.0, 0, 0], pfaR=[.0, .30, .10], pfbR=[0, .18, .10], pfaL=[.0, .25, -.30], pfbL=[0, .10, -.18])
# ============================================================ magic for the game: black water flows from the sails; ripples stay where it passes
from wonder import wonder
_sm = cKDTree(np.abs(np.vstack([q[0] for q in SM])) * V(1, 0, 0) + np.vstack([q[0] for q in SM]) * V(0, 1, 1)); _st = np.concatenate([q[2][:, 1] for q in SM])
def nw_(a, b_, k=1.):
    def f(A_, N, q, P): d, i = _sm.query(A_); return k * (d < .003) * smooth(a, b_, _st[i]), '#000000', 0.
    return f
wonder(K, shed=[nw_(.4, .8)], into='bubbles', flow=[nw_(.1, .9, .8)], trace='ripples', colors=['#070b28', '#3a25a8', '#c5f0b8'], power='orb', reach=.42)
if __name__ == '__main__': K.save(tris=44000)
