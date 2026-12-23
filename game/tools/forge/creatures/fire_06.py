"""FIRE 6. FURNATUSK, the Ash Digger.
ONE IDEA: after the grass fire the warm ash stands up as a boar and goes back to dig out whoever is stuck.
Impossible body: he IS ash, heaped like a dune, ember red inside. It blows off the great shoulders in broad veils and never gets less. Mane and spine are the grass fire that made him.
Animal family: boar and warthog: wedge head on the ground line, high shoulders, small hoofs, snout, cheek shields.
FACE: long and grave, tired small eyes glowing under a heavy brow.
HIS RING: two great tusks of cooled lava that grow out of the jaw and almost close before the face; embers jump the gap. MOTIF: the crescent. Big: tusks. Medium: mane flames, ash plates. Small: ripples of blown ash.
COLOUR: dove lilac, plum shadow, coral embers, orange fire.
DIFFERS from the class: the lowest and widest wedge, pale and cool in colour, head near the ground, dust instead of clean flame.
Power: the gap between the points of the tusks, lava and mane fire, Four-Tusk Toss / Dry Season."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
PI = np.pi; GLOW = '#ff8a5c'
K = Beast('fire_06'); b = K.b; B = b.bone; K.alive = .06; K.shade = (.50, .44, .62)
S, L = .90, .46
S = .74
def split(bone, j, k=1., g=1.):      # a boar's foot: thin pastern, two toes of horn with a gap, two small ones behind
    b.cap(bone, V(*j), V(j[0], .085, j[2] + .020), .036 * g, .034 * k, .02); b.ell(bone, [j[0], .098, j[2] + .012], [.052 * k, .030 * k, .050 * k], .02)
    for q in (-1, 1):
        c9 = V(j[0] + q * .031 * k, 0, j[2] + .030); K.hard([c9 + V(0, .092, -.012), c9 + V(q * .002, .055, .002), c9 + V(q * .005, .016, .020), c9 + V(q * .006, .001, .024)], np.array([.028, .032, .037, .035]) * k, 2, bone, n=14, seg=14, up=(0, 0, 1))
        K.hard([V(j[0] + q * .030 * k, .135, j[2] - .030), V(j[0] + q * .036 * k, .108, j[2] - .058), V(j[0] + q * .038 * k, .082, j[2] - .062)], np.array([.012, .013, .003]) * k, 2, bone, n=8, seg=8)
K.hoof = split
K.body(S=S, L=L, H=.80, limb=1.72, paw=1.50, hoof=True, wide=1.65, deep=.9, waist=1.6, stance=1.10, neck=[(0, .80, .50), (0, .74, .72), (0, .67, .86)], head=(0, .62, 1.00), nr=(.35, .32, .28), tail=[(0, .84, -.70), (0, .84, -.82), (0, .74, -.92), (0, .60, -.97), (0, .47, -.97), (0, .37, -.94)], tr=(.060, .040, .030, .024, .018, .010))
H, HC, h, e, c = K.H, K.hc, K.h, K._e, K._c
# the mountain of the shoulders, a deep chest, small hard hips
b.ell('chest', [0, .80, .28], [.350, .400, .420], .12, rot(12)); b.ell('chest', [0, 1.08, .20], [.200, .220, .360], .14, rot(20)); b.ell('spine', [0, .72, -.12], [.310, .300, .420], .12); b.ell('hips', [0, .72, -.52], [.270, .260, .260], .12); b.ell('chest', [.235, .66, .38], [.140, .270, .210], .08, rot(-10, 0, 8)); b.ell('hips', [.185, .60, -.52], [.130, .240, .210], .08, rot(-14, 0, 4))
b.cap('neck', [0, .84, .48], [0, .72, .90], .30, .20, .14); b.cap('neck', [.13, .70, .46], [.10, .60, .92], .20, .125, .12)      # shoulder, nape and cheek are one line
# legs with joints: a hard elbow and a knob of a wrist in front, a thigh that ends in a sharp hock behind
f, r = K.fr, K.bk
b.ell('faR', lerp(f[0], f[1], .45) + V(.01, 0, .01), [.120, .190, .165], .05, rot(-30)); b.ell('fbR', f[1] + V(0, .012, -.045), [.046, .050, .046], .03); b.ell('fbR', lerp(f[1], f[2], .30) + V(0, 0, .012), [.080, .100, .088], .03); b.ell('fcR', f[2] + V(0, .004, .020), [.066, .046, .058], .02)
b.ell('baR', lerp(r[0], r[1], .50) + V(.01, 0, 0), [.135, .230, .200], .06, rot(-24)); b.ell('bbR', lerp(r[1], r[2], .30), [.080, .105, .092], .03, rot(36)); b.cap('bcR', r[2] + V(0, .035, -.052), r[2] + V(0, -.030, -.012), .030, .036, .02)
# ================= head: a wedge, longer than broad, hollow bridge, wide cheeks, a snout like a plate
K.nz = .82; e('head', (0, .060, -.06), (.235, .225, .270), .08); K.b.slab('head', h(0, .075, .06), h(0, -.110, .72), .170 * H, .074 * H, V(0, 1, .25), .90, .08 * H); e('head', (0, -.092, .770), (.098, .074, .034), .016); e('head', (.165, -.070, .060), (.110, .165, .190), .08); e('head', (.068, -.130, .48), (.052, .066, .20), .06)
b.slab('jaw', h(0, -.185, .02), h(0, -.200, .62), .125 * H, .058 * H, V(0, 1, 0), .62, .06 * H)
K.mouth(-.160, .30, .80, .0028, .27, -3.); b.cut('head', h(.036, -.092, .806), V(.017, .023, .028) * H, .012 * H); K.nos = []
b.cut('head', h(.196, .070, .238), V(.058, .044, .066) * H, .034 * H); c('head', (.090, .148, .285), (.225, .140, .080), .026, .040, .06)
K.look('noble', at=(.155, .070, .222), look=(.72, .06, .69), size=.060, top='#b81e0a', low='#ff8a24', pupil='#180608', lash='#5a4a66', slit=.34, tall=.62, iris=(.04, .0, .80), tilt=-2, lid=0, glow=1.); K.dec[-1]['paint']['edge'] = .07
K.ear((.170, .200, .01), (.440, .470, -.10), .125, flat=.52, face=(.45, -.1, 1), mid=.02, inner=.52)
WART = [((.262, -.020, .230), .044), ((.300, -.130, .090), .056), ((.165, -.070, .430), .032)]
for q, r in WART: e('head', q, (r, r * .92, r * 1.05), .035)
K.freeze(); F = FireA(K); F.eyes(glow=.85, calm=0., fibre=1.4, glint=.5, shadow=.0, edge=.06)
NL = catmull([V(0, .78, -.56), V(0, .80, -.10), V(0, .84, .28), V(0, .78, .54), V(0, .70, .80), h(0, .05, -.02), h(0, .04, .16)], 80)
def bone_z(z): return 'hips' if z < -.32 else 'spine' if z < .02 else 'chest' if z < .48 else 'neck' if z < .86 else 'head'
# ================= ash plates: long crescents that follow the wind from the face over the shoulder to the haunch
def ashpaint(cols, heat):      # wind-blown ash in long grooves; the ends are still glowing and crumble away
    def f(p, t, x, P, N): g = noise3(np.c_[x * 3., t * 1.3, P[:, 2] * 1.5], 2.6, 3) - .5; n = noise3(P, 46., 2) - .5; c = ramp(cols, np.clip(.12 + .80 * t + .55 * g, 0, 1)); e_ = smooth(.80, .97, t + .30 * n + .16 * x * t); em = smooth(.70, .84, t + .30 * n + .16 * x * t) * (1 - e_); c = mix(c, X_('#5a3a4e'), em * .8); c = mix(c, X_('#ff8a3a'), e_ * heat); return c, .0012 * g, np.full(len(t), .95), X_('#ff6a22') * (e_ * heat * .75)[:, None]
    return f
F.fn('ash', ashpaint(['#85759a', '#c6b8cf', '#efe6ee'], .95)); F.fn('ashlow', ashpaint(['#62527a', '#a594b4', '#d8c8d8'], .8))
RG = np.random.default_rng(4)
# ================= the pelt: long boar bristles, strand over strand, laid by the wind; the longest end in a spark
F.fn('br1', strand(['#6a5a80', '#b3a3c2', '#e6dce8'], lines=3)); F.fn('br2', strand(['#54456c', '#9a8aae', '#c9bace'], lines=3)); F.fn('br3', strand(['#54445f', '#a48aa8', '#d8a8a8'], '#ff8a4a', 3))
EY = h(.155, .070, .222); far6 = lambda P: np.clip((K.nz - K.hp(P)[:, 2]) / (K.nz + .1), 0, 1); hi6 = lambda P: smooth(.35, 1.05, P[:, 1])
def ears(q): return seg_d(q, (.19, .22, .0), (.44, .47, -.10))[1] > np.interp(q[:, 1], [.22, .34], [.050, .125])
def bkeep(P, N): return ears(K.hp(P)) & (K.hp(P)[:, 2] < .02) & (P[:, 1] > .30) & (N[:, 1] > -.80)
def bflow(P, N): lo = np.maximum(smooth(.35, -.35, N[:, 1]), smooth(.62, .34, P[:, 1])); return np.c_[N[:, 0] * .10, -.22 - 1.5 * lo, -1. + .75 * lo]
pelt(K, (0, .28, -.90), (.80, 1.50, 1.05), bkeep, bflow, lambda P, N: lerp(.150, .360, hi6(P)) * lerp(.8, 1.2, noise3(P, 5., 2)), lambda P, N: lerp(.0235, .0300, hi6(P)), lambda P, N: nearbone(K, P), lambda P, N: (lambda u: np.where(u > .60, 'br3', np.where(u + .25 * N[:, 1] > .50, 'br1', 'br2')))(noise3(P * 1.0 + 3.1, 7., 2)), lift=.10, width=.036, sag=.16, m=4, sway=.22, name='bristles')
def fkeep(P, N): q = K.hp(P); return ears(q) & (q[:, 2] >= .0) & (np.linalg.norm((P - EY) / (V(.100, .076, .120) * H), axis=1) > 1) & (q[:, 2] < .70) & (np.abs(P[:, 1] - K.my(P)) > .014 * H) & np.all([np.linalg.norm(q - V(*c9), axis=1) > r * 1.05 for c9, r in WART], axis=0)
pelt(K, h(0, -.34, -.02), h(.42, .56, .74), fkeep, lambda P, N: unit3(P - h(0, -.05, K.nz + .05)) + V(0, -.10, -.4), lambda P, N: lerp(.022, .085, far6(P)) * lerp(.45, 1., smooth(.10, .26, np.linalg.norm(P - EY, axis=1) / H)), lambda P, N: lerp(.0085, .0150, far6(P)), lambda P, N: np.where((P[:, 1] < K.my(P)) & (K.hp(P)[:, 2] > .10), 'jaw', 'head'), lambda P, N: (lambda u: np.where(u > .60, 'br3', np.where(u > .47, 'br1', 'br2')))(noise3(P * 1.0 + 1.7, 16., 2)), lift=.07, width=.115, sag=.05, m=3, sway=.16, name='face')
# long hair: the mane that falls to both sides of the fire, the beard of the breast, the fringe under the belly, the tail
F.stuff('hair', ['#6f5f86', '#8f7ea2', '#b3a3c2', '#d8cbdc'], glow=(.02, .05), dense=1., streak=.62, edge='#e0a8a0', rag=1.5, root=.10)
fringe(F, K, [((0, y9, z9), (np.sin(a9), np.cos(a9), 0)) for z9, y9 in ((.80, .70), (.62, .76), (.44, .80), (.26, .84), (.08, .82), (-.10, .80), (-.28, .78)) for a9 in (.22, .55)], .46, .075, 'hair', lambda p: 'hips' if p[2] < -.32 else 'spine' if p[2] < .02 else 'chest' if p[2] < .48 else 'neck', (.75, -.45, -.75))
fringe(F, K, [((0, .56, z9), (np.sin(a9), -np.cos(a9), .15)) for z9 in (.62, .42, .20, -.04, -.28) for a9 in (.25, .85)], .26, .070, 'hair', lambda p: 'spine' if p[2] < .02 else 'chest' if p[2] < .55 else 'neck', (.05, -1., -.45))
for i9 in range(4): q9 = K.tail[i9 + 1]; F.veil([q9 + V(0, .02, .02), q9 + V(.05, -.06, -.07), q9 + V(.05, -.18, -.12), q9 + V(.02, -.30, -.12)], [.03, .06, .05, .006], 'hair', f'tail{i9}', (0, .3, -1), None, .1, mirror=True, bow=.1, n=9, m=4)
# ================= the grass fire on his back: low between the brows, high on the neck, a line down to the tail
for i, t in enumerate(np.linspace(.0, .97, 24)):
    p0 = bez(NL, t); p, n = K.hit(p0, V(0, 1, 0), .6); hi = np.interp(t, [0, .3, .52, .72, .88, 1], [.13, .22, .40, .42, .26, .13]) * RG.uniform(.82, 1.12); g = i % 2
    F.lick(V((.016 if g else -.016) * (t < .93), p[1] - .02, p[2]), V((.10 if g else -.10), 1, -.55), hi * (1.12 if g else .85), .050 if t < .9 else .034, bone_z(p[2]), .09, .30, phase=i * 1.7, more=1)
F.lick(K.tail[-1] + V(0, .03, 0), V(0, -.35, -1), .18, .034, 'tail4', .08)
# ================= ash veils that stream off the shoulders and haunches
F.stuff('ashveil', ['#8f7ea2', '#ad9bbc', '#cbbacd', '#e2c4c4'], glow=(.02, .16), dense=.95, streak=.34, edge='#ff8a60', rag=1.35, root=.26)
for n_, par, at in (('veilA', 'chest', (.30, 1.10, -.10)), ('veilB', 'chest', (.36, .85, -.05))): K.pair(n_, par, at)
W1 = [.05, .12, .15, .10, .02]
for j in range(4):      # thin streams of ash that the wind pulls out of the bristles, off the withers and off the shoulder
    o, y = .07 * j, .06 * j; F.veil([(.08 + o, 1.02, .34 - j * .16), (.14 + o, 1.22, .02 - j * .12), (.22 + o * .6, 1.40 + y, -.36 - j * .1), (.20 + o, 1.50 + y, -.78), (.32 + o * .4, 1.60 + y * 1.4, -1.20 + .12 * j)], W1, 'ashveil', 'chest', (.55, .75, .25), 'veilAR', .20, mirror=True, bow=.06, n=14, m=5)
for j in range(3): o = .05 * j; F.veil([(.26, .98 - j * .13, .24 - j * .10), (.44 + o, 1.03 - j * .13, -.10), (.50 + o, 1.06 - j * .12, -.48), (.50 + o, 1.12 - j * .10, -.86), (.60 + o, 1.22 - j * .10, -1.20 + .1 * j)], W1, 'ashveil', 'chest', (.15, 1, .1), 'veilBR', .22, mirror=True, bow=.06, n=14, m=5)
# ================= two great tusks of cooled lava: out of the jaw, wide round the snout, their points almost meet before the face; a second pair, short
def tuskpaint(p, t, x, P, N):
    l, i, ed = cracks(P, .060, 5, .5, .05); n = noise3(P, 30., 3) - .5; rg = .5 + .5 * np.cos(t * 60 + 3 * n); c = ramp(['#4a2c34', '#3a2630', '#4a3038', '#33222c', '#1c1219', '#0c070c'], np.clip(t + .06 * n, 0, 1)) * (1 - .22 * rg * smooth(.5, .1, t))[:, None]; hot = smooth(.10, .02, ed) * smooth(.78, .42, t) * smooth(.02, .20, t); c = mix(c, X_('#ff7a20'), hot); return c, -.004 * hot - .002 * rg * smooth(.5, .1, t), np.full(len(t), .85), X_('#ff6a18') * (hot * .85)[:, None]
F.fn('tusk', tuskpaint); F.fn('wart', lambda p, t, x, P, N: tuskpaint(p, .30 + 0 * t, x, P * 1.7, N)); TG = [(.125, -.160, .30), (.330, -.215, .37), (.540, -.100, .43), (.635, .150, .47), (.575, .400, .52), (.375, .575, .56), (.090, .640, .58)]
K.hard2([h(*q) for q in TG], np.array([.080, .088, .080, .068, .050, .030, .002]) * H, 'tusk', 'jaw', True, n=36, seg=14, ridge=.04, rn=5)
K.hard2([h(*q) for q in ((.110, -.110, .32), (.195, -.115, .34), (.262, -.050, .39), (.268, .040, .44))], np.array([.050, .054, .038, .002]) * H, 'tusk', 'head', True, n=18, seg=12, ridge=.03, rn=5)
TC = h(0, .650, .58); B('orbspark', 'head', TC)      # embers that jump from point to point
def spark(p, t, x, P, N): c = np.ones((len(t), 1)) * X_('#ffc05a'); return c, 0 * t, np.full(len(t), .7), c * .95
F.fn('spark', spark)
for o, r in (((.0, .018, .0), .020), ((.040, .006, .0), .012), ((-.042, .004, .004), .011), ((.018, .058, .0), .008), ((-.022, .070, .0), .006)): K.ball(TC + V(*o) * H, r * H, 'spark', 'orbspark', False)
# ================= paint
def dune(A, N, q, P): w = P[:, 2] * 7.5 + P[:, 1] * 2.2 + .9 * (noise3(P, 2.6, 3) - .5) * 2; s_ = (w % 1); return smooth(.55, 1., s_) * smooth(1.0, .97, s_) * .55, '#efe6ec', 0.
def embers(A, N, q, P): l, i, ed = cracks(P, .13, 5, .55, .05); lo = np.clip(smooth(.70, .30, P[:, 1]) + .8 * smooth(.2, .8, -N[:, 1]), 0, 1) * smooth(.40, .62, noise3(P, 3.2, 3) + .12 * smooth(.7, .3, P[:, 1])); return smooth(.10, .02, ed) * lo * (q[:, 2] < .1), '#ff7a48', .85
def wart(A, N, q, P):
    m = np.max([smooth(1.7, 1.1, np.linalg.norm(q * V(1, 1, 1) - V(*c9), axis=1) / r) for c9, r in WART], axis=0) if q[:, 0].min() >= 0 else np.max([smooth(1.7, 1.1, np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(*c9), axis=1) / r) for c9, r in WART], axis=0)
    l, i, ed = cracks(P, .030, 5, .5, .05); hot = smooth(.12, .02, ed); return m, mix(X_('#3a2630'), X_('#ff7a30'), hot * .9), .7 * hot
def coals(A, N, q, P):
    Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; near = np.max([np.exp(-(np.linalg.norm(Q - V(*c9), axis=1) / (r + .035)) ** 2) for c9, r in WART + [((.150, .02, .29), .02), ((.120, -.160, .50), .04), ((.150, -.160, .36), .04)]], axis=0); l, i, ed = cracks(P, .042, 8, .55, .05); g = smooth(.085, .015, ed) * smooth(.30, .75, near); return g, '#ff7048', .75
def warm(A, N, q, P): return smooth(.62, .25, P[:, 1]) * .55 * (q[:, 2] < .2), '#c0506a', .05
K.pal('claw', ['#2a1a22']); K.coat('#d3c7da', '#a897b8', '#7a5f8a', tex='fur', size=.024, relief=.9, rough=.95, tone=.16, gap=.30, bellyw=.35, mouthc='#6a5676', marks=[dune, warm, embers,
    coals, wart, K.m_head('#c4b6cf', (.155, .095, .235), (.125, .085, .115), .35), K.m_head('#8a7698', (0, -.05, .70), (.15, .09, .16), .6), K.m_head('#6a4c62', (0, -.092, .800), (.108, .070, .046), .2), K.m_head('#7d6b92', (0, .25, .12), (.20, .22, .22), .5),
    ])
_h = b.__class__.__name__
K.pose = dict(root=[0, 0, 0], hips=[.05, -.05, 0], spine=[.03, .06, 0], chest=[.05, .06, 0], neck=[-.02, .14, 0], head=[-.10, .16, .05], faR=[-.62, 0, .02], fbR=[.85, 0, 0], fcR=[.45, 0, 0], faL=[.12, 0, 0], fbL=[-.10, 0, 0], baR=[.10, 0, 0], baL=[-.20, 0, 0], bbL=[.16, 0, 0], tail1=[0, .3, .2])
from wonder import wonder
wonder(K, flow=[('fire', .3)], shed=[('fire', .85)], into='smoke', trace='embers', power='orbspark', reach=.34)
from solid import solid; solid(K)
F.save(tris=46000)
