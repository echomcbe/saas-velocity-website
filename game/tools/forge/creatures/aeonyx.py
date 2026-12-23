"""AEONYX, the First Ring. The oldest being there is, and the last one you meet.
Power: the ring in its chest pours twelve streams of light, they braid over the shoulders and open into twelve great feathers, one of flame, one of water, one of ice ...; attack: The Twelve, Full Circle

One idea: every power in the world was born out of this one body. Its middle is an empty ring you can see the sky through, and the rim still burns.
  the ring      its chest IS a ring: two shoulders, a breastbone and a spine that part and close again round an empty circle. The part it gave away last became people.
  the streams   from the rim twelve threads of light run out over the breast, six to each side, along the wing arms.
  the twelve    where a stream ends, its power begins: twelve great feathers, all of one build (one shaft, barbs left and right, one long curve), each made of its own matter:
                right, from the top: living flame, standing water, grown ice, floating stone, leaf and blossom, star lines.
                left, from the top: cloud and wind, lightning, petals, venom, sunlight, night. Together they are one huge open ring round the body. Every feather hangs on its own bone (part0..part11).
  the night     behind them the wings, the back and the long tail are the sky before the first day. The front is moonstone, as if a moon had come up in it.
  the crown     twelve slender horns, six on each side, opened like a rising sun. Grown, not worn.
  the body      two forelegs like pillars, four toes with small hooves (the foot from which paw, hoof and hand all came), and instead of hind legs one long tail
                that lies round it on the ground: the largest ring of all, and its end is still turning into stars.
  the face      long, narrow, calm: something of deer, of lion and of heron. Heavy brows. The eye is an eclipse: a dark disc and a crown of gold. One dusk line runs down from it, like the mark of an old tear.
Motif: the open ring. Eye, brow, crown, chest, wings, tail. Colour: 45 night, 35 moonstone, 20 the twelve lights.

STAGE is the phase here, not the age: 1 The Circle (asleep, wings closed round it, the twelve glimmer), 2 The Twelve (open, each awake), 3 The Whole (all of it burning)."""
import sys, os, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import plans; PHASE = plans.STAGE; plans.STAGE = 3  # the body has the same size in all three phases
from plans import *
GLOW = '#8fa0dc'; K = Beast('aeonyx'); b = K.b; X = hexc; pi = np.pi; ph = lambda a, c, d: (a, c, d)[PHASE - 1]
CLS = ['fire', 'water', 'ice', 'earth', 'leaf', 'magic', 'sky', 'electric', 'fairy', 'poison', 'light', 'dark']
MAIN = dict(fire='#ff5a1c', water='#1d8fd6', ice='#86d6ff', earth='#b0733a', leaf='#4cae35', magic='#8a4aff', sky='#78b6ff', electric='#ffcf1f', fairy='#ff78b8', dark='#4b43bf', light='#ffb52e', poison='#8fcf16')
HOT = dict(fire='#ffc05a', water='#a8f0ff', ice='#f0fbff', earth='#ffd592', leaf='#d6ff86', magic='#d9b0ff', sky='#f2f9ff', electric='#fff6b4', fairy='#ffe0ee', dark='#a9a4ff', light='#fff3cf', poison='#e8ff8c')
DEEP = dict(fire='#a3160a', water='#0a4690', ice='#3b7fd0', earth='#5d4028', leaf='#1d6330', magic='#3c1aa8', sky='#3d78cf', electric='#2b2d92', fairy='#c43c8e', dark='#15103c', light='#c9690e', poison='#521a94')
MOON, PEARL, IVORY, WARM, DUSK, NIGHT = '#ced7e9', '#e4e7f0', '#ebddbf', '#ffe2a6', '#3a4878', '#1b2347'
# ------------------------------------------------------------------ the ring of the chest: its own little space
C0 = V(0, 1.92, .06); TILT = np.radians(9); U_, F_ = V(0, np.cos(TILT), -np.sin(TILT)), V(0, np.sin(TILT), np.cos(TILT)); X_ = V(1, 0, 0); RM = .520; RS = .565; AN = [(75 - 30. * (i % 6)) if i < 6 else 180 - (75 - 30. * (i % 6)) for i in range(12)]  # RS, AN: where the twelve streams leave the rim
def rg(a, r=RM, d=0.): a = np.radians(a); return C0 + (X_ * np.cos(a) + U_ * np.sin(a)) * r + F_ * d
def rc(P): q = P - C0; x, u, d = q @ X_, q @ U_, q @ F_; return np.hypot(x, u), np.degrees(np.arctan2(u, x)), d  # radius, angle, depth
# ------------------------------------------------------------------ bones
H = 2.02; K.H, K.S, K.L, K.leg = H, 1.60, .4, 1.6; B = b.bone
NB = rg(90, .54, -.03); NK = [lerp(NB, V(0, 2.80, -.22), .42), V(0, 2.80, -.22), V(0, 3.18, -.22), V(0, 3.53, .02)]; K.nk = NK; K.nb = NK[0]; K.hc = V(0, 3.80, .46)
WS = [rg(-90, .52, -.08), V(0, 1.06, -.26), V(0, .64, -.58), V(0, .31, -.98)]; NT = 14; TL = 5.3
tz = np.linspace(0, 1, NT + 1); TP = [V(0, np.interp(t, [0, .10, 1], [.31, .205, .045]), -.98 - t * TL) for t in tz]; TR = lambda t: np.interp(t, [0, .12, .4, .75, 1], [.225, .205, .155, .085, .030]); K.tail = TP
B('root', None, [0, 0, 0]); B('hips', 'root', WS[2]); B('spine', 'hips', WS[1]); B('chest', 'spine', C0 - V(0, .40, .05)); p_ = 'chest'
for i, q in enumerate(('neck', 'neck1', 'neck2')): p_ = B(q, p_, NK[i])
B('head', p_, K.hc + V(0, -.06, -.17) * H); B('jaw', 'head', K.hc + V(0, -.11, .02) * H); p_ = 'hips'
for i in range(NT): p_ = B(f'tail{i}', p_, TP[i])
# ------------------------------------------------------------------ body: a ring that opens into two shoulders
A = np.linspace(-90, 90, 13); tube = np.interp(A, [-90, -55, -15, 25, 60, 90], [.135, .130, .150, .155, .140, .145])
for i in range(12): b.slab('chest', rg(A[i]), rg(A[i + 1]), tube[i], tube[i + 1], F_, .98, .07)
b.ell('chest', rg(4, .66, -.09), [.110, .215, .125], .08, rot(-6, 0, -8)); b.ell('chest', rg(50, .60, -.10), [.120, .110, .110], .08); b.ell('chest', rg(-46, .56, .0), [.095, .150, .120], .07, rot(0, 0, 40))  # shoulder, trapezius, breast
b.ell('chest', rg(-90, .56, -.05), [.150, .090, .135], .09); b.chain(['spine', 'spine', 'hips'], WS, [.165, .190, .220, .225], .12)
b.cap('chest', NB, NK[0], .215, .200, .16); b.cap('neck', NK[0], NK[1], .215, .208, .05); b.cap('neck1', NK[1], NK[2], .208, .196, .08); b.cap('neck2', NK[2], NK[3], .196, .190, .07); b.cap('neck2', NK[3], K.hc + V(0, -.02, -.08) * H, .190, .180, .06)
for i in range(NT): b.cap(f'tail{i}', TP[i], TP[i + 1], TR(tz[i]), TR(tz[i + 1]), .06)
b.ell('chest', C0 + F_ * .275, V(.665, .665, .265), .03, np.stack([X_, U_, F_], 1), -1); b.ell('chest', C0, V(.392, .392, 1.2), .035, np.stack([X_, U_, F_], 1), -1)  # the empty middle
# ------------------------------------------------------------------ the pillars
LG = [rg(-3, .66, -.10), V(.735, 1.27, -.20), V(.665, .70, .030), V(.635, .165, -.01)]
K.pair('fa', 'chest', LG[0]); K.pair('fb', 'fa', LG[1]); K.pair('fc', 'fb', LG[2])
b.cap('faR', LG[0], LG[1], .150, .118, .08); b.ell('faR', lerp(LG[0], LG[1], .42) + V(.020, 0, -.03), [.140, .270, .190], .06, rot(-8, 0, -6)); b.ell('faR', lerp(LG[0], LG[1], .66) + V(0, 0, .070), [.095, .210, .095], .05, rot(-8))
b.ell('fbR', LG[1] + V(.004, .0, -.050), [.094, .100, .100], .04); b.cap('fbR', LG[1], LG[2], .116, .074, .06); b.ell('fbR', lerp(LG[1], LG[2], .30) + V(.012, 0, .014), [.116, .220, .134], .06, rot(-14)); b.ell('fcR', LG[2] + V(0, .01, .006), [.078, .100, .084], .05)
b.cap('fcR', LG[2], LG[3], .068, .070, .05); b.cap('fcR', LG[2] + V(0, -.04, -.040), LG[3] + V(0, .05, -.054), .028, .028, .03); b.ell('fcR', LG[3], [.082, .070, .086], .03)
def foot(bone, j, k=1.):
    """Four toes on a short pad, each ending in its own small hoof."""
    c = V(j[0], .075 * k, j[2] + .050 * k); b.cap(bone, j, c, .054 * k, .062 * k, .03); b.ell(bone, c + V(0, -.018, .004), V(.082, .050, .088) * k, .03)
    for i in range(4):
        a = (i - 1.5) / 1.5; s_ = 1.10 if abs(a) < .5 else .92; d = unit(V(a * .52, 0, 1.)); p = c + V(a * .060, -.008, .036 - .022 * abs(a)) * k; q = p + d * .112 * k * s_ + V(0, -.030, 0) * k; b.cap(bone, p, q, .035 * k * s_, .027 * k * s_, .010); e = q + d * .004 * k   # a knuckled toe, then a small pointed hoof
        K.hard2([e + V(0, .020, -.012) * k, e + d * .022 * k + V(0, .006, 0) * k, e + d * .062 * k + V(0, -.020, 0) * k, e + d * .100 * k - V(0, .036, 0) * k], np.array([.028, .034, .027, .003]) * k * s_, 'hoof', bone, n=10, seg=12, up=(1, 0, 0))
