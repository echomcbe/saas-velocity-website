"""EARTH 12. BOULDEROO, the Champion of the Red Dust. A real leaping kangaroo, long and low; from the elbow on its forearms have grown into two geodes.
ONE IDEA: a kangaroo whose fists are two split boulders with amethyst and gold inside, one heavy beside its knee, one raised beside its head for the punch.
Power: the geodes (Boulder Jab, One-Two Rocks, Third Round). The pouch glows faintly.
Outline: one low forward line from ears to the end of the thick tail, mighty haunches, small deep chest, two rocks on a diagonal.
Terracotta to violet fur, cream muzzle and breast, grey rose rock, gold and violet light. Brave and merry."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
from scipy.spatial import HalfspaceIntersection, ConvexHull
GLOW = '#ffc060'; H = .66
K = Rock('earth_12'); K.shade = (.60, .40, .52); b = K.b; B = b.bone
eyes_with(iris=(.02, -.04, .80), pupil=(.48, .54), edge=.065, glint=.70, wet=.08)
# ================================================================ body: low and long, deep small chest, heavy haunches, thick tail
K.S, K.L, K.H = 1.3, .5, H; K.hc = V(0, 1.565, .625); hc = K.hc; h = K.h; N_ = [V(0, 1.27, .39), V(0, 1.43, .49)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .86, -.22]); B('spine', 'hips', [0, .97, -.02]); B('chest', 'spine', [0, 1.10, .20]); B('neck', 'chest', N_[0]); B('head', 'neck', h(0, -.08, -.12)); B('jaw', 'head', h(0, -.11, .02))
T = K.tail = [V(0, .84, -.40), V(0, .60, -.70), V(0, .37, -1.00), V(0, .21, -1.32), V(0, .15, -1.66), V(0, .20, -1.97)]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
b.ell('hips', [0, .87, -.20], [.225, .255, .295], .10, rot(18)); b.cap('spine', [0, .90, -.12], [0, 1.08, .16], .215, .185, .12); b.ell('chest', [0, 1.09, .23], [.185, .225, .205], .09, rot(28)); b.ell('chest', [0, 1.20, .22], [.150, .120, .150], .08)
b.chain(['neck', 'neck', 'head'], [V(0, 1.18, .27)] + N_ + [h(0, -.03, -.07)], [.150, .112, .096, .092], .08)
b.chain([f'tail{i}' for i in range(5)], T, [.245, .205, .165, .125, .088, .035], .09)
L_ = [V(.180, .86, -.20), V(.285, .56, .17), V(.260, .185, -.23), V(.270, .062, .10)]; A_ = [V(.180, 1.155, .280), V(.315, .885, .265), V(.320, .875, .525)]
for n, P, par in (('b', L_, 'hips'), ('f', A_, 'chest')): K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2])
b.ell('baR', lerp(L_[0], L_[1], .38) + V(.015, .01, -.02), [.170, .310, .250], .08, align(L_[1] - L_[0], (0, 1, 0))); b.cap('baR', L_[0], L_[1], .160, .098, .07); b.ell('bbR', lerp(L_[1], L_[2], .28) + V(0, -.01, -.02), [.086, .185, .105], .05, align(L_[2] - L_[1])); b.cap('bbR', L_[1], L_[2], .098, .056, .04); b.ell('bcR', L_[2] + V(0, 0, -.012), [.060, .066, .064], .02)
b.cap('bcR', L_[2] + V(0, -.04, .01), L_[3] + V(0, 0, .01), .062, .070, .03); b.cap('bcR', L_[3] + V(0, 0, 0), L_[3] + V(.004, -.012, .22), .082, .060, .03)
for x, z, r in ((-.024, .450, .043), (.058, .385, .034)): b.cap('bcR', L_[3] + V(x * .4, -.012, .15), V(L_[3][0] + x, r * 1.0, z), r * 1.25, r, .012); K.claws.append(('bcR', V(L_[3][0] + x, r * .9, z + r * .7), V(x * .5, -.10, 1), .95 * r / .032))
b.ell('faR', A_[0] + V(.018, -.03, 0), [.108, .140, .128], .06); b.cap('faR', A_[0], A_[1], .112, .078, .06); b.cap('fbR', A_[1], lerp(A_[1], A_[2], .75), .082, .078, .03)
# ---------------------------------------------------------------- head: broad soft muzzle
c_, e_ = K._c, K._e
e_('head', (0, .025, -.035), (.166, .160, .180), .06); e_('head', (.086, -.048, .030), (.084, .100, .120), .06); c_('head', (0, .005, .07), (0, -.040, .27), .130, .106, .07); e_('head', (0, -.048, .285), (.130, .094, .086), .05); e_('head', (.058, -.082, .262), (.078, .062, .078), .045)
c_('head', (.085, .092, -.02), (.052, .068, .17), .034, .022, .035); c_('head', (0, .10, .02), (0, .040, .24), .050, .046, .06)
e_('jaw', (0, -.128, .060), (.098, .058, .140), .05); c_('jaw', (0, -.134, .12), (0, -.128, .228), .068, .052, .04)
K.nz = .45; K.nos = []; K.mouth(-.108, .22, .36, .0009, .066, 0., bow=-.004)
b.cut('head', h(.032, -.010, .366), V(.014, .009, .018) * H, .008 * H, rot(-10, 35, 30)); b.cut('head', h(0, -.082, .372), V(.0045, .026, .016) * H, .008 * H)
K.freeze(); ED = unit(V(.52, .08, .85)); p, n = K.hit(h(0, .042, .060), ED, .5); EO = (p - hc) / H
RE = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.082, .068, .028) * H, .012 * H, RE); b.ell('head', h(*(EO - ED * .040)), V(.078, .066, .048) * H, .008 * H, RE)
EYES['champ'] = [(-1.02, -.06), (-.76, .36), (-.30, .58), (.24, .60), (.74, .42), (1.04, .02), (.80, -.36), (.28, -.56), (-.32, -.56), (-.80, -.38)]
K.look('champ', at=tuple(EO - ED * .001), look=tuple(ED), size=.104, top='#2a0e04', low='#ffb040', tilt=0, lid=.015, glow=.22, lash='#2a0f1c', pupil='#0c0508')
ET = (.300, .660, -.200)
K.ear((.092, .140, -.060), ET, .128, face=(.35, .05, 1), mid=.055)
K.freeze()
# ================================================================ colours: one rule for skin and fur
TERRA = ['#8a2c1a', '#c24a28', '#e86e3c', '#ffa068']; ROSE = ['#6a2048', '#9c3462', '#c85878', '#ee8a90']; VIOL = ['#2a1248', '#4e2670', '#7c4496', '#b074bc']; CRM = ['#d89c78', '#f4cca4', '#ffe8cc', '#fff6e8']
def zone(P):
    """0 terracotta, 1 rose, 2 violet, 3 cream; and the same as a smooth colour number."""
    w = noise3(P * V(1, 2.0, 1), 3.0, 3) - .5; x = np.abs(P[:, 0]); q = (P - hc) / H; y = P[:, 1]; z = P[:, 2]
    v = smooth(.22, .40, z + .12 * w) * smooth(.24, .12, y) + .55 * smooth(-1.45, -1.95, z + .35 * w) + .6 * smooth(1.90, 2.06, y + .1 * w) * (z < .55)
    head = (y > hc[1] - .14) & (z > hc[2] - .14)
    body = ~head & (x + .05 * w < .075 + .045 * smooth(1.2, .9, y)) & (z > .10 + .25 * smooth(.95, .75, y) - .1) & (y > .66) & (y < 1.46)
    muz = head & (((q[:, 1] + .05 * w < -.060) & (q[:, 2] > -.02)) | ((q[:, 2] > .23 + .05 * w) & (q[:, 1] < -.040)))
    return np.clip(v, 0, 1), body | muz
THIGH = lerp(L_[0], L_[1], .36)
def deep(P, N):      # where the fur is dark: along the spine and over the thighs
    sp = smooth(.25, .85, N[:, 1]) * smooth(.22, .08, np.abs(P[:, 0])) * smooth(.34, .10, P[:, 2]); th = smooth(.34, .20, np.linalg.norm((np.c_[np.abs(P[:, 0]), P[:, 1:]] - THIGH) * V(1, .9, 1), axis=1)) * smooth(.0, .5, np.abs(N[:, 0]) + .5 * N[:, 1]); return np.maximum(sp, th * .85)
def coatpal(P, N):
    v, cr = zone(P); r = (noise3(P * V(1, 3, 1), 6., 2) - .5) * .5
    dk = deep(P, N); fk = (dk > .35) & (noise3(P, 31., 2) > .66); return np.where(cr, 'cream', np.where(fk, 'freck', np.where(v + r > .66, 'viol', np.where(v + r > .26, 'rose', np.where(dk + r * .6 > .48, 'deep', 'terra')))))
for nm, cs, rib in (('terra', TERRA[1:], None), ('rose', ROSE[1:], None), ('viol', VIOL[1:], None), ('cream', CRM[1:], None)): K.pal(nm, [cs[0], cs[0], cs[1]], rough=.95)
K.pal('deep', ['#6c2016', '#74241a', '#96321e'], rough=.95); K.pal('freck', ['#7a34b8', '#9a48d8', '#d8a0ff'], rough=.35)
def inhead(P): return (P[:, 1] > hc[1] - .15) & (P[:, 2] > hc[2] - .15)
def eyefar(P): d = np.c_[np.abs(P[:, 0]), P[:, 1:]] - h(*EO); return np.hypot((d @ RE[:, 0]) / (.125 * H), (d @ RE[:, 1]) / (.095 * H)) + 9 * ((d @ ED) < -.09 * H)
def flow(P, N):
    leg = smooth(.72, .50, P[:, 1]) * (P[:, 2] > -.45); tail = smooth(-.35, -.60, P[:, 2]); d = np.c_[N[:, 0] * .2, np.full(len(P), -.45), np.full(len(P), -1.)]; d = lerp(d, np.array([0, -1., -.25]), leg[:, None]); return lerp(d, np.array([0, -.40, -1.]), tail[:, None])
def keepb(P, N):
    bib = (np.abs(P[:, 0]) < .17) & (P[:, 2] > .20) & (P[:, 1] > .80)
    return ~inhead(P) & ~zone(P)[1] & ~bib & (np.linalg.norm(P - A_[2], axis=1) > .13) & ~((np.linalg.norm((P - A_[1]) / V(1, 1, 1), axis=1) < .075)) & ~((P[:, 1] < .045)) & (np.linalg.norm((P - V(0, .83, .09)) / V(1.3, 1, 1), axis=1) > .17)
K.pelt((0, .08, -2.0), (.55, 1.62, .66), keepb, flow, lambda P, N: np.where(P[:, 1] < .16, .060, np.where(P[:, 1] < .48, .095, .140)) * np.where(P[:, 2] > .15, .84, 1.) * lerp(.28, 1., smooth(.20, .55, np.linalg.norm(P - hc, axis=1))), lambda P, N: np.where(P[:, 1] < .48, .040, .052) * lerp(.55, 1., smooth(.20, .55, np.linalg.norm(P - hc, axis=1))), coatpal, lift=.014, width=.125, sag=.07, m=3, sway=.09, name='coat')
def hflow(P, N): d = unit3(P - h(0, .00, .50)); return d * V(1, .6, .6) + V(0, -.25, -1.)
K.pelt((0, hc[1] - .15, hc[2] - .15), (.30, hc[1] + .16, hc[2] + .02), lambda P, N: inhead(P) & (((P - hc)[:, 2] / H) < -.05) & (((P - hc)[:, 1] / H) < .10), hflow, .034, .024, coatpal, lift=.001, width=.13, sag=.04, m=3, name='head fur')
# ================================================================ rock and crystal
ROCK = stone(['#1c1228', '#44304a', '#7a5458', '#bc8c7a'], 5., .80, .50, .65, rim='#e8bca0', strata=((0, 1, .25), .075, ['#8a4a48', '#b07460', '#6a3c58', '#c08a70'], .45), seed=3, mirror=False)
def geo_in(P, N, x):      # rock lip, gold rim, a cream band, amethyst down into the bowl, warm light at the bottom
    x = np.clip(x - 2 * np.floor(x / 2 + 1e-4), 0, 1); g = noise3(P, 45., 3) - .5; t = np.clip(x + .07 * g * (x > .2), 0, 1); at = [0, .07, .10, .17, .32, .50, .68, 1.]
    cols = np.array([X(q) for q in ('#6a4650', '#94686a', '#ffc232', '#f8dcc8', '#c870e0', '#a444d4', '#7a28b8', '#ffd870')]); c = np.stack([np.interp(t, at, cols[:, i]) for i in range(3)], 1); e = c * np.interp(t, at, [0, 0, .55, .25, .40, .50, .55, 1.0])[:, None]; return c, .003 * g, np.full(len(P), .25), e
def gem(P, N, x):
    i = np.floor(x / 2 + 1e-4); u = np.clip(x - 2 * i, 0, 1); g = noise3(P, 30., 2) - .5; gold = (h01(i, 3) > .62)
    c = np.where(gold[:, None], ramp(['#8a3a10', '#e89a20', '#ffd850', '#fff6c0'], np.clip(.2 + .8 * u + g, 0, 1)), ramp(['#2e0c58', '#6a22a0', '#b05ad8', '#f4c8ff'], np.clip(.15 + .8 * u + g, 0, 1))); return c, 0 * u, np.full(len(P), .18), c * (.28 + .45 * u)[:, None]
def core(P, N, x): g = noise3(P, 24., 3) - .5; c = ramp(['#c04a10', '#ffa820', '#ffe070'], np.clip(.55 + 1.6 * g, 0, 1)); return c, 0 * x, np.full(len(P), .3), c * .9
def hull(v):
    H_ = ConvexHull(v); f = H_.simplices.copy(); m = v[H_.vertices].mean(0); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = (nn * (v[f].mean(1) - m)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; return f
def geode(C, R_, axis, front, bone, seed, sq=(1., 1.05, 1.)):
    """A rough boulder cut open towards `front`: a wide bowl lined with amethyst. All given in the picture's world; kept in the rest frame of `bone`."""
    G, J, A0 = K.G_[bone], K.J_[bone], K.A_[bone]; back = lambda v: A0 + (v - J) @ G      # picture -> rest
    g = np.random.default_rng(seed); o = unit(V(*front)); u1 = unit(np.cross(V(0, 1, 0), o)); u2 = np.cross(o, u1)
    n = 34; i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = i * 2.39996; N = np.c_[np.sin(ph) * np.cos(th), np.cos(ph), np.sin(ph) * np.sin(th)] + g.normal(0, .14, (n, 3)); N = unit3(N); d = R_ * g.uniform(.84, 1.14, n)
    cutd = .02 * R_; HS = np.vstack([np.c_[N, -(N @ C + d)], np.r_[o, -(o @ C + cutd)]]); iv = HalfspaceIntersection(HS, C - o * R_ * .4).intersections; f = hull(iv); nn = unit3(np.cross(iv[f[:, 1]] - iv[f[:, 0]], iv[f[:, 2]] - iv[f[:, 0]])); cutf = (nn @ o) > .995
    K.put(back(iv), f[~cutf], .55, ROCK, bone, False, ang=20.)
    P2 = iv[np.unique(f[cutf])]; cen = P2.mean(0); P2 = P2[np.argsort(np.arctan2((P2 - cen) @ u2, (P2 - cen) @ u1))]; P2 = np.vstack([p_ + (q_ - p_) * t_ for p_, q_ in zip(P2, np.roll(P2, -1, 0)) for t_ in (0, .34, .67)]); k = len(P2); P2 = cen + (P2 - cen) * (1 + g.uniform(-.11, .07, (k, 1))); R2 = np.linalg.norm(P2 - cen, axis=1).mean()
    rings = [(1.00, 0., .0), (.90, .13, .05), (.80, .12, .10), (.75, .05, .17), (.66, -.10, .34), (.50, -.28, .52), (.30, -.40, .68), (.09, -.45, .97)]
    v = np.vstack([cen + (P2 - cen) * r_ + o * R_ * (dp + (g.uniform(-.07, .07, (k, 1)) if 0 < j < 7 else 0)) for j, (r_, dp, _) in enumerate(rings)] + [(cen - o * R_ * .46)[None]]); xs = np.r_[np.repeat([q[2] for q in rings], k), 1.]; m_ = len(rings)
    ff = np.array([t for l in range(m_ - 1) for j in range(k) for t in ([l * k + j, l * k + (j + 1) % k, (l + 1) * k + j], [l * k + (j + 1) % k, (l + 1) * k + (j + 1) % k, (l + 1) * k + j])] + [[(m_ - 1) * k + j, (m_ - 1) * k + (j + 1) % k, len(v) - 1] for j in range(k)])
    if np.cross(v[ff[2 * k, 1]] - v[ff[2 * k, 0]], v[ff[2 * k, 2]] - v[ff[2 * k, 0]]) @ o < 0: ff = ff[:, ::-1]
    K.put(back(v), ff, xs, geo_in, bone, False, ang=25.)
    for q in range(40):      # amethyst points stand round the bowl and lean to its middle, a few of gold
        r_ = (.20, .36, .50, .66)[q % 4] + g.uniform(-.05, .05); a_ = q * 2.39996 + g.uniform(-.2, .2); rad = u1 * np.cos(a_) + u2 * np.sin(a_); dep = np.interp(r_, [.09, .30, .50, .67, .77], [-.45, -.40, -.28, -.10, .04])
        bp = cen + rad * r_ * R2 + o * R_ * (dep - .03); tip = unit(o * .75 - rad * .55 + u2 * .1); L_ = R_ * g.uniform(.24, .42) * (.75 + r_ * .5)
        K.shard(back(bp[None])[0], back((bp + tip)[None])[0] - back(bp[None])[0], L_, R_ * g.uniform(.080, .120), gem, bone, False, sides=5, seed=seed * 40 + q, point=.5)
    v, f = ek.blob(np.random.default_rng(seed + 1), 1); K.put(back(cen - o * R_ * .38 + unit3(v) * R_ * .15), f, .5, core, bone, False, ang=8.)
    for q in range(18):      # sharp knobs of rock on the back and round the lip
        e = unit(g.normal(0, 1, 3))
        if e @ o > .0: e = e - 2 * o * (e @ o)
        K.chunk(back((C + e * R_ * .93)[None])[0], R_ * g.uniform(.17, .34), ROCK, bone, seed * 9 + q, (1., .85, 1.), 9, None, False)
