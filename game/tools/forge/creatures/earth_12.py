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
eyes_with(iris=(.02, -.04, .80), pupil=(.48, .54), edge=.065, glint=.75, wet=.2)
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
b.cap('bcR', L_[2] + V(0, -.04, .01), L_[3] + V(0, 0, .01), .062, .070, .03); b.cap('bcR', L_[3] + V(0, 0, 0), L_[3] + V(.004, -.012, .20), .076, .052, .03)
for x, z, r in ((.004, .385, .034), (.060, .300, .022), (-.046, .265, .018)): b.cap('bcR', L_[3] + V(x * .5, -.012, .12), V(L_[3][0] + x, r * 1.0, z), r * 1.15, r, .015); K.claws.append(('bcR', V(L_[3][0] + x, r * .95, z + r * .7), V(x * .6, -.08, 1), 1.3 * r / .03))
b.ell('faR', A_[0] + V(.012, -.02, 0), [.080, .100, .095], .06); b.cap('faR', A_[0], A_[1], .078, .056, .05); b.cap('fbR', A_[1], lerp(A_[1], A_[2], .75), .058, .060, .03)
# ---------------------------------------------------------------- head: broad soft muzzle
c_, e_ = K._c, K._e
e_('head', (0, .025, -.035), (.166, .160, .180), .06); e_('head', (.086, -.048, .030), (.084, .100, .120), .06); c_('head', (0, .005, .08), (0, -.040, .35), .116, .098, .06); e_('head', (0, -.048, .372), (.108, .090, .078), .03); e_('head', (.052, -.084, .340), (.068, .056, .078), .03)
c_('head', (.085, .092, -.02), (.052, .068, .17), .034, .022, .035); c_('head', (0, .10, .02), (0, .040, .31), .050, .046, .05)
e_('jaw', (0, -.128, .060), (.098, .058, .140), .05); c_('jaw', (0, -.134, .14), (0, -.130, .305), .066, .052, .03)
K.nz = .45; K.nos = []; K.mouth(-.108, .13, .46, .0034, .105, 0., bow=-.014)
b.cut('head', h(.052, -.014, .448), V(.024, .016, .024) * H, .008 * H, rot(-10, 35, 30))
K.freeze(); ED = unit(V(.72, .10, .69)); p, n = K.hit(h(0, .035, .070), ED, .5); EO = (p - hc) / H
RE = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.082, .068, .028) * H, .012 * H, RE); b.ell('head', h(*(EO - ED * .040)), V(.078, .066, .048) * H, .008 * H, RE)
EYES['champ'] = [(-1.02, -.20), (-.70, .34), (-.16, .62), (.42, .66), (.90, .46), (1.10, .14), (.76, -.24), (.24, -.44), (-.30, -.48), (-.78, -.40)]
K.look('champ', at=tuple(EO - ED * .001), look=tuple(ED), size=.108, top='#3a1608', low='#f0a040', tilt=4, lid=.016, glow=.22, lash='#2a0f1c', pupil='#0c0508')
ET = (.300, .660, -.200)
K.ear((.092, .140, -.060), ET, .128, face=(.35, .05, 1), mid=.055)
K.freeze()
# ================================================================ colours: one rule for skin and fur
TERRA = ['#8a2c1a', '#c24a28', '#e86e3c', '#ffa068']; ROSE = ['#6a2048', '#9c3462', '#c85878', '#ee8a90']; VIOL = ['#2a1248', '#4e2670', '#7c4496', '#b074bc']; CRM = ['#d89c78', '#f4cca4', '#ffe8cc', '#fff6e8']
def zone(P):
    """0 terracotta, 1 rose, 2 violet, 3 cream; and the same as a smooth colour number."""
    w = noise3(P * V(1, 2.0, 1), 3.0, 3) - .5; x = np.abs(P[:, 0]); q = (P - hc) / H; y = P[:, 1]; z = P[:, 2]
    v = smooth(.46, .06, y + .30 * w) + smooth(-.90, -1.85, z + .35 * w) + smooth(1.84, 2.04, y + .1 * w) * (z < .55) + .40 * smooth(.85, .45, y) * (z > -.45)
    head = (y > hc[1] - .14) & (z > hc[2] - .14)
    body = ~head & (x + .05 * w < .075 + .045 * smooth(1.2, .9, y)) & (z > .10 + .25 * smooth(.95, .75, y) - .1) & (y > .66) & (y < 1.46)
    muz = head & (((q[:, 1] + .05 * w < -.060) & (q[:, 2] > -.02)) | ((q[:, 2] > .30 + .06 * w) & (q[:, 1] < -.040)))
    return np.clip(v, 0, 1), body | muz