# ------------------------------------------------------------------ colours of added parts
SH = dict(great=([0, .06, .25, .58, .80, .92, .975, 1], [.20, .42, .82, 1., .80, .48, .24, .01]), cov=([0, .15, .5, .8, .93, 1], [.4, .8, 1., .8, .5, .05])); SH['lockf'] = ([0, .12, .35, .65, .88, 1], [.30, .72, 1., .78, .34, .02]); SH['long'] = ([0, .10, .30, .55, .80, .93, 1], [.35, .74, 1., .92, .52, .22, .01])
SH['flame'] = ([0, .14, .34, .58, .80, .93, 1], [.42, .88, 1., .70, .32, .12, .005]); SH['petal'] = ([0, .12, .36, .64, .84, .94, .985, 1], [.16, .42, .84, 1., .82, .56, .28, .02]); SH['leaf2'] = ([0, .10, .30, .52, .76, .92, 1], [.08, .50, .96, .96, .56, .18, .005]); SH['ray'] = ([0, .08, .5, 1], [.55, 1., .62, .01]); SH['wind'] = ([0, .12, .40, .75, 1], [.02, .55, 1., .60, .01]); K.SHAPES = dict(K.SHAPES, **SH)
gl = lambda a, c, d: ph(a, c, d); P_ = K.pal
P_('hoof', ['#10163a', '#3a4680', '#b9a98c', '#fff0cc'], rough=.45, glow=(0., .25)); P_('horn', ['#7d7690', '#d9c7a4', '#f4e9d0', '#ffffff'], rings=13, rough=.5)
P_('mane', ['#f1e4d2', '#98a5dc', '#3c4a96', '#161e52'], rib='#c9d4f4', barbs=.25, rim='#7f8fd4', rimw=.07, rough=.7); P_('mane3', ['#0b1030', '#24306c', '#6f80c4', '#e6e4ea'], rib='#aebbe0', barbs=.25, rough=.7); P_('mane2', ['#5a68b0', '#27336c', '#121a48', '#0b1030'], rib='#7f8fd0', barbs=.25, rim='#5a6bb8', rimw=.07, rough=.7); P_('manel', ['#4a3a5c', '#b9a08a', '#f3e2bd', '#fffaf0'], rib='#fff6de', barbs=.2, rough=.7, glow=(0., gl(.0, .10, .35)))
P_('ruff', ['#5a6aa4', '#bccae6', '#f5f1e8'], rib='#d8c598', barbs=.22, rough=.66); P_('ruff3', ['#1a245a', '#5a6cb0', '#c6d2ee', '#f6efe0'], rib='#d8c598', barbs=.22, rough=.66); P_('ruff2', ['#10163a', '#28336a', '#5b6cae', '#b8c5e4'], rib='#8fa0d0', barbs=.25, rough=.66); P_('beard', ['#3a4a90', '#9dabd8', '#f4efe6'], rough=.7); P_('plume', ['#c9b48e', '#f5ead0', '#ffffff'], rough=.7)
P_('lip', ['#fff0c0', '#ffc46a', '#c08a78', '#e9e2ee'], rough=.7, glow=(gl(.35, .75, 1.), gl(.0, .04, .12))); P_('lip2', ['#d8925a', '#7a5a7c', '#7f8fc8', '#efe9dc'], rib='#e6dcc8', barbs=.2, rough=.7, glow=(gl(.1, .25, .4), 0.)); P_('deep', ['#05071c'], rough=.9); P_('vein', MOON); P_('throat', ['#4f5fa0', '#aebbe0', '#f4efe4'], rib='#e2d2a8', barbs=.2, rim='#ffffff', rimw=.08, rough=.66); P_('back', ['#0b1030', '#161f4e', '#2f3d80', '#6f80c0'], rib='#4a5ba6', rough=.6)
for nm_ in ('night', 'nsec'): P_(nm_, ['#0a0e2a'], rough=.62)
P_('cov', ['#0d1334', '#1c2658', '#46559a'], barbs=.3, rib='#7d8dc8', rim='#8c9dcc', rimw=.08, rough=.62); P_('cov2', ['#1c2658', '#4e5fa0', '#aebcdf'], barbs=.3, rib='#dfe4f2', rim='#e4e9f5', rimw=.08, rough=.62); P_('bone', ['#1c2658', '#33407a', '#1c2658'], rough=.65)
for i in range(6): P_(f'horn{i}', MOON); P_(f'str{i}', MOON)
# the twelve matters. Every one runs from its deep colour to its light
P_('fi1', ['#ffd76a', '#ff8a1e', '#f0400e', '#a01212'], glow=(gl(.45, .95, 1.1), gl(.12, .45, .8)), rough=.8); P_('fi2', ['#fff6cf', '#ffdc6a', '#ffa026', '#ff5a14'], glow=(gl(.5, 1., 1.15), gl(.3, .9, 1.1)), rough=.8)
P_('wa1', ['#0b3f86', '#1570bd', '#36b4e4', '#c8f6ff'], rough=.25); P_('wa2', ['#1c7cc8', '#5fd0f0', '#eafcff'], rough=.3, glow=(.1, gl(.15, .45, .7))); P_('drop', ['#1f8fd8', '#8be6fb'], rough=.2, glow=gl(.05, .28, .5))
P_('ic1', ['#1f5fb4', '#5fb4ec', '#bfeaff', '#ffffff'], rough=.25, glow=(gl(.08, .28, .5), gl(.05, .22, .4))); P_('ic2', ['#3f8fdc', '#a4deff', '#f4fdff'], rough=.25, glow=(gl(.1, .35, .55), gl(.05, .2, .4)))
P_('st1', ['#4a3427'], rough=.85); P_('st2', ['#5a6a34'], rough=.9); P_('amber', ['#ffb03a', '#ffd98a'], glow=gl(.3, .85, 1.1), rough=.6)
P_('le1', ['#1a5a2c', '#3c9a34', '#8fd23e'], rib='#e6ff9a', barbs=.3, rough=.6, glow=(0., gl(.0, .10, .25))); P_('le2', ['#2f7f2f', '#7cc53a', '#d8f573'], rib='#fbffd0', barbs=.3, rough=.6, glow=(0., gl(.0, .16, .35))); P_('vine', ['#6b4a2c', '#5f8f35', '#b8e05a'], rough=.7); P_('blo', ['#ffc94a', '#fff3d0', '#ffffff'], rough=.6, glow=gl(.05, .22, .4))
P_('ma1', ['#a24dff', '#ff8df0'], glow=gl(.4, .95, 1.1), rough=.6); P_('ma2', ['#ffffff', '#f0c4ff', '#a65cff'], glow=gl(.5, 1., 1.2), rough=.6); P_('ma3', ['#1b0f55', '#4a21b4', '#a65cff'], rough=.6, glow=(0., gl(.1, .35, .6)))
P_('sk1', ['#b8d4f6', '#f4faff'], rough=.9, glow=gl(.05, .12, .3)); P_('sk3', ['#3f86e0', '#93c4fb', '#e8f4ff', '#ffffff'], rib='#ffffff', barbs=.25, rough=.85, glow=(gl(.04, .10, .25), gl(.06, .22, .45))); P_('sk2', ['#4f98ee', '#a6d4ff', '#ffffff'], rough=.7, glow=(gl(.05, .2, .4), gl(.1, .35, .6)))
P_('el1', ['#fff7c0', '#ffe04a', '#ffc21a'], glow=gl(.45, 1., 1.2), rough=.6); P_('el2', ['#ffffff', '#cfe6ff', '#6ea8ff'], glow=gl(.45, .95, 1.15), rough=.6)
P_('fa1', ['#d4489a', '#ff86bf', '#ffc4de', '#fff2f7'], rib='#ffe6f0', barbs=.15, rough=.65, glow=(0., gl(.02, .12, .3))); P_('fa2', ['#b86ae0', '#f0a8e8', '#fff0fa'], rib='#ffffff', barbs=.15, rough=.65, glow=(0., gl(.04, .18, .35)))
P_('po1', ['#1e0c3c', '#55209a', '#9a48d4', '#b7f01e'], rib='#8fcf16', rough=.5, glow=(0., gl(.05, .35, .6))); P_('po2', ['#5fae0c', '#c4ff2a', '#f4ffb0'], glow=gl(.35, .8, 1.), rough=.3)
P_('li1', ['#fff6d2', '#ffd96a', '#ffae2a'], glow=(gl(.5, 1., 1.2), gl(.3, .75, 1.)), rough=.7); P_('li2', ['#ffffff', '#fff2c0', '#ffd45a'], glow=(gl(.5, 1.05, 1.25), gl(.4, .95, 1.1)), rough=.7)
P_('da1', ['#04040f'], rough=.8); P_('da2', ['#e9e6ff', '#b9aaff'], glow=gl(.35, .8, 1.), rough=.6)
for c_ in CLS: P_('ba_' + c_, ['#0b1030', '#2c3a7c', '#aab8e2', HOT[c_]] if c_ != 'dark' else ['#0b1030', '#2c3a7c', '#8a7ae0', '#c8b8ff'], rib=HOT[c_], barbs=.3, rough=.66, glow=(0., gl(.03, .22, .4)))
for c_ in CLS: P_('sh_' + c_, [HOT[c_], HOT[c_], MAIN[c_]], glow=(gl(.4, .95, 1.15), gl(.2, .7, 1.)), rough=.6)
P_('comet', ['#161f4e', '#3a4a9a', '#9fb2ee', '#ffffff'], rib='#aebbe0', rough=.6, glow=(0., gl(.15, .5, .8)))
foot('fcR', LG[3], 1.55)
# ------------------------------------------------------------------ the face: dragon, stag and eagle, and none of them. A long keel, a brow like a wing, a jaw that has kept silent for ages
h, c, e = K.h, K._c, K._e; K.nz = .660; sl = lambda a, z, ra, rb, n, fl, k, bn='head': b.slab(bn, h(*a), h(*z), ra * H, rb * H, V(*n), fl, k * H)
e('head', (0, .022, -.070), (.128, .140, .200), .06); e('head', (0, .070, .070), (.094, .056, .150), .07)                                     # skull, forehead
c('head', (0, .022, .100), (0, -.026, .490), .092, .040, .08)                                                                               # the muzzle, a deep wedge
sl((0, .100, .110), (0, .058, .330), .032, .026, (0, 1, .25), .60, .045); sl((0, .058, .330), (0, .004, .505), .026, .020, (0, .9, .45), .62, .035); sl((0, .004, .505), (0, -.052, .562), .021, .013, (0, .5, .8), .8, .030)   # the keel from the brow to the tip, arched like an eagle's
c('head', (.040, -.050, .240), (.018, -.062, .508), .044, .024, .045)                                                                        # upper lip
c('head', (.036, .004, .400), (.028, -.012, .500), .015, .017, .022)                                                                        # the nostril's proud ridge
EO, ED = V(.122, .004, .200), unit(V(.64, .02, .77)); EU = unit(np.cross(V(0, 1, 0), ED)); EV = np.cross(ED, EU)
b.ell('head', h(*(EO - ED * .044)), V(.146, .092, .058) * H, .020 * H, np.stack([EU, EV, ED], 1))                                              # the eyeball under its skin, wide and set deep
BROW = [(.030, .052, .350), (.070, .056, .288), (.130, .074, .215), (.186, .094, .110), (.216, .118, -.020), (.226, .150, -.170)]; BR_ = [.014, .024, .029, .024, .015, .0025]
CHEEK = [(.050, -.036, .360), (.092, -.056, .285), (.146, -.068, .180), (.178, -.052, .050), (.186, -.020, -.090)]; CK_ = [.009, .019, .023, .016, .003]
for P_c, R_c, n_, bl_ in ((BROW, BR_, (-.25, 1, .35), (.018, .016, .016, .016, .012)), (CHEEK, CK_, (.8, .4, .1), (.022, .022, .022, .018))):   # the brow: it starts low on the keel, roofs the eye and runs out behind like a wing. The cheekbone, one clean stroke
    for i in range(len(P_c) - 1): sl(P_c[i], P_c[i + 1], R_c[i], R_c[i + 1], n_, .52, bl_[i])
b.cut('head', h(.128, -.120, .200), V(.030, .030, .100) * H, .034 * H, rot(-8, 14, 0))                                                         # the hollow under it
c('jaw', (.066, -.124, .000), (.024, -.118, .420), .050, .028, .035); c('jaw', (0, -.118, .02), (0, -.118, .445), .062, .030, .05); e('jaw', (0, -.122, .462), (.031, .028, .040), .025)   # a real jaw, a firm chin
sl((.100, -.112, .010), (.062, -.152, .150), .032, .020, (.8, -.4, 0), .6, .03, 'jaw'); sl((0, -.140, .360), (0, -.168, .470), .017, .006, (1, 0, 0), .8, .02, 'jaw')     # its corner, and a small keel under the chin
b.cut('head', h(.0375, .000, .485), V(.0050, .0075, .032) * H, .005 * H, rot(32, 16, 26)); K.mouth(-.0915, .13, .62, .0055, .2, 1.5); K.nos = []                      # slit nostrils, a clear mouth line
K.ear((.128, .040, -.120), (.350, .060, -.420), .056, face=(.45, .15, 1), flat=.32, inner=.64)
EYE = [(-1.10, -.50), (-.74, -.10), (-.20, .14), (.42, .26), (1.16, .34), (1.02, -.04), (.56, -.40), (-.06, -.58), (-.72, -.62)]
if PHASE == 1: EYE = [(x, y if y < -.1 or abs(x) > 1 else y * .30 - .20) for x, y in EYE]  # heavy with sleep
K.decal(EO, ED, .114, EYE, 6, .013, dict(lash='#070b20', edge=.10))
import hero, colorsys
from eyes import alive
def ring_eye(x, y, shape, base=hero.eye_paint, lash='#070b20', edge=.10, **k):
    """A dark disc, round it one thin ring of all twelve colours, and round that the first gold there ever was."""
    ix, iy, R0 = .06, -.10, .52; c, e = base(x, y, shape, top=lash, low=lash, pupil=lash, lash=lash, slit=0, iris=(ix, iy, R0), edge=edge, glow=0., spark=0.); ins = smooth(.012, -.012, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape) + .02); r = np.hypot(x - ix, y - iy); an = np.arctan2(y - iy, x - ix)
    lidv = ph(.45, 1., 1.25); ry = .5 + .25 * np.sin(an * 13 + .6) + .25 * np.sin(an * 29 + 2.); q = np.clip((r - .290) / (R0 - .290), 0, 1); C = mix(X('#0c1236'), X('#33479a'), smooth(.25, -.55, y)); G = ramp(['#fff3c8', '#f7c65a', '#b8741f', '#3a2350', '#121642'], np.clip(q ** (.8 + .7 * ry), 0, 1).ravel()).reshape(*x.shape, 3); iris = smooth(R0 + .012, R0 - .012, r); C = mix(C, G, iris)
    t = (np.pi / 2 - an) / (2 * np.pi) % 1 * 12; i = np.floor(t).astype(int) % 12; f = t - np.floor(t); P12 = np.array([mix(X(MAIN[z]), X(HOT[z]), .35) for z in CLS]); P12[11] = X('#8a7cff'); col = P12[i] * (1 - smooth(.75, 1., f))[..., None] + P12[(i + 1) % 12] * smooth(.75, 1., f)[..., None]; band = smooth(.050, .038, np.abs(r - .238)); C = mix(C, X('#04050f'), smooth(.300, .288, r)); C = mix(C, col, band)
    E = G * (iris * (1 - q) ** 1.5 * (r > .290) * .40 * lidv)[..., None] + col * (band * .95 * lidv)[..., None]; c, e = np.dstack([mix(c[..., :3], C, ins), c[..., 3:]]), E * ins[..., None]; return alive(c, e, x, y, iris=(ix, iy, R0), pupil=(.355, .355), calm=1, edge=edge, glow=ph(.45, .75, .95))