# ================================================================ pose: the leap gathers: long and low, one fist low and heavy, one raised
D = np.radians
K.pose = {'hips': [D(14), D(4), 0], 'spine': [D(5), D(3), 0], 'chest': [D(3), D(4), 0], 'neck': [D(-10), D(4), 0], 'head': [D(-8), D(15), D(-3)], 'tail0': [D(-4), D(-8), 0], 'tail1': [D(-2), D(-10), 0], 'tail2': [D(-3), D(-6), 0], 'tail3': [D(-6), D(-4), 0]}
K.reach(['baR', 'bbR', 'bcR'], L_[3], (.31, .062, -.02), (6, 8, 0)); K.reach(['baL', 'bbL', 'bcL'], L_[3] * V(-1, 1, 1), (-.27, .062, .30), (0, -4, 0))
K.reach(['faR', 'fbR', 'fcR'], A_[2], (.56, 1.45, .46), (-62, 6, 0), start=[(.2, 0, -.9), (-1.6, 0, 0)])
K.reach(['faL', 'fbL', 'fcL'], A_[2] * V(-1, 1, 1), (-.40, .72, .50), (20, -8, 0), start=[(.1, 0, .1), (.2, 0, 0)])
G_, J_ = K.fk()
def fore(bone, w):      # the rock begins at the elbow and swallows the forearm
    el = A_[1] * V(1 if bone == 'fbR' else -1, 1, 1); wr = A_[2] * V(1 if bone == 'fbR' else -1, 1, 1)
    for i, (t, r_, ox, oy) in enumerate(((.04, .078, .012, .0), (.22, .082, -.016, .016), (.42, .088, .014, -.012), (.62, .098, -.012, .010), (.82, .108, .008, -.008))):
        K.chunk(lerp(el, wr, t) + V(ox, oy, 0), r_ * w, ROCK, bone, 70 + i + (bone == 'fbL') * 11, (1., .95, 1.1), 10, None, False)
