"""LIGHT 3, stage 1. CHANTIPEEP, who peeps as hard as it can at the wrong time of day.
Power: the first sliver of a sun, stuck in the down of its rump; every peep pushes it up a finger's breadth, and it lights the down round it from inside
One idea: a yellow puff that has just heard that the sun is its job.
Clear mark of the family: the sun behind the back. Here a sliver with five stubs of rays, in Chanticrow it is half up and has three long feathers of light, in Chanticlair it has risen.
Child: two balls of down, beak wide open, stub wings thrown back, one far too big foot in the air. The comb is one single red crumb, and that crumb glows like an ember."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from chicks import *
GLOW = '#ffc24a'
G_ = globals(); K = Bird('light_03_s1'); b, B, pal, AIR = start(K); X_ = V(1, 0, 0); X = hexc; rg = np.random.default_rng(7)
borrow(G_, 'light_03', 'ball', 'flame')
pal('dn', ['#ffab2c', '#ffcf4e', '#ffe98e', '#fffbe0'], rough=.85, fluff=.16); pal('dn_f', ['#ffc244', '#ffe07a', '#fff4bc', '#fffdf0'], rough=.85, fluff=.16); pal('dn_u', ['#e8648c', '#ff9a7c', '#ffcf80', '#fff0b8'], rough=.85, fluff=.08); pal('dn_b', ['#ff8f4a', '#ffb748', '#ffdc78', '#fff6cc'], rough=.85, fluff=.14); pal('dn_l', ['#ff8a2c', '#ffb23e', '#ffe08a', '#ffffff'], glow=(.45, .55), rough=.85, fluff=.20)
pal('beak', ['#ff7a3c', '#ff9c48', '#ffbe62', '#ffe2a0'], horn=1., rough=.66); pal('beaklo', ['#ff7a3c', '#ff9c48', '#ffcf80'], horn=1., rough=.66); pal('claw', ['#ffb42e', '#ffd468', '#fff0c0'], rough=.5); pal('tongue', ['#c8305c', '#f0607a', '#ff9a90'], rough=.6, glow=(.05, .05))
pal('sun', ['#ffffff', '#fffce6', '#fff0a6', '#ffde6a', '#ffc648', '#ffb040', '#ff9c4a'], glow=(1., .55)); pal('stub', ['#ffffff', '#fff2b0', '#ffd65a', '#ffb23c', '#ff8f4a'], glow=(1., .80)); pal('comb', ['#c81e4a', '#f0403e', '#ff7a3a', '#ffc35a'], glow=(.30, .95), rough=.6); pal('stubw', ['#ff9c3a', '#ffc452', '#ffd86a', '#fff0b4'], rib='#fff6d0', barbs=.15, rough=.8, glow=(.10, .35))
# ---- body: one ball on another, the breast pushed out for the peep
K.H = H = 1.74; K.hc = hc = V(0, .905, .095); K.S, K.L = .5, .2; h = K.h; K.nk = [V(0, .66, .02), hc]; K.nb = V(0, .62, .02); K.tail = [V(0, .43, -.24), V(0, .50, -.36)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .36, -.04]); B('spine', 'hips', [0, .44, 0]); B('chest', 'spine', [0, .54, .02]); B('neck', 'chest', [0, .66, .03]); B('head', 'neck', [0, .74, .05]); B('jaw', 'head', h(0, -.030, .100)); B('tail0', 'hips', [0, .42, -.22]); B('tail1', 'tail0', [0, .47, -.27])
b.ell('hips', [0, .385, -.045], [.250, .215, .240], .08); b.ell('spine', [0, .455, .010], [.268, .250, .262], .08); b.ell('chest', [0, .555, .060], [.232, .196, .224], .08); b.ell('tail0', [0, .440, -.225], [.120, .100, .110], .07)
e, cc = K._e, K._c; K.nz = .43
e('head', (0, .008, -.020), (.146, .138, .146), .05); e('head', (.054, -.042, .040), (.090, .080, .092), .05); e('head', (0, .040, .050), (.108, .082, .092), .05); cc('head', (0, -.006, .100), (0, -.014, .142), .050, .036, .035); e('jaw', (0, -.046, .096), (.044, .024, .048), .03)
IRIS = iris(['#fff8d0', '#ffd95c', '#ffab3a', '#f26a3e', '#9a2456', '#4a1048'], rim='#3a0e30', dark='#1a0618', pupil=.40, top=.74)
K.eyeball((.100, .006, .096), (.74, .02, .67), 6, .0700, 1.30, [(-1.00, -.16), (-.86, .28), (-.46, .62), (.08, .78), (.58, .70), (.96, .30), (.92, -.30), (.50, -.74), (-.10, -.86), (-.66, -.70), (-.94, -.40)], sink=.002, hollow=(1.36, 1.26, .90), lift=.34, rim=(.0044, .0060), paint=IRIS)
# ---- stub wings: a lobe and a thumb, thrown back
SH = V(.200, .610, .020); HA = V(.365, .500, -.030); [B('wa' + s_, 'chest', SH * V(q, 1, 1)) for q, s_ in ((-1, 'L'), (1, 'R'))]
b.cap('waR', SH - X_ * .04, lerp(SH, HA, .7), .080, .068, .06); b.ell('waR', HA, [.072, .108, .058], .05, rot(0, 0, 40)); b.ell('waR', HA + V(.030, .056, .046), [.030, .046, .030], .028, rot(20, 0, -30))
# ---- legs
J = [V(.112, .300, -.010), V(.134, .200, .050), V(.124, .116, -.012), V(.134, .042, .034)]
claws = legs(K, J, [.084, .058, .032, .029], ((-34, .132, .0235), (3, .158, .0255), (39, .134, .0235), (180, .088, .0215)), foot=.040, thigh=([.116, .270, .006], [.094, .088, .096], .05))
K.freeze(); claws(.8)
# ---- the sliver of sun in the down of the rump
SC, SR = V(0, .565, -.300), .138; UP = unit(V(0, 1., -.42)); BK = unit(np.cross(X_, UP)); BK = BK * -np.sign(BK[2]); ball(SC, SR, 'sun', 'tail1', 20, 32)
for i, (a, L_, w) in enumerate(((0, .250, .042), (32, .165, .036), (62, .205, .038), (94, .120, .030))):
    d = UP * np.cos(rad(a)) + X_ * np.sin(rad(a)); o = SC + d * SR * .86; flame([o, o + d * L_ * .35, o + d * L_ * .72 + BK * .010 * i, o + d * L_ + BK * .020], w, .013, 'stub', 'tail1', mirror=a > 0, side=BK, m=10, seg=8)
# ---- beak, closed in rest, thrown open by the peep
UPL = [(-.016, .100), (-.020, .154), (-.027, .196), (-.040, .226)]
K.loft([(.038, .098), (.037, .150), (.014, .198), (-.038, .229)], UPL, [.054, .049, .035, .002], 'beak', 'head', n=26, ridge=.30, seg=22); K.loft([(-.018, .098), (-.022, .150), (-.028, .186), (-.040, .210)], [(-.052, .098), (-.057, .148), (-.051, .182), (-.042, .211)], [.051, .045, .031, .002], 'beaklo', 'jaw', n=20, seg=18, ridge=-.26)
K.hard2([h(0, -.032, .090), h(0, -.025, .126), h(0, -.021, .160), h(0, -.027, .184)], [.024, .029, .024, .006], 'tongue', 'jaw', mirror=False, n=12, seg=12)
# ---- one red crumb of a comb, and behind it two hairs of down that stand up because it shouts
p, _ = K.hit(h(0, .05, .010), V(0, 1, .10), .5); print('comb foot', p.round(3)); flame([p - V(0, .024, 0), p + V(.004, .040, .010), p + V(-.006, .092, -.002), p + V(.010, .150, -.040)], .050, .036, 'comb', 'head', side=X_, m=12, seg=10)
for a, L_, x_ in ((-20, .100, -.016), (24, .084, .018), (4, .120, 0.)): p, _ = K.hit(h(x_, .05, -.058), V(0, 1, -.2), .5); d = unit(V(np.sin(rad(a)), 1, -.55)); K.quill(p - d * .012, d, (0, .5, 1), L_ * H * .8, .0165 * H, 'dn_l', 'head', 'plume', bend=-.22, camber=.35, mirror=False, m=10, nx=5)
# ---- three quills in every stub, still half in their sheaths
fd = unit(HA - SH + V(.02, -.02, -.02)); fn = unit(np.cross(fd, unit(V(.25, .1, -1))))
for i, a in enumerate((-24, 2, 28)): d = unit(fd * np.cos(rad(a)) + fn * np.sin(rad(a))); K.quill(HA + d * .052, d, (.25, .1, -1), (.100, .124, .100)[i], .0225, 'stubw', 'waR', 'petal', bend=.06, side=.06 * (i - 1), camber=.30, m=9, nx=5)
K.lay()
# ---- down: longer and full of light round the sun
eb = K.ball; EO = eb['c'] + eb['d'] * eb['R']; hd = lambda P: np.linalg.norm(P - hc, axis=1) < .285; BM = h(0, -.012, .150)
def keep(P, N): return ((np.hypot((P - EO) @ eb['u'] / 1.13, (P - EO) @ eb['v'] / .97) > eb['z']) | ((P - EO) @ eb['d'] < -.7 * eb['z'])) & (np.linalg.norm(P - BM, axis=1) > .046 * H) & (P[:, 1] > .150) & ~((P[:, 1] < .30) & (N[:, 1] < -.55)) & (np.linalg.norm(P - SC, axis=1) > SR * 1.02)
near = lambda P: np.minimum(np.linalg.norm(P - EO, axis=1) - eb['z'], np.linalg.norm(P - BM, axis=1) - .042 * H)
wing = lambda P: (P[:, 0] > .27) & (P[:, 1] < .64); by = lambda P: np.linalg.norm(P - SC, axis=1) < SR * 1.75
def flow(P, N):
    q = P - h(0, .0, .15); f = np.where(hd(P)[:, None], unit3(q) + V(0, .10, -.45), V(0, -1., -.35) + N * V(.4, 0, .2)); w = wing(P); f[w] = fd; k = by(P) & ~w; f[k] = unit3(P[k] - SC) + V(0, .5, -.2); return f
down(K, keep, lambda P, N: np.where(hd(P), lerp(.024, .062, smooth(.01, .16, near(P))), np.where(wing(P), .052, np.where(by(P), .084, np.where(P[:, 1] > .615, .046, .074)))), lambda P, N: np.where(hd(P), lerp(.0125, .0240, smooth(.01, .14, near(P))), np.where(wing(P), .0200, np.where(P[:, 1] > .615, .0185, .0255))), lambda P, N: np.where(by(P), 'dn_l', np.where(hd(P) & (near(P) < .12), 'dn_f', np.where((P[:, 1] < .27) | ((N[:, 1] < -.30) & (P[:, 1] < .50) & ~wing(P)), 'dn_u', np.where((N[:, 2] < -.25) & ~hd(P), 'dn_b', 'dn')))),
     lambda P, N: np.where(wing(P), 'waR', np.where(hd(P) & (P[:, 1] > .70), 'head', np.where(by(P) & (P[:, 2] < -.18), 'tail0', np.where(P[:, 1] > .55, 'chest', np.where(P[:, 1] > .40, 'spine', np.where((P[:, 1] < .30) & (P[:, 0] > .05), 'baR', 'hips')))))), (0, .12, -.42), (.52, 1.22, .42), flow=flow, width=.44, lift=lambda P, N: np.where(near(P) < .06, .16, np.where(by(P), .42, .28)))
# ---- skin under the down: coral throat behind the beak, gold feet, light round the sun
def feet(A, N, q, P): g = smooth(.02, .07, np.hypot(A[:, 0] - .134, A[:, 2] - .034)) * (A[:, 1] < .10); return smooth(.21, .17, A[:, 1]), mix(ramp(['#ff9a5a', '#ff7a5c', '#ee5a74'], np.clip(A[:, 1] / .20, 0, 1)), X('#ffc84e'), g) * (1 - .22 * smooth(.3, -.7, N[:, 1]))[:, None], .10 * g
def lidline(A, N, q, P): D = A - eb['c']; u, v = D @ eb['u'] / eb['z'], D @ eb['v'] / eb['z']; return smooth(.150, .060, poly(u, v, eb['shape'])) * (D @ eb['d'] > 0) * lerp(.35, 1., smooth(-.5, .2, v)), X('#54263a'), 0.   # only the edge of the lid itself, no brow
def gape(A, N, q, P): return smooth(1.15, .85, np.linalg.norm((q - V(0, -.026, .128)) / V(.040, .026, .040), axis=1)), X('#b8244e'), .06
def lit(A, N, q, P): d_ = np.linalg.norm(A - SC, axis=1); return .9 * np.exp(-((d_ - SR) / .10) ** 2), X('#ffdc7a'), .55
K.coat('#ffd76a', '#fff0b4', '#ffb45c', 'slick', .05, marks=[feet, gape, lit, lidline], tone=.10, gap=.2)
# ---- it peeps: breast out, head back, beak wide open, stubs thrown back, one foot forgotten in the air
K.shade = (1., .84, .74); K.lift = .0; K.pose = dict(spine=[-.10, .06, .0], chest=[-.10, .06, .0], neck=[-.02, .04, 0], head=[-.04, .06, .10], jaw=[.52, 0, 0], tail0=[.10, 0, 0], waR=[.10, -.25, .34], waL=[.10, .25, -.42], baL=[-.62, 0, 0], bbL=[.46, 0, 0], bcL=[-.20, 0, 0], bdL=[.52, 0, 0]); K.alive = .05
from fairykit import follow; follow(K)   # the down bends with the skin, so no bald seam opens at neck, wing or knee
from wonder import wonder
wonder(K, shed=[('stub', .3)], into='light', trace='light', colors=['#6a48b8', '#ff9a5a', '#fff2b0'], power='sun', reach=.24)
from solid import solid; solid(K)   # the skin itself never dissolves
K.save(res=.0060, tris=20000, head_tex=1.8)