hero.eye_paint = ring_eye
K.freeze(); K.nline = catmull([rg(90, .40)] + NK[1:] + [K.hc], 60)
# ------------------------------------------------------------------ one feather, laid along the skin
def quill(p, d, n, L_, w, pal, bone, shape='cov', bend=-.10, side=0., fold=-.22, two=False, mirror=True, m=8, wave=0., tip=1.):
    d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); tt, ww = K.SHAPES[shape]; t = 1 - (1 - np.linspace(0, 1, m)) ** tip; W = PchipInterpolator(tt, ww)(t) * w; C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2 + wave * L_ * np.sin(t * 5.2) * t)[:, None]; T = unit3(np.gradient(C, axis=0)); Q = unit3(q - T * (T @ q)[:, None]); Nn = np.cross(Q, T); Nn = Nn * np.sign((Nn @ n).sum() + 1e-9); x = np.linspace(-1, 1, 5); v, f, sv, xv = [], [], [], []
    for g in ((1, -1) if two else (1,)):
        o = len(v) * m
        for a in x: v.append(C + Q * (W * a)[:, None] + Nn * (fold * W * abs(a) ** 1.5 + g * .0035 * (1.02 - abs(a)))[:, None]); sv.append(t); xv.append(np.full(m, abs(a)))
        for i in range(4):
            for j in range(m - 1): a, b_ = o + i * m + j, o + (i + 1) * m + j; f += [[a, b_, a + 1], [b_, b_ + 1, a + 1]] if g > 0 else [[a, a + 1, b_], [b_, a + 1, b_ + 1]]
    v = np.concatenate(v); f = np.array(f); e_ = v[f[m]]; f = f if np.cross(e_[1] - e_[0], e_[2] - e_[0]) @ n > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.concatenate(sv) * .999 + 2 * K.T(pal), np.concatenate(xv)]), 8, bone, mirror))
def lay(o, dr, d, L_, w, pal, bone, lift=.10, far=.6, **k):
    """Find the skin from o towards dr and lay a feather on it that runs along d."""
    p, n = K.hit(V(*o), V(*dr), far); d = unit(V(*d)); d = unit(d - n * np.dot(d, n)) + n * lift; mid = abs(o[0]) < 1e-6 and abs(dr[0]) < 1e-6
    if mid: p[0] = 0; n = unit(n * V(0, 1, 1)); d = d * V(0, 1, 1)
    if bone in ('neck', 'chest'):  # nothing hangs into the empty middle
        if rc(p)[0] < .655 and rc(p)[2] > -.12: return
        for _ in range(9):
            tip = p + unit(d) * L_ + n * k.get('bend', -.1) * L_
            if min(rc(tip)[0], rc(lerp(p, tip, .7))[0]) > .60: break
            L_ *= .86
        if L_ < .10: return
    quill(p - n * .007 - unit(d) * L_ * .06, d, n, L_, w, pal, bone, mirror=not mid, **k)
# ------------------------------------------------------------------ crown: twelve horns
CC, CR_ = V(0, .425, -.200), .385   # all twelve bend along the same circle, their tips stand on it like the hours: a broken ring over the head
for i in range(6):
    t = i / 5; th = np.radians(lerp(13, 112, t ** .92)); on = lambda a, r_, z=0.: CC + V(np.sin(a) * r_, np.cos(a) * r_, z); root = V(lerp(.030, .122, t ** .85), lerp(.118, .094, t ** 1.6), lerp(.050, -.105, t)); m1 = on(th + lerp(1.02, .42, t), CR_ * lerp(.80, .90, t), .06); m2 = on(th + lerp(.52, .24, t), CR_ * lerp(1.0, 1.02, t), .01); tip_ = on(th - .06 * t, CR_ * lerp(1.05, 1.42, t), -.03 - .05 * t)
    K.pair(f'crown{i}', 'head', h(*root)); r_ = lerp(.040, .029, t); K.horn([root - unit(m1 - root) * .04, lerp(root, m1, .5) + V(.012, 0, 0), m1, m2, tip_], [r_, r_ * .98, r_ * .84, r_ * .56, .0030], f'horn{i}', f'crown{i}R', n=24, seg=9, ridge=.014, rn=16, up=(.1, .2, 1))
# ------------------------------------------------------------------ mane, ruff, plumes, beard
for i in range(12):  # the mane: long soft locks from the crown down the neck; at the shoulders it parts and streams to both sides, never over the hole
    t = lerp(.94, .12, i / 11); j = int(t * 59); T = unit(K.nline[min(59, j + 1)] - K.nline[max(0, j - 1)]); u_ = unit(np.cross(T, X_)); u_ = u_ if u_[2] < 0 or u_[1] > .5 else -u_; pt = smooth(.50, .20, t)
    for a in ((0., .50, 1.02, 1.55) if i % 2 == 0 else (.25, .76, 1.28, 1.82)):
        L_ = (.52 + .040 * i) * (1 - .13 * a); L_ = L_ if a > .4 else min(L_, max(.14, (K.nline[j][1] - 2.44) * 1.10)); lay(K.nline[j], u_ * np.cos(a) + X_ * np.sin(a), -T * (1 - .55 * pt * (a > .4)) + V((.16 + .42 * pt) * min(a, 1.1), .05, -.26), L_, .070 + .002 * i, 'mane2' if a < .6 else 'mane3', 'chest' if t < .19 else 'neck' if t < .40 else 'neck1' if t < .66 else 'neck2', lerp(.10, .24, smooth(.15, .5, t)), bend=-.16, side=(-.10, .12, .0)[i % 3], shape='lockf', two=a > .9, m=8, wave=.045 * (1 if i % 2 else -1))
for row, (dz, kL, kw, pal, k0) in enumerate(((-.150, 1.55, 1.45, 'ruff2', 1.), (-.075, 1.22, 1.30, 'ruff3', 1.), (.0, .86, 1.05, 'ruff', 1.))):  # the ruff that frames the face, three rows, dark behind, moonlit in front
    for i, (y, z, L_, w) in enumerate(((.100, -.040, .30, .040), (.052, -.026, .36, .042), (.000, -.016, .40, .044), (-.050, .004, .40, .044), (-.095, .048, .37, .042), (-.126, .100, .28, .036), (-.136, .160, .17, .028))):
        dy = (.74, .38, .04, -.26, -.56, -.80, -.92)[i]; lay(h(0, y, z + dz * (1 if i < 5 else .5)), (1, 0, -.05), (.74, dy, -.92 + .16 * row), L_ * H * kL * .80, w * H * kw * .80, pal, 'head', .34 + .10 * row, bend=-.12, two=row < 2, shape='lockf', side=.08, m=7)
for x, z, L_ in ((0., .100, .130), (.030, .092, .095), (.058, .070, .115), (.086, .035, .095), (.108, -.015, .115), (.120, -.070, .100)): lay(h(x * .5, .02, z), (x * 4.2, 1, .10), (x * 5.5, .85, -.85), L_ * H, .024 * H, 'ruff', 'head', .55, bend=-.12, two=True, m=6)   # the small collar from which the horns grow
for x, z, L_, w in ((0, .440, .30, .018), (.018, .40, .25, .015), (0, .36, .30, .018), (.024, .31, .24, .015), (0, .27, .26, .018), (.032, .22, .20, .015)): lay(h(x, -.12, z), (x * 3, -1, 0), (x * 5, -1, -.42), L_ * H * .8, w * H, 'beard', 'jaw', .75, shape='lockf', bend=.14, two=True, m=8, wave=.03)
# ------------------------------------------------------------------ the breast mane: it parts at the top of the ring and streams away from it on both sides, like hair in a wind that comes out of the hole
for d0, m, L_, w, pal, turn, r0, off, fr in ((-.13, 12, 1.02, .088, 'mane2', 66, .600, .5, .30), (-.02, 14, .88, .076, 'mane', 60, .640, 0., .60), (.080, 14, .60, .056, 'mane', 56, .640, .5, 1.), (-.17, 11, .80, .096, 'mane2', 60, .60, 0., -1.)):
    for i in range(m):
        t = (i + off) / (m - .5); a = lerp(84, -86, t)
        if fr < 0 and a > 62: continue
        O = unit(rg(a, 1.) - rg(a, 0.)); T = unit(rg(a - 1, 1.) - rg(a, 1.)); be = np.radians(turn * smooth(1.02, .72, t) + 30 * smooth(.30, 0., t)); k = np.interp(t, [0, .22, .5, .8, 1], [.50, .86, 1., .86, .66]); d = O * np.cos(be) + T * np.sin(be) - F_ * .16 * np.sign(fr); n = F_ * fr + O * .55
        SD_ = .20 * np.sign(np.cross(unit(d), unit(n)) @ (O * .55 - V(0, 1, 0) * .4)); quill(rg(a, r0, d0), d, n, L_ * k * (1, .84, 1.12)[i % 3], w * k ** .5, pal, 'chest', 'long', bend=-.22, side=SD_, fold=-.18, two=d0 < -.1 and fr > 0, m=8, wave=.035 * (1 if i % 2 else -1))
for r0, d0, m, L_, w, pal, lf in ((.560, .150, 22, .36, .052, 'lip2', .62), (.462, .100, 24, .30, .042, 'lip', .70)):  # and two rows grow right out of the lip, so that the ring lies in the body and not on it
    for i in range(m):
        a = lerp(89, -89, (i + .5 * (r0 > .5)) / (m - 1 + .5 * (r0 > .5))); O = unit(rg(a, 1.) - rg(a, 0.)); T = unit(rg(a - 1, 1.) - rg(a, 1.)); quill(rg(a, r0, d0), O * .90 + T * .42 + F_ * lf, F_ - O * lf, L_ * (1, .86, 1.12)[i % 3], w, pal, 'chest', 'lockf', bend=-.20, side=0., fold=-.16, m=7)
for i in range(10):  # the throat: small close feathers that grow towards the breast and stop at the edge of the ring
    t = lerp(.93, .045, i / 9); j = int(t * 59); T = unit(K.nline[min(59, j + 1)] - K.nline[max(0, j - 1)]); fr = unit(np.cross(X_, T)); fr = fr if fr[2] > 0 else -fr; g_ = i / 9
    for a in ((0., .50, 1.0, 1.5) if i % 2 == 0 else (.25, .75, 1.25)): lay(K.nline[j], fr * np.cos(a) + X_ * np.sin(a), -T + V(.55 * g_ * a, 0, 0), lerp(.20, .30, g_), lerp(.044, .062, g_), 'throat', 'neck2' if t > .66 else 'neck1' if t > .40 else 'neck' if t > .20 else 'chest', lerp(.20, .30, g_), bend=-.05, m=6, shape='lockf')
for i, t in enumerate((.12, .34, .56, .78, .98)):  # and down the back of the upper arm, so that it is dressed from behind too
    o = lerp(LG[0], LG[1], t)
    for x in ((-.75, 0., .75) if i % 2 == 0 else (-.38, .38, 1.15)): lay(o, (x, 0, -1), (.06 * x, -1, -.20), .42 - .02 * i, .070, 'mane2' if i < 3 else 'mane', 'faR', .16, bend=-.05, m=6, shape='lockf')
for t, L_ in ((.00, .46), (.16, .42), (.33, .36), (.50, .29), (.66, .22)):  # feathering behind the forearm
    o = lerp(LG[1], LG[2], t)
    for x, k in ((.18, 1.), (.75, .8)): lay(o, (x, 0, -1), (.10 + .2 * x, -.66, -.75), L_ * k, .050 * k ** .5, 'mane' if x < .5 else 'mane2', 'fbR', .22, bend=-.12, two=True, shape='lockf')
for r_, (t, L_, w, pal) in enumerate(((.10, .34, .046, 'mane2'), (.32, .30, .044, 'mane'))):  # long fetlocks, as on an old horse of the mountains
    o = lerp(LG[2], LG[3], t)
    for i in range(10): q = (i + .5 * (r_ % 2)) / 10 * 2 * pi; dr = V(np.cos(q), 0, np.sin(q)); p, n = K.hit(o, dr, .3); d = V(0, -1, 0) + dr * (.30 if r_ == 1 else .22); quill(p - n * .006, d, n, L_ * (1 + .30 * np.sin(-q)), w, pal, 'fcR', 'lockf', bend=-.10, fold=-.18, m=6, side=.05)
tl = catmull([rg(-90, .30, -.3), WS[2] + V(0, .02, 0), WS[3]] + TP[1:], 200); K.tl = tl
for i in range(40):
    t = .030 + .885 * (i / 39) ** 1.06; z_ = np.interp(t, np.linspace(0, 1, 200), tl[:, 2]); k = np.interp(t, [.03, .10, .25, .5, .9], [.80, .92, 1., .8, .45]); ti = int(np.clip((-.98 - z_) / TL * NT, -1, NT - 1)); bn = f'tail{ti}' if z_ < -.98 else 'hips' if z_ < -.55 else 'spine'
    for a in ((0., .62, 1.24) if i % 2 == 0 else (.31, .93)): p, T, n = K.aim(tl, t, a, .5); K.lock(p, T, n, .32 * k, .066 * k * (1.08 if a < .1 else .92), bn, .10 + .16 * smooth(.20, .05, t), .05, 0, 0, .28, K.T('back'))