fore('fbR', .95); fore('fbL', 1.10)
def put_geode(side, R_, out, front, seed):
    bone = 'fc' + side; wr = A_[2] * V(1 if side == 'R' else -1, 1, 1); W = J_[bone] + G_[bone] @ (wr - K.A_[bone]); el = J_['fb' + side] ; ax = unit(W - el); geode(W + ax * R_ * out, R_, ax, front, bone, seed)
put_geode('R', .215, .60, (.20, -.05, 1.), 5)
put_geode('L', .255, .55, (.30, .50, .82), 11)
# ================================================================ pouch: a soft pocket, light inside
PC = V(0, .815, .06)
def rimc(a): x = np.sin(a) * .165; y = .850 + .075 * np.sin(a) ** 2; p, _ = K.hit(V(x, y, -.10), V(0, 0, 1), .7); return p
RM = [rimc(a_) + V(0, 0, .010) for a_ in np.linspace(-1.35, 1.35, 7)]; b.chain(['hips'] * 7, RM, [.012, .022, .028, .030, .028, .022, .012], .020); K.freeze()
CL = catmull(RM, 60)
# ================================================================ painting
def lipp(a, y):      # a point on the muzzle's skin, in head units
    a = np.radians(a); p, _ = K.hit(h(0, y, .14), V(np.sin(a), 0, np.cos(a)), .6); return tuple((p - hc) / H)
