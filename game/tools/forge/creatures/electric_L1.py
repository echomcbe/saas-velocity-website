"""ELECTRIC L1. BRONTAVIS, the weather with a face.
Power: the old harbour bell. It hangs in the open breast, held by nothing, between curved bone and cloud; each stroke lights the coast, and on The Day Without Thunder it is the only thing that sounds.
One idea: a storm went down into the sea for a town's bell and never talks about it.
Impossible body: a thunderstorm that flies. The wings are two fronts with towers above and rain below, the arm bones in them are standing lightning, the tail is a curtain of falling rain.
Face: small, sharp and storm-dark, calm, with gold eyes that never blink first.
Differs from the class: by far the largest, wings like a coastline and a small head. 09 is the same bird in small and says so.
Motif: the arch, big (wings), medium (ribs), small (bell). 55 navy, 25 violet cloud, 12 white, 8 gold."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_L1'); GLOW = '#f7c83a'; F = Volt(K, ('#5f86ff', '#e6eeff')); g = np.random.default_rng(1)
H = 1.50; K.lift = 1.10; K.bird(ht=1.50, body=(.46, .48, .88), pitch=9, neck=[(0, 1.90, .98), (0, 2.02, 1.32), (0, 2.10, 1.64)], head=(0, 2.12, 2.00), H=H, legs=.62, legr=.95, foot=1.15, stance=1.0, nr=(.42, .38, .35, .31), knee=.10); K.b.ell('chest', V(0, 1.52, .52), V(.54, .60, .56), .10)
b, B = K.b, K.b.bone; h = K.h; bc, fw, up = K.bc, K.bf, K.bu
K.pal('beak', ['#c8963a', '#5a4a52', '#1c1a34'], rough=.5)
K.beak([(.026, .130), (.036, .250), (.022, .335), (-.022, .392), (-.082, .400)], r=(.112, .088, .265), width=.046, low=[(-.034, .13), (-.038, .235), (-.050, .315)]); K.b.cap('head', K.h(0, .004, .10), K.h(0, .002, .225), .078 * H, .058 * H, .05 * H)
b.cap('head', h(.034, .054, .250), h(.146, .078, .060), .030 * H, .040 * H, .016 * H); b.cap('head', h(.146, .078, .060), h(.140, .112, -.16), .040 * H, .034 * H, .04 * H); b.ell('head', h(.070, -.045, .080), V(.080, .075, .12) * H, .05 * H); b.cap('head', h(0, .10, .10), h(0, .12, -.20), .06 * H, .05 * H, .08 * H)
for s_, y in ((.13, .0),): b.cap('hips', bc - fw * .18 + V(.17, -.20, 0), V(.17, 1.16, -.05), .17, .08, .10)          # feathered thighs
# the open breast
CV = V(0, 1.44, .70); b.cut('chest', CV + V(0, 0, .06), V(.365, .470, .43), .05); K.freeze()
i0 = len(b.p); free = lambda P: (np.linalg.norm((P - CV - V(0, -.03, .20)) / V(.52, .66, .86), axis=1) > 1.) & (np.linalg.norm((P - K.hc) / V(1, 1, 1.2), axis=1) > .50)
EG = unit(V(.70, -.04, .71)); ER = .046 * H; EC = seat(K, h(.03, .026, .10), EG, ER); socket(K, 'head', EC, EG, ER, (1.0, .54), lid=1.26, k=.014); K.freeze(); ball_eye(F, 'eye_', EC, EG, ER, ('#7a3a08', '#f0a21c', '#fff0b0'), pupil=(.44, .44), size=.95, glow=1.7)
Fl = Fleece(F, {'top': ('#34407e', '#5f5fae', '#9a94d8', '#d2ccf8', '#ffffff'), 'mid': ('#1c2656', '#383f86', '#625fae', '#968fd2', '#d4ccf6'), 'low': ('#111840', '#212c62', '#3c4286', '#6462ac', '#9a94d2'), 'lit': ('#2c2a70', '#5a54b8', '#9c8ae0', '#e2bfae', '#fbe6c4')}, hot='#ffd27a')
P, N = scatter_skin(K, 20000, (0, .85, -1.2), (.8, 2.42, 1.6), .185, lambda P, N: free(P), 4)
for p, n in zip(P, N): y = p[1] + .14 * n[1] + g.uniform(-.1, .1); m_ = p[0] < .05; p = p * V(not m_, 1, 1); sz = g.uniform(.66, .86) * (1 - .45 * smooth(1.0, 1.5, p[2])); Fl.tuft(p, n * V(not m_, 1, 1), (0, 1, -.2), sz, 'lit' if np.linalg.norm((p - CV) / V(1, 1, 1.3)) < 0. else 'top' if y > 1.80 else 'mid' if y > 1.32 else 'low', 'neck' if p[1] > 1.62 and p[2] > .86 else 'chest' if p @ fw > bc @ fw else 'hips', mirror=not m_, dome=.22, stand=.70)
print('fleece', len(P))
CP = ('#10153c', '#262c68', '#5450a6', '#a198de', '#f4f0ff')
# ------------------------------------------------------------ ribs of lightning and the bell
K.pal('bone', ['#2a2750', '#7f78a8', '#cfc8e4'], rough=.8)
for i, el in enumerate((.44, .14, -.16, -.46)):   # four strong ribs: they lie in the wall of the breast, come round from the flank and stop where the bell needs its opening
    ph = np.radians(np.linspace(124, [62, 56, 56, 64][i], 34)); e_ = el - .16 * np.linspace(0, 1, 34) ** 2; P = V(0, 1.52, .52) + np.stack([.560 * np.sin(ph) * np.cos(e_), .62 * np.sin(e_), .585 * np.cos(ph) * np.cos(e_)], 1); F.tube(P, np.interp(np.linspace(0, 1, 34), [0, .35, .8, 1], [.040, .050, .034, .012]), 'bone', 'chest', seg=10, mirror=True, raw=True, up=(0, 1, 0), flat=.62)
K.pal('iron', ['#120d0c', '#2a1c14', '#4a3420'], rough=.7)
def bronze(p, t, x, P, N):   # an old storm bell: near black bronze, worn bright at the lip, green in the hollows, and light in the cracks the lightning made
    n1 = noise3(P, 5., 4) - .5; n2 = noise3(P, 34., 3) - .5; c = ramp(['#140d08', '#2c1d10', '#4e3419', '#7e5a2c'], np.clip(.34 + .75 * n1 + .45 * n2, 0, 1)); c = mix(c, hexc('#24524c'), smooth(.02, .16, n1 - n2 * .5) * .60); band = np.exp(-((t - .30) / .012) ** 2) + np.exp(-((t - .36) / .008) ** 2) + np.exp(-((t - .84) / .014) ** 2); c = mix(c, hexc('#b98c48'), np.clip(band + smooth(.95, .99, t), 0, 1) * .55)
    q = P + .05 * np.stack([noise3(P + 3., 9., 2), noise3(P + 7., 9., 2), noise3(P + 11., 9., 2)], 1); r1 = np.abs(noise3(q, 4.2, 2) - .5); lim = smooth(.50, .68, noise3(P + 20., 3.2, 2)); cr = smooth(.010, .003, r1) * lim; gl = np.exp(-(r1 / .016) ** 2) * lim; c = mix(c, hexc('#ffb23a'), gl * .45); c = mix(c, hexc('#fff3c8'), cr)
    return c, .004 * band - .006 * cr + .003 * n2, np.full(len(t), .82), hexc('#ff9420')[None] * (gl * .40)[:, None] + hexc('#ffe9a8')[None] * cr[:, None]
F.fn('bell', bronze); BO = V(0, 1.71, .90); BK = 2.05; B('veil4', 'chest', BO)
pr = PchipInterpolator([0, .06, .14, .35, .70, .90, 1.], [.012, .045, .062, .078, .104, .138, .152]); u = np.linspace(0, 1, 26); F.tube(BO - V(0, 1, 0) * (u * .27 * BK)[:, None], pr(u) * BK, 'bell', 'veil4', seg=28, raw=True, cap=False); F.tube(BO - V(0, 1, 0) * ((1 - u) * .27 * BK)[:, None], pr(1 - u) * .93 * BK, 'bell', 'veil4', seg=28, raw=True, cap=False)
F.tube([BO - V(0, y * BK, 0) for y in (.255, .270, .285)], [.150 * BK, .160 * BK, .150 * BK], 'bell', 'veil4', seg=28); F.tube([BO - V(0, y, 0) for y in (.10, .15, .160)], [.108, .108, .108], 'bell', 'veil4', seg=4) if False else None
F.tube([BO + V(0, .045 * np.cos(a), .0) + V(.034 * np.sin(a), .035, 0) for a in np.linspace(-2.6, 2.6, 14)], [.010] * 14, 'bell', 'veil4', seg=8); F.tube([BO - V(0, .05, 0), BO - V(0, .24 * BK, 0)], [.012, .016], 'bell', 'veil4', seg=6); K.ball(BO - V(0, .30 * BK, 0), .075, 'bell', 'veil4', False)
def glow_(u, v): r = np.hypot(u * 2 - 1, v * 2 - 1); a = np.exp(-(r / .45) ** 2) * smooth(1, .7, r); c = mix(np.tile(hexc('#ff9f2a'), (len(u), 1)), hexc('#ffeaa8'), np.exp(-(r / .25) ** 2)); return c, c * .9, a * .75
F.glass('bglow', glow_, 256); w3 = np.linspace(-1, 1, 3); F.pane('bglow', BO + V(0, -.20, -.20) + (V(1, 0, 0)[None, None] * w3[None, :, None] + V(0, 1, 0)[None, None] * w3[:, None, None]) * .66, None, 'chest')
F.bolt(V(.50, 1.90, 1.00), BO + V(.05, -.30 * BK, .07), .0150, 'chest', forks=3, amp=.16, seed=17, fork=.40, thin=.8, glow=4.5, deep=1)      # the bolt that rings it
# ------------------------------------------------------------ the wings: two fronts. towers above, long feathers of cloud and rain below
ARM = even(catmull([V(.26, 1.84, .26), V(.90, 2.58, .12), V(1.85, 2.98, .22), V(2.75, 2.72, .16), V(3.40, 2.02, -.06)], 100), 40); W = np.linalg.norm(np.diff(ARM, axis=0), axis=1).sum(); HH, y0 = 3.55, 2.78
def wsegs(k, sd):
    r = np.random.default_rng(sd); S_ = [((x, y0 + .02), (x + W / 7, y0 + .02), lerp(.34, .13, x / W) * k, lerp(.34, .13, (x + W / 7) / W) * k) for x in np.arange(6) * W / 7 + .10]
    for x, t in ((.30, .22), (.75, .40), (1.20, .46), (1.65, .34), (2.1, .20)): S_.append(((x, y0 + .08), (x - .06, y0 + t * k), .17 * k, .13 * k))
    for i in range(11): t = i / 10; x = lerp(.12, W - .16, t); l = lerp(1.45, 2.45, np.sin(np.pi * min(1, t * .85 + .12)) ** 1.2) * (1 - .25 * t) * lerp(.45, 1., min(1, t / .32)) * r.uniform(.92, 1.08); S_.append(((x, y0 - .02), (x + lerp(.02, .85, t ** 1.4), y0 - l), .215 * k, .030))
    return S_
F.glass('wingA', softcloud(wsegs(1., 3), W, HH, CP, 7, 1500, puff=.30, foot=.22, torn=.75, rain=.80, inner=veins([flash((1.30, y0 + .20), (1.95, y0 - 1.75), .10, 4)], '#6f8cff', .0070)), 1536); F.glass('wingB', softcloud(wsegs(.86, 9), W, HH, ('#0c1230', '#1a2352', '#383a7e', '#6a66b4', '#a8a2e0'), 19, 1000, puff=.30, foot=.22, torn=.60), 1024)
K.pair('wa', 'chest', ARM[0]); K.pair('wb', 'wa', ARM[17]); vv = np.linspace(0, 1, 22); t4 = np.linspace(0, 1, 40)
for nm, dz in (('wingB', -.20), ('wingA', .0)):
    D = unit3(np.stack([.10 + .22 * t4, 1. + 0 * t4, .18 + .10 * np.sin(np.pi * t4)], 1)); Gw = ARM[:, None] + V(0, 0, dz) + D[:, None] * ((vv - y0 / HH) * HH)[None, :, None] + V(0, 0, 1)[None, None] * (-.30 * np.clip(y0 / HH - vv, 0, 1) ** 1.5)[None, :, None]; Uw = np.stack(np.meshgrid(t4, vv, indexing='ij'), -1); F.pane(nm, Gw[:19], Uw[:19], 'waR', True); F.pane(nm, Gw[16:], Uw[16:], 'wbR', True)      # they overlap at the elbow, or a gap opens when it bends
AR = ARM + V(0, 0, .035); jg = F.zig(AR[0], AR[17], .10, 3, 5); jh = F.zig(AR[17], AR[33], .10, 8, 5)
for P_, bn, r0, th_, sd in ((jg, 'waR', .0240, .72, 5), (jh, 'wbR', .0172, .10, 9)): F.bolt(P_[0], P_[-1], r0, bn, forks=4, amp=.14, seed=sd, fork=.55, thin=th_, sag=(.25, -.9, 0), glow=4., mirror=True, pts=even(P_, 36), deep=1)      # starts in the shoulder, branches down into the feathers
# ------------------------------------------------------------ the tail is rain
T0 = K.tail[0]; TL = even(catmull([T0 + V(0, .10, .15), T0 + V(0, .10, -.70), T0 + V(0, .04, -1.60), T0 + V(0, .14, -3.10)], 60), 22); WT = np.linalg.norm(np.diff(TL, axis=0), axis=1).sum(); Ty = float(T0[1]); HT = Ty + .22; yt = Ty - .04
F.glass('rainA', softcloud([((.06, yt), (.90, yt + .02), .24, .24), ((.90, yt + .02), (WT - .25, yt), .23, .08), ((.35, yt), (.50, yt - .55), .16, .03), ((.80, yt), (1.0, yt - .62), .16, .03), ((1.25, yt), (1.5, yt - .55), .14, .02), ((1.75, yt), (2.05, yt - .42), .12, .02)], WT, HT, CP, 23, 1100, puff=.17, foot=.30, torn=.45, rain=1.2, inner=veins([flashes((.40, yt), (.80, yt - .50), .15, 6, 1)], '#6f8cff', .0085)), 1024)
B('veil1', 'hips', T0); q22 = np.linspace(0, 1, 22)
for a in (0, 38, -38): d = V(np.sin(np.radians(a)), 0, 0) * 1.5; Gt = TL[:, None] * V(1, 0, 1) + d[None, None] * (np.linspace(0, .9, 22) ** 1.2)[:, None, None] + V(0, 1, 0)[None, None] * (np.linspace(.02, HT, 9))[None, :, None]; F.pane('rainA', Gt, np.stack(np.meshgrid(q22, np.linspace(0, 1, 9), indexing='ij'), -1), 'veil1')
# ------------------------------------------------------------ crest: the storm behind the mask
K.pal('crest', ['#1c2050', '#343c88', '#6f7fe0', '#c9d2ff'], glow=(.0, .30), rough=.7); K.pal('gold', ['#a86a12', '#f7c83a', '#fff0b0'], glow=(.05, .25), rough=.4)
# his sign: the brow does not end. It runs back over the skull into a crown of long storm blades, highest in the middle, each with a thread of light in it
def p_crown(p, t, x, P, N): a = np.abs(x * 2 - 1); n1 = noise3(P, 9., 3) - .5; c = ramp(['#1a2054', '#2e3a8c', '#5b6cd0', '#dfe8ff'], np.clip(.06 + .80 * t ** 1.2 + .20 * n1, 0, 1)); br = .5 + .5 * np.cos((t * 40 - a * 5) * 2 * np.pi); sh = smooth(.11, .04, a) * smooth(1., .9, t); c = mix(c, hexc('#f2f7ff'), sh * .9); return c * (.90 + .10 * br)[:, None], .0016 * br, np.full(len(t), .7), hexc('#dbe8ff')[None] * (sh * .9)[:, None] + hexc('#4a78ff')[None] * (np.exp(-(a / .30) ** 2) * .40 * smooth(0, .3, t))[:, None]
F.fn('crown', p_crown)
for i, (x, y, z, l, w_, ou, up_) in enumerate(((0, .16, .02, 1.12, .070, 0, .62), (.055, .15, .03, 1.02, .066, .16, .50), (.100, .12, .01, .88, .060, .32, .34), (.130, .08, -.02, .70, .052, .46, .16), (.140, .03, -.06, .52, .044, .56, -.02))):
    p, n = K.hit(h(0, .02, z), V(x, y, 0), .5); l *= 1.30; w_ *= 1.30; d = unit(V(ou, up_, -1)); t = np.linspace(0, 1, 15); C_ = p - n * .03 + d * (t * l)[:, None] + V(0, 1, 0) * (.20 * l * t ** 2 * (1 if i < 3 else .5))[:, None]; W_ = np.interp(t, [0, .12, .45, .8, 1], [.55, 1., .82, .36, .01]) * w_; F.tube(C_, W_, 'crown', 'head', seg=14, mirror=i > 0, raw=True, up=tuple(np.cross(d, unit(n + V(.001, 0, 0)))), flat=.22)
# ------------------------------------------------------------ plumage and mask
def cloudskin(P, N):
    li, re = boil(P, N, .30); on = smooth(1.0, 1.25, P[:, 1]) * smooth(2.62, 2.45, P[:, 1]) * free(P); return on, ramp(list(CP), np.clip(.26 + .14 * N[:, 1] + .26 * (P[:, 1] - 1.6) + .55 * li, 0, 1)), .02 * re, 0 * P
sk0 = K._skin
def skin(P, N): c, hm, ro, em = sk0(P, N); on, c2, h2, e2 = cloudskin(P, N); w = on[:, None]; return c * (1 - w) + c2 * w, hm * (1 - on) + h2 * on, np.maximum(ro, on * .95), em * (1 - w) + e2 * w
K._skin = skin
mask = lambda A, N, q, P: (smooth(.06, .085, q[:, 2] + .35 * np.abs(q[:, 0]) - .5 * np.maximum(-q[:, 1] - .03, 0)) * smooth(-.19, -.15, q[:, 1]) * smooth(.185, .165, q[:, 1]), hexc('#f4f3fb'), .10)
tear = lambda A, N, q, P: (smooth(.018, .010, np.abs(np.abs(q[:, 0]) - (.105 - .10 * (q[:, 1] + .0) * 0) - .10 * (-q[:, 1]) * .3)) * smooth(-.17, -.12, q[:, 1]) * (q[:, 1] < .02) * (q[:, 2] > .05), hexc('#f7c83a'), .35)
cav = lambda A, N, q, P: (smooth(1.12, .92, np.linalg.norm((P - CV - V(0, 0, .06)) / V(.30, .40, .36), axis=1)), hexc('#1a0f30'), 0.); cavg = lambda A, N, q, P: (smooth(1.12, .92, np.linalg.norm((P - CV - V(0, 0, .06)) / V(.30, .40, .36), axis=1)) * smooth(.75, .45, P[:, 2]) * .70, hexc('#6a2a3c'), .10)
K.coat('#3a478e', '#2b3672', '#242c60', 'feather', .045, .55, marks=[K.m_head('#8f9bea', (0, .13, .02), (.15, .07, .30), .75), K.m_head('#6f7cd0', (.13, -.02, -.06), (.07, .15, .26), .6), cav, cavg], legs='#2b2f66', tone=.30, gap=.6, mouthc='#1a1030')
K.pose = {'hips': [-.13, .04, -.15], 'chest': [-.05, .03, 0], 'neck': [.06, -.04, 0], 'head': [.16, .0, .10], 'veil4': [.21, 0, -.08], 'veil1': [.14, -.95, .10], 'waR': [0, .10, -.04], 'wbR': [0, .06, -.05], 'waL': [0, -.06, -.10], 'wbL': [0, -.05, .05], 'baR': [1.25, 0, 0], 'bbR': [.10, 0, 0], 'bcR': [.75, 0, 0], 'baL': [1.15, 0, 0], 'bbL': [.20, 0, 0], 'bcL': [.80, 0, 0]}
wonder(K, trace='sparks', power=tuple(BO - V(0, .13, 0)), reach=.55)
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(res=.0125, tris=70000)