# ------------------------------------------------------------------ wings: the night, and in front of it the twelve
A_, E_, W_, T_ = V(.46, 2.30, -.20), V(.94, 2.72, -.44), V(1.22, 3.18, -.54), V(1.34, 3.56, -.58); K.pair('wa', 'chest', A_); K.pair('wb', 'wa', E_); K.pair('wc', 'wb', W_)
e1, e2 = unit(V(1, 0, -.28)), V(0, 1, 0); fn = unit(np.cross(e1, e2)); fn = fn if fn[2] > 0 else -fn; arm = catmull([A_, E_, W_, T_], 121)
def wat(s): s = np.clip(s, 0, 1); return np.array([np.interp(s, np.linspace(0, 1, 121), arm[:, i]) for i in range(3)])
wb_ = lambda s: ('wa' if s < 1 / 3 else 'wb' if s < 2 / 3 else 'wc') + 'R'; wd = lambda deg: e1 * np.cos(np.radians(deg)) + e2 * np.sin(np.radians(deg))
K.hard2([A_ - V(.06, .05, 0), lerp(A_, E_, .5) + V(-.01, .03, 0), E_], [.100, .086, .068], 'bone', 'waR', up=(0, 0, 1), n=9, seg=9); K.hard2([E_, lerp(E_, W_, .45) + V(.02, -.02, 0), W_], [.072, .072, .050], 'bone', 'wbR', up=(0, 0, 1), n=9, seg=9); K.hard2([W_, lerp(W_, T_, .5), T_], [.050, .036, .008], 'bone', 'wcR', up=(0, 0, 1), n=9, seg=9)
FS, FA, FL = [1.00, .87, .73, .58, .42, .25], [83, 60, 37, 14, -9, -33], [2.62, 2.60, 2.54, 2.46, 2.36, 2.22]   # the twelve: where on the arm, which way, how long. 0 is the top
for i in range(6): quill(wat(FS[i]) - fn * (.05 + .006 * i), wd(FA[i]), fn, FL[i] * .97, .400, 'night', wb_(FS[i]), 'great', .05, -.20, -.08, two=True, m=13, tip=1.5)   # a feather of night behind each of them
for i in range(5): s_ = lerp(1., .50, (i + .5) / 5); a = lerp(71, -21, i / 4); quill(wat(s_) - fn * (.075 + .004 * i), wd(a), fn, lerp(2.40, 2.10, i / 4), .400, 'night', wb_(s_), 'great', .05, -.20, -.08, two=True, m=10, tip=1.5)
for i in range(7): s_ = lerp(.02, .30, i / 6); a = lerp(-104, -54, i / 6); quill(wat(s_) - fn * .03, wd(a), fn, lerp(.95, 1.75, (i / 6) ** .9), .190, 'nsec', wb_(s_), 'great', .05, -.16, -.10, two=True, m=10, tip=1.5)
for r_, (m, k, w, pal) in enumerate(((12, .44, .100, 'cov2'), (12, .27, .086, 'cov'))):
    for sg in (1, -1):
        for i in range(m): s_ = lerp(.02, .97, (i + .35 * r_) / (m - .5)); a = np.interp(s_, [0, .28, .34, .99], [-102, -56, -38, 78]); L_ = np.interp(s_, [0, .5, .8, 1], [.80, 1.24, 1.4, 1.05]) * k; quill(wat(s_) + fn * sg * (.026 + .020 * r_) + e2 * .03, wd(a) + fn * sg * .04, fn * sg, L_, w, pal, wb_(s_), bend=-.05, side=-.10 * sg, fold=-.12, m=5)
for i in range(11):  # small feathers that dress the arm itself, front and back
    for j, ang in enumerate((-64, -20, 32, 88, 140, 190, 242)):
        s_ = lerp(-.02, .97, (i + .5 * (j % 2)) / 10.5)
        if ang in (-64, 242) and s_ > .45: continue
        T = unit(wat(s_ + .03) - wat(s_ - .03)); up = unit(np.cross(fn, T)); r_ = np.interp(s_, [0, .33, .66, 1], [.112, .082, .058, .014]); q = np.radians(ang); nn = up * np.sin(q) + fn * np.cos(q); quill(wat(s_) + nn * r_, T * .9 - up * .55 * abs(np.cos(q)) + nn * .12, nn, lerp(.40, .23, s_), lerp(.092, .058, s_), 'cov' if ang in (32, 88, 140) else 'cov2', wb_(s_), 'lockf', bend=-.03, m=5)
# ------------------------------------------------------------------ small builders for the twelve matters
R0_ = np.random.default_rng(12)
def add(v, f, t, x, pal, bone, mirror=False): K.parts.append(((np.asarray(v, float), np.asarray(f), np.c_[np.asarray(t, float) * .999 + 2 * K.T(pal), np.asarray(x, float)]), 8, bone, mirror))
def line(C, r, pal, bone, seg=6, mirror=False, t=None):
    """a tube along ready points, corners stay sharp"""
    C = np.asarray(C, float); n = len(C); r = np.broadcast_to(np.asarray(r, float), (n,)) if np.ndim(r) == 0 else np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r); T = unit3(np.gradient(C, axis=0)); up = min(np.eye(3), key=lambda a: np.abs(T @ a).max()); A1 = unit3(np.cross(T, up)); B1 = np.cross(A1, T); a = np.arange(seg) / seg * 2 * pi; v = (C[:, None] + (A1[:, None] * np.cos(a)[None, :, None] + B1[:, None] * np.sin(a)[None, :, None]) * r[:, None, None]).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; k = (j + 1) % seg; p, q, m, o = i * seg + j, i * seg + k, (i + 1) * seg + j, (i + 1) * seg + k
    f = np.concatenate([np.c_[p, m, q], np.c_[q, m, o]]); t = np.linspace(0, 1, n) if t is None else t; add(v, f, np.repeat(t, seg), np.zeros(len(v)), pal, bone, mirror)
def ball(c, r, pal, bone, sq=(1, 1, 1), n=6, m=9, R=None, tip=0.):
    a, q = np.linspace(-pi / 2, pi / 2, n), np.arange(m) / m * 2 * pi; d = np.stack([np.outer(np.cos(a), np.cos(q)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(q))], 2).reshape(-1, 3); y = d[:, 1].copy(); d = d * (1 - tip * np.clip(y, 0, 1)[:, None] * V(1, 0, 1)) + np.outer(np.clip(y, 0, 1) ** 2 * tip * .9, V(0, 1, 0)); v = d * V(*sq) * r; v = v if R is None else v @ np.asarray(R).T; i, j = [z.ravel() for z in np.meshgrid(np.arange(n - 1), np.arange(m), indexing='ij')]; k = (j + 1) % m; f = np.concatenate([np.c_[i * m + j, (i + 1) * m + j, i * m + k], np.c_[i * m + k, (i + 1) * m + j, (i + 1) * m + k]]); add(np.asarray(c) + v, f, y * .5 + .5, 1 - np.repeat(np.cos(a), m), pal, bone)
def star(c, n, R_, pal, bone, rays=8, k=.22, up=None, th=.10):
    """a straight star of fine rays, long and short in turn"""
    R_ *= 1.2; n = unit(V(*n)); u = unit(np.cross(n, V(0, 1, 0) if up is None else up)); w = np.cross(n, u); m = rays * 2; a = np.arange(m) / m * 2 * pi; r = np.where(np.arange(m) % 2 == 0, np.where(np.arange(m) % 4 == 0, 1., .58), k * .62) * R_; ring = (u * (np.cos(a) * r)[:, None] + w * (np.sin(a) * r)[:, None]); v = np.vstack([ring, n * R_ * th, -n * R_ * th]) + np.asarray(c); j = np.arange(m); q = (j + 1) % m; f = np.concatenate([np.c_[j, q, np.full(m, m)], np.c_[q, j, np.full(m, m + 1)]]); add(v, f, np.r_[r / R_, 0, 0], np.zeros(m + 2), pal, bone)
def hoop(c, n, R_, r, pal, bone, m=40, a0=0., a1=360.):
    A1 = align(unit(V(*n))); full = abs(a1 - a0) > 359; a = np.radians(np.linspace(a0, a1, m + 1)); line(np.asarray(c) + (A1[:, 0] * np.cos(a)[:, None] + A1[:, 2] * np.sin(a)[:, None]) * R_, r if full else [r * .1, r, r * 1.3, r, r * .1], pal, bone, 5, t=.5 + .5 * np.cos(a))
def moon(c, n, up, R_, pal, bone, m=22, cut=.42):
    n, up = unit(V(*n)), unit(V(*up)); s_ = np.cross(up, n); a = np.linspace(.32, 2 * pi - .32, m); out = np.stack([np.cos(a), np.sin(a)], 1); w = cut * np.sin((a - .32) / (2 * pi - .64) * pi) ** .8 + .01; inn = out * (1 - w)[:, None]; p2 = lambda q, z: np.asarray(c) + (up * q[:, :1] * -1 + s_ * q[:, 1:]) * R_ + n * np.asarray(z).reshape(-1, 1) * R_; v = np.vstack([p2(out, np.zeros(m)), p2((out + inn) / 2, w * .22), p2(inn, np.zeros(m)), p2((out + inn) / 2, -w * .22)]); f = []
    for r in range(4):
        for i in range(m - 1): p, q = r * m + i, ((r + 1) % 4) * m + i; f += [[p, p + 1, q], [q, p + 1, q + 1]]
    f = np.array(f); t = v[f[m]]; ce = v[[m // 2, m + m // 2, 2 * m + m // 2, 3 * m + m // 2]].mean(0); f = f if np.cross(t[1] - t[0], t[2] - t[0]) @ (t.mean(0) - ce) > 0 else f[:, ::-1]; add(v, f, np.tile(np.linspace(0, 1, m), 4), np.zeros(4 * m), pal, bone)
def solid(v, pal, bone, t=None):
    """a stone with flat faces: the hull of the points v"""
    from scipy.spatial import ConvexHull
    hu = ConvexHull(v); f = hu.simplices.copy(); c = v.mean(0); q = v[f]; bad = (np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]) * (q.mean(1) - c)).sum(1) < 0; f[bad] = f[bad][:, ::-1]; vv = v[f].reshape(-1, 3); add(vv, np.arange(len(vv)).reshape(-1, 3), np.zeros(len(vv)) if t is None else np.repeat(t[f].mean(1), 3), np.zeros(len(vv)), pal, bone)
