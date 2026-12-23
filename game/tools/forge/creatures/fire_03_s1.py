"""FIRE 3, stage 1. BRANDIL, a lump of coal that rolled out of the hearth and found out that it is a bird.
Power: the embers under its own down; whenever it puffs itself up one sees the fire between the soot, and the one great feather it owns already burns at the tip.
One idea: it has exactly one real flight feather, far too long for it, and drags it along behind like a sceptre.
Clear mark of the family: the ring of fire round the eye, the flame at the nape, and one burnt feather that has come loose and flies beside it. Here all three as small as a match; Brandarel wears them patchy, Brandavar is made of them.
Child: two balls of soot, a yellow beak with a black tip, feet far too large, breast pushed out."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from chicks import *
from firekit import Fire
GLOW = '#ff8a3a'
G_ = globals(); K = Bird('fire_03_s1'); b, B, pal, AIR = start(K); X_ = V(1, 0, 0); X = hexc
# soot: ember at the root, violet black, a grey breath on the tips
pal('dn', ['#d8430c', '#2b2028', '#2c2935', '#4b4659'], rough=.92, glow=(.34, 0.)); pal('dn_f', ['#4a1a16', '#25222d', '#353140', '#5a5469'], rough=.92, glow=(.10, 0.)); pal('dn_u', ['#ff7a1a', '#c2340c', '#3a2028', '#2c2935'], rough=.92, glow=(.52, .02)); pal('dn_b', ['#a8300c', '#221f29', '#2a2733', '#3f3b4c'], rough=.92, glow=(.26, 0.)); pal('dn_e', ['#1f1c25', '#3a2229', '#a8300e', '#ff9a30'], rough=.88, glow=(0., .55))
pal('beak', ['#ffc23c', '#ffad2c', '#c8681e', '#33221f', '#15100f'], horn=1., rough=.62); pal('beaklo', ['#ffc23c', '#f29a28', '#4a2c20'], horn=1., rough=.62); pal('claw', ['#4a3630', '#2a201e', '#141010'], rough=.55); pal('tongue', ['#5a120a', '#d8451c', '#ff8a3a'], rough=.6, glow=(.05, .10))
pal('great', ['#3a3542', '#24222c', '#1b1a21', '#1a181f', '#5a1a10', '#f0560e', '#ffc04a'], rib='#0f0e13', barbs=.30, vane=44, rough=.66, glow=(0., .60)); pal('stubw', ['#4a4557', '#2a2833', '#1f1d26', '#8a240c', '#ff8a24'], rib='#15141a', barbs=.25, vane=14, rough=.7, glow=(0., .50))
# ---- body: one ball on another, the breast pushed out
K.H = H = 1.76; K.hc = hc = V(0, .915, .080); K.S, K.L = .5, .2; h = K.h; K.nk = [V(0, .66, .02), hc]; K.nb = V(0, .62, .02); K.tail = [V(0, .43, -.24), V(0, .46, -.42)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .36, -.04]); B('spine', 'hips', [0, .44, 0]); B('chest', 'spine', [0, .54, .02]); B('neck', 'chest', [0, .66, .03]); B('head', 'neck', [0, .74, .05]); B('jaw', 'head', h(0, -.036, .085)); B('tail0', 'hips', [0, .42, -.22]); B('tail1', 'tail0', [0, .43, -.30])
b.ell('hips', [0, .385, -.045], [.272, .222, .256], .08); b.ell('spine', [0, .455, .010], [.292, .256, .276], .08); b.ell('chest', [0, .560, .062], [.244, .200, .230], .08); b.ell('tail0', [0, .425, -.250], [.095, .070, .100], .06)
e, cc = K._e, K._c; K.nz = .45
e('head', (0, .008, -.020), (.146, .138, .148), .05); e('head', (.054, -.040, .040), (.090, .080, .092), .05); e('head', (0, .042, .050), (.110, .080, .092), .05); cc('head', (0, .000, .100), (0, -.008, .146), .052, .038, .035); e('jaw', (0, -.045, .096), (.044, .025, .048), .03)
COALEYE = iris(['#fff2b8', '#ffc83e', '#ff8a1e', '#e2480e', '#8a1c10'], rim='#200a0a', dark='#090507', pupil=.50, radial=True, top=.60, calm=.6, glow=.75)
K.eyeball((.102, .006, .096), (.72, .02, .69), 5, .0680, 1.32, [(-1.02, -.18), (-.86, .22), (-.44, .50), (.12, .64), (.62, .60), (1.00, .24), (.92, -.32), (.50, -.74), (-.10, -.84), (-.66, -.68), (-.96, -.42)], sink=.001, hollow=(1.34, 1.24, .62), lift=.40, rim=(.0062, .0090), paint=COALEYE)
# ---- mittens, a little lifted
SH = V(.210, .600, .020); HA = V(.392, .505, .020); [B('wa' + s_, 'chest', SH * V(q, 1, 1)) for q, s_ in ((-1, 'L'), (1, 'R'))]
b.cap('waR', SH - X_ * .04, lerp(SH, HA, .7), .082, .070, .06); b.ell('waR', HA, [.074, .112, .058], .05, rot(0, 0, 44)); b.ell('waR', HA + V(.026, .058, .050), [.031, .048, .031], .028, rot(20, 0, -32))
# ---- legs
J = [V(.114, .300, -.010), V(.136, .202, .050), V(.126, .116, -.012), V(.136, .042, .034)]
claws = legs(K, J, [.086, .060, .032, .029], ((-34, .132, .0240), (3, .158, .0260), (39, .134, .0240), (180, .088, .0215)), foot=.040, thigh=([.118, .270, .006], [.096, .090, .098], .05))
K.freeze(); claws(.75); F = Fire(K, 9)
# ---- the beak of a hawk that has not hunted yet
UPL = [(-.016, .106), (-.018, .150), (-.022, .184), (-.036, .206), (-.052, .214)]
K.loft([(.040, .106), (.044, .148), (.030, .188), (-.010, .216), (-.056, .215)], UPL, [.050, .047, .037, .022, .003], 'beak', 'head', n=30, ridge=.30, seg=22); K.loft([(-.015, .096), (-.018, .140), (-.022, .174), (-.036, .196)], [(-.046, .096), (-.050, .140), (-.046, .174), (-.038, .197)], [.048, .043, .032, .002], 'beaklo', 'jaw', n=20, seg=18, ridge=-.26); K.hard2([h(0, -.030, .090), h(0, -.024, .126), h(0, -.021, .156), h(0, -.028, .178)], [.022, .026, .021, .005], 'tongue', 'jaw', mirror=False, n=12, seg=12)
# ---- three quills in every mitten: the middle one smoulders already
fd = unit(HA - SH + V(.02, .05, 0)); fn = unit(np.cross(fd, unit(V(-.2, .2, 1))))
for i, a in enumerate((-26, 2, 30)):
    d = unit(fd * np.cos(rad(a)) + fn * np.sin(rad(a))); L_ = (.120, .165, .125)[i]; K.quill(HA + d * .050, d, (.15, .1, 1), L_, .0265, 'stubw', 'waR', 'prim', bend=-.05, side=.07 * (i - 1), camber=.25, m=10, nx=5)
    F.lick(HA + d * (.050 + L_ * .74), d + V(0, .35, 0), (.060, .115, .070)[i], (.012, .019, .013)[i], 'waR', sway=.10, mirror=True, more=0)
# ---- the sceptre: one real flight feather, far too long, carried behind it with great dignity
o = V(0, .425, -.290); d = unit(V(-.30, -.16, -1.)); up = unit(V(.10, 1, -.10)); LG = 1.02
K.quill(o, d, up, LG, .072, 'great', 'tail1', 'prim', bend=.16, side=-.10, camber=.22, twist=.10, mirror=False, m=22, nx=7, th=.0045); q_ = unit(np.cross(d, up)); tip = o + d * LG + up * .16 * LG - q_ * .10 * LG; back = o + d * LG * .86 + up * .16 * LG * .74 - q_ * .10 * LG * .74
F.lick(back - d * .10, unit(tip - back) + V(0, .30, 0), .36, .046, 'tail1', sway=.13, more=2); F.lick(back - d * .02 + V(.02, .01, 0), unit(tip - back) + V(.10, .75, 0), .22, .030, 'tail1', sway=.10, more=0)
for i, a in enumerate((-30, 30)): d2 = unit(V(np.sin(rad(a)), .45, -np.cos(rad(a)))); K.quill(V(0, .435, -.315), d2, (0, 1, .4), .120, .030, 'stubw', 'tail0', 'petal', bend=.10, camber=.30, mirror=False, m=9, nx=5)
# ---- the flame at the nape: three licks and no more
for (y, z, L_, w, x_) in ((.10, -.060, .200, .030, 0.), (.07, -.100, .155, .026, .035), (.03, -.125, .115, .021, -.030)): p, n = K.hit(h(x_, y * .4, z * .5), V(x_ * 3, .7 + y, -1.), .5); F.lick(p - n * .014, unit(V(x_ * 6, .75, -1.)), L_, w, 'head', sway=.14, more=1)
# ---- one feather has let go: it flies beside the mitten, the fire streams behind it
B('orb0', 'chest', V(-.66, .74, .10)); a_, d3 = V(-.640, .700, .110), unit(V(-.55, .72, .12)); K.quill(a_, d3, (.1, .1, 1), .125, .0250, 'stubw', 'orb0', 'prim', bend=.05, camber=.3, mirror=False, m=10, nx=5); F.lick(a_ + d3 * .035, -d3 + V(.10, .10, 0), .105, .0165, 'orb0', sway=.12, more=0)
K.lay()
# ---- down: short on the face, thick on the belly; the breast glows at its edges
eb = K.ball; EO = eb['c'] + eb['d'] * eb['R']; hd = lambda P: np.linalg.norm(P - hc, axis=1) < .290; BM = h(0, -.004, .150)
el = lambda P: (np.hypot((P - EO) @ eb['u'] / 1.12, (P - EO) @ eb['v'] / .92) - eb['z'])
def keep(P, N): return ((el(P) > .012) | ((P - EO) @ eb['d'] < -.7 * eb['z'])) & (np.linalg.norm(P - BM, axis=1) > .044 * H) & (P[:, 1] > .150) & ~((P[:, 1] < .30) & (N[:, 1] < -.55)) & ~((np.abs(P[:, 1] - .690) < .012) & (np.linalg.norm(P[:, [0, 2]], axis=1) < .25))
near = lambda P: np.maximum(0, np.minimum(np.linalg.norm(P - EO, axis=1) - eb['z'], np.linalg.norm(P - BM, axis=1) - .042 * H)); wing = lambda P: (P[:, 0] > .285) & (P[:, 1] < .66); breast = lambda P: (P[:, 2] > .10) & (P[:, 0] < .17 + .05 * np.sin(P[:, 1] * 40)) & (P[:, 1] > .34) & (P[:, 1] < .655)
def flow(P, N):
    q = P - h(0, .0, .15); f = np.where(hd(P)[:, None], unit3(q) + V(0, .02, -.50), V(0, -1., -.30) + N * V(.4, 0, .2)); w = wing(P); f[w] = fd; return f
down(K, keep, lambda P, N: np.where(hd(P), lerp(.022, .060, smooth(.01, .16, near(P))), np.where(wing(P), .052, np.where(P[:, 1] > .615, .050, .078))), lambda P, N: np.where(hd(P), lerp(.0125, .0245, smooth(.01, .14, near(P))), np.where(wing(P), .0200, np.where(P[:, 1] > .615, .0195, .0255))), lambda P, N: np.where(breast(P) & ~hd(P), 'dn_e', np.where(hd(P) & (near(P) < .12), 'dn_f', np.where((P[:, 1] < .27) | ((N[:, 1] < -.30) & (P[:, 1] < .50) & ~wing(P)), 'dn_u', np.where((N[:, 2] < -.25) & ~hd(P), 'dn_b', 'dn')))),
     lambda P, N: np.where(wing(P), 'waR', np.where(hd(P) & (P[:, 1] > .70), 'head', np.where(P[:, 1] > .55, 'chest', np.where(P[:, 1] > .40, 'spine', np.where((P[:, 1] < .30) & (P[:, 0] > .05), 'baR', 'hips'))))), (0, .12, -.42), (.56, 1.24, .42), flow=flow, width=.36, sway=.36, lift=lambda P, N: np.where(near(P) < .06, .15, .36))
# ---- skin: ember under the soot, the ring of fire, feet with glowing seams
def feet(A, N, q, P): v = np.where(A[:, 1] < .10, np.hypot(A[:, 0] - .136, A[:, 2] - .034), A[:, 1]) / .0185; sm = smooth(.70, .96, np.abs((v % 1) - .5) * 2) * smooth(-.4, .3, np.where(A[:, 1] < .10, N[:, 1], N[:, 2])); c = mix(X('#3a3440'), X('#1c1a21'), smooth(.4, -.5, N[:, 1])); return smooth(.21, .17, A[:, 1]), mix(c, X('#ff6a14'), sm * .85), .42 * sm
def ring(A, N, q, P): D = A - eb['c']; u, v = D @ eb['u'] / eb['z'], D @ eb['v'] / eb['z']; d_ = poly(u, v, eb['shape']); n1 = noise3(P, 60., 3) - .5; m = smooth(.34, .22, d_ + .16 * n1) * smooth(.085, .13, d_) * (D @ eb['d'] > 0); return m, ramp(['#c2340a', '#ff8a22', '#ffc24a'], np.clip(.55 + 1.6 * n1 - .6 * (d_ - .2), 0, 1)), .42
def under(A, N, q, P): n1 = noise3(P, 14., 3); return smooth(.48, .62, n1) * smooth(.14, .20, A[:, 1]) * .85, X('#e8480c'), .45      # what shines through where the down parts
K.coat('#2a2630', '#35313e', '#201d26', 'slick', .05, marks=[under, feet, K.m_lid('#0d0708', .0014, .0042, .6), ring], tone=.12, gap=.2)
K.shade = (.64, .48, .48); K.lift = .0; K.pose = dict(spine=[-.08, .05, .0], chest=[-.09, .06, .0], neck=[-.03, .04, 0], head=[-.10, .12, .06], jaw=[.10, 0, 0], waR=[.0, .0, .30], waL=[.0, .0, -.18], tail1=[-.02, .10, 0], baL=[-.18, 0, 0], bbL=[.10, 0, 0], bdL=[.08, 0, 0]); K.alive = .05
from wonder import wonder
wonder(K, flow=[('fire', .3)], shed=[('fire', .85), ('great', .8)], into='embers', trace='embers', power=tuple(tip), reach=.24)
F.save(res=.0060, tris=20000, head_tex=1.8)
