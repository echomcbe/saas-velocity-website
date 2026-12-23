# Draws ivy for the castle: four small sprays of leaves, each leaf with its own veins, bend and shadow on the leaf below.
# python -I ivy.py outdir
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; T = 1024; W = .56; rng = np.random.default_rng(12); PX = T / W
def smooth(P, n=9):
    P = np.array(P, float); o = []
    for i in range(len(P)):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % len(P)], P[(i + 2) % len(P)]
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o)
def outline(k):      # base at 0,0, tip at 0,1. k: how deep the lobes are cut
    h = [(.09, -.07), (.24, -.07), (.36, .05), (.37 - .05 * k, .17), (.5 + .06 * k, .3), (.52 + .06 * k, .37), (.36 - .04 * k, .47), (.25 - .06 * k, .6), (.1, .86)]; return smooth([(0, .04)] + h + [(0, 1)] + [(-x, y) for x, y in h[::-1]])
VE = [((0, .04), (0, .95)), ((0, .06), (.47, .33)), ((0, .06), (-.47, .33)), ((0, .05), (.28, -.01)), ((0, .05), (-.28, -.01)), ((0, .3), (.24, .5)), ((0, .3), (-.24, .5)), ((0, .52), (.13, .7)), ((0, .52), (-.13, .7)), ((.2, .175), (.36, .15)), ((-.2, .175), (-.36, .15)), ((.2, .175), (.3, .4)), ((-.2, .175), (-.3, .4))]
def veins(x, y):
    d = np.full(x.shape, 9., np.float32)
    for i, ((a, b), (c, e)) in enumerate(VE): dx, dy = c - a, e - b; t = np.clip(((x - a) * dx + (y - b) * dy) / (dx * dx + dy * dy), 0, 1); d = np.minimum(d, np.hypot(x - a - dx * t, y - b - dy * t) + (0 if i < 5 else .012) + t * .006)
    return d