def shard(p, d, L_, r, pal, bone, sides=6, tw=0., flat=.62, n=None, tip=.24):
    """a grown crystal: flat faces, slanted point"""
    d = unit(V(*d)); A1 = align(d, tuple(n) if n is not None else (0, 0, 1)); a = np.arange(sides) / sides * 2 * pi + tw; ring = lambda y, k: np.asarray(p) + d * y * L_ + (A1[:, 0] * np.cos(a)[:, None] + A1[:, 2] * np.sin(a)[:, None] * flat) * r * k; b0, b1, b2, ap = ring(0, .45), ring(.42, .96), ring(1 - tip, 1.), np.asarray(p) + d * L_ + A1[:, 0] * r * .3; f, v, t = [], [], []
    for A2, B2, t0, t1 in ((b0, b1, 0, .42), (b1, b2, .42, 1 - tip)):
        for i in range(sides): k = (i + 1) % sides; v += [A2[i], A2[k], B2[i], A2[k], B2[k], B2[i]]; t += [t0, t0, t1, t0, t1, t1]
    for i in range(sides): k = (i + 1) % sides; v += [b2[i], b2[k], ap]; t += [1 - tip, 1 - tip, 1]
    v = np.array(v); f = np.arange(len(v)).reshape(-1, 3); q = v[f]; m_ = np.asarray(p) + d * (((q.mean(1) - p) @ d))[:, None]; bad = (np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]) * (q.mean(1) - m_)).sum(1) < 0; f[bad] = f[bad][:, ::-1]; x = np.tile([0., 1., 0.], len(v) // 3); add(v, f, t, x, pal, bone)
class Fe:
    """The build all twelve share: one long curve in the plane of the wing. at(u, x, z): along, across (+ is towards the leading edge), towards the front."""
    def __init__(s, i, sweep_=.17, fwd=.07):
        j = i % 6; s.i, s.j, s.cl = i, j, CLS[i]; M = V(1 if i < 6 else -1, 1, 1); s.L = FL[j]; s.D, s.Q0, s.N = wd(FA[j]) * M, wd(FA[j] + 90) * M, fn * M; s.o = wat(FS[j]) * M + s.N * .06; s.bn = f'part{i}'; s.sw, s.fw = sweep_, fwd; B(s.bn, wb_(FS[j]) if i < 6 else wb_(FS[j])[:-1] + 'L', s.o); s.w = .34
    def C(s, u): u = np.asarray(u, float); return s.o + s.D * (s.L * u)[..., None] - s.Q0 * (s.sw * s.L * u ** 2)[..., None] + s.N * (s.fw * s.L * u ** 2)[..., None]
    def T(s, u): return unit(s.C(u + .01) - s.C(u - .01))
    def Q(s, u): t = s.T(u); return unit(s.Q0 - t * (s.Q0 @ t))
    def at(s, u, x=0., z=0.): return s.C(u) + s.Q(u) * x + s.N * z
    def shaft(s, u1=.96, r=.020, u0=-.03): u = np.linspace(u0, u1, 16); line(s.C(u) + s.N * .012, [r, r * .9, r * .6, r * .15], 'sh_' + s.cl, s.bn, 7)
    def barb(s, u, sd, ang, L_, w, pal, shape='lockf', curl=.15, bend=.0, z=0., wave=0., m=8, x0=0., fold=-.18):
        t, q = s.T(u), s.Q(u); a = np.radians(ang); d = t * np.cos(a) + q * sd * np.sin(a); k = np.cross(d, s.N) @ t; quill(s.at(u, x0 * sd, z), d, s.N, L_, w * 1.20, pal, s.bn, shape, bend, curl * np.sign(k + 1e-9), fold, two=True, mirror=False, m=m, wave=wave * np.sign(k + 1e-9))
wide = lambda u: 1.34 * float(np.interp(u, [0, .12, .35, .62, .85, 1.], [.42, .72, .96, 1.02, .70, .24]))   # the outline that all twelve share
# ------------------------------------------------------------------ the twelve
def f_fire(F):  # a feather of living flame, white at the shaft and dark red where it licks out
    F.shaft(.80, .026); r = np.random.default_rng(3)
    for k in range(11):
        u = lerp(.02, .84, k / 10)
        for sd in (1, -1): q = r.uniform(.86, 1.14); F.barb(u + .02 * sd, sd, 34 - 10 * u, .58 * wide(u) * q, .086 * wide(u) ** .5, 'fi1', 'flame', -.34, .06, -.01 - .006 * (k % 2), .10 * (1 if k % 2 else -1), 9)
        for sd in (1, -1): F.barb(u + .03, sd, 24 - 6 * u, .34 * wide(u) * r.uniform(.85, 1.15), .050 * wide(u) ** .5, 'fi2', 'flame', -.24, .05, .022, .07, 7)
    for sd, a, L_, w in ((1, 9, .44, .070), (-1, 5, .56, .078), (1, 26, .30, .050)): F.barb(.82, sd, a, L_, w, 'fi1', 'flame', -.20, .05, .0, .09, 10)
    F.barb(.80, 1, 0, .34, .044, 'fi2', 'flame', .1, .05, .02, .06, 8)
def f_water(F):  # a wave that stands: it runs along the feather, and every crest curls over
    F.shaft(.66, .018); u = np.linspace(0, 1, 24)
    for x0, w, z, pal, L1, ph_ in ((.0, .215, .0, 'wa1', 1.04, 0.), (.075, .105, .034, 'wa2', .92, 1.6), (-.085, .110, .026, 'wa1', .88, 3.0)):
        C = np.array([F.at(q * L1, x0 * wide(q) + .022 * np.sin(q * 11 + ph_) * q ** .5, z + .030 * np.sin(q * 13 + ph_)) for q in u]); rib(C, 1.32 * w * PchipInterpolator([0, .1, .35, .7, .9, 1], [.35, .75, 1., .92, .52, .02])(u), F.N, pal, F.bn, .30)
    for k, (uu, sd, R_) in enumerate(((.20, 1, .15), (.40, 1, .19), (.60, 1, .185), (.78, 1, .15), (.30, -1, .13), (.52, -1, .15), (.72, -1, .13), (.92, -1, .10))): curlw(F, uu, sd, R_)
    for k in range(9): uu = .30 + .085 * k; sd = 1 if k % 3 else -1; ball(F.at(uu, sd * (.235 + .055 * (k % 2)) * wide(uu) + .02, .05), (.020, .030, .024)[k % 3], 'drop', F.bn, (1, 1, 1), 6, 8, align(F.T(uu)), .5)
def rib(C, w, n, pal, bone, cup=.2, q_=5, th=.004):
    """a soft two-sided band along ready points C with half widths w, facing n"""
    m = len(C); T = unit3(np.gradient(C, axis=0)); n = np.tile(n, (m, 1)) if np.ndim(n) == 1 else n; nn = unit3(n - T * (T * n).sum(1)[:, None]); S_ = np.cross(T, nn); x = np.linspace(-1, 1, q_); P = C[:, None] + S_[:, None] * (w[:, None] * x)[..., None] - nn[:, None] * (cup * w[:, None] * x ** 2)[..., None]; o = nn[:, None] * (th * (1.05 - np.abs(x)))[None, :, None]; v = np.vstack([(P + o).reshape(-1, 3), (P - o).reshape(-1, 3)]); i, j = [z.ravel() for z in np.meshgrid(np.arange(m - 1), np.arange(q_ - 1), indexing='ij')]; a = i * q_ + j; f = np.concatenate([np.c_[a, a + q_, a + 1], np.c_[a + 1, a + q_, a + q_ + 1]]); z = v[f[len(f) // 4]]; f = f if np.cross(z[1] - z[0], z[2] - z[0]) @ nn[m // 2] > 0 else f[:, ::-1]; f = np.vstack([f, f[:, ::-1] + m * q_]); t = np.repeat(np.linspace(0, 1, m), q_); add(v, f, np.tile(t, 2), np.tile(np.abs(np.tile(x, m)), 2), pal, bone)
def curlw(F, u, sd, R_, pal='wa2', turns=1.25, w=.036):
    """one crest that leaves the shaft and rolls in on itself, a round spiral"""
    R_, w = R_ * 1.30, w * 1.35; t, q = F.T(u), F.Q(u) * sd; m = 20; a = np.linspace(0, 1, m); r = R_ * .42 * (1 - .78 * np.clip((a - .35) / .65, 0, 1)); th = np.clip((a - .30) / .70, 0, 1) * turns * 2 * pi; p0 = F.at(u, .02 * sd, .035); d = t * .62 + q * .78; d = unit(d); s_ = unit(t - d * (t @ d)); base = p0 + d * R_ * .95 + s_ * R_ * .42
    C = np.where((a < .30)[:, None], p0 + (d * R_ * .95) * (np.clip(a / .30, 0, 1))[:, None] + s_ * 0, base + (-s_ * np.cos(th)[:, None] + d * np.sin(th)[:, None]) * r[:, None]); C = gaussian1(C, 1.0); rib(C, w * PchipInterpolator([0, .15, .5, .85, 1], [.5, 1., .9, .55, .12])(a) * (R_ / .15) ** .5, F.N, pal, F.bn, .35, 5)
def gaussian1(C, s): from scipy.ndimage import gaussian_filter1d as g; o = g(C, s, axis=0, mode='nearest'); o[0], o[-1] = C[0], C[-1]; return o
def f_ice(F):  # grown crystals, one out of the other
    F.shaft(.55, .018); r = np.random.default_rng(5); shard(F.at(.16, 0, .02), F.C(.98) - F.C(.16), F.L * .84, .082, 'ic1', F.bn, 6, .3, .7, F.N, .12)
    for k in range(8):
        u = lerp(.04, .74, k / 7)
        for sd in (1, -1): a = np.radians(lerp(40, 24, k / 7) + r.uniform(-4, 4)); d = F.T(u) * np.cos(a) + F.Q(u) * sd * np.sin(a) + F.N * r.uniform(-.06, .14); shard(F.at(u, .02 * sd, .012 * (k % 3)), d, .46 * wide(u) * r.uniform(.84, 1.2), .054 * r.uniform(.8, 1.2), 'ic2' if (k + (sd > 0)) % 3 else 'ic1', F.bn, 6, r.uniform(0, 1), .7, F.N)
    for k in range(6): u = .70 + .055 * k; shard(F.at(u, (.13 if k % 2 else -.15) * wide(u), .05), F.T(u) + F.Q(u) * (.3 if k % 2 else -.3), .10 - .008 * k, .016, 'ic2', F.bn, 5, k, .8, F.N)
def f_earth(F):  # slabs of old stone that float in the order of a feather, amber light in all the gaps
    F.shaft(.90, .030); r = np.random.default_rng(8)
    for k in range(7):
        u = lerp(.05, .84, k / 6)
        for sd in (1, -1):
            a = np.radians(lerp(46, 30, k / 6)); d = unit(F.T(u) * np.cos(a) + F.Q(u) * sd * np.sin(a)); L_ = .36 * wide(u) * r.uniform(.96, 1.04); w = .124 * wide(u) ** .6 * r.uniform(.96, 1.04); s_ = unit(np.cross(F.N, d)); c = F.at(u, .040 * sd, .01 + .02 * (k % 2)) + d * L_ * .56; m = 13; x = r.uniform(-.8, .8, (m, 3)); x = np.vstack([x, [[-1, -.55, .2], [-1, .5, -.2], [1, -.22, .1], [.96, .24, -.1], [.45, .78, .1], [.45, -.78, .1], [-.55, .95, .1], [-.55, -.95, .1], [-.1, .3, 1], [-.4, -.35, .9], [0, 0, -1]]]); solid(c + d * (x[:, :1] * L_ * .47) + s_ * (x[:, 1:2] * w * (1 - .22 * x[:, :1])) + F.N * (x[:, 2:] * .052), 'st2' if (k * 2 + (sd > 0)) % 5 == 1 else 'st1', F.bn)
    for k in range(5): u = .88 + .035 * k; x = r.normal(size=(9, 3)); x = unit3(x) * V(1.2, .9, .7); solid(F.at(u, (.05 if k % 2 else -.06) * (1.2 - .1 * k), .02) + x * (.044 - .006 * k), 'st1', F.bn)
def f_leaf(F):  # a vine in leaf, three blossoms, and tendrils that are still looking for a hold
    F.shaft(.30, .012); u = np.linspace(-.02, .97, 30); line(np.array([F.at(q, .018 * np.sin(q * 24), .015 + .012 * np.cos(q * 24)) for q in u]), [.026, .020, .013, .004], 'vine', F.bn, 7); r = np.random.default_rng(6)
    for k in range(11):
        q = lerp(.04, .90, k / 10)
        for sd in (1, -1): F.barb(q + .022 * sd, sd, lerp(56, 34, k / 10), .37 * wide(q) * r.uniform(.9, 1.12), .072 * wide(q) ** .6, 'le2' if (k + (sd > 0)) % 3 == 0 else 'le1', 'leaf2', .12, .10, .01 + .016 * (k % 2), 0., 9, .01, .30)
    F.barb(.93, 1, 2, .24, .044, 'le2', 'leaf2', .1, .1, .02, 0, 8)
    for q, x, R_ in ((.24, .11, .088), (.50, -.12, .098), (.74, .08, .078)):
        c, n_ = F.at(q, x, .075), unit(F.N + F.T(q) * .15); A1 = align(n_)
        for k in range(6): a = k / 6 * 2 * pi; d = A1[:, 0] * np.cos(a) + A1[:, 2] * np.sin(a); quill(c, d + n_ * .30, n_, R_, R_ * .36, 'blo', F.bn, 'petal', -.12, 0, .2, two=True, mirror=False, m=6)
        ball(c + n_ * .012, R_ * .20, 'amber', F.bn, n=5, m=8)
    for q, sd, R_ in ((.34, -1, .11), (.62, 1, .11), (.88, -1, .08)): t = np.linspace(0, 1, 22); th = t * 3.4 * pi; rr = R_ * .5 * (1 - .86 * t); ce = F.at(q, sd * (wide(q) * .235 + .05), .03); C = ce + (F.T(q) * np.sin(th)[:, None] - F.Q(q) * sd * np.cos(th)[:, None]) * rr[:, None]; line(np.vstack([[F.at(q - .06, 0, .02)], C]), [.008, .007, .003], 'vine', F.bn, 5)
def f_magic(F):  # a feather drawn in stars: lines from star to star, and rings of light threaded on the shaft
    F.shaft(.97, .020); r = np.random.default_rng(7); prev = {1: None, -1: None}
    for k in range(9):
        u = lerp(.08, .90, k / 8)
        for sd in (1, -1):
            a = np.radians(lerp(44, 30, k / 8)); p, e_ = F.at(u, 0, .01), None; L_ = .36 * wide(u) * (1.16 if (k + (sd > 0)) % 2 else .80); e_ = p + (F.T(u) * np.cos(a) + F.Q(u) * sd * np.sin(a)) * L_ + F.N * r.uniform(-.02, .06); line([p, e_], [.0100, .0060], 'ma1', F.bn, 5); star(e_, F.N, (.052, .072, .058)[(k + (sd > 0)) % 3], 'ma2', F.bn, 8)
            if prev[sd] is not None: line([prev[sd], e_], [.0040, .0040], 'ma1', F.bn, 4)
            prev[sd] = e_
        for sd in (1, -1): F.barb(u, sd, lerp(40, 28, k / 8), .30 * wide(u), .060 * wide(u) ** .5, 'ma3', 'lockf', .10, 0., -.02, 0, 6)
    for k, (u, R_) in enumerate(((.20, .175), (.42, .205), (.64, .170), (.82, .115))): n_ = unit(F.T(u) * .62 + F.N * .78); hoop(F.at(u, 0, .05), n_, R_ * 1.3, .0110, 'ma1', F.bn, 40); hoop(F.at(u, 0, .05), n_, R_ * 1.09, .0055, 'ma2', F.bn, 36)
    star(F.C(1.0) + F.N * .03, F.N, .150, 'ma2', F.bn, 8, .20)
def f_sky(F):  # high white cloud drawn out by the wind, curling at every end
    F.shaft(.70, .016); r = np.random.default_rng(9)
    for k in range(10):
        u = lerp(.05, .84, k / 9)
        for sd in (1, -1): F.barb(u + .02 * sd, sd, lerp(58, 34, k / 9), .50 * wide(u) * r.uniform(.9, 1.12), .094 * wide(u) ** .6, 'sk3', 'lockf', .42, .05, .012 * (k % 2), .03, 9, 0., -.35)
    for sd, a, L_ in ((1, 14, .40), (-1, 10, .48), (1, 0, .42)): F.barb(.84, sd, a, L_, .070, 'sk3', 'lockf', .25, .06, .02, .04, 9)
    for x0, u0, u1, ph_, w in ((.10, .20, 1.10, 0., .030), (-.12, .28, 1.16, 2.4, .034)): t = np.linspace(0, 1, 22); C = np.array([F.at(lerp(u0, u1, q), x0 * wide(lerp(u0, u1, q) * .9) + .05 * np.sin(q * 8 + ph_) * (.3 + q), .095 + .03 * np.sin(q * 7 + ph_)) for q in t]); rib(C, w * np.sin(pi * np.clip(t * .97 + .015, 0, 1)) ** .7, F.N, 'sk2', F.bn, .3, 4)
    for u, sd, R_ in ((.44, 1, .22), (.58, -1, .24), (.76, 1, .18), (.90, -1, .15)): curlw(F, u, sd, R_, 'sk2', 1.35, .030)
def zig(p, q, k, amp, n, r): t = np.linspace(0, 1, k); d = unit(q - p); s_ = unit(np.cross(n, d)); L_ = np.linalg.norm(q - p); o = np.where(np.arange(k) % 2, 1, -1) * r.uniform(.5, 1.2, k); o[0] = o[-1] = 0; return p + (q - p) * (t + np.r_[0, r.uniform(-.25, .25, k - 2) / k, 0])[:, None] + s_ * (o * amp * L_)[:, None]
def f_elec(F):  # one stroke of lightning that holds still, forked like a feather
    r = np.random.default_rng(14); M_ = np.array([F.at(q, x, .02) for q, x in ((-.03, 0), (.08, .022), (.13, -.030), (.27, .034), (.33, -.036), (.49, .036), (.55, -.032), (.70, .034), (.76, -.024), (.90, .020), (1.04, 0))]); line(M_, [.040, .036, .029, .020, .003], 'el1', F.bn, 6)
    for k in range(10):
        u = lerp(.07, .86, k / 9)
        for sd in (1, -1):
            a = np.radians(lerp(46, 30, k / 9) + r.uniform(-5, 5)); d = F.T(u) * np.cos(a) + F.Q(u) * sd * np.sin(a); L_ = .50 * wide(u) * r.uniform(.86, 1.14); p = F.at(u, 0, .02); Z_ = zig(p, p + d * L_, 6, .085, F.N, r); line(Z_, [.0180, .0130, .002], 'el1' if (k + (sd > 0)) % 3 else 'el2', F.bn, 5); g_ = Z_[3]; d2 = unit(d + F.Q(u) * sd * r.uniform(.3, .8)); line(zig(g_, g_ + d2 * L_ * .38, 4, .09, F.N, r), [.0095, .0015], 'el2', F.bn, 4)
    for u, R_ in ((.24, .052), (.52, .062), (.79, .046)): ball(F.at(u, .0, .055), R_, 'el2', F.bn, n=7, m=10)
def f_fairy(F):  # petals, laid like the barbs of a feather, a pearl light in each row
    F.shaft(.86, .015)
    for k in range(10):
        u = lerp(.03, .84, k / 9)
        for sd in (1, -1): F.barb(u + .02 * sd, sd, lerp(50, 30, k / 9), .40 * wide(u), .100 * wide(u) ** .6, 'fa1' if (k + (sd > 0)) % 2 else 'fa2', 'petal', .16, .08, .004 + .014 * (k % 2), 0., 9, 0., -.30)
    for sd, a, L_ in ((1, 16, .30), (-1, 16, .30), (1, 0, .36)): F.barb(.85, sd, a, L_, .078, 'fa1', 'petal', .1, .06, .02, 0, 9)
    for k in range(6): u = .84 + .055 * k; n_ = unit(F.N + F.Q(u) * (.6 if k % 2 else -.5)); quill(F.at(u, (.13 if k % 2 else -.12) * (1 + .25 * k * .5), .05 + .02 * k), F.T(u) + F.Q(u) * (.8 if k % 2 else -.9), n_, .095 - .006 * k, .034, 'fa1', F.bn, 'petal', -.2, .1, -.3, two=True, mirror=False, m=6)
    for k in range(9): u = .10 + .10 * k; star(F.at(u, (.11 if k % 2 else -.10) * wide(u), .075), F.N, (.050, .032, .040)[k % 3], 'ma2', F.bn, 8, .16)
def f_poison(F):  # dark thorn feathers, and at the end of each one drop that glows
    F.shaft(.80, .016); r = np.random.default_rng(16)
    for k in range(10):
        u = lerp(.03, .86, k / 9)
        for sd in (1, -1):
            a = lerp(52, 30, k / 9); L_ = .43 * wide(u); F.barb(u, sd, a, L_, .112 * wide(u) ** .5, 'po1', 'flame', -.22, .0, .0, 0, 8); t, q = F.T(u), F.Q(u) * sd; d = t * np.cos(np.radians(a)) + q * np.sin(np.radians(a)); tip_ = F.at(u) + d * L_ - unit(t - d * (t @ d)) * L_ * .22; R_ = .046; ball(tip_ + d * R_ * .6, R_, 'po2', F.bn, (1, 1, 1), 6, 7, align(-d, (0, 0, 1)), .7)
    F.barb(.85, 1, 0, .30, .050, 'po1', 'flame', .1, .0, .01, 0, 8); ball(F.C(1.05), .066, 'po2', F.bn, (1, 1, 1), 8, 11, align(-F.T(.99)), .8)
    for k in range(9): u = .16 + .088 * k; ball(F.at(u, (.07 if k % 2 else -.08) * wide(u), .055 + .012 * (k % 3)), (.020, .032, .015)[k % 3], 'po2', F.bn, n=5, m=7)
def f_light(F):  # straight rays, and a small sun in the middle of them
    F.shaft(.98, .024)
    for k in range(13):
        u = lerp(.0, .80, k / 12)
        for sd in (1, -1): F.barb(u, sd, lerp(34, 20, k / 12), (.62 if k % 2 else .46) * wide(u), .028, 'li1' if k % 2 else 'li2', 'ray', 0, 0, .0 + .012 * (k % 2), 0, 5, 0, -.1)
    for a in (-14, -7, 7, 14): F.barb(.78, np.sign(a), abs(a), .40 - .006 * abs(a), .022, 'li2', 'ray', 0, 0, .01, 0, 5)
    c = F.at(.50, 0, .075); star(c, F.N, .230, 'li2', F.bn, 16, .34, th=.05); hoop(c, F.N, .150, .0130, 'li1', F.bn, 36); ball(c, .088, 'li2', F.bn, (1, .6, 1), 7, 12, align(F.N)); star(F.at(.985, 0, .02), F.N, .105, 'li2', F.bn, 8, .2)
def f_dark(F):  # night smoke with a violet edge, and the last moon in it
    F.shaft(.62, .013); r = np.random.default_rng(18)
    for k in range(11):
        u = lerp(.0, .84, k / 10)
        for sd in (1, -1): F.barb(u + .02 * sd, sd, lerp(40, 22, k / 10), .56 * wide(u) * r.uniform(.84, 1.14), .088 * wide(u) ** .5, 'da1', 'flame', -.30, .05, .010 * (k % 3), .12 * (1 if k % 2 else -1), 10)
    for sd, a, L_, w in ((1, 9, .46, .066), (-1, 6, .54, .074), (1, 24, .32, .046)): F.barb(.82, sd, a, L_, w, 'da1', 'flame', -.20, .05, .0, .10, 10)
    moon(F.at(.46, 0, .090), F.N, F.T(.46), .165, 'da2', F.bn)
    for k, (u, x) in enumerate(((.22, .06), (.30, -.10), (.45, .01), (.62, .10), (.70, -.07), (.80, .05), (.90, -.03), (.14, -.05))): star(F.at(u, x, .080), F.N, (.030, .046, .026)[k % 3], 'da2', F.bn, 8, .16)
FEATHERS = [Fe(i) for i in range(12)]
for F in FEATHERS:
    for k in range(5):
        u = lerp(-.02, .20, k / 4)
        for sd in (1, -1): F.barb(u, sd, lerp(30, 40, k / 4), lerp(.30, .44, k / 4), lerp(.060, .078, k / 4), 'ba_' + F.cl, 'lockf', .16, -.05, .055 - .012 * k, 0, 7)
for F, g_ in zip(FEATHERS, (f_fire, f_water, f_ice, f_earth, f_leaf, f_magic, f_sky, f_elec, f_fairy, f_poison, f_light, f_dark)): g_(F)
# ------------------------------------------------------------------ the twelve streams: veins of light. They leave the burning rim, dive under the feathers, shine through on the arm and come up again where their feather begins
def vein(C, r, pal, bone, t0, t1): n = len(C); u = np.linspace(0, 1, n); line(C, np.asarray(r) if np.ndim(r) else r * np.sin(pi * np.clip(u * .96 + .02, 0, 1)) ** .6, pal, bone, 5, True, lerp(t0, t1, u))
for j in range(6):
    a0 = AN[j] - 6; aa = np.linspace(a0, 50 - 5 * j, 4 + j); C = catmull([rg(a, lerp(.405, .70 + .034 * j, q ** .85), lerp(.090, .300, q ** .6) - .16 * q ** 4) for a, q in zip(aa, np.linspace(0, 1, len(aa)))], 24); vein(C, [.004, .0120, .0095, .0070, .0015], f'str{j}', 'chest', 0, .5)
    sa = np.linspace(.03, FS[j] - .01, 40); fr = np.array([np.interp(s_, [0, .33, .66, 1], [.118, .092, .068, .030]) for s_ in sa]); lat = np.array([lerp(.075 - .030 * j, .03 - .012 * j, s_) + .016 * np.sin(s_ * 17 + 1.7 * j) for s_ in sa]); C = np.array([wat(s_) + unit(np.cross(fn, unit(wat(s_ + .02) - wat(s_ - .02)))) * l_ + fn * (f_ + .016 + .020 * np.sin(s_ * 21 + 2.1 * j)) for s_, l_, f_ in zip(sa, lat, fr)])
    if FS[j] > .3:
        for bn_, lo_, hi_ in (('waR', -1, 1 / 3), ('wbR', 1 / 3, 2 / 3), ('wcR', 2 / 3, 2)):
            z = np.flatnonzero((sa >= lo_) & (sa < hi_))
            if len(z) > 2: z = np.arange(z[0], min(len(C), z[-1] + 2)); vein(C[z], [.0078, .0078], f'str{j}', bn_, .5, 1.)
    e0, e1_ = wat(FS[j]) + fn * .02 - wd(FA[j]) * .16, wat(FS[j]) + fn * .085 + wd(FA[j]) * .10; vein(catmull([e0, lerp(e0, e1_, .5) + fn * .03, e1_], 7), [.003, .011, .016], f'str{j}', wb_(FS[j]), .6, 1.)
# ------------------------------------------------------------------ inside the ring: the night before the first day, deep, and turning very slowly
B('ring0', 'chest', C0); q_ = np.linspace(0, 2 * pi, 49)[:-1]
for r0, r1, d0, d1, m in ((.402, .0, .02, -.17, 9),):
    k_ = np.linspace(0, 1, m); rr = lerp(r0, r1, k_); dd = lerp(d0, d1, np.sqrt(1 - (1 - k_) ** 2)); v = np.concatenate([C0 + (X_ * np.cos(q_)[:, None] + U_ * np.sin(q_)[:, None]) * r_ + F_ * d_ for r_, d_ in zip(rr, dd)]); f = np.array([z for i in range(m - 1) for j in range(48) for z in ([i * 48 + j, i * 48 + (j + 1) % 48, (i + 1) * 48 + j], [i * 48 + (j + 1) % 48, (i + 1) * 48 + (j + 1) % 48, (i + 1) * 48 + j])]); t_ = v[f[0]]; f = f if np.cross(t_[1] - t_[0], t_[2] - t_[0]) @ F_ > 0 else f[:, ::-1]; f = f[np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1) > 1e-9]; add(v, f, np.zeros(len(v)), np.zeros(len(v)), 'deep', 'ring0')
# ------------------------------------------------------------------ the end of the tail is still turning into stars
for k in range(11):
    a = k * 2.4; tt_ = TP[-2] + (TP[-1] - TP[-2]) * (.2 + .08 * k); d = V(np.sin(a) * .28 + .25, .16 + .10 * np.cos(a), -1.); quill(tt_, d, V(0, 1, 0) + V(np.sin(a), 0, 0) * .8, .62 + .22 * np.sin(k * 1.7), .058, 'comet', f'tail{NT-1}', 'long', .10, .22 * np.sin(a), -.12, two=True, mirror=False, m=12, wave=.05)
# ------------------------------------------------------------------ paint
base_pal = K._pal
def nebula(P, f=1.5):
    """the sky before the first day: deep blue, a slow violet river, a breath of rose and teal, small stars"""
    a, b_, d = noise3(P + 3.1, f, 4), noise3(P * V(1, 1, 1) + 9.7, f * 1.7, 4), noise3(P + 21., f * 6, 3); c = ramp(['#070a22', '#0d1336', '#1b1f5c', '#3a2c86'], np.clip((a - .36) * 2.6, 0, 1)); riv = np.exp(-((b_ - .5) / .055) ** 2) * smooth(.42, .62, a); c = mix(c, X('#7a4fc0'), riv * .55); c = mix(c, X('#d58ac8'), riv ** 3 * .45 * smooth(.45, .6, d)); c = mix(c, X('#2f7fa8'), smooth(.60, .76, b_) * .40); em = c * (.10 + .55 * riv)[:, None]
    s_ = np.zeros(len(P))
    for cell, r_, seed in ((.075, .0052, 7), (.17, .0105, 11)):
        bb = np.floor(P / cell).astype(np.int64); hh_ = (bb[:, 0] * 73856093) ^ (bb[:, 1] * 19349663) ^ (bb[:, 2] * 83492791) ^ seed; g = np.stack([((hh_ * k) % 1009) / 1009. for k in (1103, 7477, 3571)], 1); dd = np.linalg.norm(P - (bb + .2 + .6 * g) * cell, axis=1); s_ = np.maximum(s_, smooth(r_, r_ * .35, dd) * (.35 + .65 * g[:, 0]))
    return mix(c, X('#eef4ff'), s_), em * ph(.4, .9, 1.4) + X('#dfe8ff') * (s_ * ph(.35, .7, 1.))[:, None]
def two(P, k, T_): r_ = (P[:, 0] > 0)[:, None]; return np.where(r_, X(T_[CLS[k]]), X(T_[CLS[k + 6]]))
def my_pal(p, t, x, P, N, wob=0.):
    nm = next(q for q, z in K.pals.items() if z is p)
    if nm[:4] == 'horn' and len(nm) == 5:  # ivory with yearly rings; every tip burns in its own class
        k = int(nm[4]); gr = (.5 + .5 * np.cos(t ** .8 * 100)) ** 2 * smooth(.92, .2, t); c = ramp(['#1d2760', '#8794cf', '#e6e2de', '#fbf3df', '#ffffff'], t ** .8) * (1 - .24 * gr)[:, None]; col = mix(two(P, k, MAIN), two(P, k, HOT), .4); a = smooth(ph(.80, .55, .35), ph(1., .88, .75), t); c = mix(c, col, a); return c, -.0016 * gr, np.full(len(t), .5), c * (a * ph(.15, .65, 1.))[:, None]
    if nm[:3] == 'str' and len(nm) == 4:  # a stream leaves the rim white-gold and finds its own colour on the way
        k = int(nm[3]); col = mix(two(P, k, MAIN), two(P, k, HOT), .45); c = mix(np.tile(X('#fff2cc'), (len(t), 1)), col, smooth(.03, .22, t)); return c, np.zeros(len(t)), np.full(len(t), .6), c * ph(.35, .85, 1.1)
    if nm == 'deep':  # stars that turn round one still point: arcs of light, longer and calmer towards the edge
        r, a, d = rc(P); a = np.radians(a); n1 = noise3(np.c_[np.cos(a) * r * 5, np.sin(a) * r * 5, 0 * r + 2.], 1., 4); c = ramp(['#1b1450', '#0c1040', '#060824', '#100c30', '#4a2440', '#d8813a'], np.clip(r / .41, 0, 1) ** 1.15); riv = np.exp(-((r - .19 - .10 * (n1 - .5)) / .075) ** 2) * smooth(.35, .7, n1); c = mix(c, X('#5a49c8'), riv * .55); em = c * (.30 + .5 * riv)[:, None] + X('#ff9a3c') * (smooth(.33, .41, r) ** 2 * .35)[:, None]
        g = np.random.default_rng(21); li_ = np.zeros(len(P)); cc_ = np.zeros((len(P), 3)); T12 = [X(HOT[q]) for q in CLS]
        for k in range(110): r0_, a0_, w_, l_, b_ = .40 * g.uniform(.03, 1) ** .62, g.uniform(0, 2 * pi), g.uniform(.0011, .0030), g.uniform(.10, .75), g.uniform(.35, 1.); da = (a - a0_) % (2 * pi); m_ = np.exp(-((r - r0_) / w_) ** 2) * np.where(da < l_, (da / l_) ** 1.6, 0.) * b_; hd_ = smooth(2.6 * w_, w_ * .8, np.hypot(r * ((da - l_ + pi) % (2 * pi) - pi), r - r0_)) * b_; m_ = np.maximum(m_ * .8, hd_); on = m_ > li_; li_[on] = m_[on]; cc_[on] = mix(T12[k % 12], X('#ffffff'), .5)
        pole = np.exp(-(r / .016) ** 2) + .35 * np.exp(-(r / .05) ** 2); c = mix(c, cc_, li_); c = mix(c, X('#fff6da'), np.clip(pole, 0, 1)); return c, np.zeros(len(t)), np.full(len(t), .9), em * ph(.5, 1., 1.2) + cc_ * (li_ * ph(.45, .85, 1.1))[:, None] + X('#fff1c8') * (np.clip(pole, 0, 1) * ph(.4, .9, 1.2))[:, None]
    if nm in ('night', 'nsec'):
        c, em = nebula(P); w = PchipInterpolator(*K.SHAPES['great'])(t); ed = smooth(.86, .97, x) * smooth(.03, .15, t); rb = np.exp(-(x / .035) ** 2) * smooth(.97, .6, t); bar = .5 + .5 * np.sin((t - x * .22) * 6.283 * 34); c = c * (1 - .20 * bar)[:, None]; c = mix(c, X('#9fb2ee'), ed * .75 + rb * .35 + smooth(.90, 1., t) * .5); return c, .0008 * bar + .001 * rb, np.full(len(t), .62), em * (1 - ed)[:, None] + X('#8fa4f0') * (ed * ph(.05, .20, .5))[:, None]
    if nm == 'da1':
        g = noise3(P, 9., 3) - .5; e_ = smooth(.45, .98, x + .5 * g) * smooth(.02, .2, t); c = mix(ramp(['#02020a', '#0a0822', '#1c1250', '#3a22a0'], np.clip(t + .5 * g, 0, 1)), X('#8a5cff'), e_ * .85); return c, np.zeros(len(t)), np.full(len(t), .85), X('#7a4cff') * (e_ * ph(.12, .55, .95))[:, None] + X('#b9aaff') * (smooth(.8, 1., t) * ph(.05, .3, .6))[:, None]
    if nm in ('wa1', 'wa2'):
        c, hm, ro, em = base_pal(p, t, x, P, N, wob); w = np.abs(np.sin(x * 7 - t * 26 + 3 * noise3(P, 6., 2))); li_ = smooth(.22, .04, w) * .8; foam = smooth(.72, .93, x + .35 * (noise3(P, 34., 3) - .5)); c = mix(c, X('#a6ecff'), li_ * .55); c = mix(c, X('#ffffff'), foam * .92); return c, .002 * foam, ro, em + X('#7fdcff') * (li_ * ph(.03, .20, .45))[:, None] + X('#dff6ff') * (foam * ph(.05, .22, .45))[:, None]
    if nm in ('st1', 'st2'):
        c, hm, ro, em = base_pal(p, t, x, P, N, wob); la_ = np.clip(.5 + .42 * np.sin(N @ V(11, 7, 17)) + .22 * np.sin(P @ V(9, 40, 13)), 0, 1); c = mix(ramp(['#3a3142', '#6d5a62', '#a98a78', '#ecd3a6'], np.clip(.15 + .7 * la_ + .5 * (noise3(P, 24., 3) - .5), 0, 1)), c, .75 * smooth(.2, .7, N[:, 1] + .4) if nm == 'st2' else 0.); _, i_, e_ = cracks(P, .24, 4, .30); k = smooth(.045, .012, e_) * smooth(.35, .55, noise3(P + 5, 6., 2)); c = mix(c * (.85 + .3 * i_)[:, None], X('#ffb648'), k); return c, -.003 * k, ro, X('#ff9a2a') * (k * ph(.2, .85, 1.15))[:, None]
    if nm == 'sk1': g = noise3(P, 14., 3); up_ = .5 + .5 * N[:, 1]; c = ramp(['#6f9be0', '#c3dcfa', '#ffffff'], np.clip(.15 + .75 * up_ + .5 * (g - .5), 0, 1)); return c, .004 * g, np.full(len(t), .95), c * ph(.05, .14, .32)
    if nm in ('ic1', 'ic2'): c, hm, ro, em = base_pal(p, t, x, P, N, wob); g = noise3(P, 20., 3); fl = np.abs(N @ unit(V(.4, .7, .6))); c = mix(c, X('#ffffff'), smooth(.80, .98, fl) * .7) * (1 + .25 * (g - .5))[:, None]; return c, hm, ro, em + c * (smooth(.7, .98, fl) * ph(.05, .20, .35))[:, None]
    if PHASE == 3 and nm in ('mane', 'plume', 'beard', 'throat', 'ruff'): c, hm, ro, em = base_pal(p, t, x, P, N, wob); return mix(c, X('#fff6e0'), .30 * t), hm, ro, em + X('#ffe9bd') * (.20 * smooth(.25, 1., t))[:, None]
    return base_pal(p, t, x, P, N, wob)
K._pal = my_pal
def m_rim(A_, N, q, P): r, a, d = rc(P); k = smooth(.500, .392, r); return smooth(.470, .425, r + .012 * (noise3(P, 12., 2) - .5)) * (np.abs(d) < .34), ramp(['#c8641c', '#ffab3c', '#ffe08e', '#fffbe8'], k), ph(.30, .85, 1.15)
def m_dish(A_, N, q, P): r, a, d = rc(P); w = noise3(P, 9., 2) - .5; k = smooth(.60, .47, r); return smooth(.650, .585, r + .02 * w) * (np.abs(d) < .30) * (d > -.02), mix(np.tile(X('#0b1030'), (len(P), 1)), X('#5a3040'), k ** 3 * .8), 0.
def tailt(P): return (-.98 - P[:, 2]) / TL
def m_night(A_, N, q, P):  # the sky before the first day: nape, back of the ring, shoulders behind, the whole tail
    r, a, d = rc(P); w = noise3(P, 3., 3) - .5; hd = np.linalg.norm(P - K.hc, axis=1) / H; bk = smooth(-.15, .30, -N[:, 2] + .5 * w) * (P[:, 2] < .1) * (P[:, 1] > .9) * (hd > .5); tl_ = smooth(-.45, .05, N[:, 1] + .4 * w) * (P[:, 2] < -.30) * (P[:, 1] < 1.15); hh_ = smooth(.02, .16, -q[:, 2] + .10 * w) * (hd < .62); c, em = nebula(P); K.sky_em = em; return np.maximum.reduce([bk, tl_, hh_]), c, .55 * em.max(1) / np.maximum(c.max(1), 1e-3)
def m_leg(A_, N, q, P): c, em = nebula(P); c = mix(c, X('#5d70bd') * np.ones_like(c), .55 * smooth(.2, .9, N[:, 2])); return smooth(2.15, 1.25, P[:, 1] + .16 * (noise3(P, 5., 3) - .5)) * (P[:, 2] > -.36), c, .5 * em.max(1) / np.maximum(c.max(1), 1e-3)
def flow(p, n_):
    d = np.zeros_like(p); d[:] = V(0, -1., -.25); z = p[:, 2] < -.45; d[z] = V(0, 0, -1.); r, a, dd = rc(p); m = (r < .85) & (p[:, 1] > 1.) & (p[:, 1] < 2.5); d[m] = (p[m] - C0) + V(0, 0, -.12); return unit3(d)
def m_bands(A_, N, q, P):  # broad soft bands under the waist and tail, as on a serpent
    z = P[:, 2]; un = smooth(.45, .70, -N[:, 1]) * (z < -.25) * (P[:, 1] < 1.15); w = np.interp(-z, [.2, 1., 4., 6.3], [0, 7, 34, 62]); f_ = w - np.floor(w); return un * smooth(.16, .04, np.minimum(f_, 1 - f_)) * .55, X('#8794bd'), 0.
def under(A_, N): return smooth(.35, .75, -N[:, 1]) * (A_[:, 2] < -.2)
marks = [m_night, m_leg, m_bands, m_dish, m_rim]
def on_face(pts): o = [K.hit(h(0, y * .5, z), V(x, y * .5, 0), .5)[0] for x, y, z in pts]; return [tuple((q - K.hc) / H) for q in o]
def m_brow(A_, N, q, P):  # one open ring on the forehead: the mark it later gave to every circle keeper
    x, z = q[:, 0], (q[:, 2] - .170) * .90; r = np.hypot(x, z); g_ = np.abs(np.degrees(np.arctan2(x, -z))); a = smooth(.0050, .0034, np.abs(r - .034)) * (q[:, 1] > .03) * smooth(20, 26, g_); return a, X('#d8902e'), ph(.10, .55, .9)
def m_thread(A_, N, q, P):  # a gold thread from the ring down the bridge
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; a = smooth(.0040, .0024, x * (1 + 1.2 * smooth(.20, .50, z))) * smooth(.218, .230, z) * smooth(.50, .38, z) * (y > -.02); return a, X('#d8902e'), ph(.05, .35, .7)
def m_hollow(A_, N, q, P):  # the hollow round the eye and the end of the nose are night, softly
    e_ = np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.128, -.002, .200)) / V(.112, .066, .125), axis=1); return smooth(1.12, .62, e_) * .94, X('#0a0f30'), 0.
