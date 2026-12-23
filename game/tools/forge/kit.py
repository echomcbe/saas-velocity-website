"""Shared creature kit: appealing, made-up proportions with believable materials.

A creature script describes shape (Kit methods) and paint (functions); finish() turns that into a rigged .glb.
Materials: 0 skin, 1 horn, 2 tooth or claw, 3 glow (flame, crystal), 4 tuft (fur or feather), 5 wing finger.
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forge import *
import forge
import fast_simplification as fs
unit = lambda a: np.asarray(a, float) / (np.linalg.norm(a) + 1e-12)
lerp = lambda a, b, t: a + (b - a) * t

class Kit:
    def __init__(s, seed=1): s.b = Body(); s.parts, s.sheets, s.eyes, s.fil = [], [], [], []; s.r = np.random.default_rng(seed); s.t0 = time.time()
    def say(s, *a): print(f'[{time.time() - s.t0:5.1f}s]', *a, flush=True)
    # -- four-legged base. leg: shoulder height, L: half body length, G: girth, H: head size, N: neck, limb: leg thickness, paw: paw size
    def quad(s, leg=.92, L=.46, G=.33, H=1., N=1., limb=1., paw=1., neck_up=1., chest=1.12, tail=None, tr=(.20, .16, .12, .085, .05), toes=3, waist=1., tuck=0., hump=0., hind=True):
        b = s.b; B = b.bone; s.G, s.L, s.H, s.leg = G, L, H, leg; k = G * .36; cz, hz = L * .78, -L * 1.0
        nb = V(0, leg + G * .62, cz + G * .55); hc = nb + V(0, .46 * N * neck_up + .1 * H, .24 * N + .08 * H); s.hc = hc; s.nb = nb
        B('root', None, [0, 0, 0]); B('hips', 'root', [0, leg + .03, hz]); B('spine', 'hips', [0, leg + .06, 0]); B('chest', 'spine', [0, leg + .06, cz]); B('neck', 'chest', nb); B('head', 'neck', hc + V(0, -.10, -.12) * H); B('jaw', 'head', hc + V(0, -.13, .03) * H)
        tail = tail or [V(0, leg + .06, hz - G * .75), V(0, leg - .06, hz - G * .75 - .34), V(0, leg - .18, hz - G * .75 - .70), V(0, leg - .14, hz - G * .75 - 1.06), V(0, leg + .08, hz - G * .75 - 1.36), V(0, leg + .36, hz - G * .75 - 1.50)]; s.tail = tail; p = 'hips'
        for i in range(5): p = B(f'tail{i}', p, tail[i])
        fx, bx = G * .84, G * .80; wz, fz = cz + .06, hz - .06; s.fp, s.bp = V(fx + .015, 0, wz + .05), V(bx + .02, 0, fz + .06)
        for q, c in ((-1, 'L'), (1, 'R')):
            B('fa' + c, 'chest', [q * fx * .86, leg, cz + .02]); B('fb' + c, 'fa' + c, [q * fx, leg * .56, cz - .04]); B('fc' + c, 'fb' + c, [q * (fx + .012), leg * .17, wz]); hind and B('ba' + c, 'hips', [q * bx * .8, leg, hz]); hind and B('bb' + c, 'ba' + c, [q * (bx + .02), leg * .55, hz + .13]); hind and B('bc' + c, 'bb' + c, [q * (bx + .02), leg * .27, hz - .15])
        b.ell('chest', [0, leg + .05, cz * .92], [G * .98, G * chest, G * 1.12], .1); b.ell('spine', [0, leg + .02 + tuck * G, 0], [G * .88 * waist, G * .92 * waist, L * .95], k * 1.2); b.ell('hips', [0, leg + .05 + tuck * G * .4, hz * .96], [G * .90, G * .95, G * .98], k * 1.2); hump and b.ell('chest', [0, leg + G * .75, cz * .7], [G * .62, G * .55 * hump, G * .85], k * 1.2)
        b.chain(['chest', 'neck', 'neck'], [V(0, leg + G * .30, cz + G * .30), nb, lerp(nb, hc, .55), hc + V(0, -.08, -.06) * H], [G * .78, G * .66, G * .56, G * .54], k * 1.3); b.chain([f'tail{min(i, 4)}' for i in range(6)], [V(0, leg + .07, hz - G * .35)] + tail[1:], [G * .66] + list(np.array(tr) * G / .33), k)
        m = limb; b.ell('faR', [fx * .90, leg - .02, cz], [.135 * m, .225, .185 * m], .07); b.cap('faR', [fx * .95, leg - .06, cz], [fx, leg * .56, cz - .02], .135 * m, .108 * m, .06); b.cap('fbR', [fx, leg * .57, cz - .02], [fx + .012, leg * .19, wz], .112 * m, .098 * m, .04)
        if hind: b.ell('baR', [bx * .86, leg - .07, hz + .02], [.155 * m, .275, .235 * m], .08, rot(-12, 0, 6)); b.cap('baR', [bx * .92, leg - .1, hz + .04], [bx + .02, leg * .56, hz + .11], .155 * m, .112 * m, .06); b.cap('bbR', [bx + .02, leg * .56, hz + .09], [bx + .02, leg * .30, hz - .13], .110 * m, .084 * m, .045); b.cap('bcR', [bx + .02, leg * .30, hz - .13], [bx + .02, .10, hz - .05], .084 * m, .092 * m, .04)
        s.claws = []; s._paw('fcR', s.fp + V(0, 0, .0), .150 * paw, toes); hind and s._paw('bcR', s.bp + V(0, 0, -.02), .150 * paw, toes); return s
    def _paw(s, bone, c, r, toes):
        s.b.ell(bone, c + V(0, r * .60, 0), [r * .98, r * .66, r * 1.10], .05)
        for i in range(toes): a = (i - (toes - 1) / 2) * (.62 if toes == 3 else .46); q = c + V(np.sin(a) * r * 1.12, r * .42, .02 + np.cos(a) * r * 1.05); s.b.ell(bone, q, [r * .43, r * .42, r * .54], .018, rot(0, np.degrees(a) * .8, 0)); s.claws.append((bone, q + V(np.sin(a) * r * .40, -r * .02, np.cos(a) * r * .40), V(np.sin(a) * .8, 0, np.cos(a)), r))
    def add_claws(s, size=1., mat=2):
        for bone, q, d, r in s.claws: d = unit(d); s.hard([q, q + d * r * .34 * size + V(0, r * .05, 0), q + d * r * .62 * size + V(0, -r * .28, 0)], [r * .22, r * .18, r * .02], mat, bone, n=10, seg=10)
    # -- upright base for fighters. ht: overall height, W: shoulder width, bulk: torso, arm/fist/leg: thickness, stoop: lean forward
    def biped(s, ht=1., W=1., bulk=1., arm=1., fist=1., leg=1., H=1., stoop=1., legl=1., arml=1., belly=1., tail=None, tr=(.15, .125, .10, .075, .05), toes=3, fingers=3, foot=1.):
        b = s.b; B = b.bone; s.H = H; ly = .92 * ht * legl; hy = ly; cy = hy + .42 * ht; z = .10 * stoop; s.hy, s.cy, s.W, s.bulk, s.ht = hy, cy, W, bulk, ht; nb = V(0, cy + .20 * ht, z + .12 * stoop); hc = nb + V(0, .06 * ht + .10 * H, .10 * stoop + .10 * H); s.nb, s.hc = nb, hc; s.G = .3 * bulk; s.L = .2; s.leg = hy; sx = .43 * W
        s.sh = V(sx, cy + .10 * ht, z - .04); s.elb = s.sh + V(.15 * W, -.36 * ht * arml, .02); s.wri = s.elb + V(.03 * W, -.38 * ht * arml, .17 * arml); s.kn = V(.25 * W, hy * .60, .12); s.hk = V(.265 * W, hy * .30, -.13); s.ft = V(.275 * W, 0, -.02)
        B('root', None, [0, 0, 0]); B('hips', 'root', [0, hy, -.10]); B('spine', 'hips', [0, hy + .17 * ht, -.06]); B('chest', 'spine', [0, cy, z - .06]); B('neck', 'chest', nb); B('head', 'neck', hc + V(0, -.10, -.12) * H); B('jaw', 'head', hc + V(0, -.13, .03) * H)
        tail = tail or [V(0, hy - .02, -.32), V(0, hy * .76, -.62), V(0, hy * .52, -.98), V(0, hy * .44, -1.38), V(0, hy * .62, -1.74), V(0, hy * .98, -1.94)]; s.tail = tail; p = 'hips'
        for i in range(5): p = B(f'tail{i}', p, tail[i])
        for q, c in ((-1, 'L'), (1, 'R')):
            m = V(q, 1, 1); B('fa' + c, 'chest', s.sh * m); B('fb' + c, 'fa' + c, s.elb * m); B('fc' + c, 'fb' + c, s.wri * m); B('ba' + c, 'hips', V(.17 * W, hy - .02, -.08) * m); B('bb' + c, 'ba' + c, s.kn * m); B('bc' + c, 'bb' + c, s.hk * m)
        b.ell('chest', [0, cy, z - .05], np.array([.36 * W, .30 * ht, .28]) * bulk, .1); b.ell('chest', [.15 * W, cy + .03 * ht, z + .10 * bulk], np.array([.18 * W, .17 * ht, .14]) * bulk, .07); b.ell('spine', [0, hy + .18 * ht, -.02 + .03 * belly], np.array([.255 * W, .26 * ht, .235 * belly]) * bulk, .14); b.ell('hips', [0, hy, -.10], np.array([.245 * W, .19 * ht, .21]) * bulk, .12); b.ell('chest', [0, cy + .18 * ht, z - .12], np.array([.28 * W, .16 * ht, .20]) * bulk, .12)
        b.chain(['neck', 'neck'], [nb + V(0, -.10, -.10), nb, hc + V(0, -.06, -.06) * H], [.20 * bulk, .175 * bulk, .165 * H], .09); b.chain([f'tail{min(i, 4)}' for i in range(6)], [V(0, hy, -.14)] + tail[1:], [.19 * bulk] + list(tr), .09)
        b.ell('faR', s.sh + V(.01, 0, 0), np.array([.150, .165, .150]) * arm, .09); b.cap('faR', s.sh + V(.02, -.05, 0), s.elb, .118 * arm, .092 * arm, .05); b.ell('fbR', s.elb, [.095 * arm] * 3, .03); b.cap('fbR', s.elb + V(0, -.02, .01), s.wri, .098 * arm, .105 * arm * fist, .04)
        f = .150 * fist * arm; s.f = f; hd = s.wri + V(.0, -f * .85, f * .35); s.hd = hd; b.ell('fcR', hd, [f * .92, f * .95, f * .95], .05); s.claws = []; s.kn_ = []
        for i in range(fingers): x = (i - (fingers - 1) / 2) * f * .66; a = hd + V(x, -f * .22, f * .62); e = a + V(x * .10, -f * .62, f * .30); g = e + V(0, -f * .34, -f * .22); b.cap('fcR', a, e, f * .37, f * .33, .015); b.cap('fcR', e, g, f * .32, f * .27, .012); s.kn_.append((a, e)); s.claws.append(('fcR', g, V(0, -.8, -.25), f * 1.05))
        a = hd + V(-f * .72, -f * .05, f * .40); e = a + V(-f * .12, -f * .60, f * .36); b.cap('fcR', a, e, f * .34, f * .27, .015); s.claws.append(('fcR', e, V(.2, -.8, .3), f))
        b.ell('baR', [.185 * W, hy - .12 * ht, -.04], np.array([.150, .25 * legl, .185]) * leg, .09, rot(-20, 0, 6)); b.cap('baR', [.20 * W, hy - .10, -.04], s.kn, .140 * leg, .098 * leg, .06); b.cap('bbR', s.kn + V(0, -.01, -.02), s.hk, .100 * leg, .072 * leg, .04); b.cap('bcR', s.hk, s.ft + V(0, .10, .02), .072 * leg, .085 * leg, .035); s._paw('bcR', s.ft + V(0, 0, .04), .145 * foot, toes); return s
    # -- hard-edged stone, glass and crystal (material 6): flat facets with clean edges
    def facets(s, v, f, bone, mirror=True, glow=0.):
        glow = 2. if glow else .5
        v = np.asarray(v, float); f = np.asarray(f); c = v.mean(0); n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = ((v[f].mean(1) - c) * n).sum(1) < 0; f[fl] = f[fl][:, ::-1]; n[fl] *= -1; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12; E = {}
        for i, t in enumerate(f):
            for a, b_ in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): E.setdefault((min(a, b_), max(a, b_)), []).append(i)
        for (a, b_), q in E.items():
            if len(q) < 2 or n[q[0]] @ n[q[1]] < .975: L_ = np.linalg.norm(v[a] - v[b_]); p = lerp(v[a], v[b_], np.linspace(0, 1, max(2, int(L_ / .006)))[:, None]); s.fil.append(p); mirror and s.fil.append(p * V(-1, 1, 1))
        s.parts.append(((v[f].reshape(-1, 3), np.arange(len(f) * 3).reshape(-1, 3), np.full(len(f) * 3, glow)), 6, bone, mirror))
    def hull(s, pts, bone, mirror=True, sym=False, glow=0.):
        from scipy.spatial import ConvexHull
        p = np.asarray(pts, float); p = np.vstack([p, p[p[:, 0] > 1e-4] * V(-1, 1, 1)]) if sym else p; h = ConvexHull(p); s.facets(p, h.simplices.copy(), bone, mirror and not sym, glow)
    def gem(s, c, r, bone, R=None, n=16, mirror=True, glow=0., sq=.75): d = s.r.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); d = np.sign(d) * np.abs(d) ** sq; d /= np.abs(d).max(1, keepdims=True) ** .5; p = d * np.asarray(r, float) * s.r.uniform(.86, 1.05, (n, 1)); s.hull(np.asarray(c, float) + (p if R is None else p @ np.asarray(R).T), bone, mirror, glow=glow)
    def plate(s, p, nrm, along, L_, w, th, bone, mirror=True, lift=.35, glow=0.):
        """Armour slab lying on the skin at p, its long axis along `along`, back end lifted so slabs overlap."""
        n = unit(nrm); a = unit(along - n * np.dot(along, n)); q = np.cross(n, a); j = lambda k: s.r.uniform(1 - k, 1 + k); P = [p + a * L_ * x * j(.08) + q * w * y * j(.10) + n * th * z for x, y, z in ((-.55, -.42, -.5), (-.55, .42, -.5), (.1, -.62, -.4), (.1, .62, -.4), (.72, 0, -.2 + lift), (-.5, -.30, .45), (-.5, .30, .45), (.05, -.36, .95), (.05, .36, .95), (.40, .0, 1.0 + lift), (-.15, 0, 1.15))]; s.hull(P, bone, mirror, glow=glow)
    def blade(s, pts, wid, th, bone, up=(0, 1, 0), n=6, mirror=True, jit=.10, glow=0.):
        C = catmull(pts, n); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); A = np.cross(np.asarray(up, float), T); A /= np.linalg.norm(A, axis=1, keepdims=True) + 1e-9; U = np.cross(T, A); w = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(wid)), wid); X = np.array([(1., 0), (.30, 1.), (-.55, .75), (-1., 0), (-.55, -.75), (.30, -1.)]); v, f = [], []
        for i in range(n): k = X * s.r.uniform(1 - jit, 1 + jit, (6, 1)); v += [C[i] + U[i] * w[i] * x + A[i] * th * (w[i] / max(wid)) ** .7 * y for x, y in k]
        for i in range(n - 1):
            for q in range(6): a, b_, c, d = i * 6 + q, i * 6 + (q + 1) % 6, (i + 1) * 6 + q, (i + 1) * 6 + (q + 1) % 6; f += [[a, c, b_], [b_, c, d]]
        f += [[0, q, q + 1] for q in range(1, 5)] + [[(n - 1) * 6, (n - 1) * 6 + q + 1, (n - 1) * 6 + q] for q in range(1, 5)]; v = np.array(v); f = np.array(f); fc = v[f].mean(1); ax = C[np.clip(((np.arange(len(f)) // 12)), 0, n - 1)]; nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); side = ((fc - C[cKDTree(C).query(fc)[1]]) * nn).sum(1) < 0; f[side] = f[side][:, ::-1]; s._raw(v, f, bone, mirror, glow)
    def _raw(s, v, f, bone, mirror, glow):
        for t in f:
            for a, b_ in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                if a // 6 == b_ // 6 or a % 6 == b_ % 6: p = lerp(v[a], v[b_], np.linspace(0, 1, max(2, int(np.linalg.norm(v[a] - v[b_]) / .008)))[:, None]); s.fil.append(p); mirror and s.fil.append(p * V(-1, 1, 1))
        s.parts.append(((v[f].reshape(-1, 3), np.arange(len(f) * 3).reshape(-1, 3), (np.tile(np.array([1., .65, .22, 0., .22, .65]), len(v) // 6)[f].ravel() if glow == 0 else np.full(len(f) * 3, 2.))), 6, bone, mirror))
    def proj(s, p, off=0.):
        """Slide points onto the skin, then raise them by `off`."""
        A = s.b.arrays(); p = np.atleast_2d(np.asarray(p, float)).copy()
        for _ in range(6): p -= (field(A, p) * .9)[:, None] * grads(A, p)
        return p + grads(A, p) * np.reshape(off, (-1, 1))
    def armor(s, rim, ridge, bone, th=.03, sink=.008, mirror=True, sym=False):
        """Plate that follows the skin: `rim` points sit just under it, `ridge` points stand proud."""
        H_ = s.H; s.hull(np.vstack([s.proj(rim, -sink * H_), s.proj(rim, th * .45 * H_), s.proj(ridge, th * H_)]), bone, mirror, sym)
    def lathe(s, c, axis, prof, bone, mat=1, seg=28, rough=.06, mirror=True, freq=7):
        """Turned form such as a volcano cone. prof: (radius, height) pairs; s runs 0 to 1 along the profile."""
        P = catmull(np.c_[np.asarray(prof, float), np.zeros(len(prof))], 26); y = unit(axis); x = unit(np.cross(y, V(0, 0, 1) if abs(y[2]) < .9 else V(1, 0, 0))); z = np.cross(x, y); a = np.arange(seg) / seg * 2 * np.pi; ph = s.r.uniform(0, 6, 3); rd = 1 + rough * (np.sin(a * freq + ph[0]) + .6 * np.sin(a * (freq * 2 - 1) + ph[1])); v = np.asarray(c, float) + (P[:, None, 0:1] * rd[None, :, None]) * (x * np.cos(a)[:, None] + z * np.sin(a)[:, None])[None] + (P[:, None, 1:2] + rough * .25 * P[0, 0] * np.sin(a * 3 + ph[2])[None, :, None]) * y; f = []
        for i in range(25):
            for j in range(seg): q = (j + 1) % seg; o, u, m, w = i * seg + j, i * seg + q, (i + 1) * seg + j, (i + 1) * seg + q; f += [[o, m, u], [u, m, w]]
        s.parts.append(((v.reshape(-1, 3), np.array(f), np.repeat(np.linspace(0, 1, 26), seg)), mat, bone, mirror))
    def flame(s, root, d, L_, w, bone, curl=(0, .5, 0), mirror=True, wave=.18, flat=.5, mat=3, n=13, up=(0, 1, 0)):
        d = unit(d); root = np.asarray(root, float); c = np.asarray(curl, float); sd = unit(np.cross(d, c) if np.linalg.norm(np.cross(d, c)) > 1e-3 else np.cross(d, V(1, 0, 0))); up_ = np.cross(sd, d); P = [root - d * L_ * .10, root + d * L_ * .22 - up_ * wave * L_ * .35, root + d * L_ * .50 + c * L_ * .10 + up_ * wave * L_ * .15, root + d * L_ * .78 + c * L_ * .34, root + d * L_ * .95 + c * L_ * .72]; q = sweep(P, np.array([.55, 1., .82, .46, .03]) * w, n=n, seg=8, up=up); s.parts.append((flatten(q, flat), mat, bone, mirror))
    # -- head, in units where the cranium is about 0.3 wide. ml, mw, mh: muzzle length, width, height
    def h(s, *a): return s.hc + s.H * V(*a)
    def head(s, ml=1., mw=1., mh=1., cheek=1., brow=1., cran=(.30, .265, .295), chin=1., smile=9., mouth=1., nose=1.):
        b, H, h = s.b, s.H, s.h; s.ml, s.mw, s.mh = ml, mw, mh; ez = .20 + .30 * ml; s.nosez = ez; b.ell('head', h(0, 0, 0), np.array(cran) * H, .10 * H); b.ell('head', h(0, -.085, .15 + .15 * ml), np.array([.182 * mw, .118 * mh, .08 + .17 * ml]) * H, .10 * H); b.cap('head', h(0, .035, .20), h(0, -.045 + .02 * (mh - 1), ez - .06), .105 * H * mw, .072 * H * mw, .08 * H); b.ell('head', h(0, -.050, ez - .03), np.array([.088 * mw, .064 * mh, .070]) * H * nose, .045 * H)
        b.ell('head', h(.165, -.105, .085), np.array([.125, .120, .145]) * H * cheek, .09 * H); b.cap('head', h(.045, .062, .285), h(.165, .118, .205), .030 * H * brow, .038 * H * brow, .07 * H); b.cap('head', h(.165, .118, .205), h(.258, .105, .040), .038 * H * brow, .026 * H * brow, .08 * H); b.cap('head', h(0, .085, .24), h(0, .010, .20 + .20 * ml), .050 * H, .040 * H * mw, .07 * H); b.ell('head', h(.120, -.085, .16 + .15 * ml), np.array([.075 * mw, .060, .07 + .10 * ml]) * H, .06 * H)
        b.ell('jaw', h(0, -.200, .12 + .13 * ml), np.array([.158 * mw * chin, .068, .07 + .165 * ml]) * H, .06 * H); b.ell('jaw', h(0, -.195, .16 + .27 * ml), np.array([.080 * mw * chin, .058, .055]) * H, .04 * H); b.ell('jaw', h(.105, -.185, .055), np.array([.095, .080, .115]) * H * cheek, .06 * H)
        if mouth: b.cut('jaw', h(0, -.166, .19 + .20 * ml), np.array([.30, .0085 * mouth, .10 + .235 * ml]) * H, .012 * H, rot(-smile, 0, 0)); s.my = lambda P: (-.166 + np.tan(np.radians(smile)) * ((.19 + .20 * ml) - (P[:, 2] - s.hc[2]) / H)) * H + s.hc[1]
        if nose: b.cut('head', h(.042 * mw, -.030, ez + .030), np.array([.017, .012, .024]) * H, .012 * H, rot(0, -30, 0))
    def eye(s, at=(.178, .022, .205), look=(.74, .02, .67), size=.092, upper=44, lower=57, tilt=10, fwd=.30, bulge=.70, squash=1.):
        """Finds the skin along `look`, seats an eyeball there and wraps lids around it."""
        A = s.b.arrays(); d = unit(look); o = s.h(*at) - d * .06 * s.H; t = np.linspace(0, .3 * s.H, 200); f = field(A, o + d * t[:, None]); surf = o + d * t[np.argmax(f > 0)]; R = size * s.H; c = surf - d * R * bulge; w = unit(np.cross(d, unit(np.cross(V(0, 1, 0), d)))); u = np.cross(w, d); s.b.cut('head', c, [R * .985] * 3, .010 * s.H)
        T = np.radians(tilt); g = lambda ph, al: c + R * 1.0 * unit(d * np.cos(al) + ((u * np.cos(ph) + w * np.sin(ph)) * np.cos(T) + (w * np.cos(ph) - u * np.sin(ph)) * np.sin(T) * (1 if u[0] > 0 else -1)) * np.sin(al)); up = np.radians(upper); lo = np.radians(lower)
        for i in range(12):
            a0, a1 = np.pi * i / 12, np.pi * (i + 1) / 12; al = lambda a: lerp(lo, up, np.sin(a) ** .7); s.b.cap('head', g(a0, al(a0)), g(a1, al(a1)), R * .20, None, .030 * s.H); s.b.cap('head', g(-a0, lo), g(-a1, lo), R * .150, None, .016 * s.H)
        s.eyes.append((c, R, unit(d + V(0, 0, fwd)), squash)); s.ec, s.er = c, R; u_ = u if u[0] > 0 else -u; s.eR = np.stack([u_ * np.cos(T) + w * np.sin(T), w * np.cos(T) - u_ * np.sin(T), d], 1)
    # -- hard parts
    def hard(s, pts, rad, mat, bone, mirror=True, **k): s.parts.append((sweep(pts, rad, **k), mat, bone, mirror))
    def tuft(s, root, d, length, w, bone, mat=4, bend=(0, -.25, 0), mirror=True, flat=.45, n=9, seg=8, up=(0, 1, 0)):
        d = unit(d); root = np.asarray(root, float); e = root + d * length + V(*bend) * length; m = root + d * length * .5 + V(*bend) * length * .12; s.hard([root - d * w * .6, root + d * length * .16, m, e], [w * .55, w, w * .72, w * .03], mat, bone, mirror, n=n, seg=seg, flat=1 / flat if flat > 1 else 1., up=up) if False else s.parts.append((flatten(sweep([root - d * w * .6, root + d * length * .16, m, e], [w * .55, w, w * .72, w * .03], n=n, seg=seg, up=up), flat), mat, bone, mirror))
    def on(s, o, d, far=.8):
        """Where a ray from inside the body leaves the skin, and the skin direction there."""
        A = s.b.arrays(); d = unit(d); t = np.linspace(0, far, 260); f = field(A, np.asarray(o, float) + d * t[:, None]); i = np.argmax(f > 0); p = np.asarray(o, float) + d * t[i]; return p, grads(A, p[None])[0]
    def top(s, o, U, reach=.6):
        """Highest skin point along U through o, for crests on necks, backs and thin tails."""
        t = np.linspace(-reach, reach, 400); f = field(s.b.arrays(), np.asarray(o, float) + unit(U) * t[:, None]); i = np.nonzero(f < 0)[0]; return np.asarray(o, float) + unit(U) * t[i[-1] if len(i) else 200]
    def ear(s, base, tip, w, bone='head', depth=.35, face=(0, 0, 1), inner=2, outer=3, curve=.18):
        """Cupped leaf-shaped ear: a dark back shell with a thinner coloured inside."""
        a, e = np.asarray(base, float), np.asarray(tip, float); d = unit(e - a); L_ = np.linalg.norm(e - a); fz = unit(np.asarray(face, float) - d * np.dot(face, d)); x = np.cross(d, fz)
        for off, sc_, rg in ((0., 1., outer), (.016, .84, inner)):
            c = []
            for q in (-1., -.55, 0., .55, 1.): c.append([a + x * q * w * .42 * sc_ + fz * (abs(q) * depth * w * .5 + off * L_), a + d * L_ * .36 * sc_ + x * q * w * sc_ + fz * (abs(q) ** 1.5 * depth * w + off * L_), a + d * L_ * .72 * sc_ + x * q * w * .66 * sc_ + fz * (abs(q) ** 1.5 * depth * w * .7 + off * L_ + curve * L_ * .2), a + d * L_ * (1 if rg == outer else .93) + fz * (curve * L_ * .55 + off * L_)])
            s.sheet(c, [bone] * 5, 0, 0, rg, 14, 3, end=1.)
    def lock(s, p, d, L_, w, bone, out=(0, 0, 0), droop=.3, mirror=True, flat=.40, n=7, seg=6, mat=4):
        """One thick lock of fur: rooted under the skin, lifts away, then falls."""
        d = unit(d); o_ = np.asarray(out, float); P = [p - d * w * .5 - o_ * w * .35, p + d * L_ * .30 + o_ * L_ * .14, p + d * L_ * .66 + o_ * L_ * .13 - V(0, droop * .22 * L_, 0), p + d * L_ - V(0, droop * .62 * L_, 0) + o_ * L_ * .04]; q = sweep(P, np.array([.62, 1., .74, .03]) * w, n=n, seg=seg, up=o_ if np.linalg.norm(o_) > .1 else (0, 1, 0)); s.parts.append((flatten(q, flat), mat, bone, mirror))
    def ruff(s, axis, rad, bone, rings, count, L_, w, flow=(0, 0, -1), a0=0., a1=np.pi, lift=.35, droop=.3, mat=4, var=.22):
        """Rings of overlapping locks around an axis curve, back rings first. Angle 0 is the top, pi the underside."""
        C = catmull(axis, 60); T = np.gradient(C, axis=0)
        for r in range(rings):
            t = (r + .5) / rings; j = int(t * 59); d = unit(T[j]); u = unit(np.cross(V(1, 0, 0), d)); u = u if u[1] >= -.2 else -u; bn = bone if isinstance(bone, str) else bone[min(len(bone) - 1, int(t * len(bone)))]
            for i in range(count):
                a = lerp(a0, a1, (i + .5 * (r % 2) + .25) / count); 
                if a > a1: continue
                n_ = u * np.cos(a) + V(1, 0, 0) * np.sin(a); p, sn = s.on(C[j], n_, rad); q = s.r.uniform(1 - var, 1 + var); k_ = L_(t, a) if callable(L_) else L_; s.lock(p, np.asarray(flow, float) + n_ * lift + V(0, 0, 0) + s.r.normal(size=3) * .06, k_ * q, w * (.8 + .4 * q), bn, sn, droop, mirror=np.sin(a) > .12, mat=mat)
    def shell(s, prims, bone, cut=None, mat=7, res=.006, gap=.004, tris=5000, mirror=False, under=None, skinned=None, box=None):
        """A separate solid worn over the body: masks and armour. prims(Body) adds its muscles; cut(P) returns a field to carve away (<0 is removed), so breaks can differ left to right."""
        from skimage.measure import marching_cubes
        # skinned=(thickness, region): also cover the body surface wherever region(P) < 0, which keeps masks in one piece
        q = Body(); prims(q); A2 = q.arrays(); Ab = s.b.arrays() if under is None else under; lo = np.min([np.minimum(p[2:5], p[5:8]) - max(p[8], p[9]) if p[0] == 0 else np.array(p[2:5]) - max(p[5:8]) for p in q.p if p[-1] > 0], 0) - res * 3; hi = np.max([np.maximum(p[2:5], p[5:8]) + max(p[8], p[9]) if p[0] == 0 else np.array(p[2:5]) + max(p[5:8]) for p in q.p if p[-1] > 0], 0) + res * 3; lo, hi = (lo, hi) if box is None else (np.minimum(lo, box[0]), np.maximum(hi, box[1])); lo[0] = -res * 2 if mirror else -hi[0]
        n = np.ceil((hi - lo) / res).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + np.arange(n[i]) * res for i in range(3)], indexing='ij'), -1).reshape(-1, 3); d = field(A2, g); fb = field(Ab, g)
        if skinned is not None: e = np.maximum(fb - skinned[0], skinned[1](g)); kk = skinned[2] if len(skinned) > 2 else .012; hh = np.clip(kk - np.abs(d - e), 0, None) / kk; d = np.minimum(d, e) - hh * hh * kk * .25; cu = np.array([p for p in A2 if p[-1] < 0]); cu = None if not len(cu) else cu
        if skinned is not None and cu is not None:
            for c_ in cu: one_ = c_.copy(); one_[-1] = 1; d = np.maximum(d, -field(one_[None], g))
        m = d < res * 2.5; b = np.full(len(g), 1., np.float32); b[m] = np.maximum(d[m], gap - fb[m])
        if cut is not None: b[m] = np.maximum(b[m], -cut(g[m]))
        b = b.reshape(n); b[[0, -1]] = 1; b[:, [0, -1]] = 1; b[:, :, [0, -1]] = 1; v, f, _, _ = marching_cubes(b, 0.); v = v * res + lo; f = f[:, ::-1]; v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=min(tris, len(f) - 2), agg=2); v = v.astype(float); nn = normals(v, f)
        vol = np.einsum('ij,ij->i', v[f[:, 0]], np.cross(v[f[:, 1]], v[f[:, 2]])).sum()
        if vol < 0: f = f[:, ::-1]
        s.parts.append(((v, f, np.zeros(len(v))), mat, bone, mirror)); return v
    def crest(s, pts, count, size, mat=1, lean=.75, flat=.42, start=.03, bone=None, seg=12):
        C = catmull(pts, 240); T = np.gradient(C, axis=0); zt = [q[2] for q in s.tail]
        for i in range(count):
            t = start + (i + .4) / count * (1 - start); j = int(t * 235); d = unit(T[j]); U = unit(np.cross(V(1, 0, 0), d)); p = s.top(C[j], U); a = size(t); hp = s.h(0, 0, -.2)
            b_ = bone or ('head' if p[2] > hp[2] and p[1] > s.h(0, -.05, 0)[1] else 'neck' if p[2] > s.nb[2] - s.G * .35 else 'chest' if p[2] > s.L * .3 else 'spine' if p[2] > -s.L * .5 else 'hips' if p[2] > zt[0] else f'tail{max(0, min(4, sum(p[2] < z for z in zt) - 1))}'); s.hard([p - U * a * .28, p + U * a * .42 + d * a * .15 * lean, p + U * a * .92 + d * a * lean], [a * .40, a * .29, a * .02], mat, b_, False, n=12, seg=seg, up=(1, 0, 0)); q = s.parts[-1]; s.parts[-1] = (flatten(q[0], flat), *q[1:])
    def sheet(s, curves, bones, sag=0., scallop=.15, region=0, U=22, K=8, bow=(0, -1, 0), end=.99): s.sheets.append(dict(c=[np.array(q, float) for q in curves], b=bones, sag=sag, sc=scallop, r=region, U=U, K=K, bow=V(*bow), end=end))
    # -- turn the description into a file
    def finish(s, out, skin_paint, hard_paint, sheet_paint, iris, tex=1024, res=.012, tris=26000, lids=None, head_tex=1.9):
        b = s.b; A = b.arrays(); ext = np.array([[*(np.minimum(q[2:5], q[5:8]) if q[0] != 1 else np.array(q[2:5]) - max(q[5:8])), *(np.maximum(q[2:5], q[5:8]) if q[0] != 1 else np.array(q[2:5]) + max(q[5:8]))] for q in b.p if q[-1] > 0]); lo, hi = ext[:, :3].min(0) - .3, ext[:, 3:].max(0) + .3; lo[1] = max(lo[1], -.05)
        v, f = polygonise(A, lo, hi, res); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=tris, agg=3); v = v.astype(float); v[:, 1] = np.maximum(v[:, 1], 0); n = grads(A, v); fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
        if (fn * n[f].mean(1)).sum() < 0: f = f[:, ::-1]
        s.say('sculpted', len(f)); bn = [q[0] for q in b.bones]; bi = {q: i for i, q in enumerate(bn)}; pair = lambda q, c: bi[q[:-1] + c] if q[-1] in 'LR' and q[:-1] + 'R' in bi else bi[q]; side = np.array([[pair(q, 'L'), pair(q, 'R')] for q in bn])
        if skin is forge.skin: forge.JOINT[:] = [max(.022, 2 * float(np.median(np.linalg.norm(v[f] - v[f[:, [1, 2, 0]]], axis=2)))), [bi[q] for q in ('head', 'jaw') if q in bi]]  # at least two triangles wide, or single faces turn over at a giant's shoulder. A kit with its own skin() sets its own width
        W = skin(A, v, len(bn), side)
        if hasattr(s, 'my'):  # split the lips cleanly so the mouth can open
            m = (v[:, 2] > s.h(0, 0, .12)[2]) & (v[:, 1] > s.h(0, -.34, 0)[1]); up = smooth(-.004, .004, v[:, 1] - s.my(v)); j, hd = bi['jaw'], bi['head']; t = W[:, j] + W[:, hd]; fr = smooth(s.h(0, 0, .08)[2], s.h(0, 0, .2)[2], v[:, 2]) * m; W[:, hd] = lerp(W[:, hd], t * up, fr); W[:, j] = lerp(W[:, j], t * (1 - up), fr)
        M = Mesh(); M.add(v, f, 0, None, W); one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1))
        for (q, g, sl), mat, bone, mir in s.parts:
            sl = np.asarray(sl); M.side = getattr(M, 'side', [np.zeros(len(v))]); sd_ = sl[:, 1] if sl.ndim > 1 else np.zeros(len(sl)); sl = sl[:, 0] if sl.ndim > 1 else sl; M.side += [sd_, sd_] if mir else [sd_]
            if mir: M.mirror(q, g, mat, sl, one(len(q), bone), one(len(q), bn[pair(bone, 'L')]))
            else: M.add(q, g, mat, sl, one(len(q), bone))
        sdv = np.concatenate(getattr(M, 'side', [np.zeros(len(v))])); v, f, mat, sl, W = M.done(); n = normals(v, f); n[mat == 0] = grads(A, v[mat == 0]); vs = v.copy(); q = (v[:, 2] > s.h(0, 0, -.32)[2]) & (v[:, 1] > s.h(0, -.36, 0)[1]); vs[q] = s.hc + (v[q] - s.hc) * (1 + (head_tex - 1) * smooth(0, .12, v[q][:, 2] - s.h(0, 0, -.32)[2])[:, None])
        mi, f2, uv = unwrap(vs, f, n, tex); v, n, mat, sl, W, sdv = v[mi], n[mi], mat[mi], sl[mi], W[mi], sdv[mi]; s.say('unwrapped', len(v)); S = tex; O, MK = raster(uv, f2.astype(np.int64), np.concatenate([v, n, mat[:, None], sl[:, None], sdv[:, None]], 1).astype(np.float32), S); m = MK.astype(bool); P = O[m][:, :3].astype(float); N = O[m][:, 3:6].astype(float); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; mt = np.round(O[m][:, 6]).astype(int); sv = O[m][:, 7]
        rgb, hm, ro, em = np.zeros((len(P), 3)), np.zeros(len(P)), np.full(len(P), .6), np.zeros((len(P), 3)); sk = mt == 0; s.mesh = (v, f2[(mat[f2] == 0).all(1)], n); rgb[sk], hm[sk], ro[sk], em[sk] = skin_paint(P[sk], N[sk])
        ed = np.full(len(P), 9.); q6 = mt == 6
        if q6.any(): ed[q6] = cKDTree(np.vstack(s.fil)).query(P[q6], workers=-1)[0]
        for k in [int(k_) for k_ in np.unique(mt) if k_ > 0]:  # every kind that is there, also above 9
            q = mt == k
            s.sidev = O[m][q, 8] if q.any() else None
            if q.any(): rgb[q], hm[q], ro[q], em[q] = hard_paint(k, P[q], sv[q], N[q], ed[q])
        if getattr(s, 'alive', 1):  # living skin: nothing organic is glossy, evenly coloured or perfectly smooth. Set K.alive = 0 to switch off
            a_ = getattr(s, 'alive', 1); org = ~np.isin(mt, (3, 6)); fl = np.where(sk, .62, np.where(mt == 4, .74, .50)); ro[org] = lerp(ro[org], np.maximum(fl[org], .34 + .62 * ro[org]), min(a_, 1.))
            n_a, n_b, n_c = noise3(P, 3.2, 3), noise3(P + 7, 22., 3), noise3(P + 3, 150., 2); dim = 1 - np.clip(em.max(1) * 2, 0, 1); hm[sk] = hm[sk] + a_ * (((n_c - .5) * .0016 + (n_b - .5) * .0024) * dim)[sk]
            tint = mix(V(.86, .95, 1.10), V(1.16, 1.0, .86), smooth(.3, .7, n_a)) * (1 + .34 * (n_b - .5) + .16 * (n_c - .5))[:, None]; k_ = (a_ * dim * np.where(sk, 1., np.where(org, .55, 0.)))[:, None]; rgb = rgb * (1 + (tint - 1) * k_)
        ao = occlusion(A, P, N); ao[~sk] = np.maximum(ao[~sk], .6); H_ = np.zeros((S, S)); H_[m] = hm; blur = gaussian_filter(H_, S / 300.) / np.maximum(gaussian_filter(m.astype(float), S / 300.), .05); cv = np.clip((hm - blur[m]) * 150, -1, 1); rgb = rgb * (1 + .22 * cv)[:, None]; warm = 1 - ao; rgb = rgb * mix(np.ones((len(P), 3)), V(*getattr(s, 'shade', (.80, .52, .50))), np.clip(warm * 1.05, 0, 1))
        def img(a, lin=False): q = np.zeros((S, S, 3)); q[m] = a; q = bleed(q, MK); return Image.fromarray(((q if lin else srgb(q)).clip(0, 1) * 255 + .5).astype(np.uint8))
        nm = Image.fromarray(((bleed(height_normal(H_, O[..., :3], O[..., 3:6], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8)); parts = [dict(name='skin', v=v, n=n, uv=uv, f=f2, w=W, color=img(rgb), orm=img(np.stack([ao, ro.clip(.05, 1), np.zeros(len(P))], 1), True), normal=nm, emit=img(em))]; s.say('painted')
        if s.sheets: parts.append(s._sheets(sheet_paint, bn, bi, pair, tex // 2))
        if s.eyes: parts.append(s._eyes(iris, one))
        write_glb(out, b.bones, parts); s.say('saved', os.path.basename(out), os.path.getsize(out) // 1024, 'KB', sum(len(q['f']) for q in parts), 'tris')
    def _sheets(s, paint, bn, bi, pair, S):
        VV, FF, UU, WW, base, R = [], [], [], [], 0, len(s.sheets); at = []
        for r, q in enumerate(s.sheets):
            U, K, C = q['U'], q['K'], [catmull(c, q['U']) for c in q['c']]; t = np.linspace(0, q['end'], U); n = len(C) - 1; v, u, w, f = [], [], [], []
            for i in range(n):
                for j in range(K + 1):
                    k = j / K; p = lerp(C[i], C[i + 1], k); bow = np.sin(np.pi * k); p = p + (p[0] - p) * (bow * q['sc'] * smooth(.3, 1., t))[:, None] + q['bow'] * (bow * q['sag'] * np.linalg.norm(C[i] - C[i + 1], axis=1))[:, None]; v.append(p); u.append(np.stack([np.full(U, (i + k) / n), t], 1)); m = np.zeros((U, len(bn)), np.float32); m[:, bi[q['b'][i]]] += 1 - k; m[:, bi[q['b'][i + 1]]] += k; w.append(m)
                for j in range(K):
                    for g in range(U - 1): o = base + i * (K + 1) * U + j * U + g; f += [[o, o + U, o + 1], [o + U, o + U + 1, o + 1]]
            v, u, w, f = np.vstack(v), np.vstack(u), np.vstack(w), np.array(f); uv = np.stack([.01 + u[:, 0] * .98, (r + .02 + u[:, 1] * .96) / R], 1); at.append(np.c_[v, u, np.full(len(v), q['r']), np.full(len(v), n)]); VV.append(v); FF.append(f); UU.append(uv); WW.append(w); base += len(v)
        v, f, uv, w, a = np.vstack(VV), np.vstack(FF), np.vstack(UU), np.vstack(WW), np.vstack(at); n = normals(v, f); O, MK = raster(uv, f.astype(np.int64), a.astype(np.float32), S); m = MK.astype(bool); q = O[m].astype(float); col, h, ro, em = paint(np.round(q[:, 5]).astype(int), q[:, 3], q[:, 4], np.round(q[:, 6]), q[:, :3]); H_ = np.zeros((S, S)); H_[m] = h
        def img(a_, lin=False): z = np.zeros((S, S, 3)); z[m] = a_; z = bleed(z, MK); return Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
        L = v * V(-1, 1, 1); wl = np.zeros_like(w)
        for i, b_ in enumerate(bn): wl[:, pair(b_, 'L')] += w[:, i]
        nm = Image.fromarray(((bleed(height_normal(H_, O[..., :3], O[..., :3], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8)); return dict(name='membrane', v=np.vstack([v, L]), n=np.vstack([n, n * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[:, ::-1] + len(v)]), w=np.vstack([w, wl]), color=img(col), orm=img(np.stack([np.ones(len(ro)), ro, np.zeros(len(ro))], 1), True), normal=nm, emit=img(em), double=True)
    def _eyes(s, iris, one, seg=28):
        th = np.linspace(0, np.pi, seg // 2 + 1); ph = np.linspace(0, 2 * np.pi, seg + 1); a, q = np.meshgrid(th, ph, indexing='ij'); d = np.stack([np.sin(a) * np.cos(q), np.sin(a) * np.sin(q), np.cos(a)], 2).reshape(-1, 3); g = np.array([t for i in range(seg // 2) for j in range(seg) for t in ([i * (seg + 1) + j, (i + 1) * (seg + 1) + j, i * (seg + 1) + j + 1], [i * (seg + 1) + j + 1, (i + 1) * (seg + 1) + j, (i + 1) * (seg + 1) + j + 1])]); v, n, u, f = [], [], [], []
        for c, R, look, sq in s.eyes:
            for sg in (1, -1): l = look * V(sg, 1, 1); X = unit(np.cross(V(0, 1, 0), l)); Rm = np.stack([X, np.cross(l, X), l], 1); r = d @ Rm.T; f.append(g + len(d) * len(v)); v.append(r * R + c * V(sg, 1, 1)); n.append(r); z = np.clip(d[:, 2:], -.2, 1); k = np.where(d[:, 2:] > 0, 1, 2 - np.linalg.norm(d[:, :2], axis=1, keepdims=True)); u.append(np.c_[.5 + d[:, 0] * k[:, 0] * .245, .5 - d[:, 1] * k[:, 0] * .245])
        col, em = (paint_eye2 if 'shape' in iris else paint_eye)(**iris); return dict(name='eye', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(u), f=np.vstack(f), w=one(sum(map(len, v)), 'head'), color=col, emit=em, rough=getattr(s, 'eye_rough', .85))

def flatten(q, k):
    v, f, s = q; n = len(v) - 1; rings = v[:n].reshape(-1, round(n / max(1, len(np.unique(s[:n])))), 3); c = rings.mean(1, keepdims=True); ax = rings[:, rings.shape[1] // 4] - c[:, 0]; ax = ax / (np.linalg.norm(ax, axis=1, keepdims=True) + 1e-9); d = rings - c; rings = c + d - ax[:, None] * (d * ax[:, None]).sum(2, keepdims=True) * (1 - k); return np.vstack([rings.reshape(-1, 3), v[-1:]]), f, s

def paint_eye(top='#7a1d05', low='#ffb52e', ring='#2a0905', white='#fff3df', slit=.30, tall=.62, iris=.74, glow=.35, pupil='#0a0406', S=512, shine=1.):
    """A painted storybook eye: dark top, bright bowl below, soft pupil and two catch lights."""
    y, x = np.mgrid[0:S, 0:S] / (S - 1) * 2 - 1; x, y = x / .49, y / .49; r = np.hypot(x, y); a = np.arctan2(y, x); fib = noise3(np.stack([np.cos(a) * 6, np.sin(a) * 6, r * .8], -1).reshape(-1, 3), 2.2, 3).reshape(S, S); c = mix(hexc(white), hexc(white) * V(.62, .55, .58), smooth(.1, -1., y)); I = mix(hexc(top), hexc(low), smooth(-.55, .55, y + (fib - .5) * .35)); I = I * (.80 + .45 * fib)[..., None]; bowl = np.exp(-((x / .42) ** 2 + ((y - .40) / .24) ** 2)); I = I + hexc(low) * bowl[..., None] * .55
    I = mix(I, hexc(ring), smooth(iris * .82, iris * .98, r)); c = mix(c, I, smooth(iris + .02, iris - .01, r)); p = np.hypot(x / slit, y / tall) ; c = mix(c, hexc(pupil), smooth(1.06, .92, p)); e = mix(np.zeros((S, S, 3)), I * glow, smooth(iris, iris - .1, r) * (1 - smooth(1.06, .92, p))); sh = smooth(-.30, -.85, y); c = c * (1 - .55 * sh)[..., None]
    for X, Y, R, k in ((-.27, -.33, .175, 1.), (.26, .30, .085, .75)): q = smooth(R, R * .8, np.hypot(x - X, y - Y)) * k * shine; c = mix(c, V(1, 1, 1), q); e = mix(e, V(.9, .9, .9), q)
    f = lambda z: Image.fromarray((srgb(z) * 255 + .5).astype(np.uint8)); return f(c), f(e)

def paint_eye2(top, low, shape='round', ring='#120810', white='#1a0d14', size=.42, tall=.62, iris=.92, glow=.35, pupil='#07040a', shine=1., S=512):
    """A flat, drawn eye: two-tone iris, bold rim, shaped pupil and one clean highlight. Reads as art, not glass."""
    y, x = np.mgrid[0:S, 0:S] / (S - 1) * 2 - 1; x, y = x / .49, y / .49; r = np.hypot(x, y); a = np.arctan2(y, x); T, L, W = hexc(top), hexc(low), hexc(white); I = mix(T, L, smooth(-.35, .75, y)); I = mix(I, L * 1.25 + .06, smooth(.05, -.02, np.hypot(x, y + .22) - .78) * 0 + smooth(-.03, .03, np.hypot(x, y + .30) - .80) * .85)
    I = mix(I, T * .45, smooth(-.15, -.62, y) * .8); I = mix(I, hexc(ring), smooth(iris - .17, iris - .12, r)); c = mix(np.broadcast_to(W, I.shape).copy(), I, smooth(iris + .015, iris - .015, r))
    if shape == 'slit': p = (np.abs(x) / size) ** 1.25 + (np.abs(y) / tall) ** 1.25
    elif shape == 'star': n = 4; p = r / (size * (.38 + .62 * np.abs(np.cos(a * n / 2)) ** 3.2) + 1e-6)
    elif shape == 'bar': p = ((np.abs(x) / size) ** 4 + (np.abs(y) / tall) ** 4) ** .25
    elif shape == 'heart': X, Y = x / size, -(y - .05) / size; p = 1 + ((X * X + Y * Y - .62) ** 3 - X * X * Y ** 3) * 2.2
    elif shape == 'ring': p = np.where(r < size * .34, 0., np.where(r < size * .62, 2., r / size))
    else: p = np.hypot(x / size, y / tall)
    pm = smooth(1.04, .96, p); c = mix(c, hexc(pupil), pm); e = I * (glow * smooth(iris - .12, iris - .2, r) * (1 - pm))[..., None]
    for X, Y, R, q in ((-.30, -.32, .20, 1.), (.27, .30, .085, .8)): h = smooth(R + .012, R - .012, np.hypot(x - X, y - Y)) * q * shine; c = mix(c, V(1, 1, 1), h); e = mix(e, V(.85, .85, .85), h)
    f = lambda z: Image.fromarray((srgb(z.clip(0, 1)) * 255 + .5).astype(np.uint8)); return f(c), f(e)

# ---- paint helpers ----
def plates(k, P, N, size, fade, flow, amp=.10, long=1.15, keel=.10, seed=3):
    """Big clean scales, only where fade > 0. Returns relief in metres, plate id noise and the edge line."""
    v, f, n = k.mesh; c = v[f].mean(1); keep = fade(c, n[f].mean(1)) > .02
    if not keep.any(): z = np.zeros(len(P)); return z, z, z
    sd, ss = scatter(v, f[keep], size, seed); _, i = cKDTree(v).query(sd); h, who, ed = shingles(P, N, sd, ss, flow(sd, n[i]), long, 8, keel); a = fade(P, N); r = np.random.default_rng(seed).random(len(sd))[who]; return np.clip(h, 0, 1.1) * ss[who] * amp * a * 2.2, r * a, smooth(.82, 1.0, ed) * a
def fur(k, P, N, size, flow, fade=None, amp=.07, seed=5, long=2.3):
    """Soft overlapping locks of short fur painted into relief. Returns relief, lock id and shadow between locks."""
    v, f, n = k.mesh; c = v[f].mean(1); sd, ss = scatter(v, f, size, seed); _, i = cKDTree(v).query(sd); h, who, ed = shingles(P, N, sd, ss, flow(sd, n[i]), long, 14, .30, .80); a = 1. if fade is None else fade; r = np.random.default_rng(seed).random(len(sd))[who]; return np.clip(h, 0, 1.2) * ss[who] * amp * a * 2., r, smooth(.62, 1.02, ed) * a
def grain(P, a=.0007): return (noise3(P, 150., 3) - .5) * a * 1.6 + (noise3(P, 330., 2) - .5) * a
def band(x, c, w, soft=.25): d = np.abs(x - c) / w; return smooth(1 + soft, 1 - soft, d)

def seg_d(P, a, b): a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; t = np.clip(((P - a) @ d) / (d @ d), 0, 1); return t, np.linalg.norm(P - a - t[:, None] * d, axis=1)
def lava(P, f=9., hot='#ffd23a', mid='#ff5a08', dark='#8a1204'):
    """Molten rock: bright flowing veins through a deep red crust. Returns colour and glow."""
    w = np.stack([noise3(P + o, f * .5, 3) for o in (0., 7.3, 13.1)], 1) - .5; v = 1 - np.abs(noise3(P + w * .5 / f * 2, f, 3) - .5) * 5; v = np.clip(v, 0, 1); c = mix(hexc(dark), hexc(mid), smooth(.05, .6, v)); c = mix(c, hexc(hot), smooth(.62, 1., v)); return c, c * (.55 + 1.1 * v)[:, None]
def spill(P, N, src):
    """Baked light from glowing parts onto the surfaces around them. src: (position, reach, strength)."""
    o = np.zeros(len(P))
    for c, r, k in src: d = np.asarray(c, float) - P; l = np.linalg.norm(d, axis=1); o += k * np.exp(-(l / r) ** 2) * (.35 + .65 * np.clip((d * N).sum(1) / (l + 1e-6), 0, 1))
    return o

def ribbon(k, root, d, L_, w, bones, wave=.12, droop=.25, region=0, side=None, U=22, K_=6, ph=0., taper=.35, mirror=True):
    """A flowing silk-like fin: a wavy strip that starts at root and trails along d."""
    d = unit(d); sd = unit(np.cross(d, V(0, 1, 0)) if side is None else side); up_ = np.cross(sd, d); t = np.linspace(0, 1, 9); c = []
    for q in (-1., 0., 1.): c.append(np.asarray(root, float) + d * (t * L_)[:, None] + up_ * (np.sin(t * 5.2 + ph + q * .5) * wave * L_ * t * .8)[:, None] - V(0, 1, 0) * (droop * L_ * t ** 2)[:, None] + sd * (q * w * (.30 + .9 * np.sin(np.pi * np.clip(t * .8 + .12, 0, 1))) * (1 - t * (1 - taper)))[:, None])
    k.sheet(c, [bones] * 3, .0, .10, region, U, K_)

def cracks(P, cell, seed=0, warp=.35, wid=.045):
    """Fracture lines between irregular shards. Returns line strength, shard id noise and distance to the nearest line in cells."""
    w = np.stack([noise3(P + o + seed, 2.2 / cell, 2) for o in (0., 5.1, 11.7)], 1) - .5; Q = P / cell + w * warp * 2; b = np.floor(Q).astype(np.int64); d1 = np.full(len(P), 9.); d2 = np.full(len(P), 9.); id1 = np.zeros(len(P))
    for i in range(-1, 2):
        for j in range(-1, 2):
            for l in range(-1, 2):
                c = b + np.array([i, j, l]); hs = ((c[:, 0] * 73856093) ^ (c[:, 1] * 19349663) ^ (c[:, 2] * 83492791)) + seed * 7919; r = np.stack([((hs * m_) % 1000003) / 1000003. for m_ in (1103, 7477, 3571)], 1); d = np.linalg.norm(c + r - Q, axis=1); n = d < d1; d2 = np.where(n, d1, np.minimum(d2, d)); id1 = np.where(n, r[:, 0], id1); d1 = np.where(n, d, d1)
    e = d2 - d1; return smooth(wid, wid * .35, e), id1, e

def poly(a, b, pts):
    """Signed distance to a 2D outline, negative inside."""
    p = np.asarray(pts, float); d = np.full(len(a), 9.); s = np.zeros(len(a), bool)
    for i in range(len(p)): (x0, y0), (x1, y1) = p[i], p[(i + 1) % len(p)]; ex, ey = x1 - x0, y1 - y0; t = np.clip(((a - x0) * ex + (b - y0) * ey) / (ex * ex + ey * ey + 1e-12), 0, 1); d = np.minimum(d, np.hypot(a - x0 - t * ex, b - y0 - t * ey)); c = ((y0 > b) != (y1 > b)); s ^= c & (a < (x1 - x0) * (b - y0) / (y1 - y0 + 1e-12) + x0)
    return np.where(s, -d, d)
