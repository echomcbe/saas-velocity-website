"""ICE L2. YETHARON, the King Who Walks Alone.
ONE IDEA: a snow mountain that walks. One massif lies across both shoulders, pines stand on its ledges, two or three windows are still lit in the rock; a frozen waterfall is its beard.
CANNOT BE: over its raised fist hangs an avalanche that never falls.
Power: the held avalanche above the raised hand, Hold Up the Mountain and Half a Mountain.
ANIMAL: beast between ape and snow bear. Back bent, one fist on the ground, the heavy head low in front of the shoulders.
MOTIF: the ridge (shoulders, brow, knuckles). FLOW: from the crest down through fur and beard into icicles.
COLOUR: white snow, indigo rock and skin, aqua ice, window gold in rock and eyes.
DIFFERS: the only one that carries a landscape; its size shows in the trees and windows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_L2'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(22); K.shade = (.55, .56, .92)
tn('aqua', ['#1f7fb8', '#54d0ea', '#c4f8ff', '#ffffff'], glow=(.03, .35), rough=.25); tn('rock', ['#2f2c62', '#4f4f94', '#e9f1ff', '#ffffff'], rough=.7); tn('pine', ['#123a44', '#1f5a5a', '#e4f2f4'], barbs=.3); tn('furl', ['#8d9fe6', '#dfe8ff', '#ffffff', '#f4fbff'], barbs=.5); tn('lock', ['#a9b8f2', '#f2f6ff', '#ffffff', '#bdeefa', '#6fd4ee', '#dcfbff'], barbs=.25, glow=(0, .15)); tn('furs', ['#5f63bc', '#8a93da', '#b9c6f2'], barbs=.5); tn('snwd', ['#eaf1ff', '#ffffff', '#c9dcff'], rough=.8); tn('win', ['#ffd070', '#ffe9a8'], glow=.9); tn('hut', ['#4a3560', '#6a4c74']); tn('lid', ['#201c4c', '#3c3878', '#5a56a0'])
H = 1.24; hc = V(0, 1.56, .82); K.H, K.hc, K.S, K.L = H, hc, 1.8, .4; h = K.h; K.nb = V(0, 1.64, .36); K.nk = [K.nb, hc]; K.tail = [V(0, .85, -.90), V(0, .75, -1.0)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .84, -.52)); B('spine', 'hips', V(0, 1.16, -.26)); B('chest', 'spine', V(0, 1.48, .06)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.02, -.18)); B('jaw', 'head', h(0, -.13, .02))
b.ell('hips', V(0, .86, -.52), [.46, .36, .42], .1); b.ell('spine', V(0, 1.20, -.22), [.58, .44, .52], .12); b.ell('chest', V(0, 1.54, .10), [.74, .48, .50], .12); b.ell('chest', V(.62, 1.76, .06), [.36, .34, .36], .08); b.cap('neck', V(0, 1.62, .28), h(0, .0, -.10), .38, .28, .1)
K.limb('b', 'hips', [(.32, .82, -.50), (.48, .46, -.34), (.46, .12, -.52)], [.29, .22, .18], None, bulge=(1.15, 1.1)); b.ell('bbR', V(.47, .09, -.38), [.20, .10, .30], .05)
AR = [(.84, 1.72, .10), (1.10, 1.06, .28), (1.08, .40, .58)]; K.limb('f', 'chest', AR, [.27, .22, .22], None, bulge=(1.2, 1.3)); K.pair('fc', 'fb', V(*AR[2])); b.ell('fcR', V(1.08, .26, .60), [.22, .21, .22], .06)
for i in range(4): x = .905 + .118 * i; y_ = -.018 * abs(i - 1.4); b.cap('fcR', V(x, .33, .72), V(x, .16 + y_, .84), .064, .060, .010); b.cap('fcR', V(x, .16 + y_, .84), V(x - .01, .060, .76), .058, .052, .010); b.cap('fcR', V(x - .01, .060, .76), V(x - .01, .075, .64), .050, .040, .012)      # four fingers, bent to a fist
b.cap('fcR', V(.88, .34, .62), V(.80, .20, .74), .074, .062, .02); b.cap('fcR', V(.80, .20, .74), V(.86, .08, .84), .060, .048, .012)      # and the thumb before them
# the skull of the beast: broad muzzle, big nose, heavy ridge, deep eyes
e, cc = K._e, K._c; e('head', (0, .060, -.06), (.220, .200, .240), .06); cc('head', (0, -.030, .08), (0, -.108, .33), .180, .134, .06); e('head', (.095, -.095, .30), (.088, .066, .090), .03); e('head', (0, -.050, .425), (.066, .038, .044), .03); e('head', (.135, -.030, .06), (.090, .110, .110), .06); e('jaw', (0, -.190, .19), (.138, .055, .180), .04)
cc('head', (.015, .140, .200), (.120, .150, .165), .050, .054, .04); cc('head', (.120, .150, .165), (.225, .080, .050), .052, .040, .04); b.ell('head', h(.028, -.048, .466), V(.016, .012, .018) * H, .010, None, -1); [b.cut('head', h(.09, .010 - .035 * i, .24 + .03 * i), np.array([.05, .004, .05]) * H, .010 * H, rot(20, 25, -25)) for i in range(2)]
b.cut('jaw', h(0, -.158, .28), np.array([.150, .0050, .16]) * H, .008, rot(10))
# a cornice of old snow lies across the whole forehead, one mass from temple to temple, and shades the eyes
BR = [V(0, .196, .190), V(.070, .200, .205), V(.145, .182, .182), V(.210, .150, .100), V(.246, .095, .005)]; BW = [.034, .046, .052, .040, .022]
for i in range(4): b.cap('head', h(*BR[i]), h(*BR[i + 1]), BW[i] * H, BW[i + 1] * H, .012)
for i in range(9): u = i / 8. * 3.6; k = int(u); p = lerp(BR[k], BR[k + 1], u - k); b.ell('head', h(*(p + V(0, .020 * np.sin(i * 2.3) - .010, .022 * np.cos(i * 1.7)))), V(1, .80, 1) * H * (.040 + .020 * np.sin(i * 3.1 + 1)), .010)
def onsnow(q): X = np.c_[np.abs(q[:, 0]), q[:, 1:]]; D = [np.linalg.norm(X - BR[i] - np.clip(((X - BR[i]) @ (BR[i + 1] - BR[i])) / ((BR[i + 1] - BR[i]) @ (BR[i + 1] - BR[i])), 0, 1)[:, None] * (BR[i + 1] - BR[i]), axis=1) for i in range(4)]; return np.min(D, 0)
def cold(x, y):
    """No white and no iris rim: a deep hole, and far down in it a cold light with a slow dark heart."""
    g_ = np.hypot(x + .02, (y + .16) * 1.12); fi = nz(np.cos(np.arctan2(y + .16, x)) * .5, np.sin(np.arctan2(y + .16, x)), 9, 9, 3) - .5; k = smooth(.86, .10, g_ + .10 * fi); c = R3(['#04061c', '#0a1c58', '#1674c8', '#38d0f4', '#7ff2ff'], k); c = mix(c, hexc('#052050'), .92 * smooth(.20, .11, g_)); return c, c * (1.5 * smooth(.25, .9, k))[..., None]
L_ = [(-1.02, -.10), (-.72, .10), (-.20, .20), (.36, .24), (.84, .16), (1.05, -.06), (.88, -.44), (.44, -.70), (-.10, -.78), (-.62, -.62), (-.95, -.38)]; K.eyeball((.128, .022, .170), (.62, -.02, .78), 6, .0940, 1.24, L_, sink=.018, hollow=(1.30, 1.25, .62), lift=.26, rim=(.0035, .0055), paint=cold); K.freeze(); K.lids(L_, 'lid', k=1.06, out=1.12)
K.lean = 5
# ================================================================ the mountain: peaks on the shoulders, one range from left to right, higher behind the head
MX, MS = np.meshgrid(np.linspace(-1.08, .90, 96), np.linspace(-1, 1, 33)); PKS = ((-.98, .30, .30), (-.62, .74, .36), (-.30, .50, .26), (.10, 1.12, .44), (.44, .66, .28), (.76, .42, .28))
crest = np.max([q[1] * np.clip(1 - np.abs(MX - q[0]) / (q[2] * 1.35), 0, 1) ** 1.15 for q in PKS], 0) * 1.22 + .16; rid = np.abs(noise3(np.c_[(MX * 5.2).ravel(), (MS * .9).ravel(), 0 * MX.ravel()], 1., 4).reshape(MX.shape) - .5) * 2; rid2 = noise3(np.c_[(MX * 9).ravel(), (MS * 3.2).ravel(), 0 * MX.ravel() + 4], 1., 3).reshape(MX.shape) - .5
env = np.clip(1 - np.abs(MS), 0, 1) ** 1.25; my = 1.86 - .26 * np.abs(MX) ** 2.2 + env * crest + (.40 * (.35 - rid) + .16 * rid2) * np.sqrt(env * (1 - env) * 4 + .02) * (.4 + crest); mz = -.08 + MS * (.44 - .10 * np.abs(MX)) - .10 * env * crest + .07 * rid2 * (1 - env); mx = MX + .05 * rid2
G_ = np.stack([mx, my, mz], -1); N_ = np.cross(np.gradient(G_, axis=0), np.gradient(G_, axis=1)); N_ = unit3(N_.reshape(-1, 3)).reshape(G_.shape); N_ = N_ * np.sign(N_[..., 1:2] + 1e-6)
SNOW = smooth(.34, .68, N_[..., 1] + .55 * (.5 - rid) * .8 + .25 * rid2)
def pk(t, x):
    from scipy.ndimage import map_coordinates as mc; i, j = np.clip(t, 0, 1) * 32, np.clip(x * .5 + .5, 0, 1) * 95; f = lambda A: mc(A, [i, j], order=1, mode='nearest'); n_ = nz(t, x, 14, 22, 3., 4) - .5; st = nz(t * 1. + .15 * n_, x, 26, 5, 8., 3) - .5; sn = smooth(.38, .62, f(SNOW) + .55 * n_); c = mix(R3(['#262456', '#4a4796', '#7f84d0', '#b4bdf0'], .45 + .9 * st + .5 * n_), R3(['#b9c8f8', '#eef3ff', '#ffffff'], .7 + .9 * n_), sn); return c, np.ones(t.shape), c * .04
S.tex('peak', 1024, 1536, pk, blend=False, rough=.85); S.grid('peak', G_, N_, MS * .5 + .5, np.broadcast_to(np.linspace(0, 1, 96)[None], MS.shape), 'chest')
S.tex('wind', 384, 768, comb(['#ffffff', '#eaf1ff', '#c4d4ff'], 5.2, .30, .06, n=4), blend=False)
for k, (x_, h_, w_) in enumerate(PKS):      # wind blows the snow off every crest
    j = int(np.argmin(np.abs(MX[0] - x_))); p = G_[16, j]; [S.ribbon('wind', line([p + V(.05, -.03, 0), p + V(-.12, .03 + .02 * q, -.02), p + V(-.34 - .2 * h_, .10 + .05 * q, -.05 * q), p + V(-.60 - .45 * h_, .08 + .10 * q, -.12)], 14), V(0, 1, .4 * (q - .5)), [.012, .035 + .03 * h_, .055 + .03 * h_, .035], 'chest', n=5, cup=.2, wave=.15, ph=k + q) for q in range(2)]
for i in range(13):      # snow that has thawed and frozen again hangs from the cornice in small drops, longer to the temples
    u = .3 + 3.3 * i / 12.; k = min(3, int(u)); p = lerp(BR[k], BR[k + 1], u - k); l = (.030 + .055 * (i % 3) / 2 + .10 * smooth(2.1, 3.2, u)) * H; K.crystal(h(*(p + V(0, -.55 * lerp(BW[k], BW[k + 1], u - k), .012))), V(.10, -1, .12), l, .010 + .07 * l, 'aqua' if i % 2 else 'snwd', 'head', twist=i)
def pine(p, s, bn):
    for k in range(3): q = p + V(0, s * (.18 + .27 * k), 0); K.hard2([q, q + V(0, s * .10, 0), q + V(0, s * .42, 0)], np.array([.24 - .055 * k, .19 - .05 * k, .004]) * s, 'pine', bn, mirror=False, n=4, seg=6)
ok = [(i, j) for i in range(18, 32) for j in range(4, 92) if N_[i, j, 1] > .45 and G_[i, j, 1] < 2.35]; rg.shuffle(ok); GR = [G_[ok[k][0], ok[k][1]] for k in range(9)]      # small woods stand together on the ledges
for i, j in ok[:420]:
    p = G_[i, j]
    if min(np.linalg.norm(p - q) for q in GR) < .17 and rg.random() < .75: pine(p - V(0, .015, 0), rg.uniform(.075, .135), 'chest')
for i, (x, l) in enumerate(((.03, .13), (.085, .17), (.140, .15), (.190, .10))): K.crystal(h(x, .222 - .9 * max(0, x - .12), .165 - .5 * max(0, x - .10)), V(x * 1.6, 1, .25), l * H, .034, 'aqua', 'head', mirror=x > 0, twist=i)
# ================================================================ the beard: a frozen waterfall, and long snow for a coat
S.tex('fall', 1024, 384, comb(['#ffffff', '#d4fbff', '#8fe6f6', '#4fb8e0', '#bfeaff'], 4.4, .70, .16), blend=False, rough=.4)
for i in range(17):
    u = lerp(-1, 1, i / 16.); p = h(.120 * np.sin(u * 1.5), -.200 + .10 * abs(u) ** 2, .10 + .20 * np.cos(u * 1.4)); l = lerp(1.0, .48, abs(u) ** 1.3) * rg.uniform(.50, 1.1); S.ribbon('fall', line([p, p + V(u * .06, -.10, .12), p + V(u * .14, -l * .55, .14), p + V(u * .17, -l, .05)], 14), X_ + V(0, 0, -.5 * u), [.045, .075, .058, .012], 'jaw', n=5, cup=.35, wave=.10, ph=i)
for i in range(27):      # icicles of every length and thickness; one in five has broken off
    u = lerp(-1, 1, (i + .7 * rg.random()) / 26.7); f_ = .085 + .050 * (i % 3); p = h(f_ * np.sin(u * 1.5), -.205 - .012 * (i % 3), .11 + (f_ + .075) * np.cos(u * 1.4)); l = (1.08 - .55 * abs(u) ** 1.4) * (.30 + .75 * rg.random() ** .9); w = rg.uniform(.014, .040) * (.65 + .45 * l); hit = i % 5 == 2 and abs(u) < .7; l *= .62 if hit else 1; w *= 1.12 if hit else 1
    C = line([p, p + V(u * .08, -.34 * l, .13), p + V(u * .13, -.70 * l, .12), p + V(u * .15, -l, .09)], 16); q = np.linspace(0, 1, 16); kn = 1 + .16 * np.sin(q * 19 + i * 2.) * smooth(0, .3, q); rr = w * kn * ((1 - .28 * q) if hit else (1 - q ** 1.5) + .02)
    if hit: C[-1] = C[-2] + V(.35 * w, -.25 * w, .2 * w); rr[-1] = .001; rr[-2] *= .92
    K.rope(C, rr, 'aqua', 'jaw', seg=7, up=V(np.sin(i), 0, np.cos(i)), mirror=False)
K.pose = dict(chest=[-.04, .10, .06], neck=[.0, .06, 0], head=[.20, .32, .05], spine=[.0, .0, .0]); G = eulerm(*K.pose['chest']) @ eulerm(*K.pose['spine']); aim_chain(K, ['faR', 'fbR'], [V(*q) for q in AR], [V(.55, .80, .15), V(.10, 1, .08)], G); aim_chain(K, ['faL', 'fbL'], [V(*q) * V(-1, 1, 1) for q in AR], [V(-.34, -1, .26), V(-.02, -1, .44)], G);
RU = G @ eulerm(*K.pose['faR']); RF_ = RU @ eulerm(*K.pose['fbR']); CH = unit(CAM * V(1, 0, 1)); K.pose['fcR'] = list(euler(RF_.T @ np.stack([-np.cross(Y_, CH), -Y_, CH], 1))); DN = {'faR': RU.T @ V(0, -1, 0), 'fbR': (RU @ eulerm(*K.pose['fbR'])).T @ V(0, -1, 0)}      # which way is down for the raised arm
hq = lambda P: (np.abs(P - V(0, 0, 0)) * V(1, 0, 0) + (P - hc) * V(0, 1, 1)) / H; hd = lambda P: (hq(P)[:, 2] > -.20) & (P[:, 0] < .42) & (P[:, 1] > 1.10)
for i in range(4): x = .905 + .118 * i; K.crystal(V(x - .01, .085, .800), unit(V(0, -.30, 1)), .11, .026, 'aqua', 'fcR', twist=i)      # claws of ice
def dusted(P): q = hq(P); u = np.clip((q[:, 2] - .16) / .24, 0, 1); return (q[:, 1] > -.06) & (np.abs(q[:, 0] + .02 * (noise3(P, 9., 2) - .5)) < .070 * (1 - u) ** .7 + .06 * (noise3(P, 21., 2) - .5)) & (u < .95)      # snow blown down from the brow lies in the fur of the bridge and thins out towards the nose
def f_keep(P, N): q = hq(P); eye = np.linalg.norm((q - V(.128, .022, .170)) / V(.092, .072, .10), axis=1) < 1; return (onsnow(hq(P)) > .034 + .055 * noise3(P, 15., 2)) & ((P[:, 1] > .20) & ~((P[:, 1] < .60) & (P[:, 2] > .30) & (P[:, 0] < .84)) & ~((P[:, 1] < .52) & (P[:, 0] > .78) & ((P[:, 2] > .69) | (P[:, 1] < .13) | (P[:, 0] < .90))) & np.where(hd(P), ~eye & (np.linalg.norm((q - V(0, -.054, .43)) / V(.066, .044, .060), axis=1) > 1) & (q[:, 1] > -.215), True))
arm = lambda P: (P[:, 0] > .80) & (P[:, 1] < 1.62)
f_bone = lambda P, N: np.select([hd(P) & (hq(P)[:, 2] > -.10), hd(P), arm(P) & (P[:, 1] > 1.04), arm(P) & (P[:, 1] < .42), arm(P), (P[:, 1] < .46) & (P[:, 2] < .05), (P[:, 1] < .74) & (P[:, 2] < .05) & (P[:, 0] > .2), P[:, 2] < -.42, P[:, 2] < -.05], ['head', 'neck', 'faR', 'fcR', 'fbR', 'bbR', 'baR', 'hips', 'spine'], 'chest')
f_len = lambda P, N: np.where(hd(P), lerp(.062, .17, smooth(.36, -.12, hq(P)[:, 2])), np.where(arm(P), lerp(.10, .22, smooth(.30, .60, P[:, 1])), np.clip((P[:, 1] - .03) / 1.25, .05, .36)))      # no blade reaches through the floor
pelt(K, (0, .1, -1.1), (1.6, 2.3, 1.5), lambda P, N: f_keep(P, N) & ~hd(P), lambda P, N: np.where(hd(P)[:, None], V(.25, -.35, -1.), V(0, -1, .05)) + N * np.where(arm(P), -.10, .08)[:, None], f_len, lambda P, N: np.where(hd(P), f_len(P, N) * .30, .072), f_bone, lambda P, N: np.where(hd(P) & (hq(P)[:, 2] > -.02) & ~dusted(P), 'furs', 'furl'), lift=.10, width=.095, sag=.08, n0=240000)
pelt(K, (0, 1.05, .50), (.46, 2.05, 1.50), lambda P, N: f_keep(P, N) & hd(P), lambda P, N: np.where(hd(P)[:, None], V(.30, -.10, -1.), V(0, -1, .05)) + N * np.where(arm(P), -.10, .08)[:, None], f_len, lambda P, N: np.where(hd(P), np.clip(f_len(P, N) * .17, .0155, .03), .060), f_bone, lambda P, N: np.where(hd(P) & (hq(P)[:, 2] > -.02) & ~dusted(P), 'furs', 'furl'), lift=.07, width=.17, sag=.03, m=3, n0=500000, name='face')
for i in range(46):      # round locks beside the face, from the cheek and the neck into the beard
    y = rg.uniform(1.42, 2.02); z = rg.uniform(.48, .74); p, n = K.rays(V(0, 1.62, z), V(1, (y - 1.62) * 2.2, .25), .8); p, n = p[0], n[0]; l = rg.uniform(.26, .46); K.rope(line([p - n * .02, p + n * .05 + V(0, -.03, .03), p + n * .07 + V(.01, -l * .55, .07), p + n * .03 + V(.0, -l, .06)], 10), [.012, .026, .021, .001], 'lock', f_bone(p[None], n[None])[0], seg=7, up=n, flat=.8, mirror=True)
A0, A1 = V(*AR[0]), V(*AR[1]); ax = unit(A1 - A0); s1 = unit(np.cross(ax, V(0, 0, 1))); s2 = np.cross(ax, s1)
for i in range(110):      # the root of the raised arm comes out of the shoulder: it wears the same coat, hanging down as the arm stands
    a = TAU * i * .618; o = s1 * np.cos(a) + s2 * np.sin(a); p = A0 + ax * lerp(-.16, .48, i / 109.) + o * .335; d = unit(DN['faR'] + o * .30); l = rg.uniform(.22, .36); K.rope(line([p - o * .03, p + d * l * .3 + o * .05, p + d * l * .7 + o * .05, p + d * l], 8), [.014, .030, .022, .001], 'lock', 'faR', seg=5, up=o, flat=.6, mirror=False)
for i in range(150):      # long hanging locks that run out into icicles: under the arms, along flanks and belly
    q = i / 150.; pick = i % 5; c_, a = ((V(.96, rg.uniform(.75, 1.60), .20), rg.uniform(-2.2, 2.2)), (V(1.08, rg.uniform(.60, 1.05), .42), rg.uniform(-3, 3)), (V(0, rg.uniform(1.0, 1.45), -.05), rg.uniform(.4, 2.6)), (V(0, rg.uniform(.85, 1.2), -.40), rg.uniform(.6, 3.0)), (V(.62, rg.uniform(1.45, 1.8), .06), rg.uniform(-.4, 2.8)))[pick]; p, n = K.rays(c_, V(np.sin(a), 0, np.cos(a)), .9); p, n = p[0], n[0]; l = rg.uniform(.34, .62) * (1.15 if pick in (2, 3) else 1); l = min(l, p[1] - .10)
    if l < .12: continue
    bn = f_bone(p[None], n[None])[0]; ar_ = bn in DN
    if ar_ and i % 2: q_ = DN[bn]; K.rope(line([p - n * .02, p + n * .04 + q_ * .06, p + n * .05 + q_ * l * .45, p + n * .03 + q_ * l * .85], 9), [.022, .034, .028, .002], 'lock', bn, seg=5, up=n, flat=.6, mirror=False)
    M_ = V(-1, 1, 1) if ar_ else V(1, 1, 1); bn = bn[:-1] + 'L' if ar_ else bn; p, n = p * M_, n * M_; K.rope(line([p - n * .02, p + n * .055 + V(0, -.06, 0), p + n * .075 + V(0, -l * .55, .02), p + n * .05 + V(0, -l, .01)], 9), [.022, .034, .028, .002], 'lock', bn, seg=5, up=n, flat=.6, mirror=not ar_)
# ================================================================ lit windows in the rock
S.tex('hut', 128, 96, lambda t, x: (lambda w, br: (mix(mix(np.broadcast_to(hexc('#2c2658'), (*t.shape, 3)), hexc('#ffd878'), w), hexc('#4a3040'), br * w), (np.hypot(x, np.minimum(0, t - .42) * 2.2) < .92).astype(float), mix(np.zeros((*t.shape, 3)), hexc('#ffb850') * 1.1, w * (1 - br))))((np.hypot(x, np.minimum(0, t - .46) * 2.4) < .66) * (t < .90) * 1., np.maximum(np.abs(x) < .07, np.abs(t - .55) < .035) * 1.), blend=False); S.tex('lit', 128, 128, halo('#ffd890', '#ff9a40', .7, .40))
for i, j, s in ((25, 60, .050), (26, 65, .042), (23, 34, .046)): p, n = G_[i, j], unit(N_[i, j] * V(1, .25, 1) + V(0, 0, .5)); S.card('hut', p + n * .030, s, 'chest', face=n, sq=.8); S.card('lit', p + n * .045, s * 2.6, 'chest', face=n)
# ================================================================ the avalanche that never falls: over the raised right-hand side of the picture
S.tex('ava', 1024, 512, torn(['#ffffff', '#f1f6ff', '#c9d9ff', '#93a4f2', '#6f66d8'], 9.4, .70, .08), blend=False); B('veil0', 'chest', V(1.25, 3.3, .1))
tn('blk', ['#8fa2ea', '#d5e0ff', '#ffffff', '#ffffff'], rough=.85); AC = line([V(.35, 3.52, -.50), V(.90, 3.98, -.25), V(1.55, 4.02, .02), V(2.15, 3.50, .20)], 40)
tn('wav', ['#1d5fae', '#3fb6e2', '#a8efff'], glow=(.10, .30), rough=.25)
WP = [V(*q) for q in ((.42, 3.34, -.46), (.56, 3.66, -.38), (.92, 3.96, -.22), (1.42, 4.10, -.04), (1.90, 3.94, .12), (2.16, 3.62, .22), (2.08, 3.36, .26))]; WR = [.05, .21, .33, .37, .30, .18, .015]; WT = unit3(np.gradient(np.array(WP), axis=0)); RN = []      # one rising wave of ice that breaks over the fist: seven sections, few large faces
for k in range(7): sd = unit(np.cross(WT[k], V(-.35, .15, 1.))); fw = np.cross(sd, WT[k]); RN.append([WP[k] + (sd * np.cos(a) * (.62 if np.cos(a) < 0 else 1.) + fw * np.sin(a) * .80) * WR[k] * (1 + .16 * np.sin(k * 2.7 + q * 4.1)) for q, a in enumerate(np.arange(5) / 5 * TAU + .30 * np.sin(k * 1.9))])
TR = [t_ for k in range(6) for q in range(5) for t_ in ((RN[k][q], RN[k][(q + 1) % 5], RN[k + 1][q]), (RN[k][(q + 1) % 5], RN[k + 1][(q + 1) % 5], RN[k + 1][q]))]
for nme in ('wav', 'blk'):
    vv, tt = [], []
    for k, t_ in enumerate(TR):
        c_ = np.mean(t_, 0); n = unit(np.cross(t_[1] - t_[0], t_[2] - t_[0])); kk = int(np.argmin([np.linalg.norm(c_ - (WP[z] + WP[z + 1]) / 2) for z in range(6)])); t_ = t_ if n @ (c_ - (WP[kk] + WP[kk + 1]) / 2) > 0 else t_[::-1]; n = unit(np.cross(t_[1] - t_[0], t_[2] - t_[0]))
        if (n[1] > .45) == (nme == 'blk'): vv += list(t_); tt += [float(np.clip((q[1] - 3.35) / .85, 0, .99)) for q in t_]
    K.parts.append(((np.array(vv), np.arange(len(vv)).reshape(-1, 3), np.c_[np.array(tt) + 2 * K.T(nme), np.zeros(len(vv))]), 8, 'veil0', False))
for i, (x_, y_, z_, l) in enumerate(((2.30, 3.40, .30, .17), (2.18, 3.18, .22, .11), (2.42, 3.60, .16, .09))): d = unit(V(.5, -.8, .2 * i - .1)); K.crystal(V(x_, y_, z_), d, l, l * .34, 'wav', 'veil0', mirror=False, twist=i, sides=5)      # and the last drops of its crest
S.tex('pow', 768, 512, comb(['#ffffff', '#f1f6ff', '#d5e0ff', '#b4c4fa'], 9.4, .25, .07, n=4), blend=False)
for i in range(20):      # powder that streams off them to one side
    u = i / 19.; p = AC[int(u * 39)] + V(*rg.normal(0, .06, 3)); l = rg.uniform(.45, .85); S.ribbon('pow', line([p, p + V(-.20 * l, .10, -.12), p + V(-.60 * l, .20 + .1 * np.sin(i), -.22), p + V(-1.05 * l, .16, -.30)], 12), unit(V(.2, 1, .5 * np.sin(i * 2.))), [.015, .055, .085, .06], 'veil0', n=5, cup=.35, wave=.14, ph=i)
def skin(A, N, q, P): q = hq(P); f = smooth(.12, .20, q[:, 2]) * hd(P); return f, mix(np.broadcast_to(hexc('#5a59ae'), (len(P), 3)), hexc('#a9b6f0'), smooth(.45, .75, noise3(P, 9., 3)) * smooth(-.10, .10, q[:, 1])), .0
def oldsnow(A, N, q, P): q = hq(P); d = onsnow(q); n_ = noise3(P, 7., 4) - .5; lay = np.sin(q[:, 1] * 95 + 9 * n_); return smooth(.070, .058, d + .05 * n_), mix(mix(np.broadcast_to(hexc('#f3f7ff'), (len(P), 3)), hexc('#aebdf4'), smooth(.1, -.7, N[:, 1])), hexc('#c6d3fb'), .5 * smooth(.3, .9, lay)), .03
def socket(A, N, q, P): q = hq(P); X = np.c_[np.abs(q[:, 0]), q[:, 1:]]; return smooth(.100, .072, np.linalg.norm((X - V(.128, .022, .170)) * V(1, 1.15, .8), axis=1)) * smooth(.052, .066, onsnow(q)), '#17164a', .0
def nosepad(A, N, q, P): q = hq(P); return smooth(1.15, .9, np.linalg.norm((q - V(0, -.048, .44)) / V(.072, .045, .055), axis=1)), '#1f1b4c', .0
def fist(A, N, q, P): return smooth(.60, .50, A[:, 1]) * smooth(.66, .74, A[:, 0]), mix(mix(np.broadcast_to(hexc('#2b2858'), (len(P), 3)), hexc('#12102e'), .9 * cracks(P, .045, 5, .5, .09)[0]), hexc('#7f93d8'), .7 * smooth(.55, .85, noise3(P, 13., 3)) * smooth(.62, .74, A[:, 2])), .0
K.coat('#e9f0ff', '#d4e0ff', '#aab8f0', 'fur', .05, .6, tone=.10, gap=.2, nose='#2a2560', mouthc='#1c1846', marks=[skin, nosepad, fist, oldsnow, socket])
K.extra = dict(lid='#5a56a0')
from wonder import wonder
wonder(K, trace='frost', power=(1.2, 3.5, .1), reach=.50)
from solid import solid; solid(K)
from fairykit import follow; follow(K)      # feathers, fur and scales bend with the skin
K.nz = .5; K.joint = .09; K.save(res=.0110, tris=18000)
