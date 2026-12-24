"""ELECTRIC 09, stage 2, TEMPADDLE: a young storm swallow. Flight feathers that turn from blue plumage into clear lightning over their last third, a tail of two forked bolts, a lamp-gold throat. On the breast the spark of the chick has grown into a branch."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
GLOW = '#6fa8ff'
H = .80; Y = 1.0; K, F = bones('electric_09_s2', ('#4f8cff', '#e6f2ff'), Y, (.15, .15, .42), 2, [(0, Y + .05, .38), (0, Y + .07, .46)], (0, Y + .078, .560), H); K.lift = .55; b, h = K.b, K.h
b.ell('chest', (0, Y - .020, .180), (.176, .186, .235), .07); b.ell('chest', (.105, Y + .055, .185), (.080, .058, .130), .06); b.ell('spine', (0, Y + .010, -.02), (.106, .098, .25), .07); b.cap('hips', (0, Y + .024, -.16), (0, Y + .034, -.47), .056, .022, .06); b.ell('neck', (0, Y + .022, .36), (.140, .130, .24), .12); b.ell('head', K.hc, (.104, .080, .136), .06); b.cap('head', h(0, -.012, .06), h(0, -.030, .205), .076, .030, .05); # two small storm clouds at the root of the tail, what is left of the chick's skirt
PUFF = [V(*q) for q in ((.084, Y + .022, -.368), (.086, Y + .016, -.320), (.080, Y + .014, -.420), (.082, Y + .058, -.352), (.076, Y + .046, -.402), (.088, Y - .012, -.366), (.068, Y + .012, -.460))]; PR = (.064, .047, .046, .046, .038, .042, .029)
for p, r in zip(PUFF, PR): b.ell('hips', p, (r, r, r), .022)
K.freeze()
F.fn('horn_', lambda p, t, x, P, N: (ramp(['#3a4060', '#232844', '#15182c'], t), 0 * t, 0 * t + .32, np.zeros((len(t), 3)))); bill(K, F, [(-.026, .196), (-.025, .236), (-.031, .272), (-.045, .292)], .0205, 'horn_', low=[(-.036, .196), (-.038, .232), (-.043, .266)], flat=.62)
ER = .037; EC, EG = kind_eye(K, F, h(0, .016, .080), (.80, .10, .60), ER, ('#1b2f8c', '#3f8cff', '#bfe6ff'), sink=.74, tilt=5, pupil=.46, look=(.70, .10, .70), iris_=.83, hi=35, lo=44, glow=.45)
F.fn('prim', feather(('#1d2a84', '#2a44b0', '#4a7cf0', '#a9d0ff'), '#7fb0ff', '#9cc4ff', .25, .7)); F.fn('sec', feather(('#223294', '#2f4cc0', '#4a72ea'), '#7fa8ff', '#86aef8', barb=.16)); F.fn('cov', feather(('#223294', '#3049bc', '#4d72e4'), '#7c9ef4', '#6a90ee', barb=.16)); TP = [F.glass(f'tips{j}', bolt_tip(30 + j, asp=.32, fade=True), 512, .6) for j in range(3)]
ARM = ((.09, Y + .070, .24), (.31, Y + .165, .215), (.54, Y + .245, .29), (.76, Y + .315, .27))
def trunk(P): x = np.abs(P[:, 0]); return np.min([np.linalg.norm((np.c_[x, P[:, 1:]] - V(*c)) / V(*r), axis=1) for c, r in (((0, Y - .020, .180), (.176, .186, .235)), ((.105, Y + .055, .185), (.080, .058, .130)), ((0, Y + .010, -.02), (.106, .098, .25)), ((0, Y + .022, .36), (.140, .130, .24)))], 0)
fan = arm_soft(K, ARM, trunk)
F.fn('cv0', feather(('#22329a', '#2c44b4', '#4664cc'), '#8fb0ff', '#7c9ef4', barb=.08)); F.fn('cv1', feather(('#1c2880', '#2a3fac', '#4766d4'), '#8fb0ff', '#7c9ef4', barb=.08)); F.fn('cv2', feather(('#1c2a86', '#3450c4', '#5c86ee'), '#b4d0ff', '#9cc0ff', barb=.08))
def card(p, d, n, L, w, pal, bone, bend=0., cam=.34, shape=(.62, 1., .80), ts=(0, .42, .78)):
    """One lean feather of 10 triangles: a rounded point, the edges falling away so that the light leans outwards."""
    d = unit(d); n = unit(n - d * (n @ d)); q = np.cross(d, n); t = np.array(ts); C = p + d * (t * L)[:, None] + n * (bend * L * t ** 2)[:, None]; x = np.array([-1., 0, 1]); v = (C[:, None] + q[None, None] * (np.array(shape)[:, None] * x[None] * w)[..., None] - n[None, None] * (cam * w * np.abs(x)[None] * np.array(shape)[:, None])[..., None]).reshape(-1, 3); v = np.vstack([v, p + d * L + n * bend * L - n * cam * w * .3])
    f = np.vstack([gridf(3, 3), [[6, 7, 9], [7, 8, 9]]]); m = f[0]; flip = np.cross(v[m[1]] - v[m[0]], v[m[2]] - v[m[0]]) @ n < 0
    f = f[:, ::-1] if flip else f
    if bone == 'waR' and trunk(v).min() < 1.04:      # its root lies in the body: it belongs to the breast (unseen underneath: left out)
        if n[1] < 0: return
        bone = 'chest'
    F.mesh(v, f, pal, np.r_[np.repeat(t, 3), 1.], np.r_[np.tile(np.abs(x), 3), 0.], bone, True)
def sickle(A, E, W, T, nrm, bk, ot):
    """The swallow's sickle: deep where it leaves the body, three rows of small feathers lapping each other over the arm, the long flight feathers behind."""
    A, E, W, T = map(lambda q: V(*q), (A, E, W, T)); K.pair('wa', 'chest', A); K.pair('wb', 'wa', E); K.pair('wc', 'wb', W + V(0, 0, .035)); n = unit(V(*nrm)); bk, ot = unit(V(*bk)), unit(V(*ot)); g = np.random.default_rng(11)
    for p, q, r0, r1, bn in ((A, E, .034, .025, 'waR'), (E, W, .025, .017, 'wbR'), (W, T, .017, .005, 'wcR')): K.b.slab(bn, p, q, r0, r1, n, .40, .02)
    at = lambda u: (lerp(A, E, u * 2), 'waR') if u < .5 else (lerp(E, W, u * 2 - 1), 'wbR') if u < 1 else (lerp(W, T, min(1., (u - 1) / .45)), 'wcR')
    back = lambda u: unit(bk + ot * (.14 * u if u < 1 else .14 + 1.45 * (u - 1) / .42) + V(.20 * max(0, 1 - 2.4 * u), 0, 0))
    for i in range(11):      # primaries, curving back to one point
        t = i / 10; d = unit(bk * (1 - t) ** 1.1 + ot * t ** .8); L = .72 * (.5 + .5 * t ** .9) * (.94 if i == 10 else 1); q = np.cross(d, unit(n - d * (n @ d))); sd = .10 * (1 if q @ bk > 0 else -1) * t; p = lerp(W, T, t * .96) - n * .0040 * i; w = .050 * (1 - .22 * t)
        for sg in (1, -1): card(p + n * sg * .004, d + q * sd * .5, n * sg, L, w, 'prim', 'wcR', .02 * sg, .22, (.55, 1., .72), (0, .34, .72))
        nn = unit(n - d * (n @ d)); s_ = np.linspace(.66, 1.68, 13); C = p + d * (s_ * L)[:, None] + nn * (.03 * L * s_ ** 2)[:, None] + q * (sd * L * s_ ** 2)[:, None] + n * .006; X = np.linspace(-1, 1, 5); F.pane(TP[i % 3], C[:, None] + q * (X[None] * w * 1.05)[..., None], None, {k_: np.full(65, q_) for k_, q_ in fan(p).items() if q_ > 0}, True)
    for i in range(15):      # secondaries, long at the body
        u = i / 15 * 1.03; p, bn = at(u); L = np.interp(u, [0, .12, .40, .75, 1], [.54, .62, .55, .44, .42]) * g.uniform(.97, 1.03)
        for sg in (1, -1):
            if u < .20: ROOTS.append(len(K.parts))
            card(p + bk * .035 + n * sg * (.008 - .0003 * i), back(u), n * sg, L * (.45 if sg < 0 and u < .30 else 1.), .044, 'sec', bn, .02 * sg, .22, (.66, 1., .84), (0, .36, .76))
    for r, (s0, ln, wd, hi_, num, pal) in enumerate(((-.022, .105, .029, .033, 30, 'cv0'), (.038, .140, .032, .026, 25, 'cv1'), (.105, .215, .037, .018, 20, 'cv2'))):      # three rows of coverts, staggered
        for sg in (1, -1):
            for i in range(num if sg > 0 else int(num * .6)):
                m_ = num if sg > 0 else int(num * .6); u = (i + .5 * (r % 2) + .25) / m_ * 1.36; p, bn = at(u); d = unit(back(u) + V(*g.normal(0, .045, 3))); deep = np.interp(u, [0, .15, .45, 1, 1.36], [1.25, 1.45, 1.10, .85, .42]); p = p + bk * s0 * min(deep, 1.25) * (1 if u < 1 else .5) + n * sg * hi_ * np.interp(u, [0, 1, 1.36], [1., .80, .35]); d = unit(d + n * sg * (.22 if r == 0 else .0))
                if r == 0: p = p - n * sg * (hi_ - .010) * np.interp(u, [0, 1, 1.36], [1., .80, .35]); d = unit(d + n * sg * .16)      # top and underside meet in a round front edge
                card(p, d, n * sg, ln * deep * g.uniform(.9, 1.1), wd * np.interp(u, [0, 1, 1.36], [1.1, 1., .6]) * (1.25 if sg < 0 else 1), pal, bn, -.30 if r == 0 else -.03, .40 if sg > 0 else .06)
