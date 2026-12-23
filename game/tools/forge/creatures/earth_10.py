"""EARTH 10. LIMULITH, the Map of Old Seas. Its shell is a basin; the last water of a sea that dried up a million years ago rose out of it and stands above it as one great drop.
ONE IDEA: a dark stone dome that carries a glowing ball of old sea, with pale swimmers still going round in it.
Impossible body: the dome is a map, coast plates with shining water in every channel, open at the top like a shore; the little face looks out from under the rim as from under a helmet. What cannot be: water that stands in the air, with life in it that has been stone for ages.
Power: the old sea. When it calls, the channels fill from the rim to the crown, the drop swells and a grey tide of stone shells rolls out (Tide of an Old Sea, Blue Blood).
Outline: a wide low bowl, a full round moon of water above, one very long straight spear behind. Ring: the drop. Motif: the ammonite spiral, once, large, on the shoulder.
50 slate violet / 30 teal light / 15 fossil cream / 5 rose. Differs from all others: the widest and lowest, the only one with water, round and still where the others are cut and fighting."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#4ff0dc'; H = .46
K = Rock('earth_10'); K.shade = (.40, .46, .66); b = K.b
eyes_with(iris=(.0, .0, .78), pupil=(.50, .66), edge=.07)
# ================================================================ body: under the dome, small and soft
LG = []
for i, (a, L_) in enumerate(((38, .52), (66, .60), (94, .62), (122, .60), (148, .54))): d = V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))); LG.append([d * .16 + V(0, .30, .02), d * (L_ * .62) + V(0, .40, .02), d * (L_ * .92) + V(0, .17, .02), d * (L_ * 1.06) + V(0, 0, .02)])
K.bug(((0, .305, .50), (.165, .115, .13)), ((0, .33, .06), (.34, .13, .36)), [((0, .34, -.42), (.20, .09, .20)), ((0, .36, -.64), (.06, .055, .12)), ((0, .40, -.92), (.036, .036, .20)), ((0, .47, -1.26), (.026, .026, .20)), ((0, .56, -1.58), (.018, .018, .20))], LG, (.052, .044, .034, .012), H=H)
h = K.h; hc = K.hc
K._e('head', (0, -.02, .16), (.25, .20, .16), .06); K._e('head', (.17, -.12, .15), (.12, .11, .12), .06); K._e('jaw', (0, -.20, .15), (.15, .07, .13), .05); K.mouth(-.155, .10, .30, .010, .15, 0., bow=.03)
K.freeze(); ED = unit(V(.36, .10, .93)); p, n = K.hit(h(.150, .030, .05), ED, .5); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.120, .105, .030) * H, .030 * H, R_); b.ell('head', h(*(EO - ED * .050)), V(.112, .098, .060) * H, .012 * H)
EYES['moon'] = [(-1.0, -.20), (-.62, .28), (-.05, .46), (.52, .42), (1.02, .12), (.78, -.36), (.28, -.64), (-.28, -.66), (-.74, -.48)]
K.look('moon', at=tuple(EO - ED * .004), look=tuple(ED), size=.150, top='#0a5a7a', low='#7dfff0', tilt=4, lid=.024, glow=.8, lash='#0c1230', pupil='#071022')
K.freeze()
# ================================================================ the shell
RX, RZ, HT = .80, .70, .36; Y0 = .33
def dome(u, v):      # u 0 the crown's shore .. 1 the rim, v angle from the front
    u, v = np.asarray(u, float), np.asarray(v, float); r = lerp(.36, 1., u) ; fr = np.cos(v); w = 1 + .10 * np.sin(v) ** 2 * u - .16 * smooth(-.4, -1., fr) * u; x = np.sin(v) * RX * r * w; z = np.cos(v) * RZ * r * w + .02; y = Y0 + HT * (1 - r ** 2.3) + .055 * smooth(.75, 0, np.abs(v)) * u ** 3 - .03 * u ** 6; return np.stack([x, y, z], -1)
KC = V(0, .20, 0); AM = dome(.52, .86)      # where the ammonite sits
slate = stone(['#1c1a3a', '#39406e', '#5d6e98', '#a9b7c8'], 5., .7, .60, .7, rim='#cfe6e6', strata=((.1, 1, 0), .030, ['#4a3a72', '#6a7fa8', '#2e3560', '#8a9cb8'], .30), glow=('#1fd8c4', lambda A, N, x: smooth(.2, -.6, N[:, 1]) * .55), seed=3)
P, N, r, (u, v) = K.onsurf(dome, lambda u, v: .205 - .05 * u, seed=4, out=KC, box=((.0, 1.), (-np.pi, np.pi))); keep = np.linalg.norm(P - AM, axis=1) > .19; P, N, r = P[keep], N[keep], r[keep]
print('shell plates', len(P)); K.mosaic(P, N, r, slate, 'chest', thick=.055, gap=.020, bevel=.22, tilt=.10, sink=.030, mirror=False, proj=False, half=False, most=1.0, seed=3)
# the light in the channels: a smooth sheet of old water under the plates
def under(P_, N_, x): w = noise3(P_, 7., 3) - .5; t = np.clip((P_[:, 1] - Y0) / HT + .4 * w, 0, 1); c = ramp(['#1a5a9a', '#19b8c0', '#5ffbe0', '#c8fff0'], t); return c, 0 * t, np.full(len(t), .3), c * (.55 + .5 * t)[:, None]
nu, nv = 14, 72; U, V_ = np.meshgrid(np.linspace(-.12, 1.03, nu), np.linspace(-np.pi, np.pi, nv, endpoint=False), indexing='ij'); G = dome(U, V_).reshape(-1, 3); G = KC + (G - KC) * .972; f = np.array([t for i in range(nu - 1) for j in range(nv) for t in ([i * nv + j, (i + 1) * nv + j, i * nv + (j + 1) % nv], [i * nv + (j + 1) % nv, (i + 1) * nv + j, (i + 1) * nv + (j + 1) % nv])]); K.put(G, ek.outer(G, f, KC), .5, under, 'chest', hard=False)
G2 = KC + (dome(U, V_).reshape(-1, 3) - KC) * .925; dark = stone(['#120f28', '#241f48', '#3a3a6a', '#4a5a8a'], 6., .5, .4, .3, seed=8); K.put(G2, ek.outer(G2, f, KC)[:, ::-1], .5, dark, 'chest', hard=False)
# rim: fitted stones, longer spines to the back corners
for i, a in enumerate(np.radians(np.arange(8, 172, 14.))):
    p = dome(1.0, a); d = unit(V(np.sin(a), -.18, np.cos(a) * .9 - .35)); K.shard(p - d * .05, d, .13 + .16 * smooth(1.9, 2.7, a) + .02 * (i % 2), .050, slate, 'chest', True, sides=5, seed=40 + i, flat=.55)
# the ammonite: a real coil of ribbed stone, in fossil cream
fossil = stone(['#8a5a6a', '#d8b49a', '#f6e4c6', '#fffaf0'], 8., .5, .5, .6, rim='#fffdf4', glow=('#ffd0a0', lambda A, N, x: np.full(len(A), .06)), seed=5)
AN = unit(np.cross(dome(.53, .86) - dome(.51, .86), dome(.52, .87) - dome(.52, .85))); AN = AN * np.sign(AN[1]); AR = align(AN, (0, 0, 1))
for i in range(34): t = i / 33; a = -t * 2.55 * 6.283 + 1.2; R0 = .165 * np.exp(-1.75 * t); w_ = .062 * np.exp(-1.75 * t) + .004; c = AM + AN * (.018 + .030 * t) + AR @ V(np.cos(a) * R0, 0, np.sin(a) * R0); K.chunk(c, w_, fossil, 'chest', 100 + i, (.62, 1.0, 1.05), 9, AR @ rot(0, -np.degrees(a), 0), False, .16)
# ================================================================ the spear
SP = [V(*q) for q in K.tail]; C = catmull([SP[0] + V(0, .06, -.08), *SP[1:], V(0, .72, -1.98)], 24)
for i in range(11): c0, c1 = C[2 * i], C[2 * i + 3 if 2 * i + 3 < 24 else 23]; d = unit(c1 - c0); K.shard(c0 - d * .04, d, np.linalg.norm(c1 - c0) * 1.55, .078 * (1 - i / 12) + .006, slate if i % 3 else fossil, f'tail{min(4, 1 + i // 3)}', False, sides=6, seed=60 + i, point=.7, base=.8, flat=.8)
# ================================================================ painting of the soft parts
eo = V(*EO)
K.coat('#4a4a86', '#3a3568', '#8a6a9a', tex='rock', size=.05, relief=.5, tone=.2, gap=.3, mouthc='#160c2a', rough=.7, marks=[lambda A, N, q, P: (np.ones(len(A)), ramp(['#241f4a', '#4a4a86', '#7d86b8', '#d8d0d0'], np.clip(.45 + .35 * N[:, 1] + 1.1 * (noise3(A, 6., 3) - .5) + .35 * smooth(.42, .56, A[:, 2]) - .4 * smooth(.45, .75, np.linalg.norm(A * V(1, 0, 1), axis=1)), 0, 1)), 0), K.m_head('#1a1436', eo, (.150, .130, .13), .35), K.m_head('#f0d8c8', (0, -.10, .32), (.11, .05, .10), .5)])
K.pal('tip', ['#8a5a6a', '#f0dcc0', '#fffaf0'], rough=.6)
for i, l in enumerate(LG): P_ = [V(*q) for q in l]; K.shard(lerp(P_[2], P_[3], .05), P_[3] - P_[2], np.linalg.norm(P_[3] - P_[2]) * 1.0, .044, fossil, f'l{i}cR', True, sides=5, seed=80 + i, point=.6)
# ================================================================ the drop of old sea
BC = V(0, 1.16, .02); BR = .43; K.b.bone('veil0', 'chest', BC - V(0, BR * .8, 0))
sv, sf = ek.blob(np.random.default_rng(3), 4); sv = unit3(sv); sv = sv * (BR * (1 + .035 * np.sin(sv[:, 0] * 4 + sv[:, 1] * 3) - .10 * smooth(-.55, -1., sv[:, 1]) * -1))[:, None] * V(1, .96, 1)
def sea(P_, N_, x):
    A = P_ - BC; t = np.clip(A[:, 1] / BR * .5 + .5, 0, 1); w = noise3(A * V(1, 1.7, 1), 5., 3) - .5; q = noise3(A, 9., 2); ca = smooth(.055, .0, np.abs(q - .5)) * smooth(.15, .7, t); c = ramp(['#123a8a', '#1486b4', '#2fd6cc', '#b6fff0'], np.clip(t + .30 * w, 0, 1)); sh = smooth(.93, .97, N_ @ unit(V(-.25, .72, .65))) ; al = np.clip(.46 - .22 * t + .22 * w + .28 * ca + .9 * sh, .12, .95); c = mix(c, X('#f4fffa'), np.maximum(ca * .6, sh)); return c, .003 * w, al, c * (.16 + .30 * ca + .5 * sh)[:, None]
K.glass(sv + BC, sf, .5, sea, 'veil0', hard=False)
for i, (a, y, r_) in enumerate(((.6, .46, .034), (2.5, .50, .024), (4.2, .43, .028), (1.6, .62, .018))): v_, f_ = ek.blob(np.random.default_rng(i), 2); K.glass(unit3(v_) * r_ + BC + V(np.cos(a) * .30, -y - .06 + (0 if i < 3 else -.02), np.sin(a) * .30), f_, .5, sea, 'veil0', hard=False)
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
    for i in range(20): t = i / 19; a = -t * 1.9 * 6.283; Q = r_ * np.exp(-1.6 * t); K.chunk(c + R @ V(np.cos(a) * Q, 0, np.sin(a) * Q), r_ * .42 * np.exp(-1.5 * t) + .002, shell, bone, 200 + i, (1, 1.1, 1), 8, R, False, .2)
    for i in range(5): d = R @ unit(V(.12 * (i - 2), .16 * np.sin(i * 2.), -1)); q = sweep([c + R @ V(r_, 0, -.01), c + R @ V(r_, 0, 0) + d * r_ * .9, c + R @ V(r_ * (1 + .22 * (i - 2)), 0, 0) + d * r_ * 1.9], [r_ * .085, r_ * .06, .0008], n=10, seg=5, up=(0, 1, 0)); K.put(q[0], q[1], .5, fishp, bone, hard=False)
for i, (a, y, kind) in enumerate(((.35, .06, 'f'), (2.45, .15, 'f'), (4.55, -.08, 'n'))):
    c = BC + V(np.cos(a) * .215, y, np.sin(a) * .215); d = V(-np.sin(a), .10, np.cos(a)); K.b.bone(f'orb{i}', 'veil0', c); swimmer(c, d, .30 if i == 0 else .24, f'orb{i}', 300 + 9 * i) if kind == 'f' else nautil(c, .085, f'orb{i}', align(V(np.cos(a), .15, np.sin(a)), tuple(-d)))
# ================================================================ pose
D = np.radians
K.pose = {'chest': [D(-7), D(4), D(4)], 'head': [D(-4), D(10), 0], 'tail1': [D(6), D(-7), 0], 'tail2': [D(4), D(-6), 0], 'tail3': [D(3), D(-4), 0]}
from wonder import wonder
wonder(K, trace='ripples', power='veil0', reach=.45)
K.save(res=.0062, tris=46000)
