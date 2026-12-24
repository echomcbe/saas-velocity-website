"""poisonkit2.py: brushes of the poison creatures 06 to 12, so that the young stages can use them again.

    from poisonkit2 import *                 # brings plans, the feather tools of light_03 (Cock: quill, hug, puff, lay, loft, eyeball), alive
    X = Extra(K)                             # everything that needs its own picture: smoke, cloth, drops, puddles
    X.sheet('fume', G, uv, pic, bone, ...)   # a curved see-through sheet; sheets with one name share one picture
    X.done()                                 # before wonder() and K.save()
fumepic(): a picture of rising smoke. pleats(): cloth that is gathered at the top and falls in heavy folds. Extra.drop / Extra.puddle: venom. lily(): a white flower."""
import os, sys, struct, json
from plans import *
import kit, hero
from eyes import alive
from fairykit import borrow
from PIL import Image, ImageFilter
import math
from numba import njit
# copied from skykit2.py (rule 18): no bright splinters on thin feathers in finals
@njit(cache=True)
def _own(uv, f, attr, S, O, M):
    """Second pass of the baker: faces thinner than a texel hit no texel centre, stay empty and are filled with the colour of any neighbour in the picture (bright splinters on feathers). Here every face gets the free texels it touches."""
    for t in range(f.shape[0]):
        a, b, c = f[t]; x0, y0 = uv[a, 0] * S - .5, uv[a, 1] * S - .5; x1, y1 = uv[b, 0] * S - .5, uv[b, 1] * S - .5; x2, y2 = uv[c, 0] * S - .5, uv[c, 1] * S - .5; D = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        for j in range(max(0, int(min(y0, y1, y2)) - 1), min(S - 1, int(max(y0, y1, y2)) + 2) + 1):
            for i in range(max(0, int(min(x0, x1, x2)) - 1), min(S - 1, int(max(x0, x1, x2)) + 2) + 1):
                if M[j, i]: continue
                bd, bu, bw = 9., 0., 0.      # nearest point on the three edges
                for k in range(3):
                    px, py, qx, qy = (x0, y0, x1, y1) if k == 0 else (x0, y0, x2, y2) if k == 1 else (x1, y1, x2, y2); ex, ey = qx - px, qy - py; h = min(1., max(0., ((i - px) * ex + (j - py) * ey) / (ex * ex + ey * ey + 1e-12))); d = math.hypot(px + ex * h - i, py + ey * h - j)
                    if d < bd: bd = d; bu, bw = (h, 0.) if k == 0 else (0., h) if k == 1 else (1. - h, h)
                if bd < .80:
                    M[j, i] = 1
                    for k in range(attr.shape[1]): O[j, i, k] = attr[a, k] * (1 - bu - bw) + attr[b, k] * bu + attr[c, k] * bw
