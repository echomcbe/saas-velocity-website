"""Fast look without Blender: a small software renderer with sun, shadow, sky light and rim light, close to what the game shows. quick(person, png, "views", size, pose, nodes)."""
import json, sys, math
import numpy as np
from numba import njit, prange
from scipy.ndimage import gaussian_filter
from PIL import Image
@njit(fastmath=True, cache=True)
def _ras(X, Y, Z, F, W, H, T, B, C):  # nearest triangle and barycentrics per pixel
    for t in range(F.shape[0]):
        a, b, c = F[t]; x0, y0, x1, y1, x2, y2 = X[a], Y[a], X[b], Y[b], X[c], Y[c]
        if Z[a] < .05 or Z[b] < .05 or Z[c] < .05: continue
        D = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(D) < 1e-9: continue
        ia, ib, ic = 1 / Z[a], 1 / Z[b], 1 / Z[c]
        for j in range(max(0, int(min(y0, y1, y2))), min(H - 1, int(max(y0, y1, y2)) + 1) + 1):
            for i in range(max(0, int(min(x0, x1, x2))), min(W - 1, int(max(x0, x1, x2)) + 1) + 1):
                u = ((i - x0) * (y2 - y0) - (x2 - x0) * (j - y0)) / D; w = ((x1 - x0) * (j - y0) - (i - x0) * (y1 - y0)) / D
                if u >= 0 and w >= 0 and u + w <= 1:
                    q = ia * (1 - u - w) + ib * u + ic * w
                    if q > B[j, i]: B[j, i] = q; T[j, i] = t; C[j, i, 0] = u * ib / q; C[j, i, 1] = w * ic / q
def samp(img, uv):
    h, w = img.shape[:2]; x, y = np.mod(uv[:, 0], 1) * w - .5, np.mod(uv[:, 1], 1) * h - .5; i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = (x - i)[:, None], (y - j)[:, None]; g = lambda a, b: img[np.mod(b, h), np.mod(a, w)]; return (g(i, j) * (1 - u) + g(i + 1, j) * u) * (1 - v) + (g(i, j + 1) * (1 - u) + g(i + 1, j + 1) * u) * v
lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); un = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)
VIEWS = dict(hero=(28, 4, 'full'), face=(24, 3, 'face'), front=(0, 2, 'face'), prof=(90, 2, 'face'), side=(90, 4, 'full'), back=(200, 8, 'full'), quarter=(-32, 4, 'full'), bust=(24, 4, 'bust'), bustl=(-30, 4, 'bust'), nape=(205, 10, 'face'), backb=(200, 8, 'bust'), full=(0, 3, 'full'), low=(24, -10, 'face'), top=(30, 38, 'face'), behind=(180, 12, 'full'), handl=(-60, 5, 'fcL:.13'), handf=(0, 5, 'fcL:.13'), handr=(60, 5, 'fcR:.13'), arml=(-40, 10, 'fbL:.20'), armr=(50, 5, 'fbR:.17'), hipb=(200, 6, 'hips:.24'), hipf=(35, 6, 'hips:.24'), feet=(30, 14, 'bcL:.24'), sideb=(90, 4, 'bust'))
def posed(K, pose, P, N, W):
    M = {}; R = {n: np.eye(3) for n, _, _ in K.bones}; at = {n: p.copy() for n, _, p in K.bones}; kids = {}
    for n, q, _ in K.bones: kids.setdefault(q, []).append(n)
    def turn(n, Q, o): R[n] = Q @ R[n]; at[n] = o + Q @ (at[n] - o); [turn(c, Q, o) for c in kids.get(n, [])]
    for n, (x, y, z) in pose.items():
        if n in at: cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z); Q = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]); turn(n, Q, at[n].copy())
    if P is None: return at, R
    p, n_ = np.zeros_like(P), np.zeros_like(N)
    for i, (n, _, o) in enumerate(K.bones):
        w = W[:, i]; m = w > 1e-4
        if m.any(): p[m] += w[m, None] * ((P[m] - o) @ R[n].T + at[n]); n_[m] += w[m, None] * (N[m] @ R[n].T)
    return p, un(n_)
