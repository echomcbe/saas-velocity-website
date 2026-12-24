"""ELECTRIC 6. VESPADYNE, the noon shift.
Power: her abdomen, a drop of clear amber with noon itself inside, a small white sun that hums. A single bolt runs from the sun down the axis to the sting and stands there as a blue flame: Too Hot For Anyone sends all of noon down that line.
One idea: she flew into the worst hour of the desert and brought it home. She carries the heat in glass and gives back cool air with four blades of blue light.
Impossible body: the long drop is empty but for the sun; one sees through it. The wings have no skin, they are four strokes of cold light with one white edge.
The ring: a crown of straight amber shutters stands round the drop, open to the sun like the rays of a drawing.
Differs from the class: the smallest and thinnest outline, all diagonal, thin waist, four long straight blades; the only one that carries heat, and the only glass.
Motif: the drop and the blade, big (abdomen, wings), medium (shutters), small (eyes, feelers). 60 amber, 30 violet black, 10 cobalt light."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_06'); GLOW = '#e89a1c'; F = Volt(K); g = np.random.default_rng(6); K.lift = .20
H = .50
leg = lambda x, z, k1, a, t: [(x, .845, z), k1, a, t]
K.bug(head=((0, .945, .470), (.118, .108, .082), -6), thorax=((0, .925, .230), (.098, .100, .135), -6), abdomen=[((0, .925, .062), (.016, .016, .060), 0), ((0, .918, -.035), (.042, .040, .030), 0)],
      legs=[leg(.050, .300, (.120, .790, .330), (.095, .800, .190), (.070, .775, .050)), leg(.055, .225, (.150, .800, .160), (.130, .770, -.060), (.105, .740, -.240)), leg(.050, .150, (.165, .850, .060), (.170, .800, -.200), (.150, .750, -.470))], legr=(.0145, .0105, .0068, .0028), H=H, neck=.030, k=.012)
b, B = K.b, K.b.bone; h = K.h
b.ell('head', h(0, -.12, .04), V(.105, .150, .110) * H, .05 * H); b.ell('head', h(0, -.235, .085), V(.062, .060, .060) * H, .04 * H); b.ell('head', h(0, -.04, .075), V(.080, .170, .085) * H, .05 * H)        # no bridge and no nose: two huge eyes nearly meet, a small smooth chin under them
b.ell('chest', V(0, .985, .235), V(.055, .040, .095), .03); K.freeze()
# facet eyes: deep dark glass, a few thousand small windows, and the dark spot that always looks at you
EC, ES = h(.140, .020, .070), V(.112, .180, .140) * H; EG = unit(V(.40, -.02, .92))
def cells(x, y, s):   # honeycomb after fairy_03: distance to the wall of the cell (0..1) and a chance number for every cell
    r3 = 3 ** .5; X, Y_ = x / s, y / s; a = np.stack([X % 1 - .5, Y_ % r3 - r3 / 2]); b_ = np.stack([(X - .5) % 1 - .5, (Y_ - r3 / 2) % r3 - r3 / 2]); z = (a ** 2).sum(0) < (b_ ** 2).sum(0); q_ = np.where(z[None], a, b_); q = np.abs(q_); f = np.modf(np.abs(np.sin(np.round((X - q_[0]) * 2) * 12.9898 + np.round((Y_ - q_[1]) * 2 / r3) * 78.233) * 43758.5453))[0]; return 1 - 2 * np.maximum(q[0] * .5 + q[1] * r3 / 2, q[0]), f
def p_facet(p, t, x, P, N):   # storm blue above, noon gathered at the foot
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = unit3((A - EC) / ES); O = unit(V(.80, .0, .60)); R1 = unit(np.cross(V(0, 1, 0), O)); k_ = 1 / (1 + np.clip(d @ O, -.6, 1)); X, Y_ = d @ R1 * k_, d[:, 1] * k_; cw, cf = cells(X, Y_, .098)
    low = np.clip(.46 - .60 * d[:, 1], 0, 1); c = ramp(['#070a22', '#10205c', '#2350b8', '#5a5a9a', '#e0922a', '#ffe08a'], low); sh = np.exp(-((1 - d @ unit(V(.35, .55, .76))) / .16) ** 2); c = mix(c, hexc('#6fc4ff'), np.clip(.70 * sh * (.35 + .9 * cf), 0, 1)); c = c * (.62 + .85 * cf)[:, None]; c = c * (1 - .86 * smooth(.26, .08, cw))[:, None]; c = mix(c, hexc('#ffeab0'), .30 * smooth(.55, .95, cw) * low ** 1.5)
    look = d @ EG; pu = smooth(.80, .97, look); c = mix(c, hexc('#05061a'), pu * .80); return c, .0011 * smooth(.0, .5, cw), 0 * t + .18, c * (.10 + .75 * low ** 2 + .25 * sh)[:, None] * (1 - .8 * pu)[:, None]
F.fn('facet', p_facet); K.ball(EC, 1., 'facet', 'head', True, sq=tuple(ES))
# ------------------------------------------------------------ the drop of amber
B('tail2', 'tail1', V(0, .900, -.300)); B('tail3', 'tail2', V(0, .850, -.700)); AX = even(catmull([V(0, .918, -.040), V(0, .925, -.170), V(0, .915, -.360), V(0, .880, -.560), V(0, .840, -.770)], 200), 60); T_, B_, N_ = frames(AX, (0, 1, 0)); uu = np.linspace(0, 1, 60); RD = PchipInterpolator([0, .05, .16, .34, .55, .78, .93, 1], [.030, .066, .122, .152, .128, .066, .022, .004])
def drop(k=1., lo=0., hi=1., n=56, m=41): t = np.linspace(lo, hi, n); C = np.stack([np.interp(t, uu, AX[:, i]) for i in range(3)], 1); N = np.stack([np.interp(t, uu, N_[:, i]) for i in range(3)], 1); a = np.linspace(0, 2 * np.pi, m); return C[:, None] + (V(1, 0, 0)[None, None] * np.sin(a)[None, :, None] + N[:, None] * np.cos(a)[None, :, None]) * (RD(t) * k)[:, None, None], t, a
BD = [.040, .520, .690, .845]     # where the dark hoops lie
def amber(u, v):
    a = np.abs(((u + .5) % 1) - .5) * 2; sad = .034 * smooth(.75, .0, a) ** 1.3; d = np.min([np.abs(v - q - sad * .9) - (.010 + sad) for q in BD], 0); dark = smooth(.004, -.004, d); rim = smooth(.016, .002, np.abs(d - .004)); c = ramp(['#f08a14', '#ffa21c', '#f07c0c', '#c94a06', '#6a1c06'], np.clip(v * 1.05, 0, 1)); sh = np.exp(-((u - .12) / .018) ** 2) * .55 + np.exp(-((u - .84) / .010) ** 2) * .4
    c = mix(c, hexc('#fff4d4'), sh * (1 - dark) * smooth(.95, .5, v)); al = .26 + .48 * smooth(.48, 1., v) + .16 * smooth(.14, .02, v) + .40 * sh; al = np.maximum(al, np.maximum(dark, rim * .55)); c = mix(c, hexc('#ffc870'), rim * (1 - dark) * .7); c = mix(c, np.tile(hexc('#1c1026'), (len(u), 1)), dark); e = c * (.46 * (1 - dark) + .10 * rim)[:, None]; return c, e, al
F.glass('amber', amber, 1024, .28); G, t, a = drop(hi=.945); F.pane('amber', G, np.stack(np.meshgrid(t, a / (2 * np.pi), indexing='ij')[::-1], -1), 'tail1')
# noon: a small white sun, its breath, and the line of light to the sting
SUN = AX[int(.37 * 59)]; SR = .078; F.fn('sun', lambda p, t, x, P, N: (np.tile(hexc('#fffaf0'), (len(t), 1)), 0 * t, 0 * t + .9, np.tile(hexc('#fff6e0'), (len(t), 1)))); K.ball(SUN, SR, 'sun', 'tail1', False)
def corona(u, v):
    x, y = u * 2 - 1, v * 2 - 1; r = np.hypot(x, y); th = np.arctan2(y, x); ray = np.maximum(np.cos(th * 8), 0) ** 10 * smooth(.95, .35, r); a_ = np.clip(np.exp(-((r - .42) / .13) ** 2 * (r > .42)) * .75 + ray * .75, 0, 1) * smooth(1., .86, r); c = mix(np.tile(hexc('#ff9a1e'), (len(u), 1)), hexc('#fff0b8'), np.clip(a_ * 1.05, 0, 1) ** 1.6); return c, c, a_
F.glass('corona', corona, 384); q_ = np.linspace(-1, 1, 3)
for e1, e2 in ((V(1, 0, 0), V(0, 1, 0)), (V(0, 0, 1), V(0, 1, 0)), (V(1, 0, 0), V(0, 0, 1))): F.pane('corona', SUN + (e1[None, None] * q_[None, :, None] + e2[None, None] * q_[:, None, None]) * .185, None, 'tail1')
F.bolt(SUN + T_[20] * SR * .8, AX[-1], .0050, 'tail1', forks=2, amp=.05, seed=4, fork=.22, thin=.9, deep=0)
def plasma(u, v): x = np.abs(u * 2 - 1); n = noise3(np.stack([u * 3, v * 2.2, 0 * u], 1), 2., 3) - .5; w = (.70 * (1 - v) ** .65 + .02) * smooth(0, .10, v) ** .6; d = x / w + .5 * n * v; c = ramp(['#f4fbff', '#9fd8ff', '#3f8cff', '#2a4be0'], np.clip(.75 * d + .35 * v, 0, 1)); return c, c, smooth(1.05, .25, d) * smooth(1, .7, v)
F.glass('plasma', plasma, 384); e = T_[-1]; F.ribbon('plasma', AX[-1] + e * np.linspace(-.05, .36, 14)[:, None] + V(0, -1, 0) * (np.linspace(0, 1, 14) ** 2 * .03)[:, None], .062, 'tail1', cross=2); F.tube(AX[-1] + e * np.linspace(-.075, .24, 12)[:, None], [.0005, .0145, .0150, .013, .009, .001], 'vcore', 'tail1', seg=10, m=14)      # the light closes the end of the glass, so that its open rim never shows
# ------------------------------------------------------------ the shutters: her ring
K.pal('shut', ['#5a2408', '#d87a12', '#ffb52e', '#ffe6a6'], rim='#fff0c0', rimw=.12, glow=(.02, .30), rough=.5); K.pal('hoop', ['#170d20', '#2a1836'], rough=.5)
j = int(.10 * 59); O, ax = AX[j], T_[j]; B('ring1', 'tail1', O); NN = 13
for i in range(NN): a = 2 * np.pi * (i + .5) / NN; o = V(1, 0, 0) * np.sin(a) + N_[j] * np.cos(a); d = unit(o * .92 + ax * .40); K.leaf(O + o * (RD(.10) + .004), d, unit(o * .40 - ax * .92), .185, .030, 'shut', 'ring1', 'blade', bend=-.10, fold=.30, mirror=False, thick=.005, m=9)
F.tube([O + (V(1, 0, 0) * np.sin(a) + N_[j] * np.cos(a)) * (RD(.10) + .006) for a in np.linspace(0, 2 * np.pi, 30)], [.010, .010], 'hoop', 'ring1', seg=8, m=40, cap=False)
# ------------------------------------------------------------ four blades of blue light
def blade(u, v):   # u: 0 leading edge .. 1 trailing edge, v: root to tip. Fire that streams from the edge back and out
    f1 = noise3(np.stack([u * 2.6 - v * 1.2, v * 9 - u * 5.5, 0 * u], 1), 1., 3) - .5; f2 = noise3(np.stack([u * 5 + 7, v * 22 - u * 13, 0 * u], 1), 1., 2) - .5; w = np.clip(.62 + .85 * f1 + .30 * f2, .15, 1.) * lerp(.80, 1., v); d = u / w; lead = np.exp(-(u / .055) ** 2); tongue = np.exp(-(((f1 + .35 * f2) / .045) ** 2)) * smooth(1.05, .4, d); c = ramp(['#ffffff', '#b8e4ff', '#3f94ff', '#1f46f0', '#4a1fc8'], np.clip(d * .95 + .15 * f2 - .25 * tongue, 0, 1)); a = np.clip(lead + (.92 * smooth(1.05, .35, d)) * lerp(1., .55, v ** 2) + .25 * tongue, 0, 1); haze = smooth(.70, 1.0, v + .30 * f1); a = a * (1 - haze) * smooth(0, .05, v); return c, c * (.75 + .25 * lead)[:, None], a
F.glass('blade', blade, 1024)
def wing(n, root, d, back, L_, w, bow):
    d = unit(V(*d)); K.pair(n + 'a', 'chest', root);   # insect wing: one stiff blade, it turns only at the root
    bk = unit(V(*back) - d * (V(*back) @ d)); nr = np.cross(d, bk); t = np.linspace(0, 1, 40); W = PchipInterpolator([0, .10, .35, .68, .90, 1], [.12, .34, .80, 1., .55, .02])(t) * w; C = V(*root) + d * (t * L_)[:, None] - bk * (bow * L_ * np.sin(np.pi * t) * .5)[:, None] + bk * (bow * L_ * t ** 3)[:, None]; X = np.linspace(0, 1, 7)
    G = C[:, None] + bk[None, None] * (W[:, None] * X[None])[..., None] + nr[None, None] * (.10 * W[:, None] * np.sin(np.pi * X)[None])[..., None]; U = np.stack(np.meshgrid(t, X, indexing='ij')[::-1], -1); k = 18; F.pane('blade', G[:k + 1], U[:k + 1], n + 'aR', True); F.pane('blade', G[k:], U[k:], n + 'aR', True); F.tube(C[:k + 1], .0062 * (1 - .4 * t[:k + 1]), 'vcore', n + 'aR', seg=6, raw=True, mirror=True, t=(.1, .3)); F.tube(C[k:], .0062 * (1 - .4 * t[k:]) * smooth(1, .9, t[k:]) + .0005, 'vcore', n + 'aR', seg=6, raw=True, mirror=True, t=(.3, .8)); F.ribbon('halo', C[3:30], .040, n + 'aR', cross=1, mirror=True)
wing('w', (.040, .990, .290), (.66, .74, .22), (.0, -.3, -1), 1.10, .185, .10); wing('v', (.046, .975, .190), (.80, .34, -.40), (-.3, -.5, -1), .90, .155, .10)
# ------------------------------------------------------------ collar, feelers, jaws
def p_fluff(p, t, x, P, N): c = ramp(['#7a3a12', '#e08a2a', '#ffc676', '#fff0cc'], np.clip(t * 1.15 + .15 * (noise3(P, 20., 2) - .5), 0, 1)); return c * (1 - .15 * (.5 + .5 * np.sin(x * 40)))[:, None], 0 * t, 0 * t + .85, 0 * c
F.fn('fluff', p_fluff)
for r_, (z, l, w, lf) in enumerate(((.300, .085, .020, .5), (.335, .080, .020, .8), (.365, .070, .018, 1.1))):
    for i in range(11): a = np.pi * (i + .5 * (r_ % 2)) / 10.5; o = V(np.sin(a), np.cos(a), 0); p, n = K.hit(V(0, .93, z), o, .3); d = unit(V(0, 0, -1) + n * lf); F.tube([p - n * .01, p + d * l * .4 + n * .006, p + d * l * .8, p + d * l + n * .004], [w * .7, w, w * .6, .001], 'fluff', 'chest', seg=6, m=8, mirror=a > .05, up=n, flat=.5)
K.pal('feel', ['#1c1026', '#3a1c34', '#e08a2a', '#bfe6ff'], glow=(0, .8), rough=.5); K.pair('fe', 'head', h(.055, .135, .16)); K.hard2([h(.055, .120, .150), h(.110, .290, .230), h(.200, .400, .180), h(.330, .500, -.060), h(.430, .500, -.380)], [.0070, .0056, .0054, .0046, .0018], 'feel', 'feR', n=26, seg=8)
K.pal('jaw', ['#2a1420', '#6a2e14', '#ffb52e'], rough=.45); K.hard2([h(.040, -.225, .110), h(.052, -.268, .130), h(.030, -.296, .140), h(.004, -.300, .142)], [.0075, .0068, .0045, .0008], 'jaw', 'jaw', n=14, seg=8)
# ------------------------------------------------------------ skin: violet black velvet, apricot mask, a small sun on the brow
K.coat('#1c1028', '#2a1838', '#3a1f3a', 'fur', .018, .5, marks=[K.m_region('#e8922a', (0, 1.0, .245), (.030, .06, .12), .3), K.m_region('#e8922a', (.10, .90, .215), (.05, .022, .10), .3), K.m_head('#fff2cc', (0, .165, .175), (.018, .018, .05), .2, .9), K.m_head('#ffd98a', (.034, .128, .19), (.011, .011, .05), .2, .8)], legs='#2a1838', tone=.18, gap=.35, mouthc='#2a0c14')
K.pose = {'chest': [-.62, .06, .06], 'head': [.50, .30, .06], 'tail0': [-.10, 0, 0], 'tail1': [-.06, 0, 0], 'l0aR': [0, 0, 0]}
wonder(K, trace='sparks', power=tuple(AX[-1] + e * .10), reach=.22)
F.save(res=.0045, tris=60000)
