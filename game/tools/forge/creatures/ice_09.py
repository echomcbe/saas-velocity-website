"""ICE 9. WALRUNE, the Old Chieftain of the Ice.
ONE IDEA: a mountain of dark lake ice. Each promise it ever gave shines inside the hide as a frost fern; one round place on the breast still waits, empty.
Power: the ferns, they light one after the other, The Council Drum.
ANIMAL: walrus, hauled up and proud. Fold on fold, small head, huge moustache, two tusks like ice pillars.
MOTIF: the fold and the fern. FLOW: upward, from the wide foot to the small wise head.
COLOUR: plum and rose hide, mint and ice blue light, cream belly.
DIFFERS: the heaviest, a cone that stands on its whole belly; the only dark hide with light in it."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_09'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(9)
tn('tusk', ['#fff2dc', '#e4f8ff', '#a9e2f6', '#6fb8ee', '#d9f8ff'], glow=(.02, .30), rough=.25); tn('ici', ['#f6e6d4', '#e4f6ff', '#a6e0f6', '#ffffff'], glow=(.02, .30), rough=.3); tn('lid', ['#2a1428', '#5b3348', '#7d4c5e'])
H = 1.02; hc = V(0, 2.02, .56); K.H, K.hc, K.S, K.L = H, hc, 1.6, .8; h = K.h; K.nb = V(0, 1.72, .30); K.nk = [K.nb, hc]; K.tail = [V(0, .3, -1.2), V(0, .2, -1.6)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .45, -.6)); B('spine', 'hips', V(0, .70, -.1)); B('chest', 'spine', V(0, 1.20, .1)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.05, -.12)); B('jaw', 'head', h(0, -.12, .04)); B('tail0', 'hips', V(0, .25, -1.25))
RL = [('hips', (0, .34, -.78), (.70, .36, .74)), ('hips', (0, .52, -.42), (.80, .30, .74)), ('spine', (0, .30, .02), (.90, .30, .84)), ('spine', (0, .54, .08), (.89, .22, .80)), ('spine', (0, .76, .12), (.85, .20, .75)), ('spine', (0, .96, .15), (.79, .18, .70)), ('chest', (0, 1.14, .18), (.73, .17, .65)), ('chest', (0, 1.31, .21), (.66, .16, .60)), ('chest', (0, 1.47, .25), (.59, .15, .55)), ('neck', (0, 1.62, .29), (.51, .14, .49)), ('neck', (0, 1.76, .34), (.44, .13, .44)), ('neck', (0, 1.89, .40), (.38, .12, .38)), ('tail0', (0, .22, -1.35), (.40, .20, .42))]
for i, (bn, c, r) in enumerate(RL): b.ell(bn, V(*c), list(r), .05 if i in (0, 1, 12) else .012, rot(-12 + 5 * np.sin(i * 2.1), 0, 0))
b.slab('tail0', V(.18, .10, -1.55), V(.50, .07, -1.95), .12, .20, V(0, 1, 0), .30, .05)
K.limb('f', 'chest', [(.58, .72, .44), (.84, .34, .60), (.86, .12, .78)], [.27, .22, .17], None, bulge=(None, None)); b.slab('fbR', V(.84, .13, .74), V(1.10, .05, 1.24), .19, .27, V(-.15, 1, .1), .30, .08)
for i in range(5): b.cap('fbR', V(.90 + .080 * (i - 1.8), .10, 1.02), V(1.06 + .125 * (i - 1.9), .040, 1.46 - .06 * abs(i - 1.4)), .046, .028, .03)
e, cc = K._e, K._c; e('head', (0, .03, -.06), (.245, .215, .265), .06); e('head', (.100, -.075, .215), (.135, .120, .130), .035); e('head', (0, .010, .265), (.070, .045, .065), .04); e('jaw', (0, -.185, .130), (.100, .055, .100), .04); cc('head', (.055, .130, .150), (.175, .115, .090), .035, .030, .05); b.ell('head', h(.032, .022, .325), V(.016, .012, .024) * H, .008, None, -1)
orb(K, (.150, .070, .150), (.72, .06, .69), .0560, ['#c9fff0', '#5fd6c0', '#2a6a78', '#1a1a34'], pupil=.50)
K.hard2([h(.095, -.120, .245), h(.125, -.34, .34), h(.165, -.72, .42), h(.185, -1.12, .40), h(.170, -1.46, .30)], np.array([.066, .082, .078, .056, .006]) * H, 'tusk', 'head', n=30, seg=8)
for i in range(26):
    u = rg.random(); w = rg.uniform(-1, 1); p, n = K.rays(h(.100, -.075, .19), V(.55 * w + .25, -.25 - .55 * u, 1.), .5); d = unit(V(.35 * w + .22, -1., .30)); K.hard2([p[0] - n[0] * .02, p[0] + n[0] * .05 + d * .05, p[0] + n[0] * .06 + d * rg.uniform(.20, .40)], [.013, .015, .001], 'ici', 'head', n=9, seg=6)
MI, IC, CR_ = '#8ff5dc', '#a6dff8', '#ffe9c4'
FERNS = []
for i in range(46):      # the promises: many fine ferns, frozen into the ice at different depths
    y = lerp(.16, 1.62, (i * .618) % 1); a = -2.5 + 5.0 * ((i * .382 + .11) % 1); p, n = K.rays(V(0, y, .05 if y > .5 else -.15), V(np.sin(a), 0, np.cos(a)), 1.4); near_ = i % 3; FERNS.append(fern(tuple(p[0]), (rg.normal(0, .5), 1, rg.normal(0, .3)), tuple(n[0]), rg.uniform(.26, .40) if near_ else rg.uniform(.45, .62), (MI, IC, '#c9b4ff')[i % 3] if near_ else '#4f8fb4', .62 if near_ else .22, f=13 if near_ else 10, wide=.36, deep=.16))
def depth(A, N, q, P): n_ = np.abs(noise3(P * V(1, 1.4, 1), 3.2, 4) - .5) * 2; return smooth(.10, .0, n_) * .45, '#8fd0ee', .16      # cracks far down in the ice
def deep(A, N, q, P): n_ = noise3(P * V(1, 2.0, 1), 2.6, 4); return smooth(.42, .70, n_) * .65, '#33203e', 0.
def cream(A, N, q, P): return smooth(.35, .95, N[:, 2]) * smooth(1.75, .5, A[:, 1]) * smooth(.75, .1, np.abs(A[:, 0])) * .55, '#c99a9a', 0.
K.coat('#2c2044', '#573456', '#8c5f72', 'hide', .05, 1.0, tone=.18, gap=.25, rough=.34, nose='#2a1828', mouthc='#2a1020', marks=[deep, cream, depth, *FERNS, K.m_head('#b98488', (.10, -.08, .24), (.16, .14, .14), .5)])
K.pose = dict(head=[.02, .20, .05], neck=[-.02, .10, 0]); K.extra = dict(lid='#8a5a6c')
from wonder import wonder
wonder(K, trace='frost', power=(.0, 1.05, .75), reach=.45)
K.save(res=.0085, tris=44000)