eo = V(*EO)
def dust(A, N, q, P):
    v, cr = zone(P); w = noise3(P * V(1, 3.0, 1), 9., 3) - .5; gf = noise3(P * V(1, .45, .35), 95., 2) - .5; t = np.clip(.46 + .22 * N[:, 1] + .9 * w + 1.1 * gf, 0, 1); c = ramp(TERRA, t); c = mix(c, ramp(ROSE, t), smooth(.14, .42, v)); c = mix(c, ramp(VIOL, t), smooth(.54, .82, v)); soft = np.mean([zone(P + V(.022 * a_, .02 * a_ * b_, .02 * b_))[1].astype(float) for a_, b_ in ((-1, -1), (1, -1), (-1, 1), (1, 1), (0, 0))], axis=0); c = mix(c, ramp(CRM, t), np.clip(soft + 1.3 * gf * (soft > 0) * (soft < 1), 0, 1)); dk = deep(P, N); c = mix(c, ramp(['#3a1010', '#621c16', '#8a2c1c', '#b0482c'], t), dk * .9); fk = smooth(.70, .76, noise3(P, 38., 2)) * smooth(.15, .5, dk + .25 * smooth(.45, .2, np.abs(P[:, 1] - .62))) * ~cr; c = mix(c, X('#a858e8'), fk); return np.ones(len(A)), c, fk * .25
