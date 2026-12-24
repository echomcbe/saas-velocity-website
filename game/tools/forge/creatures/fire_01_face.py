"""FIRE 1, PYRAXIS: his face for the close look. A step after the build, no new sculpture needed:   fire_01_face.py in.glb out.glb
Nose, lips and jaw get a finer skin that lies exactly on the sculpture; open nostrils with embers inside; a real eyeball of molten rock under heavy scaled lids; small scales along the lips; tongue, cheek skin, palate and a throat with fire behind."""
import sys, os, io, json, runpy; F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, F)
import hero, wonder; from hero import *; from kit import poly; from eyes import fibres; from PIL import Image; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
IN, OUT = sys.argv[1:3]; PI = np.pi; got = {}; OPEN = .36; ramp3 = lambda cs, q: ramp(cs, np.clip(q, 0, 1).ravel()).reshape(*q.shape, 3)
def ramp(cs, q): c = np.array([hexc(z) for z in cs]); t = np.clip(q, 0, 1) * (len(cs) - 1); i = np.minimum(t.astype(int), len(cs) - 2); return c[i] + (c[i + 1] - c[i]) * (t - i)[:, None]
# ============================================================ the sculpture of fire_01.py, without meshing it
class Enough(Exception): pass
def grab(s, *a, **k):
    f = sys._getframe()
    while f and 'mouth_fire' not in f.f_globals: f = f.f_back
    got.update(K=s, ns={**f.f_globals}); raise Enough
_dc, _fr = hero.Hero.decal, hero.Hero.freeze
def decal(s, *a, **k): _dc(s, *a, **{**k, 'lid': 0.}); got['l0'] = len(s.b.p); s.dec.pop(); _dc(s, *a, **k); got['l1'] = len(s.b.p)
def freeze(s): got['fr'] = len(s.b.p); return _fr(s)
hero.Hero.done, hero.Hero.decal, hero.Hero.freeze = grab, decal, freeze; av = sys.argv; sys.argv = [os.path.join(F, 'creatures/fire_01.py'), '/dev/null', '1024']; 
try: runpy.run_path(sys.argv[0], run_name='__main__')
except Enough: pass
ns = {**got['ns']}; sys.argv = av; K = got['K']; b = K.b; H = K.H; hc = K.hc; h = K.h
PR = list(b.p); BODY = PR[:got['l0']] + PR[got['l1']:got['fr']]; ALL = PR[:got['l0']] + PR[got['l1']:]
def arrays(p): b.p = list(p); return b.arrays()
NO = h(.032, .008, .590); PR0 = len(ALL); ALL = [q for q in ALL if not (q[-1] < 0 and np.linalg.norm(np.array(q[2:5]) - NO) < .012 * H)]; print('old nostril out', PR0 - len(ALL))
A0 = arrays(BODY); K.b.p = list(ALL); AN = AS = b.arrays(); K.base = AS
NC, NN9 = K.hit(h(.020, .006, .566), V(.80, .42, .55), .3); NT = unit(V(.10, .55, -.80) - NN9 * np.dot(V(.10, .55, -.80), NN9)); NB = np.cross(NN9, NT)      # the nostril: a slanted drop, dented into the smooth nose
def nostril(P): q = (np.c_[np.abs(P[:, 0]), P[:, 1:]] - NC) / H; a, c = q @ NT, q @ NB; w = np.interp(a, [-.020, -.008, .008, .022], [.0065, .0092, .0078, .0036]); return np.where(np.linalg.norm(q, axis=1) < .048, np.hypot(np.maximum(np.abs(a) - .005, 0) / .0135, c / w), 9.)
hp = lambda P: np.c_[np.abs(P[:, 0]), P[:, 1:]] @ np.eye(3) / H - hc / H
# ============================================================ the model
g, V_ = wonder.load(IN); V_ = [bytes(q) for q in V_]; prim = [(m, p) for m in g['meshes'] for p in m['primitives']]; nm = lambda p: g['materials'][p['material']]['name']; J_ = g['skins'][0]['joints']; bn = [g['nodes'][j]['name'] for j in J_]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1))
for m in g['meshes']: m['primitives'] = [p for p in m['primitives'] if nm(p) not in ('eye', 'steam_ground', 'steam_fire', 'face', 'nose')]
MESH, SK = next((m, p) for m in g['meshes'] for p in m['primitives'] if nm(p) == 'skin'); at = SK['attributes']; get = lambda k: wonder.arr(g, V_, at[k]).astype(np.float64); P, N, U, W0, JT = get('POSITION'), get('NORMAL'), get('TEXCOORD_0'), get('WEIGHTS_0'), wonder.arr(g, V_, at['JOINTS_0']); IX = wonder.arr(g, V_, SK['indices']).reshape(-1, 3).astype(np.int64); W = np.zeros((len(P), len(bn))); np.add.at(W, (np.arange(len(P))[:, None], JT), W0)
unit3 = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)
def straighten(P):
    """Blades, flames and plates are thin: the grid cut their edges into little steps. Every point near an edge goes out to the edge the sculpture means."""
    from scipy.spatial import cKDTree; Q = np.c_[np.abs(P[:, 0]), P[:, 1:]]; TQ = cKDTree(Q); best = np.full(len(Q), 9.); new = Q.copy()
    for C, R, sd, tint in K.locks:
        if tint >= 5: continue      # armour lies too close together
        C, R = np.asarray(C, float), np.asarray(R, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; z = np.linspace(0, s[-1], 160); C = np.stack([np.interp(z, s, C[:, k]) for k in range(3)], 1); R = np.interp(z, s, R); T = unit3(np.gradient(C, axis=0)); w9 = unit3(sd - T * (T @ sd)[:, None]); n9 = np.cross(T, w9)
        m = np.unique(np.concatenate([np.array(q, int) for q in TQ.query_ball_point(C[::4], R.max() * 1.3)] or [np.zeros(0, int)])).astype(int)
        if not len(m): continue
        _, j = cKDTree(C).query(Q[m]); q = Q[m] - C[j]; r = np.maximum(R[j], .004); u, v, t = (q * w9[j]).sum(1) / r, (q * n9[j]).sum(1), (q * T[j]).sum(1); au = np.abs(u); ok = (au > .50) & (au < 1.25) & (np.abs(v) < .42 * r) & (np.abs(t) < .03) & (j > 28); sc = np.abs(v) / r + np.abs(au - 1); ok &= sc < best[m]
        g9 = np.interp(au, [.50, .76, 1.25], [.50, 1., 1.]); d = C[j] + w9[j] * (np.sign(u) * g9 * R[j])[:, None] + n9[j] * (v * np.interp(au, [.50, .78], [1., .22]))[:, None] + T[j] * t[:, None] - Q[m]; l = np.linalg.norm(d, axis=1); d *= np.minimum(1, .030 / np.maximum(l, 1e-9))[:, None]; k = m[ok]; new[k] = Q[k] + d[ok]; best[k] = sc[ok]
    print('edges drawn clean:', (best < 9).sum(), 'points, mean step', np.linalg.norm(new - Q, axis=1)[best < 9].mean().round(4)); new[:, 0] *= np.where(P[:, 0] < 0, -1, 1); return new
P = straighten(P)
r_ = .85 * np.exp(-(np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - V(.135, .73, -.88), axis=1) / .17) ** 2)      # the skin behind the thigh stays with the hips, so nothing comes out of the body when he lies down
for q in ('baR', 'baL'): t = W[:, bi[q]] * r_; W[:, bi[q]] -= t; W[:, bi['hips']] += t
def view(raw): g['bufferViews'].append(dict(buffer=0)); V_.append(bytes(raw)); return len(V_) - 1
def acc(a, ct, ty, mm=False): a = np.ascontiguousarray(a); d = dict(bufferView=view(a.tobytes()), componentType=ct, count=int(a.size if ty == 'SCALAR' else len(a)), type=ty); d.update(dict(min=a.min(0).tolist(), max=a.max(0).tolist()) if mm else {}); g['accessors'].append(d); return len(g['accessors']) - 1
def tex(im): f = io.BytesIO(); im.save(f, 'PNG'); g['images'].append(dict(bufferView=view(f.getvalue()), mimeType='image/png')); g['textures'].append({'source': len(g['images']) - 1, **({'sampler': 0} if g.get('samplers') else {})}); return len(g['textures']) - 1
def geo(v, n, uv, f, w): o = np.argsort(-w, 1)[:, :4]; wt = np.take_along_axis(w, o, 1).astype('<f4'); wt /= wt.sum(1, keepdims=True); return dict(attributes=dict(POSITION=acc(v.astype('<f4'), 5126, 'VEC3', True), NORMAL=acc(n.astype('<f4'), 5126, 'VEC3'), TEXCOORD_0=acc(uv.astype('<f4'), 5126, 'VEC2'), JOINTS_0=acc(o.astype('u1'), 5121, 'VEC4'), WEIGHTS_0=acc(wt, 5126, 'VEC4')), indices=acc(np.asarray(f).astype('<u4').ravel(), 5125, 'SCALAR'))
def put(name, v, n, uv, f, w, col, emit, rough=.7, blend=False, double=True): g['materials'].append(dict(name=name, doubleSided=double, pbrMetallicRoughness=dict(baseColorTexture=dict(index=tex(col)), metallicFactor=0, roughnessFactor=rough), emissiveTexture=dict(index=tex(emit)), emissiveFactor=[1, 1, 1], **(dict(alphaMode='BLEND') if blend else {}))); MESH['primitives'].append({**geo(v, n, uv, f, w), 'material': len(g['materials']) - 1}); print(name, len(f), 'tris')
wd = np.unique(np.round(P, 5), axis=0, return_inverse=True)[1].ravel(); e_ = np.vstack([wd[IX[:, [0, 1]]], wd[IX[:, [1, 2]]]]); lab = connected_components(coo_matrix((np.ones(len(e_)), (e_[:, 0], e_[:, 1])), (wd.max() + 1,) * 2), directed=False)[1][wd]; cnt = np.bincount(lab); BIG = lab == cnt.argmax(); top = W.argmax(1); print('skin', len(P), 'verts', len(IX), 'tris; body', BIG.sum())
# ------------------------------------------------------------ away with the old tongue and the sparks round the head
drop = np.zeros(len(P), bool); ho = hc + V(0, -.02, .20) * H
for c in np.unique(lab[(top == bi['jaw']) & ~BIG]):
    m = lab == c; q = hp(P[m]); 
    if q[:, 2].max() - q[:, 2].min() > .22 and q[:, 0].max() < .06: drop |= m; print('old tongue', m.sum(), q.min(0).round(3), q.max(0).round(3))