def coatpal(P, N):
    v, cr = zone(P); r = (noise3(P * V(1, 3, 1), 6., 2) - .5) * .5
    return np.where(cr, 'cream', np.where(v + r > .66, 'viol', np.where(v + r > .26, 'rose', 'terra')))
for nm, cs, rib in (('terra', TERRA[1:], None), ('rose', ROSE[1:], None), ('viol', VIOL[1:], None), ('cream', CRM[1:], None)): K.pal(nm, [cs[0], cs[0], cs[1]], rough=.95)
def inhead(P): return (P[:, 1] > hc[1] - .15) & (P[:, 2] > hc[2] - .15)
def eyefar(P): d = np.c_[np.abs(P[:, 0]), P[:, 1:]] - h(*EO); return np.hypot((d @ RE[:, 0]) / (.125 * H), (d @ RE[:, 1]) / (.095 * H)) + 9 * ((d @ ED) < -.09 * H)
def flow(P, N):
    leg = smooth(.72, .50, P[:, 1]) * (P[:, 2] > -.45); tail = smooth(-.35, -.60, P[:, 2]); d = np.c_[N[:, 0] * .2, np.full(len(P), -.45), np.full(len(P), -1.)]; d = lerp(d, np.array([0, -1., -.25]), leg[:, None]); return lerp(d, np.array([0, -.40, -1.]), tail[:, None])
def keepb(P, N):
    return ~inhead(P) & (np.linalg.norm(P - A_[2], axis=1) > .13) & ~((np.linalg.norm((P - A_[1]) / V(1, 1, 1), axis=1) < .075)) & ~((P[:, 1] < .12)) & (np.linalg.norm((P - V(0, .83, .09)) / V(1.3, 1, 1), axis=1) > .17)
K.pelt((0, .08, -2.0), (.55, 1.62, .66), keepb, flow, lambda P, N: np.where(P[:, 1] < .48, .052, .082) * np.where(P[:, 2] > .15, .86, 1.), lambda P, N: np.where(P[:, 1] < .48, .034, .046), coatpal, lift=.038, width=.19, m=3, sway=.16, name='coat')
def hflow(P, N): d = unit3(P - h(0, .00, .62)); return d * V(1, .8, 1) + V(0, -.12, -.7)
K.pelt((0, hc[1] - .15, hc[2] - .15), (.30, hc[1] + .22, hc[2] + .34), lambda P, N: inhead(P) & (eyefar(P) > 1.) & (((P - hc)[:, 2] / H) < .39) & (np.abs((P[:, 1] - K.my(P)) / H) > .030) & (((P - hc)[:, 1] / H) < .19), hflow, lambda P, N: lerp(.040, .022, smooth(.0, .35, (P[:, 2] - hc[2]) / H)), lambda P, N: lerp(.022, .016, smooth(.0, .35, (P[:, 2] - hc[2]) / H)), coatpal, lift=.035, width=.22, m=3, name='head fur')
# ================================================================ rock and crystal
ROCK = stone(['#1c1228', '#44304a', '#7a5458', '#bc8c7a'], 5., .80, .50, .65, rim='#e8bca0', strata=((0, 1, .25), .075, ['#8a4a48', '#b07460', '#6a3c58', '#c08a70'], .45), seed=3, mirror=False)
def geo_in(P, N, x):      # the cut face: rock rim, a cream agate band, amethyst, gold in the depth
    x = np.clip(x - 2 * np.floor(x / 2 + 1e-4), 0, 1); g = noise3(P, 45., 3) - .5; t = np.clip(x + .10 * g, 0, 1)
    c = ramp(['#94605c', '#fff0d8', '#e8b0d8', '#8a34b0', '#4a1478', '#c05a50', '#ffc040', '#fff0a0'], t); e = c * (smooth(.10, .55, t) * .45 + .75 * smooth(.70, .95, t))[:, None]; return c, .003 * g, np.full(len(P), .28), e
