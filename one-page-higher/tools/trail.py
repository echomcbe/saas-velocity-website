# The journey: finds walkable trails between the stops, cuts them into the hillside and levels ground for the houses. Used by terrain.py.
import numpy as np, heapq
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def read(h, x, z, S): n = h.shape[0]; u = np.clip(np.asarray(x) / S + n / 2, 0, n - 1.01); v = np.clip(np.asarray(z) / S + n / 2, 0, n - 1.01); i = u.astype(int); j = v.astype(int); f = u - i; g = v - j; return (h[j, i] * (1 - f) + h[j, i + 1] * f) * (1 - g) + (h[j + 1, i] * (1 - f) + h[j + 1, i + 1] * f) * g
def pad(h, X, Z, x, z, r, soft, y=None, tx=0, tz=0, S=3.0):
    y = float(read(h, x, z, S)) if y is None else y; d = np.hypot(X - x, Z - z); w = 1 - smooth(r, r + soft, d); return h * (1 - w) + (y + (X - x) * tx + (Z - z) * tz) * w, y
def find(h, S, a, b, bad, steep=.24):             # the easiest way on foot from a to b, on a 6 m grid
    H = h[::2, ::2]; B = bad[::2, ::2]; n = H.shape[0]; c = S * 2; I = lambda p: (int(round(p[1] / c + n / 2)), int(round(p[0] / c + n / 2))); s, t = I(a), I(b); N = [(i, j) for i in range(-2, 3) for j in range(-2, 3) if (i, j) != (0, 0) and np.gcd(abs(i), abs(j)) == 1]; L = {q: c * np.hypot(*q) for q in N}; g = {s: 0.0}; came = {}; q = [(0.0, s)]; done = set()
    while q:
        _, p = heapq.heappop(q)
        if p in done: continue
        if p == t: break
        done.add(p); hp = H[p]
        for e in N:
            r = (p[0] + e[0], p[1] + e[1])
            if r in done or not (0 <= r[0] < n and 0 <= r[1] < n): continue
            l = L[e]; k = abs(H[r] - hp) / l; w = l * (1 + 2.4 * (k / steep) ** 2 + (30 * (k - .5) if k > .5 else 0) + 40 * B[r]); w += g[p]
            if w < g.get(r, 1e18): g[r] = w; came[r] = p; heapq.heappush(q, (w + c * np.hypot(r[0] - t[0], r[1] - t[1]), r))
    out = [t]
    while out[-1] != s: out.append(came[out[-1]])
    P = np.array([[(j - n / 2) * c, (i - n / 2) * c] for i, j in out[::-1]], float); P[0] = a; P[-1] = b; return P
def tidy(P, step=3.0, passes=3, wave=1):                   # round the corners and space the points evenly
    for _ in range(passes): Q = np.empty((2 * len(P), 2)); Q[0] = P[0]; Q[-1] = P[-1]; Q[1:-1:2] = P[:-1] * .75 + P[1:] * .25; Q[2:-1:2] = P[:-1] * .25 + P[1:] * .75; P = Q
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; s = np.linspace(0, d[-1], max(2, int(d[-1] / step))); P = np.c_[np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1])]; t = np.arange(len(P)); amp = np.minimum(1, np.minimum(t, t[::-1]) / 12) * 1.3; T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; w = np.sin(t * .37) * .6 + np.sin(t * .149 + 1) * .7; return P + np.c_[-T[:, 1], T[:, 0]] * (w * amp * wave)[:, None]
def unloop(P, h, S):                              # where two bends nearly touch, step straight across
    y = read(h, P[:, 0], P[:, 1], S); out = [0]; i = 0; n = len(P)
    while i < n - 1:
        d = np.hypot(P[i + 5:, 0] - P[i, 0], P[i + 5:, 1] - P[i, 1]); ok = np.nonzero((d < 10) & (np.abs(y[i + 5:] - y[i]) < 7))[0]; i = i + 5 + int(ok[-1]) if len(ok) else i + 1; out.append(i)
    return P[out]
def cut(h, X, Z, S, P, flat=1.9, out=8.0):          # level a path across the slope
    n = h.shape[0]; y = read(h, P[:, 0], P[:, 1], S); k = np.ones(15) / 15
    for _ in range(4): e = np.r_[np.full(7, y[0]), y, np.full(7, y[-1])]; y2 = np.convolve(e, k, 'valid'); y2[0] = y[0]; y2[-1] = y[-1]; y = y2
    F = np.repeat(np.linspace(0, 1, 3, endpoint=False), 1); A = P[:-1]; B = P[1:]; Q = np.vstack([A * (1 - f) + B * f for f in F] + [P[-1:]]); W = np.r_[np.concatenate([y[:-1] * (1 - f) + y[1:] * f for f in F]), y[-1]]; best = np.full(h.shape, 1e9); num = np.zeros(h.shape); den = np.zeros(h.shape); q = int(24 / S) + 1
    for (x, z), v in zip(Q, W):
        a = int(round(x / S + n / 2)); b = int(round(z / S + n / 2)); sl = (slice(max(0, b - q), b + q + 1), slice(max(0, a - q), a + q + 1)); D = np.hypot(X[sl] - x, Z[sl] - z); best[sl] = np.minimum(best[sl], D); k = 1 / (D * D + .5) ** 3; num[sl] += k * v; den[sl] += k
    hh = np.where(den > 0, num / np.maximum(den, 1e-30), h); w = 1 - smooth(flat, out, best); return h * (1 - w) + hh * w, best, y
