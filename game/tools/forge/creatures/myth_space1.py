"""VASTARYN draft 1, THE TWO OPENINGS. Its shoulders grow into two great rims like wings; the neck goes into one and the head comes out of the other, close to you.
Body plan: a tower of breast on two limbs that end in points, no hind legs, a long tail on the floor.
Power: the rims."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from myth_form_kit import *
RC, RR, NR_ = V(10.6, 21.4, -2.0), 6.6, (.26, -.10, 1.)
K = begin('myth_space1', 9.4, (0, 18.4, 13.)); W, b, B, h = K.W, K.b, K.b.bone, K.h
K.nb = V(0, 15., 1.); K.nk = [V(0, 16., 1.)]
B('hips', 'root', (0, 4.0, -6.4)); B('spine', 'hips', (0, 8.0, -4.2)); B('chest', 'spine', (0, 12.6, -1.4))
# one swing from the breast to the tip of the tail: deep breast high up, a waist, small hips low behind
tube(K, [(0, 1.5, -8.4), (0, 3.2, -6.8), (0, 6.6, -4.9), (0, 10.2, -2.8), (0, 13.4, -1.0), (0, 15.4, .2)], [1.35, 1.6, 1.45, 1.9, 3.0, 2.2], ['hips', 'spine', 'chest'], 1.2)
b.ell('chest', (0, 12.2, 1.0), (2.7, 4.4, 2.9), 1.5, rot(-14)); b.ell('chest', (2.4, 15.0, -.8), (2.2, 1.7, 2.1), 1.3)
TL = [(0, 1.7, -8.2), (0, .85, -11.6), (0, .66, -15.8), (0, .52, -20.4), (0, .38, -25.), (0, .16, -30.)]; p_ = 'hips'
for i in range(5): p_ = B(f'tail{i}', p_, TL[i])
tube(K, TL, [1.45, 1.05, .82, .60, .36, .06], [f'tail{i}' for i in range(5)], .4)
# two limbs like pillars that end in a point
K.pair('fa', 'chest', (3.2, 14.8, -.8)); K.pair('fb', 'fa', (5.7, 8.4, -2.2)); tube(K, [(2.8, 15.0, -.7), (4.6, 12.0, -1.6), (5.7, 8.4, -2.2)], [2.0, 1.55, .86], ['faR'], .9); tube(K, [(5.7, 8.6, -2.2), (5.9, 7.2, -1.6), (5.6, 4.0, .2), (5.0, .06, 2.4)], [.92, .98, .62, .05], ['fbR'], .5)
# the shoulders run out into horns, the horns part and close: that is the opening
K.pair('rim', 'chest', (3.4, 15.8, -1.2)); x, y, z = frame(NR_); a0 = np.radians(214); foot = RC + (x * np.sin(a0) + y * np.cos(a0)) * RR; tube(K, [(2.2, 14.8, -1.), (4.6, 15.4, -2.0), foot], [1.9, 1.25, 1.02], ['rimR'], .9)
# the head: far away from its own neck. Built in the middle, two bones carry it over to the other opening
piv = V(0, RC[1], -11.); L_ = np.hypot(RC[0], RC[2] - piv[2]); th = np.arctan2(RC[0], RC[2] - piv[2]); B('far0', 'chest', piv); B('far1', 'far0', (0, RC[1], piv[2] + L_)); S0 = V(0, RC[1], piv[2] + L_); K.hc = h0 = V(0, 18.8, S0[2] + 9.2); B('head', 'far1', h(0, .04, -.20)); B('jaw', 'head', h(0, -.10, 0))
tube(K, [S0 + V(0, 0, -.5), S0 + V(0, .5, 2.6), S0 + V(0, .1, 5.4), h0 + V(0, .7, -2.0), h0 + V(0, 0, -.4)], [1.55, 1.48, 1.40, 1.45, 1.5], ['far1', 'far1', 'head'], .6)
K.dragon(ml=1.30, mw=.78, brow=1.3); K._c('head', (0, .13, .12), (0, .20, -.30), .075, .10, .08); K._c('head', (0, .155, .10), (0, .050, .46), .055, .018, .06); stern(K, size=.070); K.freeze()
K.horn([(.070, .150, .02), (.115, .265, -.26), (.150, .335, -.72), (.165, .36, -1.24), (.170, .47, -1.70)], [.070, .066, .050, .030, .003], 'horn'); K.horn([(.13, .02, -.10), (.21, -.02, -.36), (.25, -.03, -.66)], [.040, .032, .003], 'horn')
# the neck that leaves: up from the shoulders, over, and into the other opening
LC = RC * V(-1, 1, 1); nrmL = V(-.26, -.10, 1.); W.tube([(0, 13.6, .4), (.5, 17.4, 1.9), (.2, 21.8, 3.8), (-2.4, 25.0, 4.9), (-6.4, 24.9, 3.0), LC + V(0, .6, 0), LC + V(-2.4, -2.3, -2.2)], [2.3, 1.95, 1.64, 1.54, 1.52, 1.52, 1.5], hide, ['chest', 'neck0', 'neck1', 'neck2', 'rimL'], 'hide', 22, 60, 90)
B('neck0', 'chest', (.5, 17.4, 1.9)); B('neck1', 'neck0', (.2, 21.8, 3.8)); B('neck2', 'neck1', (-2.6, 25.2, 5.0)); K.nb = V(0, 15., 1.)
pane(K, RC, RR * .98, NR_, place(1.), 'rimR'); pane(K, LC, RR * .98, nrmL, place(6., .1), 'rimL'); rim(K, RC, RR, 1.08, NR_, 'rimR', a0, mirror=True)
collar(K, LC + V(0, .6, 0) - nrmL * .05, (-3.4, -3.3, -4.0), nrmL, 1.62, 'rimL'); collar(K, S0 + V(0, .05, .1), (0, .1, 1.), (0, 0, 1.), 1.66, 'far1'); person(K, (1.0, 11.)); velvet(K, tips=[((5.0, 0, 2.4), 6.5), ((0, .2, -30.), 10.)])
ready(K, dict(far0=[0, float(th), 0], far1=[0, float(-th) - .06, 0], head=[.16, -.14, .05], tail0=[0, .30, 0], tail1=[0, .45, 0], tail2=[0, .55, 0], tail3=[0, .55, 0], tail4=[0, .5, 0]))