orb = np.isin(top, [bi[q] for q in bn if q.startswith('orb')]); print('sparks', len(np.unique(lab[orb])))
for c in np.unique(lab[orb]):
    m = lab == c; d_ = P[m].mean(0)
    if d_[2] > .15: drop |= m      # everything in front of his shoulders: the air round the face stays clear
IX = IX[~drop[IX].any(1)]
# ============================================================ finer skin on nose, lips and jaw, laid on the sculpture again
D0 = K.dec[0]; EO, ED, EU, EV, EZ, SH = D0['o'], D0['d'], D0['u'], D0['v'], D0['z'], np.array(D0['shape']); SH[4], SH[3], SH[5] = (1.02, .44), (.62, .37), (.84, .08); OUTL = catmull(np.c_[np.vstack([SH, SH[:1]]), np.zeros(len(SH) + 1)], 90)[:-1, :2]
def eyexy(P): q = np.c_[np.abs(P[:, 0]), P[:, 1:]] - EO; return q @ EU / EZ, q @ EV / EZ, q @ ED / H
def target(P):
    q = hp(P); t = np.full(len(P), 9.); hd = (q[:, 2] > -.02) & (q[:, 1] > -.24) & (q[:, 1] < .16) & (q[:, 0] < .20); lip = smooth(.0, .06, q[:, 2]) * hd; t = np.where(hd & (q[:, 2] > .05) & (q[:, 1] < .04), .022, t); t = np.where(hd & (q[:, 2] > .34), .0135, t); x, y, z = eyexy(P); t = np.where((np.hypot(x / 1.6, y / 1.0) < 1.) & (np.abs(z) < .09), np.minimum(t, .0105), t); return t * H
def split(P, N, U, W, IX, ok):
    E = np.stack([IX, np.roll(IX, -1, 1)], 2); a, c = P[E[..., 0]], P[E[..., 1]]; L_ = np.linalg.norm(a - c, axis=2); M_ = (L_ > target(((a + c) / 2).reshape(-1, 3)).reshape(L_.shape)) & ok[E].all(2); k = np.sort(E[M_], 1); key, inv = np.unique(k, axis=0, return_inverse=True); inv = inv.ravel()
    if not len(key): return P, N, U, W, IX, ok, 0
    mid = np.full(IX.shape, -1); mid[M_] = len(P) + inv; av = lambda A_: np.vstack([A_, (A_[key[:, 0]] + A_[key[:, 1]]) / 2]); n = M_.sum(1); out = [IX[n == 0]]; q, m = IX[n == 3], mid[n == 3]; out += [np.c_[q[:, 0], m[:, 0], m[:, 2]], np.c_[m[:, 0], q[:, 1], m[:, 1]], np.c_[m[:, 2], m[:, 1], q[:, 2]], m]
    for r in range(3):
        s = (n == 1) & M_[:, r]; a_, b_, c_, m_ = IX[s, r], IX[s, (r + 1) % 3], IX[s, (r + 2) % 3], mid[s, r]; out += [np.c_[a_, m_, c_], np.c_[m_, b_, c_]]; s = (n == 2) & ~M_[:, r]; c_, a_, b_ = IX[s, r], IX[s, (r + 1) % 3], IX[s, (r + 2) % 3]; m1, m2 = mid[s, (r + 1) % 3], mid[s, (r + 2) % 3]; out += [np.c_[m1, b_, m2], np.c_[a_, m1, m2], np.c_[a_, m2, c_]]
    return av(P), av(N), av(U), av(W), np.vstack(out), np.r_[ok, np.ones(len(key), bool)], len(key)
def settle(P, N, ok):
    q = hp(P); s = np.nonzero(ok & (q[:, 2] > -.03) & (q[:, 1] > -.26) & (q[:, 1] < .18) & (q[:, 0] < .22))[0]; X = P[s].copy(); d0 = field(AN, X); k = np.abs(d0) < .045 * H; s, X = s[k], X[k]
    for _ in range(6): X = X - grads(AN, X, .002) * np.clip(field(AN, X), -.012, .012)[:, None]
    X[:, 0] = np.where(np.abs(P[s, 0]) < 1e-5, 0., X[:, 0]); P, N = P.copy(), N.copy(); P[s] = X; N[s] = grads(AN, X, .0025); return P, N, s
ok = np.r_[BIG]
def flips(P, N, IX, ok): fn = np.cross(P[IX[:, 1]] - P[IX[:, 0]], P[IX[:, 2]] - P[IX[:, 0]]); ar = np.linalg.norm(fn, axis=1); return ok[IX].all(1) & ((fn * N[IX].mean(1)).sum(1) < 0) & (ar > 1e-9)
z0 = flips(P, N, IX, ok); print('turned over at the start', z0.sum(), 'on the head', (hp(P[IX[z0]].mean(1))[:, 2] > -.03).sum())
for i in range(7):
    P, N, U, W, IX, ok, k = split(P, N, U, W, IX, ok); print('split', i, k)
    if i in (1, 3): P, N, _ = settle(P, N, ok)
    if not k: break
