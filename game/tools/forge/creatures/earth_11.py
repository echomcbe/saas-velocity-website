"""EARTH 11. CASQUARRY, the Drum of the Plains. It wears a tower: a tall hollow drum of fitted sandstone grown from its brow. When its throat swells the drum answers, and the sound is so heavy that it can be seen.
ONE IDEA: a proud black bird with an open stone drum for a crown, and the note it has just struck still standing in the air before it, ring behind ring.
Impossible body: bird from the feet to the brow, a building from there on; light falls out of the drum's sound slits. What cannot be: a note one can see, three thin hoops of stone that grow as they leave the drum.
Power: the drum. Each boom widens the rings and opens the ground under them (Dawn Boom, Casque Hammer, Drum Up the Rain).
Outline: a haystack of plumes on two strong striding legs, a snake's neck, a pickaxe beak and over it a drum tilted at the sky. Ring: the drum's mouth. Motif: the ring of fitted stones. A widower: grave, listening for an answer.
50 aubergine black / 25 sandstone gold / 12 cream / 13 rose and turquoise at face and throat. Differs from all others: the only bird, the tallest crown, magic that goes outward in rings."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#ffc060'; H = .50
K = Rock('earth_11'); K.shade = (.52, .42, .62); b = K.b
eyes_with(iris=(.02, -.04, .74), pupil=(.52, .62), edge=.07)
# ================================================================ body: high legs, a deep breast, the neck an S with the throat full
K.bird(ht=.97, body=(.225, .235, .375), pitch=10, neck=[(0, 1.17, .56), (0, 1.36, .50)], head=(0, 1.55, .62), H=H, legs=1.05, legr=1.45, foot=1.15, stance=1.0, nr=(.150, .088, .074)); h = K.h; hc = K.hc
b.ell('neck', [0, 1.255, .585], [.070, .150, .070], .06); b.cap('neck', [.022, 1.17, .635], [.030, 1.045, .665], .026, .018, .03)      # the full throat runs down the neck, two wattles hang from it
K._e('head', (0, .02, -.02), (.185, .175, .215), .05); K._c('head', (.04, .115, .16), (.155, .085, -.02), .035, .035, .05); K.nz = .95; K.nos = []
K.freeze(); ED = unit(V(.86, .10, .50)); p, n = K.hit(h(0, .028, .060), ED, .5); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.110, .085, .030) * H, .030 * H, R_); b.ell('head', h(*(EO - ED * .050)), V(.104, .080, .060) * H, .012 * H)
EYES['grave'] = [(-1.05, -.30), (-.62, .14), (-.02, .34), (.56, .34), (1.08, .16), (.82, -.28), (.32, -.56), (-.24, -.60), (-.76, -.46)]
K.look('grave', at=tuple(EO - ED * .004), look=tuple(ED), size=.120, top='#7a2a10', low='#ffc04a', tilt=2, lid=.026, glow=.45, lash='#140a1e', pupil='#0a0610')
K.freeze()
# ================================================================ stones
SC = ['#8a4a3a', '#d08a4c', '#f0c07a', '#ffeccb']
sand = stone(SC, 6., .55, .58, .65, rim='#fff4dc', strata=((0, 1, .06), .034, ['#c0683e', '#f0c88a', '#a84e44', '#ffe2b0', '#d99a5a'], .45), seed=4)
MID = h(0, .60, -.08)
def drum(P, N, x):      # the same stone, lit from the hollow
    c, hm, r, e = sand(P, N, x); q = P - AX0; d = q - np.outer(q @ AXU, AXU); k = smooth(.1, .7, -(N * unit3(d)).sum(1)); t = np.clip((q @ AXU) / DH, 0, 1); g = k * lerp(1., .25, t); c = mix(c, X('#ffb84a'), g * .8); return c, hm, r, e + X('#ffa83a') * (g * .9)[:, None]
def loft(rows, x, paint, bone, mirror=False):
    """Flat faces between rows of corners (all rows the same number)."""
    k = len(rows[0]); n = len(rows); v = [np.vstack(rows)]; xs = [np.repeat(np.array(x, float), k)]; f = []; m = n * k; c = v[0].mean(0)
    for l in range(n - 1):
        for q in range(k): q4 = [l * k + q, l * k + (q + 1) % k, (l + 1) * k + (q + 1) % k, (l + 1) * k + q]; v.append(v[0][q4].mean(0)[None]); xs.append([.95]); f += [[q4[z], q4[(z + 1) % 4], m] for z in range(4)]; m += 1
    for l in (0, n - 1): v.append(np.mean(rows[l], 0)[None]); xs.append([.6]); f += [[l * k + q, l * k + (q + 1) % k, m] for q in range(k)]; m += 1
    v = np.vstack(v); ax = np.array([np.mean(r, 0) for r in rows]); f = np.array(f); mc = v[f].mean(1); near = ax[cKDTree(ax).query(mc)[1]]; nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); s_ = (nn * (mc - near)).sum(1) < 0; f[s_] = f[s_][:, ::-1]; K.put(v, f, np.concatenate(xs), paint, bone, mirror)
def beakstone(P, N, x):
    c, hm, r, e = sand(P, N, x); q = (P - hc) / H; t = smooth(.25, .85, q[:, 2]); c = mix(c, X('#3a1c3a'), t * .75); c = mix(c, X('#c8504a'), smooth(.34, .20, q[:, 2]) * .45); return c, hm, r * .75, e
def beakrows(pts, w, sec):      # pts: (y of the ridge, y of the lower edge, z); sec: corners of the section (x, 0..1 up)
    return [np.array([h(x * wi, lerp(lo, up, y), z) for x, y in sec]) for (up, lo, z), wi in zip(pts, w)]
UP = [(0, 1.), (.62, .72), (1, .22), (.86, 0), (-.86, 0), (-1, .22), (-.62, .72)]; LO = [(0, 0), (.7, .25), (1, 1.), (-1, 1.), (-.7, .25)]
loft(beakrows([(.150, -.080, .06), (.190, -.085, .24), (.180, -.095, .46), (.125, -.120, .70), (.010, -.180, .94), (-.110, -.225, 1.08), (-.235, -.265, 1.14)], [.104, .090, .072, .052, .034, .019, .004], UP), [.4, .1, .05, .05, .05, .05, 0], beakstone, 'head')
loft(beakrows([(-.092, -.180, .06), (-.100, -.200, .24), (-.110, -.206, .46), (-.138, -.216, .68), (-.200, -.236, .90)], [.084, .070, .052, .034, .005], LO), [.4, .1, .05, .05, 0], beakstone, 'jaw')
# ================================================================ the drum: four courses, open at the top, with sound slits
CA = catmull([h(0, .06, .02), h(0, .28, .00), h(0, .50, .03), h(0, .70, .14), h(0, .86, .32)], 34); CT = unit3(np.gradient(CA, axis=0)); CR_ = np.interp(np.linspace(0, 1, 34), [0, .18, .42, .7, .92, 1.], [.275, .245, .250, .305, .365, .380]) * H; AXU = CT[-1]; AX0 = CA[-1]; nS = 40; an = np.arange(nS) / nS * 6.283
def tube(R, sg):      # rows of a drum round the curved axis: ribs like a horn, long and narrow where it leaves the skull
    out = []
    for i in range(34): x_ = V(1, 0, 0); z_ = np.cross(x_, CT[i]); t = i / 33; rib = 1 + sg * (.045 * np.cos(an * 9) * (1 - t) ** .5 + .03 * np.cos(an * 4 + 5 * t)); out.append(CA[i] + (np.outer(np.cos(an), x_) * lerp(.72, 1., smooth(0, .5, t)) + np.outer(np.sin(an), z_) * lerp(1.18, 1., smooth(0, .5, t))) * (R[i] * rib)[:, None])
    return np.array(out)
rim = 1 + .05 * (noise3(np.c_[np.cos(an), np.sin(an), 0 * an] * 2.2, 1., 2) - .5) * 2; OUT = tube(CR_, 1); INN = tube(CR_ * .80 - .004, 0); OUT[-1] = CA[-1] + (OUT[-1] - CA[-1]) * rim[:, None]; TOPR = (OUT[-1] + INN[-1]) / 2 + AXU * .016
def casque(P, N, x):      # horn at the root, sandstone above; growth rings, worn slits that let the light out
    A = absx(P); d2, j = cKDTree(CA).query(P); t = j / 33.; q = P - CA[j]; a = np.arctan2(q[:, 0], (q * np.cross(CT[j], V(1, 0, 0))).sum(1)); w = noise3(P, 6., 3) - .5; g = noise3(P, 40., 3) - .5; lay = (t + .03 * w + .012 * np.cos(a * 3)) * 17; i = np.floor(lay); u = lay - i; c = ramp(['#4a2230', '#a85a34', '#dca060', '#fbe2b0'], np.clip(.42 + .5 * (h01(i, 4) - .5) + .9 * g + .5 * w + .2 * t, 0, 1)); c = mix(c, ramp(['#160e26', '#33264e', '#7a5a78'], np.clip(.4 + 1.2 * g + .4 * u, 0, 1)), smooth(.46, .08, t + .25 * w)); s_ = np.exp(-(np.abs((a / 6.283 * 7 + .5) % 1 - .5) / .055) ** 2) * smooth(.40, .46, t) * smooth(.80, .74, t); c = mix(c, X('#ffb040'), s_); c = mix(c, X('#fff0cc'), smooth(.93, 1., t) * .6); return c, .010 * np.minimum(u * 3, 1) - .010 * s_ + .004 * g, np.full(len(P), .72), X('#ff9a30') * (s_ * 1.1)[:, None]
def light(P, N, x): t = x; c = ramp(['#fff0b0', '#ffb040', '#c04a2c', '#5a2038'], np.clip(t + .25 * (noise3(P, 12., 2) - .5), 0, 1)); return c, .006 * (noise3(P, 20., 2) - .5), np.full(len(t), .7), c * (1.1 - .95 * t)[:, None]
def band(rows, sgn, xs, paint):
    n = len(rows); v = np.vstack(rows); f = np.array([z for l in range(n - 1) for j in range(nS) for z in ([l * nS + j, l * nS + (j + 1) % nS, (l + 1) * nS + j], [l * nS + (j + 1) % nS, (l + 1) * nS + (j + 1) % nS, (l + 1) * nS + j])]); c = rows[0].mean(0); nn = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if (nn @ (v[f[0]].mean(0) - c)) * sgn > 0 else f[:, ::-1]; K.put(v, f, np.repeat(xs, nS), paint, 'head', hard=False)
band(list(OUT) + [TOPR], 1, np.linspace(.2, 1, 35), casque); band(list(INN[10:]) + [TOPR], -1, np.r_[np.linspace(0, .55, 24), .75], light); v = np.vstack([INN[10], CA[10][None]]); f = np.array([[j, (j + 1) % nS, nS] for j in range(nS)]); f = f if np.cross(v[1] - v[0], v[nS] - v[0]) @ AXU > 0 else f[:, ::-1]; K.put(v, f, .0, light, 'head', hard=False)
# ================================================================ feathers
K.pal('ink', ['#0e0a1c', '#241a3e', '#4a3a78'], rough=.6); K.pal('gloss', ['#120e24', '#2a2a5e', '#2f7a8a'], rough=.45); K.pal('prim', ['#f0d8c0', '#fff4e6', '#ffffff'], rough=.7, rib='#d8a878'); K.pal('sec', ['#140e26', '#2c2050', '#5a4488'], rough=.6); K.pal('lashes', ['#0c0616', '#1c1030'])
bf = lambda P: (P - K.bc) @ K.bf
K.pelt((0, .42, -.62), (.40, 1.62, .74), lambda P, N: (P[:, 1] > .62) & (P[:, 1] < 1.20 - .06 * (P[:, 2] > .55)) & ~((P[:, 1] > 1.02) & (P[:, 2] > .62)) & (np.linalg.norm(P - hc, axis=1) > .20 * H + .02), lambda P, N: np.c_[N[:, 0] * .5, np.full(len(P), -.75), np.full(len(P), -.85)], lambda P, N: np.interp(P[:, 1], [.66, .91, 1.10, 1.22], [.27, .22, .11, .07]), lambda P, N: np.interp(P[:, 1], [.8, 1.1, 1.25], [.040, .034, .024]), lambda P, N: np.where((P[:, 1] < 1.25) & (noise3(P, 5., 2) > .52), 'gloss', 'ink'), lift=.16, width=.17, sag=.35, m=5)
K.pair('wa', 'chest', V(.20, 1.10, .22)); WD = unit(V(.05, -.34, -1))
for j, (y0, n_, L0, w_, pal) in enumerate(((-.030, 6, .50, .050, 'sec'), (.020, 6, .36, .046, 'gloss'), (.065, 5, .22, .040, 'ink'))):      # three rows, laid like tiles; behind its back like a professor
    for i in range(n_):
        t = i / (n_ - 1); o, nn = K.hit(V(.02, .97 + .15 * (1 - t) + y0, .24 - .30 * t), V(1, .22, 0), .6); d = unit(WD + V(0, -.42 * (1 - t), 0)); q = o + nn * (.020 + .010 * j); K.leaf(q, d, nn, L0 * (.80 + .30 * t), w_, pal, 'waR', 'feather')
        if j == 0: K.shard(q + d * L0 * (.80 + .30 * t) * .86, d, .115, .032, sand, 'waR', True, sides=5, seed=10 + i, flat=.35)      # stone tips
for i, a in enumerate(np.linspace(-.5, .5, 5)): K.leaf(K.tail[0] + K.bf * .02, V(a * .9, -.55, -1), (0, 1, -.4), .46 - .10 * abs(a), .060, 'prim' if i % 2 else 'sec', 'tail0', 'feather', mirror=False)
for i in range(6): t = i / 5; K.tuft(h(.02 + .02 * (i % 2), .10 - .22 * t, -.20 - .03 * t), V(.15 * (i % 2), -.35 + .1 * t, -1), V(0, .5, -1), .20 - .05 * t, .022, 'head', 'ink', .25, .05)
for i, q in enumerate(()):
    c = EO + R_ @ V(q * .112, .046 - .020 * q ** 2, .030); d = R_ @ unit(V(q * .8 + .25, .9, .55)); p = h(*c); L_ = (.050 + .030 * (q + .75) / 1.7); K.hard2([p, p + d * L_ * .5, p + d * L_ + V(0, L_ * .35, 0)], [.0050, .0038, .0005], 'lashes', 'head', True, n=8, seg=5)
# ================================================================ painting
eo = V(*EO)
def skin(A, N, q, P):
    n_ = noise3(A, 12., 2) - .5; m = smooth(1.13, 1.18, A[:, 1] + .05 * n_) * smooth(.36, .40, A[:, 2]); wt = smooth(.60, .635, A[:, 2] + .04 * n_) * smooth(1.30, 1.22, A[:, 1]); m = np.maximum(m, wt * (A[:, 1] < 1.25)); fold = np.abs((A[:, 1] / .024 + 1.1 * noise3(A, 9., 2) + 2.5 * A[:, 2]) % 1 - .5) * 2; rd = np.clip(smooth(.545, .60, A[:, 2] + .06 * n_) * smooth(1.44, 1.34, A[:, 1]), 0, 1); g = noise3(A, 60., 2) - .5; v = np.clip(.62 - .5 * smooth(.6, 1., fold) + .8 * g, 0, 1); c = mix(ramp(['#0c2a6a', '#1f6ab8', '#4fc0dc'], v), ramp(['#6a1024', '#d8323a', '#ff8a5a'], v), rd); return m, c, .03 + .06 * rd
def facec(A, N, q, P): m = smooth(1.05, .92, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - eo) / V(.30, .30, .34), axis=1)) ; return m, ramp(['#0c2a6a', '#1f6ab8', '#4fc0dc'], np.clip(.5 + 1.2 * (noise3(A, 20., 3) - .5) + 1.5 * (q[:, 1] - eo[1]), 0, 1)), .10
K.pal('claw', ['#5a3a3a', '#d09a5c', '#ffeccb'], rough=.6)
K.coat('#2a2048', '#1a1430', '#120e22', tex='feather', size=.035, relief=.5, tone=.2, gap=.35, legs='#c88a50', mouthc='#e8485a', rough=.65, marks=[skin, facec, K.m_head('#160c26', eo, (.128, .094, .13), .22)]); K.claw(1.4)
# ================================================================ the call: three thin hoops of stone leave the drum, each wider than the last
def beat(P, N, x): w = noise3(P, 18., 3) - .5; g = noise3(P, 70., 2) - .5; q = P - AX0; d = q - np.outer(q @ AXU, AXU); k = smooth(.0, .8, -(N * unit3(d)).sum(1)); c = ramp(['#a85a34', '#e0a868', '#fff0cc'], np.clip(.5 + w + g, 0, 1)); return mix(c, X('#ffcf6a'), k * .8), .004 * w, np.full(len(P), .8), X('#ffae40') * (k * .8 + .10)[:, None]
fr = align(AXU)
for i, (dd, R, th) in enumerate(((.15, .205, .0100), (.40, .265, .0078), (.72, .330, .0058))):
    c = AX0 + AXU * dd; K.b.bone(f'ring{i}', 'head', c); a = np.arange(72) / 72 * 6.283; R_a = R * (1 + .012 * np.sin(a * 5 + i)); C_ = c + fr[:, 0] * (np.cos(a) * R_a)[:, None] + fr[:, 2] * (np.sin(a) * R_a)[:, None]; E_ = unit3(C_ - c); m = 8; b_ = np.arange(m) / m * 6.283; T_ = th * (1 + .25 * np.sin(a * 3 + 2 * i)); v = np.array([C_[k] + E_[k] * np.cos(z) * T_[k] + AXU * np.sin(z) * T_[k] * 1.9 for k in range(72) for z in b_]); f = np.array([q for k in range(72) for z in range(m) for q in ([k * m + z, ((k + 1) % 72) * m + z, k * m + (z + 1) % m], [k * m + (z + 1) % m, ((k + 1) % 72) * m + z, ((k + 1) % 72) * m + (z + 1) % m])]); nn = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if nn @ E_[0] > 0 else f[:, ::-1]; K.glass(v, f, .5, (lambda op: lambda P, N, x: (lambda q: (q[0], q[1], np.clip(op + .5 * (noise3(P, 9., 2) - .5), .05, .97), q[3]))(beat(P, N, x)))((.95, .70, .42)[i]), f'ring{i}', hard=False)
# ================================================================ pose: one step, breast out, chin tucked: it booms
D = np.radians
K.pose = {'hips': [D(-2), 0, 0], 'chest': [D(-4), D(6), 0], 'neck': [D(-6), D(8), D(2)], 'head': [D(8), D(8), D(-5)], 'jaw': [D(8), 0, 0], 'baR': [D(6), 0, D(2)], 'bbR': [D(-4), 0, 0], 'bcR': [D(0), 0, 0], 'baL': [D(-46), 0, D(-2)], 'bbL': [D(62), 0, 0], 'bcL': [D(30), 0, 0]}
from wonder import wonder
wonder(K, trace='dust', power=tuple([0.] + [float(z) for z in MID[1:]]), reach=.40)
from solid import solid; solid(K)
K.save(res=.0052, tris=42000)
