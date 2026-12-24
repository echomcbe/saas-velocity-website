"""EARTH 6. MONTESTUDO, the Mountain That Took a Walk. The hill on its back is only the landing place: the peak itself has not touched ground for a hundred years, it follows a hand's breadth above, because the old one asked it to.
ONE IDEA: a whole tall mountain floating just above a low, wide, ancient walker.
Impossible body: shell and hill are one, a green bowl with a lake in it; over it the peak, with forest at its foot, snow at its head and a waterfall that runs down over its broken root into the lake.
Power: the weight that is not resting yet (Step of Ages, The Mountain Sits Down); mint light in the gap between bowl and peak shows how much it still carries.
Outline: a wide flat stone below, a tall narrow blade of rock above, a line of light between. Ring: the shore of the lake. Motif: the layer, bent like an old wave.
35 rose and violet rock / 30 moss and forest / 20 warm grey skin / 10 snow. SIZE: small old eyes, trees like grass. Differs from all others: lowest and slowest, two bodies one above the other."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#8fffd0'; H = .67
K = Rock('earth_06'); K.joint = .16; K.shade = (.50, .50, .62); b = K.b; B = b.bone
eyes_with(iris=(.0, .0, .86), pupil=(.50, .54), edge=.07)
# ================================================================ body: a wide low vault on four towers of legs, the neck stretched out like a pointing hand
S_ = .62; K.S, K.L, K.H = S_, .78, H; K.hc = V(0, .64, 1.74); hc = K.hc; h = K.h; N_ = [V(0, .56, .84), V(0, .52, 1.10), V(0, .56, 1.36)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, S_, -.55]); B('spine', 'hips', [0, S_, -.05]); B('chest', 'spine', [0, S_, .42]); B('neck', 'chest', N_[0]); B('head', 'neck', h(0, -.05, -.22)); B('jaw', 'head', h(0, -.10, .02)); T = K.tail = [V(0, .50, -1.00), V(0, .42, -1.16), V(0, .32, -1.30), V(0, .24, -1.42), V(0, .19, -1.52), V(0, .17, -1.60)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
b.ell('spine', [0, .60, -.05], [.70, .24, .92], .10); b.ell('chest', [0, .56, .52], [.52, .21, .40], .12); b.ell('hips', [0, .56, -.62], [.52, .21, .40], .12); b.chain(['neck', 'neck', 'neck', 'head'], [V(0, .56, .66)] + N_ + [h(0, 0, -.12)], [.25, .200, .170, .150, .140], .10); b.chain([f'tail{i}' for i in range(5)], T, [.14, .11, .085, .06, .04, .012], .08)
FL = [V(.42, .56, .56), V(.60, .34, .68), V(.60, .10, .72)]; BL = [V(.42, .54, -.60), V(.60, .34, -.68), V(.60, .10, -.66)]
for n, P, par in (('f', FL, 'chest'), ('b', BL, 'hips')):
    K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2]); b.cap(n + 'aR', P[0], P[1], .24, .205, .09); b.cap(n + 'bR', P[1], P[2], .200, .185, .06); b.cap(n + 'cR', P[2] + V(0, .02, 0), P[2] + V(0, -.02, .02), .200, .215, .05)
    for a in np.linspace(-.95, .95, 4): b.ell(n + 'cR', P[2] + V(np.sin(a) * .205, -.045, .02 + np.cos(a) * .205), [.055, .058, .050], .02, rot(0, np.degrees(a)))
K._e('head', (0, .045, -.05), (.215, .180, .250), .06); K._e('head', (.125, -.045, .05), (.095, .115, .165), .07); K._c('head', (0, .030, .08), (0, .008, .24), .142, .088, .07); K._c('head', (0, .040, .22), (0, -.010, .335), .070, .050, .04); K._c('head', (0, -.010, .335), (0, -.112, .372), .046, .017, .030); K._c('head', (.082, -.058, .215), (.012, -.080, .345), .030, .024, .024);      # a broad horn beak: two cutting edges that meet in one short hook
K._e('jaw', (0, -.140, .10), (.130, .055, .190), .05); K._c('jaw', (0, -.125, .17), (0, -.126, .262), .078, .046, .04); K.nz = .38; K.nos = []; b.cut('jaw', h(0, -.088, .255), V(.108, .0022, .062) * H, .010 * H); b.cut('jaw', h(0, -.146, .368), V(.055, .013, .042) * H, .010 * H, rot(8)); K.my = lambda P: hc[1] - .088 * H; K.mz = (.20, .315)      # the edge of the beak: level, short, and closed in front by the hook
for z, w in ((-.13, .17), (-.20, .20), (-.27, .21), (-.34, .22), (-.42, .23), (-.50, .23)): K._c('head', (0, -.10, z), (w, .02, z - .02), .024, .020, .018)      # folds of old skin behind the jaw
NQ = np.array([h(.027, .034, z) for z in np.linspace(.6, .1, 500)]); NQ = NQ[np.argmax(forge.field(b.arrays(), NQ) < 0)]; b.cut('head', NQ, V(.0125, .0100, .020) * H, .005 * H, rot(0, 25, 25))      # two small round nostrils, high on the beak
K.freeze(); ED = unit(V(.86, .12, .50)); p, n = K.hit(h(0, .055, .150), ED, .5); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.ell('head', h(*(EO - ED * .026)), V(.066, .058, .034) * H, .022 * H, R_); b.cut('head', h(*(EO + ED * .012)), V(.045, .040, .030) * H, .008 * H, R_); b.ell('head', h(*(EO - ED * .044)), V(.041, .037, .032) * H, .005 * H)      # a low rim of bone all round the eye, no brow
EYES['wise'] = [(-1.0, .04), (-.70, .46), (-.08, .60), (.56, .44), (1.0, .0), (.76, -.44), (.28, -.70), (-.28, -.70), (-.76, -.46)]
K.look('wise', at=tuple(EO - ED * .014), look=tuple(ED), size=.046, top='#0c5a6e', low='#a8ffe6', tilt=0, lid=.010, glow=.8, lash='#6c6472', pupil='#0a0810')
K.freeze()
# ================================================================ stones
LAY = ['#c8606e', '#8a3a56', '#e89a80', '#5a3270', '#b85270', '#74609a', '#f0bc98', '#a04862']
def cliff(P, N, x):      # the peak: bent layers of rose and violet, moss on every shelf, snow above
    c, hm, r, e = base_(P, N, x); y = P[:, 1] - PY; w = noise3(P, 3., 3) - .5; g = noise3(P, 26., 2) - .5; m = smooth(.42, .66, N[:, 1] + .5 * w + .2 * g) * smooth(1.02, .55, y + .3 * w); g2 = noise3(P, 90., 2) - .5; c = mix(c, ramp(['#143f30', '#2f7038', '#6fa040', '#c0cc5a'], np.clip(.45 + 1.1 * g + .8 * g2 + .6 * w, 0, 1)), m); s_ = smooth(.84, 1.02, y + .45 * w + .16 * g + .22 * (N[:, 1] - .3)); c = mix(c, mix(X('#c8d8f4'), X('#ffffff'), np.clip(.6 + N[:, 1] * .6, 0, 1)), s_); u = smooth(.1, .9, -N[:, 1]) * smooth(.25, -.10, y); return mix(c, c * .6 + X('#4fb89a') * .4, u * .6), hm * 2. + .016 * (noise3(P * V(1, 3, 1), 9., 3) - .5) + .004 * m, r, e + X('#4fd8a8') * (u * .16)[:, None]
base_ = stone(['#33204a', '#7a3e5e', '#c4746e', '#f0bc9c'], 3.4, 1.0, .46, .10, rim='#f0c8b0', strata=((.10, 1, .16), .060, LAY, .60, 1.5), seed=6)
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
    for _ in range(int(16 + 60 * np.linalg.norm(q - c, axis=1).mean() / .2)): j = rg.integers(len(q)); e = lerp(q[j], q[(j + 1) % len(q)], rg.uniform()); G.setdefault(bn_, []).append((c + (e - c) * (rg.uniform(.72, .90) if rg.uniform() < .65 else rg.uniform(.1, .7)), n))
for bn_, l in G.items(): K.grass(np.array([z[0] for z in l]), np.array([z[1] for z in l]), bn_, .046, meadow, seed=len(bn_), n=4)
# the waterfall: out of a cleft in the peak, over the broken root, into the lake; strands that part and join
def fall(P, N, x):
    q = P[:, 1]; w = noise3(P * V(1, .07, 1), 60., 3); g = noise3(P * V(1, .35, 1), 22., 3) - .5; k = np.clip(w * 2.2 - .62 + 1.1 * g, 0, 1); c = ramp(['#2f9fb8', '#9fe8ea', '#ffffff'], k); al = np.clip(.18 + 1.0 * k - .75 * (1 - x) ** 1.5, .0, .97); return c, .010 * w, al, c * (.10 + .34 * k)[:, None]
def sheet_(P, N, x): c, h_, al, e = fall(P, N, x); return mix(c, X('#7fd8e2'), .25), h_, np.clip(np.maximum(al, .80) * smooth(.0, .16, x), 0, .97), e      # one unbroken fall under the strands
def rockat(y, d):      # how far the peak reaches at height y in direction d
    o = V(O[0], y, O[2]) + d * 1.5; e1, e2 = TRI[:, 1] - TRI[:, 0], TRI[:, 2] - TRI[:, 0]; p_ = np.cross(-d, e2); dt = (e1 * p_).sum(1); dt = np.where(np.abs(dt) < 1e-12, 1e-12, dt); t_ = o - TRI[:, 0]; u_ = (t_ * p_).sum(1) / dt; q_ = np.cross(t_, e1); v_ = -(q_ @ d) / dt; k_ = (e2 * q_).sum(1) / dt; ok_ = (u_ >= 0) & (v_ >= 0) & (u_ + v_ <= 1) & (k_ > 0); return 1.5 - k_[ok_].min() if ok_.any() else 0.
FD = unit(V(.42, 0, 1)); FS = V(FD[2], 0, -FD[0]); YS = np.linspace(PY + .74, .925, 60); RR = np.maximum.accumulate([max(rockat(y, unit(FD + FS * k_)) for k_ in (-.12, 0, .12)) if y > PY - .02 else 0 for y in YS]) + .020; RR = np.convolve(np.pad(RR, 2, 'edge'), np.ones(5) / 5, 'valid') + .004; RR = np.maximum(RR, 0)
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
    if RR[i] - RR[i - 1] > .012: [puff(V(O[0], YS[i], O[2]) + FD * (RR[i] + .008) + FS * z, gf.uniform(.005, .008), 'orb0', 400 + i * 5 + k_) for k_, z in enumerate(gf.uniform(-.055, .055, 3))]
for i, (dx, w0, w1, dz) in enumerate(((0, .046, .130, 0), (.040, .020, .036, .014), (-.042, .018, .034, .010), (.072, .008, .020, .022), (-.076, .010, .018, .018), (.018, .014, .024, .030))):
    P_ = np.array([V(O[0], y, O[2]) + FD * (R0 + dz) + FS * (dx * (.5 + .7 * a) + .012 * np.sin(a * 11 + i)) for y, R0, a in zip(YS, RR, np.linspace(0, 1, 60))]); t = np.linspace(0, 1, 60); W = lerp(w0, w1, t ** 1.3) * ((.75 + .25 * np.sin(t * 9 + i * 2)) if i else (.95 + .05 * np.sin(t * 7))); X_ = FS; u = np.linspace(-1, 1, 7); v = np.array([p + X_ * w_ * q + FD * w_ * .30 * (1 - q * q) for p, w_ in zip(P_, W) for q in u]); f = np.array([t_ for r_ in range(59) for c_ in range(6) for t_ in ([r_ * 7 + c_, r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_], [r_ * 7 + c_ + 1, (r_ + 1) * 7 + c_ + 1, (r_ + 1) * 7 + c_])]); nn = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if nn[2] > 0 else f[:, ::-1]; K.glass(v, f, np.tile(1 - np.abs(u), 60), fall if i else sheet_, 'orb0', hard=False)
# ================================================================ painting: old dry skin
eo = V(*EO)
def hide(A, N, q, P):
    w = noise3(A, 4., 3) - .5; g = noise3(A, 50., 2) - .5; v = np.clip(.42 + .28 * N[:, 1] + .7 * w + .5 * g, 0, 1); c = ramp(['#3a3448', '#6c6470', '#a4968a', '#d6c4a4'], v); m = smooth(.62, .85, N[:, 1] + .8 * w) * smooth(1.5, 1.2, A[:, 2]); c = mix(c, ramp(['#2f5a34', '#7ba048'], np.clip(.5 + 1.5 * g, 0, 1)), m * .7); bk = np.where(q[:, 1] > -.088, smooth(.20, .25, q[:, 2] + .06 * (noise3(A, 14., 2) - .5) - .25 * np.maximum(q[:, 1] - .03, 0)), smooth(.17, .22, q[:, 2])); st = noise3(q * V(26, 5, 9), 1., 3) - .5; horn = ramp(['#4a3a3e', '#8a7460', '#d0b890', '#f0e2c0'], np.clip(.55 + 1.0 * st - .5 * smooth(.40, .48, q[:, 2]) + .2 * N[:, 1], 0, 1)); d = np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - eo, axis=1) + .010 * (noise3(q, 12., 2) - .5); wr = smooth(.35, .95, np.sin(d * 6.283 / .013)) * smooth(.115, .085, d) * smooth(.036, .046, d); edge_ = smooth(.034, .0, np.abs(q[:, 1] + .088 + .010 * st)) * (q[:, 1] > -.088) + smooth(-.070, -.100, q[:, 1]) * smooth(.315, .335, q[:, 2]); horn = horn * (1 - .30 * np.clip(edge_, 0, 1) * bk)[:, None]; by = q[:, 1] + .22 * q[:, 2] + .5 * q[:, 0] ** 2 + .022 * (noise3(A, 7., 3) - .5); bi = np.floor(by / .021); LB = np.array([X(z) for z in ('#e8a088', '#b85a70', '#f4ccaa', '#8a4a78', '#d88478', '#f0bc98', '#744a86')]); ly = LB[(h01(bi, 4) * 997).astype(int) % 7]; bf = by / .021 - bi; ly = ly * (.86 + .22 * smooth(0, .25, bf) - .20 * smooth(.80, 1., bf) + .5 * (st * .5))[:, None]; horn = horn * .30 + ly * .72; hr = mix(c, horn, bk); hr = mix(hr, X('#2c2024'), smooth(.0145, .009, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - (NQ - hc) / H) * V(1, 1.15, .6), axis=1)) * .9); return np.ones(len(A)), hr * (1 - .38 * wr)[:, None], 0      # wrinkles round the eye
K.pal('claw', ['#4a4050', '#b8a894', '#efe2cc'], rough=.7)
K.coat('#8a8490', '#7a7480', '#5a5468', tex='scales', size=.050, relief=.8, tone=.08, gap=.45, mouthc='#4a3834', rough=.9, marks=[hide, K.m_head('#7a7280', eo, (.062, .054, .08), .5)])
for a in np.linspace(-.95, .95, 4):
    for bn, P in (('fcR', FL), ('bcR', BL)): d = V(np.sin(a), -.25, np.cos(a)); K.shard(P[2] + V(np.sin(a) * .235, -.055, .02 + np.cos(a) * .235), d, .075, .040, hill, bn, True, sides=5, seed=int(a * 9 + 20), flat=.7)
# the face carries the land too: a small rose range on the back of the skull, moss between its feet, a beard of moss under the chin
for x_, y_, z_, d_, ht, k_, mir in ((0, .12, -.10, (.02, 1, -.42), .27, .30, False), (.085, .11, -.09, (.30, 1, -.50), .19, .32, True), (.150, .06, -.10, (.62, .80, -.60), .13, .36, True), (0, .12, .02, (-.03, 1, -.20), .13, .36, False), (0, .10, -.23, (0, 1, -.60), .16, .34, False)):
    d_ = unit(V(*d_)); q_ = h(x_, y_, z_); ts = np.linspace(0, .5, 250); o_ = q_ + d_ * ts[np.argmax(forge.field(b.arrays(), q_ + d_ * ts[:, None]) > 0)] - d_ * .03; L_ = ht * H + .03; rd = ht * H * k_ + .010
    for sg in ((1, -1) if mir else (1,)): K.crag(o_ * V(sg, 1, 1), [(0, rd * 1.35), (L_ * .22, rd * 1.05), (L_ * .42, rd * .80), (L_ * .62, rd * .56), (L_ * .82, rd * .28), (L_, rd * .03)], 6, 610 + int(z_ * 99) + int(x_ * 300), base_, 'head', up=tuple(d_ * V(sg, 1, 1)))
P, N, r = K.seeds(tuple(hc + V(0, .06, -.24)), tuple(hc + V(.20, .24, .06)), .021, lambda P, N: N[:, 1] > .45, seed=9)
for sg in (1, -1): K.grass(P * V(sg, 1, 1), N * V(sg, 1, 1), 'head', .040, meadow, seed=4 + sg, n=4)
P, N, r = K.seeds(tuple(hc + V(0, -.20, -.02)), tuple(hc + V(.12, -.06, .19)), .017, lambda P, N: N[:, 1] < -.45, seed=11)
for sg in (1, -1): K.grass(P * V(sg, 1, 1), N * V(sg, 1, 1), 'jaw', .085, meadow, seed=14 + sg, n=4, lean=(0, -1.2, -.35))
# ================================================================ pose: one long step, the head low and forward, turned a little to look at you
D = np.radians
K.pose = {'neck': [D(4), D(12), 0], 'head': [D(-4), D(16), D(-4)], 'faR': [D(-15), 0, 0], 'fbR': [D(9), 0, 0], 'fcR': [D(6), 0, 0], 'faL': [D(12), 0, 0], 'fbL': [D(-6), 0, 0], 'fcL': [D(-6), 0, 0], 'baR': [D(10), 0, 0], 'bbR': [D(-5), 0, 0], 'bcR': [D(-5), 0, 0], 'baL': [D(-10), 0, 0], 'bbL': [D(5), 0, 0], 'bcL': [D(5), 0, 0], 'tail1': [0, D(-14), 0]}
from wonder import wonder
wonder(K, trace='leaves', power='orb0', reach=.55)
from solid import solid; solid(K)
K.save(res=.0075, tris=40000, head_tex=3.4)