ROOTS = []
sickle(*ARM, (-.38, .92, 0), (.05, 0, -1), (.80, .24, -.52))
RV = np.vstack([np.asarray(K.parts[i][0][0]) for i in ROOTS if i < len(K.parts)])
def half_wing(v, w, bi):      # the innermost long feathers go half with the arm, half with the breast: they swing softly and the root of the wing stays in the body
    for sg, sd in ((1, 'R'), (-1, 'L')):
        m = cKDTree(RV * V(sg, 1, 1)).query(v, workers=2)[0] < 2e-5; w[m] = 0; w[m, bi['wa' + sd]] = .56; w[m, bi['chest']] = .44
HOOKS.append(half_wing)
# the tail: a short fan of feathers, and the fork as two soft ribbons of light
for x, l, w in ((.05, .24, .040), (.16, .30, .040), (.30, .38, .036)): K.leaf(V(.012 + x * .06, Y + .030, -.41), unit(V(x, .03, -1)), (0, 1, 0), l, w * 1.25, 'prim', 'tail0', 'feather', .02, 0, .08, thick=.004, m=5, grow=False)
RL = light_of(storm_tree(3, (0, 0), (.062, 2.50), .0095, 9, .018, .11, 1) + storm_tree(9, (.012, .80), (-.070, 2.10), .0068, 6, .024, .13, 1), .002)
def ribbon(u, v): core, d, w = RL(np.c_[(u * 2 - 1) * .11, v * 2.55]); near = np.exp(-(d / .013) ** 1.2); vane = np.exp(-(d / .030) ** 2) * .55; ed_ = smooth(1., .9, np.abs(u * 2 - 1)) * smooth(0, .05, v) * smooth(1., .985, v); c = mix(mix(np.tile(hexc('#3f74ff'), (len(u), 1)), hexc('#cfe4ff'), near), hexc('#ffffff'), core); return c, c * np.max([core, near * .6, vane * .35], 0)[:, None], np.max([core, near * .75, vane], 0) * ed_
F.glass('ribbon', ribbon, 1536); R_ = even(catmull([V(.040, Y + .030, -.46), V(.14, Y + .045, -1.06), V(.27, Y - .010, -1.66), V(.30, Y + .060, -2.26), V(.46, Y + .010, -2.84)], 100), 34); K.pair('tha', 'tail0', R_[0]); K.pair('thb', 'tha', R_[11]); K.pair('thc', 'thb', R_[22]); X = np.linspace(-1, 1, 5); wd = np.interp(np.linspace(0, 1, 34), [0, .2, .7, 1], [.11, .11, .11, .11])
for nm, a, e in (('thaR', 0, 12), ('thbR', 11, 23), ('thcR', 22, 34)): F.pane('ribbon', R_[a:e, None] + V(.94, .34, 0) * (X[None] * wd[a:e, None])[..., None], np.stack(np.meshgrid(np.linspace(a / 33, (e - 1) / 33, e - a), X * .5 + .5, indexing='ij')[::-1], -1), nm, True)
K.pair('ba', 'hips', (.05, Y - .08, -.18))      # small feet tucked into the belly
F.fn('foot', lambda p, t, x, P, N: (ramp(['#ffb347', '#ffd98a'], t), 0 * t, 0 * t + .5, ramp(['#ffb347', '#ffd98a'], t) * .3))
for a in (-16, 0, 16): F.tube([V(.045, Y - .088, -.16), V(.047 + .0006 * a, Y - .118, -.21), V(.047 + .0011 * a, Y - .112, -.265)], [.011, .009, .003], 'foot', 'baR', seg=6, m=5, mirror=True)
# ------------------------------------------------------------ plumage: one colour map for skin and small lying feathers
BR = light_of(storm_tree(4, (-.42, -.040), (.02, -.082), .0068, 5, .07, .40, 1), .001)
def branch(P): c, d, w = BR(np.c_[-P[:, 2], P[:, 1] - Y]); on = smooth(.03, .06, np.abs(P[:, 0])) * smooth(-.02, .06, P[:, 2]) * smooth(.47, .42, P[:, 2]); return c * on, np.exp(-(d / .013) ** 1.2) * on
throat_ = lambda P, w=0.: smooth(1.15, .80, np.linalg.norm((P - V(0, Y - .035, .53)) / V(.115, .085, .15), axis=1) + .5 * w)
def plume(P):
    q = K.hp(P); w = noise3(P, 34., 2) - .5; y = P[:, 1] - Y; dark = ramp(['#1f2a86', '#2940ac', '#3d5ed4'], np.clip(.42 + 1.8 * y + .6 * w, 0, 1)); pale = ramp(['#dbe5ff', '#f2f6ff', '#ffffff'], np.clip(.5 + w, 0, 1)); line = np.interp(P[:, 2], [-.5, .1, .45, .56, .70], [-.05, -.020, .005, .058, .060]); c = mix(dark, pale, smooth(.012, -.014, y - line + .03 * w))
    eye_ = np.exp(-((q[:, 1] - .016) / .024) ** 2) * smooth(-.14, .0, q[:, 2]); c = mix(c, hexc('#1a2478'), eye_ * .8 * (q[:, 2] > -.2)); gold = ramp(['#ff8f22', '#ffab3c', '#ffc870'], np.clip(.5 + 1.4 * w, 0, 1)); g1 = throat_(P, w); g0 = smooth(1.15, .80, np.linalg.norm((P - V(0, Y - .035, .53)) / V(.115, .085, .15), axis=1) + .5 * w); g2 = smooth(1.2, .7, np.linalg.norm((q - V(0, .045, .125)) / V(.050, .050, .070), axis=1) + .7 * w); e_ = K.hp(EC[None])[0]; a_ = e_[1:] + V(-.028, .006); b_ = e_[1:] + V(-.112, -.018); ab = b_ - a_; pq = q[:, 1:]; t_ = np.clip((pq - a_) @ ab / (ab @ ab), 0, 1); dd = np.linalg.norm(pq - a_ - ab * t_[:, None], axis=1); drop_ = smooth(.006, -.006, dd - lerp(.030, .005, t_) - .006 * w) * smooth(.035, .060, np.abs(q[:, 0])); c = mix(c, pale, smooth(1.15, .80, np.linalg.norm((np.c_[q[:, 0] * 0, q[:, 1:]] - V(0, e_[1] - .085, e_[2] - .082)) / V(1, .058, .085), axis=1) + .25 * w) * smooth(.035, .060, np.abs(q[:, 0]))); c = mix(c, hexc('#0e1458'), drop_); z = branch(P); return mix(mix(c, gold, g1), hexc('#6fa4ff'), np.clip(z[1] * .85 - z[0], 0, 1))
