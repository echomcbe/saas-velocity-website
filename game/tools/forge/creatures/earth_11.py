"""EARTH 11. CASQUARRY, the Drum of the Plains. It wears a tower: a tall hollow drum of fitted sandstone grown from its brow. When its throat swells the drum answers, and the sound is so heavy that it can be seen.
ONE IDEA: a proud black bird with an open stone drum for a crown, and the note it has just struck still standing in the air before it, ring behind ring.
Impossible body: bird from the feet to the brow, a building from there on; light falls out of the drum's sound slits. What cannot be: a note one can see, three thin hoops of stone that grow as they leave the drum.
Power: the drum. Each boom widens the rings and opens the ground under them (Dawn Boom, Casque Hammer, Drum Up the Rain).
Outline: a haystack of plumes on two strong striding legs, a snake's neck, a pickaxe beak and over it a drum tilted at the sky. Ring: the drum's mouth. Motif: the ring of fitted stones. A widower: grave, listening for an answer.
50 aubergine black / 25 sandstone gold / 12 cream / 13 rose and turquoise at face and throat. Differs from all others: the only bird, the tallest crown, magic that goes outward in rings."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#ffc060'; H = .40
K = Rock('earth_11'); K.shade = (.52, .42, .62); b = K.b
eyes_with(iris=(.02, -.04, .74), pupil=(.52, .62), edge=.07)
# ================================================================ body: high legs, a deep breast, the neck an S with the throat full
K.bird(ht=.84, body=(.235, .245, .385), pitch=10, neck=[(0, 1.02, .52), (0, 1.20, .50)], head=(0, 1.36, .62), H=H, legs=1.05, legr=1.55, foot=1.6, stance=1.05, nr=(.150, .088, .074)); h = K.h; hc = K.hc
b.ell('neck', [0, 1.090, .600], [.098, .125, .090], .05)      # the full throat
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
loft(beakrows([(.150, -.080, .06), (.190, -.085, .24), (.180, -.095, .46), (.125, -.120, .70), (.010, -.180, .94), (-.110, -.225, 1.08), (-.235, -.265, 1.14)], [.120, .112, .098, .076, .050, .028, .005], UP), [.4, .1, .05, .05, .05, .05, 0], beakstone, 'head')
loft(beakrows([(-.092, -.180, .06), (-.100, -.200, .24), (-.110, -.206, .46), (-.138, -.216, .68), (-.200, -.236, .90)], [.098, .090, .074, .050, .006], LO), [.4, .1, .05, .05, 0], beakstone, 'jaw')
# ================================================================ the drum: four courses, open at the top, with sound slits
AXU = unit(V(0, .70, .72)); AX0 = h(0, .12, -.02); DH = .43; y = 0
for i, (hh, r1, n_, gp) in enumerate(((.080, .092, 9, .05), (.095, .112, 10, .05), (.105, .136, 12, .05), (.075, .160, 13, .05), (.070, .196, 15, .04))): K.ringstone(AX0 + AXU * (y + hh / 2), AXU, r1 - .040, r1, hh * .97, drum, 'head', n=n_, gap=gp, mirror=False, jit=.035, seed=i, a0=i * 17., a1=i * 17. + 360, bevel=.16); y += hh
def light(P, N, x): t = np.clip(((P - AX0) @ AXU) / DH, 0, 1); c = ramp(['#fff0b0', '#ffb84a', '#d8603a', '#5a2440'], t + .2 * (noise3(P, 9., 2) - .5)); return c, 0 * t, np.full(len(t), .6), c * (1.0 - .8 * t)[:, None]
fr = align(AXU); a = np.arange(20) / 20 * 6.283; rows = [AX0 + AXU * q_ + (np.outer(np.cos(a), fr[:, 0]) + np.outer(np.sin(a), fr[:, 2])) * r_ for q_, r_ in ((.0, .052), (.08, .056), (.175, .074), (.28, .098), (.40, .152))]; v = np.vstack(rows); f = np.array([t for l in range(4) for j in range(20) for t in ([l * 20 + j, l * 20 + (j + 1) % 20, (l + 1) * 20 + j], [l * 20 + (j + 1) % 20, (l + 1) * 20 + (j + 1) % 20, (l + 1) * 20 + j])]); f = ek.outer(v, f, AX0 + AXU * .2); K.put(v, f, .5, light, 'head', hard=False); K.put(v * 1., f[:, ::-1], .5, light, 'head', hard=False)
# ================================================================ feathers
K.pal('ink', ['#0e0a1c', '#241a3e', '#4a3a78'], rough=.6); K.pal('gloss', ['#120e24', '#2a2a5e', '#2f7a8a'], rough=.45); K.pal('prim', ['#f0d8c0', '#fff4e6', '#ffffff'], rough=.7, rib='#d8a878'); K.pal('sec', ['#140e26', '#2c2050', '#5a4488'], rough=.6); K.pal('lashes', ['#0c0616', '#1c1030'])
bf = lambda P: (P - K.bc) @ K.bf
K.pelt((0, .42, -.62), (.40, 1.50, .74), lambda P, N: (P[:, 1] > .50) & ~((P[:, 1] > .93) & (P[:, 2] > .555)) & (np.linalg.norm(P - hc, axis=1) > .20 * H + .02), lambda P, N: np.c_[N[:, 0] * .5, np.full(len(P), -.75), np.full(len(P), -.85)], lambda P, N: np.interp(P[:, 1], [.55, .80, 1.05, 1.3], [.27, .22, .10, .055]), lambda P, N: np.interp(P[:, 1], [.7, 1.1, 1.3], [.040, .034, .024]), lambda P, N: np.where((P[:, 1] < 1.10) & (noise3(P, 5., 2) > .52), 'gloss', 'ink'), lift=.16, width=.17, sag=.35, m=5)
K.pair('wa', 'chest', V(.20, .98, .22)); WD = unit(V(.05, -.34, -1))
for j, (y0, n_, L0, w_, pal) in enumerate(((-.030, 6, .50, .050, 'sec'), (.020, 6, .36, .046, 'gloss'), (.065, 5, .22, .040, 'ink'))):      # three rows, laid like tiles; behind its back like a professor
    for i in range(n_):
        t = i / (n_ - 1); o, nn = K.hit(V(.02, .84 + .15 * (1 - t) + y0, .24 - .30 * t), V(1, .22, 0), .6); d = unit(WD + V(0, -.42 * (1 - t), 0)); q = o + nn * (.020 + .010 * j); K.leaf(q, d, nn, L0 * (.80 + .30 * t), w_, pal, 'waR', 'feather')
        if j == 0: K.shard(q + d * L0 * (.80 + .30 * t) * .86, d, .115, .032, sand, 'waR', True, sides=5, seed=10 + i, flat=.35)      # stone tips
for i, a in enumerate(np.linspace(-.5, .5, 5)): K.leaf(K.tail[0] + K.bf * .02, V(a * .9, -.55, -1), (0, 1, -.4), .46 - .10 * abs(a), .060, 'prim' if i % 2 else 'sec', 'tail0', 'feather', mirror=False)
for i in range(6): t = i / 5; K.tuft(h(.02 + .02 * (i % 2), .10 - .22 * t, -.20 - .03 * t), V(.15 * (i % 2), -.35 + .1 * t, -1), V(0, .5, -1), .20 - .05 * t, .022, 'head', 'ink', .25, .05)
for i, q in enumerate(()):
    c = EO + R_ @ V(q * .112, .046 - .020 * q ** 2, .030); d = R_ @ unit(V(q * .8 + .25, .9, .55)); p = h(*c); L_ = (.050 + .030 * (q + .75) / 1.7); K.hard2([p, p + d * L_ * .5, p + d * L_ + V(0, L_ * .35, 0)], [.0050, .0038, .0005], 'lashes', 'head', True, n=8, seg=5)
# ================================================================ painting
eo = V(*EO); TH = V(0, 1.090, .600)
def skin(A, N, q, P):
    d = np.linalg.norm((A - TH) / V(.150, .170, .150), axis=1); m = smooth(1.02, .90, d + .10 * (noise3(A, 12., 2) - .5)) * smooth(.48, .55, A[:, 2]); t = np.clip((A[:, 1] - .96) / .28 + .3 * (noise3(A, 14., 3) - .5), 0, 1); c = ramp(['#7a2a7a', '#e8486a', '#ff8a6a', '#ffd0a0'], 1 - np.abs(t - .45) * 1.8); s_ = np.abs((A[:, 1] / .026 + .8 * noise3(A, 8., 2)) % 1 - .5) * 2; return m, c * (1 - .28 * smooth(.7, 1., s_))[:, None], .32 * smooth(.9, .3, d)
def facec(A, N, q, P): m = smooth(1.05, .92, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - eo) / V(.17, .135, .20), axis=1)) ; return m, ramp(['#1a6a8a', '#2fc0c0', '#a0f4e0'], np.clip(.5 + 1.2 * (noise3(A, 20., 3) - .5) + 1.5 * (q[:, 1] - eo[1]), 0, 1)), .10
K.pal('claw', ['#5a3a3a', '#d09a5c', '#ffeccb'], rough=.6)
K.coat('#2a2048', '#1a1430', '#120e22', tex='feather', size=.035, relief=.5, tone=.2, gap=.35, legs='#c88a50', mouthc='#e8485a', rough=.65, marks=[skin, facec, K.m_head('#160c26', eo, (.128, .094, .13), .22)]); K.claw(1.4)
# ================================================================ the call: three thin hoops of stone leave the drum, each wider than the last
def beat(P, N, x): c, hm, r, e = sand(P, N, x); q = P - AX0; d = q - np.outer(q @ AXU, AXU); k = smooth(.0, .8, -(N * unit3(d)).sum(1)); return mix(c, X('#ffcf6a'), k * .8), hm, r, e + X('#ffae40') * (k * 1.1)[:, None]
for i, (dd, R, th, w, n_) in enumerate(((.60, .215, .022, .034, 9), (.80, .300, .019, .028, 11), (1.04, .410, .016, .022, 13))):
    c = AX0 + AXU * dd; K.b.bone(f'ring{i}', 'head', c); K.ringstone(c, AXU, R - th, R, w, beat, f'ring{i}', n=n_, gap=.045, mirror=False, seed=i * 40, jit=.012, bevel=.3)
# ================================================================ pose: one step, breast out, chin tucked: it booms
D = np.radians
K.pose = {'hips': [D(-2), 0, 0], 'chest': [D(-4), D(8), 0], 'neck': [D(-4), D(12), D(2)], 'head': [D(6), D(18), D(-6)], 'jaw': [D(10), 0, 0], 'baR': [D(-26), 0, D(2)], 'bbR': [D(30), 0, 0], 'bcR': [D(-4), 0, 0], 'baL': [D(24), 0, D(-2)], 'bbL': [D(4), 0, 0], 'bcL': [D(-24), 0, 0]}
from wonder import wonder
wonder(K, trace='dust', power=tuple([0.] + [float(z) for z in MID[1:]]), reach=.40)
K.save(res=.0052, tris=42000)
