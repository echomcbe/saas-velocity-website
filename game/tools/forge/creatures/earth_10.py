"""EARTH 10. LIMULITH, the Map of Old Seas. A sea that dried up a million years ago has left one tide pool, and it grew into this shell: the plates of the back are its rocky shore.
ONE IDEA: a slate shell that is a tide pool. The old sea stands full to the brim in it, its waves lean out over the stone rim, and pale swimmers leap from one side to the other.
Impossible body: shore outside, sea inside, one animal; two small eyes look out from under the front rim. What cannot be: waves with no wind, and life in the water that has been stone for ages.
Power: the old sea. When it calls, the pool rises and a grey tide of stone shells rolls out over the rim (Tide of an Old Sea, Blue Blood).
Outline: a wide low bowl with a crown of small waves, three pale arcs above, one very long straight spear. Ring: the brim of the pool. Motif: the ammonite spiral, in sand gold.
50 slate violet / 25 sand gold / 20 teal, only from the water / 5 rose. Differs from all others: the widest and lowest, round and still, the only one that carries a sea (Montestudo carries a mountain with a small lake)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#4ff0dc'; H = .60
K = Rock('earth_10'); K.shade = (.40, .46, .66); b = K.b
eyes_with(iris=(.0, .0, .78), pupil=(.50, .66), edge=.07)
# ================================================================ body: under the dome, small and soft
LG = []
for i, (a, L_) in enumerate(((38, .52), (66, .60), (94, .62), (122, .60), (148, .54))): d = V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))); LG.append([d * .16 + V(0, .30, .02), d * (L_ * .62) + V(0, .40, .02), d * (L_ * .92) + V(0, .17, .02), d * (L_ * 1.06) + V(0, 0, .02)])
K.bug(((0, .315, .66), (.19, .135, .16)), ((0, .33, .06), (.34, .13, .36)), [((0, .34, -.42), (.20, .09, .20)), ((0, .36, -.64), (.045, .045, .12)), ((0, .40, -.92), (.020, .020, .20)), ((0, .47, -1.26), (.012, .012, .20)), ((0, .56, -1.58), (.006, .006, .20))], LG, (.050, .040, .026, .004), H=H)
h = K.h; hc = K.hc
K._e('head', (0, -.02, .16), (.25, .20, .16), .06); K._e('head', (.17, -.12, .15), (.12, .11, .12), .06); K._e('jaw', (0, -.20, .15), (.15, .07, .13), .05); K.mouth(-.155, .10, .30, .010, .15, 0., bow=.03)
K.freeze(); ED = unit(V(.40, .04, .91)); p, n = K.hit(h(.150, .030, .05), ED, .5); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.085, .070, .025) * H, .025 * H, R_); b.ell('head', h(*(EO - ED * .050)), V(.078, .064, .046) * H, .012 * H); b.cap('head', h(*(EO + V(-.10, .062, .03))), h(*(EO + V(.09, .085, -.03))), .034 * H, .030 * H, .03 * H)      # the brow
EYES['moon'] = [(-1.0, -.20), (-.62, .28), (-.05, .46), (.52, .42), (1.02, .12), (.78, -.36), (.28, -.64), (-.28, -.66), (-.74, -.48)]
K.look('moon', at=tuple(EO - ED * .004), look=tuple(ED), size=.092, top='#8a4a1a', low='#ffd070', tilt=6, lid=.020, glow=.7, lash='#0c1230', pupil='#071022')
K.freeze()
# ================================================================ the shell
RX, RZ, HT = .88, .78, .34; Y0 = .33; RW = .66
def outline(r, v): fr = np.cos(v); w = 1 + .10 * np.sin(v) ** 2 * r - .16 * smooth(-.4, -1., fr) * r; return np.sin(v) * RX * r * w, np.cos(v) * RZ * r * w + .02
BR_ = lambda v: .035 * np.sin(v * 5 + .6) + .028 * np.sin(v * 9 + 2) + .018 * np.sin(v * 17)      # the brim is a broken shore
def dome(u, v):      # u 0 the brim of the pool .. 1 the rim of the shell, v angle from the front; the rim is lifted in front like the edge of a helmet
    u, v = np.asarray(u, float), np.asarray(v, float); r = lerp(RW, 1., u); x, z = outline(r, v); y = Y0 + HT * np.clip(1 - np.clip(u, 0, 1.2) ** 1.7, -.5, 1) + BR_(v) * smooth(.5, 0, u) + .17 * smooth(.62, .10, np.abs(v)) * np.clip(u, 0, 1.1) ** 2.2; return np.stack([x, y, z], -1)
def bowl(q, v):      # the inside of the pool, q 1 the brim .. 0 the middle
    q, v = np.asarray(q, float), np.asarray(v, float); x, z = outline(q * RW, v); return np.stack([x, Y0 + HT - .24 * np.clip(1 - q ** 4, 0, 1) + BR_(v) * smooth(.8, 1, q), z], -1)
SEA = Y0 + HT - .012
KC = V(0, .0, 0); inw = lambda P: smooth(RW + .10, RW - .01, np.hypot(P[:, 0] / RX, (P[:, 2] - .02) / RZ) / (1 + .10 * (P[:, 0] / RX) ** 2))
def light(P):      # the net of light the water throws on the stone
    q = V(1, 1, 1) * P + .05 * np.sin(P[:, [2, 0, 1]] * 14); a_, b_ = noise3(q * V(1, .3, 1), 6.5, 2), noise3(q * V(1, .3, 1) + 7, 11., 2); return np.maximum(smooth(.075, .0, np.abs(a_ - .5)), .6 * smooth(.055, .0, np.abs(b_ - .5)))
sl0 = stone(['#1c1634', '#3a2f5c', '#66568a', '#a894b8'], 5., .7, .50, .55, rim='#e8cfa0', strata=((.1, 1, 0), .028, ['#4a3a66', '#c89a5a', '#352a54', '#7a6490', '#e0b878'], .34), seed=3)
def slate(P, N, x):
    c, hm, ro, e = sl0(P, N, x); m = inw(P) * smooth(-.1, .5, N[:, 1]); l = light(P) * m; c = mix(c, c * .55 + X('#127a86') * .45, m * .75); c = mix(c, X('#a8fff0'), l * .7); return c, hm, ro, e + X('#4ff0dc') * (l * .55 + m * .05)[:, None]
AMS = [(.52, .86, .135, 2.6), (.70, 1.75, .085, 2.3), (.45, 2.45, .100, 2.4), (.55, -.95, .115, 2.5), (.62, -1.9, .090, 2.3)]; AP = np.array([dome(np.array([a_]), np.array([b_]))[0] for a_, b_, *_ in AMS]); AR0 = np.array([q[2] for q in AMS])
P, N, r, (u, v) = K.onsurf(dome, lambda u, v: .150 - .035 * h01(np.round(v * 3), 2) - .02 * u, seed=4, out=KC, box=((.0, 1.), (-np.pi, np.pi))); keep = (np.linalg.norm(P[:, None] - AP[None], axis=2) > AR0 * 1.25).all(1); P, N, r = P[keep], N[keep], r[keep]
print('shell plates', len(P)); K.mosaic(P, N, r, slate, 'chest', thick=.034, gap=.018, bevel=.13, tilt=.12, sink=.030, mirror=False, proj=False, half=False, most=1.0, seed=3)
# dark stone under the plates
nu, nv = 14, 72; U, V_ = np.meshgrid(np.linspace(.0, 1.02, nu), np.linspace(-np.pi, np.pi, nv, endpoint=False), indexing='ij'); G = dome(U, V_).reshape(-1, 3); G = KC + (G - KC) * .972; f = np.array([t for i in range(nu - 1) for j in range(nv) for t in ([i * nv + j, (i + 1) * nv + j, i * nv + (j + 1) % nv], [i * nv + (j + 1) % nv, (i + 1) * nv + j, (i + 1) * nv + (j + 1) % nv])]); dark = stone(['#120f28', '#2a2044', '#4a3a5e', '#8a6a5a'], 6., .5, .4, .3, seed=8); K.put(G, ek.outer(G, f, KC), .5, dark, 'chest', hard=False)
G2 = KC + (dome(U, V_).reshape(-1, 3) - KC) * .925; K.put(G2, ek.outer(G2, f, KC)[:, ::-1], .5, dark, 'chest', hard=False)
P, N, r, _ = K.onsurf(bowl, lambda q, v: .13 + .05 * (1 - q), seed=9, out=(0, 2., 0), box=((.12, .97), (-np.pi, np.pi))); N = N * np.where(N[:, 1:2] < 0, -1, 1); K.mosaic(P, N, r, slate, 'chest', thick=.030, gap=.014, bevel=.2, tilt=.2, sink=.03, mirror=False, proj=False, half=False, most=1.0, seed=8)      # the floor of the pool
for i in range(22):      # stones of the shore, taller and lower, all round the brim
    a = (i + .3 * np.sin(i * 7.)) / 22 * 6.283 - np.pi; p = dome(np.array([.03]), np.array([a]))[0]; K.chunk(p + V(0, .004, 0), .060 + .026 * np.sin(i * 2.3), slate, 'chest', 60 + i, (1.15, .75, .9), 10)
# rim: fitted stones, longer spines to the back corners
for i, a in enumerate(np.radians(np.arange(8, 172, 14.))):
    p = dome(1.0, a); d = unit(V(np.sin(a), -.18, np.cos(a) * .9 - .35)); K.shard(p - d * .05, d, .13 + .16 * smooth(1.9, 2.7, a) + .02 * (i % 2), .050, slate, 'chest', True, sides=5, seed=40 + i, flat=.55)
# the ammonite: a real coil of ribbed stone, in fossil cream
fossil = stone(['#7a4a3a', '#c88a48', '#ecc27a', '#fff0cc'], 8., .5, .52, .6, rim='#fff4d6', seed=5)
def coil(c, R, r0, turns, paint, bone, k=.42, dec=1.75, n=150, rise=.10):
    """One tapering ribbed tube wound into a spiral; it opens towards +x of R, the axis is y."""
    t = np.linspace(0, 1, n); a_ = -t * turns * 6.283; Q = r0 * np.exp(-dec * t); C_ = V(*c) + (np.c_[np.cos(a_) * Q, rise * r0 * t * 2, np.sin(a_) * Q]) @ R.T; ph = np.cumsum(np.r_[0, 1 / np.maximum(Q[1:], 1e-3) * np.linalg.norm(np.diff(C_, axis=0), axis=1)]); rb = np.sin(ph * 6.5); rad = r0 * k * np.exp(-dec * t) * (1 + .13 * rb); m = 12; T_ = unit3(np.gradient(C_, axis=0)); U1 = np.tile(R[:, 1], (n, 1)); U2 = unit3(np.cross(T_, U1)); an = np.arange(m) / m * 6.283
    v = (C_[:, None] + (U1[:, None] * np.cos(an)[None, :, None] * .85 + U2[:, None] * np.sin(an)[None, :, None]) * rad[:, None, None]).reshape(-1, 3); f = np.array([q for l in range(n - 1) for z in range(m) for q in ([l * m + z, l * m + (z + 1) % m, (l + 1) * m + z], [l * m + (z + 1) % m, (l + 1) * m + (z + 1) % m, (l + 1) * m + z])] + [[0, z + 1, z] for z in range(1, m - 1)]); q0 = f[:len(f) - m + 2]; nn = np.cross(v[q0[0, 1]] - v[q0[0, 0]], v[q0[0, 2]] - v[q0[0, 0]]); f = f if nn @ (v[q0[0]].mean(0) - C_[0]) > 0 else f[:, ::-1]; K.put(v, f, np.repeat(np.clip(.5 - .5 * rb, .02, 1), m), paint, bone, hard=False)
for (u_, v_, r0_, tn), p_ in zip(AMS, AP):
    f3 = lambda a_, b_: dome(np.array([a_]), np.array([b_]))[0]; AN = unit(np.cross(f3(u_ + .01, v_) - f3(u_ - .01, v_), f3(u_, v_ + .01) - f3(u_, v_ - .01))); AN = AN * (1 if AN[1] > 0 else -1); coil(p_ + AN * r0_ * .22, align(AN, (0, 0, 1)), r0_, tn, fossil, 'chest')
# ================================================================ the spear
SP = [V(*q) for q in K.tail]; C = catmull([SP[0] + V(0, .06, -.08), *SP[1:], V(0, .68, -2.05), V(0, .80, -2.55)], 24)
for i in range(11): c0, c1 = C[2 * i], C[2 * i + 3 if 2 * i + 3 < 24 else 23]; d = unit(c1 - c0); K.shard(c0 - d * .04, d, np.linalg.norm(c1 - c0) * 1.55, .078 * (1 - i / 12) + .006, slate if i % 3 else fossil, f'tail{min(4, 1 + i // 3)}', False, sides=6, seed=60 + i, point=.7, base=.8, flat=.8)
# ================================================================ painting of the soft parts
eo = V(*EO)
K.coat('#4a4a86', '#3a3568', '#8a6a9a', tex='rock', size=.05, relief=.5, tone=.2, gap=.3, mouthc='#160c2a', rough=.7, marks=[lambda A, N, q, P: (np.ones(len(A)), ramp(['#241f4a', '#4a4a86', '#7d86b8', '#d8d0d0'], np.clip(.45 + .35 * N[:, 1] + 1.1 * (noise3(A, 6., 3) - .5) + .35 * smooth(.42, .56, A[:, 2]) - .4 * smooth(.45, .75, np.linalg.norm(A * V(1, 0, 1), axis=1)), 0, 1)), 0), K.m_head('#1a1436', eo, (.100, .085, .09), .35), K.m_head('#f0d8c8', (0, -.10, .32), (.11, .05, .10), .5)])
K.pal('tip', ['#8a5a6a', '#f0dcc0', '#fffaf0'], rough=.6)
for i, l in enumerate(LG): P_ = [V(*q) for q in l]; K.shard(lerp(P_[2], P_[3], .05), P_[3] - P_[2], np.linalg.norm(P_[3] - P_[2]) * 1.02, .046, fossil, f'l{i}cR', True, sides=5, seed=80 + i, point=.6)
# ================================================================ the old sea in its pool; along the brim it stands up in waves that lean out over the stones
BC = V(0, SEA, .02); K.b.bone('veil0', 'chest', V(0, SEA - .10, .02)); nq, nv = 40, 144; U, V_ = np.meshgrid(np.linspace(.02, 1, nq), np.linspace(-np.pi, np.pi, nv, endpoint=False), indexing='ij')
WV = lambda v: np.clip(.42 + .42 * np.sin(v * 6 + .5) + .30 * np.sin(v * 11 + 2.) + .16 * np.sin(v * 19), .06, 1.2)      # how high the wave stands at this place
def pool(q, v):      # up to q .72 the calm middle, then the wave climbs and curls outwards
    k = np.clip((q - .66) / .34, 0, 1); a = WV(v); ang = k * 2.5; lift_ = .155 * a * (1 - np.cos(ang)) / 1.8; out_ = .075 * a * (ang - np.sin(ang)) / 1.9; rr = RW * (np.minimum(q, .66) / .66 * .82 + .15 * k) ; x, z = outline(rr, v); n = np.stack([np.sin(v), 0 * v, np.cos(v)], -1); y = SEA - .012 + .014 * np.sin(x * 11 + z * 6) * np.cos(z * 9) * (1 - k) + lift_; return np.stack([x, y, z], -1) + n * out_[..., None]
G = pool(U, V_).reshape(-1, 3); f = np.array([t for i in range(nq - 1) for j in range(nv) for t in ([i * nv + j, (i + 1) * nv + j, i * nv + (j + 1) % nv], [i * nv + (j + 1) % nv, (i + 1) * nv + j, (i + 1) * nv + (j + 1) % nv])]); n0 = np.cross(G[f[0, 1]] - G[f[0, 0]], G[f[0, 2]] - G[f[0, 0]]); f = f if n0[1] > 0 else f[:, ::-1]
def sea(P_, N_, x):      # x: 0 the middle .. 1 the tip of the wave
    w = noise3(P_ * V(1, 1.6, 1), 5., 3) - .5; g = noise3(P_, 34., 3) - .5; k = np.clip((x - .66) / .34, 0, 1); fo = np.clip(smooth(.74, .98, k + .35 * g + .15 * w) + .7 * smooth(.06, .0, np.abs(x - .62 + .10 * w)) * smooth(-.12, .12, g), 0, 1); l = light(P_ + 3) * (1 - k); c = ramp(['#0c4a7a', '#1290a6', '#38d8c8', '#c8fff2'], np.clip(.28 + .55 * k + .5 * w, 0, 1)); al = np.clip(.46 + .14 * w + .25 * l + .12 * k + .6 * fo, .2, .97); c = mix(c, X('#f6fffa'), np.clip(np.maximum(l * .55, fo), 0, 1)); return c, .005 * w + .004 * g * fo, al, c * (.20 + .25 * l + .25 * fo + .12 * k)[:, None]
K.glass(np.vstack([G, G - V(0, .002, 0)]), np.vstack([f, f[:, ::-1] + len(G)]), np.r_[U.reshape(-1), U.reshape(-1)], sea, 'veil0', hard=False)
rg = np.random.default_rng(12); foamp = lambda P_, N_, x: (np.tile(X('#f2fff8'), (len(P_), 1)), 0 * P_[:, 0], np.full(len(P_), .6), np.tile(X('#a8fff0') * .16, (len(P_), 1)))
for i in range(90):      # beads of foam that hang on the wave tips
    a = rg.uniform(-np.pi, np.pi); h_ = float(WV(a))
    if h_ > .35: p = pool(np.array([rg.uniform(.93, 1.0)]), np.array([a]))[0]; v_, f_ = ek.blob(np.random.default_rng(i), 1); K.put(unit3(v_) * rg.uniform(.006, .017) * (.6 + .5 * h_) + p, f_, .5, foamp, 'veil0', hard=False)
# the swimmers: three of them go round together; pale, with light of their own
pale = lambda cs, g: (lambda P_, N_, x: (lambda c: (c, 0 * P_[:, 0], np.full(len(P_), .5), c * g))(ramp(cs, np.clip(.5 + .45 * N_[:, 1] + .5 * (noise3(P_, 22., 2) - .5), 0, 1))))
fishp, shell = pale(['#ff9aa8', '#ffe0cc', '#fffdf2'], .75), pale(['#d89ac0', '#fff0dc', '#fffdf4'], .65)
def swimmer(c, d, L_, bone, seed):      # a long early fish: body, tail and two fins
    d = unit(V(*d)); R = align(d, (0, 1, 0)); t = np.linspace(0, 1, 9); C_ = [V(*c) + d * L_ * (.5 - q) + R[:, 0] * .10 * L_ * np.sin(q * 5.5) * q for q in t]; rr = L_ * .135 * np.sin(np.pi * np.clip(t * .82 + .12, 0, 1)) ** .8 + .001; q = sweep(C_, list(rr), n=26, seg=9, up=tuple(R[:, 2])); K.put(q[0], q[1], .5, fishp, bone, hard=False)
    up = R[:, 2]; T_ = C_[-1]
    for s_ in (-1, 1): K.shard(T_ + d * .02, -d + up * .75 * s_, L_ * .34, L_ * .055, fishp, bone, sides=5, seed=seed, flat=.35); K.shard(C_[3] + R[:, 0] * rr[3] * .6 * s_, R[:, 0] * s_ - d * .9 - up * .2, L_ * .30, L_ * .045, fishp, bone, sides=5, seed=seed + 1, flat=.35)
    K.shard(C_[3] + up * rr[3] * .6, up - d * 1.0, L_ * .26, L_ * .05, fishp, bone, sides=5, seed=seed + 2, flat=.35)
def nautil(c, r_, bone, R):      # a living ammonite with its arms out
    c = V(*c)
    coil(c, R, r_, 2.2, shell, bone, .48, 1.6, 90)
    for i in range(5): d = R @ unit(V(.12 * (i - 2), .16 * np.sin(i * 2.), -1)); q = sweep([c + R @ V(r_, 0, -.01), c + R @ V(r_, 0, 0) + d * r_ * .9, c + R @ V(r_ * (1 + .22 * (i - 2)), 0, 0) + d * r_ * 1.9], [r_ * .085, r_ * .06, .0008], n=10, seg=5, up=(0, 1, 0)); K.put(q[0], q[1], .5, fishp, bone, hard=False)
for i, (a, y, kind, L_, up) in enumerate(((.75, 1.02, 'f', .46, .25), (2.85, .93, 'f', .38, -.45), (4.75, .90, 'n', .105, 0))):      # they go round just above the water, one rising, one diving
    R0 = .33; c = V(np.cos(a) * R0, y, np.sin(a) * R0 + .02); d = V(-np.sin(a), up, np.cos(a)); K.b.bone(f'orb{i}', 'veil0', c); swimmer(c, d, L_, f'orb{i}', 300 + 9 * i) if kind == 'f' else nautil(c, L_, f'orb{i}', align(V(np.cos(a), .15, np.sin(a)), tuple(-d)))
# ================================================================ pose
D = np.radians
K.pose = {'chest': [D(-9), D(4), D(3)], 'head': [D(2), D(12), 0], 'tail1': [D(12), D(-30), 0], 'tail2': [D(6), D(-14), 0], 'tail3': [D(4), D(-8), 0]}
from wonder import wonder
wonder(K, trace='ripples', power='veil0', reach=.45)
from solid import solid; solid(K)
K.save(res=.0062, tris=46000)