F.fn('coath_', living(plume, .07, .14)); F.fn('coat_', living(plume, .08, .18, lambda P, t, a: (lambda z: hexc('#2f74ff')[None] * (z[1] * .9)[:, None] + hexc('#f0f8ff')[None] * z[0][:, None] + hexc('#ff8a1e')[None] * (throat_(P) * .30)[:, None])(branch(P)))); BP = h(0, -.030, .20)
arm_ = lambda p: p[0] > .15 and trunk(p[None])[0] > 1.22
def flow(p):
    if arm_(p): return V(.12, 0, -1)
    d = unit(p - BP); k = smooth(.30, .16, np.linalg.norm(p - K.hc)); return unit(d * k + V(0, -.05, -1))
PT = cKDTree(np.array(PUFF)); puffed = lambda P: smooth(1.35, 1.05, np.min(np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]][:, None] - np.array(PUFF), axis=2) / np.array(PR), 1))
Ps, Ns = scatter_skin(K, 40000, (0, .75, -.30), (.80, 1.40, .80), lambda P: np.interp(P[:, 2], [-.2, .2, .45, .62], [.0320, .0255, .0156, .0134]), lambda P, N: (np.linalg.norm(P - EC, axis=1) > ER * 1.12) & ~((np.abs(P[:, 0]) < .036) & (P[:, 2] > BP[2] - .012)) & ~((np.abs(P[:, 0]) > .15) & (trunk(np.c_[np.abs(P[:, 0]), P[:, 1:]]) > 1.18)) & (np.min(np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]][:, None] - np.array(PUFF), axis=2) - np.array(PR), 1) > .040), 4); hd_ = Ps[:, 2] > .44; print('head', lay(K, F, Ps[hd_ & (throat_(Ps) < .05)], Ns[hd_ & (throat_(Ps) < .05)], flow, lambda p: np.interp(p[2], [.44, .62], [.038, .028]), 'coath_', lambda p: 'head' if p[2] > .47 else 'neck', 7, eye=(EC, ER * .85), lift=.022, sit=.030, camber=.070, wide=.43)); rest = ~(hd_ & (throat_(Ps) < .05)); Ps, Ns = Ps[rest], Ns[rest]; print('feathers', lay(K, F, Ps, Ns, flow, lambda p: np.interp(p[2], [-.2, .2, .45, .62], [.072, .058, .038, .030]), 'coat_', lambda p: 'head' if p[2] > .47 else 'neck' if p[2] > .36 else 'chest' if p[2] > .03 else 'spine', 2, eye=(EC, ER * .85), lift=.034, sit=.035, camber=.100, lean=True))
# the brow: small feathers over the upper lid, running back
ex = unit(np.cross(V(0, 1, 0), EG)); ex = ex if ex[2] < 0 else -ex; ey = unit(np.cross(EG, ex)); ey = ey if ey[1] > 0 else -ey
for r_, (el, rad, num, a0, a1) in enumerate(((46, 1.11, 10, -68, 84), (57, 1.12, 9, -62, 88), (69, 1.10, 6, -50, 92))):
    for i in range(num):
        az = np.radians(a0 + (a1 - a0) * (i + .5 * (r_ % 2)) / num); el_ = np.radians(el + 7 * np.sin(np.pi * np.clip((np.degrees(az) + 62) / 150, 0, 1)) - 4); nr = (ex * np.sin(az) + EG * np.cos(az)) * np.cos(el_) + ey * np.sin(el_); d = ex * np.cos(az) - EG * np.sin(az) + ey * .12; card(EC + nr * ER * rad, d - nr * (d @ nr) - nr * .06, nr, .027 + .003 * r_, .0088, 'coath_', 'head', -.34, .30)