P, N, moved = settle(P, N, ok)
P = P.copy(); bad = flips(P, N, IX, ok) & np.isin(IX, moved).all(1); q = hp(P[IX[bad]].mean(1)); print('skin now', len(P), 'verts', len(IX), 'tris; turned over', bad.sum(), 'slit', (np.abs(q[:, 1] - (-.092 - .0524 * (q[:, 2] - .44))) < .014).sum(), 'z', np.histogram(q[:, 2], np.linspace(-.05, .65, 8))[0])
def smoothn(P, N, IX, s):      # normals from the triangles, over the seams of the picture
    k = np.unique(np.round(P, 6), axis=0, return_inverse=True)[1].ravel(); fn = np.cross(P[IX[:, 1]] - P[IX[:, 0]], P[IX[:, 2]] - P[IX[:, 0]]); a = np.zeros((k.max() + 1, 3)); [np.add.at(a, k[IX[:, i]], fn) for i in range(3)]; a /= np.linalg.norm(a, axis=1, keepdims=True) + 1e-12; N = N.copy(); N[s] = a[k[s]]; return N
# ------------------------------------------------------------ the tip of the nose: a fine cap exactly on the old skull, with the scale field of the body, the nostrils sunk into it; the coarse skin under it goes down
CC = h(0, -.018, .480); AMAX = np.radians(102); na, np_ = 47, 53
def cap():
    ph = np.linspace(-PI / 2, PI / 2, np_); aa = np.linspace(0, AMAX, 90); lim = np.zeros(np_); D = lambda a, f: np.stack([np.sin(a) * np.cos(f), np.sin(a) * np.sin(f), np.cos(a)], -1); K.base = AN; hit = lambda d: K.hit(CC, d, .30 * H / .9)[0]
    for k, f in enumerate(ph):
        lim[k] = AMAX
        for a in aa[8:]:
            q = (hit(D(a, f)) - hc) / H
            if q[1] < lipy(q[2]) + .022: lim[k] = a - .02; break
    lim = gaussian_filter1d(lim, 1.3, mode='nearest'); t = np.linspace(0, 1, na) ** .92; P = np.array([[hit(D(a * l_, f)) for f, l_ in zip(ph, lim)] for a in t]); P[..., 0] = np.abs(P[..., 0]); P[:, 0, 0] = P[:, -1, 0] = 0; P[0] = P[0].mean(0) * V(0, 1, 1); return P, ph, lim, t
from scipy.ndimage import gaussian_filter1d; lipy = lambda z: -.092 - np.tan(np.radians(3)) * (z - .44)
CP, CPH, CLIM, CT = cap(); print('cap limits', np.degrees(CLIM[::13]).round())
def capside(P):      # how deep under the cap a point of the old skin lies: 0 at its border, 1 well inside
    q = np.c_[np.abs(P[:, 0]), P[:, 1:]] - CC; r = np.linalg.norm(q, axis=1); a = np.arccos(np.clip(q[:, 2] / (r + 1e-9), -1, 1)); f = np.arctan2(q[:, 1], np.hypot(q[:, 0], 1e-6)); return np.where(r < .16 * H, (np.interp(f, CPH, CLIM) - a), -9.), r
cs_, cr_ = capside(P); s_ = ok & (cs_ > .05); P[s_] = np.array(CC) * V(1, 1, 1) + (P[s_] - CC) * (1 - .62 * smooth(.05, .40, cs_[s_]))[:, None]; print('old skin under the cap', s_.sum())
# ------------------------------------------------------------ the socket: the skin inside the opening goes back
ex, ey, ez = eyexy(P); front = ok & (np.abs(ez) < .10) & ((N * np.c_[np.where(P[:, 0] < 0, -1, 1) * ED[0], np.full(len(P), ED[1]), np.full(len(P), ED[2])]).sum(1) > .1); pd = np.full(len(P), 9.); s = front & (np.hypot(ex / 1.6, ey / 1.1) < 1.2); pd[s] = poly(ex[s], ey[s], OUTL); push = .055 * H * smooth(.03, -.12, pd); P = P - np.c_[np.where(P[:, 0] < 0, -1, 1) * ED[0], np.full(len(P), ED[1]), np.full(len(P), ED[2])] * push[:, None]
# ============================================================ paint on the old skin picture: embers in the nostrils, ridged palate, calm skin where the old drawn lid was
im = lambda t: (lambda q: q.get('source', q.get('extensions', {}).get('EXT_texture_webp', {}).get('source')))(g['textures'][t['index']]); pb = g['materials'][SK['material']]['pbrMetallicRoughness']; ic, ie = im(pb['baseColorTexture']), im(g['materials'][SK['material']]['emissiveTexture']); inm = im(g['materials'][SK['material']]['normalTexture']); rd = lambda i: Image.open(io.BytesIO(V_[g['images'][i]['bufferView']])).convert('RGB'); lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); C = lin(np.asarray(rd(ic), float) / 255); S = C.shape[0]; Em = lin(np.asarray(rd(ie).resize((S, S)), float) / 255); NM = np.asarray(rd(inm).resize((S, S)), float) / 255
q = hp(P); near = (q[:, 2] > -.02) & (q[:, 1] > -.26) & (q[:, 1] < .18) & (q[:, 0] < .22) & ok; f_ = IX[near[IX].all(1)]; O, MK = raster(U.astype(np.float32), f_, np.c_[P, N].astype(np.float32), S); m = MK.astype(bool); X, Nx = O[m][:, :3].astype(float), O[m][:, 3:6].astype(float); q = hp(X); c, e, nm_ = C[m], Em[m], NM[m]
no = nostril(X); n9 = noise3(X, 70., 3); c = mix(c, hexc('#8a2a30'), np.exp(-((no - 1.22) / .22) ** 2) * .55); c = mix(c, hexc('#12060a'), smooth(1.10, .82, no)); hot = smooth(.62, .12, no + .35 * (n9 - .5)); ec = ramp(['#4a0a04', '#c23206', '#ff7a16', '#ffb84a'], hot * .92); c = mix(c, ec * .35, hot); e = e * (1 - smooth(1.15, .9, no))[:, None] + ec * (hot * .9)[:, None]
ly = (X[:, 1] - K.my(X)) / H; pal = smooth(-.30, -.55, Nx[:, 1]) * (np.abs(ly) < .024) * smooth(.10, .13, q[:, 2]) * (q[:, 1] > -.13) * (ly > 0); rg = .5 + .5 * np.sin((q[:, 2] - 1.6 * q[:, 0] ** 2 * 6) * 175); pc = mix(hexc('#3a0709'), hexc('#8a1c16'), rg * .8); c = mix(c, pc, pal); e = e * (1 - pal)[:, None] + pc * (pal * smooth(.50, .15, q[:, 2]) * .35)[:, None]
x_, y_, z_ = eyexy(X); s = (np.hypot(x_ / 1.6, y_ / 1.1) < 1.15) & (np.abs(z_) < .10); po = np.full(len(X), 9.); po[s] = poly(x_[s], y_[s], OUTL); ring = (po > .45) & (po < .95) & (y_ < .3); LIDC = np.median(c[ring], axis=0) if ring.sum() > 50 else hexc('#3a1a24'); print('lid colour', srgb(LIDC).round(3)); c = c * (1 - .45 * smooth(.40, .05, po))[:, None]
nk_ = smooth(1.800, 1.835, X[:, 1]) * smooth(.20, .14, np.abs(X[:, 0])) * (q[:, 2] > -.12) * (q[:, 2] < .16) * smooth(-.10, -.13, q[:, 1]) * smooth(.12, .30, c[:, 1]); c = mix(c, hexc('#4a1218'), nk_); e = e * (1 - nk_)[:, None]      # what one sees of the neck through the open mouth is dark, not belly
ou = smooth(.004, .012, field(A0, X)) * (q[:, 2] > .05) * (q[:, 1] < -.125) * (q[:, 1] > -.33); c = mix(c, mix(hexc('#2e1a24'), hexc('#74222c'), smooth(-.16, -.25, q[:, 1])), ou * .92); e = e * (1 - ou)[:, None]      # the barbs under the jaw
C[m], Em[m], NM[m] = c, e, nm_; w3 = m.astype(float); im8 = lambda a: Image.fromarray((srgb(a) * 255 + .5).clip(0, 255).astype(np.uint8)); C, Em = bleed_near(C, MK) if 'bleed_near' in globals() else C, Em
def setim(i, a): t = g['images'][i]['mimeType'].split('/')[1].upper(); f = io.BytesIO(); im8(a).save(f, t, **(dict(quality=95) if t != 'PNG' else {})); V_[g['images'][i]['bufferView']] = f.getvalue()
setim(ic, C); setim(ie, Em)
BWD = lambda y: np.interp(y, [1.05, 1.25, 1.6, 1.9], [.178, .176, .134, .104]); BY0 = 1.832; s_ = np.isin(W.argmax(1), [bi[z_] for z_ in ('neck', 'chest', 'spine') if z_ in bi]) & (P[:, 2] > .45); AT = A0[np.isin(A0[:, 1], [b.names[z_] for z_ in ('neck', 'chest', 'spine') if z_ in b.names])]; GA = np.zeros_like(P); m9 = s_ & (P[:, 1] > 1.) & (P[:, 1] < 1.86) & (np.abs(P[:, 0]) < .20); GA[m9] = grads(AT, P[m9], .006); P = P - GA * (.042 * s_ * smooth(1.02, .84, np.abs(P[:, 0]) / BWD(P[:, 1])) * smooth(1.02, 1.07, P[:, 1]) * smooth(BY0 + .01, BY0 - .03, P[:, 1]) * smooth(.05, .35, GA[:, 2]))[:, None]; used = np.unique(IX); rm = np.full(len(P), -1); rm[used] = np.arange(len(used)); keep = {k: v for k, v in SK.items() if k not in ('attributes', 'indices')}; SK.clear(); SK.update({**keep, **geo(P[used], N[used], U[used], rm[IX], W[used])})
# ============================================================ new parts. Six pictures in one atlas; every part gives (points, normals, (tile, u, v), triangles, weights)
T_ = 512; TILES = 4, 2; VV, NN, UU, FF, WW = [], [], [], [], []; cntv = 0
def part(v, f, tile, uv, w, mir=True, n=None):
    global cntv; f = np.asarray(f); n = normals(v, f) if n is None else n; u0 = np.c_[(tile % 4 + .012 + .976 * np.clip(uv[:, 0], 0, 1)) / 4, (tile // 4 + .012 + .976 * np.clip(uv[:, 1], 0, 1)) / 2]
    for sg in ((1, -1) if mir else (1,)): VV.append(v * V(sg, 1, 1)); NN.append(n * V(sg, 1, 1)); UU.append(u0); FF.append((f if sg > 0 else f[:, ::-1]) + cntv); WW.append(w); cntv += len(v)
def grid_f(a, k): i, j = np.meshgrid(np.arange(a - 1), np.arange(k - 1), indexing='ij'); o = (i * k + j).ravel(); return np.vstack([np.c_[o, o + k, o + 1], np.c_[o + 1, o + k, o + k + 1]])
def facing(v, f, d): return f if (np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]).sum(0) @ d) > 0 else f[:, ::-1]
def scute(p, d, n, L_, w, th, bone, seed=.5, mir=True):
    """One small scale: a shield with a soft keel, root sunk into the skin, tip a little up."""
    n = unit(n); d = unit(np.asarray(d) - n * np.dot(d, n)); sd = np.cross(d, n); t = np.linspace(0, 1, 6); x = np.linspace(-1, 1, 5); wt = np.array([.62, .92, 1., .86, .56, .10]) * w; v = np.array([p + d * L_ * (a - .30) + sd * wt[i] * b_ + n * (th * (1 - b_ ** 2) * (.35 + .65 * a) + .30 * th * (1 - abs(b_)) * a - th * .40 + th * .20 * a) for i, a in enumerate(t) for b_ in x]); f = facing(v, grid_f(6, 5), n); part(v, f, 0, np.c_[np.repeat(t, 5) * .98, (np.floor(seed * 7) + .06 + .88 * (np.tile(x, 6) + 1) / 2) / 7], one(len(v), bone), mir)
