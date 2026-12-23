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
    def bead(s, o, r, pal, bone, stretch=1., d=(0, 1., 0), n=8, mirror=False):
        """A small ball, for drops and grains that ride on the wind."""
        o, d = np.asarray(o, float), un(np.asarray(d, float)); u, w = np.linspace(.001, .999, n), np.linspace(0, 1, n + 4); v = np.array([(np.sin(PI * a) * np.cos(2 * PI * b), np.cos(PI * a), np.sin(PI * a) * np.sin(2 * PI * b)) for a in u for b in w]); k = n + 4; f = np.array([t for i in range(n - 1) for j in range(k - 1) for t in ([i * k + j, i * k + j + 1, (i + 1) * k + j], [i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j])]); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * v[f[:, 0]]).sum() > 0 else f[:, ::-1]
        t = (1 - v[:, 1]) / 2; v = v + d * ((v @ d) * (stretch - 1))[:, None]; s.K.parts.append(((o + v * r, f, np.c_[t * .9995 + 2 * s.K.T(pal), np.zeros(len(v))]), 8, bone, mirror))
