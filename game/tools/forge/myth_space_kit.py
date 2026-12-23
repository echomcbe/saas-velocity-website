"""Sketch light for Vastaryn (step 1: outlines and rough bodies). Worlds are exact balls in metres (y up, +z to the viewer), traced with numpy, no bpy.
The places and sizes of the worlds are real 3D data and go straight into the later build."""
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter
V = lambda *a: np.array(a, float)
X = lambda h: (np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255) ** 2.2
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
smooth = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
mix = lambda a, b, t: a + (b - a) * np.asarray(t)[..., None]
_vol = np.random.default_rng(4).random((32, 32, 32))
def noise(p, f=1., o=4, seed=0.):
    s, a, r = 0., .5, 0.
    for i in range(o): r = r + a * map_coordinates(_vol, (p * f * 2 ** i + seed * 7.3 + i * 5.1).T, order=1, mode='grid-wrap'); s += a; a *= .5
    return r / s

class World:
    """kind: sea, sand, ice, storm, ember, moon, night. light: own direction of the sun (the wandering crescent). ring: (inner, outer, normal). cut: normal of the break, gap"""
    def __init__(s, c, r, kind='sea', light=None, ring=None, cut=None, gap=.35, seed=None): s.c, s.r, s.kind, s.light, s.ring, s.cut, s.gap = V(*c), r, kind, None if light is None else unit(V(*light)), ring, None if cut is None else unit(V(*cut)), gap; s.seed = seed if seed is not None else c[0] * 1.3 + c[1]

SKIN = dict(sea=('#101a4c', '#26418c', '#4a4f9a', '#c9d4ff', .55), sand=('#33204e', '#6a4a86', '#9a7ab0', '#e6d6ff', .30), ice=('#4a5a96', '#8c9fd6', '#c4d0f4', '#ffffff', .35), storm=('#1f1648', '#46368a', '#7763bc', '#cfc2ff', .60), ember=('#0c0716', '#1c0f2a', '#e8622e', '#ffc27a', .0), moon=('#9a94c0', '#cac5e8', '#f4f0ff', '#ffffff', .0), night=('#0c0a1e', '#17132f', '#2a2350', '#6d62a8', .15))
def skin(w, q, n, sun):
    a, b, c, cl, cloud = [X(k) if isinstance(k, str) else k for k in SKIN[w.kind]]; band = w.kind in ('storm', 'sand'); u = q * V(1, 3.2, 1) if band else q; t = noise(u, 1.7, 5, w.seed); col = mix(mix(np.tile(a, (len(q), 1)), b, smooth(.36, .50, t)), c, smooth(.52, .62, t))
    d = n @ sun; lit = smooth(-.06, .42, d); glow = 0 * col
    if cloud: k = noise(q * V(1, 1.9, 1) + .35 * noise(q, 2., 3, 9)[:, None], 2.3, 5, w.seed + 3); col = mix(col, cl, smooth(.60 - .16 * cloud, .72, k) * .85)
    if w.kind == 'ember': h = smooth(.50, .60, noise(q, 2.4, 5, w.seed)); glow = h[:, None] * mix(np.tile(c, (len(q), 1)), cl, h ** 3) * 1.6; col = mix(col, a, h)
    elif w.kind not in ('moon', 'ice'): t2 = noise(q, 9., 2, w.seed + 8); town = smooth(.70, .78, t2) * smooth(.50, .58, noise(q, 2.2, 3, w.seed + 5)) * smooth(.05, -.15, d); glow = town[:, None] * X('#ffd08a') * 2.2
    if w.kind == 'moon': cr = noise(q, 3.6, 3, 2.); col = col * (.62 + .7 * cr)[:, None]
    return col, lit, glow