# ------------------------------------------------------------ the eyeball
yy = np.linspace(0, 2 * PI, 25)[:-1]; at2 = lambda xy, t=0.: EO + (EU * np.asarray(xy)[..., :1] + EV * np.asarray(xy)[..., 1:2]) * EZ + ED * np.asarray(t)[..., None] if np.ndim(t) else EO + (EU * np.asarray(xy)[..., :1] + EV * np.asarray(xy)[..., 1:2]) * EZ
def skin_z(xy): p = at2(xy); return (K.drop(A0, p, ED) - p) @ ED
rim = OUTL[::3] * V(1.12, 1.25); zr = skin_z(rim); cf = np.linalg.lstsq(np.c_[np.ones(len(rim)), rim], zr, rcond=None)[0]; print('eye plane', (cf / H).round(4), 'rest', (np.abs(zr - np.c_[np.ones(len(rim)), rim] @ cf).max() / H).round(4)); ND = unit(ED - EU * cf[1] / EZ - EV * cf[2] / EZ); E1 = unit(EU - ND * (EU @ ND)); E2 = np.cross(ND, E1); E2 = E2 if E2 @ EV > 0 else -E2; RB = V(.156, .106, .086) * H; mid2 = V(.04, .0); POLE = at2(mid2[None])[0] + ED * (cf @ np.r_[1, mid2]) + ND * .0085 * H; BC = POLE - ND * RB[2]
def ball_z(xy):
    o = at2(xy) - BC; M_ = np.stack([E1, E2, ND]); p, d = o @ M_.T / RB, M_ @ ED / RB; a_, b_, c_ = d @ d, p @ d, (p * p).sum(-1) - 1; D_ = b_ * b_ - a_ * c_; return np.where(D_ > 0, (-b_ + np.sqrt(np.maximum(D_, 0))) / a_, -.05 * H)
