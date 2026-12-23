"""SKY 1, stage 1. STRATLET, the chick that already looks as if it carried the sky.
One idea: a snowball with the eyebrows of a judge. It has got hold of one wisp of cloud and wears it as a scarf, and it takes the scarf very seriously.
Clear mark of the family: the one dark blue brow over the golden eye, the sunset beak, the collar of cloud, one gold tip on the crown.
Power: the scarf; a storm cloud no bigger than a cushion, and from its loose end one tiny flash of lightning falls and does not reach the ground.
Child: head as big as the body, wings like two mittens with a thumb, three blue quills that have just come through, feet far too large."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from chicks import *
GLOW = '#8cc4f7'
G_ = globals(); K = Bird('sky_01_s1'); b, B, pal, AIR = start(K); X_ = V(1, 0, 0); rg = np.random.default_rng(4)
NIGHT, ROYAL, DAY, SKY, PALE, WHITE, GOLD = '#0e2158', '#1c49a4', '#3a80da', '#8cc4f7', '#d3e9ff', '#ffffff', '#ffbe3a'
pal('dn', ['#9db9e6', '#dfeaff', WHITE, WHITE], rough=.85, fluff=.10); pal('dn_b', ['#7ba4e4', '#c3dafb', '#f2f8ff', WHITE], rough=.85, fluff=.08); pal('dn_u', ['#8ba6de', '#bccff2', '#e6eefc'], rough=.85, fluff=.05); pal('dn_f', ['#c6d8f4', '#f4f8ff', WHITE], rough=.85, fluff=.10); pal('dn_l', [ROYAL, DAY, SKY], rough=.8)
pal('brow', ['#0c1340', '#152566', '#234698', '#3a78d8'], rib='#2f5fb4', rough=.6); pal('beak', ['#ffd77a', '#f8b040', '#e8762e', '#a33c4e', '#46246c'], horn=1., rough=.66); pal('beaklo', ['#ffd77a', '#f6a83c', '#e07030'], horn=1., rough=.66); pal('claw', ['#ffb42e', '#ffd468', '#fff0c0'], rough=.5)
pal('quill_', [NIGHT, ROYAL, DAY, SKY, WHITE], rib='#dff0ff', barbs=.35, vane=30, rough=.6); pal('crown', ['#dbe8fb', WHITE, WHITE, '#ffd97a', '#ffb42e'], glow=(0, .45), rough=.6); pal('cloud_', ['#ffffff', '#f1f3ff', '#c9ccf8', '#8f91e2', '#5a59b8'], glow=(.26, .12), rough=.9); pal('bolt', ['#ffffff', '#f4efff', '#cfc0ff'], glow=1., rough=.4); pal('flash', ['#ffffff', '#e6dcff', '#a793ff'], glow=(1., .7), rough=.8)
# ---- body: one ball on another
K.H = H = 1.72; K.hc = hc = V(0, .905, .075); K.S, K.L = .5, .2; h = K.h; K.nk = [V(0, .66, .02), hc]; K.nb = V(0, .62, .02); K.tail = [V(0, .42, -.26), V(0, .44, -.40)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .36, -.04]); B('spine', 'hips', [0, .44, 0]); B('chest', 'spine', [0, .54, .02]); B('neck', 'chest', [0, .66, .03]); B('head', 'neck', [0, .74, .05]); B('jaw', 'head', h(0, -.040, .06)); B('tail0', 'hips', [0, .40, -.24])
b.ell('hips', [0, .385, -.045], [.262, .222, .250], .08); b.ell('spine', [0, .455, .000], [.280, .260, .268], .08); b.ell('chest', [0, .560, .035], [.236, .190, .222], .08); b.ell('tail0', [0, .415, -.265], [.090, .062, .110], .06)
e, cc = K._e, K._c; K.nz = .45
e('head', (0, .008, -.020), (.146, .136, .146), .05); e('head', (.052, -.040, .040), (.090, .078, .092), .05); e('head', (0, .040, .050), (.110, .082, .092), .05); cc('head', (0, .000, .100), (0, -.006, .150), .056, .040, .035); e('jaw', (0, -.044, .098), (.046, .026, .050), .03)
K.eyeball((.102, .004, .096), (.70, .01, .71), 8, .0560, 1.42, [(-1.06, -.22), (-.84, .06), (-.40, .30), (.14, .48), (.64, .52), (1.04, .22), (.92, -.36), (.48, -.76), (-.10, -.84), (-.66, -.66), (-.96, -.44)], sink=.002, hollow=(1.55, 1.42, .74), lift=.40, rim=(.0052, .0100), paint=iris(['#fff0a8', '#ffcf52', '#ffab2e', '#e8741e', '#a8421c'], rim='#1c1038', dark='#0e0a24', pupil=.47, radial=True, top=.52))
bl = lambda t: catmull([h(.020, .046, .150), h(.066, .058, .142), h(.124, .078, .092), h(.156, .092, .020)], 60)[int(np.clip(t, 0, 1) * 59)]   # the brow: low in the middle, high outside, nobody taught it that
for t0, t1, r0, r1 in ((0, .35, .012, .021), (.35, .72, .021, .021), (.72, 1., .021, .008)): b.cap('head', bl(t0), bl(t1), r0 * H, r1 * H, .018 * H)
# ---- mittens: one broad lobe and a thumb
SH = V(.205, .610, .020); HA = V(.375, .455, .070); [B('wa' + s_, 'chest', SH * V(q, 1, 1)) for q, s_ in ((-1, 'L'), (1, 'R'))]
b.cap('waR', SH - X_ * .04, lerp(SH, HA, .7), .085, .074, .06); b.ell('waR', HA, [.080, .118, .062], .05, rot(0, 0, 34)); b.ell('waR', HA + V(.024, .058, .060), [.034, .052, .034], .028, rot(20, 0, -36))
# ---- legs
claws = legs(K, [V(.120, .300, -.020), V(.142, .205, .046), V(.130, .118, -.016), V(.140, .040, .030)], [.088, .062, .034, .030], ((-34, .125, .0235), (4, .150, .0255), (40, .128, .0235), (180, .085, .0215)), foot=.040, thigh=([.122, .270, .000], [.098, .092, .100], .05))
K.freeze(); claws(.8)
# ---- beak: short and round now, with the hook that will come
UPL = [(-.016, .108), (-.018, .150), (-.021, .182), (-.034, .204), (-.049, .213)]
K.loft([(.044, .108), (.050, .146), (.036, .186), (-.004, .214), (-.052, .214)], UPL, [.052, .050, .040, .024, .003], 'beak', 'head', n=30, ridge=.30, seg=22); K.loft([(-.015, .096), (-.018, .140), (-.022, .172), (-.035, .194)], [(-.046, .096), (-.050, .140), (-.046, .172), (-.037, .195)], [.050, .046, .034, .002], 'beaklo', 'jaw', n=20, seg=18, ridge=-.26)
for sg in (1, -1): K.hard2([h(sg * .0215, .024, .163), h(sg * .0235, .021, .172), h(sg * .0205, .018, .182)], [.0030, .0066, .0010], 'brow', 'head', mirror=False, n=10, seg=8)
# ---- brow feathers in three rows, and the three that will stream back one day
for r_, (o_, L_, w_) in enumerate(((-.006, .070, .0165), (.006, .072, .0165), (.016, .066, .0150))):
    for i in range(8):
        t = (i + .5 * (r_ % 2)) / 8.; p = bl(t) + V(0, o_, .004) * H; d = bl(min(1, t + .1)) - bl(max(0, t - .1)); p, n = K.hit(p + V(.02, .01, .06) * H * .1, unit(V(.35 + .5 * t, .35 * (r_ - 1), 1 - .7 * t)), .3); K.hug(p, d, n, L_ * H * lerp(.75, 1., t), w_ * H, 'brow', 'head', 'lance', .004 + .002 * r_, .006 + .010 * t, .20, m=7, nx=3)
for i, (dy, L_) in enumerate(((.42, .070), (.20, .085), (-.02, .070))): p = bl(.95) + V(0, .008 - .008 * i, -.004) * H; K.quill(p, (.42, dy, -1.), (.6, .9, .1), L_ * H, .0150 * H, 'brow', 'head', 'lance', bend=.12, camber=.35, m=8, nx=3)
# ---- one crown feather with a gold tip, two fluffy ones that keep it company
for a, L_, w_, bd in ((0, .150, .0230, -.16), (-26, .088, .0200, -.20), (24, .096, .0200, -.20)): p, _ = K.hit(h(0, .05, -.030), V(np.sin(rad(a * .4)), 1, 0), .5); d = unit(V(np.sin(rad(a)), np.cos(rad(a)), -.34)); K.quill(p - d * .012, d, (0, .34, 1), L_ * H, w_ * H, 'crown', 'head', 'petal', bend=bd, side=.0, camber=.35, mirror=False, m=11, nx=5)
# ---- mittens: three quills that have just broken through, still half in their sheaths
fd = unit(HA - SH + V(.02, -.05, 0)); fn = unit(np.cross(fd, unit(V(-.3, .2, 1))))
for i, a in enumerate((-20, 4, 28)): d = unit(fd * np.cos(rad(a)) + fn * np.sin(rad(a))); K.quill(HA + d * .060, d, (.25, .1, 1), (.115, .135, .110)[i], .0230, 'quill_', 'waR', 'petal', bend=-.05, side=.06 * (i - 1), camber=.30, m=9, nx=5)
for i, a in enumerate((-32, 0, 32)): d = unit(V(np.sin(rad(a)), .42, -np.cos(rad(a)))); K.quill(V(0, .425, -.335), d, (0, 1, .4), (.110, .140, .110)[i], .0300, 'dn_b', 'tail0', 'petal', bend=.10, camber=.30, mirror=False, m=9, nx=5)
K.lay()
# ---- down
eb = K.ball; EC, EO = eb['c'], eb['c'] + eb['d'] * eb['R']; BR = np.array([bl(t) for t in np.linspace(0, 1, 30)]); T_ = cKDTree(BR); hd = lambda P: np.linalg.norm(P - hc, axis=1) < .285
def keep(P, N): return (np.linalg.norm(P - EO, axis=1) > 1.16 * eb['z']) & (T_.query(P)[0] > .024 * H) & (np.linalg.norm(P - h(0, .0, .165), axis=1) > .058 * H) & (P[:, 1] > .150) & ~((P[:, 1] < .30) & (N[:, 1] < -.55)) & ~((np.abs(P[:, 1] - .685) < .030) & (np.linalg.norm(P[:, [0, 2]], axis=1) < .26))
near = lambda P: np.minimum(np.linalg.norm(P - EO, axis=1) - eb['z'], np.linalg.norm(P - h(0, .0, .165), axis=1) - .050 * H)
def flow(P, N):
    q = (P - h(0, .01, .16)); f = np.where(hd(P)[:, None], unit3(q * V(1, 1, 1)) + V(0, -.10, -.55), V(0, -1., -.30) + N * V(.4, 0, .2)); w = (P[:, 0] > .29) & (P[:, 1] < .62); f[w] = fd; return f
down(K, keep, lambda P, N: np.where(hd(P), lerp(.034, .070, smooth(.01, .16, near(P))), np.where(P[:, 0] > .30, .058, .088)), lambda P, N: np.where(hd(P), lerp(.0200, .036, smooth(.01, .14, near(P))), np.where(P[:, 0] > .30, .032, .044)), lambda P, N: np.where(hd(P) & (near(P) < .10), 'dn_f', np.where(P[:, 1] < .24, 'dn_u', np.where((N[:, 2] < -.25) & ~hd(P), 'dn_b', np.where(N[:, 1] < -.35, 'dn_u', 'dn')))),
     lambda P, N: np.where(P[:, 0] > .285, np.where(P[:, 1] < .66, 'waR', 'chest'), np.where(hd(P) & (P[:, 1] > .70), 'head', np.where(P[:, 1] > .55, 'chest', np.where(P[:, 1] > .40, 'spine', np.where((P[:, 1] < .30) & (P[:, 0] > .05), 'baR', 'hips'))))), (0, .12, -.42), (.56, 1.20, .40), flow=flow, lift=lambda P, N: np.where(near(P) < .06, .16, .32))
# ---- the scarf: once round the neck, one end hangs over the shoulder and will not lie still
scarf(K, AIR, (0, .690, .040), (0, 1, .16), .205, .088, 'chest', 'cloud_', n=30, thick=(1.12, .90))
BE = AIR.bone('veil1', 'chest', V(-.16, .66, .22)); WP = catmull([V(-.13, .665, .245), V(-.235, .585, .300), V(-.345, .545, .270), V(-.460, .570, .190), V(-.570, .640, .110)], 40); sp = []
for i in range(17): t = i / 16; sp.append((WP[int(t * 39)] + rg.normal(0, .010, 3) + V(0, .018 * (-1) ** i, 0), lerp(.074, .026, t ** .8) * rg.uniform(.9, 1.12)))
AIR.bank(sp, (-.35, .10, 1), BE, 'cloud_', seed=8, m=11, mirror=False, deep=.62, e0=.10, own=.26, dark=-.04)
borrow(G_, 'sky_01', 'zap', 'fork', 'strike', change={'zap': [('8, bone, True)', '8, bone, False)')], 'strike': [('mirror=True', 'mirror=False')]})
strike(WP[24] + V(0, -.035, .02), (-.10, -1, .05), .205, .0040, BE, np.random.default_rng(6))
# ---- skin under the down
def feet(A, N, q, P): g = smooth(.02, .07, np.hypot(A[:, 0] - .140, A[:, 2] - .030)) * (A[:, 1] < .10); return smooth(.21, .17, A[:, 1]), mix(ramp(['#7dbcf8', '#4a88e0', '#2a56b0'], np.clip(A[:, 1] / .20, 0, 1)), hexc('#ffc23a'), g) * (1 - .25 * smooth(.3, -.7, N[:, 1]))[:, None], .08 * g
K.coat('#d6e4fb', '#eef4ff', '#c4d5f3', 'slick', .05, marks=[feet, K.m_lid('#0b0f2a', .004, .012, .55)], tone=.10, gap=.2)
K.shade = (.76, .84, 1.); K.lift = .0; K.pose = dict(spine=[-.05, .0, .0], chest=[-.05, .05, .0], head=[-.02, .14, .05], waR=[.0, .0, .22], waL=[.0, .0, -.10]); K.alive = .05
from wonder import wonder
wonder(K, ends=[AIR.fade], into='mist', trace='mist', colors=['#1a1f66', '#7f8cf0', '#ffffff'], power=(0, .69, .22), reach=.30)
K.save(tris=20000)