def pouch(A, N, q, P):
    d, j = cKDTree(CL).query(P); under = P[:, 1] - CL[j, 1]; m = smooth(.15, .02, d) * smooth(.012, -.010, under) * smooth(.21, .08, np.abs(P[:, 0])) * (P[:, 2] > 0); return m, '#ff9c1c', 1.8
def shine(A, N, q, P):      # violet light of the two bowls: on the cheek by the raised one, on chest and throat
    ck = smooth(.15, .03, np.linalg.norm(P - h(.17, -.08, .07), axis=1)) * smooth(.1, .8, N[:, 0]); ch = smooth(.30, .08, np.linalg.norm((P - V(-.13, 1.04, .40)) * V(1, .9, 1), axis=1)) * smooth(-.2, .6, N[:, 2] - .4 * N[:, 0]); m = np.maximum(ck, ch); return m * .36, '#b450f0', .50
def rimlight(A, N, q, P):
    d, j = cKDTree(CL).query(P); m = smooth(.042, .022, d) * (P[:, 2] > 0); return m, '#ffc030', .9
K.pal('claw', ['#2a1030', '#6a3a60', '#c89ab0'], rough=.5)
K.coat('#c24a28', '#c24a28', '#ffe8cc', tex='fur', size=.035, relief=.45, tone=.10, gap=.18, mouthc='#c07868', rough=.9, marks=[dust, pouch, shine, rimlight,
    K.m_head('#5a1c34', eo, (.078, .064, .080), .45), K.m_head('#e0a890', (0, -.050, .305), (.130, .085, .100), .9), K.m_head('#4a2038', (0, -.008, .366), (.046, .028, .036), .25), K.m_line('#7a3040', [lipp(0, -.030), lipp(0, -.070), lipp(0, -.102)], .0050, head=True), K.m_line('#6a2030', [lipp(0, -.106), lipp(17, -.110), lipp(34, -.102)], .0055, head=True), K.m_head('#d87084', (.20, .42, -.12), (.062, .19, .045), .5)])
K.claw(1.15)
# crystals on the tips of the ears
tip = h(*ET); d0 = unit(tip - h(.088, .140, -.060))
for i, (off, L_, r_) in enumerate(((V(0, 0, 0), .150, .030), (V(.020, -.035, .004), .085, .019), (V(-.018, -.050, .006), .065, .016))): K.shard(tip - d0 * .040 + off, d0 + V(off[0] * 3, 0, 0), L_, r_, gem, 'head', True, sides=5, seed=200 + i, flat=.7, point=.5)
from fairykit import follow
follow(K)
from wonder import wonder
wonder(K, trace='dust', power='fcL', reach=.35)
from solid import solid; solid(K)
K.save(res=.0085, tris=13000)