def quick(K, path, views='hero face', size=520, pose=None, nodes=None, bg=('#93b9e0', '#274579'), ss=1.6, ground=True, tint=None):
    S = int(size * ss); pose = K.pose if pose is None else pose; hexl = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); pr = [p for p in K.prims if nodes is None or p['node'] in nodes]; V_, N_, F_, U_, I_, o = [], [], [], [], [], 0; Co = np.vstack([p['col'] if p.get('col') is not None else np.ones((len(p['v']), 3)) for p in pr]); A = lambda im: np.asarray(im.convert('RGB'), np.float32) / 255
    if not hasattr(K, '_tx'): K._tx = {}
    for i, p in enumerate(pr):
        W = p['w'] / p['w'].sum(1, keepdims=True); v, n = posed(K, pose, p['v'], p['n'], W); V_.append(v); N_.append(n); F_.append(p['f'] + o); U_.append(p['uv']); I_.append(np.full(len(p['f']), i)); o += len(v); M = K.mats[p['mat']]
        if p['mat'] not in K._tx: K._tx[p['mat']] = (lin(A(M['color'])) if 'color' in M else None, A(M['normal']) * 2 - 1 if 'normal' in M else None, A(M['orm']) if 'orm' in M else None, lin(A(M['emit'])) if 'emit' in M else None)
    V, N, F, U, I = map(np.concatenate, (V_, N_, F_, U_, I_)); dz = V[:, 1].min(); V = V - [0, dz, 0]; at, R = posed(K, pose, None, None, None); hc = at['head'] + R['head'] @ (np.array(K.info['hc']) - K.at('head')) - [0, dz, 0]; at = {k: q - [0, dz, 0] for k, q in at.items()}; e1, e2 = V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]; d1, d2 = U[F[:, 1]] - U[F[:, 0]], U[F[:, 2]] - U[F[:, 0]]; det = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]; det = np.where(np.abs(det) < 1e-12, 1e-12, det)[:, None]; TT, BT = (e1 * d2[:, 1:] - e2 * d1[:, 1:]) / det, (e2 * d1[:, :1] - e1 * d2[:, :1]) / det
    out = []
    for name in views.split():
        az, el, what = VIEWS[name]; a, e = math.radians(az), math.radians(el); fw = np.array([math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)]); rt = np.array([math.cos(a), 0, -math.sin(a)]); upv = np.cross(fw, rt)
        if what == 'full': Q = V; tg = (V.min(0) + V.max(0)) / 2; fl = 3.3
        elif what == 'face': Q = V[np.linalg.norm(V - hc, axis=1) < .235]; tg = hc.copy(); fl = 4.8
        elif what == 'bust': Q = V[V[:, 1] > hc[1] - .52]; tg = hc - [0, .15, 0]; fl = 4.4
        else: n_, r_ = what.split(':'); tg = at[n_] + ([0, -.07, 0] if 'fc' in n_ else [0, 0, 0]); Q = tg + np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]) * float(r_) * .6; fl = 4.8
        D = 3.
        for _ in range(12): q = Q - (tg + fw * D); z = -(q @ fw); x, y = q @ rt / z, q @ upv / z; mx, my = (x.max() + x.min()) / 2, (y.max() + y.min()) / 2; tg = tg + (rt * mx + upv * my) * D * .8; D *= max(x.max() - x.min(), y.max() - y.min()) / (2 / fl * .90) * .6 + .4
        cam = tg + fw * D; q = V - cam; z = -(q @ fw); X, Y = (q @ rt / z * fl * .5 + .5) * S, (.5 - q @ upv / z * fl * .5) * S; T, B, C = np.full((S, S), -1, np.int32), np.zeros((S, S)), np.zeros((S, S, 2)); _ras(X, Y, z, F.astype(np.int64), S, S, T, B, C); m = T >= 0; t = T[m]; c = C[m]; b = np.c_[1 - c.sum(1), c]; ip = lambda Z: (Z[F[t]] * b[..., None]).sum(1); P, n, uv = ip(V), un(ip(N)), ip(U); vd = un(cam - P); alb, orm, em = np.ones((len(t), 3)), np.ones((len(t), 3)), np.zeros((len(t), 3)); orm[:, 2] = 0; vc = ip(Co)
        for i, p in enumerate(pr):
            k = I[t] == i
            if not k.any(): continue
            M = K.mats[p['mat']]; co, nm, om, ee = K._tx[p['mat']]; tn = np.asarray((tint or {}).get(p['mat'], M.get('tint', (1, 1, 1)))); alb[k] = (samp(co, uv[k]) if co is not None else 1.) * tn * vc[k]; orm[k] = samp(om, uv[k]) if om is not None else [1, M.get('rough', 1), M.get('metal', 0)]
            if ee is not None: em[k] = samp(ee, uv[k])
            if nm is not None: s_ = samp(nm, uv[k]); T_, B_ = un(TT[t[k]]), un(BT[t[k]]); n[k] = un(T_ * s_[:, :1] + B_ * s_[:, 1:2] + n[k] * np.maximum(s_[:, 2:], .05))
        fl_ = (n * vd).sum(1) < -.15; n[fl_] *= -1
        key, rim, fil = un(rt * .50 + fw * .72 + np.array([0, .78, 0])), un(-rt * .55 - fw * .9 + np.array([0, .85, 0])), un(-rt * .9 + fw * .4 + np.array([0, .3, 0]))
        # shadow of the sun
        ax = un(np.cross([0, 1, 0], key)); ay = np.cross(key, ax); ctr = V.mean(0); R0 = np.abs(V - ctr).max() * 1.25; SM = 1100; sx, sy = lambda q: ((q - ctr) @ ax / R0 * .5 + .5) * SM, lambda q: ((q - ctr) @ ay / R0 * .5 + .5) * SM; sz = lambda q: 5. - (q - ctr) @ key; dT, dB, dC = np.full((SM, SM), -1, np.int32), np.zeros((SM, SM)), np.zeros((SM, SM, 2)); _ras(sx(V), sy(V), sz(V), F.astype(np.int64), SM, SM, dT, dB, dC); dep = np.where(dB > 0, 1 / np.maximum(dB, 1e-6), 99.)
        def lit(q, bias=.010):
            o_ = 0
            for i in (-1.6, 0, 1.6):
                for j in (-1.6, 0, 1.6): u, v_ = np.clip((sx(q) + i).astype(int), 0, SM - 1), np.clip((sy(q) + j).astype(int), 0, SM - 1); o_ = o_ + (sz(q) - bias < dep[v_, u])
            return o_ / 9
        sh = lit(P + n * .006); nl = np.clip((n * key).sum(1), 0, 1) * sh; hemi = .5 + .5 * n[:, 1]; dif = nl[:, None] * np.array([1., .95, .86]) * 2.35 + (np.array([.42, .50, .62]) * hemi[:, None] + np.array([.30, .26, .23]) * (1 - hemi[:, None])) * 1.05 * orm[:, :1] + np.clip((n * fil).sum(1), 0, 1)[:, None] * np.array([.60, .72, .9]) * .42 * orm[:, :1] + np.clip((n * rim).sum(1), 0, 1)[:, None] * .75 * orm[:, :1]; ro = np.clip(orm[:, 1], .08, 1); h = un(key + vd); h2 = un(rim + vd); pw = 2 / ro ** 4 - 1; me = orm[:, 2:]; f0 = .04 * .7 * (1 - me) + alb * me; fr = f0 + (1 - f0) * ((1 - np.clip((n * vd).sum(1), 0, 1)) ** 5)[:, None] * (1 - ro[:, None]) * .5
        spec = ((np.clip((n * h).sum(1), 0, 1) ** pw * (pw + 2) / 8 * nl) * 2.4 + np.clip((n * h2).sum(1), 0, 1) ** pw * (pw + 2) / 8 * .5 * np.clip((n * rim).sum(1), 0, 1))[:, None] * fr; rf = 2 * (n * vd).sum(1)[:, None] * n - vd; env = lerp3(np.array([.22, .20, .20]), np.array([.75, .85, 1.]), np.clip(rf[:, 1] * .8 + .45, 0, 1)); col = alb * dif * (1 - me * .9) / 2.7 + np.minimum(spec, 3.) + env * fr * (1 - ro[:, None] * .75) * orm[:, :1] * .8 + em
        x = np.maximum(0, col); col = x * (1 + x * .05) / (1 + x * .28)  # soft shoulder
        yy, xx = np.mgrid[0:S, 0:S] / S; q_ = np.clip(np.hypot((xx - .5) * 1.05, yy - .46) / .74, 0, 1); q_ = q_ * q_ * (3 - 2 * q_); e_, u_ = hexl(bg[0]), hexl(bg[1]); u_ = u_ + (e_ - u_) * .38; e_ = e_ + (1 - e_) * .1; e_ = e_ + (e_.mean() - e_) * .22; u_ = u_ + (u_.mean() - u_) * .22; im = e_ + (u_ - e_) * q_[..., None]
        if ground and what == 'full':
            gx, gy = (xx - .5) / (fl * .5), (.5 - yy) / (fl * .5); d = -fw + rt * gx[..., None] + upv * gy[..., None]; k = np.where(d[..., 1] < -1e-3, -cam[1] / np.minimum(d[..., 1], -1e-3), 0); g = (k > 0) & (k < 30); G = cam + d[g] * k[g][:, None]; s_ = 1 - lit(G, .0); im[g] *= (1 - .42 * s_)[:, None]
        im[m] = np.where(col <= .0031308, col * 12.92, 1.055 * np.maximum(col, 1e-9) ** (1 / 2.4) - .055); out.append(np.asarray(Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)).resize((size, size), Image.LANCZOS)))
    n = len(out); cols = n if n <= 4 else (n + 1) // 2; out += [np.zeros_like(out[0])] * (-n % cols); Image.fromarray(np.vstack([np.hstack(out[i:i + cols]) for i in range(0, len(out), cols)])).save(path)
def lerp3(a, b, t): return a + (b - a) * t[:, None]