def near(q, pts, rad, soft=.35): C = catmull([V(*p) for p in pts], 120); R_ = np.interp(np.linspace(0, 1, 120), np.linspace(0, 1, len(rad)), rad); d, j = cKDTree(C).query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=2); return smooth(1 + soft, 1., d / R_[j])
def m_face(A_, N, q, P):  # the face itself is evening: deep at the eye and the lip, paler towards nose and cheek, with the first stars on it
    hd = np.linalg.norm(q - V(0, -.01, .22), axis=1); ax = np.abs(q[:, 0]); on = smooth(-.14, -.02, q[:, 2]) * (hd < .62); lum = np.clip(.42 + .30 * N[:, 1] + .55 * smooth(.30, .55, q[:, 2]) - .35 * smooth(.05, -.02, q[:, 1] + .085) + .30 * (noise3(P, 6., 3) - .5), 0, 1); c = ramp(['#141b4c', '#2a3880', '#5a6dbc', '#a4b2e4'], lum); nos = np.exp(-(np.linalg.norm((np.c_[ax, q[:, 1:]] - V(.0375, .0, .485)) / V(.016, .014, .038), axis=1)) ** 2); lip = np.exp(-((q[:, 1] + .0915) / .010) ** 2) * smooth(.12, .20, q[:, 2]); return on, mix(c, X('#0c1138'), np.maximum(nos, lip) * .9), 0.