# the two storm clouds: the chick's down, lit from deep inside
def cloud(P): w = noise3(P, 26., 3) - .5; j = PT.query(np.c_[np.abs(P[:, 0]), P[:, 1:]], workers=2)[1]; up = (P[:, 1] - np.array(PUFF)[j, 1]) / .06; return ramp(['#1c2260', '#30397e', '#525ea6', '#8c98da', '#d8defc'], np.clip(.43 + .30 * up + .22 * (P[:, 1] - Y - .024) / .07 + .10 * w, 0, 1))
F.fn('down', living(cloud, .02, .04, lambda P, t, a: hexc('#4f8cff')[None] * (1.0 * np.clip(-(P[:, 1] - Y - .026) / .055, 0, 1) * smooth(1.05, .4, t))[:, None]))
PD, ND = scatter_skin(K, 40000, (0, Y - .12, -.52), (.20, Y + .16, -.24), .0215, lambda P, N: puffed(P) >= .5, 4); print('down', lay(K, F, PD, ND, lambda p: V(0, -.5, -1), lambda p: .029, 'down', lambda p: 'hips', 5, lift=.10, wide=.46, camber=.14, lean=True)); g2_ = np.random.default_rng(6); q_ = g2_.random(len(PD)) < .16; print('loose', lay(K, F, PD[q_], ND[q_], lambda p: V(g2_.normal() * .5, .25 + g2_.normal() * .6, -1), lambda p: .040, 'down', lambda p: 'hips', 8, lift=.50, wide=.24, lean=True))
CT = storm_tree(12, (.10, .03), (.62, .30), .0050, 5, .08, .40, 1); F.glass('cloud', cloud_paint(2, CT, .70, .36, tone=('#141a66', '#2838a0', '#3f5ad4', '#6688ee'), a0=.7, hot='#8fbcff', dim=.35), 768, .8)      # thundercloud hangs under the wings
AR = catmull([V(.11, Y + .045, .22), V(.31, Y + .135, .195), V(.54, Y + .220, .27), V(.78, Y + .280, .20)], 13); vv = np.linspace(0, 1, 6)
for bn, a, e in (('waR', 0, 5), ('wbR', 4, 9), ('wcR', 8, 13)): G = AR[a:e][None] + V(.05, 0, -1.) * (vv * .26)[:, None, None] - V(-.36, .92, 0) * .020; F.pane('cloud', G, np.stack(np.meshgrid(vv, np.linspace(a / 12, (e - 1) / 12, e - a), indexing='ij')[::-1], -1), {k_: np.tile([fan(AR[q_])[k_] for q_ in range(a, e)], (6, 1)).ravel() for k_ in ('chest', 'waR', 'wbR', 'wcR')}, True)
drops(K, F, ((.34, Y - .30, .30, 1.), (-.22, Y - .27, .42, .8), (.55, Y - .30, -.05, .9), (-.28, Y - .34, .10, 1.), (.10, Y + .36, -.30, .7)), .015, 'chest')
K.coat('#3553cc', '#3049bc', '#eaf0ff', 'feather', .030, .3, marks=[lambda A, N, q, P: (np.ones(len(P)), plume(P) * .9, 0.), lambda A, N, q, P: (puffed(P), cloud(P), 0.), lambda A, N, q, P: (lambda z: (np.maximum(z[0], z[1]), hexc('#a9d4ff'), .9))(branch(P)), lambda A, N, q, P: (smooth(.115, .16, A[:, 0]), hexc('#3450c0'), 0.), lambda A, N, q, P: (throat_(P), hexc('#f58a20'), .30)], bellyw=.10, tone=.12, gap=.30, mouthc='#3a1a20')
K.pose = {'hips': [-.06, .12, -.72], 'chest': [-.04, .04, .14], 'waL': [0, .30, 0], 'neck': [.0, .0, .0], 'head': [.04, .19, .32], 'tail0': [-.05, -.06, 0]}
wonder(K, trace='sparks', power=(0, Y, .3), reach=.3)
from solid import solid; solid(K)
N_ = {}
for q_ in K.parts: k_ = (q_[2][:2], len(q_[0][1]) > 40); N_[k_] = N_.get(k_, 0) + len(q_[0][1]) * (2 if q_[3] else 1)
print('tris', sum(N_.values()), sorted(N_.items(), key=lambda z: -z[1])[:14], 'glass', sum(len(g_[1]) for q_ in F.GL.values() for g_ in q_['g']))
F.save(res=.0065, tris=3100)
