"""ICE 9. WALRUNE, the Old Chieftain of the Ice.
ONE IDEA: a glacier that calves. Old dark hide in front, a broken ice wall on its back; blue light stands in the folds as in crevasses, a block has just come loose, and the tusks hold the aurora.
Power: the blue in the folds; it runs up from fold to fold and a block breaks away, The Council Drum.
ANIMAL: walrus, hauled up and proud. A few great folds, small head, huge moustache, two tusks like ice pillars.
MOTIF: the crevasse. FLOW: upward, from the wide foot to the small wise head.
COLOUR: plum and rose hide, glacier blue, aurora green to rose in the tusks.
DIFFERS: the heaviest, a cone lying on its belly with a cliff of ice for a back."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_09'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(9)
tn('tusk', ['#fff4e0', '#dff8ee', '#7df0c4', '#5fd8e8', '#8f8cf4', '#f29ad0', '#fff0f6'], glow=(.03, .50), rough=.22); tn('ser', ['#1f62c8', '#4fa8ec', '#a9e4fa', '#f4fcff', '#ffffff'], glow=(.18, .02), rough=.35); tn('ser2', ['#2f86d8', '#7fd0f4', '#dff6ff', '#ffffff'], glow=(.12, .03), rough=.45); tn('ici', ['#f6e6d4', '#e4f6ff', '#a6e0f6', '#ffffff'], glow=(.02, .30), rough=.3); tn('lid', ['#2a1428', '#5b3348', '#7d4c5e'])
H = 1.02; hc = V(0, 2.02, .56); K.H, K.hc, K.S, K.L = H, hc, 1.6, .8; h = K.h; K.nb = V(0, 1.72, .30); K.nk = [K.nb, hc]; K.tail = [V(0, .3, -1.2), V(0, .2, -1.6)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .45, -.6)); B('spine', 'hips', V(0, .70, -.1)); B('chest', 'spine', V(0, 1.20, .1)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.05, -.12)); B('jaw', 'head', h(0, -.12, .04)); B('tail0', 'hips', V(0, .25, -1.25))
RL = [('hips', (0, .40, -.80), (.72, .42, .78)), ('spine', (0, .32, .02), (.94, .36, .88)), ('spine', (0, .72, .07), (.88, .30, .80)), ('chest', (0, 1.06, .13), (.77, .27, .70)), ('chest', (0, 1.36, .20), (.64, .25, .59)), ('neck', (0, 1.64, .30), (.50, .23, .49)), ('neck', (0, 1.86, .42), (.36, .20, .38)), ('tail0', (0, .22, -1.40), (.40, .20, .42))]
FR = [rot(-12 + 4 * np.sin(i * 2.1), 0, 0) for i in range(len(RL))]
for i, (bn, c, r) in enumerate(RL): b.ell(bn, V(*c), list(r), .06 if i in (0, 7) else .022, FR[i])
b.slab('tail0', V(.18, .10, -1.55), V(.50, .07, -1.95), .12, .20, V(0, 1, 0), .30, .05)
K.limb('f', 'chest', [(.60, .40, .34), (.86, .21, .56), (1.00, .09, .74)], [.22, .17, .12], None, bulge=(None, None)); b.slab('faR', V(.62, .34, .36), V(1.00, .12, .74), .26, .24, V(-.35, 1, .2), .30, .10); b.slab('fbR', V(.98, .11, .72), V(1.24, .045, 1.12), .25, .30, V(-.12, 1, .1), .22, .08)      # true flippers: one short broad blade each
for i in range(5): b.cap('fbR', V(.98 + .115 * (i - 1.6), .075, .98 - .05 * i), V(1.16 + .150 * (i - 1.6), .035, 1.40 - .085 * i), .040, .022, .04)
e, cc = K._e, K._c; e('head', (0, .03, -.06), (.245, .215, .265), .06); e('head', (.100, -.075, .215), (.135, .120, .130), .035); e('head', (0, .010, .265), (.070, .045, .065), .04); e('jaw', (0, -.185, .130), (.100, .055, .100), .04); cc('head', (.055, .130, .150), (.175, .115, .090), .035, .030, .05); b.ell('head', h(.032, .022, .325), V(.016, .012, .024) * H, .008, None, -1)
orb(K, (.150, .070, .150), (.72, .06, .69), .0560, ['#c9fff0', '#5fd6c0', '#2a6a78', '#1a1a34'], pupil=.50)
K.hard2([h(.095, -.120, .245), h(.125, -.34, .34), h(.165, -.72, .42), h(.185, -1.12, .40), h(.170, -1.46, .30)], np.array([.066, .082, .078, .056, .006]) * H, 'tusk', 'head', n=30, seg=8)
for i in range(26):
    u = rg.random(); w = rg.uniform(-1, 1); p, n = K.rays(h(.100, -.075, .19), V(.55 * w + .25, -.25 - .55 * u, 1.), .5); d = unit(V(.35 * w + .22, -1., .30)); K.hard2([p[0] - n[0] * .02, p[0] + n[0] * .05 + d * .05, p[0] + n[0] * .06 + d * rg.uniform(.20, .40)], [.013, .015, .001], 'ici', 'head', n=9, seg=6)
def folds(A, N, q, P):      # blue ice stands in the folds
    m = np.zeros(len(P))
    for i in range(1, 6): c = (V(*RL[i][1]) + V(*RL[i + 1][1])) / 2 + V(0, -.01 + .02 * i / 6, 0); n_ = FR[i] @ Y_; m = np.maximum(m, bump((P - c) @ n_ + .03 * (noise3(P, 5., 3) - .5), .040))
    return m * smooth(1.75, 1.4, hd_(P)), '#4fc4ff', .55
hd_ = lambda P: P[:, 1] * 0 + np.where(np.linalg.norm(P - hc, axis=1) < .42, 9., 0.)
for i in range(60):      # the ice wall: broken towers over the back and the shoulders
    u = (i * .618) % 1; sg = 1 if i % 2 else -1; a = sg * lerp(1.25, 3.10, (i * .382 + .07) % 1); y = lerp(.45, 1.62, u); p, n = K.rays(V(0, y, .10 - .35 * (1 - u)), V(np.sin(a), .10, np.cos(a)), 1.8); l = lerp(.55, .26, u) * rg.uniform(.65, 1.25) * smooth(1.05, 1.7, abs(a)) + .12; d = unit(n[0] * .55 + V(.25 * np.sin(a), 1.05, -.25) + rg.normal(0, .10, 3)); K.crystal(p[0] - d * l * .30, d, l * 1.3, l * rg.uniform(.22, .34), 'ser' if i % 3 else 'ser2', 'neck' if y > 1.5 else 'chest' if y > .95 else 'spine' if a * sg < 2.2 else 'hips', mirror=False, sides=5 + i % 2, twist=i * 1.3)
B('orb0', 'spine', V(1.22, .98, -.30))      # the block that has just come loose, with its splinters
for i, (x, y, z, l, w, dx) in enumerate(((1.18, .80, -.32, .62, .17, .45), (1.30, .74, -.18, .42, .12, .60), (1.10, .70, -.48, .46, .13, .30), (1.42, .60, -.34, .22, .06, .9), (1.02, .58, -.14, .18, .05, .2), (1.50, .92, -.22, .14, .04, .7), (1.30, .44, -.30, .14, .045, -.3))): K.crystal(V(x, y, z), unit(V(dx, 1, -.10)), l, w, 'ser' if i % 2 == 0 else 'ser2', 'orb0', mirror=False, sides=5, twist=i)
def depth(A, N, q, P): n_ = np.abs(noise3(P * V(1, 1.4, 1), 3.2, 4) - .5) * 2; return smooth(.045, .0, n_) * .22, '#7f9fd8', .05
def frosty(A, N, q, P): return smooth(.35, .85, N[:, 1] + .7 * (noise3(P, 6., 3) - .5)) * .55, '#cfe4fa', .02
def deep(A, N, q, P): n_ = noise3(P * V(1, 2.0, 1), 2.6, 4); return smooth(.42, .70, n_) * .65, '#33203e', 0.
def cream(A, N, q, P): return smooth(.35, .95, N[:, 2]) * smooth(1.75, .5, A[:, 1]) * smooth(.75, .1, np.abs(A[:, 0])) * .55, '#c99a9a', 0.
K.coat('#2c2044', '#573456', '#8c5f72', 'hide', .05, 1.0, tone=.18, gap=.25, rough=.55, nose='#2a1828', mouthc='#2a1020', marks=[deep, cream, depth, frosty, folds, K.m_head('#b98488', (.10, -.08, .24), (.16, .14, .14), .5)])
K.pose = dict(head=[.02, .20, .05], neck=[-.02, .10, 0]); K.extra = dict(lid='#8a5a6c')
from wonder import wonder
wonder(K, trace='frost', power=(1.1, 1.0, -.2), reach=.45)
from solid import solid; solid(K)
from fairykit import follow; follow(K)      # feathers, fur and scales bend with the skin
K.save(res=.0085, tris=44000)