def journey(h, X, Z, S, sites, run):
    s = {q['name']: q for q in sites}; places = []; put = lambda name, x, z, **k: places.append(dict(name=name, x=round(float(x), 1), z=round(float(z), 1), y=round(float(read(h, x, z, S)), 2), **k))
    # the cove: a gentle shelf under the hill, open to the sunset
    cx, cz = -398.0, 846.0; shelf = 1.2 + np.clip(X + 446, -60, 200) * .115 + np.where(X < -446, (X + 446) * .13, 0); w = (1 - smooth(46, 104, np.hypot((X - cx) * .98, (Z - cz) * .8))) ; h = h * (1 - w) + shelf * w; sand = w * (1 - smooth(-444, -430, X))
    h, _ = pad(h, X, Z, -14, 742, 17, 24, None, -.02, -.05); h, _ = pad(h, X, Z, -118, -16, 11, 20, None, 0, 0)
    bad = np.zeros_like(h); bad[h < 1.6] = 1
    for q in sites: bad[(np.abs(X - q['x']) < 40) & (Z - q['z'] < 6) & (Z - q['z'] > -16)] = 1
    A = [(-404, 838), (s['shore']['x'] + 4, s['shore']['z'] + 9)]; B = [(s['shore']['x'], s['shore']['z'] - 21), (-14, 756)]; C = [(-10, 728), (s['middle']['x'] + 3, s['middle']['z'] + 9)]; D = [(s['middle']['x'], s['middle']['z'] - 21), (-112, -6)]; E = [(-112, -26), (s['crown']['x'] - 3, s['crown']['z'] + 9)]; trails = []; camps = []; dist = np.full(h.shape, 1e9)
    for a, b in (A, B, C, D, E):
        P = tidy(unloop(tidy(find(h, S, a, b, bad), wave=0), h, S))
        for _ in range(3): h, d, y = cut(h, X, Z, S, P)
        dist = np.minimum(dist, d); trails.append(P)
    for name, k, f in (('shorecamp', 0, .6), ('ferncamp', 2, .52), ('highcamp', 3, .5)):
        P = trails[k]; best = None
        for i in range(int(len(P) * (f - .13)), int(len(P) * (f + .13))):
            t = P[min(i + 2, len(P) - 1)] - P[i - 2]; t = t / np.hypot(*t); a = float(read(h, *P[i], S))
            for sd in (1, -1):
                c = P[i] + np.array([-t[1], t[0]]) * sd * 10.5; g = [float(read(h, c[0] + 9 * np.cos(q), c[1] + 9 * np.sin(q), S)) for q in np.linspace(0, 6.28, 9)[:-1]]; near = np.hypot(*(np.vstack(trails) - c).T).min(); score = max(g) - min(g) + 2 * abs(np.mean(g) - a) + (50 if near < 9 else 0) + (50 if min(g) < 2.5 else 0)
                if best is None or score < best[0]: best = (score, c, i, a)
        _, c, i, a = best; h2, _ = pad(h, X, Z, c[0], c[1], 8.5, 13, a + .1); w = 1 - smooth(1.5, 6, dist); h = h2 * (1 - w) + h * w; h, _, _ = cut(h, X, Z, S, P[max(0, i - 14):i + 15]); put(name, c[0], c[1], tx=round(float(P[i][0]), 1), tz=round(float(P[i][1]), 1)); camps.append([tuple(P[i]), tuple(c)]); print(name, 'roughness %.1f' % best[0], c.round(), 'height %.0f' % a)
    LANES = [[(-378, 853), (-392, 849.5), (-404, 846)], [(-396, 812), (-402, 824), (-404, 838)], [(-383, 829.5), (-394, 834.5), (-403.5, 838.5)], [(-385, 881), (-396, 878), (-403, 880)], [(-391, 906), (-401, 905)], [(-404, 843), (-422, 845), (-442, 846)], [(-14, 756), (-15.5, 749), (-15.5, 736), (-10, 728)], [(-15.5, 742), (-7, 742)], [(-112, -6), (-109.5, -16), (-112, -26)], [(-110, -16), (-117.5, -16)]] + camps
    for q in LANES:
        for x, z in tidy(np.array(q, float), 1.0): a, b = int(round(x / S + 512)), int(round(z / S + 512)); sl = (slice(b - 8, b + 9), slice(a - 8, a + 9)); dist[sl] = np.minimum(dist[sl], np.hypot(X[sl] - x, Z[sl] - z) + .35)
    trails = [[[round(float(x), 1), round(float(z), 1)] for x, z in P] for P in trails]; put('harbour', cx, cz); put('tea', -14, 742); put('hut', -118, -16); return h, trails, places, dist, sand