a_, p_ = np.meshgrid(np.linspace(0, 1.36, 20), np.linspace(0, 2 * PI, 41), indexing='ij'); d_ = np.stack([np.sin(a_) * np.cos(p_), np.sin(a_) * np.sin(p_), np.cos(a_)], -1).reshape(-1, 3); BV = BC + (d_ * RB) @ np.stack([E1, E2, ND]); BN = unit3(((d_ / RB) @ np.stack([E1, E2, ND]))) if 'unit3' in globals() else (lambda q: q / np.linalg.norm(q, axis=1, keepdims=True))((d_ / RB) @ np.stack([E1, E2, ND])); BF = facing(BV, grid_f(20, 41), ND); bx, by, _ = eyexy(BV); BU = np.c_[(bx / 3 + .5).clip(.002, .998), (.5 - by / 2.2).clip(.002, .998)]
iu = int(np.argmax(OUTL[:, 0])); ui = int(np.argmin(OUTL[:, 0])); up2 = OUTL[ui:iu + 1] if ui < iu else np.vstack([OUTL[ui:], OUTL[:iu + 1]]); lo2 = np.vstack([OUTL[iu:], OUTL[:ui + 1]])[::-1]; up2 = catmull(np.c_[up2, up2[:, 0] * 0], 41)[:, :2]; lo2 = catmull(np.c_[lo2, lo2[:, 0] * 0], 41)[:, :2]
def eye_pic(S=1024):
    y, x = np.mgrid[0:S, 0:S] / (S - 1); x, y = (x - .5) * 3, (.5 - y) * 2.2; ix, iy, ir = .10, .02, .60; X_, Y_ = x - ix, y - iy; r = np.hypot(X_, Y_) / ir; a = np.arctan2(Y_, X_); ns = lambda k1, k2, o, oc=3: noise3(np.stack([np.cos(a) * k1, np.sin(a) * k1, r * k2 + o], -1).reshape(-1, 3), 1., oc).reshape(S, S) - .5
    n1, n2, n3 = ns(5., 3.2, 0.), ns(15., 3.0, 4.), ns(34., 4.5, 9.); fb = fibres(a + .16 * n1, r); half_ = .130 * np.clip(1 - (Y_ / .585) ** 2, 0, 1) ** 1.55; sl = np.abs(X_ + .012 * np.sin(Y_ * 9)) - half_ - .010 * (n3 + n2) * (np.abs(Y_) < .5); inp = smooth(.012, -.010, sl) * (np.abs(Y_) < .585)
    heat = np.exp(-np.clip(sl, 0, None) / .16); q = r * .92 + .34 * n1 + .22 * n2 - .16 * (fb - .5) - .26 * heat + .20 * smooth(-.25, .40, Y_); c = ramp3(['#ffe89a', '#ffc53c', '#ff9716', '#f35f0a', '#b92a08', '#5c1008', '#2a0608'], q)
    ve = np.abs(ns(9., 1.6, 2., 4)) * 2; vein = smooth(.085, .010, ve) * smooth(1.05, .5, r) * smooth(.02, .10, sl); c = mix(c, hexc('#ffe9a0'), vein * .75); cr = smooth(.10, .22, n2 + .55 * n3 + .30 * smooth(.45, .95, r) - .10) * smooth(.30, .55, r); c = mix(c, hexc('#5a1408'), cr * .62); th = smooth(.05, .01, np.abs(n2 + .55 * n3 + .30 * smooth(.45, .95, r) - .20)) * smooth(.35, .6, r) * smooth(1.05, .9, r); c = mix(c, hexc('#ffb038'), th * .55)
    lb = smooth(.84, 1.04, r + .10 * n2); c = mix(c, hexc('#260608'), lb); sc = smooth(1.02, 1.12, r); c = mix(c, ramp3(['#5a1610', '#34090b', '#1c0507'], np.clip(.4 + 1.2 * n1 + .5 * (r - 1), 0, 1)), sc); col = c.copy(); edge = np.exp(-(sl / .020) ** 2) * (np.abs(Y_) < .57) * (1 - inp); c = mix(c, hexc('#fff0b4'), edge * .55); c = mix(c, hexc('#0b0204'), inp)
    yu = np.interp(x, up2[:, 0], up2[:, 1]); yl = np.interp(x, lo2[:, 0], lo2[:, 1]); sh = smooth(.36, .02, yu - y + .02 * n1); lw = smooth(.09, .0, y - yl); c = c * (1 - .74 * sh)[..., None] * (1 - .35 * lw)[..., None]; e = col * ((1 - inp) * (1 - .92 * sh) * (1 - lb * .8) * (1 - .5 * lw) * (.42 + .30 * heat + .35 * vein))[..., None]; e = e + hexc('#ff6a10') * (edge * (1 - sh) * .35)[..., None]
    gx, gy = X_ + .165, Y_ - .035; t = np.radians(-16); u, v = gx * np.cos(t) + gy * np.sin(t), -gx * np.sin(t) + gy * np.cos(t); gl = smooth(1.35, .55, ((np.abs(u) / .050) ** 2.6 + (np.abs(v) / .070) ** 2.6) ** (1 / 2.6)); c = mix(c, V(1., .97, .92), gl * .80); e = mix(e, V(.62, .58, .52), gl * .8); wet = np.exp(-((y - yl - .045) / .013) ** 2) * smooth(-.8, -.2, x) * smooth(.95, .4, x) * (.6 + .4 * np.sin(x * 14)); c = mix(c, V(1., .86, .68), wet * .45); e = e + wet[..., None] * V(.20, .13, .07)
    f8 = lambda z: Image.fromarray((srgb(z) * 255 + .5).astype(np.uint8)); return Image.merge('RGBA', (*f8(c * .82).split(), Image.new('L', (S, S), 255))), f8(np.clip(e, 0, 1))
# ------------------------------------------------------------ the lids: a heavy one above, a slim one below, both run out flat into the skin
def lid(cv, th, wd_, sgn, tile):
    n = len(cv); s = np.linspace(0, 1, n); tg = np.gradient(cv, axis=0); nr = np.c_[-tg[:, 1], tg[:, 0]] / np.linalg.norm(tg, axis=1)[:, None]; nr = nr * np.where(nr[:, 1:] * sgn < 0, -1, 1); nr = gaussian_filter(nr, (3, 0)); nr /= np.linalg.norm(nr, axis=1)[:, None]; pr = np.interp(s, [0, .10, .30, .60, .88, 1], [.25, .62, 1., 1., .60, .22]); TH, WD = th * H * pr, wd_ * (.45 + .55 * pr); prof = ((.030, 'b', -.02), (-.022, 'b', .18), (-.036, 'b', .52), (-.016, 'b', .88), (.050, 'b', 1.03), (.30, .34, .92), (.55, .66, .62), (.80, .90, .25), (1.0, 1., .02), (1.18, 1., -.35)); R = []
    for o, mixz, hh in prof:
        off = np.full(n, o) if mixz == 'b' else WD * o; xy = cv + nr * off[:, None]; zs = gaussian_filter1(skin_z(xy), 1.6); zb = np.maximum(ball_z(cv + nr * np.minimum(off, .05)[:, None]), skin_z(cv) - .016 * H); zb = gaussian_filter1(zb, 1.2); z = zb + hh * TH if mixz == 'b' else lerp(zb, zs, mixz) + hh * TH; R.append(at2(xy) + ED * z[:, None])
    v = np.stack(R, 1).reshape(-1, 3); f = facing(v, grid_f(n, len(prof)), ED); vv = np.array([0, .04, .08, .13, .22, .42, .62, .80, .92, 1.]); part(v, f, tile, np.c_[np.repeat(s, len(prof)), np.tile(vv, n)], one(len(v), 'head')); return np.stack(R, 1), nr, pr
from scipy.ndimage import gaussian_filter1d; gaussian_filter1 = lambda a, s: gaussian_filter1d(a, s, mode='nearest')
LU, nu, pu_ = lid(up2, .0235, .46, 1, 1); LL, nl, pl_ = lid(lo2, .0095, .26, -1, 2)
def on_lid(L_, i, k): a = L_[min(i + 1, len(L_) - 1), k] - L_[max(i - 1, 0), k]; c_ = L_[i, k + 1] - L_[i, k - 1]; n = unit(np.cross(a, c_)); return L_[i, k], n if n @ ED > 0 else -n, unit(a), unit(c_)
for j, i in enumerate(range(3, 35, 4)): p, n, a, c_ = on_lid(LU, i, 4); k = pu_[i]; scute(p + c_ * .010 * H * k, a * .55 + c_ * .80, n, .046 * H * (.45 + .55 * k), .0185 * H * (.5 + .5 * k), .0062 * H * k, 'head', (j * .37) % 1)
for j, i in enumerate(range(5, 35, 4)): p, n, a, c_ = on_lid(LU, i, 6); k = pu_[i]; scute(p, a * .75 + c_ * .60, n, .044 * H * (.45 + .55 * k), .0190 * H * (.5 + .5 * k), .0050 * H * k, 'head', (j * .61 + .2) % 1)
for j, i in enumerate(range(5, 34, 4)): p, n, a, c_ = on_lid(LL, i, 5); k = pl_[i]; scute(p, a * .9 + c_ * .35, n, .034 * H * (.5 + .5 * k), .0120 * H * (.5 + .5 * k), .0034 * H * k, 'head', (j * .43 + .1) % 1)
# ------------------------------------------------------------ small scales along the lips
lipy = lambda z: -.092 - np.tan(np.radians(3)) * (z - .44)
def lipline(dy, bone, n, z0, z1, L_, w, th, tilt):
    zs = np.linspace(z0, z1, 200); pts, nrm = [], []
    for z in zs: p, nn = K.hit(h(0, lipy(z) + dy, z), V(1, 0, 0), .4); pts.append(p); nrm.append(nn)
    zc = z1 - .012
    for a in np.linspace(.1, PI / 2 - .03, 40): d = V(np.cos(a), 0, np.sin(a)); p, nn = K.hit(h(0, lipy(zc) + dy, zc), d, .4); pts.append(p); nrm.append(nn)
    pts, nrm = np.array(pts), np.array(nrm); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    for j in range(n):
        u = (j + .5) / n * s[-1]; p = np.array([np.interp(u, s, pts[:, k]) for k in range(3)]); q = np.array([np.interp(u + .004, s, pts[:, k]) for k in range(3)]) - np.array([np.interp(u - .004, s, pts[:, k]) for k in range(3)]); nn = unit(np.array([np.interp(u, s, nrm[:, k]) for k in range(3)])); k = np.interp(j / n, [0, .2, .8, 1], [.70, 1., .90, .55]); scute(p, -unit(q) + V(0, tilt, 0), nn, L_ * H * k, w * H * k, th * H * k, bone, (j * .381) % 1)
