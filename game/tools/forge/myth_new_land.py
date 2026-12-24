"""Views into another land, drawn from a real height field by marching each column front to back: every ridge stands in front of the next one. Used by the wings of myth_space_n2."""
import numpy as np
from numba import njit
from scipy.ndimage import gaussian_filter
from myth_new_kit import noise, smooth, lerp
hx = lambda c: np.array([int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)])

@njit
def _fill(img, ys, col):
    n, m = ys.shape; H = img.shape[0]
    for j in range(m):
        low = H
        for i in range(n):
            y = int(ys[i, j])
            if y < low:
                for k in range(max(y, 0), low): img[k, j] = col[i, j]
                low = max(y, 0)

def march(img, N, asp, hz, cam, hfun, cfun, z0=2.2, z1=90., steps=900):
    zs = z0 * (z1 / z0) ** np.linspace(0, 1, steps); u = (np.arange(N) / (N - 1) - .5) * asp; X = u[None] * zs[:, None]; Z = zs[:, None] * np.ones((1, N)); h = hfun(X, Z); col = cfun(X, Z, h)
    ys = (hz + (cam - h) / Z) * (N - 1); _fill(img, ys, col); return img
def n2(X, Z, f, o=4, seed=0.): return noise(np.stack([X, Z, 0 * X], -1).reshape(-1, 3), f, o, seed).reshape(X.shape)
def stars(N, g, spec):
    st = np.zeros((N, N))
    for n_, br, sg in spec: a = np.zeros((N, N)); a[g.integers(0, N, n_), g.integers(0, N, n_)] = br * (.4 + g.random(n_)); st += gaussian_filter(a, sg) * sg * sg * 2.
    return np.clip(st, 0, 1)

def dawn(N, asp):
    hz = .56; y, x = np.mgrid[0:N, 0:N] / (N - 1); X_ = x * asp; sx, sy = .56 * asp, hz - .075
    img = np.stack([np.interp(y, [0, .16, .32, .43, .50, .57], [hx(c)[j] for c in ('#27377c', '#4c64ae', '#ad8ac0', '#f0a494', '#ffcf8e', '#ffe9b4')]) for j in range(3)], -1)
    r = np.hypot(X_ - sx, y - sy); img = lerp(img, hx('#fff0c0'), (np.exp(-(r / .16) ** 2) * .85)[..., None]); img = lerp(img, hx('#fffdf0'), smooth(.046, .040, r)[..., None])
    d = np.clip(hz - y, .012, None); cl = smooth(.50, .72, n2((X_ - sx) / d * .22, 1 / d * .17, 1.6, 5, 2.)) * smooth(0, .09, hz - y); under = smooth(.50, .66, n2((X_ - sx) / d * .22, 1 / d * .17 + .22, 1.6, 4, 2.)); img = lerp(img, lerp(hx('#ffd2a8'), hx('#8468a8'), np.clip(smooth(0, .5, hz - y) * 1.1 - .2 * under, 0, 1)[..., None]), (cl * .85)[..., None])
    river = lambda Z: 1.6 * np.sin(Z * .22) + .9 * np.sin(Z * .09 + 2)
    LAY = ((5.5, 1.3, .70, .9, '#17383a'), (10., 2.2, .605, 1.7, '#2e5560'), (18., 3.6, .53, 2.6, '#55679a'), (32., 6.0, .455, 3.7, '#8a7ab0'), (58., 11., .39, 4.9, '#b595bc'))
    def layers(X, Z):
        H_ = []
        for k, (zk, wk, yt, seed, col) in enumerate(LAY):
            zc = zk + (n2(X / zk * 3.0, 0 * Z + seed, 1., 3, seed) - .5) * zk * .28; t = np.clip(1 - np.abs(Z - zc) / (wk * 1.5), 0, 1)
            ridge = 1 - 2 * np.abs(n2(X / zk * 2.6, 0 * Z + k, 1., 5, seed + 2) - .5); top = 2.6 + (hz - yt) * zk; gap = smooth(.0, .30, np.abs(X - river(Z)) / zk); h = top * (.45 + .85 * (ridge - .35)) * (.22 + .78 * gap) if k < 4 else top * (.45 + .9 * (ridge - .35))
            H_.append(np.clip(h, 0, None) * t ** 1.15 * (1 + .16 * (n2(X * 4 / zk * 3, Z * 4 / zk * 3, 1., 3, seed) - .5)))
        return np.stack(H_)
    def height(X, Z): return np.maximum(layers(X, Z).max(0), .10 * n2(X, Z, .5, 3) * smooth(.3, 1.5, np.abs(X - river(Z))))
    def colour(X, Z, h):
        L_ = layers(X, Z); k = L_.argmax(0); zk = np.array([l[0] for l in LAY])[k]; top = np.array([2.6 + (hz - l[2]) * l[0] for l in LAY])[k]
        e = .02 * zk; lit = np.clip(-(height(X + e, Z) - h) / e * 1.1 + .45, 0, 1)
        c = np.array([hx(l[4]) for l in LAY])[k]; grain = n2(X / zk * 40, Z / zk * 40, 1., 3, 9.)
        snow = smooth(.62, .70, h / top + .35 * (grain - .5)) * (k >= 3); c = lerp(c, hx('#f4e2ee'), snow[..., None])
        c = c * (.80 + .35 * lit + .22 * (grain - .5))[..., None] + hx('#ff9c78') * (smooth(.55, .95, lit) * (.10 + .06 * k))[..., None]
        c = lerp(c, hx('#f6cdc0'), (smooth(.75, .05, h / top) * (.25 + .11 * k) * (h > .05))[..., None])      # mist lies between the ridges
        ground = h < .12; g_ = lerp(hx('#1f4444'), hx('#d8aab0'), smooth(4, 45, Z)[..., None]) * (.85 + .3 * grain)[..., None]; c = np.where(ground[..., None], g_, c)
        riv = smooth(1.15, .85, np.abs(X - river(Z)) / (.30 + .012 * Z)) * smooth(1.0, .15, h); return lerp(c, lerp(hx('#ffd9a8'), hx('#93a6e4'), smooth(22, 3, Z)[..., None]), (riv * (.9 + .3 * (n2(X * 9, Z * 3, 1., 2) - .5)))[..., None])
    march(img, N, asp, hz, 2.6, height, colour, z0=2.2, steps=1800)
    g = np.random.default_rng(9)
    for i in range(8):      # birds far away
        bx, by, b = (.24 + .22 * g.random()) * N, (.28 + .12 * g.random()) * N, N * (.007 + .006 * g.random())
        for t in np.linspace(-1, 1, 60): px, py = int(bx + t * b), int(by - abs(t) ** .7 * b * .45); img[py - 1:py + 2, px - 1:px + 2] = hx('#453a62')
    return img.clip(0, 1)

