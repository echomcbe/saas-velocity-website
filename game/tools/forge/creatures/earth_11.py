"""EARTH 11. CASQUARRY, the Drum of the Plains. It wears a tower: a tall hollow drum of fitted sandstone grown from its brow. When its throat swells the drum answers, and the sound is so heavy that it can be seen.
ONE IDEA: a proud black bird with an open stone drum for a crown, and the note it has just struck still standing in the air before it, ring behind ring.
Impossible body: bird from the feet to the brow, a building from there on; light falls out of the drum's sound slits. What cannot be: a note one can see, three thin hoops of stone that grow as they leave the drum.
Power: the drum. Each boom widens the rings and opens the ground under them (Dawn Boom, Casque Hammer, Drum Up the Rain).
Outline: a haystack of plumes on two strong striding legs, a snake's neck, a pickaxe beak and over it a drum tilted at the sky. Ring: the drum's mouth. Motif: the ring of fitted stones. A widower: grave, listening for an answer.
50 aubergine black / 25 sandstone gold / 12 cream / 13 rose and turquoise at face and throat. Differs from all others: the only bird, the tallest crown, magic that goes outward in rings."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
GLOW = '#ffc060'; H = .66
K = Rock('earth_11'); K.shade = (.52, .42, .62); b = K.b
eyes_with(iris=(.02, -.04, .74), pupil=(.52, .62), edge=.07)
# ================================================================ body: high legs, a deep breast, the neck an S with the throat full
K.bird(ht=.94, body=(.285, .290, .420), pitch=14, neck=[(0, 1.18, .54), (0, 1.33, .50)], head=(0, 1.50, .62), H=H, legs=.92, legr=2.15, foot=1.35, stance=1.05, nr=(.200, .128, .100)); h = K.h; hc = K.hc
b.ell('neck', [0, 1.255, .585], [.070, .150, .070], .06); b.cap('neck', [.022, 1.17, .635], [.030, 1.045, .665], .026, .018, .03)      # the full throat runs down the neck, two wattles hang from it
K._e('head', (0, .02, -.02), (.185, .175, .215), .05); K._c('head', (.04, .115, .16), (.155, .085, -.02), .035, .035, .05); K.nz = .95; K.nos = []
K.freeze(); ED = unit(V(.86, .10, .50)); p, n = K.hit(h(0, .028, .060), ED, .5); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.110, .085, .030) * H, .030 * H, R_); b.ell('head', h(*(EO - ED * .050)), V(.104, .080, .060) * H, .012 * H)
EYES['grave'] = [(-1.02, -.14), (-.64, .34), (-.02, .52), (.56, .48), (1.08, .22), (.82, -.30), (.32, -.60), (-.26, -.62), (-.74, -.40)]
K.look('grave', at=tuple(EO - ED * .004), look=tuple(ED), size=.146, top='#6a1e0a', low='#ffc04a', tilt=6, lid=.018, glow=.45, lash='#140a1e', pupil='#0a0610')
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
def beakstone(P, N, x):      # amber horn, perfectly smooth: deep honey running into wine at the tip, the warm light of the boom standing in it
    q = (P - hc) / H; t = smooth(.10, 1.10, q[:, 2]); c = ramp(['#fff0b8', '#ffc24a', '#e8761c', '#8a2a14', '#3a1020'], np.clip(t * .95 + .06, 0, 1)); gl = smooth(.24, -.20, np.abs(q[:, 1] + .09 + .08 * q[:, 2]) - .04) * (1 - t)
    return c, 0 * t, np.full(len(P), .38), c * (.16 + .34 * gl)[:, None]
def beakloft(pts, w, sec):      # pts: (y of the ridge, y of the lower edge, z); sec: corners of the section (x, 0..1 up): all rounded off
    A = catmull([V(*p_) for p_ in pts], 30); W = np.interp(np.linspace(0, 1, 30), np.linspace(0, 1, len(w)), w); C = np.array([V(x_, y_, 0) for x_, y_ in sec + sec[:1]]); C = catmull(list(C), 33)[:-1]; C = (np.roll(C, 1, 0) + 2 * C + np.roll(C, -1, 0)) / 4
    rows = [np.array([h(x_ * wi, lerp(lo, up, y_), z) for x_, y_, _ in C]) for (up, lo, z), wi in zip(A, W)]; k = len(C); n = len(rows); v = np.vstack(rows + [rows[0].mean(0)[None], rows[-1].mean(0)[None]]); f = [t_ for l in range(n - 1) for j in range(k) for t_ in ([l * k + j, l * k + (j + 1) % k, (l + 1) * k + j], [l * k + (j + 1) % k, (l + 1) * k + (j + 1) % k, (l + 1) * k + j])] + [[n * k, (j + 1) % k, j] for j in range(k)] + [[n * k + 1, (n - 1) * k + j, (n - 1) * k + (j + 1) % k] for j in range(k)]; f = np.array(f); m = (n // 2) * k
    if np.cross(v[f[2 * m, 1]] - v[f[2 * m, 0]], v[f[2 * m, 2]] - v[f[2 * m, 0]]) @ (v[m] - rows[n // 2].mean(0)) < 0: f = f[:, ::-1]
    K.put(v, f, .5, beakstone, 'head' if sec is UP else 'jaw', hard=False)
UP = [(0, 1.), (.62, .72), (1, .22), (.86, 0), (-.86, 0), (-1, .22), (-.62, .72)]; LO = [(0, 0), (.7, .25), (1, 1.), (-1, 1.), (-.7, .25)]
beakloft([(.150, -.080, .06), (.190, -.085, .24), (.180, -.095, .46), (.125, -.120, .70), (.010, -.180, .94), (-.110, -.225, 1.08), (-.235, -.265, 1.14)], [.104, .090, .072, .052, .034, .019, .004], UP)
beakloft([(-.092, -.180, .06), (-.100, -.200, .24), (-.110, -.206, .46), (-.138, -.216, .68), (-.200, -.236, .90)], [.084, .070, .052, .034, .005], LO)
# ================================================================ the drum: four courses, open at the top, with sound slits
CA = catmull([h(0, .10, -.10), h(0, .27, -.10), h(0, .39, -.01), h(0, .46, .11), h(0, .50, .23)], 34); CT = unit3(np.gradient(CA, axis=0)); CR_ = np.interp(np.linspace(0, 1, 34), [0, .18, .42, .7, .92, 1.], [.185, .195, .200, .208, .215, .230]) * H; AXU = CT[-1]; AX0 = CA[-1]; nS = 40; an = np.arange(nS) / nS * 6.283
AXU = unit(V(0, .42, .91)); E1 = V(1, 0, 0); E2 = unit(np.cross(E1, AXU)); E2 = E2 if E2[1] > 0 else -E2
TOPC = h(0, .50, .23); LB = .27 * H; BOT = TOPC - AXU * LB; circ = np.outer(np.cos(an), E1) + np.outer(np.sin(an), E2)
prof = lambda t: H * (.212 + .016 * t + .040 * np.sin(np.pi * np.clip(t, 0, 1)) ** .75)
STEM = catmull([h(0, .08, -.08), h(0, .21, -.08), h(0, .30, -.05), BOT + AXU * .02 * H], 16); SR = np.interp(np.linspace(0, 1, 16), [0, .35, .7, 1], [.140, .152, .172, .200]) * H
stemdir = lambda i, a: np.cos(a) * E1 + np.sin(a) * V(0, T_[i][2], -T_[i][1]); T_ = unit3(np.gradient(STEM, axis=0))
def lathe(rows, xs, paint, out_=1):
    n = len(rows); v = np.vstack(rows); f = np.array([z for l in range(n - 1) for j in range(nS) for z in ([l * nS + j, l * nS + (j + 1) % nS, (l + 1) * nS + j], [l * nS + (j + 1) % nS, (l + 1) * nS + (j + 1) % nS, (l + 1) * nS + j])]); m = ((n - 1) // 2) * nS * 2; nn = np.cross(v[f[m, 1]] - v[f[m, 0]], v[f[m, 2]] - v[f[m, 0]])
    f = f if (nn @ (v[f[m, 0]] - rows[n // 2].mean(0))) * out_ > 0 else f[:, ::-1]; K.put(v, f, np.repeat(xs, nS), paint, 'head', hard=False)
AXL = np.vstack([catmull(list(STEM), 200), BOT + AXU * np.linspace(0, LB, 160)[:, None]]); AT = cKDTree(AXL); TL_ = np.vstack([unit3(np.gradient(catmull(list(STEM), 200), axis=0)), np.tile(AXU, (160, 1))])
def amberline(c, e, m, k=1.):
    return mix(c, X('#ffc23a'), m), e * (1 - m)[:, None] + X('#ff9a18') * (m * 1.25 * k)[:, None]
def casque(P, N, x):      # dark horn at the root, above it the warm barrel; ten thin amber veins run down from the ten pegs
    x = np.clip(x - 2 * np.floor(x / 2 + 1e-4), 0, 1); g = noise3(P, 40., 3) - .5; w = noise3(P, 7., 3) - .5; t = np.clip((P - BOT) @ AXU / LB, 0, 1); br = smooth(.40, .46, x)
    c = ramp(['#160e26', '#33264e', '#7a5a78'], np.clip(.4 + 1.0 * g + .5 * x, 0, 1)); wood = ramp(['#7a3a20', '#b86c30', '#e0a456', '#f6d594'], np.clip(.46 + .7 * w + .35 * g + .18 * np.sin(t * 22 + 5 * w), 0, 1)); wood = wood * (1 - .35 * smooth(.20, .03, np.minimum(t, 1 - t)))[:, None]; c = mix(c, wood, br)
    _, j = AT.query(P); d = P - AXL[j]; d = d - TL_[j] * (d * TL_[j]).sum(1)[:, None]; phi = np.arctan2(d @ E2, d @ E1); per = 6.2832 / 10; dphi = np.abs((phi / per + .5) % 1 - .5) * per; r_ = np.linalg.norm(d - np.outer(d @ AXU, AXU), axis=1); ln = smooth(.0085, .0045, dphi * r_)
    c, e = amberline(c, c * .05, ln); return c, .003 * g - .002 * ln, np.full(len(P), .62), e
def hide(P, N, x):      # the drum skin: stretched hide, dark amber, and rings of light running outwards from the struck middle
    r_ = np.clip(x - 2 * np.floor(x / 2 + 1e-4), 0, 1); w = noise3(P, 14., 3) - .5; g = noise3(P, 70., 2) - .5
    c = ramp(['#5a2410', '#9a5424', '#c8904e', '#e6be7c'], np.clip(.20 + .55 * r_ + .7 * w + .4 * g, 0, 1))
    m = 0 * r_
    for rr, wd in ((.20, .040), (.43, .036), (.68, .032), (.91, .030)):
        d = np.abs(r_ - rr); c = mix(c, X('#4a1a0a'), smooth(wd * 2.6, wd * 1.3, d) * .75); m = np.maximum(m, smooth(wd * 1.35, wd * .6, d))
    m = np.maximum(m, smooth(.09, .06, r_))
    q = P - TOPC; phi = np.arctan2(q @ E2, q @ E1); per = 6.2832 / 10; dphi = np.abs((phi / per + .5) % 1 - .5) * per; m = np.maximum(m, smooth(.0085, .0045, dphi * np.linalg.norm(q, axis=1)) * smooth(.88, .93, r_))      # through the pegs
    c, e = amberline(c, c * .14, m); return c, .0016 * g - .0012 * m, np.full(len(P), .55), e
def rimp(P, N, x): g = noise3(P, 40., 3) - .5; w = noise3(P, 11., 2) - .5; c = ramp(['#3a1424', '#7a3424', '#c07832', '#f0c878'], np.clip(.42 + .45 * N[:, 1] + .7 * w + .5 * g, 0, 1)); return c, .003 * (noise3(P, 30., 2) - .5), np.full(len(P), .38), c * .08
def pegp(P, N, x): c, hm, r, e = rimp(P, N, x); q = P - TOPC; phi = np.arctan2(q @ E2, q @ E1); per = 6.2832 / 10; dphi = np.abs((phi / per + .5) % 1 - .5) * per; c, e = amberline(c, e, smooth(.010, .006, dphi * np.linalg.norm(q - np.outer(q @ AXU, AXU), axis=1)), .9); return c, hm, r, e
def vein(k, az, ys):      # points: the peg, the drum's neck at the peg's angle, then the skin (found from inside outwards)
    a = k * 6.2832 / 10; AX = catmull([h(0, .10, -.10), h(0, -.10, -.14), V(0, 1.33, .50), V(0, 1.19, .53)], 40)
    pts = [TOPC + (np.cos(a) * E1 + np.sin(a) * E2) * prof(1.) * 1.10, BOT + (np.cos(a) * E1 + np.sin(a) * E2) * prof(0) * 1.0] + [STEM[i] + stemdir(i, a) * SR[i] * 1.02 for i in (14, 11, 8, 5)]
    for i, y in enumerate(ys):
        c = AX[np.argmin(np.abs(AX[:, 1] - y))]; w_ = np.radians(az + 8 * np.sin(i * 2.1) + 3 * np.sin(i * 5.3)); p, _ = K.hit(V(0, y, c[2]), V(np.sin(w_), 0, np.cos(w_)), .35); pts.append(V(abs(p[0]), p[1], p[2]))
    C = catmull([V(abs(q_[0]), q_[1], q_[2]) for q_ in pts], 500); return C, cKDTree(C)
VN = [vein(0, 82, np.linspace(1.52, 1.27, 8)), vein(1, 112, np.linspace(1.52, 1.27, 8)), vein(2, 150, np.linspace(1.54, 1.30, 8))]
def veins(A, wd=.0132):
    m = np.zeros(len(A))
    for C, T in VN:
        d, j = T.query(A); tt = j / 499.; w_ = wd * (1 - .68 * tt ** 1.3) * (.88 + .24 * noise3(A, 26., 2)); r_ = d / w_; m = np.maximum(m, np.maximum(smooth(1.15, .65, r_), .50 * smooth(2.6, .8, r_) ** 1.5) * smooth(1.0, .72, tt))
    return m * smooth(1.22, 1.34, A[:, 1])
def stalk(P, N, x):      # the drum's own neck: the blue of the head, soft small feather grain
    g = noise3(P, 55., 3) - .5; w = noise3(P, 12., 2) - .5; t = np.clip(x / .38, 0, 1); sc = np.abs((P[:, 1] / .020 + 1.5 * noise3(P, 30., 2)) % 1 - .5) * 2
    c = ramp(['#0c2a6a', '#1f6ab8', '#4fc0dc'], np.clip(.50 + .9 * w + .7 * g - .25 * smooth(.6, 1., sc) - .25 * t, 0, 1)); m = veins(np.c_[np.abs(P[:, 0]), P[:, 1:]])
    c = mix(c, X('#ff9c10'), m); return c, .002 * g, np.full(len(P), .65), c * (.10 * (1 - m))[:, None] + X('#ff8a06') * (.9 * m)[:, None]
def neckveins(A, N, q, P): return veins(A), X('#ff9c10'), .9
lathe([STEM[i] + (np.outer(np.cos(an), E1) + np.outer(np.sin(an), V(0, T_[i][2], -T_[i][1]))) * SR[i] for i in range(16)], np.linspace(0, .38, 16), stalk)
lathe([BOT + AXU * LB * t + circ * prof(t) for t in np.linspace(0, 1, 12)], np.linspace(.48, 1, 12), casque)
lathe([BOT + circ * prof(0) * r_ - AXU * .012 * H * (1 - r_) for r_ in (.60, .99)], [.45, .46], casque, -1)
mid_ = TOPC; SK = [mid_ + circ * prof(1.) * r_ + AXU * (.016 * (1 - r_ ** 2)) for r_ in (1.0, .91, .80, .68, .555, .43, .315, .20, .09, .015)]; v = np.vstack(SK); f = np.array([z for l in range(9) for j in range(nS) for z in ([l * nS + j, l * nS + (j + 1) % nS, (l + 1) * nS + j], [l * nS + (j + 1) % nS, (l + 1) * nS + (j + 1) % nS, (l + 1) * nS + j])]); f = f if np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]) @ AXU > 0 else f[:, ::-1]; K.put(v, f, np.repeat([1., .91, .80, .68, .555, .43, .315, .20, .09, .015], nS), hide, 'head', hard=False)
for t_, rr, th in ((1., 1.035, .034), (.035, 1.06, .036)):
    RM = list(BOT + AXU * LB * t_ + circ * prof(t_) * rr); q_ = sweep(RM + RM[:2], [th * H] * (nS + 2), n=nS + 6, seg=9, up=tuple(AXU)); K.put(q_[0], q_[1], .5, rimp, 'head', hard=False)
for j in range(0, nS, 4): v_, f_ = ek.blob(np.random.default_rng(j), 1); K.put(unit3(v_) * .036 * H + mid_ + circ[j] * prof(1.) * 1.12 - AXU * .004, f_, .5, pegp, 'head', hard=False)      # the pegs that hold the skin
# ================================================================ feathers
K.pal('ink', ['#080c26', '#14286a', '#2a66c8'], rough=.45); K.pal('gloss', ['#14082c', '#3a1670', '#8a48cc'], rough=.45); K.pal('moss', ['#04161c', '#0a4a40', '#22a878'], rough=.45); K.pal('prim', ['#f0d8c0', '#fff4e6', '#ffffff'], rough=.7, rib='#d8a878'); K.pal('sec', ['#140e26', '#2c2050', '#5a4488'], rough=.6); K.pal('lashes', ['#0c0616', '#1c1030'])
bf = lambda P: (P - K.bc) @ K.bf
K.pelt((0, .42, -.62), (.40, 1.62, .74), lambda P, N: (P[:, 1] > .62) & (P[:, 1] < 1.20 - .06 * (P[:, 2] > .55)) & ~((P[:, 1] > 1.02) & (P[:, 2] > .62)) & (np.linalg.norm(P - hc, axis=1) > .20 * H + .02), lambda P, N: np.c_[N[:, 0] * .5, np.full(len(P), -.75), np.full(len(P), -.85)], lambda P, N: np.interp(P[:, 1], [.66, .91, 1.10, 1.22], [.27, .22, .11, .07]), lambda P, N: np.interp(P[:, 1], [.8, 1.1, 1.25], [.047, .040, .028]), lambda P, N: (lambda v_: np.where(v_ > .56, 'gloss', np.where(v_ < .49, 'moss', 'ink')))(noise3(P * V(1, 1.6, 1), 3.2, 2) + .10 * (P[:, 1] - .9)), lift=.16, width=.185, sag=.35, m=4)
WD = unit(V(.05, -.34, -1))
for j, (y0, n_, L0, w_, pal) in enumerate(((-.030, 6, .50, .050, 'sec'), (.020, 6, .36, .046, 'gloss'), (.065, 5, .22, .040, 'ink'))):      # three rows, laid like tiles; behind its back like a professor
    for i in range(n_):
        t = i / (n_ - 1); o, nn = K.hit(V(.02, .97 + .15 * (1 - t) + y0, .24 - .30 * t), V(1, .22, 0), .6); d = unit(WD + V(0, -.42 * (1 - t), 0)); q = o + nn * (.020 + .010 * j); K.leaf(q, d, nn, L0 * (.80 + .30 * t), w_, pal, 'chest', 'feather')
        if j == 0: K.shard(q + d * L0 * (.80 + .30 * t) * .86, d, .115, .032, sand, 'chest', True, sides=5, seed=10 + i, flat=.35)      # stone tips
def slatep(P, N, x): w = noise3(P * V(1, 3.0, 1), 11., 3) - .5; g = noise3(P, 60., 2) - .5; c = ramp(['#07051a', '#140f36', '#241c58', '#4a4490'], np.clip(.40 + .06 * N[:, 1] + 1.8 * w + 1.1 * g + .8 * (x - .55), 0, 1)); return c, .006 * w + .003 * g, np.full(len(P), .88), c * .03
def goldp(P, N, x): g = noise3(P, 60., 2) - .5; c = ramp(['#a86a14', '#e8ac34', '#ffe08a'], np.clip(.55 + .5 * N[:, 1] + g, 0, 1)); return c, 0 * g, np.full(len(P), .3), c * .25
OUT = ((0, 0), (.12, .66), (.34, .98), (.50, .72), (.54, .92), (.76, .60), (1., .02), (.82, -.30), (.70, -.66), (.64, -.48), (.44, -.92), (.16, -.68))
def slate(q, d, n, L_, w, bone, mirror=True, glint=False):      # a feather of slate: long, pointed, chipped edge, a raised spine
    d = unit(V(*d)); n = unit(V(*n) - d * np.dot(V(*n), d)); sd = np.cross(d, n); m_ = len(OUT)
    O = np.array([q + d * L_ * a + sd * w * b_ for a, b_ in OUT]); cen = q + d * L_ * .50
    I = cen + (O - cen) * .82 + n * .014; side = [t for i in range(m_) for t in ([i, (i + 1) % m_, m_ + i], [(i + 1) % m_, m_ + (i + 1) % m_, m_ + i])]
    for vv, ff, sg, x in ((np.vstack([I, cen + n * .024]), [[i, (i + 1) % m_, m_] for i in range(m_)], 1, .45), (np.vstack([O, I]), side, 1, .95), (np.vstack([O, cen - n * .006]), [[i, (i + 1) % m_, m_] for i in range(m_)], -1, .4)):
        ff = np.array(ff); nn = np.cross(vv[ff[:, 1]] - vv[ff[:, 0]], vv[ff[:, 2]] - vv[ff[:, 0]]); fl = (nn @ n) * sg < 0; ff[fl] = ff[fl][:, ::-1]; K.put(vv, ff, x, slatep, bone, mirror)
    if glint:      # a hair of gold along the tip
        E = O[[3, 4, 5, 6, 7]] + n * .006; I = E + (cen - E) * .07; vv = np.vstack([E, I]); ff = np.array([t for i in range(4) for t in ([i, i + 1, 5 + i], [i + 1, 6 + i, 5 + i])]); nn = np.cross(vv[ff[:, 1]] - vv[ff[:, 0]], vv[ff[:, 2]] - vv[ff[:, 0]]); fl = (nn @ n) < 0; ff[fl] = ff[fl][:, ::-1]; K.put(vv, ff, .5, goldp, bone, mirror)
for j, (y0, n_, L0, w_, pal) in enumerate(((-.030, 6, .50, .050, 'sec'), (.020, 6, .36, .046, 'gloss'), (.065, 5, .22, .040, 'ink'))):      # the slate feathers: between the real ones, in every row
    for i in range(n_ - 1):
        t = (i + .5) / (n_ - 1); o, nn = K.hit(V(.02, .97 + .15 * (1 - t) + y0, .24 - .30 * t), V(1, .22, 0), .6); d = unit(WD + V(0, -.42 * (1 - t), 0)); q = o + nn * (.060 + .017 * j) + d * (.12 - .02 * j)
        slate(q, d, nn, L0 * (.80 + .30 * t), w_ * .88, 'chest', glint=(i + j) % 2 == 0)
for i, a in enumerate(np.linspace(-.375, .375, 4)): slate(K.tail[0] + K.bf * .02 + V(0, .022, 0), V(a * .9, -.55, -1), (0, 1, -.55), .48 - .10 * abs(a), .056, 'tail0', False, glint=i % 2 == 1)
for i, a in enumerate(np.linspace(-.5, .5, 5)): K.leaf(K.tail[0] + K.bf * .02, V(a * .9, -.55, -1), (0, 1, -.4), .46 - .10 * abs(a), .060, 'prim' if i % 2 else 'sec', 'tail0', 'feather', mirror=False)
for i in range(6): t = i / 5; K.tuft(h(.02 + .02 * (i % 2), .10 - .22 * t, -.20 - .03 * t), V(.15 * (i % 2), -.35 + .1 * t, -1), V(0, .5, -1), .20 - .05 * t, .022, 'head', 'ink', .25, .05)
for i, q in enumerate(()):
    c = EO + R_ @ V(q * .112, .046 - .020 * q ** 2, .030); d = R_ @ unit(V(q * .8 + .25, .9, .55)); p = h(*c); L_ = (.050 + .030 * (q + .75) / 1.7); K.hard2([p, p + d * L_ * .5, p + d * L_ + V(0, L_ * .35, 0)], [.0050, .0038, .0005], 'lashes', 'head', True, n=8, seg=5)
# ================================================================ painting
eo = V(*EO)
def skin(A, N, q, P):
    n_ = noise3(A, 12., 2) - .5; m = smooth(1.13, 1.18, A[:, 1] + .05 * n_) * smooth(.36, .40, A[:, 2]); wt = smooth(.60, .635, A[:, 2] + .04 * n_) * smooth(1.30, 1.22, A[:, 1]); m = np.maximum(m, wt * (A[:, 1] < 1.25)); fold = np.abs((A[:, 1] / .024 + 1.1 * noise3(A, 9., 2) + 2.5 * A[:, 2]) % 1 - .5) * 2; rd = np.clip(smooth(.545, .60, A[:, 2] + .06 * n_) * smooth(1.44, 1.34, A[:, 1]), 0, 1); g = noise3(A, 60., 2) - .5; v = np.clip(.62 - .5 * smooth(.6, 1., fold) + .8 * g, 0, 1); c = mix(ramp(['#0c2a6a', '#1f6ab8', '#4fc0dc'], v), ramp(['#6a1024', '#d8323a', '#ff8a5a'], v), rd); return m, c, .03 + .06 * rd
def facec(A, N, q, P): m = smooth(1.05, .92, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - eo) / V(.30, .30, .34), axis=1)) ; return m, ramp(['#0c2a6a', '#1f6ab8', '#4fc0dc'], np.clip(.5 + 1.2 * (noise3(A, 20., 3) - .5) + 1.5 * (q[:, 1] - eo[1]), 0, 1)), .10
K.pal('bluehead', ['#0a2260', '#1f62b0', '#46b4d8'], rough=.55)
for row, (i, L_, w_, n_, off) in enumerate(((5, .100, .020, 9, .0), (9, .092, .019, 9, .5), (13, .062, .017, 10, .0))):      # feathers lying up the drum's neck
    for k_ in range(n_):
        a = -1.5708 + (k_ + off) / n_ * 6.2832; d_ = stemdir(i, a)
        if d_[0] < -.02: continue
        q = STEM[i] + d_ * SR[i] * .99; K.leaf(q, unit(T_[i] + d_ * .16 - V(0, 0, .25)), d_, L_, w_, 'bluehead', 'head', 'feather', mirror=d_[0] > .03)
K.pal('claw', ['#5a3a3a', '#d09a5c', '#ffeccb'], rough=.6)
K.coat('#2a2048', '#1a1430', '#120e22', tex='feather', size=.035, relief=.5, tone=.2, gap=.35, legs='#c88a50', mouthc='#e8485a', rough=.65, marks=[skin, facec, K.m_head('#160c26', eo, (.128, .094, .13), .22), neckveins]); K.claw(1.4)
skin0_ = K._skin
def feet(P, N):
    c, hm, r, e = skin0_(P, N); m = smooth(.44, .34, P[:, 1])
    if not np.any(m > 0): return c, hm, r, e
    l, i_, e_ = cracks(P, .062, 5, .30, .062); g = noise3(P, 60., 2) - .5; earth = ramp(['#2a1610', '#4e2c1c', '#7a4c2e', '#a87a4e'], np.clip(.55 + .8 * (i_ - .5) + .7 * g + .2 * N[:, 1], 0, 1)); c = mix(c, earth, m); dk = smooth(.16, .07, e_) * m; c = c * (1 - .40 * dk)[:, None]; k = l * m; c = mix(c, X('#ffa418'), k)
    e = e * (1 - m)[:, None] + X('#ff8a06') * (k * 1.3)[:, None]; hm = hm * (1 - m) + m * (.007 * smooth(.0, .35, e_) - .006 * l + .003 * g); return c, hm, lerp(r, .8, m), e
K._skin = feet
# ================================================================ the call: three thin hoops of stone leave the drum, each wider than the last
def beat(P, N, x): w = noise3(P, 18., 3) - .5; g = noise3(P, 70., 2) - .5; q = P - AX0; d = q - np.outer(q @ AXU, AXU); k = smooth(.0, .8, -(N * unit3(d)).sum(1)); c = ramp(['#a85a34', '#e0a868', '#fff0cc'], np.clip(.5 + w + g, 0, 1)); return mix(c, X('#ffcf6a'), k * .8), .004 * w, np.full(len(P), .8), X('#ffae40') * (k * .8 + .10)[:, None]
# ================================================================ pose: one step, breast out, chin tucked: it booms
D = np.radians
K.pose = {'hips': [D(-2), 0, 0], 'chest': [D(-4), D(6), 0], 'neck': [D(-6), D(8), D(2)], 'head': [D(8), D(8), D(-5)], 'jaw': [D(2), 0, 0], 'baR': [D(6), 0, D(2)], 'bbR': [D(-4), 0, 0], 'bcR': [D(0), 0, 0], 'baL': [D(-46), 0, D(-2)], 'bbL': [D(62), 0, 0], 'bcL': [D(30), 0, 0]}
from wonder import wonder
wonder(K, trace='dust', power=tuple([0.] + [float(z) for z in MID[1:]]), reach=.40)
from solid import solid; solid(K)
K.save(res=.0052, tris=42000)