def m_moon(A_, N, q, P):  # and over it lies a mask of moonstone: the keel, the two brows, the cheekbones, the chin
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; w = np.interp(z, [-.10, .02, .12, .22, .32, .44, .53, .60], [.11, .105, .080, .040, .026, .023, .032, .050]); keel = smooth(.008, -.006, x - w) * smooth(-.075, -.045, y - .10 * smooth(.40, .55, z) * -.0) * (z > -.12); chin = smooth(-.128, -.142, y + .02 * smooth(.30, .10, z)) * smooth(.05, .16, z); a = np.maximum.reduce([keel, near(q, BROW, [.020, .030, .034, .029, .021, .012]), near(q, CHEEK, [.014, .030, .037, .030, .018], .25), chin * .9]); c = mix(np.tile(X('#f6eedd'), (len(P), 1)), X('#c5cfee'), np.clip(.55 - .7 * N[:, 1] + .9 * (noise3(P, 7., 3) - .5), 0, 1)); return a, c, ph(.0, .05, .16)
def m_tear(pts, w): f = K.m_line('#9fb6ff', pts, w, glow=ph(.05, .30, .6), head=True); return f
def m_fleck(A_, N, q, P):  # rows of small stars where whiskers once grew
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; o = np.zeros(len(q))
    for j in range(2):
        for i in range(4 - j % 2): cz, cy = .445 - i * .032 - .014 * (j % 2), -.030 - .021 * j - .002 * i; o = np.maximum(o, smooth(.0056, .0030, np.hypot(z - cz, y - cy)) * (1 - .14 * i))
    return o * (x > .02), X('#e4ecff'), ph(.1, .5, .9)