K.base = AS; lipline(.0250, 'head', 24, .13, .565, .030, .0120, .0050, .22); lipline(-.0235, 'jaw', 20, .13, .500, .030, .0115, .0046, -.20)
# ============================================================ inside the mouth
jo = V(*[q[2] for q in b.bones if q[0] == 'jaw'][0]); RJ = rot(np.degrees(OPEN)); jaw = lambda q: jo + (np.asarray(q) - jo) @ RJ.T
def unpose(p, wj):      # points of the open mouth back into the shut one
    M_ = wj[:, None, None] * RJ + (1 - wj)[:, None, None] * np.eye(3); t = wj[:, None] * (jo - RJ @ jo); return np.linalg.solve(M_, (p - t)[..., None])[..., 0]
ww = lambda wj: one(len(wj), 'jaw') * wj[:, None] + one(len(wj), 'head') * (1 - wj)[:, None]; zz = np.linspace(.045, .40, 60); K.base = A0; XU = np.array([K.hit(h(0, lipy(z) + .012, z), V(1, 0, 0), .4)[0][0] for z in zz]) / H; XL = np.array([K.hit(h(0, lipy(z) - .014, z), V(1, 0, 0), .4)[0][0] for z in zz]) / H
XU = np.minimum(XU, XL + .022)      # the skin of the cheek starts under the cheekbone, not on it
def cheek(front=.335, th=.0085):
    nc = 21; ao_ = np.linspace(0, 1, 33); rm_ = np.linspace(PI / 2, -PI / 2, 9)[1:-1]; ai_ = np.linspace(1, 0, 13); A_ = np.r_[ao_, 1 + 0 * rm_, ai_]; sd = np.r_[0 * ao_ + 1., np.sin(rm_), 0 * ai_ - 1.]; bu = np.r_[0 * ao_, np.cos(rm_), 0 * ai_]; m = len(A_); a, c_ = np.tile(A_, nc), np.repeat(np.linspace(0, 1, nc), m); sd, bu = np.tile(sd, nc), np.tile(bu, nc)
    mid = np.sin(PI * c_); fr_ = lerp(front, front - .085, smooth(.45, 1., c_)); zf = .05 + (fr_ - .05) * (1 - .46 * mid ** .50); z = .05 + (zf - .05) * a; fold = np.cos((a - 1) * 2 * PI * 3.5); up_ = np.c_[np.interp(z, zz, XU) - .010, lipy(z) + .014, z]; lo_ = np.c_[np.interp(z, zz, XL) - .010, lipy(z) - .016, z]
    p = lerp(up_, lo_, c_[:, None]) * H + hc; q = lerp(up_ * H + hc, jaw(lo_ * H + hc), c_[:, None]); am = .0068 * mid ** .6 * (.35 + .65 * a) + .0010; hw = th * (.55 + .45 * mid) * (1 + .5 * smooth(.86, 1., a) * mid) / 2; q[:, 0] += (-.010 * mid * (.4 + .6 * a) + am * fold * (sd > -.99) * 1. + am * fold * (sd <= -.99) * .8 + hw * sd) * H; q[:, 2] += bu * hw * H; v = unpose(q, c_); f = grid_f(nc, m); n = normals(q, f); lead = n[m * (nc // 2) + 16]; f = f if lead[0] > 0 else f[:, ::-1]; n = normals(q, f); u = np.where(sd > -.99, a * .80 + .10 * bu, .90 + .10 * (1 - a)); part(v, f, 3, np.c_[u, c_], ww(c_), n=n)
cheek()
def throat():      # a dark round hole where the cheeks meet, the furnace lies behind it
    a, c_ = np.meshgrid(np.linspace(0, 1, 9), np.linspace(0, 2 * PI, 25), indexing='ij'); a, c_ = a.ravel(), c_.ravel(); z0 = .185; u_ = h(0, lipy(z0) + .014, z0); l_ = jaw(h(0, lipy(z0) - .020, z0)); m_ = (u_ + l_) / 2; hy = np.linalg.norm(u_ - l_) / 2; wj = np.clip(.5 - .5 * a * np.sin(c_), 0, 1); p = m_ + np.c_[a * np.cos(c_) * .046 * H, a * np.sin(c_) * hy * 1.15, -(1 - a ** 2) * .055 * H]; v = unpose(p, wj); f = facing(p, grid_f(9, 25), V(0, 0, 1)); part(v, f, 5, np.c_[.5 + .5 * a * np.cos(c_), .5 - .5 * a * np.sin(c_)], ww(wj), False, normals(p, f))
throat()
def tongue():      # thick at the root, arched, a groove down the middle, the tip lifted
    n, sg = 26, 20; C_ = catmull([h(0, -.128, .150), h(0, -.098, .240), h(0, -.080, .330), h(0, -.084, .420), h(0, -.100, .485), h(0, -.092, .535)], n); t = np.linspace(0, 1, n); wx = np.interp(t, [0, .2, .55, .8, .93, 1], [.046, .054, .050, .036, .018, .002]) * H; wy = np.interp(t, [0, .3, .7, .93, 1], [.026, .026, .019, .010, .001]) * H; a = np.arange(sg) / sg * 2 * PI; T = unit3_(np.gradient(C_, axis=0)); B_ = np.cross(T, V(1, 0, 0)); B_ = np.where(B_[:, 1:2] < 0, -B_, B_); gr = np.exp(-(np.cos(a) / .22) ** 2) * (np.sin(a) > 0) * .45; bmp = .05 * np.sin(t * 75)[:, None] * (np.sin(a) > 0)[None]
    v = (C_[:, None] + V(1, 0, 0) * (wx[:, None] * np.cos(a)[None])[..., None] + B_[:, None] * (wy[:, None] * (np.sin(a) * (1 - gr))[None] * (1 + bmp))[..., None]).reshape(-1, 3); f = np.array([t_ for i in range(n - 1) for j in range(sg) for k in [(j + 1) % sg] for t_ in ([i * sg + j, (i + 1) * sg + j, i * sg + k], [i * sg + k, (i + 1) * sg + j, (i + 1) * sg + k])]); f = f if (np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]) * (v[f].mean(1) - np.repeat(C_, sg, 0)[f].mean(1))).sum() > 0 else f[:, ::-1]; part(v, f, 6, np.c_[np.repeat(t, sg), np.tile(.5 + .5 * np.sin(a), n)], one(len(v), 'jaw'), False)
unit3_ = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9); tongue()
# ------------------------------------------------------------ throat and breast: broad belly plates, each one lies over the next, soft round edges
AT = A0[np.isin(A0[:, 1], [b.names[z_] for z_ in ('neck', 'chest', 'spine') if z_ in b.names])]
def front_of(x, y):      # where the breast is, seen from the front
    p0 = np.c_[x, y, np.interp(y, [.90, 1.22, 1.54, 1.86], [.82, .82, 1.06, 1.10]) + .30]; t = np.linspace(0, .75, 260); F_ = field(AT, (p0[:, None] - V(0, 0, 1.) * t[None, :, None]).reshape(-1, 3)).reshape(len(p0), -1); i = np.where((F_ < 0).any(1), np.argmax(F_ < 0, 1), -1); return p0 - V(0, 0, 1.) * t[i][:, None], i > 0
