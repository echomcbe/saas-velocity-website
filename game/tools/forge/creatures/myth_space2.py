"""VASTARYN draft 2, THE OTHER DAY. A flyer. Under its wings it is another day: whoever stands below does not see its shadow but the sky and the land of another place.
Body plan: a flat, immense glider, a long neck that bends down to you, no legs, two long tails.
Power: the underside of the wings."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from myth_form_kit import *
K = begin('myth_space2', 8.8, (0, 11.6, 18.2)); W, b, B, h = K.W, K.b, K.b.bone, K.h; K.nb = V(0, 17., 5.); K.nk = [V(0, 17., 6.)]
B('fly', 'root', (0, 16., 0)); B('hips', 'fly', (0, 16., -6.)); B('chest', 'fly', (0, 16.2, 1.)); B('neck0', 'chest', (0, 16.6, 5.6)); B('neck1', 'neck0', (0, 16.8, 10.)); B('neck2', 'neck1', (0, 15.4, 13.8)); B('head', 'neck2', h(0, .16, -.20)); B('jaw', 'head', h(0, -.10, 0))
tube(K, [(0, 16., -9.), (0, 16., -5.), (0, 16.1, -1.), (0, 16.2, 3.), (0, 16.6, 6.)], [.9, 1.5, 2.2, 2.8, 1.9], ['hips', 'chest'], 1.2); b.ell('chest', (0, 15.4, 2.6), (2.5, 2.3, 3.6), 1.4); b.ell('chest', (2.0, 16.9, 4.2), (2.2, .9, 2.0), 1.2)
tube(K, [(0, 16.4, 4.6), (0, 17.0, 8.6), (0, 16.6, 12.4), (0, 14.4, 15.4), h(0, .10, -.12)], [2.1, 1.5, 1.25, 1.25, 1.35], ['neck0', 'neck1', 'neck2', 'head'], .6)
K.pair('ta', 'hips', (.7, 16., -8.)); K.pair('tb', 'ta', (1.6, 16., -13.)); K.pair('tc', 'tb', (2.8, 16., -18.)); tube(K, [(.5, 16., -7.5), (1.5, 16.1, -12.6), (2.8, 16., -18.), (5.0, 15.6, -23.)], [1.15, .72, .44, .05], ['taR', 'tbR', 'tcR'], .5)
K.dragon(ml=1.25, mw=.80, brow=1.3); K._c('head', (0, .13, .12), (0, .20, -.30), .08, .11, .08); K._c('head', (0, .155, .10), (0, .050, .46), .055, .018, .06); stern(K, size=.070); K.freeze()
K.horn([(0, .06, .16), (0, .30, -.20), (0, .56, -.70), (0, .66, -1.24)], [.085, .085, .055, .003], 'horn', mirror=False, flat=.45); K.horn([(.12, .08, -.06), (.24, .10, -.36), (.34, .16, -.74)], [.050, .040, .003], 'horn')
# the wings: one sheet from the shoulder to a long point, the hind edge hangs in two waves. Above hide, below the other day
n, m = 60, 26; u = np.linspace(0, 1, n); F = catmull(np.array([(1.2, 16.4, 6.4), (5.0, 17.6, 8.6), (10.5, 18.4, 8.2), (16.0, 17.8, 4.0), (20.4, 16.2, -3.0), (22.6, 14.6, -9.6)]), n); R_ = catmull(np.array([(.9, 15.9, -8.2), (4.4, 15.6, -11.8), (8.2, 16.2, -8.6), (12.2, 16.2, -9.6), (17.0, 15.8, -8.4), (22.4, 14.5, -9.9)]), n); s = np.linspace(0, 1, m)[:, None, None]; P = F[None] * (1 - s) + R_[None] * s; P[..., 1] += 1.5 * np.sin(np.pi * s[..., 0]) * (1 - u[None]) ** .5 * smooth(0, .15, u)[None]
P = P.transpose(1, 0, 2); K.pair('wa', 'chest', (1.6, 16.6, 1.)); K.pair('wb', 'wa', (9.0, 17., 1.)); K.pair('wc', 'wb', (16.5, 16.6, -2.)); N3 = ['waR', 'wbR', 'wcR']; Pi = P - V(0, .34, 0)
W.sheet(P, hide, N3, 'hide', 300, mirror=True)
def land(t, q, X_): x, y = X_[:, 0] / 17., (X_[:, 2] + .5) / 11.; c, _, e = place(2., -.12)(np.hypot(x, y) * .62, np.arctan2(x, y) / np.pi, X_); return c, 1., e
W.sheet(Pi[:, ::-1], land, N3, 'place', 420); W.sheet(Pi * V(-1, 1, 1), land, ['waL', 'wbL', 'wcL'], 'place', 420)
W.tube(P[:, 0] - V(0, .17, 0), [1.0, .78, .62, .46, .30, .06], rimp, N3, 'rim', 12, 70, 60, mirror=True); W.tube(P[:, -1] - V(0, .17, 0), [.40, .30, .34, .26, .22, .05], rimp, N3, 'rim', 8, 70, 40, mirror=True)
person(K, (1.5, 9.)); velvet(K, tips=[((5., 15.6, -23.), 8.)])
ready(K, dict(fly=[-.98, 0, .10], neck1=[.20, .06, 0], neck2=[.36, .08, 0], head=[.95, .10, .05], waR=[0, 0, .10], waL=[0, 0, -.16], wcR=[0, 0, -.10], wcL=[0, 0, .10], taR=[.15, .1, 0], taL=[.10, .1, 0]))
