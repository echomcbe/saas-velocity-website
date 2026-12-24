"""EARTH 6. MONTESTUDO, the Mountain That Took a Walk. A whole mountain has grown out of the shell of a low, wide, ancient walker, plate by plate, for ten thousand years.
ONE IDEA: the back of an old tortoise becomes a mountain: grassy plates, scree, a broad broken foot, forest, bent layers, snow; and one waterfall runs from the ledge into a pool on the shell.
The head is made of the same land: a ledge of layered stone with grass for a brow, two mountain lakes for eyes, a banded beak.
Power: weight (Step of Ages, The Mountain Sits Down). Outline: a wide flat stone below, a mountain above, a big calm head in front. Motif: the layer, bent like an old wave.
35 rose and violet rock / 30 moss and forest / 20 warm grey skin / 10 snow. SIZE: small eyes for the body, trees like grass. Differs from all others: lowest and slowest."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
import earth_a_kit as ea
import collections, sys as sy_; TC = collections.Counter(); put0 = Rock.put
def put_(s, v, f, *a, **k): fr = sy_._getframe(1); fr = fr if fr.f_code.co_name == '<module>' else fr.f_back; TC[fr.f_lineno] += len(f); return put0(s, v, f, *a, **k)
Rock.put = put_
GLOW = '#8fffd0'; H = .84; HS = H / .67
K = Rock('earth_06'); K.joint = .040; K.shade = (.50, .50, .62); b = K.b; B = b.bone
eyes_with(iris=(.0, .0, .86), pupil=(.40, .44), edge=.07, tint=lambda x, y, c, e: (lambda L: (np.dstack([L, c[..., 3:]]), L * .34))(ramp(['#ffd76a', '#c9c25a', '#2fb6a8', '#0f6f8c', '#0a3a5c'], np.clip((y + .62) / 1.05 + .05 * np.sin(x * 9), 0, 1).ravel()).reshape(x.shape + (3,))))      # two mountain lakes, gold on the bottom
# ================================================================ body: a wide low vault on four towers of legs, the neck stretched out like a pointing hand
S_ = .62; K.S, K.L, K.H = S_, .78, H; K.hc = V(0, .64, 1.74); hc = K.hc; h = K.h; N_ = [V(0, .56, .84), V(0, .52, 1.10), V(0, .56, 1.36)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, S_, -.55]); B('spine', 'hips', [0, S_, -.05]); B('chest', 'spine', [0, S_, .42]); B('neck', 'chest', N_[0]); B('head', 'neck', h(0, -.05, -.22)); B('jaw', 'head', h(0, -.10, .02)); T = K.tail = [V(0, .50, -1.00), V(0, .42, -1.16), V(0, .32, -1.30), V(0, .24, -1.42), V(0, .19, -1.52), V(0, .17, -1.60)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
b.ell('spine', [0, .60, -.05], [.70, .24, .92], .10); b.ell('chest', [0, .56, .52], [.52, .21, .40], .12); b.ell('hips', [0, .56, -.62], [.52, .21, .40], .12); b.chain(['neck', 'neck', 'neck', 'head'], [V(0, .56, .66)] + N_ + [h(0, 0, -.12)], [.26, .225, .205, .190, .175], .10); b.chain([f'tail{i}' for i in range(5)], T, [.14, .11, .085, .06, .04, .012], .08)
FL = [V(.42, .56, .56), V(.60, .34, .68), V(.60, .10, .72)]; BL = [V(.42, .54, -.60), V(.60, .34, -.68), V(.60, .10, -.66)]
for n, P, par in (('f', FL, 'chest'), ('b', BL, 'hips')):
    K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2]); b.cap(n + 'aR', P[0], P[1], .24, .205, .09); b.cap(n + 'bR', P[1], P[2], .200, .185, .06); b.cap(n + 'cR', P[2] + V(0, .02, 0), P[2] + V(0, -.02, .02), .200, .215, .05)
    for a in np.linspace(-.95, .95, 4): b.ell(n + 'cR', P[2] + V(np.sin(a) * .205, -.045, .02 + np.cos(a) * .205), [.055, .058, .050], .02, rot(0, np.degrees(a)))
K._e('head', (0, .020, -.05), (.215, .150, .250), .06); K._e('head', (.125, -.045, .05), (.095, .115, .165), .07); K._c('head', (0, .000, .08), (0, -.005, .25), .128, .090, .07); K._c('head', (0, .030, .22), (0, -.020, .345), .070, .052, .04); K._c('head', (0, -.030, .340), (0, -.108, .368), .046, .014, .022); K._c('head', (.086, -.050, .215), (.018, -.062, .345), .036, .028, .024);      # the beak: one blunt stone wedge
K._e('jaw', (0, -.145, .10), (.130, .055, .190), .05); K._c('jaw', (0, -.128, .17), (0, -.128, .262), .082, .044, .03); K.nz = .38; K.nos = []; b.cut('jaw', h(0, -.092, .255), V(.20, .0016, .075) * H, .005 * H); K.my = lambda P: hc[1] - .092 * H; K.mz = (.18, .50)      # it closes in one straight line
for z, w in ((-.13, .17), (-.20, .20), (-.27, .21), (-.34, .22), (-.42, .23), (-.50, .23)): K._c('head', (0, -.10, z), (w, .02, z - .02), .024, .020, .018)      # folds of old skin behind the jaw
NQ = np.array([h(.021, .058, z) for z in np.linspace(.6, .1, 500)]); NQ = NQ[np.argmax(forge.field(b.arrays(), NQ) < 0)]; b.cut('head', NQ, V(.0040, .0125, .012) * H, .003 * H, rot(0, 15, 52))      # two small round nostrils, high on the beak
K.freeze(); ED = unit(V(.88, .14, .46)); p, n = K.hit(h(0, .055, .150), ED, .5); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.ell('head', h(*(EO - ED * .026)), V(.080, .070, .036) * H, .022 * H, R_); b.cut('head', h(*(EO + ED * .012)), V(.062, .056, .040) * H, .008 * H, R_); b.ell('head', h(*(EO - ED * .050)), V(.056, .050, .038) * H, .005 * H)      # a low rim of bone all round the eye, no brow
EYES['wise'] = [(-1.0, .04), (-.70, .46), (-.08, .60), (.56, .44), (1.0, .0), (.76, -.44), (.28, -.70), (-.28, -.70), (-.76, -.46)]
K.look('wise', at=tuple(EO - ED * .002), look=tuple(ED), size=.056, top='#0a4a66', low='#f0c050', tilt=0, lid=.010, glow=.55, lash='#6c6472', pupil='#0a0810')
K.freeze()
# ================================================================ stones
LAY = ['#c8606e', '#8a3a56', '#e89a80', '#5a3270', '#b85270', '#74609a', '#f0bc98', '#a04862']
def cliff(P, N, x):      # the peak: bent layers of rose and violet, moss on every shelf, snow above
    c, hm, r, e = base_(P, N, x); y = P[:, 1] - PY; w = noise3(P, 3., 3) - .5; g = noise3(P, 26., 2) - .5; m = smooth(.42, .66, N[:, 1] + .5 * w + .2 * g) * smooth(.86, .44, y + .3 * w); g2 = noise3(P, 90., 2) - .5; c = mix(c, ramp(['#143f30', '#2f7038', '#6fa040', '#c0cc5a'], np.clip(.45 + 1.1 * g + .8 * g2 + .6 * w, 0, 1)), m); s_ = smooth(.66, .84, y + .45 * w + .16 * g + .22 * (N[:, 1] - .3)); c = mix(c, mix(X('#c8d8f4'), X('#ffffff'), np.clip(.6 + N[:, 1] * .6, 0, 1)), s_); u = smooth(.1, .9, -N[:, 1]) * smooth(.25, -.10, y); return mix(c, c * .6 + X('#4fb89a') * .4, u * .2), hm * 2. + .016 * (noise3(P * V(1, 3, 1), 9., 3) - .5) + .004 * m, r, e + X('#4fd8a8') * (u * .03)[:, None]
base_ = stone(['#33204a', '#7a3e5e', '#c4746e', '#f0bc9c'], 3.4, 1.0, .46, .10, rim='#f0c8b0', strata=((.10, 1, .16), .060, LAY, .60, 1.5), seed=6)
base2 = stone(['#4a4458', '#7a7480', '#b0a49a', '#dccdb4'], 5., .7, .5, .5, seed=3)
hill = stone(['#3a3a4a', '#77756f', '#b0a89a', '#ddd2be'], 4., .9, .46, .6, rim='#d8ccb4', rough=.96, strata=((0, 1, 0), .05, ['#8a6a86', '#b89a92', '#6a6a7a', '#c8b4a2'], .4), moss=(['#173f2c', '#35702f', '#7ba03c', '#c4c65a'], .66), seed=2)
# ================================================================ the shell: a hill of cut plates round a lake
def vault(u, v): u, v = np.asarray(u, float), np.asarray(v, float); r = lerp(.40, 1.06, u); y = .66 + .30 * (1 - ((r - .40) / .70) ** 2.2) - .02; return np.stack([np.sin(v) * .82 * r, y + .03 * np.sin(v * 5) * u, np.cos(v) * 1.06 * r - .05], -1)
KC = V(0, .35, -.05); P, N, r, _ = K.onsurf(vault, lambda u, v: .235 - .05 * (1 - u) + .04 * np.sin(v * 3), seed=6, out=KC, box=((0, 1), (-np.pi, np.pi))); print('plates', len(P)); TOPS = K.mosaic(P, N, r, hill, lambda p: 'chest' if p[2] > .35 else 'spine' if p[2] > -.45 else 'hips', thick=lambda P, N: .075 + .05 * smooth(.8, 1.0, P[:, 1]), gap=.018, bevel=.20, tilt=.14, sink=.05, mirror=False, proj=False, half=False, most=1.05, seed=4)
def lake(P, N, x): d = np.linalg.norm((P - V(0, 0, -.05)) / V(.36, 1, .46), axis=1); w = noise3(P, 9., 3) - .5; f_ = smooth(.30, .10, np.linalg.norm(P - FALL * V(1, 0, 1) - V(0, P[:, 1].mean(), 0), axis=1) + .2 * w); c = ramp(['#0f6a8a', '#2fc8c0', '#b8fff0'], np.clip(.25 + .5 * d + .5 * w, 0, 1)); c = mix(c, X('#ffffff'), f_); return c, .004 * w, np.full(len(P), .2), c * (.30 + .3 * f_)[:, None]
FALL = V(.17, 0, .30); a = np.arange(36) / 36 * 6.283; rr = np.linspace(0, 1, 7); v = np.array([[np.sin(q) * .37 * k, .93, np.cos(q) * .47 * k - .05] for k in rr for q in a]); f = np.array([t for i in range(6) for j in range(36) for t in ([i * 36 + j, (i + 1) * 36 + j, i * 36 + (j + 1) % 36], [i * 36 + (j + 1) % 36, (i + 1) * 36 + j, (i + 1) * 36 + (j + 1) % 36])]);       # (the lake lies under the mountain now)
# ================================================================ the peak
PY = 1.26; B('peak', 'spine', [0, PY + .5, -.05])
def crag(o, prof, k, seed, sq=(1, 1), lean=(0, 0), tw=.0):
    """A tower of rock with flat sides: prof = [(height, radius)], k corners that wander from level to level."""
    rg = np.random.default_rng(seed); j = rg.uniform(.80, 1.20, k); an = (np.arange(k) + rg.uniform(-.25, .25, k)) / k * 6.283; rows = []
    for i, (y, r_) in enumerate(prof): j = np.clip(j + rg.uniform(-.12, .12, k), .72, 1.28); rows.append(np.c_[np.cos(an + tw * i) * r_ * j * sq[0] + lean[0] * y, np.full(k, y) + rg.uniform(-.5, .5, k) * (.05 if 0 < i < len(prof) - 1 else .01), np.sin(an + tw * i) * r_ * j * sq[1] + lean[1] * y] + V(*o))
    n = len(rows); v = [np.vstack(rows)]; f = []; m = n * k; x = [np.full(m, .08)]
    for l in range(n - 1):
        for q in range(k): q4 = [l * k + q, l * k + (q + 1) % k, (l + 1) * k + (q + 1) % k, (l + 1) * k + q]; mid = v[0][q4].mean(0); ctr = rows[l].mean(0) * .5 + rows[l + 1].mean(0) * .5; v.append((mid + unit((mid - ctr) * V(1, 0, 1)) * rg.uniform(-.02, .035))[None]); x.append([.95]); f += [[q4[z], q4[(z + 1) % 4], m] for z in range(4)]; m += 1
    for l in (0, n - 1): v.append(rows[l].mean(0)[None]); x.append([.6]); f += [[l * k + q, l * k + (q + 1) % k, m] for q in range(k)]; m += 1
    v = np.vstack(v); f = np.array(f); ax = np.array([r_.mean(0) for r_ in rows]); mc = v[f].mean(1); C = catmull(list(ax), 60); near = C[cKDTree(C).query(mc)[1]]; nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); s_ = (nn * (mc - near)).sum(1) < 0; f[s_] = f[s_][:, ::-1]; K.put(v, f, np.concatenate(x), cliff, 'peak'); return rows
O = V(0, PY, -.08)
MAIN = [(-.48, .50), (-.36, .61), (-.31, .57), (-.24, .51), (-.20, .515), (-.09, .475), (-.05, .425), (.09, .405), (.13, .375), (.27, .345), (.31, .300), (.45, .275), (.49, .232), (.63, .208), (.67, .170), (.80, .148), (.84, .112), (.98, .086), (1.02, .056), (1.15, .008)]      # a broad foot that spreads over the plates, no needle on top
CR = [crag(O, MAIN, 15, 3, (1.08, 1.0), (.05, -.06), .05), crag(O + V(.31, -.06, -.17), [(-.42, .27), (-.26, .25), (-.20, .215), (.06, .195), (.12, .165), (.34, .135), (.40, .10), (.56, .065), (.66, .010)], 8, 5, (1, 1), (.12, -.05), .03), crag(O + V(-.33, -.08, .02), [(-.40, .26), (-.24, .245), (-.18, .21), (.05, .19), (.11, .155), (.28, .12), (.34, .09), (.50, .010)], 8, 9, (1, 1), (-.10, .0), .03), crag(O + V(-.10, -.10, .34), [(-.34, .22), (-.20, .205), (-.15, .17), (.02, .14), (.07, .10), (.16, .02)], 8, 12, (1.1, .9), (0, 0), .02)]
def shelly(x, z): r_ = np.hypot(x / .82, (z + .05) / 1.06); return .64 + .30 * (1 - max((r_ - .40) / .70, 0) ** 2.2)
sc = np.random.default_rng(21)
for i in range(46):      # scree: big broken stones close to the foot, small ones that rolled further out over the plates
    a = i * 2.39996 + sc.uniform(-.2, .2); far = sc.uniform() ** 1.6; d_ = lerp(.57, .82, far); x_, z_ = np.sin(a) * d_ * 1.0, O[2] + np.cos(a) * d_ * 1.02
    if abs(a % 6.2832 - .40) < .34: continue      # leave the water its way
    r_ = lerp(.075, .022, far) * sc.uniform(.75, 1.3); K.chunk(V(x_, shelly(x_, z_) + r_ * .35 + .012, z_), r_, cliff if far < .5 else base2, 'spine', 40 + i, (1.2, .85, 1.1), n=9)
# ================================================================ forest, house, water
ALLP = [(np.asarray(v_[0][0]), v_[0][1]) for v_ in K.parts if v_[2] == 'peak']; VV = np.vstack([v_[f_].mean(1) for v_, f_ in ALLP]); NN = np.vstack([np.cross(v_[f_[:, 1]] - v_[f_[:, 0]], v_[f_[:, 2]] - v_[f_[:, 0]]) for v_, f_ in ALLP]); AR_ = np.linalg.norm(NN, axis=1); NN = NN / (AR_[:, None] + 1e-12)
def needles(P, N, x): i = np.floor(x / 2 + 1e-4); g = noise3(P, 60., 2) - .5; c = ramp(['#0f3a34', '#1f6a4a', '#4fa858', '#b8e070'], np.clip(.42 + .35 * N[:, 1] + .7 * g + .5 * (h01(i, 3) - .5), 0, 1)); return c, .002 * g, np.full(len(P), .85), 0 * c
def fir(p, s_, bone, seed):
    rg = np.random.default_rng(seed); p = V(*p); k = 6; v, f = [], []; m = 0
    for t0, t1, r_ in ((.10, .52, .30), (.36, .78, .23), (.62, 1.0, .15)): a_ = np.arange(k) / k * 6.283 + rg.uniform(0, 1); v += [p + V(np.cos(q) * r_ * s_, t0 * s_, np.sin(q) * r_ * s_) for q in a_] + [p + V(0, t1 * s_, 0), p + V(0, (t0 + .06) * s_, 0)]; f += [t for q in range(k) for t in ([m + q, m + (q + 1) % k, m + k], [m + (q + 1) % k, m + q, m + k + 1])]; m += k + 2
    v = np.array(v); f = np.array(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); up = np.arange(len(f)) % 2 == 0; bad = (nn[:, 1] < 0) == up; f[bad] = f[bad][:, ::-1]; K.put(v, f, .6, needles, bone, hard=True)
rg = np.random.default_rng(8); ok = np.nonzero((NN[:, 1] > .45) & (VV[:, 1] < PY + .68) & (VV[:, 1] > PY - .30))[0]; ch = rg.choice(ok, min(len(ok), 420), p=AR_[ok] / AR_[ok].sum()); pts = []
FV, FF = [q[0] for q in ALLP], [q[1] for q in ALLP]; TRI = np.concatenate([v_[f_] for v_, f_ in ALLP])
for i in ch:
    w = rg.dirichlet([1, 1, 1]); p = w @ TRI[i]
    if all(np.linalg.norm(p - q) > .038 for q in pts) and np.linalg.norm((p - (O + V(.17, .1, .30))) * V(1, .3, 1)) > .07: pts.append(p)
for i, p in enumerate(pts[:130]): fir(p - V(0, .008, 0), rg.uniform(.05, .095) * (1.15 - .45 * (p[1] - PY)), 'peak', i)
k = 0
for c, n, q in TOPS:      # and on the shell's plates
    for j in range(3):
        if n[1] > .55 and rg.uniform() < .75 and k < 60 and np.linalg.norm(c * V(1, 0, 1) - V(.0, 0, 1.0)) > .25: p = c + (q[rg.integers(len(q))] - c) * rg.uniform(.1, .55) * V(1, .3, 1); fir(p - V(0, .012, 0), rg.uniform(.075, .125), 'chest' if c[2] > .35 else 'spine' if c[2] > -.45 else 'hips', 200 + k); k += 1
def meadow_(P, N, x): c, h_, r_, e = meadow(P, N, x); c = mix(c, ramp(['#4f8a2c', '#8fbe3c', '#d8e070'], np.clip(x - 2 * np.floor(x / 2 + 1e-4), 0, 1)), .75); return c, h_, r_, c * .22
# grass: matt blades along the edges of the plates and in loose clumps between
rg = np.random.default_rng(31); G = {}
for c, n, q in TOPS:
    if n[1] < .30 or np.hypot(c[0], c[2] + .08) < .50: continue
    bn_ = 'chest' if c[2] > .35 else 'spine' if c[2] > -.45 else 'hips'
    for _ in range(int(5 + 20 * np.linalg.norm(q - c, axis=1).mean() / .2)): j = rg.integers(len(q)); e = lerp(q[j], q[(j + 1) % len(q)], rg.uniform()); G.setdefault(bn_, []).append((c + (e - c) * (rg.uniform(.72, .90) if rg.uniform() < .65 else rg.uniform(.1, .7)), n))
for bn_, l in G.items(): K.grass(np.array([z[0] for z in l]), np.array([z[1] for z in l]), bn_, .062, meadow_, seed=len(bn_), n=4, spare=True)
# the waterfall: out of a cleft in the peak, over the broken root, into the lake; strands that part and join
def fall(P, N, x):
    q = P[:, 1]; w = noise3(P * V(1, .07, 1), 60., 3); g = noise3(P * V(1, .35, 1), 22., 3) - .5; k = np.clip(w * 2.2 - .62 + 1.1 * g, 0, 1); c = ramp(['#2f9fb8', '#9fe8ea', '#ffffff'], k); al = np.clip(.18 + 1.0 * k - .75 * (1 - x) ** 1.5, .0, .97); return c, .010 * w, al, c * (.10 + .34 * k)[:, None]
def sheet_(P, N, x): c, h_, al, e = fall(P, N, x); return mix(c, X('#7fd8e2'), .25), h_, np.clip(np.maximum(al, .80) * smooth(.0, .16, x), 0, .97), e      # one unbroken fall under the strands
def rockat(y, d):      # how far the peak reaches at height y in direction d
    o = V(O[0], y, O[2]) + d * 1.5; e1, e2 = TRI[:, 1] - TRI[:, 0], TRI[:, 2] - TRI[:, 0]; p_ = np.cross(-d, e2); dt = (e1 * p_).sum(1); dt = np.where(np.abs(dt) < 1e-12, 1e-12, dt); t_ = o - TRI[:, 0]; u_ = (t_ * p_).sum(1) / dt; q_ = np.cross(t_, e1); v_ = -(q_ @ d) / dt; k_ = (e2 * q_).sum(1) / dt; ok_ = (u_ >= 0) & (v_ >= 0) & (u_ + v_ <= 1) & (k_ > 0); return 1.5 - k_[ok_].min() if ok_.any() else 0.
FD = unit(V(.42, 0, 1)); FS = V(FD[2], 0, -FD[0]); YS = np.linspace(PY + .60, .925, 60); RR = np.maximum.accumulate([max(rockat(y, unit(FD + FS * k_)) for k_ in (-.12, 0, .12)) for y in YS]) + .020; RR = np.convolve(np.pad(RR, 2, 'edge'), np.ones(5) / 5, 'valid') + .004; RR = np.maximum(RR, 0)
def puff(c, r_, bone, seed): v_, f_ = ek.blob(np.random.default_rng(seed), 1); K.put(v_ / np.linalg.norm(v_, axis=1).mean() * r_ * V(1.1, .8, 1.1) + V(*c), f_, .5, foam, bone, hard=False)
def foam(P, N, x): g = noise3(P, 50., 2) - .5; c = ramp(['#8fd8e0', '#e8ffff', '#ffffff'], np.clip(.55 + .4 * N[:, 1] + g, 0, 1)); return c, .004 * g, np.full(len(P), .7), c * .10
gf = np.random.default_rng(6); FY = V(O[0], .925, O[2]) + FD * RR[-1]
for i in range(26): a = i * 2.4; q_ = .125 * np.sqrt((i + .5) / 26); puff(FY + FS * np.cos(a) * q_ * 1.25 + FD * np.sin(a) * q_ + V(0, .040 + .035 * (1 - q_ / .13), 0), gf.uniform(.012, .028), 'spine', 300 + i)      # foam where it lands
pa = np.linspace(0, 6.2832, 41)[:-1]; pr = 1 + .10 * np.sin(pa * 3 + 1) + .06 * np.sin(pa * 5); PC = FY + FD * .045 + V(0, .050, 0); pv = np.vstack([[PC]] + [PC + (FS[None] * (np.cos(pa) * .225 * pr)[:, None] + FD[None] * (np.sin(pa) * .150 * pr)[:, None]) * k_ for k_ in (.33, .66, 1.)]); pf = np.array([[0, 1 + (j + 1) % 40, 1 + j] for j in range(40)] + [t_ for m_ in (0, 1) for j in range(40) for t_ in ([1 + m_ * 40 + j, 1 + m_ * 40 + (j + 1) % 40, 41 + m_ * 40 + j], [1 + m_ * 40 + (j + 1) % 40, 41 + m_ * 40 + (j + 1) % 40, 41 + m_ * 40 + j])]); pn = np.cross(pv[pf[:, 1]] - pv[pf[:, 0]], pv[pf[:, 2]] - pv[pf[:, 0]]); pf = np.where((pn[:, 1] > 0)[:, None], pf, pf[:, ::-1])
def pool(P, N, x): d_ = np.linalg.norm((P - FY) * V(1, 0, 1), axis=1); rg_ = np.sin(d_ * 210 + 5 * noise3(P, 12., 2)); g = noise3(P, 40., 2) - .5; k_ = np.clip(smooth(.12, .05, d_ + .05 * g) + .30 * smooth(.6, .95, rg_) * smooth(.22, .08, d_), 0, 1); c = mix(ramp(['#0f5a6c', '#1f98a4', '#58d8d0'], np.clip(.5 + 1.2 * g, 0, 1)), X('#f0fffc'), k_ * .85); return c, .003 * rg_, np.full(len(P), .15), c * .12
K.put(pv, pf, .5, pool, 'spine', hard=False)
for j in range(17):      # the pool it has worn into the shell, with a rim of stones
    a = j / 17 * 6.2832 + gf.uniform(-.08, .08); k_ = 1 + .10 * np.sin(a * 3 + 1) + .06 * np.sin(a * 5); K.chunk(PC + FS * np.cos(a) * .235 * k_ + FD * np.sin(a) * .160 * k_ - V(0, .004, 0), gf.uniform(.026, .046), base2, 'spine', 700 + j, (1.1, .75, 1.), 10)
for i in range(1, 59):      # and spray where it strikes a ledge
    if RR[i] - RR[i - 1] > .012: [puff(V(O[0], YS[i], O[2]) + FD * (RR[i] + .008) + FS * z, gf.uniform(.005, .008), 'peak', 400 + i * 5 + k_) for k_, z in enumerate(gf.uniform(-.055, .055, 3))]
for i, (dx, w0, w1, dz) in enumerate(((0, .046, .130, 0), (.040, .020, .036, .014), (-.042, .018, .034, .010), (.072, .008, .020, .022), (-.076, .010, .018, .018), (.018, .014, .024, .030))):
    P_ = np.array([V(O[0], y, O[2]) + FD * (R0 + dz) + FS * (dx * (.5 + .7 * a) + .012 * np.sin(a * 11 + i)) for y, R0, a in zip(YS, RR, np.linspace(0, 1, 60))]); t = np.linspace(0, 1, 60); W = lerp(w0, w1, t ** 1.3) * ((.75 + .25 * np.sin(t * 9 + i * 2)) if i else (.95 + .05 * np.sin(t * 7))); X_ = FS; u = np.linspace(-1, 1, 7); v = np.array([p + X_ * w_ * q + FD * w_ * .30 * (1 - q * q) for p, w_ in zip(P_, W) for q in u]); f = np.array([t_ for r_ in range(59) for c_ in range(6) for t_ in ([r_ * 7 + c_, r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_], [r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_ + 1, (r_ + 1) * 7 + c_])]); nn = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if nn[2] > 0 else f[:, ::-1]; K.glass(v, f, np.tile(1 - np.abs(u), 60), fall if i else sheet_, 'peak', hard=False)
# ================================================================ painting: old dry skin
eo = V(*EO)
beak = lambda q: smooth(.196, .206, q[:, 2] - 1.6 * np.maximum(q[:, 1] - .015, 0) - .10 * np.abs(q[:, 0]))
skin0 = K._skin
def skin_(P, N):      # beak and brow are bare stone: no scales in their relief
    c, hm, ro, em = skin0(P, N); q = K.hp(P); m = beak(q); c = mix(c, hide(np.c_[np.abs(P[:, 0]), P[:, 1:]], N, q, P)[1], m); return c, hm * (1 - m) + .0016 * (noise3(P * V(1, 4, 1), 14., 2) - .5) * m, ro * (1 - .25 * m), em
K._skin = skin_
def hide(A, N, q, P):
    w = noise3(A, 4., 3) - .5; g = noise3(A, 50., 2) - .5; v = np.clip(.42 + .28 * N[:, 1] + .7 * w + .5 * g, 0, 1); c = ramp(['#3a3448', '#6c6470', '#a4968a', '#d6c4a4'], v); m = smooth(.62, .85, N[:, 1] + .8 * w) * smooth(1.5, 1.2, A[:, 2]); c = mix(c, ramp(['#2f5a34', '#7ba048'], np.clip(.5 + 1.5 * g, 0, 1)), m * .7); bk = beak(q); st = noise3(q * V(26, 5, 9), 1., 3) - .5; horn = ramp(['#4a3a3e', '#8a7460', '#d0b890', '#f0e2c0'], np.clip(.55 + 1.0 * st - .5 * smooth(.40, .48, q[:, 2]) + .2 * N[:, 1], 0, 1)); d = np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - eo, axis=1) + .010 * (noise3(q, 12., 2) - .5); wr = smooth(.35, .95, np.sin(d * 6.283 / .013)) * smooth(.115, .085, d) * smooth(.036, .046, d); by = q[:, 1] + .30 * np.abs(q[:, 0]) - .22 * q[:, 2] + .085 * (noise3(q + 3.7, 5., 2) - .5) + .030 * (noise3(q + 1.2, 16., 2) - .5); by = by + .012 * np.sin(by * 55 + 1.) + .008 * np.sin(by * 121); bi = np.floor(by / .046); LB = np.array([X(z) for z in ('#f4d8b4', '#b06474')]); ly = LB[bi.astype(int) % 2]; ly = mix(ly, LB[(bi.astype(int) + 1) % 2], .5 * smooth(.88, 1., by / .046 - bi)); ly = mix(ly, LB[(bi.astype(int) - 1) % 2], .5 * smooth(.12, 0., by / .046 - bi)); bf = by / .046 - bi; ly = ly * (.92 + .10 * np.sin(bf * 12 + 6 * st) + .5 * (st * .5))[:, None]; ly = mix(ly, X('#f4d8b4') * .95, smooth(.004, -.014, q[:, 1] + .02 * (noise3(q + 1.2, 16., 2) - .5)) * smooth(.30, .20, np.abs(q[:, 0]))); ly = np.where((q[:, 1] < -.092)[:, None], X('#b8a08c') * (.9 + .3 * st)[:, None], ly); horn = horn * .16 + ly * .84; ck = smooth(.085, .10, np.abs(q[:, 0])) * smooth(.045, .025, q[:, 1]) * smooth(-.20, -.16, q[:, 2]) * smooth(.21, .19, q[:, 2]) * (N[:, 0] > .15); c = mix(c, ramp(['#1c4028', '#3a7a3c', '#8ab850'], np.clip(.4 + 1.6 * g, 0, 1)), ck); horn = horn * (1 - .75 * smooth(.0075, .003, np.abs(q[:, 1] + .092)))[:, None]; hr = mix(c, horn, bk); hr = mix(hr, X('#2c2024'), (lambda u, v_: smooth(1.15, .75, np.hypot((u * .616 + v_ * .788) / .0045, (-u * .788 + v_ * .616) / .0130)) * (q[:, 2] > .15))(np.abs(q[:, 0]) - (NQ - hc)[0] / H, q[:, 1] - (NQ - hc)[1] / H) * .95); return np.ones(len(A)), hr * (1 - .38 * wr)[:, None], 0      # wrinkles round the eye
K.pal('claw', ['#4a4050', '#b8a894', '#efe2cc'], rough=.7)
K.coat('#8a8490', '#7a7480', '#5a5468', tex='scales', size=.050, relief=.8, tone=.08, gap=.45, mouthc='#4a3834', rough=.9, marks=[hide, K.m_head('#7a7280', eo, (.062, .054, .08), .5)])
for a in np.linspace(-.95, .95, 4):
    for bn, P in (('fcR', FL), ('bcR', BL)): d = V(np.sin(a), -.25, np.cos(a)); K.shard(P[2] + V(np.sin(a) * .235, -.055, .02 + np.cos(a) * .235), d, .075, .040, hill, bn, True, sides=5, seed=int(a * 9 + 20), flat=.7)
# the face carries the land too: a small rose range on the back of the skull, moss between its feet, a beard of moss under the chin
rl = np.random.default_rng(8); led = lambda w, zf, zb, sd: np.array([(np.sin(a) * w * (1 + .07 * np.sin(a * 5 + sd) + rl.uniform(-.09, .09)) * (abs(np.sin(a)) ** -.18 if abs(np.sin(a)) > .3 else 1.12), (zf if np.cos(a) > 0 else -zb) * abs(np.cos(a)) ** .80 * (1 + .06 * np.sin(a * 4 + sd * 2)) * [1.04, .80, 1.10, .92, .74, 1.06, .86][(k_ * 3 + sd * 2) % 7] - (.055 if abs(np.sin(a)) < .25 and np.cos(a) > 0 else 0)) for k_, a in enumerate(np.linspace(0, 6.2832, 23)[:-1] + .10 * np.sin(np.arange(22) * 2.3 + sd))]) * H
def layer(cols, sd): return stone(cols, 5., .8, .44, .35, rim='#f6dcc4', rough=.95, strata=((.06, 1, .10), .034, cols, .5, 1.2), seed=sd)
RED, CREAM, VIO = layer(['#8a3a50', '#b85268', '#d07a78'], 21), layer(['#d8a088', '#f0c8a4', '#f8e0c4'], 22), layer(['#5a3270', '#7a4a86', '#a0648e'], 23)
FR = rot(5, 0, 0)
for w, zf, zb_, y0, y1, pt, sd in ((.206, .128, .27, .092, .122, VIO, 1), (.212, .160, .29, .112, .150, CREAM, 2), (.204, .134, .27, .143, .172, RED, 3), (.156, .085, .23, .166, .184, CREAM, 4)): K.poly_slab(led(w, zf, zb_, sd), y0 * H, (y1 + .006) * H, pt, 'head', frame=FR, o=hc, bevel=.09, jag=.042, seed=sd)      # the brow: a ledge of the same bent layers, hanging over the eyes
gx = np.random.default_rng(3); GP = np.array([hc + FR @ (V(np.sin(a) * .205 * k_, 0, np.cos(a) * (.115 if np.cos(a) > 0 else .25) * k_) * H + V(0, (.170 if k_ > .72 else .184) * H - .002, 0)) for a, k_ in zip(gx.uniform(0, 6.28, 90), np.sqrt(gx.uniform(.02, .92, 90)))]); K.grass(GP, np.tile(V(0, 1, 0), (90, 1)), 'head', .040, meadow_, seed=4, n=4, spare=True)
K.fir(hc + FR @ (V(.075, .182, -.06) * H), .115, 'head', 77, ea.needles)      # and one tiny tree
P, N, r = K.seeds(tuple(hc + V(.05, -.12, -.12) * HS), tuple(hc + V(.20, .015, .125) * HS), .058 * HS, lambda P, N: (N[:, 0] > .35) & (np.linalg.norm(P - h(*EO), axis=1) > .125 * H) & (P[:, 1] < hc[1] + .010 * HS) & (P[:, 1] > hc[1] - .10 * HS), seed=5); print('cheek plates', len(P)); K.mosaic(P, N, r, layer(['#7a6a70', '#b8a496', '#e4d0b8'], 25), 'head', thick=.013, gap=.008, bevel=.30, tilt=.08, sink=.012, seed=3, most=.62)      # cheeks: large worn plates, moss in the joints
for sg in (1, -1):      # four small tufts at the edge of the jaw
    for j, z in enumerate((.035, .150)): q_ = np.array([K.hit(h(0, -.13, z + dz), unit(V(sg * 1., -.55 + da, 0)), .4) for dz, da in ((-.018, 0), (0, .1), (.018, 0), (0, -.15))]); K.grass(q_[:, 0], q_[:, 1], 'jaw', .050, meadow_, seed=14 + sg + j, n=4, lean=(0, -.9, -.4), spare=True)
# ================================================================ pose: one long step, the head low and forward, turned a little to look at you
D = np.radians
K.pose = {'neck': [D(4), D(12), 0], 'head': [D(-4), D(16), D(-4)], 'faR': [D(-15), 0, 0], 'fbR': [D(9), 0, 0], 'fcR': [D(6), 0, 0], 'faL': [D(12), 0, 0], 'fbL': [D(-6), 0, 0], 'fcL': [D(-6), 0, 0], 'baR': [D(10), 0, 0], 'bbR': [D(-5), 0, 0], 'bcR': [D(-5), 0, 0], 'baL': [D(-10), 0, 0], 'bbL': [D(5), 0, 0], 'bcL': [D(5), 0, 0], 'tail1': [0, D(-14), 0]}
from wonder import wonder
wonder(K, trace='leaves', power='peak', reach=.55)
from solid import solid; solid(K)
print('TRI', TC.most_common(16)); K.save(res=.0075, tris=40000, head_tex=3.4)
