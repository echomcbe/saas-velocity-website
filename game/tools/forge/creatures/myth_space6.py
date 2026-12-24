"""VASTARYN rough C, THE LONG ONE WHO WEAVES. One winding body through three tears: behind every tear it goes on elsewhere and in another size, the head with breast and forelegs largest. One line of light along the spine holds it together, even through the air."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from myth_rough import *
K = base('myth_space6', (0, 9.4, 6.2)); C, B = Clay(.13), Clay(.10)
c1, n1 = V(8.6, 11.6, -6.2), unit(V(.10, -.02, 1.)); c2, n2 = V(-8.6, 21.0, -5.0), unit(V(.34, -.10, 1.)); c3, n3 = V(-11.2, 6.6, 2.0), unit(V(.42, .10, 1.))
opening(K, C, c1, n1, [(u * 1.25, v) for u, v in tearline(5.2, 9.6, .7)], 6.5, True, .75, 1.3); opening(K, C, c2, n2, tearline(4.8, 7.6, -.6), 5.2, False, .55, 2.2); opening(K, C, c3, n3, tearline(3.5, 5.8, .4), 3.8, True, .42, 3.4)
# the great piece: out of the first tear, breast, two forelegs that carry, neck high
P1 = [tuple(c1 - n1 * 4.5 + V(0, -.8, 0)), tuple(c1 + V(0, -.8, 0)), (8.2, 11.4, -1.6), (5.6, 11.4, 2.2), (3.0, 10.0, 6.0), (2.4, 14.0, 9.0), (1.8, 18.6, 8.8), (1.2, 21.4, 10.4)]; R1 = [2.4, 2.7, 2.75, 2.85, 3.3, 2.8, 2.25, 1.5]; C.chain(P1, R1, .8, n=56)
C.at((3.0, 0, 6.0), rot(0, -10)).ell((0, 9.0, .4), (2.5, 3.2, 2.9), 1.1).ell((2.0, 9.8, -.2), (1.6, 2.8, 2.2), .7, True, rot(-12)).ell((1.0, 8.6, 2.5), (1.15, 1.8, 1.0), .5, True).chain([(2.4, 9.2, -.2), (3.1, 6.2, -1.3), (3.0, 3.4, .1), (3.0, 1.1, .5)], [2.1, 1.8, 1.2, 1.12], .5, n=24).chain([(-2.4, 9.2, .4), (-3.2, 6.6, .6), (-3.1, 3.6, 2.8), (-3.1, 1.1, 3.4)], [2.1, 1.8, 1.2, 1.12], .5, n=24); fa, fb = C.w([(3.0, 0, .6), (-3.1, 0, 3.5)]); C.at(); paw(C, B, tuple(fa), (-.12, 0, 1), 1.5); paw(C, B, tuple(fb), (-.20, 0, 1), 1.5)
ruff(C, P1[4:], R1[4:], 6.0, .95, 4, 13, -180, 180, .36, (0, 0, -1), .22, 1)
HP = V(1.1, 21.8, 11.0); head(K, C, B, tuple(HP), frame((-.10, -.22, 1.)), 8.8, hs=[(.10, .165, .04), (.20, .32, -.10), (.36, .54, -.30), (.44, .84, -.40), (.36, 1.14, -.30), (.20, 1.36, -.06)])
# the middle piece: out of the second tear, a proud arch, into the third
P2 = [tuple(c2 - n2 * 3.6), tuple(c2), (-6.4, 22.0, 2.6), (-5.6, 17.0, 7.4), (-8.6, 9.8, 8.2), tuple(c3 + n3 * 1.0), tuple(c3 - n3 * 2.6)]; R2 = [1.6, 2.0, 2.15, 2.1, 1.85, 1.6, 1.3]; C.chain(P2, R2, .6, n=52); ruff(C, P2[1:6], R2[1:6], 3.8, .72, 7, 5, -62, 62, .30, (0, 1, 0), .0, 3)
# the smallest: the tail comes home beside the first tear
P3 = [tuple(c1 + V(3.4, -7.0, .4)), (12.6, 3.4, 1.0), (15.0, 2.0, 3.8), (14.4, 3.8, 7.2), (12.6, 6.8, 8.0)]; C.chain(P3, [.95, .9, .78, .55, .2], .4, n=36); ruff(C, P3[2:], [.75, .5, .2], 3.4, .55, 3, 7, -180, 180, .35, (0, 1, 0), .0, 4, -1.)
def spine(P, R, up=(0, 1, 0), k=1.04): Q = catmull(np.array(P, float), 60); T = unit3(np.gradient(Q, axis=0)); u_ = V(*up) - T * (T @ V(*up))[:, None]; u_ = unit3(u_); return Q + u_ * (np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(R)), R) * k)[:, None]
lp = lambda t, q, P: (np.tile(X('#fff6e0'), (len(t), 1)), 1., np.tile(X('#ffe6b0'), (len(t), 1)) * 1.3)
A1, A2, A3 = spine(P1[1:], R1[1:], (0, .5, -1)), spine(P2[1:6], R2[1:6], (0, 1, .6)), spine(P3, [.95, .9, .78, .55, .2])
for A_, r in ((A1, .17), (A2, .13), (A3, .09)): K.W.tube(A_, [r] * 4, lp, 'body', 'light', 8, 110, 10)
for a, b_, bow in ((A1[0], A2[0], V(0, 6, -2)), (A2[-1], A3[0], V(0, -3., 3.))): u = np.linspace(0, 1, 40)[:, None]; K.W.tube(a * (1 - u) + b_ * u + bow * np.sin(np.pi * u), [.06, .035, .035, .06], lp, 'body', 'light', 6, 80, 8)
ring(K, c1 + n1 * .5 + V(0, -.8, 0), n1, 3.0); ring(K, c2 + n2 * .5, n2, 1.7, '#dce8ff'); ring(K, c3 + n3 * .5, n3, 1.45)
put(K, C, 'solid'); put(K, B, 'bonew'); person(K, (7.4, 15.)); close(K)