def breast(n=11, y0=1.832, dy=.0700):
    from scipy.spatial import cKDTree; k_ = ok & (P[:, 1] < 1.95) & (P[:, 2] > .35); TW = cKDTree(P[k_]); WB = W[k_]; t = np.array([0, .22, .46, .68, .84, .94, 1., .965]); of = np.array([-.022, -.012, .0015, .0105, .0148, .0145, .0110, .0030]); sx = np.linspace(-1, 1, 21); rng_ = np.random.default_rng(4)
    def soft_w(v): d, j = TW.query(v, k=160); g = np.exp(-(d / .055) ** 2) + 1e-9; w = (WB[j] * g[..., None]).sum(1); return w / w.sum(1, keepdims=True)      # neighbours move together, no edge breaks when he tucks his chin
    for i in range(n):
        yt = y0 - dy * i; wd = float(np.interp(yt, [1.05, 1.25, 1.6, 1.9], [.178, .176, .134, .104])) * (1 + .03 * rng_.uniform(-1, 1)); L_ = dy * 1.62; s_, t_ = np.meshgrid(sx, t); r_ = np.abs(s_); y = yt - L_ * t_ * (1 - .42 * r_ ** 3.2) + .30 * wd * r_ ** 2 * .55 - .012 * (1 - r_ ** 2); x = s_ * wd; q, okq = front_of(x.ravel(), y.ravel())
        if okq.mean() < .98: print('plate', i, 'left out', okq.mean().round(2)); continue
        n_ = grads(AT, q, .004); o_ = (np.repeat(of, 21) * (1 - r_.ravel() ** 5) - .004 * r_.ravel() ** 8) * lerp(1., .70, smooth(8, 11, i)); v = q + n_ * o_[:, None]; f = facing(v, grid_f(len(t), 21), V(0, .1, 1)); nn = normals(v, f); part(v, f, 7, np.c_[.5 + .5 * s_.ravel(), np.repeat(np.array([0, .22, .46, .68, .84, .94, .985, 1.]), 21)], soft_w(v), False, nn)
    print('breast plates', n)
breast()
# ============================================================ the atlas of the new parts
def atlas():
    C_ = np.zeros((T_ * 2, T_ * 4, 3)); E_ = np.zeros_like(C_); y, x = np.mgrid[0:T_, 0:T_] / (T_ - 1.); ns = lambda a, b_, o, oc=3: noise3(np.stack([x * a, y * b_, 0 * x + o], -1).reshape(-1, 3), 1., oc).reshape(T_, T_) - .5; flat = lambda c: np.broadcast_to(hexc(c) if isinstance(c, str) else c, (T_, T_, 3)).copy()
    def tile(i, c, e): r, k = divmod(i, 4); C_[r * T_:(r + 1) * T_, k * T_:(k + 1) * T_] = np.clip(c, 0, 1); E_[r * T_:(r + 1) * T_, k * T_:(k + 1) * T_] = np.clip(e, 0, 1)
    k7 = np.floor(y * 7); s = np.abs((y * 7) % 1 - .5) * 2; rv = ((k7 * .618) % 1); fine = ns(26., 60., 1.); c = mix(flat(LIDC * .75), flat(hexc('#7a2030')), np.clip(.25 + .5 * x + .5 * (rv - .5), 0, 1) * .75); c = c * (1 + .5 * fine)[..., None]; c = mix(c, flat('#1a090f'), np.maximum(smooth(.70, 1., s), smooth(.22, .0, x)) * .8); c = mix(c, flat('#c0504a'), np.exp(-(s / .16) ** 2) * smooth(.25, .7, x) * smooth(1., .8, x) * .30); tile(0, c, c * 0)
    for i, wl in ((1, .085), (2, .10)):      # lids: v = 0 at the wet edge. The dark line is thin and uneven
        r_ = y * 9; row = np.floor(r_); fx = x * (26 - row) + .5 * (row % 2); cell = np.hypot((fx % 1 - .5) * 2, (r_ % 1 - .35) * 1.5); c = flat(LIDC * .92) * (.80 + .45 * smooth(1.05, .3, cell) + .5 * ns(20., 20., 3.))[..., None]; c = mix(c, flat('#7a2432'), smooth(.10, .28, y) * smooth(.55, .30, y) * .45); c = c * lerp(1., .92, y)[..., None]; w_ = wl * (.75 + 1.1 * ns(7., 1., 5.) * 2 + .30 * np.sin(x * 9)); c = mix(c, flat('#7e1c14'), smooth(.20, .10, y) * .55); c = mix(c, flat('#13050a'), smooth(w_ + .025, w_ - .01, y)); tile(i, c, c * 0)
    fo = .5 + .5 * np.cos((np.clip(x / .80, 0, 1) - 1) * 2 * PI * 3.5); mi = np.sin(PI * y); r_ = y * 13; row = np.floor(r_); fx = x * 15 + .5 * (row % 2); cell = np.hypot((fx % 1 - .5) * 2, (r_ % 1 - .35) * 1.5); rn = np.modf(np.abs(np.sin(row * 12.9 + np.floor(fx) * 78.2) * 43758.5))[0]; sk = flat(LIDC * .95) * (.78 + .40 * smooth(1.05, .3, cell) + .30 * (rn - .5) + .4 * ns(20., 20., 3.))[..., None]; fl_ = mix(flat('#4c151b'), flat('#84262a'), fo * .85 + .5 * ns(9., 4., 7.)); w_ = smooth(.18, .62, mi * (.55 + .45 * x) + .35 * ns(6., 6., 5.)) * smooth(.05, .35, x); c = mix(sk, fl_, w_) * (.76 + .24 * fo)[..., None]; hot = smooth(.62, .84, x) * smooth(.95, .84, x) * mi ** .5; c = mix(c, flat('#c8401a'), hot * .55); inn = smooth(.88, .94, x); c = mix(c, flat('#360a0c'), inn); tile(3, c, flat('#ff5a0c') * (hot * .06 + inn * .05)[..., None]); fd = .5 + .5 * np.sin(y * PI * 5 + 3. * ns(2., 5., 2.))
    q = np.clip(1.05 - x * 1.05 + .5 * ns(4., 7., 11.), 0, 1); c = ramp3(['#1c0407', '#4a0a0a', '#a52408', '#ff7a14', '#ffc04a'], q); c = c * (.7 + .5 * fd)[..., None]; tile(4, c * .6, c * smooth(.25, .95, q)[..., None] * .85)
    r = np.hypot(x - .5, y - .5) * 2; fl = ns(3.2, 2.4, 21., 3); q = np.clip(1.02 - r * 1.62 + .55 * fl, 0, 1) * smooth(.98, .62, r); c = ramp3(['#160306', '#4a0808', '#c23006', '#ff8a18', '#ffd76a', '#fff2c4'], q); tile(5, c * .45, c * (.15 + .85 * q)[..., None])
    sd = y; mid_ = smooth(.80, 1., sd); c = ramp3(['#ff8a2a', '#c83814', '#8e2016', '#7c1c18', '#93261c'], np.clip(x * 1.1, 0, 1)); c = c * (1 + .8 * ns(60., 22., 31.) + .4 * ns(9., 4., 3.))[..., None]; c = mix(c, flat('#3a080c'), smooth(.62, .10, sd) * .75); c = mix(c, flat('#5a0e10'), smooth(.93, 1., sd) * smooth(.0, .2, x) * .7); tile(6, c * .85, c * (smooth(.55, .0, x) * .55 + .02)[..., None])
    k_ = np.clip(y, 0, 1); gr = ns(3., 34., 41.); c = ramp3(['#4a1a0e', '#8e4416', '#c4762a', '#dc9038', '#eca648'], np.clip(.04 + 1.0 * k_ ** .75 + .16 * gr + .14 * ns(9., 3., 47.), 0, 1)); c = c * (1 - .42 * smooth(.62, 1., np.abs(x - .5) * 2))[..., None]; c = mix(c, flat('#ffc878'), np.exp(-((k_ - .925) / .022) ** 2) * .40); c = mix(c, flat('#7a2c10'), smooth(.955, .99, k_)); tile(7, c * .84, mix(c * .05, flat('#ff6408'), smooth(.965, 1., k_) * .42))
    im = lambda a: Image.fromarray((srgb(a) * 255 + .5).astype(np.uint8)); return im(C_), im(E_)
