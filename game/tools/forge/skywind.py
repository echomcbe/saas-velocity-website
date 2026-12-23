"""Wind you can see, for the sky class: broad, soft, see-through streams of air, standing rings, small cyclones, cloud puffs.

    from skywind import Air
    air = Air(K); air.band(points, 'ringW', ...); air.ring(...); air.cyclone(...); air.puff(...)
    wonder(K, ends=[..., air.fade], into='mist' or 'light', ...)      # air.fade is what makes it see-through, so never forget it

Every part is a curved sheet whose place in the fade (0 = solid, 1 = gone) is stored for each point: solid along the middle, gone at both edges and ends,
with three or four broad streaks along the way it blows. A part on a bone called ring* turns by itself in the game when it is flat and stands round that bone."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
from forge import *
PI = np.pi; lerp = lambda a, b, t: a + (b - a) * t; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); un = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)
def resample(C, m): l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; t = np.linspace(0, l[-1], m); return np.stack([np.interp(t, l, C[:, k]) for k in range(3)], 1)

class Air:
    def __init__(s, K, colors=('#e4ecfa', '#c0d3f5', '#a3bff0', '#93b2ec'), glow=.07):
        s.K, s.P, s.E, s.tree = K, [], [], None; old = list(K.pals.values()); K.pal('wind_', list(colors), glow=(glow, glow), rough=.8); K.pal('puff_', ['#ffffff', '#eaf4ff', '#b9d6fa'], glow=(.24, .24), rough=.8)
        for q in old:   # creatures add words of their own to a palette; here they all stand at nothing
            for k, v in q.items():
                for n in ('wind_', 'puff_'): K.pals[n].setdefault(k, 0 if isinstance(v, (int, float)) else None)
    def bone(s, name, parent, o):
        n = [q[0] for q in s.K.b.bones]
        if name not in n: s.K.b.bone(name, parent, o)
        return name
    def fade(s, A, N, q, P):
        if s.tree is None: s.tree = cKDTree(np.vstack(s.P)); s.val = np.concatenate(s.E)
        d, j = s.tree.query(P, distance_upper_bound=1.5e-3, workers=2); ok = np.isfinite(d); return np.where(ok, s.val[np.minimum(j, len(s.val) - 1)], 0.), 0, 0
    def _add(s, v, f, t, x, e, bone, pal, mirror):
        s.K.parts.append(((v, f, np.c_[np.clip(t, 0, 1) * .9995 + 2 * s.K.T(pal), x]), 8, bone, mirror)); s.P.append(v); s.E.append(e); s.tree = None
        if mirror: s.P.append(v * np.array([-1., 1, 1])); s.E.append(e)
    def band(s, C, side, width, bone, e0=.05, e1=.34, edge=.60, arc=.30, streaks=3.5, sway=.20, fold=.09, twist=0, m=None, nx=11, ends=(.16, .22), seed=0., closed=False, mirror=False, pal='wind_', col=None):
        """C: the way of the wind (any number of points). side: which way its width lies, one vector or one per point. width: half width in metres, a number or a list along the way.
        It is one unbroken cloth of air with long folds. e0: how gone the crests of the folds are (.05 solid, .3 a breath), e1: the valleys between them, edge: where across the width the fade to nothing begins.
        twist: how often the folds wind round the sheet along the way, whole numbers for a closed ring. ends: how much of the length fades in and out. arc: how much the sheet is hollowed, fold: how deep the folds are, streaks: twice their number."""
        C = np.asarray(C, float); L = np.linalg.norm(np.diff(C, axis=0), axis=1).sum(); m = m or int(np.clip(L / .045, 24, 200)); src = np.linspace(0, 1, len(C)); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))] / L; t = np.linspace(0, 1, m); D = np.asarray(side, float); D = np.tile(D, (len(C), 1)) if D.ndim == 1 else D
        C2 = resample(C, m); D = np.stack([np.interp(t, l, D[:, k]) for k in range(3)], 1); T = np.gradient(C2, axis=0)
        if closed: T[0] = T[-1] = C2[1] - C2[-2]
        T = un(T); D = un(D - T * (D * T).sum(1)[:, None]); n = un(np.cross(T, D)); W = np.full(m, float(width)) if np.isscalar(width) else pch(np.linspace(0, 1, len(width)), width)(t); X = np.linspace(-1, 1, nx)
        u = t * L; fo = np.stack([.5 + .5 * np.cos(2 * PI * (streaks * x * .5 + seed + twist * t + sway * np.sin((2 * PI * t if closed else u * 1.7) + seed * 9))) for x in X])
        G = np.stack([C2 + D * (W * x)[:, None] + n * (W * (arc * (.5 - x * x) + fold * (fo[i] - .5)))[:, None] for i, x in enumerate(X)]); E = lerp(e1, e0, fo ** 1.7); E = E + (1.03 - E) * smooth(edge, 1., np.abs(X))[:, None]
        if not closed: g = np.maximum(smooth(ends[0], 0, t), smooth(1 - ends[1], 1, t)); E = E + (1.05 - E) * g[None]
        E = np.clip(E, .03, 1.); a = nx; f = np.array([q for i in range(a - 1) for j in range(m - 1) for q in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])])
        v = G.reshape(-1, 3); nn = np.tile(n, (a, 1)); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]; xx = np.abs(np.repeat(X, m)); tt = np.clip((E.ravel() - e0) / .45, 0, 1) if col is None else np.tile(np.interp(t, np.linspace(0, 1, len(col)), col), a)
        s._add(np.vstack([v + nn * .0012, v - nn * .0012]), np.vstack([f, f[:, ::-1] + len(v)]), np.r_[tt, tt], np.r_[xx, xx], np.r_[E.ravel(), E.ravel()], bone, pal, mirror); return C2
    def ring(s, o, axis, R, width, bone, parent='chest', flare=.35, turn=1.0, start=0., wob=.03, m=None, mirror=False, **k):
        """A ring of air standing round o. flare: 0 = a wall, 1 = a flat disc. turn: how far round it goes, its ends fade out into each other."""
        o, axis = np.asarray(o, float), un(np.asarray(axis, float)); a0 = un(np.cross(axis, (0, 0, 1.) if abs(axis[2]) < .9 else (1., 0, 0))); a1 = np.cross(axis, a0); s.bone(bone, parent, o)
        if mirror: s.bone(bone[:-1] + 'L', parent[:-1] + 'L' if parent[-1] == 'R' else parent, o * np.array([-1., 1, 1]))
        a = start + 2 * PI * turn * np.linspace(0, 1, 160); r = a0 * np.cos(a)[:, None] + a1 * np.sin(a)[:, None]; cl = turn == 1
        if cl: k.setdefault('twist', 1); k.setdefault('sway', .10); q = np.zeros(160)
        else: k.setdefault('ends', (.30, .30)); q = np.linspace(-.5, .5, 160) * (turn - 1 + .12)
        return s.band(o + r * (R * (1 + wob * np.sin((2 if cl else 3) * a)))[:, None] + axis * (q * width * 1.6)[:, None], axis * (1 - flare) + r * flare, width, bone, mirror=mirror, m=m, closed=cl, **k)
    def cyclone(s, o, down, R, h, bone, parent, n=3, mirror=True, e0=.08, **k):
        """A small whirlwind that hangs from o: n turning rings, wide above, a tail below. bone: name without number and side."""
        o, down = np.asarray(o, float), un(np.asarray(down, float)); side = un(np.cross(down, (0, 0, 1.)))
        for i in range(n):
            q = i / max(1, n - 1); r = R * (1 - .74 * q ** .85); w = h / n * .56 * (1 - .10 * q); s.ring(o + down * h * (q * .84) + side * R * .22 * np.sin(q * 3.4), -down + side * .16 * (-1) ** i, r, w, f'{bone}{i + 1}' + ('R' if mirror else ''), parent, flare=.34 - .10 * q, mirror=mirror, e0=e0 + .02 * q, streaks=2.2, seed=.37 * i, nx=9, m=40, **k)
    def wisp(s, o, d, wind, L, w, bone, n=3, mirror=True, seed=0., e0=.05, e1=.40, pal='puff_', **k):
        """A soft cloud that grows out of a point: n short broad sheets that start along d and are bent over by the wind."""
        o, d, wind = np.asarray(o, float), un(np.asarray(d, float)), un(np.asarray(wind, float)); a0 = un(np.cross(d, wind + (.01, .02, .03))); t = np.linspace(0, 1, 24)
        for i in range(n):
            a = PI * (i / n) + .5; sd = a0 * np.cos(a) + un(np.cross(d, a0)) * np.sin(a); k_ = 1 - .16 * i; off = sd * w * .28 * (i - (n - 1) / 2)
            C = o + (d * (t * (1 - .45 * t))[:, None] + wind * (.62 * t ** 1.8)[:, None]) * L * k_ + off * smooth(0, .5, t)[:, None]; s.band(C, sd, np.array([.22, .62, .92, 1., .86, .50]) * w * k_, bone, e0=e0, e1=e1, edge=.12, arc=.45, streaks=1.2, fold=.05, sway=.10, ends=(.14, .72), nx=9, m=22, seed=seed + .3 * i, mirror=mirror, pal=pal, **k)
    def halo(s, o, axis, r0, r1, bone, pal, beams=9, beam=.6, e0=.10, power=1., m=108, nr=8, mirror=False, start=0.):
        """A soft corona: a flat ring of light round o that is full at r0 and gone at r1, and further out in a few broad faint beams."""
        o, axis = np.asarray(o, float), un(np.asarray(axis, float)); a0 = un(np.cross(axis, (0, 1., .1))); a1 = np.cross(axis, a0); a = np.linspace(0, 2 * PI, m + 1); q = np.linspace(0, 1, nr); far = r1 * (1 + beam * (.5 + .5 * np.cos(beams * a + start)) ** 1.5 * (.78 + .22 * np.cos(2 * a + start)))
        G = np.stack([o + (a0 * np.cos(a)[:, None] + a1 * np.sin(a)[:, None]) * lerp(r0, far, x)[:, None] for x in q]); E = np.repeat(lerp(e0, 1.03, q ** power)[:, None], m + 1, 1); M = m + 1; f = np.array([t for i in range(nr - 1) for j in range(m) for t in ([i * M + j, (i + 1) * M + j, i * M + j + 1], [(i + 1) * M + j, (i + 1) * M + j + 1, i * M + j + 1])]); v = G.reshape(-1, 3); f = f if np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]) @ axis > 0 else f[:, ::-1]
        tt = np.repeat(q, M); s._add(np.vstack([v + axis * 6e-4, v - axis * 6e-4]), np.vstack([f, f[:, ::-1] + len(v)]), np.r_[tt, tt], np.zeros(2 * len(v)), np.r_[E.ravel(), E.ravel()], bone, pal, mirror)
    def puff(s, balls, bone, res=.014, tris=900, e0=.10, e1=.62, mirror=True, seed=3, bumps=4, pal='puff_', far=(.35, 1.02)):
        """A small cloud: (centre, radius) balls. Dense inside, its rim goes over into air."""
        rng = np.random.default_rng(seed); q = [(np.asarray(o, float), r) for o, r in balls]; q += [(o + un((rng.normal(size=3) * (1, .6, 1) + (0, .7, 0))) * r * .74, r * rng.uniform(.34, .52)) for o, r in list(q) for _ in range(bumps)]
        def fn(B): [B.ell('x', o, [r, r, r * .9], .02) for o, r in q]
        s.K.shell(fn, bone, mat=8, res=res, gap=-9., tris=tris); v, g = s.K.parts.pop()[0][:2]; c = np.mean([o for o, _ in balls], 0); r = max(np.linalg.norm(o - c) + r for o, r in balls); y = (v[:, 1] - c[1]) / r; d = np.linalg.norm(v - c, axis=1) / r; s._add(v, g, np.clip(.5 - .5 * y, 0, 1), np.zeros(len(v)), np.clip(lerp(e0, e1, smooth(*far, d)), .03, 1), bone, pal, mirror)
    def cloud(s, o, along, front, L, H, bone, pal='puff_', n=None, seed=1, thick=.55, e0=.03, rim=.16, foot=.26, nu=50, nv=30, mirror=True, light=(.25, .85, .45), tail=0., up=None):
        """One soft cumulus as a painter does it: a cushion of round heads over a flat dark foot, full in the middle, its whole outline goes over into air. along: its long way, front: the side it shows, L and H: length and height in metres,
        up: which way the heads grow, if not simply up. rim: how wide the soft outline is (part of H), foot: how high the foot fades, tail: how much it thins out along its way. The colour runs from the lit heads (palette start) to the dark foot (palette end)."""
        from scipy.ndimage import distance_transform_edt, gaussian_filter
        rng = np.random.default_rng(seed); o, a = np.asarray(o, float), un(np.asarray(along, float)); fr = un(np.asarray(front, float) - a * (np.asarray(front, float) @ a)); up_ = np.cross(fr, a); up = up_ * (np.sign(up_ @ np.asarray(up, float)) or 1.) if up is not None else up_ if up_[1] > 0 else -up_; Q = 6; n = n or int(np.clip(round(1.7 * L / H) + 1, 5, 11))
        X, Y = np.meshgrid(np.linspace(-.62, .62, (nu - 1) * Q + 1) * L, np.linspace(-.25, 1.15, (nv - 1) * Q + 1) * H, indexing='ij'); du, dv = X[1, 0] - X[0, 0], Y[0, 1] - Y[0, 0]; qs, hs, c = [], [], []
        for i in range(n):   # big heads, highest a little before the middle
            q = (i + .5) / n; x = (q - .5) * L * .84; hgt = (np.sin(PI * q ** .85) ** .7) * (1 - tail * q) * rng.uniform(.80, 1.12); r = max(H * .36 * lerp(.6, 1., hgt), L / n * .64) * (1 - .3 * tail * q); qs.append(x); hs.append(H * hgt); c.append((x, max(r * .3, H * hgt - r), r))
        c += [(x + np.cos(b) * r * .80, y + np.sin(b) * r * .80, r * rng.uniform(.34, .52)) for x, y, r in list(c) for b in rng.uniform(-.1, PI + .1, 4)]   # and small ones on their backs
        k = .035 * H; ins = np.stack([r - np.hypot(X - x, Y - y) for x, y, r in c]).max(0); env = np.interp(X, qs, hs, left=0, right=0) * .72; M = ((ins > 0) & (Y > -.02 * H)) | ((Y > 0) & (Y < env)); ds = gaussian_filter(distance_transform_edt(M, sampling=(du, dv)), Q * .35)
        Z = np.stack([np.sqrt(np.clip(r * r - (X - x) ** 2 - (Y - y) ** 2, 0, None)) for x, y, r in c]); m = Z.max(0); z = m + k * np.log(np.exp((Z - m) / k).sum(0)); base = H * .34 * smooth(0, .30 * H, ds); z = np.maximum(z - k * np.log(len(c)) * .6, base) * smooth(0, .10 * H, ds)
        for x, y, r in [(x + rng.uniform(-.7, .7) * r, y + rng.uniform(-.3, .7) * r, r * rng.uniform(.34, .55)) for x, y, r in c[:n] for _ in range(2)]: z = np.maximum(z, np.interp(np.hypot(X - x, Y - y) / r, [0, 1], [1., 1.]) * z[np.abs(X[:, 0] - x).argmin(), np.abs(Y[0] - y).argmin()] * .80 + np.sqrt(np.clip(r * r - (X - x) ** 2 - (Y - y) ** 2, 0, None)) * .9 - 9. * (np.hypot(X - x, Y - y) > r)) * (ds > 0)   # and some that swell towards you
        z = gaussian_filter(z, Q * .45); nz = un(np.stack([-np.gradient(z, du, axis=0), -np.gradient(z, dv, axis=1), np.ones(z.shape)], 2)); lit = np.clip(nz @ un(np.asarray(light, float)), 0, 1); hy = np.clip(Y / H, 0, 1); T = np.clip(1.00 - .62 * lit * smooth(-.15, .50, hy) - .42 * hy, 0, 1)
        E = lerp(1.03, e0, smooth(0, rim * H, ds)); E = np.maximum(E, lerp(1.0, e0, smooth(-.10 * H, foot * H, Y - H * (.07 * np.sin(X / H * 5.1 + seed) + .05 * np.sin(X / H * 11.3 + 2 * seed))))); E = np.maximum(E, 1.02 * smooth(.42, 1.0, np.abs(X) / (L * .58)) ** 1.4); X, Y, z, T, E = [q[::Q, ::Q] for q in (X, Y, z, T, E)]
        G = o + X[..., None] * a + Y[..., None] * up; w = np.arange(nu * nv).reshape(nu, nv); f = np.concatenate([np.stack([w[:-1, :-1], w[1:, :-1], w[:-1, 1:]], 2).reshape(-1, 3), np.stack([w[1:, :-1], w[1:, 1:], w[:-1, 1:]], 2).reshape(-1, 3)]); ok = (E.ravel()[f] < .80).any(1); f = f[ok]
        v0, v1 = (G + fr * (z * thick + .002)[..., None]).reshape(-1, 3), (G - fr * (z * thick * .8 + .002)[..., None]).reshape(-1, 3); g = f if np.cross(v0[f[:, 1]] - v0[f[:, 0]], v0[f[:, 2]] - v0[f[:, 0]]).sum(0) @ fr > 0 else f[:, ::-1]; use, inv = np.unique(g, return_inverse=True); g = inv.reshape(-1, 3); v0, v1, T, E = v0[use], v1[use], T.ravel()[use], np.clip(E.ravel()[use], .03, 1)
        s._add(np.vstack([v0, v1]), np.vstack([g, g[:, ::-1] + len(v0)]), np.r_[T, T], np.zeros(2 * len(v0)), np.r_[E, E], bone, pal, mirror); return 2 * len(g) * (2 if mirror else 1)
    def bank(s, spots, front, bone, pal='puff_', seed=1, e0=.26, soft=.02, deep=.34, dark=.0, m=14, own=.20, light=(.25, .9, .35), mirror=True):
        """Real cloud: many small soft puffs, one in front of the other, each full in its middle and gone at its rim, so that you look into it and through its edge.
        spots: (centre, radius) list. deep: how far a puff swells towards you, soft: where its fade begins, own: how much each puff is lit for itself (little = one mass, much = grapes), dark: how much darker the whole bank is. Lit on its back, dark under its foot (palette start to end)."""
        rng = np.random.default_rng(seed); fr = un(np.asarray(front, float)); a0 = un(np.cross((0, 1., 0), fr)); a1 = np.cross(fr, a0); C = np.array([o for o, r in spots], float); R_ = np.array([r for o, r in spots]); al_ = un(np.cross((0, 1., 0), fr)); xs_ = np.linspace((C @ al_ - R_).min(), (C @ al_ + R_).max(), 40); g_ = np.abs(xs_[:, None] - (C @ al_)[None]) / (R_[None] * 1.25); w_ = np.exp(-g_ ** 2 * 1.2); top_ = ((C[:, 1] + .62 * R_) * w_ ** 2).sum(1) / (w_ ** 2).sum(1) * .5 + .5 * np.where(g_ < 1.6, C[:, 1] + .62 * R_, -9.).max(1); bot_ = np.where(g_ < 1.6, C[:, 1] - .62 * R_, 9.).min(1); top_ = np.maximum(np.where(top_ < -5, bot_, top_), bot_ + R_.mean() * .8); lt = un(np.asarray(light, float)); qs = np.array([0, .34, .62, .84, 1.]); a = np.linspace(0, 2 * PI, m + 1)
        for o, r in zip(C, R_):
            ph = rng.uniform(0, 2 * PI, 3); rim = 1 + .13 * np.cos(3 * a + ph[0]) + .09 * np.cos(5 * a + ph[1]); rim[-1] = rim[0]; d = a0 * np.cos(a)[:, None] * rng.uniform(1.05, 1.45) + a1 * np.sin(a)[:, None]; dz = rng.uniform(-.3, .3) * r; k = rng.uniform(.8, 1.); e_ = e0 + rng.uniform(0, .16); M = m + 1
            f = np.array([t for i in range(len(qs) - 1) for j in range(m) for t in (([i * M + j, (i + 1) * M + j, i * M + j + 1],) if i else ()) + ([(i + 1) * M + j, (i + 1) * M + j + 1, i * M + j + 1],)]); V_, T_, E_ = [], [], []
            for sg in (1, -1):
                v = np.stack([o + d * (r * q * lerp(1, rim, q))[:, None] + fr * (dz + sg * (.0015 + r * deep * k * np.sqrt(max(0, 1 - q * q)))) for q in qs]).reshape(-1, 3); nn = un(v - o); hy = (v[:, 1] - np.interp(v @ al_, xs_, bot_)) / (np.interp(v @ al_, xs_, top_) - np.interp(v @ al_, xs_, bot_)); V_.append(v); T_.append(np.clip(1.02 + dark - .92 * np.clip(hy, 0, 1) ** .8 - own * (nn @ lt) * np.repeat(qs, M), 0, 1)); E_.append(np.repeat(np.clip(lerp(e_, 1.04, np.clip((qs - soft) / (1 - soft), 0, 1) ** 1.15), .03, 1), M))
            g = f if np.cross(V_[0][f[:, 1]] - V_[0][f[:, 0]], V_[0][f[:, 2]] - V_[0][f[:, 0]]).sum(0) @ fr > 0 else f[:, ::-1]; s._add(np.vstack(V_), np.vstack([g, g[:, ::-1] + len(V_[0])]), np.concatenate(T_), np.zeros(2 * len(V_[0])), np.concatenate(E_), bone, pal, mirror)
    def part(s, fade_):
        """Makes the last part that was added see-through as well, by your own rule: fade_(t from root to tip, |x| across, points) -> 0 solid .. 1 gone."""
        (v, f, q), _, _, mirror = s.K.parts[-1]; t = np.mod(q[:, 0], 2.) ; e = np.clip(fade_(t, q[:, 1], v), 0, 1); s.P.append(v); s.E.append(e); s.tree = None
        if mirror: s.P.append(v * np.array([-1., 1, 1])); s.E.append(e)
    def bead(s, o, r, pal, bone, stretch=1., d=(0, 1., 0), n=8, mirror=False):
        """A small ball, for drops and grains that ride on the wind."""
        o, d = np.asarray(o, float), un(np.asarray(d, float)); u, w = np.linspace(.001, .999, n), np.linspace(0, 1, n + 4); v = np.array([(np.sin(PI * a) * np.cos(2 * PI * b), np.cos(PI * a), np.sin(PI * a) * np.sin(2 * PI * b)) for a in u for b in w]); k = n + 4; f = np.array([t for i in range(n - 1) for j in range(k - 1) for t in ([i * k + j, i * k + j + 1, (i + 1) * k + j], [i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j])]); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * v[f[:, 0]]).sum() > 0 else f[:, ::-1]
        t = (1 - v[:, 1]) / 2; v = v + d * ((v @ d) * (stretch - 1))[:, None]; s.K.parts.append(((o + v * r, f, np.c_[t * .9995 + 2 * s.K.T(pal), np.zeros(len(v))]), 8, bone, mirror))
