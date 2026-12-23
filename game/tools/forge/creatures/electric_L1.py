"""ELECTRIC L1. BRONTAVIS, the weather with a face.
Power: the old harbour bell. It hangs in the open breast, held by nothing, between ribs of white lightning; each stroke lights the coast, and on The Day Without Thunder it is the only thing that sounds.
One idea: a storm went down into the sea for a town's bell and never talks about it.
Impossible body: a thunderstorm that walks. The wings are two fronts with towers above and rain below, the arm bones in them are standing lightning, the tail is falling rain.
Face: a white mask, high up and small, calm, with gold eyes that never blink first.
Differs from the class: by far the largest, a wall with a small head; the gulls round his breast show how large. 09 is the same bird in small and says so.
Motif: the arch, big (wings), medium (ribs), small (bell). 55 navy, 25 violet cloud, 12 white, 8 gold."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_L1'); GLOW = '#f7c83a'; F = Volt(K, ('#5f86ff', '#e6eeff')); g = np.random.default_rng(1)
H = .74; K.bird(ht=1.50, body=(.40, .44, .60), pitch=40, neck=[(0, 2.13, .50), (0, 2.36, .60), (0, 2.52, .74)], head=(0, 2.60, .84), H=H, legs=1.15, legr=1.75, foot=2.6, stance=1.05, nr=(.30, .21, .165), knee=.16)
b, B = K.b, K.b.bone; h = K.h; bc, fw, up = K.bc, K.bf, K.bu
K.pal('beak', ['#fff0b8', '#f7c83a', '#a86a12'], glow=(.03, .10), rough=.4)
K.beak([(.060, .150), (.070, .270), (.040, .390), (-.050, .465), (-.165, .470)], r=(.165, .165, .200), width=.070)
b.cap('head', h(.030, .100, .200), h(.170, .135, .080), .030 * H, .032 * H, .02 * H); b.ell('head', h(.095, -.045, .085), V(.080, .085, .11) * H, .04 * H); b.cap('head', h(0, .13, .12), h(0, .17, -.12), .05 * H, .05 * H, .05 * H)
for s_, y in ((.13, .0),): b.cap('hips', bc - fw * .18 + V(.21, -.18, 0), V(.235, .78, .02), .20, .10, .10)          # feathered thighs
# the open breast
CV = V(0, 1.70, .52); b.cut('chest', CV + V(0, 0, .06), V(.215, .300, .30), .06); K.freeze()
i0 = len(b.p); free = lambda P: (np.linalg.norm((P - CV) / V(.31, .40, .60), axis=1) > 1.) & (np.linalg.norm((P - K.hc) / V(1, 1, 1.2), axis=1) > .26)
for gap, r0, k_, seed in ((.21, .140, .080, 2), (.115, .066, .036, 5), (.058, .030, .014, 8)):
    P, N = scatter_skin(K, 20000, (0, .85, -.9), (.8, 2.6, 1.1), gap, lambda P, N: free(P) & (P[:, 1] + .5 * (P[:, 2] < 0) > .98), seed)
    for p, n in zip(P, N): r = r0 * g.uniform(.72, 1.25) * (1 - .35 * smooth(2.0, 2.45, p[1])); p = p * V(p[0] > .05, 1, 1); b.ell('neck' if p[1] > 2.08 and p[2] > .2 else 'chest' if p @ fw > bc @ fw else 'hips', p + n * r * .12 + V(0, .05, 0) * r, V(1, .95, 1) * r, k_)
    K.freeze()
CLOUD = np.array([[*q[2:5], max(q[5:8])] for q in b.p[i0:]]); CT = cKDTree(CLOUD[:, :3])
K.look('noble', at=(.115, .042, .165), look=(.58, .0, .80), size=.098, top='#ffc22a', low='#fffbe0', tilt=10, lid=.014, pupil='#1c1430', lash='#101233', slit=.32, tall=.32, iris=(.05, .0, .84), glow=1.); F.eyes(pupil=(.32, .32), glow=1.1); K.freeze()
CP = ('#0f1638', '#212c62', '#4a4a98', '#968fd2', '#ece8ff')
# ------------------------------------------------------------ ribs of lightning and the bell
for i in range(4):
    y = 1.93 - .145 * i; w_ = [.245, .275, .270, .225][i]; P = catmull([V(w_ * .95, y + .10, .36), V(w_ * 1.12, y + .06, .60), V(w_ * .92, y + .0, .80), V(w_ * .42, y - .05, .90)], 30); d = F.zig(P[0], P[-1], .05, 5 + i, 4); P = P + np.interp(np.linspace(0, 1, 30)[:, None] * 0 + np.linspace(0, 1, 30)[:, None], [0, 1], [0, 0]); F.tube(P, np.interp(np.linspace(0, 1, 30), [0, .5, 1], [.026, .022, .002]), 'vcore', 'chest', seg=8, mirror=True, raw=True); F.ribbon('halo', P, .085, 'chest', cross=2, mirror=True)
K.pal('bell', ['#6a4212', '#c08a24', '#f7c83a', '#fff2c0'], glow=(.06, .22), rough=.32); BO = V(0, 1.86, .60); B('veil4', 'chest', BO)
pr = PchipInterpolator([0, .06, .14, .35, .70, .90, 1.], [.012, .045, .062, .078, .104, .138, .152]); u = np.linspace(0, 1, 26); F.tube(BO - V(0, 1, 0) * (u * .27)[:, None], pr(u), 'bell', 'veil4', seg=28, raw=True, cap=False); F.tube(BO - V(0, 1, 0) * ((1 - u) * .27)[:, None], pr(1 - u) * .93, 'bell', 'veil4', seg=28, raw=True, cap=False)
F.tube([BO - V(0, y, 0) for y in (.255, .270, .285)], [.150, .160, .150], 'bell', 'veil4', seg=28); F.tube([BO - V(0, y, 0) for y in (.10, .15, .160)], [.108, .108, .108], 'bell', 'veil4', seg=4) if False else None
F.tube([BO + V(0, .045 * np.cos(a), .0) + V(.034 * np.sin(a), .035, 0) for a in np.linspace(-2.6, 2.6, 14)], [.010] * 14, 'bell', 'veil4', seg=8); F.tube([BO - V(0, .05, 0), BO - V(0, .24, 0)], [.008, .010], 'bell', 'veil4', seg=6); K.ball(BO - V(0, .30, 0), .036, 'bell', 'veil4', False)
def glow_(u, v): r = np.hypot(u * 2 - 1, v * 2 - 1); a = np.exp(-(r / .45) ** 2) * smooth(1, .7, r); c = mix(np.tile(hexc('#ff9f2a'), (len(u), 1)), hexc('#ffeaa8'), np.exp(-(r / .25) ** 2)); return c, c * .9, a * .75
F.glass('bglow', glow_, 256); w3 = np.linspace(-1, 1, 3); F.pane('bglow', BO + V(0, -.13, -.17) + (V(1, 0, 0)[None, None] * w3[None, :, None] + V(0, 1, 0)[None, None] * w3[:, None, None]) * .30, None, 'chest')
# ------------------------------------------------------------ the wings: two fronts. towers above, long feathers of cloud and rain below
ARM = even(catmull([V(.24, 1.98, .22), V(.80, 2.42, .10), V(1.55, 2.58, .26), V(2.25, 2.30, .22), V(2.75, 1.78, .02)], 100), 40); W = np.linalg.norm(np.diff(ARM, axis=0), axis=1).sum(); HH, y0 = 2.15, 1.45
def wsegs(k, sd):
    r = np.random.default_rng(sd); S_ = [((x, y0 + .02), (x + W / 7, y0 + .02), lerp(.24, .09, x / W) * k, lerp(.24, .09, (x + W / 7) / W) * k) for x in np.arange(6) * W / 7 + .10]
    for x, t in ((.30, .22), (.75, .40), (1.20, .46), (1.65, .34), (2.1, .20)): S_.append(((x, y0 + .08), (x - .06, y0 + t * k), .17 * k, .13 * k))
    for i in range(11): t = i / 10; x = lerp(.12, W - .16, t); l = lerp(.72, 1.22, np.sin(np.pi * min(1, t * .85 + .12)) ** 1.2) * (1 - .25 * t) * r.uniform(.92, 1.08); S_.append(((x, y0 - .02), (x + lerp(.02, .52, t ** 1.4), y0 - l), .155 * k, .022))
    return S_
F.glass('wingA', cumulus(wsegs(1., 3), W, HH, CP, 7, 5, .10, bolts=[flashes((.95, y0 + .30), (1.35, y0 - .80), .16, 4), flashes((1.95, y0 + .05), (2.25, y0 - .72), .16, 12, 1)], core=.0125, hot='#6f8cff', rain=.62, lean=.12, tone=.44, sun=(-.2, .9)), 1536); F.glass('wingB', cumulus(wsegs(.86, 9), W, HH, ('#0c1230', '#1a2352', '#383a7e', '#6a66b4', '#a8a2e0'), 19, 5, .11, rain=0., tone=.40), 1024)
K.pair('wa', 'chest', ARM[0]); K.pair('wb', 'waR', ARM[17]); vv = np.linspace(0, 1, 14); t4 = np.linspace(0, 1, 40)
for nm, dz in (('wingB', -.20), ('wingA', .0)):
    D = unit3(np.stack([.10 + .22 * t4, 1. + 0 * t4, .18 + .10 * np.sin(np.pi * t4)], 1)); Gw = ARM[:, None] + V(0, 0, dz) + D[:, None] * ((vv - y0 / HH) * HH)[None, :, None] + V(0, 0, 1)[None, None] * (-.30 * np.clip(y0 / HH - vv, 0, 1) ** 1.5)[None, :, None]; Uw = np.stack(np.meshgrid(t4, vv, indexing='ij'), -1); F.pane(nm, Gw[:18], Uw[:18], 'waR', True); F.pane(nm, Gw[17:], Uw[17:], 'wbR', True)
AR = ARM + V(0, 0, .035); jg = F.zig(AR[0], AR[17], .10, 3, 5); jh = F.zig(AR[17], AR[33], .10, 8, 5)
for P_, bn, r0, r1 in ((jg, 'waR', .040, .030), (jh, 'wbR', .030, .004)): P_ = even(P_, 40); F.tube(P_, np.linspace(r0, r1, 40), 'vcore', bn, seg=8, mirror=True, raw=True); F.ribbon('halo', P_, r0 * 3.4, bn, cross=2, mirror=True)
# ------------------------------------------------------------ the tail is rain
T0 = K.tail[0]; TL = even(catmull([T0 + V(0, .10, .10), T0 + V(0, .06, -.35), T0 + V(0, -.02, -.80), T0 + V(0, .06, -1.25)], 60), 22); WT = np.linalg.norm(np.diff(TL, axis=0), axis=1).sum(); Ty = float(T0[1]); HT = Ty + .22; yt = Ty - .04
F.glass('rainA', cumulus([((.06, yt), (.60, yt + .02), .20, .19), ((.60, yt + .02), (WT - .16, yt), .18, .06), ((.35, yt), (.45, yt - .32), .13, .03), ((.70, yt), (.85, yt - .30), .12, .03)], WT, HT, CP, 23, 8, .10, rain=.95, lean=-.18, hot='#6f8cff', bolts=[flashes((.40, yt), (.80, yt - .50), .15, 6, 1)]), 1024)
B('veil1', 'hips', T0); q22 = np.linspace(0, 1, 22)
for a in (0, 38, -38): d = V(np.sin(np.radians(a)), 0, 0); Gt = TL[:, None] * V(1, 0, 1) + d[None, None] * (np.linspace(0, .9, 22) ** 1.2)[:, None, None] + V(0, 1, 0)[None, None] * (np.linspace(.02, HT, 9))[None, :, None]; F.pane('rainA', Gt, np.stack(np.meshgrid(q22, np.linspace(0, 1, 9), indexing='ij'), -1), 'veil1')
# ------------------------------------------------------------ crest: the storm behind the mask
K.pal('crest', ['#f4f6ff', '#c9d2ff', '#6f7fe0', '#2a2f7a'], glow=(.10, .35), rough=.7); K.pal('gold', ['#a86a12', '#f7c83a', '#fff0b0'], glow=(.05, .25), rough=.4)
for i, (x, y, l, w_) in enumerate(((0, .175, .50, .050), (.060, .160, .46, .046), (.115, .120, .40, .042), (.150, .060, .32, .036))): p, n = K.hit(h(0, .02, -.02), V(x, y, -.02), .5); K.leaf(p - n * .02, unit(V(x * 1.6, .55 - .10 * i, -1)), n, l, w_, 'crest', 'head', 'bolt' if i in (0, 2) else 'blade', bend=.18, fold=.2, mirror=i > 0, zig=.5 if i in (0, 2) else 0)
# ------------------------------------------------------------ gulls, to show how large he is
K.pal('gull', ['#ffffff', '#dfe8ff'], glow=(.15, .15), rough=.9); GC_ = V(0, 1.45, .75)
for i in range(4):
    a = np.radians((20, 95, 170, 300)[i]); p = GC_ + V(np.sin(a) * 1.05, (.10, -.12, .05, .0)[i], np.cos(a) * 1.05); B(f'orb{i+1}', 'root', p); tn = V(np.cos(a), 0, -np.sin(a)); ou = V(np.sin(a), 0, np.cos(a))
    for s_ in (1, -1): K.leaf(p, unit(ou * s_ + V(0, .45, 0) - tn * .25), V(0, 1, 0), .085, .013, 'gull', f'orb{i+1}', 'blade', bend=-.35, mirror=False, m=7)
    F.tube([p - tn * .035, p, p + tn * .035], [.002, .009, .002], 'gull', f'orb{i+1}', seg=6, m=6)
# ------------------------------------------------------------ plumage and mask
def cloudskin(P, N):
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d, j = CT.query(A, k=6, workers=2); on = smooth(.035, .008, (d - CLOUD[j, 3]).min(1)) * free(P * V(1, 1, 1)); n1, n2 = noise3(P, 4., 4) - .5, noise3(P, 18., 3) - .5; li, re = boil(P, N, .17); c = ramp(list(CP), np.clip(.34 + .16 * N[:, 1] + .28 * (P[:, 1] - 1.6) + .20 * n1 + .62 * li, 0, 1)); dl = np.linalg.norm((P - CV - V(0, 0, .2)) / V(1, 1.1, 1), axis=1); w = np.exp(-(np.maximum(dl - .30, 0) / .14) ** 2) * .5; c = mix(c, hexc('#ffb85a'), w * .6); return on, c, .026 * re, c * .05 + hexc('#ff9a3a') * (w * .20)[:, None]
sk0 = K._skin
def skin(P, N): c, hm, ro, em = sk0(P, N); on, c2, h2, e2 = cloudskin(P, N); w = on[:, None]; return c * (1 - w) + c2 * w, hm * (1 - on) + h2 * on, np.maximum(ro, on * .95), em * (1 - w) + e2 * w
K._skin = skin
mask = lambda A, N, q, P: (smooth(.06, .085, q[:, 2] + .35 * np.abs(q[:, 0]) - .5 * np.maximum(-q[:, 1] - .03, 0)) * smooth(-.19, -.15, q[:, 1]) * smooth(.185, .165, q[:, 1]), hexc('#f4f3fb'), .10)
tear = lambda A, N, q, P: (smooth(.018, .010, np.abs(np.abs(q[:, 0]) - (.105 - .10 * (q[:, 1] + .0) * 0) - .10 * (-q[:, 1]) * .3)) * smooth(-.17, -.12, q[:, 1]) * (q[:, 1] < .02) * (q[:, 2] > .05), hexc('#f7c83a'), .35)
cav = lambda A, N, q, P: (smooth(1.12, .92, np.linalg.norm((P - CV - V(0, 0, .06)) / V(.215, .30, .30), axis=1)), hexc('#1a0f30'), 0.); cavg = lambda A, N, q, P: (smooth(1.12, .92, np.linalg.norm((P - CV - V(0, 0, .06)) / V(.215, .30, .30), axis=1)) * smooth(.75, .45, P[:, 2]) * .75, hexc('#ff9a3a'), .35)
K.coat('#26316e', '#18204e', '#121739', 'feather', .045, .55, marks=[mask, K.m_head('#101433', (.115, .045, .150), (.095, .070, .10), .4), tear, K.m_region('#4a4fa0', (.23, .95, .05), (.12, .30, .16), .5), cav, cavg], legs='#c08a24', tone=.22, gap=.35, mouthc='#1a1030')
K.pose = {'hips': [.02, 0, 0], 'chest': [0, .06, 0], 'neck': [.06, .14, 0], 'head': [.20, .22, .05], 'waR': [0, .30, -.12], 'wbR': [0, .22, -.10], 'waL': [0, .22, .05], 'wbL': [0, .12, .08], 'baR': [-.38, 0, 0], 'bbR': [.36, 0, 0], 'baL': [.16, 0, 0]}
wonder(K, trace='sparks', power=tuple(BO - V(0, .13, 0)), reach=.55)
F.save(res=.0125, tris=70000)
