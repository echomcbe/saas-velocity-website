"""Clean animal base for end-game creatures: long legs, deep chest, narrow waist, chunky sculpted fur and drawn eyes.

K = Hero('dark'); K.body(...); K.canine(...); K.freeze(); K.lock(...)/K.mane(...)/K.brush(...); K.decal(...); K.done(out, tex, skin, hard, sheet)
Everything soft is one solid sculpture (signed distance), so fur grows out of the animal instead of being stuck on.
"""
from kit import *
import json
class Hero(Kit):
    def __init__(s, name):
        super().__init__(sum(map(ord, name))); s.locks, s.dec = [], []; s.alive = .22; s.shade = (.50, .50, .66); s.fil.append(np.zeros((1, 3))); s.base = None
    # ---------------------------------------------------------------- body
    def body(s, S=1.12, L=.46, wide=1., deep=1., waist=1., limb=1., paw=1., neck=None, nr=(.165, .130, .112), head=None, H=.58, tail=None, tr=(.050, .06, .06, .05, .035, .012), hoof=False, toes=4, stance=1.):
        """Standing athlete. S height at the shoulder, L half body length, limb leg thickness. Joints end up in s.fr / s.bk, neck points in s.nk."""
        b = s.b; B = b.bone; s.S, s.L, s.H, s.G, s.leg = S, L, H, .2, S; W = wide
        N = [V(*q) for q in (neck or [(0, S * .93, L + .02), (0, S * 1.12, L + .15), (0, S * 1.27, L + .22)])]; s.nk = N; s.nb = N[0]; s.hc = V(*head) if head else N[-1] + V(0, .06, .07); hc = s.hc
        T = [V(*q) for q in (tail or [(0, S * .92, -L - .20), (0, S * .78, -L - .46), (0, S * .62, -L - .78), (0, S * .62, -L - 1.12), (0, S * .80, -L - 1.40), (0, S * 1.05, -L - 1.55)])]; s.tail = T
        B('root', None, [0, 0, 0]); B('hips', 'root', [0, S * .92, -L]); B('spine', 'hips', [0, S * .92, 0]); B('chest', 'spine', [0, S * .88, L * .8]); B('neck', 'chest', N[0]); B('head', 'neck', hc + V(0, -.10, -.14) * H); B('jaw', 'head', hc + V(0, -.12, .02) * H); p = 'hips'
        for i in range(5): p = B(f'tail{i}', p, T[i])
        fx, bx = .140 * W * stance, .138 * W * stance
        s.fr = f = [V(fx * .86, S * .80, L + .09), V(fx * 1.02, S * .555, L - .07), V(fx, S * .245, L + .015), V(fx, .095 * S, L + .025)]; s.bk = r = [V(bx * .72, S * .90, -L), V(bx * 1.10, S * .56, -L + .15), V(bx, S * .300, -L - .165), V(bx, .095 * S, -L - .105)]
        for q, c in ((-1, 'L'), (1, 'R')):
            m = V(q, 1, 1); B('fa' + c, 'chest', f[0] * m); B('fb' + c, 'fa' + c, f[1] * m); B('fc' + c, 'fb' + c, f[2] * m); B('ba' + c, 'hips', r[0] * m); B('bb' + c, 'ba' + c, r[1] * m); B('bc' + c, 'bb' + c, r[2] * m)
        # trunk: one deep teardrop chest, a tucked waist and compact hips
        b.ell('chest', [0, S * .835, L * .72], [.168 * W, .245 * deep, .275], .08, rot(-8)); b.ell('chest', [0, S * .80, L + .10], [.120 * W, .185 * deep, .150], .08); b.cap('spine', [0, S * .885, L * .35], [0, S * .925, -L * .80], .150 * waist, .122 * waist, .14); b.ell('hips', [0, S * .915, -L * 1.02], [.132 * W, .150, .200], .10)
        b.chain(['chest', 'neck'], [V(0, S * .87, L - .02)] + N[1:], nr, .10); b.chain([f'tail{min(i, 4)}' for i in range(5)], T, tr, .05); b.cap('hips', [0, S * .93, -L - .05], T[0], .085, tr[0], .08)
        g = limb
        # foreleg: shoulder blade, upper arm, clean forearm, small wrist
        b.ell('chest', [fx * .74, S * .87, L + .005], [.060 * g, .165, .118], .05, rot(-20, 0, 9)); b.ell('faR', lerp(f[0], f[1], .38) + V(.006, 0, 0), [.066 * g, .150, .092 * g], .045, rot(-34, 0, 3)); b.cap('faR', f[0], f[1], .070 * g, .056 * g, .05)
        b.ell('fbR', lerp(f[1], f[2], .22) + V(0, 0, .006), [.050 * g, .130, .058 * g], .035, rot(-8)); b.cap('fbR', f[1], f[2], .054 * g, .037 * g, .04); b.ell('fcR', f[2] + V(0, 0, .004), [.0375 * g, .050, .039 * g], .03); b.cap('fcR', f[2], f[3], .036 * g, .036 * g, .03)
        # hind leg: full thigh, tapered calf, sharp hock
        b.ell('baR', lerp(r[0], r[1], .42) + V(.004, 0, -.004), [.078 * g, .215, .130 * g], .06, rot(-26, 0, 5)); b.cap('baR', r[0], r[1], .085 * g, .060 * g, .06); b.ell('bbR', lerp(r[1], r[2], .24) + V(0, 0, -.004), [.050 * g, .125, .060 * g], .04, rot(40)); b.cap('bbR', r[1], r[2] + V(0, .012, -.010), .056 * g, .031 * g, .04)
        b.ell('bcR', r[2] + V(0, .006, -.012), [.032 * g, .040, .036 * g], .02); b.cap('bcR', r[2], r[3], .034 * g, .034 * g, .03); s.claws = []
        for bone, j in (('fcR', f[3]), ('bcR', r[3])): s.hoof(bone, j, paw, g) if hoof else s.paw(bone, j, paw, toes)
        return s
    def paw(s, bone, j, k=1., toes=4):
        c = V(j[0], .050 * k, j[2] + .038 * k); s.b.cap(bone, j, c, .036 * k, .044 * k, .03); s.b.ell(bone, c, [.056 * k, .046 * k, .066 * k], .03)
        for i in range(toes):
            a = (i - (toes - 1) / 2) / max(1, toes - 1) * 2; p = c + V(a * .044, -.008, .048 - .016 * abs(a) ** 1.5) * k; s.b.ell(bone, p, V(.0215, .030, .040) * k, .007, rot(0, a * 16)); s.claws.append((bone, p + V(a * .006, -.004, .034) * k, V(a * .26, -.10, 1.), k))
    def hoof(s, bone, j, k=1., g=1.):
        c = V(j[0], 0, j[2] + .030); s.b.cap(bone, j, c + V(0, .075, 0), .036 * g, .044 * k, .025); s.hard([c + V(0, .080, -.004), c + V(0, .050, .002), c + V(0, .012, .012), c + V(0, .001, .013)], np.array([.046, .054, .066, .064]) * k, 2, bone, n=16, seg=20, up=(0, 0, 1))
    def claw(s, size=1., mat=2):
        for bone, p, d, k in s.claws: d = unit(d); s.hard([p - d * .012 * k, p + d * .020 * k * size + V(0, .003, 0), p + d * .044 * k * size - V(0, .016 * k, 0)], np.array([.0125, .0105, .0012]) * k * size ** .5, mat, bone, n=10, seg=10)
    # ---------------------------------------------------------------- heads, in units of H, origin in the middle of the skull
    def _c(s, bone, a, c, ra, rb, k): s.b.cap(bone, s.h(*a), s.h(*c), ra * s.H, rb * s.H, k * s.H)
    def _e(s, bone, c, r, k, R=None, op=1): s.b.ell(bone, s.h(*c), np.array(r) * s.H, k * s.H, R, op)
    def canine(s, ml=1., mw=1., cheek=1., brow=1., mouth=1.):
        """Wolf and fox head: flat forehead, long square muzzle, strong angled brow."""
        z = .20 + .40 * ml; s.nz = z; c, e = s._c, s._e
        e('head', (0, .02, -.02), (.200, .185, .235), .06); e('head', (0, .080, .115), (.120, .085, .150), .08); c('head', (0, .035, .20), (0, -.038, z - .05), .092 * mw, .060 * mw, .07); e('head', (.034, -.060, z - .15), (.052 * mw, .052, .145 * ml), .05); e('head', (0, -.050, z - .035), (.056 * mw, .048, .055), .04)
        e('head', (.140, -.055, .055), (.092 * cheek, .125, .150), .08, rot(0, -12, 0)); c('head', (.040, .088, .235), (.172, .150, .105), .030 * brow, .028 * brow, .045); e('head', (0, -.016, z + .014), (.040 * mw, .031, .034), .014)
        e('jaw', (0, -.138, .14), (.088 * cheek, .052, .150), .06); c('jaw', (0, -.128, .20), (0, -.110, z - .085), .052 * mw, .032 * mw, .04)
        s.b.cut('jaw', s.h(0, -.104, z - .10), np.array([.20, .0075 * mouth, .165 * ml + .03]) * s.H, .012 * s.H, rot(4)); s.my = lambda P: s.hc[1] - .104 * s.H - np.tan(np.radians(4)) * (P[:, 2] - s.hc[2] - (z - .10) * s.H); return s
    def feline(s, ml=1., mw=1., cheek=1., brow=1., mouth=1.):
        """Lynx, lion and leopard head: round skull, short broad muzzle, wide nose bridge, strong chin."""
        z = .22 + .22 * ml; s.nz = z; c, e = s._c, s._e
        e('head', (0, .02, -.02), (.215, .195, .235), .06); e('head', (0, .075, .125), (.125, .090, .130), .08); c('head', (0, .045, .20), (0, -.010, z - .03), .080 * mw, .058 * mw, .07); e('head', (.050 * mw, -.070, z - .065), (.066 * mw, .056, .088), .035); e('head', (.150, -.050, .070), (.095 * cheek, .115, .130), .08)
        c('head', (.044, .085, .245), (.180, .142, .115), .031 * brow, .028 * brow, .045); e('head', (0, -.012, z + .012), (.046 * mw, .026, .030), .014); e('jaw', (0, -.150, .12), (.105 * cheek, .062, .130), .06); e('jaw', (0, -.146, z - .075), (.056 * mw, .042, .070), .035)
        s.b.cut('jaw', s.h(0, -.118, z - .06), np.array([.20, .0070 * mouth, .125]) * s.H, .012 * s.H, rot(3)); s.my = lambda P: s.hc[1] - .118 * s.H - np.tan(np.radians(3)) * (P[:, 2] - s.hc[2] - (z - .06) * s.H); return s
    def ear(s, base, tip, w, flat=.42, face=(.25, 0, 1), k=.03, mid=.0, inner=.70):
        """Solid cupped ear. base and tip in head units, face is where the opening looks."""
        a, e = s.h(*base), s.h(*tip); d = unit(e - a); L_ = np.linalg.norm(e - a); n = unit(V(*face) - d * np.dot(V(*face), d)); C = catmull([a - d * .05 * s.H, a + d * L_ * .32 - n * mid * L_, a + d * L_ * .68 - n * mid * L_ * .6, e], 7); R = np.interp(np.linspace(0, 1, 7), [0, .28, .6, .86, 1], [.80, 1., .74, .30, .03]) * w * s.H
        for i in range(6): s.b.slab('head', C[i], C[i + 1], R[i], R[i + 1], n, flat, (k if i == 0 else .003) * s.H)
        O = C + n * (R * flat * .95 + .002)[:, None]
        for i in range(1, 5): s.b.slab('head', O[i] - d * .0, O[i + 1], R[i] * inner, R[i + 1] * inner, n, flat * 1.35, .010 * s.H, -1)
        s.earc = getattr(s, 'earc', []) + [(O[1:6], R[1:6] * inner)]
    # ---------------------------------------------------------------- sculpted fur
    def freeze(s): s.base = s.b.arrays(); return s
    def hit(s, o, d, far=.7):
        d = unit(d); t = np.linspace(0, far, 240); f = field(s.base, np.asarray(o, float) + d * t[:, None]); i = np.nonzero(f > 0)[0]; p = np.asarray(o, float) + d * t[i[0] if len(i) else -1]; return p, grads(s.base, p[None])[0]
    def lock(s, p, flow, n, L_, w, bone, lift=.14, tip=.02, sag=.0, curl=0., flat=.40, tint=0., n_=8, k=.003):
        """One chunky pointed lock: rooted under the skin at p, flows along `flow`, lifts by `lift`, ends in a clean point."""
        f = unit(flow); n = unit(np.asarray(n, float) - f * np.dot(n, f)); sd = np.cross(f, n); P = [p - n * w * .55 - f * w * .5, p + f * L_ * .30 + n * L_ * lift, p + f * L_ * .66 + n * L_ * lift * .92 + sd * curl * L_ * .10 - V(0, sag * .35 * L_, 0), p + f * L_ + n * L_ * tip + sd * curl * L_ * .30 - V(0, sag * L_, 0)]
        C = catmull(P, n_); R = np.interp(np.linspace(0, 1, n_), [0, .25, .45, .72, .90, 1], [.70, 1., 1.02, .66, .27, .02]) * w; T = np.gradient(C, axis=0)
        for i in range(n_ - 1): m = unit(n - unit(T[i]) * np.dot(n, unit(T[i]))); s.b.slab(bone, C[i], C[i + 1], R[i], R[i + 1], m, flat, .020 if i == 0 else k, 1, 1)
        s.locks.append((catmull(C, 26), np.interp(np.linspace(0, 1, 26), np.linspace(0, 1, n_), R), sd, tint)); return C[-1]
    def mane(s, axis, rows, per, L_, w, bones, t0=0., t1=1., a0=0., a1=np.pi, grav=.35, lift=.14, tip=.02, jit=.12, flat=.40, tint=None, sag=.0, fwd=0.):
        """Rows of locks around an axis that runs from the body to the head. L_, w: number or f(t, angle). Angle 0 is the top, pi the throat. Tips point back down the axis."""
        C = catmull(axis, 60); T = np.gradient(C, axis=0)
        for r in range(rows):
            t = lerp(t0, t1, (r + .5) / rows); j = int(t * 59); d = unit(T[j]); u = unit(np.cross(d, V(1, 0, 0))); u = u if u[1] > 0 or (abs(u[1]) < .2 and u[2] < 0) else -u; bn = bones if isinstance(bones, str) else bones[min(len(bones) - 1, int(t * len(bones)))]; m = per[r] if isinstance(per, (list, tuple)) else per
            for i in range(m):
                a = lerp(a0, a1, (i + (.5 if r % 2 else 0.)) / (m - (0 if r % 2 else 1) + 1e-9)); a = min(a, a1); q = lambda z, e: z(e, a) if callable(z) else z; n = u * np.cos(a) + V(1, 0, 0) * np.sin(a); p, sn = s.hit(C[j], n); g = s.r.uniform(1 - jit, 1 + jit); fl = -d + V(0, -grav, 0) + V(0, 0, fwd * max(0., -np.cos(a)))
                if np.sin(a) < .05: fl[0] = 0; p[0] = 0; sn[0] = 0
                s.lock(p, fl, sn, q(L_, t) * g, q(w, t) * (.6 + .4 * g), bn, lift, tip, sag, s.r.uniform(-.5, .5) * (np.sin(a) > .3), flat, tint(t, a) if tint else 0.)
    def brush(s, rows, per, L_, w, t0=.12, t1=.97, lift=.20, tip=.06, flat=.40, tint=None):
        """Big full tail: rows of locks around the tail, pointing at its tip."""
        C = catmull(s.tail, 80); T = np.gradient(C, axis=0)
        for r in range(rows):
            t = lerp(t0, t1, r / max(1, rows - 1)); j = int(t * 79); d = unit(T[j]); u = unit(np.cross(d, V(1, 0, 0))); m = per
            for i in range(m):
                a = np.pi * (i + (.5 if r % 2 else 0.)) / (m - (0 if r % 2 else 1)); n = u * np.cos(a) + V(1, 0, 0) * np.sin(a); p, sn = s.hit(C[j], n, .4); q = lambda z: z(t, a) if callable(z) else z; g = s.r.uniform(.88, 1.12)
                if np.sin(a) < .05: p[0] = 0; sn[0] = 0
                s.lock(p, d, sn, q(L_) * g, q(w), f'tail{min(4, int(t * 5))}', lift, tip, 0., 0., flat, tint(t, a) if tint else 0.)
    def furmap(s, P):
        """For every point: which lock it lies on, 0 root to 1 tip, side position -1..1, darkness of the crease between locks, tint, and 1 where there is fur at all."""
        Q = np.vstack([l[0] for l in s.locks]); R = np.concatenate([l[1] for l in s.locks]); I = np.repeat(np.arange(len(s.locks)), 26); X = np.stack([l[2] for l in s.locks]); tn = np.array([l[3] for l in s.locks]); A_ = P * V(1, 1, 1); A_ = np.c_[np.abs(A_[:, 0]), A_[:, 1:]]
        D, J = cKDTree(Q).query(A_, k=14, workers=-1); E = D - R[J]; o = np.argmin(E, 1); q = np.arange(len(P)); j = J[q, o]; i = I[j]; e = E[q, o]; other = np.where(I[J] == i[:, None], 9., E).min(1); t = (j % 26) / 25.; x = ((A_ - Q[j]) * X[i]).sum(1) / (R[j] + .004)
        return dict(id=i, t=t, x=x, crease=smooth(.016, .0, other - e), tint=tn[i], on=smooth(.012, .002, e))
    # ---------------------------------------------------------------- drawn eyes: a crisp picture laid on the face, under a sculpted lid
    def decal(s, at, look, size, shape, tilt=0., lid=.012, paint=None, bone='head'):
        """shape: outline points (outward, up) in eye half-widths. The upper edge gets a real eyelid."""
        A = s.b.arrays(); d = unit(look); o = s.h(*at); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); a = np.radians(tilt); u, v = u * np.cos(a) + v * np.sin(a), v * np.cos(a) - u * np.sin(a); z = size * s.H; s.dec.append(dict(o=o, d=d, u=u, v=v, z=z, shape=np.array(shape, float), paint=paint, bone=bone))
        if lid:
            p = np.array(shape, float); top = p[:int(np.argmax(p[:, 0])) + 1]; c = catmull(np.c_[top, top[:, 0] * 0], 9)[:, :2] + V(0, .10); q = o + (u * c[:, :1] + v * c[:, 1:]) * z; q = s.drop(A, q, d)
            for i in range(8): s.b.cap(bone, q[i] - d * lid * .25 * s.H, q[i + 1] - d * lid * .25 * s.H, lid * s.H, lid * s.H * (1 if i < 7 else .5), .014 * s.H)
    def drop(s, A, q, d):
        t = np.linspace(.16, -.16, 220) * s.H; o = []
        for p in q: f = field(A, p + d * t[:, None]); i = np.nonzero(f < 0)[0]; o.append(p + d * (t[i[0]] if len(i) else 0.))
        return np.array(o)
    def _eyes(s, iris, one, S=512):
        A = s.b.arrays(); VV, NN, UU, FF, n = [], [], [], [], 0; nx, ny = 49, 37; X, Y = np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny)); K_ = len(s.dec); cols, ems = [], []
        for k, e in enumerate(s.dec):
            q = e['o'] + (X.ravel()[:, None] * e['u'] + Y.ravel()[:, None] * e['v']) * e['z']; x_, y_ = X.ravel(), Y.ravel(); p = s.drop(A, q, e['d']); dep = (p - q) @ e['d']; ins = poly(x_, y_, e['shape']) < .12; M_ = np.stack([x_ * 0 + 1, x_, y_, x_ * x_, x_ * y_, y_ * y_], 1); w_ = ins * 1.
            for _ in range(12): cf = np.linalg.lstsq(M_ * w_[:, None], dep * w_, rcond=None)[0]; rs = dep - M_ @ cf; w_ = ins * np.exp(-np.clip(rs, 0, None) / (.006 * s.H)) * np.exp(-np.clip(-rs, 0, None) / (.03 * s.H))
            # follow the face wherever it bulges through the smooth eye, except right under the upper lid, which should overlap it
            ot = e['shape'][:int(np.argmax(e['shape'][:, 0])) + 1]; ft = M_ @ cf; free = smooth(.16, .30, np.interp(x_, ot[:, 0], ot[:, 1]) - y_) * (poly(x_, y_, e['shape']) < .30); ft = ft + free * np.clip(dep - ft, 0, .05 * s.H); ft = np.maximum(ft, gaussian_filter(ft.reshape(ny, nx), 1.).ravel())
            p = q + e['d'] * ft[:, None] + e['d'] * .0035; nn = np.tile(e['d'], (len(p), 1)) + .5 * grads(A, p - e['d'] * .004); nn /= np.linalg.norm(nn, axis=1, keepdims=True);  g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); c = np.cross(p[g[0, 1]] - p[g[0, 0]], p[g[0, 2]] - p[g[0, 0]]); g = g if c @ e['d'] > 0 else g[:, ::-1]
            uv = np.c_[(X.ravel() / 3 + .5), ((.5 - Y.ravel() / 2.2) + k) / K_]
            for m in (1, -1): VV.append(p * V(m, 1, 1)); NN.append(nn * V(m, 1, 1)); UU.append(uv); FF.append((g if m > 0 else g[:, ::-1]) + n); n += len(p)
            y, x = np.mgrid[0:S, 0:S] / (S - 1); c_, m_ = eye_paint((x - .5) * 3, (.5 - y) * 2.2, e['shape'], **(e['paint'] or {})); cols.append(c_); ems.append(m_)
        C, E = np.concatenate(cols), np.concatenate(ems); col = Image.fromarray((np.dstack([srgb(C[..., :3]), C[..., 3:]]).clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack(VV), n=np.vstack(NN), uv=np.vstack(UU), f=np.vstack(FF), w=one(n, 'head'), color=col, emit=em, rough=.35)
    def done(s, out, tex, skin, hard, sheet=None, res=.0066, tris=88000, head_tex=2.8):
        if os.environ.get('DRAFT'): res, tris = .0092, 44000
        s.eyes = [1] if s.dec else []; s.finish(out, skin, hard, sheet, {}, tex, res=res, tris=tris, head_tex=head_tex); json.dump(dict(H=float(s.H), hc=[float(q) for q in s.hc]), open(out + '.json', 'w'))
    # ---------------------------------------------------------------- painting helpers
    def hp(s, P): return (P - s.hc) / s.H
    def stars(s, P, pts, size): 
        o = np.zeros(len(P)); A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]
        for c, k in zip(pts, size): d = np.abs(A_ - c); m = d.max(1) < k * 1.2; q = d[m]; r = np.linalg.norm(q, axis=1); y = q[:, 1]; h = np.sqrt(np.maximum(r * r - y * y, 0)); o[m] = np.maximum(o[m], smooth(1., .55, (np.sqrt(y / k) + np.sqrt(h / k))))
        return o