def night(N, asp):
    hz = .55; y, x = np.mgrid[0:N, 0:N] / (N - 1); X_ = x * asp; g = np.random.default_rng(3)
    img = np.stack([np.interp(y, [0, .22, .42, .55], [hx(c)[j] for c in ('#060a28', '#101d52', '#22448a', '#5e92c4')]) for j in range(3)], -1)
    band = np.exp(-(((y - .15) - (x - .5) * .45) / .10) ** 2) * n2(X_ * 7, y * 9, 1., 5); img = img + hx('#7a8fe0') * (band * .45)[..., None] + (stars(N, g, ((2600, .55, .7), (200, 2.2, 1.1), (30, 6., 2.))) * smooth(hz, hz - .18, y))[..., None]
    mx, my, R = .44 * asp, .31, .078; r = np.hypot(X_ - mx, y - my); img = img + hx('#a8c8ff') * (np.exp(-(r / .16) ** 2) * .35)[..., None]; img = lerp(img, lerp(hx('#f6f8ff'), hx('#b4c0e6'), smooth(.46, .62, n2(X_ * 22, y * 22, 1., 4))[..., None]), smooth(R, R - .003, r)[..., None])
    d = np.clip(hz - y, .014, None); cl = smooth(.55, .72, n2((X_ - mx) / d * .2, 1 / d * .2, 1.5, 5, 7.)) * smooth(.01, .12, hz - y) * smooth(R * .8, R * 2.4, r) ** .5; img = lerp(img, lerp(hx('#0e1742'), hx('#9fc0f0'), np.exp(-(r / .24) ** 2)[..., None]), (cl * .85)[..., None])
    cam = 1.6; mu = (mx / asp - .5) * asp
    ISL = ((-7.5, 24., 3.4, 3.2), (5.8, 14., 2.0, 1.5), (8.5, 34., 5.0, 4.0), (-4.2, 8.5, 1.3, .75), (-14, 55., 9., 5.5), (16, 60, 8, 4.5), (3.6, 5.2, .9, .34))
    def height(X, Z):
        h = 0 * X; rough = n2(X * 1.3, Z * 1.3, .5, 4, 1.)
        for ix, iz, rad, top in ISL: q = np.hypot((X - ix) / rad, (Z - iz) / (rad * .8)); h = np.maximum(h, top * np.clip(1 - q * q, 0, 1) ** 1.2 * np.clip(.2 + 2.0 * rough - .2, 0, 2))
        return h
    def colour(X, Z, h):
        e = .2; nx = -(height(X + e, Z) - h) / e; lit = np.clip((nx * -.5 + .6) / np.sqrt(nx * nx + 1), 0, 1)
        land = lerp(hx('#081230'), hx('#3c5c96'), (lit ** 2 * .8 + .25 * n2(X * 5, Z * 5, 1., 2))[..., None]); land = lerp(land, hx('#b9d4f4'), (smooth(.10, .02, h) * (h > .004))[..., None])
        wv = n2(X * 1.0, Z * 2.6, 1., 4, 2.); gl = n2(X * 4.5, Z * 7, 1., 2, 5.)
        sea = lerp(hx('#07163a'), hx('#3a6aa8'), smooth(2, 45, Z)[..., None]) * (1 + 1.1 * (wv - .5))[..., None]
        path = np.exp(-((X / Z - mu) / (.04 + .6 / Z)) ** 2); sea = lerp(sea, hx('#e8f2ff'), np.clip(path * (smooth(.50, .66, gl) * .95 + .12), 0, 1)[..., None])
        sea = lerp(sea, hx('#7fe4ff'), (smooth(.66, .78, wv) * smooth(14, 3, Z) * .35)[..., None])
        c = np.where((h > .004)[..., None], land, sea); fog = 1 - np.exp(-np.clip(Z - 12, 0, None) / 55); return lerp(c, hx('#5a8cc0'), fog[..., None])
    march(img, N, asp, hz, cam, height, colour, z0=1.6, steps=2000)
    for k, (ix, iz, rad, top) in enumerate(ISL[:4]):      # lamps of far houses by the water
        for q in range(4):
            u = ((ix + g.uniform(-.55, .55) * rad) / (iz - rad * .6) / asp + .5) * (N - 1); v = (hz + (cam - g.uniform(.04, .10) * top) / (iz - rad * .6)) * (N - 1); d2 = (x * (N - 1) - u) ** 2 + (y * (N - 1) - v) ** 2
            img = lerp(img, hx('#ffd088'), np.clip(np.exp(-d2 / (N * .0030) ** 2) * 1.3 + np.exp(-d2 / (N * .012) ** 2) * .35, 0, 1)[..., None])
    return img.clip(0, 1)
