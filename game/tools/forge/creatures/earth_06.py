"""EARTH 6. MONTESTUDO, the Mountain That Took a Walk. The hill on its back is only the landing place: the peak itself has not touched ground for a hundred years, it follows a hand's breadth above, because the old one asked it to.
ONE IDEA: a whole tall mountain floating just above a low, wide, ancient walker.
Impossible body: shell and hill are one, a green bowl with a lake in it; over it the peak, with forest at its foot, snow at its head and a waterfall that runs down over its broken root into the lake. One window is lit: Oda is at home.
Power: the weight that is not resting yet (Step of Ages, The Mountain Sits Down); mint light in the gap between bowl and peak shows how much it still carries.
Outline: a wide flat stone below, a tall narrow blade of rock above, a line of light between. Ring: the shore of the lake. Motif: the layer, bent like an old wave.
35 rose and violet rock / 30 moss and forest / 20 warm grey skin / 10 snow / 5 lamp gold. SIZE: eyes like seeds, trees like grass, one house one can hardly find. Differs from all others: lowest and slowest, two bodies one above the other."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#8fffd0'; H = .56
K = Rock('earth_06'); K.shade = (.50, .50, .62); b = K.b; B = b.bone
eyes_with(iris=(.0, -.04, .70), pupil=(.50, .60), edge=.08)
# ================================================================ body: a wide low vault on four towers of legs, the neck stretched out like a pointing hand
S_ = .62; K.S, K.L, K.H = S_, .78, H; K.hc = V(0, .62, 1.68); hc = K.hc; h = K.h; N_ = [V(0, .56, .84), V(0, .52, 1.10), V(0, .56, 1.36)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, S_, -.55]); B('spine', 'hips', [0, S_, -.05]); B('chest', 'spine', [0, S_, .42]); B('neck', 'chest', N_[0]); B('head', 'neck', h(0, -.05, -.22)); B('jaw', 'head', h(0, -.10, .02)); T = K.tail = [V(0, .50, -1.00), V(0, .42, -1.16), V(0, .32, -1.30), V(0, .24, -1.42), V(0, .19, -1.52), V(0, .17, -1.60)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
b.ell('spine', [0, .60, -.05], [.70, .24, .92], .10); b.ell('chest', [0, .56, .52], [.52, .21, .40], .12); b.ell('hips', [0, .56, -.62], [.52, .21, .40], .12); b.chain(['neck', 'neck', 'neck', 'head'], [V(0, .56, .66)] + N_ + [h(0, 0, -.12)], [.25, .200, .170, .150, .140], .10); b.chain([f'tail{i}' for i in range(5)], T, [.14, .11, .085, .06, .04, .012], .08)
FL = [V(.42, .56, .56), V(.60, .34, .68), V(.60, .10, .72)]; BL = [V(.42, .54, -.60), V(.60, .34, -.68), V(.60, .10, -.66)]
for n, P, par in (('f', FL, 'chest'), ('b', BL, 'hips')):
    K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2]); b.cap(n + 'aR', P[0], P[1], .24, .205, .09); b.cap(n + 'bR', P[1], P[2], .200, .185, .06); b.cap(n + 'cR', P[2] + V(0, .02, 0), P[2] + V(0, -.02, .02), .200, .215, .05)
    for a in np.linspace(-.95, .95, 4): b.ell(n + 'cR', P[2] + V(np.sin(a) * .205, -.045, .02 + np.cos(a) * .205), [.055, .058, .050], .02, rot(0, np.degrees(a)))
K.reptile(ml=.74, mw=1.12, flat=1.0, brow=1.3, hook=.035, snout=1.0); K._e('head', (0, .05, -.05), (.21, .17, .24), .08); K._e('head', (0, .015, .22), (.115, .085, .13), .06); K.nos = []
K.freeze(); ED = unit(V(.86, .12, .50)); p, n = K.hit(h(0, .055, .150), ED, .5); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.062, .046, .022) * H, .022 * H, R_); b.ell('head', h(*(EO - ED * .030)), V(.060, .044, .036) * H, .010 * H); b.ell('head', h(*(EO + V(0, .056, -.005))), V(.050, .022, .085) * H, .03 * H, rot(6, 20, -12))
EYES['wise'] = [(-1.04, -.18), (-.60, .12), (.0, .24), (.60, .20), (1.06, .04), (.76, -.34), (.28, -.54), (-.26, -.56), (-.76, -.40)]
K.look('wise', at=tuple(EO - ED * .002), look=tuple(ED), size=.064, top='#5a2a14', low='#ffc860', tilt=-3, lid=.016, glow=.5, lash='#1a1420', pupil='#0a0810')
K.freeze()
# ================================================================ stones
LAY = ['#c8606e', '#8a3a56', '#e89a80', '#5a3270', '#b85270', '#74609a', '#f0bc98', '#a04862']
def cliff(P, N, x):      # the peak: bent layers of rose and violet, moss on every shelf, snow above
    c, hm, r, e = base_(P, N, x); y = P[:, 1] - PY; w = noise3(P, 3., 3) - .5; g = noise3(P, 26., 2) - .5; m = smooth(.42, .66, N[:, 1] + .5 * w + .2 * g) * smooth(1.02, .55, y + .3 * w); g2 = noise3(P, 90., 2) - .5; c = mix(c, ramp(['#143f30', '#2f7038', '#6fa040', '#c0cc5a'], np.clip(.45 + 1.1 * g + .8 * g2 + .6 * w, 0, 1)), m); c = c * (1 - .45 * smooth(.45, .30, x) * smooth(.12, .3, x))[:, None]; s_ = smooth(.84, 1.02, y + .45 * w + .16 * g + .22 * (N[:, 1] - .3)); c = mix(c, mix(X('#c8d8f4'), X('#ffffff'), np.clip(.6 + N[:, 1] * .6, 0, 1)), s_); u = smooth(.1, .9, -N[:, 1]) * smooth(.25, -.10, y); return mix(c, c * .6 + X('#4fb89a') * .4, u * .6), hm * 1.5 + .004 * m, r, e + X('#4fd8a8') * (u * .16)[:, None]
base_ = stone(['#33204a', '#7a3e5e', '#c4746e', '#f0bc9c'], 3.4, 1.0, .46, .55, rim='#ffe8d8', strata=((.10, 1, .16), .060, LAY, .60, 1.5), seed=6)
base2 = stone(['#4a4458', '#7a7480', '#b0a49a', '#dccdb4'], 5., .7, .5, .5, seed=3)
hill = stone(['#3a3a4a', '#77756f', '#b0a89a', '#ddd2be'], 4., .9, .46, .6, rim='#d8ccb4', rough=.96, strata=((0, 1, 0), .05, ['#8a6a86', '#b89a92', '#6a6a7a', '#c8b4a2'], .4), moss=(['#173f2c', '#35702f', '#7ba03c', '#c4c65a'], .66), seed=2)
# ================================================================ the shell: a hill of cut plates round a lake
def vault(u, v): u, v = np.asarray(u, float), np.asarray(v, float); r = lerp(.40, 1.06, u); y = .66 + .30 * (1 - ((r - .40) / .70) ** 2.2) - .02; return np.stack([np.sin(v) * .82 * r, y + .03 * np.sin(v * 5) * u, np.cos(v) * 1.06 * r - .05], -1)
KC = V(0, .35, -.05); P, N, r, _ = K.onsurf(vault, lambda u, v: .235 - .05 * (1 - u) + .04 * np.sin(v * 3), seed=6, out=KC, box=((0, 1), (-np.pi, np.pi))); print('plates', len(P)); TOPS = K.mosaic(P, N, r, hill, lambda p: 'chest' if p[2] > .35 else 'spine' if p[2] > -.45 else 'hips', thick=lambda P, N: .075 + .05 * smooth(.8, 1.0, P[:, 1]), gap=.018, bevel=.20, tilt=.14, sink=.05, mirror=False, proj=False, half=False, most=1.05, seed=4)
def lake(P, N, x): d = np.linalg.norm((P - V(0, 0, -.05)) / V(.36, 1, .46), axis=1); w = noise3(P, 9., 3) - .5; f_ = smooth(.30, .10, np.linalg.norm(P - FALL * V(1, 0, 1) - V(0, P[:, 1].mean(), 0), axis=1) + .2 * w); c = ramp(['#0f6a8a', '#2fc8c0', '#b8fff0'], np.clip(.25 + .5 * d + .5 * w, 0, 1)); c = mix(c, X('#ffffff'), f_); return c, .004 * w, np.full(len(P), .2), c * (.30 + .3 * f_)[:, None]
FALL = V(.17, 0, .30); a = np.arange(36) / 36 * 6.283; rr = np.linspace(0, 1, 7); v = np.array([[np.sin(q) * .37 * k, .93, np.cos(q) * .47 * k - .05] for k in rr for q in a]); f = np.array([t for i in range(6) for j in range(36) for t in ([i * 36 + j, (i + 1) * 36 + j, i * 36 + (j + 1) % 36], [i * 36 + (j + 1) % 36, (i + 1) * 36 + j, (i + 1) * 36 + (j + 1) % 36])]); K.put(v, f, .5, lake, 'spine', hard=False)
# ================================================================ the peak
PY = 1.26; B('orb0', 'spine', [0, PY + .5, -.05])
def crag(o, prof, k, seed, sq=(1, 1), lean=(0, 0), tw=.0):
    """A tower of rock with flat sides: prof = [(height, radius)], k corners that wander from level to level."""
    rg = np.random.default_rng(seed); j = rg.uniform(.80, 1.20, k); an = (np.arange(k) + rg.uniform(-.25, .25, k)) / k * 6.283; rows = []
    for i, (y, r_) in enumerate(prof): j = np.clip(j + rg.uniform(-.12, .12, k), .72, 1.28); rows.append(np.c_[np.cos(an + tw * i) * r_ * j * sq[0] + lean[0] * y, np.full(k, y) + rg.uniform(-.5, .5, k) * (.05 if 0 < i < len(prof) - 1 else .01), np.sin(an + tw * i) * r_ * j * sq[1] + lean[1] * y] + V(*o))
    n = len(rows); v = [np.vstack(rows)]; f = []; m = n * k; x = [np.full(m, .08)]
    for l in range(n - 1):
        for q in range(k): q4 = [l * k + q, l * k + (q + 1) % k, (l + 1) * k + (q + 1) % k, (l + 1) * k + q]; mid = v[0][q4].mean(0); ctr = rows[l].mean(0) * .5 + rows[l + 1].mean(0) * .5; v.append((mid + unit((mid - ctr) * V(1, 0, 1)) * rg.uniform(-.02, .035))[None]); x.append([.95]); f += [[q4[z], q4[(z + 1) % 4], m] for z in range(4)]; m += 1
    for l in (0, n - 1): v.append(rows[l].mean(0)[None]); x.append([.6]); f += [[l * k + q, l * k + (q + 1) % k, m] for q in range(k)]; m += 1
    v = np.vstack(v); f = np.array(f); ax = np.array([r_.mean(0) for r_ in rows]); mc = v[f].mean(1); C = catmull(list(ax), 60); near = C[cKDTree(C).query(mc)[1]]; nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); s_ = (nn * (mc - near)).sum(1) < 0; f[s_] = f[s_][:, ::-1]; K.put(v, f, np.concatenate(x), cliff, 'orb0'); return rows
O = V(0, PY, -.08)
MAIN = [(-.30, .04), (-.24, .13), (-.18, .24), (-.12, .36), (-.05, .47), (.02, .56), (.08, .54), (.12, .47), (.20, .455), (.24, .40), (.36, .375), (.40, .325), (.52, .305), (.56, .255), (.70, .235), (.74, .190), (.90, .172), (.95, .135), (1.12, .112), (1.17, .080), (1.34, .058), (1.40, .036), (1.56, .008)]
CR = [crag(O, MAIN, 15, 3, (1.08, 1.0), (.05, -.06), .05), crag(O + V(.31, .04, -.17), [(-.14, .06), (-.03, .22), (.06, .22), (.12, .17), (.36, .145), (.42, .11), (.66, .075), (.80, .010)], 8, 5, (1, 1), (.12, -.05), .03), crag(O + V(-.33, .02, .02), [(-.16, .05), (-.03, .21), (.07, .21), (.12, .16), (.30, .13), (.36, .10), (.54, .06), (.66, .008)], 8, 9, (1, 1), (-.10, .0), .03), crag(O + V(.02, .02, .33), [(-.12, .05), (-.02, .20), (.06, .20), (.10, .15), (.20, .12), (.24, .02)], 8, 12, (1.1, .9), (0, 0), .02)]
for i, (c, r_) in enumerate((((.34, -.20, .16), .050), ((-.30, -.22, .24), .038), ((-.42, -.16, -.18), .055), ((.12, -.30, -.30), .045), ((.02, -.32, .22), .030))): K.chunk(O + V(*c), r_, cliff, 'orb0', 40 + i, n=10)
# ================================================================ forest, house, water
ALLP = [(np.asarray(v_[0][0]), v_[0][1]) for v_ in K.parts if v_[2] == 'orb0']; VV = np.vstack([v_[f_].mean(1) for v_, f_ in ALLP]); NN = np.vstack([np.cross(v_[f_[:, 1]] - v_[f_[:, 0]], v_[f_[:, 2]] - v_[f_[:, 0]]) for v_, f_ in ALLP]); AR_ = np.linalg.norm(NN, axis=1); NN = NN / (AR_[:, None] + 1e-12)
def needles(P, N, x): i = np.floor(x / 2 + 1e-4); g = noise3(P, 60., 2) - .5; c = ramp(['#0f3a34', '#1f6a4a', '#4fa858', '#b8e070'], np.clip(.42 + .35 * N[:, 1] + .7 * g + .5 * (h01(i, 3) - .5), 0, 1)); return c, .002 * g, np.full(len(P), .85), 0 * c
def fir(p, s_, bone, seed):
    rg = np.random.default_rng(seed); p = V(*p); k = 6; v, f = [], []; m = 0
    for t0, t1, r_ in ((.10, .52, .30), (.36, .78, .23), (.62, 1.0, .15)): a_ = np.arange(k) / k * 6.283 + rg.uniform(0, 1); v += [p + V(np.cos(q) * r_ * s_, t0 * s_, np.sin(q) * r_ * s_) for q in a_] + [p + V(0, t1 * s_, 0), p + V(0, (t0 + .06) * s_, 0)]; f += [t for q in range(k) for t in ([m + q, m + (q + 1) % k, m + k], [m + (q + 1) % k, m + q, m + k + 1])]; m += k + 2
    v = np.array(v); f = np.array(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); up = np.arange(len(f)) % 2 == 0; bad = (nn[:, 1] < 0) == up; f[bad] = f[bad][:, ::-1]; K.put(v, f, .6, needles, bone, hard=True)
rg = np.random.default_rng(8); ok = np.nonzero((NN[:, 1] > .45) & (VV[:, 1] < PY + .86) & (VV[:, 1] > PY + .0))[0]; ch = rg.choice(ok, min(len(ok), 420), p=AR_[ok] / AR_[ok].sum()); pts = []
FV, FF = [q[0] for q in ALLP], [q[1] for q in ALLP]; TRI = np.concatenate([v_[f_] for v_, f_ in ALLP])
for i in ch:
    w = rg.dirichlet([1, 1, 1]); p = w @ TRI[i]
    if all(np.linalg.norm(p - q) > .038 for q in pts) and np.linalg.norm((p - (O + V(.17, .1, .30))) * V(1, .3, 1)) > .07: pts.append(p)
for i, p in enumerate(pts[:130]): fir(p - V(0, .008, 0), rg.uniform(.05, .095) * (1.15 - .45 * (p[1] - PY)), 'orb0', i)
k = 0
for c, n, q in TOPS:      # and on the shell's plates
    for j in range(3):
        if n[1] > .55 and rg.uniform() < .75 and k < 60 and np.linalg.norm(c * V(1, 0, 1) - V(.0, 0, 1.0)) > .25: p = c + (q[rg.integers(len(q))] - c) * rg.uniform(.1, .55) * V(1, .3, 1); fir(p - V(0, .012, 0), rg.uniform(.075, .125), 'chest' if c[2] > .35 else 'spine' if c[2] > -.45 else 'hips', 200 + k); k += 1
# grass: matt blades along the edges of the plates and in loose clumps between
rg = np.random.default_rng(31); G = {}
for c, n, q in TOPS:
    if n[1] < .30: continue
    bn_ = 'chest' if c[2] > .35 else 'spine' if c[2] > -.45 else 'hips'
    for _ in range(int(7 + 26 * np.linalg.norm(q - c, axis=1).mean() / .2)): j = rg.integers(len(q)); e = lerp(q[j], q[(j + 1) % len(q)], rg.uniform()); G.setdefault(bn_, []).append((c + (e - c) * (rg.uniform(.72, .90) if rg.uniform() < .65 else rg.uniform(.1, .7)), n))
for bn_, l in G.items(): K.grass(np.array([z[0] for z in l]), np.array([z[1] for z in l]), bn_, .055, meadow, seed=len(bn_), n=4)
# the house, on the shore of the lake at the front, where one can see the sea coming
HP = min(TOPS, key=lambda t: np.linalg.norm(t[0] - V(.40, .93, .46)))[0] + V(0, .0, 0)
wallp = lambda P, N, x: (np.tile(X('#fff0dc'), (len(P), 1)) * (1 + .2 * (noise3(P, 50., 2) - .5))[:, None], 0 * P[:, 0], np.full(len(P), .9), np.tile(X('#fff0dc') * .05, (len(P), 1))); roofp = lambda P, N, x: (np.tile(X('#c8405a'), (len(P), 1)) * (1 + .5 * (noise3(P, 70., 2) - .5))[:, None], 0 * P[:, 0], np.full(len(P), .9), np.zeros((len(P), 3))); lamp = lambda P, N, x: (np.tile(X('#ffd060'), (len(P), 1)), 0 * P[:, 0], np.full(len(P), .6), np.tile(X('#ffc040') * 2.2, (len(P), 1)))
FR = rot(0, 42); sq = lambda x, z: [(-x, -z), (x, -z), (x, z), (-x, z)]; K.poly_slab(sq(.050, .038), -.03, .058, wallp, 'chest', frame=FR, o=HP, bevel=.02)
rv = np.array([(-.062, .052, -.050), (.062, .052, -.050), (.062, .052, .050), (-.062, .052, .050), (-.056, .108, 0), (.056, .108, 0)]) @ FR.T + HP; rf = np.array([[0, 1, 5], [0, 5, 4], [2, 3, 4], [2, 4, 5], [0, 4, 3], [1, 2, 5], [0, 3, 2], [0, 2, 1]]); K.put(rv, ek.outer(rv, rf, HP + V(0, .07, 0)), .5, roofp, 'chest'); K.poly_slab(sq(.008, .008), .07, .128, wallp, 'chest', frame=FR, o=HP + FR @ V(.030, 0, -.018), bevel=.05)
for x_, z_, w_ in ((-.022, .0395, .011), (.020, .0395, .011)): K.poly_slab(sq(w_, .002), .018, .042, lamp, 'chest', frame=FR, o=HP + FR @ V(x_, 0, z_), bevel=.05)
K.poly_slab(sq(.002, .011), .018, .042, lamp, 'chest', frame=FR, o=HP + FR @ V(.0515, 0, 0), bevel=.05)
# the waterfall: out of a cleft in the peak, over the broken root, into the lake; strands that part and join
def fall(P, N, x):
    q = P[:, 1]; w = noise3(P * V(1, .10, 1), 46., 3); g = noise3(P * V(1, .25, 1), 18., 2) - .5; k = np.clip(w * 1.5 - .25 + .5 * g, 0, 1); c = ramp(['#5fd8e8', '#d0fffa', '#ffffff'], k); al = np.clip(.62 + .6 * k - .55 * (1 - x) ** 2, .05, .96) * smooth(.92, .98, q); return c, .004 * w, al, c * (.42 + .4 * k)[:, None]
for i, (dx, w0, w1, dz) in enumerate(((0, .048, .085, 0), (.045, .025, .050, .022), (-.045, .022, .045, .015))):
    P_ = catmull([O + V(.16 + dx * .3, .80, .20), O + V(.18 + dx * .5, .56, .32), O + V(.20 + dx * .7, .36, .41 + dz), O + V(.22 + dx, .10, .55 + dz), O + V(.22 + dx * 1.1, -.12, .57 + dz), V(.20 + dx * 1.2, .925, .47 + dz)], 26); t = np.linspace(0, 1, 26); W = lerp(w0, w1, t) * (.75 + .25 * np.sin(t * 9 + i * 2)); X_ = V(1, 0, -.15); u = np.linspace(-1, 1, 7); v = np.array([p + X_ * w_ * q + V(0, 0, 1) * w_ * .45 * (1 - q * q) for p, w_ in zip(P_, W) for q in u]); f = np.array([t_ for r_ in range(25) for c_ in range(6) for t_ in ([r_ * 7 + c_, r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_], [r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_ + 1, (r_ + 1) * 7 + c_])]); nn = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if nn[2] > 0 else f[:, ::-1]; K.glass(v, f, np.tile(1 - np.abs(u), 26), fall, 'orb0', hard=False)
# ================================================================ painting: old dry skin
eo = V(*EO)
def hide(A, N, q, P):
    cr, i, ed = cracks(A * V(1, 1.25, 1), .085, 5, .45, .05); c2, i2, e2 = cracks(A, .034, 8, .45, .06); hd = np.linalg.norm((A - hc) / H, axis=1) < .62; l = np.where(hd, c2, cr); i = np.where(hd, i2, i); w = noise3(A, 4., 3) - .5; v = np.clip(.46 + .30 * N[:, 1] + .5 * w + .35 * (i - .5), 0, 1); c = ramp(['#4a4458', '#7a7480', '#b0a49a', '#dccdb4'], v); c = mix(c, X('#2f2a40'), l * .75); m = smooth(.62, .85, N[:, 1] + .8 * w) * smooth(1.5, 1.2, A[:, 2]); return np.ones(len(A)), mix(c, X('#5f9a4a'), m * .7), 0
K.pal('claw', ['#4a4050', '#b8a894', '#efe2cc'], rough=.7)
K.coat('#8a8490', '#7a7480', '#5a5468', tex='rock', size=.05, relief=.7, tone=.2, gap=.4, mouthc='#4a2a3a', rough=.9, marks=[hide, K.m_line('#2a2438', [eo + V(-.02, -.045, .01), eo + V(.012, -.058, -.05), eo + V(.02, -.03, -.10)], .010, head=True), K.m_line('#3a3048', [eo + V(-.02, .045, .01), eo + V(.015, .055, -.05), eo + V(.03, .02, -.11)], .010, head=True), K.m_head('#e8d8bc', (0, -.02, .42), (.10, .055, .12), .6)])
for a in np.linspace(-.95, .95, 4):
    for bn, P in (('fcR', FL), ('bcR', BL)): d = V(np.sin(a), -.25, np.cos(a)); K.shard(P[2] + V(np.sin(a) * .235, -.055, .02 + np.cos(a) * .235), d, .075, .040, hill, bn, True, sides=5, seed=int(a * 9 + 20), flat=.7)
for i in range(5): K.chunk(h(.05 + .035 * (i % 2), .20 - .02 * i, .02 - .09 * i), .032 - .003 * i, base2, 'head', 70 + i, n=9, mirror=True)      # a few stones have settled on its brow and neck
# ================================================================ pose: one long step, the head low and forward, turned a little to look at you
D = np.radians
K.pose = {'neck': [D(4), D(12), 0], 'head': [D(-4), D(16), D(-4)], 'faR': [D(-15), 0, 0], 'fbR': [D(9), 0, 0], 'fcR': [D(6), 0, 0], 'faL': [D(12), 0, 0], 'fbL': [D(-6), 0, 0], 'fcL': [D(-6), 0, 0], 'baR': [D(10), 0, 0], 'bbR': [D(-5), 0, 0], 'bcR': [D(-5), 0, 0], 'baL': [D(-10), 0, 0], 'bbL': [D(5), 0, 0], 'bcL': [D(5), 0, 0], 'tail1': [0, D(-14), 0]}
from wonder import wonder
wonder(K, trace='leaves', power='orb0', reach=.55)
K.save(res=.0085, tris=36000)
