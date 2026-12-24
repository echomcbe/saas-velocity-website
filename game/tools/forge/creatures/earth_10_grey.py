"""Throw-away grey form for the redesign of earth_10 (horseshoe crab with a face one finds at once). Delete after the lead's answer."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from earth_a_kit import *
H = .80; K = Rock('earth_10_grey'); b = K.b; B = b.bone
eyes_with(iris=(.0, .0, .78), pupil=(.54, .66), edge=.07)
K.S, K.L, K.H = .7, .6, H; K.hc = V(0, .60, .50); hc = K.hc; h = K.h; N_ = [V(0, .52, .20), V(0, .56, .32)]; K.nk = N_; K.nb = N_[0]
B('root', None, [0, 0, 0]); B('chest', 'root', [0, .50, -.05]); B('neck', 'chest', N_[0]); B('head', 'neck', h(0, -.06, -.14)); B('jaw', 'head', h(0, -.14, 0))
T = K.tail = [V(0, .56, -.66), V(0, .62, -.98), V(0, .84, -1.24), V(0, 1.16, -1.36), V(0, 1.48, -1.30)]; p = 'chest'
for i in range(4): p = B(f'tail{i}', p, T[i])
R_s = rot(-17)      # the shield: a high horseshoe, its front lifted like a brow over the face, two points running back
def S_(x, y, z): return V(0, .80, .02) + R_s @ V(x, y, z)
b.ell('chest', S_(0, .00, .02), [.66, .31, .60], .05, R_s)
for sx in (-1, 1): b.cap('chest', S_(sx * .42, -.06, -.20), S_(sx * .52, -.13, -.74), .15, .022, .07)
b.cut('chest', S_(0, -.34, .02), [.60, .30, .56], .03, R_s); b.cut('chest', S_(0, -.16, -.82), [.34, .34, .26], .05, R_s)
b.ell('chest', S_(0, .285, -.10), [.25, .075, .30], .03, R_s); b.cut('chest', S_(0, .365, -.10), [.19, .075, .235], .015, R_s)      # the old sea lies on top, in a shallow pool with a rim
for sx in (-1, 1): b.cap('chest', S_(sx * .06, .29, .22), S_(sx * .40, .12, .46), .040, .022, .045)
b.ell('chest', [0, .52, -.05], [.33, .22, .42], .08); b.chain(['neck', 'neck', 'head'], [V(0, .52, .06)] + N_ + [h(0, 0, -.1)], [.22, .21, .20, .18], .09)
b.chain([f'tail{i}' for i in range(4)], T, [.13, .092, .062, .036, .006], .06)
for i, (z, out, fz) in enumerate(((.20, .66, .60), (-.08, .76, .02), (-.34, .66, -.62))):
    P0 = V(.24, .46, z); P1 = V(out * .82, .52, (z + fz) / 2); P2 = V(out, .24, fz); P3 = V(out * 1.02, .055, fz + .06); K.pair(f'l{i}a', 'chest', P0); K.pair(f'l{i}b', f'l{i}aR'[:-1], P1); K.pair(f'l{i}c', f'l{i}b', P2)
    b.cap(f'l{i}aR', P0, P1, .120, .095, .05); b.cap(f'l{i}bR', P1, P2, .095, .075, .03); b.cap(f'l{i}cR', P2, P3, .078, .058, .03)
    for d_ in (-.6, .1, .8): b.cap(f'l{i}cR', P3, P3 + V(np.sin(d_) * .10, -.032, np.cos(d_) * .10), .040, .018, .02)
K._e('head', (0, .00, -.06), (.270, .200, .210), .07); K._e('head', (.150, -.085, .02), (.125, .105, .135), .06); K._e('head', (0, -.075, .12), (.150, .105, .110), .05); K._c('head', (.04, .14, .08), (.23, .11, -.02), .050, .040, .04); K._e('jaw', (0, -.180, .04), (.140, .060, .130), .05)
K.nz = .25; K.nos = []; K.mouth(-.135, .06, .24, .0035, .12, 0., bow=.03)
K.freeze(); ED = unit(V(.40, .02, .92)); p, n = K.hit(h(.125, .020, .0), ED, .5); EO = (p - hc) / H
R_ = np.stack([unit(np.cross(V(0, 1, 0), ED)), np.cross(ED, unit(np.cross(V(0, 1, 0), ED))), ED], 1); b.cut('head', h(*(EO + ED * .012)), V(.090, .078, .030) * H, .015 * H, R_); b.ell('head', h(*(EO - ED * .048)), V(.084, .072, .052) * H, .010 * H)
b.cap('head', h(*(EO + V(-.09, .085, .012))), h(*(EO + V(.09, .09, -.03))), .034 * H, .028 * H, .03 * H)
EYES['moon'] = [(-1.0, -.14), (-.62, .34), (-.05, .52), (.52, .48), (1.02, .14), (.78, -.34), (.28, -.62), (-.28, -.64), (-.74, -.44)]
K.look('moon', at=tuple(EO - ED * .002), look=tuple(ED), size=.104, top='#101820', low='#6a8a90', tilt=0, lid=.018, glow=.15, lash='#202020', pupil='#060608')
K.freeze()
K.pal('claw', ['#606060', '#909090', '#c8c8c8'], rough=.7)
K.coat('#9a9a9a', '#8e8e8e', '#a8a8a8', tex='hide', size=.05, relief=.2, tone=.05, gap=.2, mouthc='#505050', rough=.85)
K.pose = {}
K.save(res=.008, tris=30000)