def eye_paint(x, y, shape, top='#0b6f86', low='#5ffff0', pupil='#04121c', lash='#07060f', white=None, slit=.20, tall=.62, iris=(.12, .05, .62), edge=.13, glow=.9, spark=1.):
    """Two-tone iris inside a sharp outline with a dark lash line, one highlight. Returns RGBA and glow."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2] if len(shape) > 5 else shape); d = d.reshape(n); ix, iy, ir = iris; r = np.hypot(x - ix, y - iy) / ir
    I = mix(hexc(low), hexc(top), smooth(-.35, .42, y - iy)); I = mix(I, hexc(low) * 1.2 + .05, smooth(.30, .0, np.hypot((x - ix) / 1.3, y - iy + ir * .62) / ir) * .8); W = I if white is None else mix(np.broadcast_to(hexc(white), I.shape), I, smooth(1.02, .96, r)); W = W if white is None else mix(W, hexc(top) * .25, smooth(.80, .92, r) * smooth(1.06, .98, r))
    pm = smooth(1.06, .94, np.hypot((x - ix) / (slit * ir), (y - iy) / (tall * ir)) if slit else np.full(n, 2.)); c = mix(W, hexc(pupil), pm); e = W * (glow * (1 - pm) * (smooth(1.02, .92, r) if white else 1.))[..., None]
    sh = smooth(-.30, .02, d - 0.) * smooth(-.05, .30, y); c = c * (1 - .45 * sh)[..., None]; h = smooth(1.05, .9, np.hypot((x - ix + .24 * ir) / (.17 * ir), (y - iy - .30 * ir) / (.15 * ir))) * spark; c = mix(c, V(1, 1, 1), h); e = mix(e, V(1, 1, 1), h)
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc(lash), c.shape), c, inn); e = e * inn[..., None]; up = edge * (.55 + .75 * smooth(-.25, .25, y)); return np.dstack([c, smooth(.012, -.012, d - up)]), e