def gem(P, N, x):
    i = np.floor(x / 2 + 1e-4); u = np.clip(x - 2 * i, 0, 1); g = noise3(P, 30., 2) - .5; gold = (h01(i, 3) > .62)
    c = np.where(gold[:, None], ramp(['#8a3a10', '#e89a20', '#ffd850', '#fff6c0'], np.clip(.2 + .8 * u + g, 0, 1)), ramp(['#2e0c58', '#6a22a0', '#b05ad8', '#f4c8ff'], np.clip(.15 + .8 * u + g, 0, 1))); return c, 0 * u, np.full(len(P), .18), c * (.28 + .45 * u)[:, None]
def core(P, N, x): g = noise3(P, 24., 3) - .5; c = ramp(['#c04a10', '#ffa820', '#ffe070'], np.clip(.55 + 1.6 * g, 0, 1)); return c, 0 * x, np.full(len(P), .3), c * .9
def hull(v):
    H_ = ConvexHull(v); f = H_.simplices.copy(); m = v[H_.vertices].mean(0); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = (nn * (v[f].mean(1) - m)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; return f
def geode(C, R_, axis, front, split, bone, seed, sq=(1., 1.18, 1.)):
    """A rough boulder with corners and edges, split open towards `front` along the plane across `split`. All given in the picture's world; kept in the rest frame of `bone`."""
    G, J, A0 = K.G_[bone], K.J_[bone], K.A_[bone]; back = lambda v: A0 + (v - J) @ G      # picture -> rest
    g = np.random.default_rng(seed); ax = unit(V(*axis)); s = unit(V(*split)); fr = unit(V(*front) - s * np.dot(V(*front), s)); Q = np.stack([unit(np.cross(ax, V(0, 0, 1) if abs(ax[2]) < .9 else V(1, 0, 0))), ax, unit(np.cross(unit(np.cross(ax, V(0, 0, 1) if abs(ax[2]) < .9 else V(1, 0, 0))), ax))], 1)
    n = 30; i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = i * 2.39996; D_ = np.c_[np.sin(ph) * np.cos(th), np.cos(ph), np.sin(ph) * np.sin(th)] + g.normal(0, .16, (n, 3)); D_ = unit3(D_); d = R_ * g.uniform(.72, 1.16, n) * np.linalg.norm(D_ * np.array(sq), axis=1); N = D_ @ Q.T
    for side, ang, off in ((1, 3.5, .10), (-1, 4.0, -.06)):
        gap = .022
        m = s * side      # this half lies on the side m of the split
        HS = np.vstack([np.c_[N, -(N @ C + d)], np.r_[-m, m @ C + (gap + off * side) * R_]]); iv = HalfspaceIntersection(HS, C + s * R_ * (off + side * .36)).intersections; f = hull(iv); nn = unit3(np.cross(iv[f[:, 1]] - iv[f[:, 0]], iv[f[:, 2]] - iv[f[:, 0]])); cutf = (nn @ -m) > .995
        hinge = C - fr * R_ * .85; hx = unit(np.cross(fr, m)); a = np.radians(ang); ca, sa = np.cos(a), np.sin(a)
        turn = lambda v: hinge + (v - hinge) * ca + np.cross(hx, v - hinge) * sa + hx * ((v - hinge) @ hx)[:, None] * (1 - ca)
        outf = f[~cutf]; K.put(back(turn(iv)), outf, .55, ROCK, bone, False, ang=20.)
        ids = np.unique(f[cutf]); P2 = iv[ids]; cen = P2.mean(0); R2 = np.linalg.norm(P2 - cen, axis=1).mean(); u1 = unit(P2[0] - cen); u2 = np.cross(-m, u1); P2 = P2[np.argsort(np.arctan2((P2 - cen) @ u2, (P2 - cen) @ u1))]; k = len(P2)
        rings = [(1.00, 0., .0), (.86, -.015, .14), (.74, .0, .30), (.58, .09, .48), (.34, .24, .66), (.10, .30, .92)]
        v = np.vstack([cen + (P2 - cen) * r_ + m * R_ * dp + (m * R_ * g.uniform(-.045, .045, k)[:, None] if 0 < j < 5 else 0) for j, (r_, dp, _) in enumerate(rings)] + [(cen + m * R_ * .32)[None]]); xs = np.r_[np.repeat([q[2] for q in rings], k), 1.]
        ff = [t for l in range(len(rings) - 1) for j in range(k) for t in ([l * k + j, l * k + (j + 1) % k, (l + 1) * k + j], [l * k + (j + 1) % k, (l + 1) * k + (j + 1) % k, (l + 1) * k + j])] + [[(len(rings) - 1) * k + j, (len(rings) - 1) * k + (j + 1) % k, len(v) - 1] for j in range(k)]; ff = np.array(ff)
        if np.cross(v[ff[0, 1]] - v[ff[0, 0]], v[ff[0, 2]] - v[ff[0, 0]]) @ -m < 0: ff = ff[:, ::-1]
        K.put(back(turn(v)), ff, xs, geo_in, bone, False, ang=25.)
        for q in range(13):      # crystals stand in the split
            r_ = np.sqrt((q + .5) / 13) * .60; a_ = q * 2.4 + side; base_ = cen + (u1 * np.cos(a_) + u2 * np.sin(a_)) * r_ * R2 * 1.05 + m * R_ * .12; tip = unit(-m + (u1 * np.cos(a_) + u2 * np.sin(a_)) * .5 + fr * .25); L_ = R_ * g.uniform(.20, .36) * (1.25 - .3 * r_)
            bp = back(turn(base_[None]))[0]; tp = back(turn((base_ + tip * .1)[None]))[0]; K.shard(bp, tp - bp, L_, R_ * g.uniform(.070, .120), gem, bone, False, sides=5, seed=seed * 40 + q + side, point=.42)
    v, f = ek.blob(np.random.default_rng(seed + 1), 1); K.put(back(C + s * .02 * R_ + unit3(v) * R_ * .55 * np.where(np.abs(unit3(v) @ s) > .2, .2 / np.maximum(np.abs(unit3(v) @ s), .2), 1.)[:, None]), f, .5, core, bone, False, ang=8.)
    for q in range(20):      # sharp knobs of rock on the outside
        e = unit(g.normal(0, 1, 3)); j = np.argmin(d / np.maximum(N @ e, 1e-6) + (N @ e <= 0) * 99); r_ = min(d[k_] / (N[k_] @ e) for k_ in range(n) if N[k_] @ e > 1e-6)
        if abs(e @ s) < .36: continue
        m = s * np.sign(e @ s); hinge = C - fr * R_ * .85; hx = unit(np.cross(fr, m)); a = np.radians(3.5); p_ = C + e * r_ * .95; p_ = hinge + (p_ - hinge) * np.cos(a) + np.cross(hx, p_ - hinge) * np.sin(a) + hx * np.dot(p_ - hinge, hx) * (1 - np.cos(a)); K.chunk(back(p_), R_ * g.uniform(.17, .33), ROCK, bone, seed * 9 + q, (1., .85, 1.), 9, None, False)
# ================================================================ pose: the leap gathers: long and low, one fist low and heavy, one raised
D = np.radians
K.pose = {'hips': [D(14), D(4), 0], 'spine': [D(5), D(3), 0], 'chest': [D(3), D(4), 0], 'neck': [D(-10), D(4), 0], 'head': [D(-10), D(8), D(-4)], 'tail0': [D(-4), D(-8), 0], 'tail1': [D(-2), D(-10), 0], 'tail2': [D(-3), D(-6), 0], 'tail3': [D(-6), D(-4), 0]}
K.reach(['baR', 'bbR', 'bcR'], L_[3], (.31, .062, -.02), (6, 8, 0)); K.reach(['baL', 'bbL', 'bcL'], L_[3] * V(-1, 1, 1), (-.27, .062, .30), (0, -4, 0))
K.reach(['faR', 'fbR', 'fcR'], A_[2], (.56, 1.45, .46), (-62, 6, 0), start=[(.2, 0, -.9), (-1.6, 0, 0)])
K.reach(['faL', 'fbL', 'fcL'], A_[2] * V(-1, 1, 1), (-.40, .72, .50), (20, -8, 0), start=[(.1, 0, .1), (.2, 0, 0)])
G_, J_ = K.fk()
def fore(bone, w):      # the rock begins at the elbow and swallows the forearm
    el = A_[1] * V(1 if bone == 'fbR' else -1, 1, 1); wr = A_[2] * V(1 if bone == 'fbR' else -1, 1, 1)
    for i, (t, r_, ox, oy) in enumerate(((.02, .062, .016, .0), (.16, .070, -.022, .02), (.34, .082, .02, -.015), (.52, .092, -.015, .012), (.72, .110, .012, -.01), (.90, .12, -.01, .0))):
        K.chunk(lerp(el, wr, t) + V(ox, oy, 0), r_ * w, ROCK, bone, 70 + i + (bone == 'fbL') * 11, (1., .95, 1.1), 10, None, False)
fore('fbR', .95); fore('fbL', 1.10)
def put_geode(side, R_, out, front, split, seed):
    bone = 'fc' + side; wr = A_[2] * V(1 if side == 'R' else -1, 1, 1); W = J_[bone] + G_[bone] @ (wr - K.A_[bone]); el = J_['fb' + side] ; ax = unit(W - el); geode(W + ax * R_ * out, R_, ax, front, split, bone, seed)
put_geode('R', .190, .62, (.55, -.05, .83), (.85, .45, -.28), 5)
put_geode('L', .235, .55, (.05, .25, 1.), (-.70, .72, -.05), 11)
# ================================================================ pouch: a soft pocket, light inside
PC = V(0, .815, .06)
def rimc(a): x = np.sin(a) * .165; y = .850 + .075 * np.sin(a) ** 2; p, _ = K.hit(V(x, y, -.10), V(0, 0, 1), .7); return p
RM = [rimc(a_) + V(0, 0, .010) for a_ in np.linspace(-1.35, 1.35, 7)]; b.chain(['hips'] * 7, RM, [.012, .022, .028, .030, .028, .022, .012], .020); K.freeze()
CL = catmull(RM, 60)
# ================================================================ painting
eo = V(*EO)
def dust(A, N, q, P):
    v, cr = zone(P); w = noise3(P * V(1, 3.0, 1), 9., 3) - .5; t = np.clip(.46 + .22 * N[:, 1] + .9 * w, 0, 1); c = ramp(TERRA, t); c = mix(c, ramp(ROSE, t), smooth(.14, .42, v)); c = mix(c, ramp(VIOL, t), smooth(.54, .82, v)); c = mix(c, ramp(CRM, t), cr.astype(float)); return np.ones(len(A)), c, 0
def pouch(A, N, q, P):
    d, j = cKDTree(CL).query(P); under = P[:, 1] - CL[j, 1]; m = smooth(.13, .03, d) * smooth(.012, -.010, under) * smooth(.21, .08, np.abs(P[:, 0])) * (P[:, 2] > 0); return m, '#ffc468', .55
K.pal('claw', ['#3a1c44', '#b89098', '#fff0dc'], rough=.6)
K.coat('#c24a28', '#c24a28', '#ffe8cc', tex='fur', size=.035, relief=.45, tone=.10, gap=.18, mouthc='#6a1a30', rough=.9, marks=[dust, pouch,
    K.m_head('#5a1c34', eo, (.078, .064, .080), .45), K.m_head('#d89878', (0, -.040, .385), (.120, .075, .100), .9), K.m_head('#2c0e30', (0, -.006, .446), (.088, .052, .056), .20), K.m_line('#3a1030', [(0, -.045, .466), (0, -.104, .436)], .0085, head=True), K.m_head('#d87084', (.20, .42, -.12), (.062, .19, .045), .5)])
K.claw(1.5)
# crystals on the tips of the ears
tip = h(*ET); d0 = unit(tip - h(.088, .140, -.060))
for i, (off, L_, r_) in enumerate(((V(0, 0, 0), .150, .030), (V(.020, -.035, .004), .085, .019), (V(-.018, -.050, .006), .065, .016))): K.shard(tip - d0 * .040 + off, d0 + V(off[0] * 3, 0, 0), L_, r_, gem, 'head', True, sides=5, seed=200 + i, flat=.7, point=.5)
from fairykit import follow
follow(K)
from wonder import wonder
wonder(K, trace='dust', power='fcL', reach=.35)
from solid import solid; solid(K)
K.save(res=.0085, tris=14000)