def spray(n, seed):
    r = np.random.default_rng(seed); C = np.zeros((T, T, 3), np.float32); A = np.zeros((T, T), np.float32); N = np.zeros((T, T, 2), np.float32); L = []
    stem = Image.new('L', (T, T), 0); d = ImageDraw.Draw(stem)
    for j in range(5):
        a = -.6 + j * .3 + r.normal() * .08; x, y = .5 * T, .1 * T; pts = [(x, y)]
        for k in range(26): a += r.normal() * .16 - a * .02; x += math.sin(a) * T * .03; y += math.cos(a) * T * .03; pts.append((x, y))
        d.line(pts, fill=255, width=9 - j % 2 * 3, joint='curve')
        for k in range(1, 26):
            if r.random() < .82: s = -1 if k % 2 else 1; L.append((pts[k][0] / T + s * r.random() * .035, pts[k][1] / T, s * (.35 + r.random() * .75) + r.normal() * .2, 1 - k / 34))
    m = np.asarray(stem, np.float32) / 255; C[:] = (.055, .036, .02); A = m * .95
    L = [q for q in L if .1 < q[0] < .9 and q[1] < .86]; r.shuffle(L); L = L[:n]; L.sort(key=lambda q: -q[1] + r.random() * .5)
    for i, (cx, cy, a, big) in enumerate(L):
        s = (.052 + .05 * r.random()) * (.72 + .5 * big) * PX; k = r.random(); P = outline(k); P[:, 0] *= .94 + r.random() * .2; ca, sa = math.cos(a), math.sin(a); wx = P[:, 0] * ca + P[:, 1] * sa; wy = -P[:, 0] * sa + P[:, 1] * ca; X0, Y0 = cx * T, cy * T; q = [(X0 + u * s, Y0 + v * s) for u, v in zip(wx, wy)]
        x0, x1, y0, y1 = [int(v) for v in (min(p[0] for p in q) - 26, max(p[0] for p in q) + 26, min(p[1] for p in q) - 26, max(p[1] for p in q) + 30)]
        if x0 < 3 or y0 < 3 or x1 > T - 3 or y1 > T - 3: continue
        im = Image.new('L', ((x1 - x0) * 2, (y1 - y0) * 2), 0); ImageDraw.Draw(im).polygon([((u - x0) * 2, (v - y0) * 2) for u, v in q], fill=255); M = np.asarray(im.resize((x1 - x0, y1 - y0), Image.LANCZOS), np.float32) / 255; sh = np.asarray(im.resize((x1 - x0, y1 - y0)).filter(ImageFilter.GaussianBlur(9)), np.float32) / 255; sh = np.roll(np.roll(sh, 9, 0), 5, 1)
        S = (slice(y0, y1), slice(x0, x1)); C[S] *= (1 - .62 * np.clip(sh * 1.25, 0, 1))[..., None]
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); u, v = (xx - X0) / s, (yy - Y0) / s; lx = u * ca - v * sa; ly = u * sa + v * ca; dv = veins(lx, ly); h = -np.exp(-dv / .045) * .055 - .16 * lx * lx - .1 * (ly - .45) ** 2 + .012 * np.sin(lx * 19 + k * 9) * np.sin(ly * 17 + k * 5); gy, gx = np.gradient(h, 1 / s); tl = r.normal(0, .2, 2); n = np.stack([-gx + tl[0], gy + tl[1]], -1)
        tone = .7 + .55 * r.random(); young = max(0, .45 - big) * 1.2 + (r.random() < .12) * .4; base = np.array([.04, .085, .022]) * (1 - young) + np.array([.1, .165, .03]) * young; vein = np.exp(-(dv / .016) ** 2) * .55 + np.exp(-dv / .05) * .16; edge = np.clip(1 - np.asarray(im.resize((x1 - x0, y1 - y0)).filter(ImageFilter.GaussianBlur(4)), np.float32) / 255, 0, 1) * 1.1; nz = np.asarray(Image.fromarray((r.random(((y1 - y0) // 9 + 2, (x1 - x0) // 9 + 2)) * 255).astype(np.uint8)).resize((x1 - x0, y1 - y0), Image.BICUBIC), np.float32) / 255
        c = base * tone * (.8 + .42 * nz)[..., None]; c = c + (np.array([.17, .22, .095]) - c) * vein[..., None]; c = c + (np.array([.12, .13, .03]) - c) * (edge * .5 * M)[..., None]; c *= (.72 + .5 * (i / len(L)))
        C[S] += (c - C[S]) * M[..., None]; N[S] += (n - N[S]) * M[..., None]; A[S] = np.maximum(A[S], M)
    return C, A, N
def box(q, r, x): c = np.cumsum(np.pad(q.astype(np.float64), [(r + 1, r) if i == x else (0, 0) for i in range(2)], 'edge'), x); n = q.shape[x]; return (np.take(c, np.arange(n) + 2 * r + 1, x) - np.take(c, np.arange(n), x)) / (2 * r + 1)
if __name__ == '__main__':
    big = np.zeros((2 * T, 2 * T, 3), np.float32); al = np.zeros((2 * T, 2 * T), np.float32); no = np.zeros((2 * T, 2 * T, 2), np.float32)
    for k, n in enumerate((80, 74, 60, 44)): C, A, N = spray(n, 20 + k); S = (slice(k // 2 * T, k // 2 * T + T), slice(k % 2 * T, k % 2 * T + T)); big[S], al[S], no[S] = C, A, N
    h = lambda a: a.reshape(T, 2, T, 2, *a.shape[2:]).mean((1, 3)); w = al[..., None]; a = h(al); c = h(big * w) / np.maximum(h(w), 1e-4); n = h(no * w) / np.maximum(h(w), 1e-4)
    f, g = c * a[..., None], a.copy()      # leaf colour runs out under the clear part, so no dark rim shows from afar
    for r_ in (2, 4, 8, 16, 32): B = lambda q: box(box(q, r_, 0), r_, 1); fb = np.stack([B(f[..., i]) for i in range(3)], -1); gb = B(g); e = (g < .5) & (gb > 1e-3); f[e] = fb[e] / gb[e][:, None] * .999; g[e] = 1
    c = np.where(a[..., None] > .6, c, f / np.maximum(g, 1e-3)[..., None]); c[(g < .5)] = (.04, .07, .02); s = np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 0, 1) ** (1 / 2.4) - .055)
    Image.fromarray((np.dstack([s, a]).clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA').save(OUT + '/ivy.webp', quality=86, alpha_quality=90, method=6, exact=True); n = np.clip(n, -.9, .9); Image.fromarray((np.dstack([n * .5 + .5, np.clip(a, 0, 1)]) * 255 + .5).astype(np.uint8)).save(OUT + '/ivy_n.webp', quality=80, method=6)
    p = Image.new('RGB', (T, T), (120, 112, 100)); q = Image.open(OUT + '/ivy.webp'); p.paste(q, (0, 0), q); p.save(sys.argv[2] if len(sys.argv) > 2 else OUT + '/look.png')