class View:
    def __init__(s, eye, aim, fov, w=540, h=680, ss=2):
        s.w, s.h, s.ss = w * ss, h * ss, ss; s.eye = V(*eye); s.f = unit(V(*aim) - s.eye); s.r = unit(np.cross(s.f, V(0, 1, 0))); s.u = np.cross(s.r, s.f); s.k = np.tan(np.radians(fov) / 2)
        y, x = np.mgrid[0:s.h, 0:s.w]; s.d = unit(s.f + s.r * (((x + .5) / s.w - .5) * 2 * s.k * w / h)[..., None] + s.u * ((.5 - (y + .5) / s.h) * 2 * s.k)[..., None])
    def px(s, P): q = np.atleast_2d(P) - s.eye; z = q @ s.f; return (q @ s.r / z / s.k / (s.w / s.h) / 2 + .5) * s.w, (.5 - q @ s.u / z / s.k / 2) * s.h, z, s.h / (2 * s.k * z)

def trace(view, worlds, streams=(), window=None, sun=(-.74, .50, -.10), man=None, ground=None, halo=None):
    """returns the lit picture and the outline (0 = body)"""
    H, W = view.h, view.w; D = view.d.reshape(-1, 3); o = view.eye; sun = unit(V(*sun)); rg = np.random.default_rng(11); yy = np.linspace(0, 1, H)[:, None]; img = (X('#05040f') * (1 - yy)[..., None] + X('#1c1542') * yy[..., None]) * np.ones((H, W, 1)); neb = noise(D * V(1, 1.7, 1), 3.2, 5, 1.).reshape(H, W); img = img + (smooth(.48, .75, neb)[..., None] * X('#4a3a9a')) * .30
    st = np.zeros((H, W)); n = 520; st[rg.integers(0, H, n), rg.integers(0, W, n)] = rg.random(n) ** 5 * 40; img = (img + (gaussian_filter(st, .8 * view.ss / 2) + .4 * gaussian_filter(st, 1.8 * view.ss / 2))[..., None] * V(.86, .88, 1)).reshape(-1, 3); depth = np.full(H * W, 1e9); body = np.zeros(H * W, bool)
    def put(i, t, c): near = t < depth[i]; j = i[near]; img[j] = c[near]; depth[j] = t[near]; body[j] = True
    if window: # another place, seen through the gap in the chest: day, where here is night
        wx, wy, wz, wk = [q[0] for q in view.px(V(*window[0]))]; y, x = np.mgrid[0:H, 0:W]; a, b = (x - wx) / (window[1] * wk), (y - wy) / (window[2] * wk); rr = np.hypot(a, b) + .10 * (noise(np.stack([a, b, 0 * a], -1).reshape(-1, 3), 1.6, 3, 6).reshape(H, W) - .5); sky = mix(np.tile(X('#ffd9b0'), (H, W, 1)), X('#6fa8dc'), smooth(.25, -.8, b)); 
        for k, (c, y0) in enumerate((('#8f9fcc', .12), ('#5f86a0', .34), ('#3f7a5c', .56))): hill = y0 - .30 * (noise(np.stack([a * (1 + k * .5), 0 * a + k, 0 * a], -1).reshape(-1, 3), 1.7, 3, k + 1.).reshape(H, W) - .5); sky = mix(sky, X(c), smooth(-.012, .012, b - hill))
        m = smooth(1., .45, rr); img = mix(img.reshape(H, W, 3), sky * .80, m) + (np.exp(-((rr - .92) / .16) ** 2) * .16)[..., None] * X('#b9a8ff'); img = img.reshape(-1, 3)
    glows = []
    for w in worlds:
        L = w.light if w.light is not None else sun
        for sgn in ((1, -1) if w.cut is not None else (0,)):
            C = w.c + (w.cut * w.gap * w.r * sgn if sgn else 0); oc = o - C; b = D @ oc; h = b * b - (oc @ oc - w.r ** 2); i = np.flatnonzero(h > 0); t = -b[i] - np.sqrt(h[i]); p = o + D[i] * t[:, None]; q = (p - C) / w.r
            if sgn:
                rough = (noise(q, 3., 4, 3) - .5) * .30; bad = (q @ w.cut) * sgn < rough; t2 = ((C - o) @ w.cut) / (D[i] @ w.cut); p2 = o + D[i] * t2[:, None]; q2 = (p2 - C) / w.r; inn = bad & (np.linalg.norm(q2, axis=1) < .97) & (t2 > 0); rr = np.linalg.norm(q2, axis=1); core = mix(mix(np.tile(X('#fff2c8') * 2.2, (len(q2), 1)), X('#ff8a4a') * 1.3, smooth(.15, .50, rr + .3 * (noise(q2, 4, 3) - .5))), X('#3a1e4a'), smooth(.45, .80, rr)); put(i[inn], t2[inn], core[inn]); i, t, p, q = [z[~bad] for z in (i, t, p, q)]
            col, lit, glow = skin(w, q, q, L); rim = 1 - np.clip(-np.einsum('ij,ij->i', q, D[i]), 0, 1); c = col * (lit[:, None] * (2.6 if w.kind == 'moon' else 1.9) + V(.050, .046, .115) * (.35 if w.kind == 'moon' else 1.)) + glow + (rim ** 3.5 * (.10 + .9 * smooth(-.3, .5, q @ L)))[:, None] * X('#8fa8ff') * (.9 if w.kind not in ('night', 'moon') else .45); put(i, t, c)
        if w.ring:
            a, b_, nn = w.ring; nn = unit(V(*nn)); t = ((w.c - o) @ nn) / (D @ nn); p = o + D * t[:, None]; rr = np.linalg.norm(p - w.c, axis=1) / w.r; i = np.flatnonzero((rr > a) & (rr < b_) & (t > 0)); s = rr[i]; al = (.35 + .65 * noise(np.c_[s, s * 0, s * 0], 9., 3, 2)) * smooth(a, a + .05, s) * smooth(b_, b_ - .08, s); sh = np.linalg.norm(np.cross(p[i] - w.c, L), axis=1) < w.r; sh &= (p[i] - w.c) @ L < 0; c = X('#cfc0f2') * (1.05 * np.where(sh, .10, 1))[:, None]; near = t[i] < depth[i]; j = i[near]; img[j] = mix(img[j], c[near], al[near]); body[j] |= al[near] > .28
        glows.append(w)
    img = img.reshape(H, W, 3); dep = depth.reshape(H, W); out = body.reshape(H, W).copy()
    for w in glows: # thin air round every world
        x, y, z, k = [q[0] for q in view.px(w.c)]; Y, X_ = np.mgrid[0:H, 0:W]; r = np.hypot(X_ - x, Y - y) / (w.r * k); g = np.exp(-np.clip(r - 1, 0, None) / .10) * (r > 1) * (dep > z); L = w.light if w.light is not None else sun; e = ((X_ - x) * (L @ view.r) - (Y - y) * (L @ view.u)) / np.maximum(np.hypot(X_ - x, Y - y), 1); g = g * (.15 + .85 * smooth(-.3, .8, e)); img = img + g[..., None] * X({'ember': '#ff7a4a', 'moon': '#cfc8ff'}.get(w.kind, '#6f86ff')) * .55
    dust, dens = np.zeros((H, W, 3)), np.zeros((H, W))
    for st in streams: # (points, start width, middle width, end width, number, colour): star dust that belongs to two worlds
        P, w0, wm, w1, n, c = st; P = np.array(P, float); t = rg.beta(.62, .62, n); m = len(P) - 1; B = np.zeros((n, 3)); from_ = 1.
        for i in range(m + 1): B += (from_ * (1 - t) ** (m - i) * t ** i)[:, None] * P[i]; from_ = from_ * (m - i) / (i + 1)
        wd = np.interp(t, [0, .5, 1], [w0, wm, w1]); off = rg.normal(size=(n, 3)); off = off / np.maximum(1, np.linalg.norm(off, axis=1, keepdims=True) / 1.7); lane = noise(np.c_[t * 4, t * 0, off[:, 0] * .8], 1.5, 3, 5); B += off * (wd * (.35 + .65 * lane))[:, None]; x, y, z, k = view.px(B); ok = (x > 1) & (x < W - 2) & (y > 1) & (y < H - 2) & (z > 0); x, y, z = x[ok].astype(int), y[ok].astype(int), z[ok]; ok2 = z < dep[y, x]; x, y = x[ok2], y[ok2]; br = rg.random(len(x)) ** 6 * 9 + .55; cc = mix(np.tile(X(c), (len(x), 1)), V(1, 1, 1), rg.random(len(x)) ** 3)
        for q in range(3): np.add.at(dust[..., q], (y, x), br * cc[:, q])
        np.add.at(dens, (y, x), 1.)
    s = view.ss; img = img + np.stack([gaussian_filter(dust[..., q], .55 * s) * 1.5 + gaussian_filter(dust[..., q], 4 * s) * 1.1 for q in range(3)], -1); out |= gaussian_filter(dens, 2.8 * s) > .060
    if halo: x, y, z, k = [q[0] for q in view.px(V(*halo[0]))]; Y, X_ = np.mgrid[0:H, 0:W]; r = np.hypot(X_ - x, Y - y) / (halo[1] * k); img = img + ((np.exp(-np.abs(r - 1) / .05) * .8 + np.exp(-np.abs(r - 1) / .35) * .25) * (dep > z + .01))[..., None] * X('#d9c8ff')
    if ground: # the last island of stones, and you on it
        y0 = view.px(V(0, 0, ground))[1][0]; x = np.arange(W); e = y0 + (noise(np.c_[x / W * 5, 0 * x, 0 * x], 2., 4, 3) - .5) * H * .035; Y = np.arange(H)[:, None]; m = Y > e; img = np.where(m[..., None], X('#0a0818') + np.exp(-(Y - e) / (H * .012))[..., None] * X('#5a4fa0') * .5, img)
    if man:
        x, y, z, k = [q[0] for q in view.px(V(man[0], 0, man[1]))]; Y, X_ = np.mgrid[0:H, 0:W]; a, b = (X_ - x) / k, (y - Y) / k; fig = (np.hypot(a, b - 1.55) < .17) | ((np.abs(a) < .13 + .10 * smooth(1.3, .2, b)) & (b > -.1) & (b < 1.36)); img[fig] = X('#fff0d0') * 1.1
    pic = np.clip(img, 0, None); pic = pic / (1 + .35 * pic); pic = np.clip(pic, 0, 1) ** (1 / 2.2); f = lambda a: a.reshape(H // s, s, W // s, s, -1).mean((1, 3)); return f(pic), 1 - f(out.astype(float))[..., 0]

def bent(balls, face, w=540, h=680, ss=2, man=.56, worlds=()):
    """a giant that is only seen because the stars behind it stand in the wrong place. balls: (x, y, r) in picture heights, melted together to one outline; face: (x, y, r). No edge line, no dark hole"""
    H, W = h * ss, w * ss; rg = np.random.default_rng(21); y, x = [q / H for q in np.mgrid[0:H, 0:W].astype(float)]
    P = np.stack([x, y, 0 * x], -1).reshape(-1, 3); band = (y - .30) - .55 * (x - .40); way = np.exp(-(band / .13) ** 2) * (.35 + .65 * noise(P, 9., 5, 2).reshape(H, W)) * (1 - .75 * smooth(.50, .66, noise(P, 7., 5, 5).reshape(H, W)) * np.exp(-(band / .05) ** 2)); st = np.zeros((H, W, 3)); n = 9000; sx, sy = rg.integers(0, W, n), rg.integers(0, H, n); keep = rg.random(n) < .22 + .9 * np.exp(-((sy / H - .30 - .55 * (sx / H - .40)) / .13) ** 2); sx, sy = sx[keep], sy[keep]; st[sy, sx] = (rg.random(len(sx)) ** 9 * 90 + 3)[:, None] * mix(np.tile(V(.80, .84, 1), (len(sx), 1)), X('#c9a0ff'), rg.random(len(sx)))
    sky = X('#07051a') * (1 - y)[..., None] + X('#1c1542') * y[..., None] + way[..., None] * (X('#7a66d8') * .55) + np.stack([gaussian_filter(st[..., q], .8) + .35 * gaussian_filter(st[..., q], 2.4) for q in range(3)], -1)
    k = .060; f = -k * np.log(sum(np.exp(-(np.hypot(x - a, y - b) - r) / k) for a, b, r in balls)); f = gaussian_filter(f, 6); gy, gx = np.gradient(f, 1 / H); g = np.maximum(np.hypot(gx, gy), .25); nx, ny = gaussian_filter(gx / g, 16), gaussian_filter(gy / g, 16)
    out = np.clip(f, 0, None); ins = np.clip(-f, 0, None); push = np.where(f > 0, .150 * np.exp(-out / .050), -.200 * np.exp(-ins / .10)); q = [(y - ny * push) * H, (x - nx * push) * W * (H / W)]; img = np.stack([map_coordinates(sky[..., c], q, order=1, mode='mirror') for c in range(3)], -1); hot = np.exp(-np.abs(f) / .020); img = img * (1 + .9 * hot)[..., None]
    for a, b, r, kind, ring, sd in worlds: # the joints: night worlds that hang in the bent sky
        u, v = (x - a) / r, (y - b) / r; rr = np.hypot(u, v); zc = np.sqrt(np.clip(1 - rr ** 2, 0, 1)); nn = np.stack([u, -v, zc], -1).reshape(-1, 3); i = np.flatnonzero(rr.ravel() < 1); L = unit(V(-.74, .50, -.10)); c, lit, gl = skin(World((0, 0, 0), 1., kind, seed=sd), nn[i], nn[i], L); c = c * (lit[:, None] * 1.9 + V(.05, .046, .115)) + gl + ((1 - nn[i, 2]) ** 3.5 * (.10 + .9 * smooth(-.3, .5, nn[i] @ L)))[:, None] * X('#8fa8ff'); full = img.reshape(-1, 3); full[i] = mix(full[i], c, smooth(1., 1 - 2 / (r * H), rr.ravel()[i])); img = full.reshape(H, W, 3); e = np.exp(-np.clip(rr - 1, 0, None) / .12) * (rr > 1) * smooth(-.4, 1, (u * L[0] - v * L[1]) / np.maximum(rr, .1)); img = img + e[..., None] * X('#ff7a4a' if kind == 'ember' else '#6f86ff') * .5
        if ring: q1, q2 = u * .94 + v * .34, (v * .94 - u * .34) / .30; r2 = np.hypot(q1, q2); m = smooth(1.35, 1.42, r2) * smooth(2.0, 1.85, r2) * (.4 + .6 * noise(np.c_[r2.ravel(), 0 * r2.ravel(), 0 * r2.ravel()], 9., 3, 2).reshape(H, W)) * ~((rr < 1) & (q2 < 0)); img = mix(img, X('#cfc0f2') * .9, m * .85)
    a, b, r = face; u, v = (x - a) / r, (y - b) / r; rr = np.hypot(u, v); zc = np.sqrt(np.clip(1 - rr ** 2, 0, 1)); nn = np.stack([u, -v, zc], -1); L = unit(V(-.50, -.66, -.56)); lit = smooth(-.06, .42, nn @ L); t = noise(nn.reshape(-1, 3), 3.6, 3, 2.).reshape(H, W); m = smooth(1., 1 - 2 / (r * H), rr); c = X('#d8d2f2') * (lit * 2.4 * (.62 + .7 * t))[..., None] + X('#0d0a22'); img = mix(img, c, m); e = np.exp(-np.clip(rr - 1, 0, None) / .10) * (rr > 1) * smooth(-.2, 1, (u * L[0] - v * L[1]) / np.maximum(rr, .1)); img = img + e[..., None] * X('#cfc8ff') * .5
    X1 = np.arange(W); y0 = .945 + (noise(np.c_[X1 / W * 5, 0 * X1, 0 * X1], 2., 4, 3) - .5) * .035; gd = y > y0; img = np.where(gd[..., None], X('#0a0818') + np.exp(-(y - y0) / .012)[..., None] * X('#5a4fa0') * .5, img); a, b = (x - man) * 18, (.972 - y) * 18; fig = (np.hypot(a, b - 1.55) < .17) | ((np.abs(a) < .13 + .10 * smooth(1.3, .2, b)) & (b > -.1) & (b < 1.36)); img[fig] = X('#fff0d0') * 1.1
    pic = np.clip(img, 0, None); pic = np.clip(pic / (1 + .35 * pic), 0, 1) ** (1 / 2.2); fo = lambda z: z.reshape(h, ss, w, ss, -1).mean((1, 3)); return fo(pic), 1 - fo(((f < 0) | (rr < 1)).astype(float))[..., 0]
