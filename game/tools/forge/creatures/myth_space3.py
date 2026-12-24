"""VASTARYN draft 3, THE ONE WHO STANDS EVERYWHERE. Four legs like towers; every foot ends in an opening of its own and stands in another land. The fifth step comes down beside you.
Body plan: a small deep trunk very high up, legs four times as long, a long neck that hangs down to look at you.
Power: the feet."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from myth_form_kit import *
K = begin('myth_space3', 9.6, (0, 14.6, 11.4)); W, b, B, h = K.W, K.b, K.b.bone, K.h; K.nb = V(0, 25., 3.); K.nk = [V(0, 25., 4.)]
B('hips', 'root', (0, 22.6, -4.4)); B('spine', 'hips', (0, 23.4, -1.6)); B('chest', 'spine', (0, 23.6, 1.6)); B('neck0', 'chest', (0, 25., 3.8)); B('neck1', 'neck0', (0, 25.2, 7.0)); B('neck2', 'neck1', (0, 22.6, 9.2)); B('head', 'neck2', h(0, .10, -.14)); B('jaw', 'head', h(0, -.10, 0))
tube(K, [(0, 22.4, -5.0), (0, 23.2, -2.4), (0, 23.4, .4), (0, 23.8, 2.8)], [1.5, 1.7, 2.5, 2.3], ['hips', 'spine', 'chest'], 1.2); b.ell('chest', (0, 22.4, 1.6), (2.4, 3.5, 2.7), 1.4)
tube(K, [(0, 24.4, 2.4), (0, 26.0, 5.2), (0, 25.2, 8.0), (0, 21.8, 9.4), (0, 18.0, 9.2), h(0, .08, -.10)], [2.1, 1.7, 1.4, 1.2, 1.15, 1.25], ['neck0', 'neck0', 'neck1', 'neck2', 'head'], .6)
TL = [(0, 22.6, -5.2), (0, 22.8, -8.), (0, 21.4, -10.8), (0, 18.6, -12.6), (0, 15., -13.)]; p_ = 'hips'
for i in range(4): p_ = B(f'tail{i}', p_, TL[i])
tube(K, TL, [1.3, .85, .6, .4, .08], [f'tail{i}' for i in range(4)], .4)
FF, BF = V(5.4, .55, 4.6), V(5.0, .55, -7.2); K.pair('fa', 'chest', (2.4, 22.6, 2.2)); K.pair('ba', 'hips', (1.8, 21.8, -4.4)); K.pair('fb', 'fa', (4.4, 12.6, 1.6)); K.pair('bb', 'ba', (4.0, 12.4, -7.4))
tube(K, [(2.0, 23.2, 2.0), (3.4, 18.4, 2.0), (4.4, 12.6, 1.6)], [2.2, 1.40, .84], ['faR'], .8); tube(K, [(4.4, 12.8, 1.6), (4.5, 11.4, 1.9)], [.80, .40], ['faR'], .3); tube(K, [(1.6, 22.4, -4.4), (3.0, 17.6, -5.4), (4.0, 12.4, -7.4)], [2.0, 1.25, .76], ['baR'], .8); tube(K, [(4.0, 12.4, -7.4), (4.6, 6., -7.0), BF - V(0, .5, 0)], [.80, .55, .40], ['bbR'], .4)
K.dragon(ml=1.25, mw=.86, brow=1.2); K._c('head', (0, .14, .10), (0, .20, -.24), .08, .10, .08); K._c('head', (0, .155, .10), (0, .050, .44), .05, .018, .06); stern(K); K.freeze()
K.horn([(.085, .150, -.04), (.30, .29, -.20), (.66, .33, -.22), (1.02, .30, -.04), (1.26, .44, .18)], [.080, .074, .056, .032, .003], 'horn')
def ring(c, R, nrm, bone, paint, a0=0., r=.42, up=(0, 1, 0)): W.tube(loop(c, R, nrm, 1., a0, 73, up), [r, r * .8, r * .6, r * .8, r], rimp, bone, 'rim', 10, 64, 50); pane(K, c, R * .98, nrm, paint, bone, up=up)
for s, c in ((1, 'R'), (-1, 'L')): ring(BF * V(s, 1, 1), 2.5, (0, 1, .12), 'bb' + c, ground(3. + s), up=(0, 0, 1))
# the front leg on its left side stands; the other one goes into an opening up there and comes down out of another, beside you
W.tube([(-3.9, 15.4, 1.8), (-4.4, 12.6, 1.6), (-5.0, 6.4, 3.6), FF * V(-1, 1, 1) - V(0, .5, 0)], [.80, .92, .55, .40], hide, 'fbL', 'hide', 16, 30, 60); ring(FF * V(-1, 1, 1), 2.6, (0, 1, .12), 'fbL', ground(9.), up=(0, 0, 1))
UP = V(5.2, 9.2, 3.0); nu = (-.05, 1., .42); W.tube([(3.9, 15.4, 1.8), (4.4, 12.6, 1.6), (4.9, 10.8, 2.3), UP + V(.1, -.3, .1)], [.80, .92, .82, .76], hide, 'fbR', 'hide', 16, 20, 40); ring(UP, 2.5, nu, 'fbR', ground(14.), up=(0, 0, 1)); B('farfoot', 'root', (9.4, 9.0, 11.)); DN = V(9.4, 9.0, 11.); nd = (-.10, -.55, .85); W.tube([DN + V(0, .2, -.2), DN + V(.1, -3.2, 1.2), DN + V(-.1, -6.6, 1.4), DN + V(0, -8.9, 2.4)], [.78, .64, .46, .06], hide, 'farfoot', 'hide', 16, 30, 60); ring(DN, 2.7, nd, 'farfoot', place(4.))
person(K, (6.2, 12.6)); velvet(K, tips=[((5., 0, -7.2), 6.), ((0, 15, -13.), 5.)])
ready(K, dict(neck0=[0, .08, 0], neck1=[0, .06, 0], head=[.05, .06, .04], tail0=[0, .2, 0], tail1=[0, .25, 0]))