_raster = kit.raster
def raster_all(uv, f, attr, S): O, M = _raster(uv, f, attr, S); _own(uv, f, attr, S, O, M); return O, M
if not os.environ.get('DRAFT'): kit.raster = raster_all
X_ = V(1, 0, 0); X = hexc; PI = np.pi; TAU = 2 * np.pi; rad = np.radians; pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float)); GLOW = '#b8f04a'
borrow(globals(), 'light_03', 'PROF', 'along', 'Cock')
PROF.update({'plume': pch([0, .08, .30, .60, .82, .95, 1], [.40, .72, 1., .98, .70, .30, .02]), 'down': pch([0, .15, .45, .78, 1], [.55, .92, 1., .66, .02])})
img = lambda q: Image.fromarray((srgb(np.clip(q, 0, 1)) * 255 + .5).astype(np.uint8)); rgba = lambda c, a: Image.fromarray(np.dstack([np.asarray(img(c)), (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA')
ramp2 = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(*q.shape, 3)
def n2(x, y, f=1., o=4, z=0.): return noise3(np.stack([x, y, 0 * x + z], -1).reshape(-1, 3).astype(float), f, o).reshape(x.shape)
def gridf(n, m): i, j = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); q = (i * m + j).ravel(); return np.vstack([np.c_[q, q + m, q + 1], np.c_[q + 1, q + m, q + m + 1]])
def frame(C, u0=None):
    """a line of points -> directions along it and two sides that do not spin"""
    T = unit3(np.gradient(C, axis=0)); u = [unit(np.cross(T[0], V(.13, 1, .21) if u0 is None else u0))]
    for q in T[1:]: u.append(unit(u[-1] - q * (u[-1] @ q)))
    u = np.array(u); return T, u, np.cross(T, u)
def fumepic(cols, S=512, seed=0., rise=5., tear=1., dens=1., glow=.45, base=.0, side=.10, edge=None, sx=6.):
    """smoke that flows from the bottom row (v = 0) to the top (v = 1): long soft strands, full at the root, torn into tongues at the end. Returns colour and glow pictures."""
    v, u = np.mgrid[0:S, 0:S] / (S - 1.); v = 1 - v; w = n2(u * 3, v * 2.2, 1., 3, seed) - .5; w2 = n2(u * 7 + 3, v * 5, 1., 3, seed + 5) - .5; x = u + .16 * w * (.3 + v) + .05 * w2; y = v + .10 * w
    st = n2(x * sx * 1.6, y * rise * .42, 1., 3, seed + 9); fine = n2(x * sx * 5, y * rise * .9, 1., 3, seed + 2); body = .62 * st + .38 * fine; rid = 1 - np.abs(st - .5) * 2.; top = v + tear * (.55 * (n2(x * sx * .8, y * .9, 1., 2, seed + 20) - .5))
    a = smooth(1.0, .42, top) * smooth(.12 + .30 * v, .42 + .30 * v, body + .25 * (1 - v)) * dens; a *= smooth(0, side, u) * smooth(1, 1 - side, u) if side else 1.; a *= smooth(0, base, v) if base else 1.
    c = ramp2(cols, v * .92 + .30 * (body - .5) + .10 * (rid - .5)); c = c * (.72 + .56 * smooth(.35, .75, body))[..., None]; e = c * (glow * (.5 + .8 * smooth(.3, .8, body)))[..., None]; return c, np.clip(a, 0, .97), e

class Extra:
    def __init__(s, K): s.K, s.Q, s.pics, s.names = K, {}, {}, []; s.sh = {}
    def _w(s, bone, n, W=None):
        """bone: a name, or a list of (name, weight per point)"""
        return [(bone, np.ones(n))] if isinstance(bone, str) else bone
    def mesh(s, name, v, f, uv, bone, n=None, mirror=False, look=None):
        """look: direction the front shows to (f is turned if needed)"""
        v = np.asarray(v, float); f = np.asarray(f, int); nn = kit.normals(v, f)
        if look is not None and (nn @ np.asarray(look, float) if np.ndim(look) == 1 else (nn * look).sum(1)).sum() < 0: f = f[:, ::-1]; nn = -nn
        nn = nn if n is None else np.broadcast_to(np.asarray(n, float), v.shape); w = s._w(bone, len(v)); s.Q.setdefault(name, []).append((v, nn, np.asarray(uv, float), f, w))
        if mirror: m = V(-1, 1, 1); s.Q[name].append((v * m, nn * m, np.asarray(uv, float), f[:, ::-1], [(q[:-1] + 'L' if q[-1] == 'R' else q, k) for q, k in w]))
    def sheet(s, name, G, bone, u=(0, 1), v=(0, 1), look=None, n=None, mirror=False, soft=0.):
        """G: grid of points (across, along, 3). u: part of the picture across, v: along, from its bottom row to its top"""
        a, m = G.shape[:2]; uu, vv = np.meshgrid(np.linspace(*u, a) if len(u) == 2 else u, np.linspace(*v, m) if len(v) == 2 else v, indexing='ij'); p = G.reshape(-1, 3); nn = None
        if n is not None: g = kit.normals(p, gridf(a, m)); g = g * np.sign((g @ np.asarray(n, float)).sum() or 1); nn = unit3(g * (1 - soft) + np.asarray(n, float) * soft)
        s.mesh(name, p, gridf(a, m), np.c_[uu.ravel(), 1 - vv.ravel()], bone, nn, mirror, look)
    def picture(s, name, col, emit, alpha=None, rough=.9, normal=None, double=True): s.pics[name] = dict(color=img(col) if alpha is None else rgba(col, alpha), emit=img(emit), rough=rough, blend=alpha is not None, double=double, **({'normal': normal} if normal is not None else {}))
    def ribbon(s, name, C, w, bone, side=None, nx=7, m=40, u=(0, 1), v=(0, 1), curl=.0, twist=0., mirror=False, n=None, soft=0., ph=0.):
        """a band of smoke along the points C, half width w (number or list)"""
        C = catmull([V(*q) for q in C], m); t = np.linspace(0, 1, m); T, a, b_ = frame(C); W = np.full(m, float(w)) if np.isscalar(w) else pch(np.linspace(0, 1, len(w)), w)(t); an = ph + twist * t * TAU
        D = unit3(a * np.cos(an)[:, None] + b_ * np.sin(an)[:, None]) if side is None else unit3(V(*side) - T * (T @ V(*side))[:, None]); N = np.cross(T, D); xs = np.linspace(-1, 1, nx); G = np.stack([C + D * (W * x)[:, None] + N * (curl * W * (x * x - .4))[:, None] for x in xs]); s.sheet(name, G, bone, u, v, n=n, soft=soft, mirror=mirror); return C
    # -- venom
    def drop(s, p, r, bone, st=1.5, mirror=False, d=(0, 1, 0), n=9, m=10, name='venom'):
        """a drop, round below and drawn out to a point above (d)"""
        a, q = np.linspace(-PI / 2, PI / 2, n), np.arange(m + 1) / m * TAU; k = np.sin(a); wd = np.cos(a) * np.where(k > 0, 1 - .72 * np.clip(k, 0, 1) ** 1.3, 1) if st > 1.05 else np.cos(a); v = np.stack([np.outer(wd, np.sin(q)), np.outer(k * st, np.ones(m + 1)), np.outer(wd, np.cos(q))], 2).reshape(-1, 3) * r; R = align(d); s.mesh(name, V(*p) + v @ R.T, gridf(n, m + 1), np.c_[np.tile(np.arange(m + 1) / m, n) * .96 + .02, 1 - np.repeat(np.linspace(.02, .98, n), m + 1)], bone, unit3(v / V(1, st, 1)) @ R.T, mirror, unit3(v) @ R.T)
    def venompic(s, cols=('#f4ffc0', '#d2ff52', '#8fe01e', '#4a9a12', '#2c6a1e'), glow=.62, name='venom', S=256, rough=.38):
        y, x = np.mgrid[0:S, 0:S] / (S - 1.); c = ramp2(list(cols), 1 - y); g = c * (glow * (.35 + .65 * y))[..., None]; w = np.exp(-(((x - .10) / .05) ** 2 + ((y - .36) / .10) ** 2)); c = mix(c, V(1, 1, 1), .85 * w); s.picture(name, c, g + .3 * w[..., None], rough=rough, double=False)
    def puddle(s, c0, R_, sd=1, name='puddle', bone='perch', h=.004, long=1., turn=0.):
        m, g = 40, 9; a = np.arange(m + 1) / m * TAU; r = np.linspace(0, 1, g); ed = 1 + .10 * np.cos(2 * a + sd) + .07 * np.cos(3 * a + 2 * sd) + .03 * np.cos(5 * a - sd); x, z = (r[:, None] * R_ * ed) * np.sin(a) * long, (r[:, None] * R_ * ed) * np.cos(a); y = h + .003 * np.exp(-((r - .5) / .08) ** 2)
        q = np.stack([c0[0] + x * np.cos(turn) + z * np.sin(turn), y[:, None] + 0 * x + c0[1], c0[2] - x * np.sin(turn) + z * np.cos(turn)], -1).reshape(-1, 3); s.mesh(name, q, gridf(g, m + 1), np.c_[(.5 + .497 * r[:, None] * np.sin(a)).ravel(), (.5 - .497 * r[:, None] * np.cos(a)).ravel()], bone, V(0, 1, 0), False, V(0, 1, 0))
    def puddlepic(s, cols=('#f2ffb0', '#c8f848', '#7cc81c', '#3c7a18'), name='puddle', S=512, al=.86, glow=.40):
        y, x = np.mgrid[0:S, 0:S] / (S - 1.) * 2 - 1; r = np.hypot(x, y); n1 = n2(x * 3, y * 3, 1., 3); sw = .55 + .45 * np.cos(np.arctan2(-y, x) - 2.1); rg = .7 * np.exp(-((r - .34) / .020) ** 2) * sw + .4 * np.exp(-((r - .60) / .022) ** 2) * sw[::-1] + .5 * np.exp(-(r / .07) ** 2)
        c = ramp2(list(cols), r * .95 + .35 * (n1 - .5)); c = mix(c, X('#ffffe8'), np.clip(.75 * rg, 0, .9)); a = al * smooth(.97, .72, r + .14 * (n1 - .5)); s.picture(name, c, c * (glow * (.4 + .6 * smooth(.9, .1, r)) + .3 * rg)[..., None], a, rough=.25)
    def done(s):
        K = s.K; _wg = kit.write_glb
        def write_glb(path, bones, body, quality=90):
            bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; ex = []
            for name, L in s.Q.items():
                off = np.cumsum([0] + [len(q[0]) for q in L]); W = np.zeros((off[-1], len(bn)), np.float32)
                for q, o in zip(L, off):
                    for b_, k in q[4]: W[o:o + len(q[0]), bi[b_]] += k
                ex.append(dict(name=name, v=np.vstack([q[0] for q in L]), n=np.vstack([q[1] for q in L]), uv=np.vstack([q[2] for q in L]).clip(0, 1), f=np.vstack([q[3] + o for q, o in zip(L, off)]), w=W, **s.pics[name])); print(name, len(ex[-1]['f']), end='  ')
            see = {q['name'] for q in ex if q.get('blend')}; print('| all', sum(len(q['f']) for q in body + ex)); _wg(path, bones, body + ex, quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
            for m in j['materials']:
                if m['name'] in see: m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
            j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
        kit.write_glb = write_glb

def pals(K, n, c, under=0., tip=None, vane=0, shaft=None, lit=None, lit_tip=1., stars=None, **k):
    """K.pal with the extra words of the feather tools: under (dark root), tip (colour, from, over), lit (colour, width, glow) = a lit edge, shaft (colour, width)"""
    K.pal(n, c, **k); K.pals[n].update(under=under, tip=tip, vane=vane, shaft=shaft, lit=lit, lit_tip=lit_tip, stars=stars); return n
def rag(seed, deep=.55, cuts=4, base='plume', lo=.35):
    """the outline of a worn feather: notches that were torn long ago and lie clean since"""
    g = np.random.default_rng(seed); at = np.sort(g.uniform(lo, .93, cuts)); w = g.uniform(.018, .04, cuts); d = g.uniform(.35, 1., cuts) * deep; f = PROF[base]
    def p(t):
        o = f(t)
        for a, b_, k in zip(at, w, d): x = (np.asarray(t) - a) / b_; o = o * (1 - k * np.where(x < 0, np.exp(-(x / .55) ** 2), np.exp(-(x / 2.4) ** 2)))
        return o
    return p

class Plumes(Cock):
    """Cock, but every feather whose colour was made with K.vane() has its own fine picture (soft barbs, a shaft, a rim): smooth and matt, one sheet, few triangles. Set K.ex = Extra(K) first; call K.vanes() before Extra.done()."""
    VN = {}
    def vane(s, name, cols, rim=None, rimw=.30, shaft=None, glow=0., rimglow=0., barb=.10, tip=None, dark=.25, fine=90, sheen=0.):
        """cols: root to tip. rim: colour of the soft edge, rimw its width. shaft: colour of the midrib. glow: whole feather, rimglow: the edge only. dark: shadow at the root."""
        s.VN[name] = (len(s.VN), dict(cols=cols, rim=rim, rimw=rimw, shaft=shaft, glow=glow, rimglow=rimglow, barb=barb, tip=tip, dark=dark, fine=fine, sheen=sheen)); return name
    def grid(s, G, S, Xs, n, pal, bone, mirror=True, back=True, th=.003):
        if pal not in s.VN: return super().grid(G, S, Xs, n, pal, bone, mirror, back, th)
        if G.shape[1] >= 9 and getattr(s, 'thin', 1.) < 1: q = np.unique(np.round(np.linspace(0, G.shape[1] - 1, max(6, int(G.shape[1] * s.thin)))).astype(int)); G, S = G[:, q], np.asarray(S)[q]      # K.thin = .7: fewer rows along each feather
        a, m = G.shape[:2]; k = s.VN[pal][0] * 2 + int(s.r.integers(2)); u = np.repeat((np.asarray(Xs) + 1) / 2, m) * .94 + .03; v = np.tile(np.asarray(S), a) * .98 + .01; s.ex.mesh('plume', G.reshape(-1, 3), gridf(a, m), np.c_[k + u, 1 - v], bone, None, mirror, np.asarray(n, float))
    def vanes(s, w=192, h=768, rough=.88):
        N = len(s.VN) * 2; C, E = np.zeros((h, w * N, 3)), np.zeros((h, w * N, 3)); y, x = np.mgrid[0:h, 0:w]; t = 1 - y / (h - 1.); X0 = (x / (w - 1.) - .5) / .47
        for name, (i, p) in s.VN.items():
            for q in range(2):
                ax = np.abs(X0); n1 = n2(X0 * 1.2, t * 4, 1., 3, i * 7 + q * 3.3) - .5; c = ramp2(p['cols'], t + .10 * n1 - .06 * ax); sl = (t - (.16 if p['fine'] == 90 else .30) * ax) * p['fine'] + 2.5 * n1 + 9 * q; br = .5 + .5 * np.sin(sl * 1.); br2 = n2(X0 * .8, (t - .16 * ax) * 130, 1., 2, 5 + q) - .5; c = c * (1 - p['barb'] * (.5 * br + 1.3 * br2) + (.05 if q else -.05))[..., None]
                if p['sheen']: g1 = np.exp(-((t - .50 + .22 * X0 + .5 * n1) / .15) ** 2); g2 = np.exp(-((t - .78 + .22 * X0 + .5 * n1) / .15) ** 2); c = c + p['sheen'] * (g1[..., None] * X('#3f7a5c') + g2[..., None] * X('#7a56b8')) * (.55 + .45 * br)[..., None]      # a soft shimmer, green passing into violet
                if p['tip']: c = mix(c, X(p['tip'][0]), smooth(p['tip'][1], 1., t))
                r = np.maximum(smooth(1 - p['rimw'], 1., ax), smooth(1 - .35 * p['rimw'], 1., t)) * smooth(.05, .5, t); c = mix(c, X(p['rim']), .85 * r) if p['rim'] else c; c = c * (1 - p['dark'] * smooth(.5, .0, t))[..., None]
                sh = np.exp(-(X0 / (.035 + .035 * (1 - t))) ** 2) * smooth(1., .8, t); c = mix(c, X(p['shaft']), .7 * sh) if p['shaft'] else c; z = slice((i * 2 + q) * w, (i * 2 + q + 1) * w); C[:, z] = c; E[:, z] = c * (p['glow'] + p['rimglow'] * r)[..., None]
        s.ex.Q['plume'] = [(v, n, np.c_[uv[:, 0] / N, uv[:, 1]], f, wt) for v, n, uv, f, wt in s.ex.Q['plume']]; s.ex.picture('plume', C.clip(0, 1), E.clip(0, 1), rough=rough)
def basis(a, f): a = unit(V(*a)); f = V(*f); f = unit(f - a * (f @ a)); return np.stack([a, f, np.cross(a, f)], 1)
def eul(R): y = np.arcsin(np.clip(-R[2, 0], -1, 1)); return [float(np.arctan2(R[2, 1], R[2, 2])), float(y), float(np.arctan2(R[1, 0], R[0, 0]))]
def euR(p): (cx, sx), (cy, sy), (cz, sz) = [(np.cos(q), np.sin(q)) for q in p]; return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def carry(K, chain, R):
    """chain: (bone, rest direction, rest side, wanted direction, wanted side), root first. R: turn of the parent. Writes K.pose."""
    for q, a0, f0, a1, f1 in chain: W = basis(a1, f1) @ basis(a0, f0).T; K.pose[q] = eul(W @ R.T); R = W

PROF.update({'lock': pch([0, .12, .40, .75, 1], [.40, .95, .85, .38, .01])})
def pebbles(P, size, seed=3, on=None):
    """fine grained skin: 1 on top of a pebble, 0 in the furrow between two, and a value of its own for every pebble. on: only where this is true"""
    from scipy.spatial import cKDTree
    n = len(P); top, own = np.ones(n), np.full(n, .5); on = np.ones(n, bool) if on is None else on
    if not on.any(): return top, own
    Q = P[on]; g = np.random.default_rng(seed); lo, hi = Q.min(0) - size, Q.max(0) + size; ax = [np.arange(a, b, size) for a, b in zip(lo, hi)]; L = np.stack(np.meshgrid(*ax, indexing='ij'), -1).reshape(-1, 3); L = L + g.uniform(-.42, .42, L.shape) * size; d, i = cKDTree(L).query(Q, k=2, workers=1); top[on] = smooth(.0, .55, (d[:, 1] - d[:, 0]) / size); own[on] = g.uniform(0, 1, len(L))[i[:, 0]]; return top, own

# ------------------------------------------------------------------ soft down, after Sky.down in skykit2.py, for Extra
def downpic(K, name, tones, hairs=26, Z=1024, glow=0.):
    """tones: four pairs (root, tip). A picture of four locks of fine hair side by side"""
    cw = Z // 4; A = np.zeros((Z, Z)); H_ = np.zeros((Z, Z)); y = np.arange(Z); ty = y / Z; h = np.random.default_rng(3); xx = np.arange(cw)
    for j in range(4):
        sl = slice(j * cw, (j + 1) * cw)
        for i in range(hairs):
            r0 = (i + .5) / hairs * 2 - 1; e = h.uniform(.62, 1.) * (1 - .34 * abs(r0) ** 2); wv = h.uniform(-.10, .10); cx = (r0 * .72 * (1 - .25 * ty) + wv * np.sin(ty * h.uniform(2, 4) + h.uniform(0, 6)) * ty) * .5 + .5; hw = h.uniform(4.2, 6.6) * np.sqrt(np.clip(1 - ty / e, 0, 1)) * (.55 + .45 * np.minimum(1, ty * 5 + .3)); br = h.uniform(-.5, .5); st_ = .16 * ((i * .618) % 1)      # every hair begins at its own height, softly: no straight upper edges in rows
            a = np.clip((hw[:, None] + .8 - np.abs(xx[None] - cx[:, None] * cw)) / 1.6, 0, 1) * smooth(st_, st_ + .30, ty)[:, None] * (ty < e)[:, None] * (1 - .35 * ty)[:, None]; on = a >= A[:, sl] * .9; H_[:, sl] = np.where(on & (a > .02), br, H_[:, sl]); A[:, sl] = np.maximum(A[:, sl], a)
    C = np.zeros((Z, Z, 3))
    for j in range(4): k_ = smooth(.05, .85, ty)[:, None, None]; C[:, j * cw:(j + 1) * cw] = X(tones[j][0]) * (1 - k_) + X(tones[j][1]) * k_
    C = np.clip(C * (1 + .34 * H_)[..., None], 0, 1); K.ex.picture(name, C, C * glow, A, rough=.95)
def locks(K, name, P, d, N, L, w, bone, tone, lift=.16, m=4, mirror=True, base=None, sag=.06, seed=4):
    """see-through locks from the points P along d. bone: one name per lock. tone 0 .. 3. base: SDF arrays they must stay above"""
    from forge import field, grads
    g = np.random.default_rng(seed); n_ = len(P); one = lambda q: np.broadcast_to(np.asarray(q, float), (n_,)); L, w, lf = one(L), one(w), one(lift); t = np.linspace(0, 1, m); xs = np.array([-1., 0, 1.]); vv, nn = np.zeros((n_, m, 3, 3)), np.zeros((n_, m, 3, 3))
    for k in range(m):
        c = P + d * (L * t[k])[:, None] + N * (-.05 * L + .10 * L * min(1, t[k] * 4) + L * lf * t[k] ** 1.7)[:, None] - np.array([0, 1., 0]) * (L * sag * t[k] ** 2)[:, None]; G = N
        if base is not None: fl = field(base, c); G = grads(base, c); c = c - G * np.minimum(fl - (.04 + .06 * t[k]) * L, 0)[:, None] * (k > 0)
        B_ = unit3(np.cross(d, G))
        for x in range(3): vv[:, k, x] = c + B_ * (w * (.75 + .25 * t[k]) * xs[x])[:, None] - G * (w * .16 * xs[x] ** 2)[:, None]; nn[:, k, x] = unit3(G + B_ * .35 * xs[x] + d * .15)
    q = np.array([z for k in range(m - 1) for x in range(2) for z in ([k * 3 + x, k * 3 + x + 1, k * 3 + x + 3], [k * 3 + x + 1, k * 3 + x + 4, k * 3 + x + 3])]); a0 = vv[0].reshape(-1, 3)[q[0]]; q = q if np.cross(a0[1] - a0[0], a0[2] - a0[0]) @ N[0] > 0 else q[:, ::-1]; F = (q[None] + np.arange(n_)[:, None, None] * m * 3).reshape(-1, 3)
    tn = np.clip(one(tone) + g.normal(0, .22, n_), 0, 3).round(); U = ((tn[:, None, None] + .5 + .47 * xs[None, None] * np.where(g.random(n_) < .5, 1, -1)[:, None, None]) / 4) * np.ones((1, m, 1)); uv = np.stack([U, np.tile((.004 + .99 * t)[None, :, None], (n_, 1, 3))], -1).reshape(-1, 2); bo = np.repeat(np.array([str(z) for z in np.broadcast_to(np.asarray(bone), (n_,))]), m * 3); W = [(b_, (bo == b_).astype(float)) for b_ in np.unique(bo)]
    K.ex.mesh(name, vv.reshape(-1, 3), F, uv, W, None, mirror); v_, n0, *rest = K.ex.Q[name][-1 - mirror]; K.ex.Q[name][-1 - mirror] = (v_, nn.reshape(-1, 3), *rest)
    if mirror: v_, n0, *rest = K.ex.Q[name][-1]; K.ex.Q[name][-1] = (v_, nn.reshape(-1, 3) * V(-1, 1, 1), *rest)
    return n_
def scatter(K, lo, hi, keep, gap, n0=120000, seed=5, base=None, half=True):
    """points on the frozen body, at least gap apart, with their normals"""
    from forge import field, grads
    from scipy.spatial import cKDTree
    A = K.base if base is None else base; g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n0, 3)); P = P[np.abs(field(A, P)) < .035]
    for _ in range(9): P = P - grads(A, P) * field(A, P)[:, None] * .9
    ok = np.abs(field(A, P)) < .002; ok &= (P[:, 0] > .002) if half else True; P = P[ok]; N = grads(A, P); ok = keep(P, N); P, N = P[ok], N[ok]; r = gap(P, N) if callable(gap) else np.full(len(P), float(gap)); T_ = cKDTree(P); dead = np.zeros(len(P), bool); kp = []
    for k in range(len(P)):
        if not dead[k]: kp.append(k); dead[T_.query_ball_point(P[k], r[k])] = True
    return P[kp], N[kp]
def down(K, name, lo, hi, keep, flow, length, gap, bone, tone, lift=.16, width=.34, m=4, seed=5, sway=.10, base=None, half=True):
    """a coat of see-through locks. keep, flow, length, bone, tone: functions of (P, N) or a value"""
    val = lambda f, P, N: f(P, N) if callable(f) else f; P, N = scatter(K, lo, hi, keep, gap, seed=seed, base=base, half=half); g = np.random.default_rng(seed); n_ = len(P); d = flow(P, N); d = unit3(d - N * (d * N).sum(1, keepdims=True)); d = unit3(d + np.cross(N, d) * g.normal(0, sway, (n_, 1))); L = val(length, P, N) * g.uniform(.85, 1.2, n_)
    print(name, n_, 'locks'); return locks(K, name, P, d, N, L, L * width * g.uniform(.85, 1.15, n_), val(bone, P, N), val(tone, P, N), lift, m, half, K.base if base is None else base)
