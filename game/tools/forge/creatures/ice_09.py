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
for bn, c, r, k in (('hips', (0, .40, -.72), (.70, .40, .72), .05), ('spine', (0, .50, -.05), (.86, .50, .78), .03), ('spine', (0, .88, .08), (.78, .34, .68), .022), ('chest', (0, 1.17, .14), (.68, .27, .60), .020), ('chest', (0, 1.42, .20), (.58, .23, .53), .018), ('neck', (0, 1.64, .27), (.48, .20, .46), .018), ('neck', (0, 1.83, .36), (.39, .18, .40), .020), ('tail0', (0, .22, -1.35), (.40, .20, .42), .05)): b.ell(bn, V(*c), list(r), k, rot(-8))
b.slab('tail0', V(.18, .10, -1.55), V(.50, .07, -1.95), .12, .20, V(0, 1, 0), .30, .05)
K.limb('f', 'chest', [(.52, .92, .42), (.78, .46, .66), (.88, .12, .90)], [.27, .21, .15], None, bulge=(None, None)); b.slab('fbR', V(.84, .16, .82), V(1.08, .05, 1.36), .17, .24, V(-.15, 1, .1), .30, .08)
for i in range(5): b.cap('fbR', V(.86 + .075 * (i - 1.6), .10, 1.12), V(1.02 + .105 * (i - 1.8), .045, 1.60 - .07 * abs(i - 1.2)), .042, .026, .03)
e, cc = K._e, K._c; e('head', (0, .03, -.06), (.245, .215, .265), .06); e('head', (.100, -.075, .215), (.135, .120, .130), .035); e('head', (0, .010, .265), (.070, .045, .065), .04); e('jaw', (0, -.185, .130), (.100, .055, .100), .04); cc('head', (.055, .130, .150), (.175, .115, .090), .035, .030, .05); b.ell('head', h(.032, .022, .325), V(.016, .012, .024) * H, .008, None, -1)
orb(K, (.150, .070, .150), (.72, .06, .69), .0560, ['#c9fff0', '#5fd6c0', '#2a6a78', '#1a1a34'], pupil=.50)
K.hard2([h(.095, -.120, .245), h(.125, -.34, .34), h(.165, -.72, .42), h(.185, -1.12, .40), h(.170, -1.46, .30)], np.array([.066, .082, .078, .056, .006]) * H, 'tusk', 'head', n=30, seg=8)
for i in range(26):
    u = rg.random(); w = rg.uniform(-1, 1); p, n = K.rays(h(.100, -.075, .19), V(.55 * w + .25, -.25 - .55 * u, 1.), .5); d = unit(V(.35 * w + .22, -1., .30)); K.hard2([p[0] - n[0] * .02, p[0] + n[0] * .05 + d * .05, p[0] + n[0] * .06 + d * rg.uniform(.20, .40)], [.013, .015, .001], 'ici', 'head', n=9, seg=6)
MI, IC, CR_ = '#8ff5dc', '#a6dff8', '#ffe9c4'
def ring_(A, N, q, P): d = P - V(.0, .66, .85); r = np.hypot(d[:, 0] / 1., d[:, 1] / 1.) + .012 * (noise3(P, 14., 3) - .5); return smooth(.018, .006, np.abs(r - .165)) * (P[:, 2] > .3) * .7, CR_, .16
def deep(A, N, q, P): n_ = noise3(P * V(1, 2.0, 1), 2.6, 4); return smooth(.42, .70, n_) * .65, '#33203e', 0.
def cream(A, N, q, P): return smooth(.35, .95, N[:, 2]) * smooth(1.75, .5, A[:, 1]) * smooth(.75, .1, np.abs(A[:, 0])) * .55, '#c99a9a', 0.
K.coat('#3b2440', '#6c3f5c', '#a0707e', 'hide', .05, .6, tone=.16, gap=.25, nose='#2a1828', mouthc='#2a1020', marks=[deep, cream, fern((.05, .92, .75), (-.45, 1, -.1), (0, .1, 1), .62, IC, .5), fern((.46, .30, .60), (-.05, 1, -.1), (.5, .1, .85), .95, MI, .60), fern((-.46, .26, .62), (-.02, 1, -.1), (-.45, .1, .9), .92, IC, .5), fern((.74, .50, -.10), (-.1, 1, .05), (1, .1, .15), .95, IC, .5), fern((.60, .16, -.75), (.1, 1, .15), (1, .2, -.1), .55, MI, .5), fern((-.05, 1.28, .70), (.12, 1, -.25), (0, .2, 1), .46, MI, .5, f=8), fern((-.80, .4, 0), (0, 1, .1), (-1, .1, .1), .9, MI, .5), ring_, K.m_head('#b98488', (.10, -.08, .24), (.16, .14, .14), .5)])
K.pose = dict(head=[.02, .20, .05], neck=[-.02, .10, 0]); K.extra = dict(lid='#8a5a6c')
from wonder import wonder
wonder(K, trace='frost', power=(.0, 1.05, .75), reach=.45)
K.save(res=.0090, tris=40000)