marks += [m_face, m_hollow, m_moon, m_fleck, m_thread, m_tear(on_face([(.100, -.046, .285), (.082, -.030, .325), (.070, -.010, .372), (.058, .004, .420)]), .0050), m_brow]
K.coat(PEARL, MOON, IVORY, tex='slick', size=.050, relief=.6, under=under, marks=marks, tone=.10, gap=.22, mouthc='#4a3f66', rough=.6)
base_skin, base_map = K._skin, K.furmap
def keep_map(P): K.lastmap = base_map(P); return K.lastmap
def my_skin(P, N):
    c, hm, ro, em = base_skin(P, N); bare = 1 - K.lastmap['on']; hd = np.linalg.norm((P - K.hc) / H - V(0, 0, .15), axis=1); r, a, d = rc(P); dish = smooth(.62, .56, r) * (d > 0); ax = np.abs(P[:, 0]) / H; hy = (P[:, 1] - K.hc[1]) / H; hz = (P[:, 2] - K.hc[2]) / H; fine = smooth(.060, .100, ax) * smooth(.36, .27, hz) * (1 - np.exp(-(np.linalg.norm((np.c_[ax, hy, hz] - V(.118, .03, .222)) / V(.05, .075, .11), axis=1)) ** 4)); fade = bare * np.maximum(smooth(.30, .55, hd), .85 * fine * (hd < .6)) * (1 - dish) * smooth(.35, .75, np.where(P[:, 2] > -.4, P[:, 1], 9.)) * (1 - np.clip(em.max(1) * 3, 0, 1))
    size = lambda p: np.where(np.linalg.norm((p - K.hc) / H - V(0, 0, .15), axis=1) < .50, .021, np.where(p[:, 1] > 2.45, .030, np.where(p[:, 2] < -.6, .055, .040))); hh, rr, ee = plates(K, P, N, size, lambda p, n_: np.ones(len(p)), flow, .036, 1.7, .22, 3); c = c * (1 + .13 * (rr - .5) * fade)[:, None] * (1 - .17 * ee * fade)[:, None]; return c, hm + hh * fade, ro, em
K.furmap, K._skin = keep_map, my_skin
K.shade = (.50, .50, .78); K.alive = .10
# ------------------------------------------------------------------ soft light: one sheet of see-through pictures (an aura behind each power, the glow of the ring, rings of light under the feet)
AU = []; B('perch', 'root', V(0, 0, 0)); CELL = dict({c_: (i * 64, 0, i * 64 + 64, 512) for i, c_ in enumerate(CLS)}, rip=(768, 0, 1024, 256), sun=(768, 256, 1024, 512))
def paper(name, P, n, bone):
    x0, y0, x1, y1 = CELL[name]; m, k = P.shape[:2]; i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(k - 1), indexing='ij')]; a = i * k + j; f = np.concatenate([np.c_[a, a + k, a + 1], np.c_[a + 1, a + k, a + k + 1]]); v = P.reshape(-1, 3); g = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if g @ n > 0 else f[:, ::-1]; s_, t_ = np.meshgrid(np.linspace(0, 1, k), np.linspace(0, 1, m)); AU.append((v, np.tile(unit(V(*n)), (len(v), 1)), np.c_[(x0 + 1 + s_.ravel() * (x1 - x0 - 2)) / 1024, (y0 + 1 + t_.ravel() * (y1 - y0 - 2)) / 512], f, bone))
for F in FEATHERS: u = np.linspace(-.02, 1.10, 9); x = np.linspace(-1, 1, 3); paper(F.cl, np.array([[F.at(a, b_ * .46 * wide(a), -.035) for b_ in x] for a in u]), F.N, F.bn)
g_ = np.linspace(-1, 1, 5); paper('sun', np.array([[C0 + (X_ * a + U_ * b_) * .80 + F_ * .060 for a in g_] for b_ in g_]), F_, 'chest')
for s_ in (1, -1):
    for R_ in (.62,): paper('rip', np.array([[V((LG[3][0]) * s_ + a * R_, .006, .10 + b_ * R_) for a in g_] for b_ in g_]), V(0, 1, 0), 'perch')
def aura(bn, bi, one, S):
    Z = np.zeros((512, 1024, 4)); img_ = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); E_ = np.zeros((512, 1024, 3)); y, x = np.mgrid[0:512, 0:64]; u, s_ = y / 511, (x + .5) / 32 - 1
    for i, c_ in enumerate(CLS): a = np.exp(-(s_ / .42) ** 2) * smooth(0, .10, u) * smooth(1., .55, u) * smooth(1., .75, np.abs(s_)); hot = mix(X(DEEP[c_] if c_ == 'dark' else MAIN[c_]), X(HOT[c_]), np.exp(-(s_ / .22) ** 2) * .5); Z[:, i * 64:i * 64 + 64] = np.dstack([hot, a * ph(.16, .46, .66)]); E_[:, i * 64:i * 64 + 64] = hot * ph(.3, .75, 1.)
    y, x = np.mgrid[0:256, 0:256]; r = np.hypot((x + .5) / 128 - 1, (y + .5) / 128 - 1); an = np.arctan2(y - 127.5, x - 127.5); q = r * .80; a = np.where(q < .40, np.exp(-((q - .40) / .030) ** 2), .75 * np.exp(-(q - .40) / .045) + .25 * np.exp(-(q - .40) / .16)) * smooth(1., .7, r) * .75 * (1 + .25 * np.cos(an * 24) * smooth(.45, .7, q)); col = mix(np.tile(X('#ff9a34'), (256, 256, 1)), X('#fff0c4'), np.exp(-np.abs(q - .40) / .05)); Z[256:, 768:] = np.dstack([col, np.clip(a, 0, 1) * ph(.35, .8, 1.)]); E_[256:, 768:] = col * ph(.4, .9, 1.1)
    a = (np.exp(-((r - .36) / .014) ** 2) + .7 * np.exp(-((r - .60) / .012) ** 2) + .4 * np.exp(-((r - .88) / .010) ** 2) + .30 * np.exp(-(r / .42) ** 2)) * smooth(1., .93, r); col = mix(np.tile(X('#7fa0ff'), (256, 256, 1)), X('#ffe9bd'), smooth(.7, .3, r)); Z[:256, 768:] = np.dstack([col, np.clip(a, 0, 1) * ph(.25, .7, .9)]); E_[:256, 768:] = col * ph(.3, .8, 1.)
    o = np.cumsum([0] + [len(q[0]) for q in AU]); im = Image.fromarray(np.dstack([np.asarray(img_(Z[..., :3])), (Z[..., 3].clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'); return dict(name='aura', v=np.vstack([q[0] for q in AU]), n=np.vstack([q[1] for q in AU]), uv=np.vstack([q[2] for q in AU]), f=np.vstack([q[3] + a for q, a in zip(AU, o)]), w=np.vstack([one(len(q[0]), q[4]) for q in AU]), color=im, emit=img_(E_), rough=1., double=True)
K.extra = [aura]
# ------------------------------------------------------------------ pose
K.pose = ph({'neck': [.12, .02, -.04], 'neck1': [.32, .06, 0], 'neck2': [.28, .06, .04], 'head': [.10, .06, .06], 'faR': [-.06, 0, .02], 'fbR': [.04, 0, 0], 'faL': [.02, 0, -.02], 'waR': [0, -.55, .10], 'waL': [0, .55, -.10], 'wbR': [0, -.55, .10], 'wbL': [0, .55, -.10], 'wcR': [0, -.35, .14], 'wcL': [0, .35, -.14], 'hips': [0, .05, 0]},
    {'chest': [-.10, 0, .02], 'neck': [-.12, .02, -.05], 'neck1': [.02, .12, -.04], 'neck2': [.20, .14, .05], 'head': [.30, .14, .07], 'faR': [-1.35, 0, .05], 'fbR': [1.15, 0, 0], 'fcR': [.70, 0, 0], 'faL': [.10, 0, -.02], 'waR': [0, .02, .12], 'waL': [0, .16, -.02], 'wbR': [0, -.06, .06], 'wbL': [0, .16, .14], 'wcL': [0, .05, .08], 'hips': [0, .05, 0]},
    {'neck': [-.16, .02, .05], 'neck1': [-.02, .08, .03], 'neck2': [.14, .10, -.03], 'head': [.28, .10, -.04], 'faR': [.08, 0, .02], 'fbR': [-.04, 0, 0], 'faL': [-.18, 0, -.02], 'fbL': [.10, 0, 0], 'waR': [0, .06, -.12], 'waL': [0, -.06, .12], 'wbR': [0, 0, -.08], 'wbL': [0, 0, .08], 'hips': [0, .05, 0]})
K.pose['jaw'] = [-.045, 0, 0]
for i in range(NT): K.pose[f'tail{i}'] = [0, -np.interp(i, [0, 1, 3, 9, 13], ph([.18, .36, .38, .334, .114], [.12, .28, .34, .34, .20], [.12, .28, .335, .33, .16])), 0]
if __name__ == '__main__':
    import kit; _wg = kit.write_glb
    def write_glb(path, bones, parts, quality=90):
        bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one, 512) for g in K.extra], quality); import wonder as w_; g, V_ = w_.load(path)
        for m in g['materials']:
            if m['name'] == 'aura': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
        w_.store(path, g, V_)
    kit.write_glb = write_glb
    from wonder import wonder
    def tailwin(A_, N, q, P): return m_night(A_, N, q, P)[0] * (np.linalg.norm(P - K.hc, axis=1) > .6 * H), None, 0.
    wonder(K, sky='galaxy', window=['night', 'nsec', 'back', tailwin], colors=['#0b1030', '#4a3aa0', '#cfe0ff'], ends=[('comet', .3), ('da1', .55), ('fi1', .6)], into='stars', flow=[('fi1', .2), ('fi2', .2), ('da1', .2), ('comet', .1)], trace='light', power=tuple(C0 + F_ * .1), reach=.60, heart=tuple(C0 + V(0, 0, -.6)))
    K.save(res=.0075, tris=34000); J = json.load(open(sys.argv[1] + '.json')); J.update(phase=PHASE); json.dump(J, open(sys.argv[1] + '.json', 'w'))