ac, ae = atlas(); put('face', np.vstack(VV), np.vstack(NN), np.vstack(UU), np.vstack(FF), np.vstack(WW), ac, ae, .62)
def cap_out(S=1024):
    nn_ = normals_grid = None; full = np.concatenate([CP, (CP[:, 1:-1] * V(-1, 1, 1))[:, ::-1]], 1); k = full.shape[1]; v = full.reshape(-1, 3); ph = np.r_[CPH, PI - CPH[1:-1][::-1]]; f = np.array([t for i in range(na - 1) for j in range(k) for jj in [(j + 1) % k] for t in ([i * k + j, (i + 1) * k + j, i * k + jj], [i * k + jj, (i + 1) * k + j, (i + 1) * k + jj])]); f = facing(v, f, V(0, 0, 1)); n0 = grads(AN, v, .0025); T_g = np.repeat(CT, k); uv = np.c_[.5 + .488 * T_g * np.cos(np.tile(ph, na)), .5 - .488 * T_g * np.sin(np.tile(ph, na))]
    O, M = raster(uv.astype(np.float32), f.astype(np.int64), np.c_[v, n0].astype(np.float32), S); m = M.astype(bool); X, Nx = O[m][:, :3].astype(float), O[m][:, 3:6].astype(float); Nx /= np.linalg.norm(Nx, axis=1, keepdims=True); sp = ns['skin_paint']; sp.__globals__['NOSTRIL'] = 0.; K.mesh = (v, f, n0); c, hm, ro, e = sp(X, Nx); ao = occlusion(AN, X, Nx); H_ = np.zeros((S, S)); H_[m] = hm; bl = gaussian_filter(H_, S / 300.) / np.maximum(gaussian_filter(m.astype(float), S / 300.), .05); c = c * (1 + .22 * np.clip((hm - bl[m]) * 150, -1, 1))[:, None]; c = c * mix(np.ones((len(X), 3)), V(*getattr(K, 'shade', (.80, .52, .50))), np.clip((1 - ao) * 1.05, 0, 1))
    no = nostril(X); n9 = noise3(X, 70., 3); c = mix(c, hexc('#7a2630'), np.exp(-((no - 1.30) / .22) ** 2) * .45); c = mix(c, hexc('#12060a'), smooth(1.14, .84, no)); hot = smooth(.60, .10, no + .45 * (n9 - .5)); ec = ramp(['#4a0a04', '#c23206', '#ff7a16', '#ffb84a'], hot * .72); c = mix(c, ec * .35, hot); e = e * (1 - smooth(1.15, .9, no))[:, None] + ec * (hot * .62)[:, None]; H_[m] = hm * smooth(.9, 1.4, no)
    C1, E1_ = np.zeros((S, S, 3)), np.zeros((S, S, 3)); C1[m], E1_[m] = c, e; im = lambda a: Image.fromarray((srgb(np.clip(a, 0, 1)) * 255 + .5).astype(np.uint8)); nI = Image.fromarray(((bleed(height_normal(H_, O[..., :3], O[..., 3:6], M), M) * .5 + .5) * 255 + .5).astype(np.uint8))
    nv = nostril(v); sx = np.where(v[:, 0] < 0, -1, 1)[:, None]; dn = np.c_[sx, sx * 0 + 1, sx * 0 + 1] * NN9; w = v + dn * ((-.0190 * smooth(1.05, .15, nv) + .0026 * np.exp(-((nv - 1.32) / .28) ** 2)) * H)[:, None] + n0 * (lerp(.0011, -.0050, smooth(.93, 1., T_g)) * H)[:, None]; w[:k] = w[:k].mean(0); n = smoothn(w, n0, f, np.arange(len(w))); n = np.where((T_g > .90)[:, None], n0, n); print('cap', len(v), 'verts, nostril points', (nv < 1).sum())
    put('nose', w, n, uv, f, one(len(w), 'head'), im(bleed(C1, M)), im(bleed(E1_, M)), .64); g['materials'][-1]['normalTexture'] = dict(index=tex(nI)); g['materials'][-1]['doubleSided'] = False
from forge import height_normal, occlusion, bleed; cap_out()
ec_, ee_ = eye_pic(); put('eye', np.vstack([BV, BV * V(-1, 1, 1)]), np.vstack([BN, BN * V(-1, 1, 1)]), np.vstack([BU, BU]), np.vstack([BF, BF[:, ::-1] + len(BV)]), one(2 * len(BV), 'head'), ec_, ee_, .58)
from firekit import Fire
FM = Fire.__new__(Fire); FM.K, FM.TON, FM.extra, FM.fns, FM.r = K, [], [], {}, np.random.default_rng(12); wd14 = np.interp(np.linspace(0, 1, 14), [0, .14, .30, .45, .60, .74, .88, 1], [.62, 1., .98, .68, .46, .33, .20, .02]); lipx = lambda z: float(np.interp(z, zz, XU))
def mtongue(pts, w, out, st=1., more=1):      # points of the open mouth
    C = catmull([np.asarray(q_, float) for q_ in pts], 14); nr = np.tile(unit(V(*out)), (14, 1)); FM.TON.append((C, wd14 * w * H, ('jaw', 'head'), nr, .95 * st))
    for k_ in range(more): sd = unit(np.cross(C[6] - C[0], nr[6]) + 1e-6) * (1 if len(FM.TON) % 2 else -1); FM.TON.append(((C + sd * w * H * .8 * np.linspace(.4, 1, 14)[:, None]), wd14 * w * H * FM.r.uniform(.5, .7), ('jaw', 'head'), nr, .75 * st))
for sg, z0, up_, w_, bk, fw in ((1, .268, -.044, .026, .050, .030), (1, .352, -.032, .021, .058, .040), (-1, .258, -.050, .024, .042, .030), (-1, .325, -.036, .021, .056, .036), (-1, .402, -.060, .017, .050, .036)):      # they lick out over the lip, each in its own way, and are drawn back along the cheek
    r0 = jaw(h(sg * .030, -.100, z0)); yr = (r0 - hc)[1] / H; lx = lambda z: lipx(z) if z < .39 else lipx(.39) - (z - .39) * .35; T9 = [r0]
    for u, out_ in ((.26, .45), (.50, .92), (.72, 1.12), (.88, 1.02), (1.0, 1.26)): z = z0 + fw * np.sin(PI * min(1, u * 1.25)) - bk * u ** 2.2; T9.append(h(sg * lerp(.030, lx(z) + .012, out_), lerp(yr, up_, u ** .92), z))
    mtongue(T9, w_, (sg, .1, .3), more=1 if w_ > .02 else 0)
for x0, L_, w_, dy_, s9 in ((.004, .345, .034, .030, 1), (.030, .235, .024, .050, -1), (-.030, .270, .026, .044, 1), (.012, .165, .024, .066, -1), (-.016, .120, .026, .070, 1)): mtongue([jaw(h(x0, -.096, .160)), jaw(h(x0 * 1.1, -.050, .160 + L_ * .25)), jaw(h(x0 * 1.3 + s9 * .010, -.030 + dy_ * .2, .160 + L_ * .48)), jaw(h(x0 * 1.5 - s9 * .012, -.030 + dy_ * .55, .160 + L_ * .72)), jaw(h(x0 * 1.7 - s9 * .004, -.014 + dy_, .160 + L_ * .88)), jaw(h(x0 * 1.8 + s9 * .014, .026 + dy_ * 1.3, .160 + L_))], w_, (x0 * 3, 1, .2), more=1)
q = FM._card(bn, bi, one); w_ = q['w'][:, bi['jaw']]; q['n'] = normals(q['v'], q['f']); q['v'] = unpose(q['v'], w_); put('steam_fire', np.asarray(q['v']), np.asarray(q['n']), np.asarray(q['uv']), q['f'], q['w'], q['color'], q['emit'], .9, True)
wonder.store(OUT, g, V_); json.dump(dict(H=float(H), hc=[float(z) for z in hc]), open(OUT + '.json', 'w')); print('written', OUT, os.path.getsize(OUT) // 1024, 'KB')
