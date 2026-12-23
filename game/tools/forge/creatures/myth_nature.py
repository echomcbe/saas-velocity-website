"""AEONYX, the First Ring. The oldest being there is, and the last one you meet.
Power: the ring in its chest pours twelve streams of light, they braid over the shoulders and open into twelve great feathers, one of flame, one of water, one of ice ...; attack: The Twelve, Full Circle

One idea: every power in the world was born out of this one body. Its middle is an empty ring you can see the sky through, and the rim still burns.
  the ring      its chest IS a ring: two shoulders, a breastbone and a spine that part and close again round an empty circle. The part it gave away last became people.
  the streams   from the rim twelve threads of light run out, six to each side, under the feathers of the breast and of the wing arms. You see them only as light that shines through.
  the twelve    where a stream ends, its power begins: twelve great feathers, all of one build (one shaft, barbs left and right, one long curve), each made of its own matter:
                right, from the top: living flame, standing water, grown ice, floating stone, leaf and blossom, star lines.
                left, from the top: cloud and wind, lightning, petals, venom, sunlight, night. Together they are one huge open ring round the body. Every feather hangs on its own bone (part0..part11).
  the night     behind them the wings, the back and the long tail are the sky before the first day. The front is moonstone, as if a moon had come up in it.
  the crown     twelve slender horns, six on each side, opened like a rising sun. Grown, not worn.
  the body      two forelegs like pillars, four toes with small hooves (the foot from which paw, hoof and hand all came), and instead of hind legs one long tail
                that lies round it on the ground: the largest ring of all. Its end rises and opens into one small ring of light that never closed.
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
tz = np.linspace(0, 1, NT + 1); TP = [V(0, PchipInterpolator([0, .10, .55, .80, .91, 1], [.31, .205, .105, .085, .20, .47])(t), -.98 - t * TL) for t in tz]; TR = lambda t: np.interp(t, [0, .12, .4, .75, 1], [.225, .205, .155, .085, .030]); K.tail = TP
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
G = 1.30; gv = lambda *o: V(*o) * V(G, 1, G)   # he is twenty metres tall: columns, not legs
lm = lambda i, t, *o: lerp(LG[i], LG[i + 1], t) + gv(*o); ell = lambda bn, i, t, o, r, k, a=0.: b.ell(bn, lm(i, t, *o), list(gv(*r)), k, rot(a))
b.cap('faR', LG[0], LG[1], .112 * G, .082 * G, .06)                                                                             # upper arm: shoulder cap, the two heads of the great muscle behind, the lifter in front, and the grooves between them
ell('faR', 0, .20, (.050, 0, .020), (.086, .205, .120), .030, -4); ell('faR', 0, .46, (.004, 0, -.092), (.084, .255, .092), .026, 6); ell('faR', 0, .60, (.074, 0, -.040), (.046, .180, .074), .018, 4); ell('faR', 0, .60, (.002, 0, .078), (.066, .200, .062), .022, 4)
b.ell('fbR', LG[1] + gv(.004, .020, -.092), gv(.044, .070, .044), .030); b.ell('fbR', LG[1] + gv(.050, -.01, .010), gv(.042, .052, .052), .025)  # the point and the outer knob of the elbow
G = 1.62   # and heavier still below the elbow
b.cap('fbR', LG[1], LG[2], .078 * G, .054 * G, .04); ell('fbR', 1, .27, (.030, 0, .052), (.058, .190, .056), .018, -22); ell('fbR', 1, .30, (-.010, 0, -.060), (.060, .185, .052), .018, -22); ell('fbR', 1, .24, (.070, 0, -.008), (.038, .165, .050), .016, -22); ell('fbR', 1, .26, (-.056, 0, .012), (.036, .150, .048), .018, -22)
for x_, r_ in ((.034, .0150), (-.012, .0135)): b.cap('fbR', lm(1, .46, x_ * 1.2, 0, .056), LG[2] + gv(x_ * .9, -.01, .058), r_ * 1.2, r_, .010)   # tendons that stand out towards the wrist
b.cap('fbR', lm(1, .46, 0, 0, -.060), LG[2] + gv(0, .02, -.060), .021, .018, .012)
b.ell('fcR', LG[2] + gv(0, .005, .004), gv(.068, .066, .068), .025); b.ell('fcR', LG[2] + gv(.004, .012, -.066), gv(.028, .038, .028), .016)
b.cap('fcR', LG[2], LG[3], .056 * G, .060 * G, .04); b.cap('fcR', LG[2] + gv(0, -.02, -.058), LG[3] + gv(0, .05, -.062), .026, .027, .012)
for x_ in (-.036, 0., .036): b.cap('fcR', LG[2] + gv(x_ * .75, -.05, .046), LG[3] + gv(x_ * 1.7, -.015, .072), .0165, .0155, .009)
b.ell('fcR', LG[3], gv(.082, .066, .084), .03)
def foot(bone, j, k=1.):
    """Four toes on a short pad, each ending in its own small hoof."""
    c = V(j[0], .075 * k, j[2] + .050 * k); b.cap(bone, j, c, .050 * k, .058 * k, .03); b.ell(bone, c + V(0, -.018, .004), V(.078, .046, .084) * k, .03)
    for i in range(4):
        a = (i - 1.5) / 1.5; s_ = 1.14 if abs(a) < .5 else .96; d = unit(V(a * .68, 0, 1.)); p = c + V(a * .064, -.006, .034 - .022 * abs(a)) * k; m_ = p + d * .062 * k * s_ + V(0, .012, 0) * k; q = p + d * .122 * k * s_ + V(0, -.028, 0) * k; b.cap(bone, p, m_, .033 * k * s_, .029 * k * s_, .008); b.ell(bone, m_ + V(0, .004, 0) * k, V(.032, .031, .034) * k * s_, .006); b.cap(bone, m_, q, .027 * k * s_, .025 * k * s_, .008); e = q + d * .004 * k   # a knuckled toe that stands apart from its neighbour, then a small pointed hoof
        K.hard2([e + V(0, .018, -.012) * k, e + d * .024 * k + V(0, .008, 0) * k, e + d * .066 * k + V(0, -.014, 0) * k, e + d * .108 * k - V(0, .036, 0) * k], np.array([.026, .031, .023, .0025]) * k * s_, 'hoof', bone, n=10, seg=12, up=(1, 0, 0))
# ------------------------------------------------------------------ colours of added parts
SH = dict(great=([0, .06, .25, .58, .80, .92, .975, 1], [.20, .42, .82, 1., .80, .48, .24, .01]), cov=([0, .15, .5, .8, .93, 1], [.4, .8, 1., .8, .5, .05])); SH['lockf'] = ([0, .12, .35, .65, .88, 1], [.30, .72, 1., .78, .34, .02]); SH['long'] = ([0, .10, .30, .55, .80, .93, 1], [.35, .74, 1., .92, .52, .22, .01])
SH['flame'] = ([0, .14, .34, .58, .80, .93, 1], [.42, .88, 1., .70, .32, .12, .005]); SH['petal'] = ([0, .12, .36, .64, .84, .94, .985, 1], [.16, .42, .84, 1., .82, .56, .28, .02]); SH['leaf2'] = ([0, .10, .30, .52, .76, .92, 1], [.08, .50, .96, .96, .56, .18, .005]); SH['ray'] = ([0, .08, .5, 1], [.55, 1., .62, .01]); SH['wind'] = ([0, .12, .40, .75, 1], [.02, .55, 1., .60, .01]); K.SHAPES = dict(K.SHAPES, **SH)
gl = lambda a, c, d: ph(a, c, d); P_ = K.pal
P_('hoof', ['#10163a', '#3a4680', '#b9a98c', '#fff0cc'], rough=.45, glow=(0., .25)); P_('thorn', ['#d9d2c8', '#f6eedd', '#a9b4dc', '#3c4c98'], rough=.6); P_('horn', ['#7d7690', '#d9c7a4', '#f4e9d0', '#ffffff'], rings=13, rough=.5)
P_('mane', ['#080c2a', '#18225c', '#4154a4', '#a9b9ea'], rib='#8496d8', barbs=.25, rough=.75); P_('mane3', ['#080c2a', '#1a2560', '#4d60b0', '#c2cef0'], rib='#8fa0dc', barbs=.25, rough=.7); P_('mane2', ['#070a24', '#111848', '#243278', '#5264b4'], rib='#5a6cb8', barbs=.25, rough=.75); P_('legf', ['#090d2c', '#1b2866', '#5367b4', '#c3d0f4'], rib='#9fb0e6', barbs=.25, rough=.8); P_('manel', ['#4a3a5c', '#b9a08a', '#f3e2bd', '#fffaf0'], rib='#fff6de', barbs=.2, rough=.7, glow=(0., gl(.0, .10, .35)))
P_('ruff', ['#4a5aa0', '#c4d1ec', '#fffaf0'], rib='#e6d6a8', barbs=.18, rough=.66, glow=(0., gl(.06, .24, .36))); P_('ruff3', ['#1a245a', '#5a6cb0', '#c6d2ee', '#f6efe0'], rib='#d8c598', barbs=.22, rough=.66); P_('ruff2', ['#10163a', '#28336a', '#5b6cae', '#b8c5e4'], rib='#8fa0d0', barbs=.25, rough=.66); P_('beard', ['#3a4a90', '#9dabd8', '#f4efe6'], rough=.7); P_('plume', ['#c9b48e', '#f5ead0', '#ffffff'], rough=.7)
P_('lip', ['#fff0c0', '#ffc46a', '#c08a78', '#e9e2ee'], rough=.7, glow=(gl(.35, .75, 1.), gl(.0, .04, .12))); P_('lip2', ['#d8925a', '#5a3f6c', '#3c4c98', '#b9c6ee'], rib='#c9b8c8', barbs=.2, rough=.7, glow=(gl(.1, .25, .4), 0.)); P_('deep', ['#05071c'], rough=.9); P_('vein', MOON); P_('throat', ['#080c2a', '#1c2866', '#5a6ebc', '#ccd7f5'], rib='#93a4de', barbs=.2, rough=.75); P_('back', ['#0b1030', '#161f4e', '#2f3d80', '#6f80c0'], rib='#4a5ba6', rough=.6)
for nm_ in ('night', 'nsec'): P_(nm_, ['#0a0e2a'], rough=.62)
P_('cov', ['#0d1334', '#1c2658', '#46559a'], barbs=.3, rib='#7d8dc8', rim='#8c9dcc', rimw=.08, rough=.62); P_('cov2', ['#1c2658', '#4e5fa0', '#aebcdf'], barbs=.3, rib='#dfe4f2', rim='#e4e9f5', rimw=.08, rough=.62); P_('bone', ['#1c2658', '#33407a', '#1c2658'], rough=.65)
for i in range(6): P_(f'horn{i}', MOON); P_(f'str{i}', MOON)
# the twelve matters. Every one runs from its deep colour to its light
P_('fi1', ['#ffd76a', '#ff8a1e', '#f0400e', '#a01212'], glow=(gl(.45, .95, 1.1), gl(.12, .45, .8)), rough=.8); P_('fi2', ['#fff6cf', '#ffdc6a', '#ffa026', '#ff5a14'], glow=(gl(.5, 1., 1.15), gl(.3, .9, 1.1)), rough=.8)
P_('wa1', ['#0b3f86', '#1570bd', '#36b4e4', '#c8f6ff'], rough=.25); P_('wa2', ['#1c7cc8', '#5fd0f0', '#eafcff'], rough=.3, glow=(.1, gl(.15, .45, .7))); P_('foam', ['#d8f4ff', '#ffffff'], rough=.9, glow=gl(.05, .22, .4)); P_('drop', ['#1f8fd8', '#8be6fb'], rough=.2, glow=gl(.05, .28, .5))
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
P_('halo', ['#ffe9b0', '#fff3cf', '#ffd88a', '#c9a0ff'], rough=.7, glow=(gl(.5, 1.05, 1.25), gl(.4, .9, 1.1)))
foot('fcR', LG[3], 2.05)
P_('mote', ['#ffffff', '#dfe8ff', '#ffe6b0'], glow=gl(.5, 1., 1.2), rough=.8)
# ------------------------------------------------------------------ the face: dragon, stag and eagle, and none of them. A long keel, a brow like a wing, a jaw that has kept silent for ages
h, c, e = K.h, K._c, K._e; K.nz = .660; sl = lambda a, z, ra, rb, n, fl, k, bn='head': b.slab(bn, h(*a), h(*z), ra * H, rb * H, V(*n), fl, k * H)
e('head', (0, .022, -.070), (.128, .140, .200), .06); e('head', (0, .070, .070), (.094, .056, .150), .07); e('head', (.096, .040, .010), (.066, .060, .110), .06)                                     # skull, forehead
c('head', (0, .022, .100), (0, -.030, .490), .088, .026, .07)                                                                               # the muzzle, a deep wedge
sl((0, .100, .110), (0, .058, .330), .032, .026, (0, 1, .25), .60, .045); sl((0, .060, .330), (0, .018, .490), .023, .016, (0, .9, .45), .70, .028); sl((0, .018, .490), (0, -.036, .562), .017, .013, (0, .5, .8), .9, .030); sl((0, -.036, .560), (0, -.080, .560), .014, .0065, (0, 0, 1), .9, .016); sl((0, .108, .200), (0, .030, .470), .010, .008, (1, 0, 0), .7, .020)   # the keel from the brow to the tip, arched like an eagle's
c('head', (.038, -.050, .240), (.009, -.064, .520), .043, .014, .035)                                                                        # upper lip
c('head', (.032, .010, .395), (.0175, -.012, .505), .013, .0125, .018)                                                                        # the nostril's proud ridge
EO, ED = V(.122, .004, .200), unit(V(.64, .02, .77)); EU = unit(np.cross(V(0, 1, 0), ED)); EV = np.cross(ED, EU)
b.ell('head', h(*(EO - ED * .044)), V(.126, .080, .054) * H, .020 * H, np.stack([EU, EV, ED], 1))                                              # the eyeball under its skin, wide and set deep
BROW = [(.030, .052, .350), (.070, .056, .288), (.130, .068, .218), (.180, .084, .122), (.160, .088, .036), (.088, .078, -.080)]; BR_ = [.014, .024, .028, .017, .010, .006]
CHEEK = [(.050, -.046, .360), (.098, -.059, .270), (.146, -.068, .180), (.178, -.052, .050), (.186, -.020, -.090)]; CK_ = [.004, .017, .023, .016, .003]
for P_c, R_c, n_, bl_ in ((BROW, BR_, (-.25, 1, .35), (.018, .016, .016, .024, .034)), (CHEEK, CK_, (.8, .4, .1), (.040, .030, .022, .018))):   # the brow: it starts low on the keel, roofs the eye and runs out behind like a wing. The cheekbone, one clean stroke
    for i in range(len(P_c) - 1): sl(P_c[i], P_c[i + 1], R_c[i], R_c[i + 1], n_, .52, bl_[i])
b.cut('head', h(.128, -.120, .200), V(.030, .030, .100) * H, .034 * H, rot(-8, 14, 0))                                                         # the hollow under it
c('jaw', (.064, -.124, .000), (.016, -.122, .420), .050, .022, .035); c('jaw', (0, -.120, .02), (0, -.122, .440), .060, .023, .045); e('jaw', (0, -.126, .456), (.022, .024, .038), .022)   # a real jaw, no lip on it, only bone under scale
sl((.100, -.112, .010), (.062, -.152, .150), .032, .020, (.8, -.4, 0), .6, .03, 'jaw'); sl((0, -.142, .350), (0, -.172, .452), .015, .005, (1, 0, 0), .8, .02, 'jaw')     # its corner, and a small keel under the chin
b.cut('head', h(.0275, .004, .484), V(.0045, .0065, .028) * H, .004 * H, rot(32, 14, 26)); K.mouth(-.1144, .23, .62, .0048, .2, -6.); K.nos = []                      # slit nostrils, a clear mouth line
for i, (t_, l_, r_) in enumerate(((.18, .030, .0095), (.36, .040, .0115), (.54, .052, .0130), (.72, .066, .0135), (.90, .078, .0120))):  # the ridge over the eye is no brow: a row of short horn thorns, longer towards the back, as on an old lizard
    q_ = np.array([np.interp(t_, np.linspace(0, 1, len(BROW)), [p_[j_] for p_ in BROW]) for j_ in range(3)]); a_ = q_ + V(.004, .010, 0); d_ = unit(V(.34, .62, -.78)); K.hard2([h(*(a_ - d_ * .012)), h(*(a_ + d_ * l_ * .55)), h(*(a_ + d_ * l_ + V(0, -.004, -.006)))], [r_ * H, r_ * .66 * H, .0010 * H], 'thorn', 'head', n=5, seg=6, up=(0, 1, 0))
K.ear((.128, .040, -.120), (.350, .060, -.420), .056, face=(.45, .15, 1), flat=.32, inner=.64)
EYE = [(-1.10, -.52), (-.74, -.18), (-.20, .04), (.42, .15), (1.04, .17), (.94, -.10), (.56, -.40), (-.06, -.58), (-.72, -.62)]
if PHASE == 1: EYE = [(x, y if y < -.1 or abs(x) > 1 else y * .30 - .20) for x, y in EYE]  # heavy with sleep
K.decal(EO, ED, .097, EYE, 7, .008, dict(lash='#0a0f30', edge=.05))
import hero, colorsys
from eyes import alive
def ring_eye(x, y, shape, base=hero.eye_paint, lash='#070b20', edge=.10, **k):
    """A dark disc, round it one thin ring of all twelve colours, and round that the first gold there ever was."""
    ix, iy, R0 = .06, -.08, .53; c, e = base(x, y, shape, top=lash, low=lash, pupil=lash, lash=lash, slit=0, iris=(ix, iy, R0), edge=edge, glow=0., spark=0.); ins = smooth(.012, -.012, poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(x.shape) + .02); r = np.hypot(x - ix, y - iy); an = np.arctan2(y - iy, x - ix)
    lidv = ph(.45, 1., 1.25); ry = .5 + .25 * np.sin(an * 13 + .6) + .25 * np.sin(an * 29 + 2.); q = np.clip((r - .290) / (R0 - .290), 0, 1); C = mix(X('#0c1236'), X('#33479a'), smooth(.25, -.55, y)); G = ramp(['#fff3c8', '#f7c65a', '#b8741f', '#3a2350', '#121642'], np.clip(q ** (.8 + .7 * ry), 0, 1).ravel()).reshape(*x.shape, 3); iris = smooth(R0 + .012, R0 - .012, r); C = mix(C, G, iris)
    t = (np.pi / 2 - an) / (2 * np.pi) % 1 * 12; i = np.floor(t).astype(int) % 12; f = t - np.floor(t); P12 = np.array([mix(X(MAIN[z]), X(HOT[z]), .12) for z in CLS]); P12[11] = X('#6a5cff'); col = P12[i] * (1 - smooth(.75, 1., f))[..., None] + P12[(i + 1) % 12] * smooth(.75, 1., f)[..., None]; band = smooth(.050, .038, np.abs(r - .238)); C = mix(C, X('#04050f'), smooth(.300, .288, r)); C = mix(C, col, band)
    E = G * (iris * (1 - q) ** 1.5 * (r > .290) * .80 * lidv)[..., None] + col * (band * .85 * lidv)[..., None]; c, e = np.dstack([mix(c[..., :3], C, ins), c[..., 3:]]), E * ins[..., None]; return alive(c, e, x, y, iris=(ix, iy, R0), pupil=(.355, .355), calm=1, edge=edge, glow=ph(.55, 1.05, 1.25))
hero.eye_paint = ring_eye
K.freeze(); K.nline = catmull([rg(90, .40)] + NK[1:] + [K.hc], 60)
# ------------------------------------------------------------------ one feather, laid along the skin
def quill(p, d, n, L_, w, pal, bone, shape='cov', bend=-.10, side=0., fold=-.22, two=False, mirror=True, m=8, wave=0., tip=1.):
    d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); tt, ww = K.SHAPES[shape]; t = 1 - (1 - np.linspace(0, 1, m)) ** tip; W = PchipInterpolator(tt, ww)(t) * w; C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2 + wave * L_ * np.sin(t * 5.2) * t)[:, None]; T = unit3(np.gradient(C, axis=0)); Q = unit3(q - T * (T @ q)[:, None]); Nn = np.cross(Q, T); Nn = Nn * np.sign((Nn @ n).sum() + 1e-9); nc = 3 if pal in ('mane2', 'mane3', 'throat', 'legf', 'lip2', 'cov', 'cov2', 'nsec') or pal[:3] == 'ba_' else 5; x = np.linspace(-1, 1, nc); v, f, sv, xv = [], [], [], []   # what lies behind or below gets a simpler sheet
    for g in ((1, -1) if two else (1,)):
        o = len(v) * m
        for a in x: v.append(C + Q * (W * a)[:, None] + Nn * (fold * W * abs(a) ** 1.5 + g * .0035 * (1.02 - abs(a)))[:, None]); sv.append(t); xv.append(np.full(m, abs(a)))
        for i in range(nc - 1):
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
        L_ = (.52 + .040 * i) * (1 - .13 * a); L_ = L_ if a > .4 else min(L_, max(.14, (K.nline[j][1] - 2.44) * 1.10)); lay(K.nline[j], u_ * np.cos(a) + X_ * np.sin(a), -T * (1 - .55 * pt * (a > .4)) + V((.16 + .42 * pt) * min(a, 1.1), .05, -.26), L_, .070 + .002 * i, 'mane2' if a < .6 else 'mane3', 'chest' if t < .19 else 'neck' if t < .40 else 'neck1' if t < .66 else 'neck2', lerp(.10, .24, smooth(.15, .5, t)), bend=-.16, side=(-.10, .12, .0)[i % 3], shape='lockf', two=a > .9, m=7 if a < .6 else 6, wave=.045 * (1 if i % 2 else -1))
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
for i, t in enumerate((.10, .32, .54, .76, .97)):  # and down the back of the upper arm, so that it is dressed from behind too
    o = lerp(LG[0], LG[1], t)
    for x in ((-.55, .1, .75) if i % 2 == 0 else (-.25, .45)): lay(o, (x, 0, -1), (.06 * x, -1, -.20), .40 - .03 * i, .064, 'mane2' if i < 2 else 'mane', 'faR', .16, bend=-.05, m=6, shape='lockf')
for i in range(6):  # the upper arm from the front and outside
    t = lerp(.08, .93, i / 5); o = lerp(LG[0], LG[1], t)
    for a in ((-30, 12, 54, 96) if i % 2 == 0 else (-9, 33, 75, 117)): lay(o, (np.sin(np.radians(a)), 0, np.cos(np.radians(a))), (.05 * np.sin(np.radians(a)), -1, .02), lerp(.25, .18, i / 5), lerp(.052, .038, i / 5), 'legf', 'faR', .13, bend=-.06, m=5, shape='lockf')
for i in range(7):  # the forearm, down to the wrist
    t = lerp(.03, .92, i / 6); o = lerp(LG[1], LG[2], t)
    for a in ((-26, 14, 54, 94) if i % 2 == 0 else (-6, 34, 74)): lay(o, (np.sin(np.radians(a)), 0, np.cos(np.radians(a))), (.04 * np.sin(np.radians(a)), -1, .40), lerp(.170, .095, i / 6), lerp(.036, .021, i / 6), 'legf', 'fbR', .12, bend=-.06, m=5, shape='lockf')
for t, L_ in ((.02, .42), (.22, .36), (.42, .28), (.62, .20)):  # feathering behind the forearm
    o = lerp(LG[1], LG[2], t)
    for x, k in ((.18, 1.), (.75, .8)): lay(o, (x, 0, -1), (.10 + .2 * x, -.66, -.75), L_ * k, .046 * k ** .5, 'mane' if x < .5 else 'mane2', 'fbR', .22, bend=-.12, two=True, shape='lockf', m=6)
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
for i in range(7): s_ = lerp(.02, .30, i / 6); a = lerp(-68, -50, i / 6); quill(wat(s_) - fn * .03, wd(a), fn, lerp(.95, 1.75, (i / 6) ** .9), .190, 'nsec', wb_(s_), 'great', .05, -.16, -.10, two=True, m=10, tip=1.5)
for r_, (m, k, w, pal) in enumerate(((12, .44, .100, 'cov2'), (12, .27, .086, 'cov'))):
    for sg in (1, -1):
        for i in range(m): s_ = lerp(.02, .97, (i + .35 * r_) / (m - .5)); a = np.interp(s_, [0, .28, .34, .99], [-74, -52, -38, 78]); L_ = np.interp(s_, [0, .5, .8, 1], [.80, 1.24, 1.4, 1.05]) * k; quill(wat(s_) + fn * sg * (.026 + .020 * r_) + e2 * .03, wd(a) + fn * sg * .04, fn * sg, L_, w, pal, wb_(s_), bend=-.05, side=-.10 * sg, fold=-.12, m=5)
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
def f_water(F):  # one wave that rolls along the whole feather and never finishes breaking: no two places of it alike
    F.shaft(.60, .018); r = np.random.default_rng(23); u = np.linspace(0, 1, 26); wob = lambda q, a, b_: np.sin(q * 9.1 + a) * .5 + np.sin(q * 15.7 + b_) * .32 + np.sin(q * 27.3 + a * b_) * .18
    for x0, w, z, L1, a_, b_ in ((-.02, .200, .0, 1.05, .4, 2.1), (-.115, .085, .020, .90, 1.9, 4.4)):
        C = np.array([F.at(q * L1, x0 * wide(q) + .020 * wob(q, a_, b_), z + .022 * wob(q, b_, a_)) for q in u]); rib(C, 1.32 * w * PchipInterpolator([0, .1, .35, .7, .9, 1], [.35, .75, 1., .88, .48, .02])(u) * (1 + .20 * wob(u, b_, a_ + 1)), F.N, 'wa1', F.bn, .26)
    m, k = 30, 11; uu, s_ = np.linspace(.03, .97, m), np.linspace(0, 1, k); v, tt, xx = [], [], []
    for q in uu:  # the breaker: a sheet that climbs out of the water, bends over and falls back to the shaft
        g_ = np.clip(1 + .42 * wob(q, 3.1, .7), .4, 1.6); R_ = .108 * wide(q) ** .85 * np.interp(q, [0, .15, .45, .8, 1], [.35, .85, 1.12, .80, .25]) * g_; end = 128 + 74 * (.5 + .5 * wob(q, .9, 5.2)); cx = .115 * wide(q) + .016 * wob(q, 2.2, 1.3)
        for a in s_:
            if a < .28: x, z = lerp(-.13 * wide(q), cx, a / .28), .012 + .010 * a
            else: f_ = np.radians(lerp(-90, end, (a - .28) / .72)); k_ = R_ * (1 - .30 * ((a - .28) / .72) ** 2); x, z = cx + k_ * np.cos(f_), .015 + R_ + k_ * np.sin(f_) * .92
            v.append(F.at(q + .030 * a * (1 + wob(q, 4., 2.)), x, z)); tt.append(np.clip(.10 + .62 * a + .12 * q, 0, 1)); xx.append(a ** 1.3 * (1 + .16 * wob(q * 2.3, 1., 3.)))
    v = np.array(v); i_, j_ = [z.ravel() for z in np.meshgrid(np.arange(m - 1), np.arange(k - 1), indexing='ij')]; a = i_ * k + j_; f = np.concatenate([np.c_[a, a + 1, a + k], np.c_[a + 1, a + k + 1, a + k]]); nn = normals(v, f); v2 = np.vstack([v + nn * .003, v - nn * .003]); f2 = np.vstack([f, f[:, ::-1] + len(v)]); add(v2, f2, np.tile(tt, 2), np.clip(np.tile(xx, 2), 0, 1), 'wa1', F.bn)
    for q in np.sort(r.uniform(.08, .97, 15)): h_ = int(np.clip((q - .03) / .94 * (m - 1), 0, m - 1)); p = v[h_ * k + k - 1]; ball(p + F.N * r.uniform(-.01, .02) + F.T(q) * r.uniform(-.02, .02), r.uniform(.010, .030), 'foam', F.bn, (1.2, .8, 1), 5, 7)   # foam where it falls
    for n_ in range(9): q = r.uniform(.45, 1.10); ball(F.at(min(q, 1.08), r.uniform(-.14, .30) * wide(min(q, .95)) + .04, r.uniform(.05, .16)), r.uniform(.009, .026), 'drop', F.bn, (1, 1, 1), 5, 7, align(F.T(min(q, .97))), .5)
def rib(C, w, n, pal, bone, cup=.2, q_=5, th=.004):
    """a soft two-sided band along ready points C with half widths w, facing n"""
    m = len(C); T = unit3(np.gradient(C, axis=0)); n = np.tile(n, (m, 1)) if np.ndim(n) == 1 else n; nn = unit3(n - T * (T * n).sum(1)[:, None]); S_ = np.cross(T, nn); x = np.linspace(-1, 1, q_); P = C[:, None] + S_[:, None] * (w[:, None] * x)[..., None] - nn[:, None] * (cup * w[:, None] * x ** 2)[..., None]; o = nn[:, None] * (th * (1.05 - np.abs(x)))[None, :, None]; v = np.vstack([(P + o).reshape(-1, 3), (P - o).reshape(-1, 3)]); i, j = [z.ravel() for z in np.meshgrid(np.arange(m - 1), np.arange(q_ - 1), indexing='ij')]; a = i * q_ + j; f = np.concatenate([np.c_[a, a + q_, a + 1], np.c_[a + 1, a + q_, a + q_ + 1]]); z = v[f[len(f) // 4]]; f = f if np.cross(z[1] - z[0], z[2] - z[0]) @ nn[m // 2] > 0 else f[:, ::-1]; f = np.vstack([f, f[:, ::-1] + m * q_]); t = np.repeat(np.linspace(0, 1, m), q_); add(v, f, np.tile(t, 2), np.tile(np.abs(np.tile(x, m)), 2), pal, bone)
def curlw(F, u, sd, R_, pal='wa2', turns=1.25, w=.036):
    """one crest that leaves the shaft and rolls in on itself, a round spiral"""
    R_, w = R_ * 1.30, w * 1.35; t, q = F.T(u), F.Q(u) * sd; m = 17; a = np.linspace(0, 1, m); r = R_ * .42 * (1 - .78 * np.clip((a - .35) / .65, 0, 1)); th = np.clip((a - .30) / .70, 0, 1) * turns * 2 * pi; p0 = F.at(u, .02 * sd, .035); d = t * .62 + q * .78; d = unit(d); s_ = unit(t - d * (t @ d)); base = p0 + d * R_ * .95 + s_ * R_ * .42
    C = np.where((a < .30)[:, None], p0 + (d * R_ * .95) * (np.clip(a / .30, 0, 1))[:, None] + s_ * 0, base + (-s_ * np.cos(th)[:, None] + d * np.sin(th)[:, None]) * r[:, None]); C = gaussian1(C, 1.0); rib(C, w * PchipInterpolator([0, .15, .5, .85, 1], [.5, 1., .9, .55, .12])(a) * (R_ / .15) ** .5, F.N, pal, F.bn, .35, 5)
def gaussian1(C, s): from scipy.ndimage import gaussian_filter1d as g; o = g(C, s, axis=0, mode='nearest'); o[0], o[-1] = C[0], C[-1]; return o
def f_ice(F):  # grown crystals, one out of the other
    F.shaft(.55, .018); r = np.random.default_rng(5); shard(F.at(.16, 0, .02), F.C(.98) - F.C(.16), F.L * .84, .082, 'ic1', F.bn, 6, .3, .7, F.N, .12)
    for k in range(8):
        u = lerp(.04, .74, k / 7)
        for sd in (1, -1): a = np.radians(lerp(40, 24, k / 7) + r.uniform(-4, 4)); d = F.T(u) * np.cos(a) + F.Q(u) * sd * np.sin(a) + F.N * r.uniform(-.06, .14); shard(F.at(u, .02 * sd, .012 * (k % 3)), d, .46 * wide(u) * r.uniform(.84, 1.2), .054 * r.uniform(.8, 1.2), 'ic2' if (k + (sd > 0)) % 3 else 'ic1', F.bn, 6, r.uniform(0, 1), .7, F.N)
    for k in range(6): u = .70 + .055 * k; shard(F.at(u, (.13 if k % 2 else -.15) * wide(u), .05), F.T(u) + F.Q(u) * (.3 if k % 2 else -.3), .10 - .008 * k, .016, 'ic2', F.bn, 5, k, .8, F.N)
def f_earth(F):  # old stone that floats in the order of a feather: boulders at the root, slabs, then splinters and grains, and through all of them runs the same fire
    F.shaft(.95, .030); r = np.random.default_rng(8); u = .10; k = 0
    while u < .93:
        q_ = (1 - u) ** 1.15; big = lerp(.16, 1.72, q_) * np.interp(u, [.08, .22], [.72, 1.])
        for sd in (1, -1):
            g_ = r.uniform(.78, 1.18); a = np.radians(lerp(30, 52, q_) + r.uniform(-6, 6)); u1 = u + r.uniform(-.012, .018); d = unit(F.T(u1) * np.cos(a) + F.Q(u1) * sd * np.sin(a)); L_ = .47 * big ** .92 * g_; w = .150 * big ** .95 * r.uniform(.85, 1.25); s_ = unit(np.cross(F.N, d)); c = F.at(u1, .030 * sd + .01 * sd * big, .01 + r.uniform(0, .035)) + d * L_ * .54; m = 13; x = r.uniform(-.8, .8, (m, 3)); x = np.vstack([x, [[-1, -.55, .2], [-1, .5, -.2], [1, -.22, .1], [.96, .24, -.1], [.45, .78, .1], [.45, -.78, .1], [-.55, .95, .1], [-.55, -.95, .1], [-.1, .3, 1], [-.4, -.35, .9], [0, 0, -1]]]); solid(c + d * (x[:, :1] * L_ * .47) + s_ * (x[:, 1:2] * w * (1 - .22 * x[:, :1])) + F.N * (x[:, 2:] * .060 * big ** .5), 'st2' if k % 5 == 1 and sd > 0 else 'st1', F.bn)
        u += .135 * big ** .95 * r.uniform(.88, 1.1); k += 1
    for k in range(9): u = .55 + .062 * k; x = unit3(r.normal(size=(8, 3))) * V(1.2, .9, .7); solid(F.at(u, r.uniform(.12, .24) * (1 if k % 2 else -1) * (1.5 - u), .03) + x * r.uniform(.010, .030) * (1.5 - u), 'st1', F.bn)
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
        for sd in (1, -1): F.barb(u + .02 * sd, sd, lerp(58, 34, k / 9), .50 * wide(u) * r.uniform(.9, 1.12), .094 * wide(u) ** .6, 'sk3', 'lockf', .42, .05, .012 * (k % 2), .03, 8, 0., -.35)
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
        for sd in (1, -1): F.barb(u + .02 * sd, sd, lerp(40, 22, k / 10), .56 * wide(u) * r.uniform(.84, 1.14), .088 * wide(u) ** .5, 'da1', 'flame', -.30, .05, .010 * (k % 3), .12 * (1 if k % 2 else -1), 8)
    for sd, a, L_, w in ((1, 9, .46, .066), (-1, 6, .54, .074), (1, 24, .32, .046)): F.barb(.82, sd, a, L_, w, 'da1', 'flame', -.20, .05, .0, .10, 10)
    moon(F.at(.46, 0, .090), F.N, F.T(.46), .165, 'da2', F.bn)
    for k, (u, x) in enumerate(((.22, .06), (.30, -.10), (.45, .01), (.62, .10), (.70, -.07), (.80, .05), (.90, -.03), (.14, -.05))): star(F.at(u, x, .080), F.N, (.030, .046, .026)[k % 3], 'da2', F.bn, 8, .16)
FEATHERS = [Fe(i) for i in range(12)]
for F in FEATHERS:
    for k in range(5):
        u = lerp(-.02, .20, k / 4)
        for sd in (1, -1): F.barb(u, sd, lerp(30, 40, k / 4), lerp(.30, .44, k / 4), lerp(.060, .078, k / 4), 'ba_' + F.cl, 'lockf', .16, -.05, .055 - .012 * k, 0, 7)
for F, g_ in zip(FEATHERS, (f_fire, f_water, f_ice, f_earth, f_leaf, f_magic, f_sky, f_elec, f_fairy, f_poison, f_light, f_dark)): g_(F)
# ------------------------------------------------------------------ the twelve streams: only paths here. The light itself shines through the feathers (see veins)
VC, VK, VU = [], [], []
for j in range(6):
    sa = np.linspace(.05, FS[j] - .01, 40); on_arm = np.array([wat(s_) + unit(np.cross(fn, unit(wat(s_ + .02) - wat(s_ - .02)))) * (lerp(.070 - .028 * j, .024 - .010 * j, s_) + .020 * np.sin(s_ * 13 + 1.9 * j)) for s_ in sa]); e_ = wat(FS[j]) + wd(FA[j]) * V(.10, .22, .34)[:, None]
    C = catmull(np.vstack([on_arm[::5], e_]), 260); VC.append(C[:, :2]); VK.append(np.full(260, j)); VU.append(np.linspace(0, 1, 260))
VT, VK, VU = cKDTree(np.vstack(VC)), np.concatenate(VK), np.concatenate(VU)
def veins(P):
    """light on its way from the ring to the twelve, seen through feathers and skin: how much, and which colour"""
    d, i = VT.query(np.c_[np.abs(P[:, 0]), P[:, 1]], workers=2); k, u = VK[i], VU[i]; r_ = P[:, 0] > 0; Rc, Lc = (np.array([mix(X(MAIN[z]), X(HOT[z]), .35) for z in q]) for q in (CLS[:6], CLS[6:])); c = mix(np.tile(X('#fff0c8'), (len(P), 1)), np.where(r_[:, None], Rc[k], Lc[k]), smooth(.05, .40, u)); br = smooth(.18, .95, .5 + .5 * np.sin(u * 15 + 2.3 * k + 1.1 * r_))
    return (.80 * np.exp(-(d / .0042) ** 2) + .34 * np.exp(-(d / .019) ** 2)) * smooth(0, .16, u) * smooth(1., .90, u) * br, c
# ------------------------------------------------------------------ the empty place: no glass and no ball, an opening. Straight walls that lose the light, and far behind them the very first night
B('ring', 'chest', C0)
for q in range(3): B(f'ring{q}', 'ring', C0)
for F in FEATHERS: B(f'tip{F.i}', F.bn, F.C(1.))
q_ = np.linspace(0, 2 * pi, 49)[:-1]; WELL = np.array([(.404, .00), (.401, -.07), (.388, -.16), (.362, -.26), (.312, -.345), (.215, -.395), (.10, -.412), (.0, -.415)]); m = len(WELL); v = np.concatenate([C0 + (X_ * np.cos(q_)[:, None] + U_ * np.sin(q_)[:, None]) * r_ + F_ * d_ for r_, d_ in WELL]); f = np.array([z for i in range(m - 1) for j in range(48) for z in ([i * 48 + j, i * 48 + (j + 1) % 48, (i + 1) * 48 + j], [i * 48 + (j + 1) % 48, (i + 1) * 48 + (j + 1) % 48, (i + 1) * 48 + j])]); t_ = v[f[0]]; f = f if np.cross(t_[1] - t_[0], t_[2] - t_[0]) @ (C0 - F_ * .2 - t_.mean(0)) > 0 else f[:, ::-1]; f = f[np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1) > 1e-9]; add(v, f, np.zeros(len(v)), np.zeros(len(v)), 'deep', 'ring0')
# ------------------------------------------------------------------ the end of the tail: it opens into a small ring of light that never closed
TE = unit(TP[-1] - TP[-2]); RT_ = .205; Tn = unit(np.cross(TE, unit(np.cross(X_, TE))) + V(0, .10, .10)); Tu = unit(np.cross(Tn, TE)); TC = TP[-1] + TE * (RT_ - .01); TC = TP[-1] + Tu * RT_; arc = lambda a, r=RT_: TC - Tu * np.cos(a)[..., None] * r + TE * np.sin(a)[..., None] * r; tn_ = f'tail{NT-1}'
a = np.linspace(-.10, np.radians(268), 44); line(arc(a), np.interp(np.linspace(0, 1, 44), [0, .10, .5, .85, 1], [.031, .034, .029, .017, .002]), 'halo', tn_, 8)
for a_, r_, R_ in ((283, .205, .040), (300, .211, .031), (315, .203, .024), (328, .209, .017)): star(arc(np.radians(a_), r_), Tn, R_, 'halo', tn_, 8, .24)
# ------------------------------------------------------------------ how large he is: small stars and dust that drift round him, as round a mountain
r = np.random.default_rng(31)
for q in range(6):
    a = q / 6 * 2 * pi + .95; c = V(np.sin(a) * 1.75, (1.1, 3.3, 2.2, 4.1, 1.7, 2.9)[q], np.cos(a) * 1.75 + .10); B(f'orb{q}', 'chest', c)
    for k in range(3): star(c + r.uniform(-1, 1, 3) * V(.55, .62, .55), unit(V(np.sin(a), .15, np.cos(a))), (.050, .030, .020)[k], 'mote', f'orb{q}', 8, .20)
    for k in range(14): p = c + r.uniform(-1, 1, 3) * V(.70, .85, .70); R_ = r.uniform(.0045, .0105); v = np.array([[1, 0, 0], [-1, 0, 0], [0, 1.3, 0], [0, -1.3, 0], [0, 0, 1], [0, 0, -1]]) * R_ + p; add(v, np.array([[2, 4, 0], [2, 0, 5], [2, 5, 1], [2, 1, 4], [3, 0, 4], [3, 5, 0], [3, 1, 5], [3, 4, 1]]), np.full(6, r.uniform(0, 1)), np.zeros(6), 'mote', f'orb{q}')
# ------------------------------------------------------------------ paint
base_pal = K._pal
def nebula(P, f=1.5, teal=.40):
    """the sky before the first day: deep blue, a slow violet river, a breath of rose and teal, small stars"""
    a, b_, d = noise3(P + 3.1, f, 4), noise3(P * V(1, 1, 1) + 9.7, f * 1.7, 4), noise3(P + 21., f * 6, 3); c = ramp(['#070a22', '#0d1336', '#1b1f5c', '#3a2c86'], np.clip((a - .36) * 2.6, 0, 1)); riv = np.exp(-((b_ - .5) / .055) ** 2) * smooth(.42, .62, a); c = mix(c, X('#7a4fc0'), riv * .55); c = mix(c, X('#d58ac8'), riv ** 3 * .45 * smooth(.45, .6, d)); c = mix(c, X('#2f7fa8'), smooth(.60, .76, b_) * teal); em = c * (.10 + .55 * riv)[:, None]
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
    if nm == 'deep':  # the first night: the walls lose the light, the middle is nearly black, and far away stars turn round one still point
        r, a, d = rc(P); a = np.radians(a); n1 = noise3(np.c_[np.cos(a) * r * 6, np.sin(a) * r * 6, d * 5 + 2.], 1., 4); dp = np.clip(-d / .40, 0, 1); c = ramp(['#3a2347', '#181746', '#0a0c30', '#040516', '#010208'], np.clip(.95 * dp ** .8 + .45 * smooth(.30, .0, r) * dp, 0, 1)); riv = np.exp(-((n1 - .5) / .06) ** 2) * smooth(.06, .30, r) * smooth(.10, .45, dp); c = mix(c, X('#3b2f8f'), riv * .42); em = c * (.35 + .5 * riv)[:, None]
        g = np.random.default_rng(21); li_ = np.zeros(len(P)); cc_ = np.zeros((len(P), 3)); T12 = [X(HOT[q]) for q in CLS]
        for k in range(120): r0_, a0_, w_, l_, b_ = .37 * g.uniform(.03, 1) ** .60, g.uniform(0, 2 * pi), g.uniform(.0009, .0019), g.uniform(.08, .60), g.uniform(.25, .85); b_ *= lerp(.45, 1., r0_ / .37); da = (a - a0_) % (2 * pi); m_ = np.exp(-((r - r0_) / w_) ** 2) * np.where(da < l_, (da / l_) ** 1.6, 0.) * b_ * (dp > .55); on = m_ > li_; li_[on] = m_[on]; cc_[on] = mix(T12[k % 12], X('#dfe6ff'), .6)
        li_ = li_ * .85; pole = np.exp(-(r / .0065) ** 2) * (dp > .5); c = mix(c, cc_, li_); c = mix(c, X('#fff6da'), pole * .8); return c, np.zeros(len(t)), np.full(len(t), 1.), em * ph(.5, .9, 1.1) + cc_ * (li_ * ph(.35, .65, .9))[:, None] + X('#fff1c8') * (pole * ph(.3, .6, .9))[:, None]
    if nm == 'halo': c = ramp(['#ffc766', '#fff1c9', '#ffe2a0', '#d9b8ff'], t); return c, np.zeros(len(t)), np.full(len(t), .7), c * ph(.45, 1.05, 1.25)
    if nm in ('night', 'nsec'):
        c, em = nebula(P); w = PchipInterpolator(*K.SHAPES['great'])(t); ed = smooth(.86, .97, x) * smooth(.03, .15, t); rb = np.exp(-(x / .035) ** 2) * smooth(.97, .6, t); bar = .5 + .5 * np.sin((t - x * .22) * 6.283 * 34); c = c * (1 - .20 * bar)[:, None]; c = mix(c, X('#9fb2ee'), ed * .75 + rb * .35 + smooth(.90, 1., t) * .5); return c, .0008 * bar + .001 * rb, np.full(len(t), .62), em * (1 - ed)[:, None] + X('#8fa4f0') * (ed * ph(.05, .20, .5))[:, None]
    if nm == 'da1':
        g = noise3(P, 9., 3) - .5; e_ = smooth(.45, .98, x + .5 * g) * smooth(.02, .2, t); c = mix(ramp(['#02020a', '#0a0822', '#1c1250', '#3a22a0'], np.clip(t + .5 * g, 0, 1)), X('#8a5cff'), e_ * .85); return c, np.zeros(len(t)), np.full(len(t), .85), X('#7a4cff') * (e_ * ph(.12, .55, .95))[:, None] + X('#b9aaff') * (smooth(.8, 1., t) * ph(.05, .3, .6))[:, None]
    if nm in ('wa1', 'wa2'):
        c, hm, ro, em = base_pal(p, t, x, P, N, wob); w = np.abs(np.sin(x * 7 - t * 26 + 3 * noise3(P, 6., 2))); li_ = smooth(.22, .04, w) * .8; foam = smooth(.72, .93, x + .35 * (noise3(P, 34., 3) - .5)); c = mix(c, X('#a6ecff'), li_ * .55); c = mix(c, X('#ffffff'), foam * .92); return c, .002 * foam, ro, em + X('#7fdcff') * (li_ * ph(.03, .20, .45))[:, None] + X('#dff6ff') * (foam * ph(.05, .22, .45))[:, None]
    if nm in ('st1', 'st2'):
        c, hm, ro, em = base_pal(p, t, x, P, N, wob); la_ = np.clip(.5 + .42 * np.sin(N @ V(11, 7, 17)) + .22 * np.sin(P @ V(9, 40, 13)), 0, 1); c = mix(ramp(['#3a3142', '#6d5a62', '#a98a78', '#ecd3a6'], np.clip(.15 + .7 * la_ + .5 * (noise3(P, 24., 3) - .5), 0, 1)), c, .75 * smooth(.2, .7, N[:, 1] + .4) if nm == 'st2' else 0.); _, i_, e_ = cracks(P, .27, 4, .30); k = smooth(.060, .018, e_) * smooth(.22, .40, noise3(P + 5, 4., 2)); hal = smooth(.17, .04, e_) * smooth(.22, .40, noise3(P + 5, 4., 2)); c = mix(c * (.85 + .3 * i_)[:, None], X('#ffc45a'), k); return c, -.004 * k, ro, X('#ffa030') * (k * ph(.35, 1.05, 1.3))[:, None] + X('#e8561a') * (hal * ph(.05, .20, .32))[:, None]
    if nm == 'sk1': g = noise3(P, 14., 3); up_ = .5 + .5 * N[:, 1]; c = ramp(['#6f9be0', '#c3dcfa', '#ffffff'], np.clip(.15 + .75 * up_ + .5 * (g - .5), 0, 1)); return c, .004 * g, np.full(len(t), .95), c * ph(.05, .14, .32)
    if nm in ('ic1', 'ic2'): c, hm, ro, em = base_pal(p, t, x, P, N, wob); g = noise3(P, 20., 3); fl = np.abs(N @ unit(V(.4, .7, .6))); c = mix(c, X('#ffffff'), smooth(.80, .98, fl) * .7) * (1 + .25 * (g - .5))[:, None]; return c, hm, ro, em + c * (smooth(.7, .98, fl) * ph(.05, .20, .35))[:, None]
    if PHASE == 3 and nm in ('beard', 'ruff'): c, hm, ro, em = base_pal(p, t, x, P, N, wob); return mix(c, X('#fff6e0'), .30 * t), hm, ro, em + X('#ffe9bd') * (.20 * smooth(.25, 1., t))[:, None]
    return base_pal(p, t, x, P, N, wob)
LIT = ('cov', 'cov2', 'mane', 'mane2', 'lip2', 'bone')
FINE = ('mane', 'mane2', 'mane3', 'throat', 'legf', 'ruff', 'ruff2', 'ruff3', 'cov', 'cov2', 'lip2', 'night', 'nsec')
def lit_pal(p, t, x, P, N, wob=0.):  # fine barbs, and the streams shine through whatever lies over them
    c, hm, ro, em = my_pal(p, t, x, P, N, wob); nm = next(q for q, z in K.pals.items() if z is p)
    if nm in FINE: q = (t - x * .26) * 62; b_ = .5 + .5 * np.sin(q * 6.283); sp = smooth(.92, .985, noise3(np.c_[np.floor(q / 6.5 + 0 * x) * 3.7, 0 * t, P[:, 0] * 2 + P[:, 1] * 3], 1.3, 2) * 1.9) * smooth(.15, .8, x); c = c * (1 - .13 * b_ - .30 * sp)[:, None]; hm = hm - .0007 * b_
    if nm in LIT: a, col = veins(P); a = a * (P[:, 1] > 1.7); c, em = mix(c, col, a * .55), em + col * (a * ph(.30, .85, 1.1))[:, None]
    return c, hm, ro, em
K._pal = lit_pal
def m_rim(A_, N, q, P): r, a, d = rc(P); k = smooth(.500, .392, r); g = smooth(-.085, .045, d); c = ramp(['#c8641c', '#ffab3c', '#ffe08e', '#fffbe8'], k); dk = ramp(['#07061c', '#1d1238', '#7a3a2c', '#e89a44'], g); return smooth(.470, .425, r + .012 * (noise3(P, 12., 2) - .5)) * (np.abs(d) < .34), mix(dk, c, g ** 1.6), ph(.30, .85, 1.15) * g ** 1.3   # the light sits on the edge only, the walls lose it at once
def m_dish(A_, N, q, P): r, a, d = rc(P); w = noise3(P, 9., 2) - .5; k = smooth(.60, .47, r); return smooth(.650, .585, r + .02 * w) * (np.abs(d) < .30) * (d > -.02), mix(np.tile(X('#0b1030'), (len(P), 1)), X('#5a3040'), k ** 3 * .8), 0.
def tailt(P): return (-.98 - P[:, 2]) / TL
def m_night(A_, N, q, P):  # the sky before the first day: nape, back of the ring, shoulders behind, the whole tail
    r, a, d = rc(P); w = noise3(P, 3., 3) - .5; hd = np.linalg.norm(P - K.hc, axis=1) / H; bk = smooth(-.15, .30, -N[:, 2] + .5 * w) * (P[:, 2] < .1) * (P[:, 1] > .9) * (hd > .5); tl_ = smooth(-.45, .05, N[:, 1] + .4 * w) * (P[:, 2] < -.30) * (P[:, 1] < 1.15); hh_ = smooth(.02, .16, -q[:, 2] + .10 * w) * (hd < .62); c, em = nebula(P); K.sky_em = em; return np.maximum.reduce([bk, tl_, hh_]), c, .55 * em.max(1) / np.maximum(c.max(1), 1e-3)
def m_leg(A_, N, q, P):  # outside dusk-blue skin, inside the night shines through, as light does through an ear
    c, em = nebula(P, 2.2, .08); w = noise3(P, 5., 3) - .5; inn = smooth(.02, -.62, N[:, 0] * np.sign(P[:, 0]) + .5 * w) * smooth(.10, .30, P[:, 1]); sk = ramp(['#0d1338', '#22306f', '#4f61a8', '#9caddd'], np.clip(.40 + .30 * N[:, 2] + .16 * N[:, 1] + .9 * w - .22 * smooth(.5, .1, P[:, 1]), 0, 1)); em = em * (inn * 1.7)[:, None] + X('#5a4ae0') * (inn * .10)[:, None]; c = mix(sk, c, inn); return smooth(2.15, 1.60, P[:, 1] + .16 * w) * (P[:, 2] > -.40) * (np.abs(P[:, 0]) > .38), c, .8 * em.max(1) / np.maximum(c.max(1), 1e-3)
def m_tip(A_, N, q, P): k = smooth(.945, 1., tailt(P)); return k, ramp(['#3a4a9a', '#c98a6a', '#ffe9b0'], k), ph(.25, .7, .9)
def flow(p, n_):
    d = np.zeros_like(p); d[:] = V(0, -1., -.25); z = p[:, 2] < -.45; d[z] = V(0, 0, -1.); r, a, dd = rc(p); m = (r < .85) & (p[:, 1] > 1.) & (p[:, 1] < 2.5); d[m] = (p[m] - C0) + V(0, 0, -.12); return unit3(d)
def m_bands(A_, N, q, P):  # broad soft bands under the waist and tail, as on a serpent
    z = P[:, 2]; un = smooth(.45, .70, -N[:, 1]) * (z < -.25) * (P[:, 1] < 1.15); w = np.interp(-z, [.2, 1., 4., 6.3], [0, 7, 34, 62]); f_ = w - np.floor(w); return un * smooth(.16, .04, np.minimum(f_, 1 - f_)) * .55, X('#8794bd'), 0.
def under(A_, N): return smooth(.35, .75, -N[:, 1]) * (A_[:, 2] < -.2)
marks = [m_night, m_leg, m_bands, m_tip, m_dish, m_rim]
def on_face(pts): o = [K.hit(h(0, y * .5, z), V(x, y * .5, 0), .5)[0] for x, y, z in pts]; return [tuple((q - K.hc) / H) for q in o]
def m_brow(A_, N, q, P):  # one ring on the forehead, whole, as the first one was: the mark it later gave to every circle keeper
    x, z = q[:, 0], (q[:, 2] - .138) * .92; r = np.hypot(x, z); g_ = np.abs(np.degrees(np.arctan2(x, -z))); a = smooth(.0050, .0034, np.abs(r - .034)) * (q[:, 1] > .03); return a, X('#d8902e'), ph(.10, .55, .9)
def m_thread(A_, N, q, P):  # a gold thread from the ring down the bridge
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; a = smooth(.0040, .0024, x * (1 + 1.2 * smooth(.20, .50, z))) * smooth(.188, .200, z) * smooth(.50, .38, z) * (y > -.02); return a, X('#d8902e'), ph(.05, .35, .7)
def m_hollow(A_, N, q, P):  # the hollow round the eye and the end of the nose are night, softly
    e_ = np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.126, -.002, .200)) / V(.098, .058, .110), axis=1); return smooth(1.12, .62, e_) * .94, X('#0a0f30'), 0.
def near(q, pts, rad, soft=.35): C = catmull([V(*p) for p in pts], 120); R_ = np.interp(np.linspace(0, 1, 120), np.linspace(0, 1, len(rad)), rad); d, j = cKDTree(C).query(np.c_[np.abs(q[:, 0]), q[:, 1:]], workers=2); return smooth(1 + soft, 1., d / R_[j])
def m_face(A_, N, q, P):  # the face itself is evening: deep at the eye and the lip, paler towards nose and cheek, with the first stars on it
    hd = np.linalg.norm(q - V(0, -.01, .22), axis=1); ax = np.abs(q[:, 0]); on = smooth(-.14, -.02, q[:, 2]) * (hd < .62); lum = np.clip(.42 + .30 * N[:, 1] + .55 * smooth(.30, .55, q[:, 2]) - .35 * smooth(.05, -.02, q[:, 1] + .085) + .30 * (noise3(P, 6., 3) - .5), 0, 1); c = ramp(['#141b4c', '#2a3880', '#5a6dbc', '#a4b2e4'], lum); nos = np.exp(-(np.linalg.norm((np.c_[ax, q[:, 1:]] - V(.0275, .004, .484)) / V(.013, .012, .034), axis=1)) ** 2); lip = np.exp(-((q[:, 1] + .1144 - .105 * (q[:, 2] - .425)) / .006) ** 2) * smooth(.21, .28, q[:, 2]); return on, mix(c, X('#0c1138'), np.maximum(nos, lip) * .9), 0.
def m_moon(A_, N, q, P):  # and over it lies a mask of moonstone: the keel, the two brows, the cheekbones, the chin
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; w = np.interp(z, [-.10, .02, .12, .22, .32, .44, .53, .60], [.10, .092, .066, .034, .020, .016, .018, .026]); keel = smooth(.008, -.006, x - w) * smooth(-.105, -.080, y + .055 * smooth(.52, .40, z)) * (z > -.12); chin = smooth(-.119, -.128, y - .105 * (z - .425)) * smooth(.24, .44, z); a = np.maximum.reduce([keel, near(q, BROW, [.020, .030, .034, .025, .010, .001]), near(q, CHEEK, [.001, .022, .035, .030, .018], .25), chin * .9]); c = mix(np.tile(X('#f6eedd'), (len(P), 1)), X('#c5cfee'), np.clip(.45 - .7 * N[:, 1] + .9 * (noise3(P, 7., 3) - .5), 0, 1)); return a, c, ph(.05, .15, .24)
def m_tear(pts, w): f = K.m_line('#9fb6ff', pts, w, glow=ph(.05, .30, .6), head=True); return f
FLK = [(-.030, .262, .0060), (-.021, .298, .0072), (-.016, .336, .0064), (-.016, .374, .0054), (-.021, .409, .0044), (-.030, .440, .0034)]
def m_fleck(A_, N, q, P):  # a few tiny stars in one curve under the eye, where a tear would run
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; o = np.zeros(len(q))
    for cy, cz, r_ in FLK: dy, dz = np.abs(y - cy), np.abs(z - cz); o = np.maximum(o, np.maximum(smooth(r_ * .55, r_ * .25, np.hypot(dy, dz)), smooth(1.1, .2, (dy / (r_ * 1.5)) ** .55 + (dz / (r_ * 1.5)) ** .55)))
    return o * (x > .02), X('#eef2ff'), ph(.1, .6, 1.)
marks += [m_face, m_hollow, m_moon, m_fleck, m_thread, m_brow]
K.coat(PEARL, MOON, IVORY, tex='slick', size=.050, relief=.6, under=under, marks=marks, tone=.10, gap=.22, mouthc='#4a3f66', rough=.6)
base_skin, base_map = K._skin, K.furmap
def keep_map(P): K.lastmap = base_map(P); return K.lastmap
def my_skin(P, N):
    c, hm, ro, em = base_skin(P, N); bare = 1 - K.lastmap['on']; hd = np.linalg.norm((P - K.hc) / H - V(0, 0, .15), axis=1); r, a, d = rc(P); dish = smooth(.62, .56, r) * (d > 0); ax = np.abs(P[:, 0]) / H; hy = (P[:, 1] - K.hc[1]) / H; hz = (P[:, 2] - K.hc[2]) / H; fine = smooth(.060, .100, ax) * smooth(.36, .27, hz) * (1 - np.exp(-(np.linalg.norm((np.c_[ax, hy, hz] - V(.118, .03, .222)) / V(.05, .075, .11), axis=1)) ** 4)); fade = bare * np.maximum(smooth(.30, .55, hd), .85 * fine * (hd < .6)) * (1 - dish) * smooth(.35, .75, np.where(P[:, 2] > -.4, P[:, 1], 9.)) * (1 - np.clip(em.max(1) * 3, 0, 1))
    leg = smooth(.40, .46, np.abs(P[:, 0])) * (P[:, 1] < 1.75) * (P[:, 2] > -.45) * (1 - dish); fade = np.where(leg > .5, bare * smooth(.06, .14, P[:, 1]), fade)
    size = lambda p: np.where(np.linalg.norm((p - K.hc) / H - V(0, 0, .15), axis=1) < .50, .021, np.where(p[:, 1] > 2.45, .030, np.where(p[:, 2] < -.6, .055, np.where((np.abs(p[:, 0]) > .40) & (p[:, 1] < 1.6), .027, .040)))); hh, rr, ee = plates(K, P, N, size, lambda p, n_: np.ones(len(p)), flow, .036, 1.7, .22, 3); k_ = fade * (1 + 1.1 * leg); c = c * (1 + .13 * (rr - .5) * k_)[:, None] * (1 - .19 * ee * np.minimum(k_, 1.6))[:, None]
    bar_ = leg * smooth(.25, .55, N[:, 2]) * smooth(.24, .30, P[:, 1]) * smooth(.70, .64, P[:, 1]); y_ = P[:, 1] / .043; y_ = y_ - np.floor(y_); sc = smooth(0, .22, y_) * smooth(1., .90, y_); hm = hm * (1 - bar_) + bar_ * .0042 * sc; hh = hh * (1 - bar_); c = c * (1 - .34 * bar_ * (1 - sc))[:, None]   # broad shields on the shin, as on an eagle
    return c, hm + hh * k_, np.maximum(ro, .62 + .26 * leg), em
K.furmap, K._skin = keep_map, my_skin
K.shade = (.50, .50, .78); K.alive = .10
# ------------------------------------------------------------------ soft light: one sheet of see-through pictures (an aura behind each power, the glow of the ring, light under the feet)
AU = []; CELL = dict({c_: (i * 64, 0, i * 64 + 64, 512) for i, c_ in enumerate(CLS)}, rip=(768, 0, 1024, 256), sun=(768, 256, 1024, 512), sta=(0, 512, 512, 1024), stb=(512, 512, 1024, 1024))
def paper(name, P, n, bone):
    x0, y0, x1, y1 = CELL[name]; m, k = P.shape[:2]; i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(k - 1), indexing='ij')]; a = i * k + j; f = np.concatenate([np.c_[a, a + k, a + 1], np.c_[a + 1, a + k, a + k + 1]]); v = P.reshape(-1, 3); g = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if g @ n > 0 else f[:, ::-1]; s_, t_ = np.meshgrid(np.linspace(0, 1, k), np.linspace(0, 1, m)); AU.append((v, np.tile(unit(V(*n)), (len(v), 1)), np.c_[(x0 + 1 + s_.ravel() * (x1 - x0 - 2)) / 1024, (y0 + 1 + t_.ravel() * (y1 - y0 - 2)) / 1024], f, bone))
for F in FEATHERS: u = np.linspace(-.02, 1.10, 9); x = np.linspace(-1, 1, 3); paper(F.cl, np.array([[F.at(a, b_ * .46 * wide(a), -.035) for b_ in x] for a in u]), F.N, F.bn)
g_ = np.linspace(-1, 1, 5)
for nm_, d_, R_, bn_ in (('sta', -.075, .385, 'ring1'), ('stb', -.215, .365, 'ring2')): paper(nm_, np.array([[C0 + (X_ * a + U_ * b_) * R_ + F_ * d_ for a in g_[::2]] for b_ in g_[::2]]), F_, bn_)
paper('sun', np.array([[TC + (TE * a + Tu * b_) * RT_ * 2. for a in g_[::2]] for b_ in g_[::2]]), Tn, tn_)
paper('sun', np.array([[C0 + (X_ * a + U_ * b_) * .80 + F_ * .060 for a in g_] for b_ in g_]), F_, 'chest')
for s_ in (1, -1):  # light under each foot goes with the foot: on the ground it is a ring round the paw, lifted it hangs under the claws
    paper('rip', np.array([[V(LG[3][0] * s_ + a * .50, .012, .22 + b_ * .50) for a in g_[::2]] for b_ in g_[::2]]), V(0, 1, 0), 'fcR' if s_ > 0 else 'fcL')
    if PHASE > 1: hoop(V(LG[3][0] * s_, .016, .22), (0, 1, 0), .47, .0125, 'halo', 'fcR' if s_ > 0 else 'fcL', 32)
def aura(bn, bi, one, S):
    Z = np.zeros((1024, 1024, 4)); img_ = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); E_ = np.zeros((1024, 1024, 3)); y, x = np.mgrid[0:512, 0:64]; u, s_ = y / 511, (x + .5) / 32 - 1
    for i, c_ in enumerate(CLS): a = np.exp(-(s_ / .42) ** 2) * smooth(0, .10, u) * smooth(1., .55, u) * smooth(1., .75, np.abs(s_)); hot = mix(X(DEEP[c_] if c_ == 'dark' else MAIN[c_]), X(HOT[c_]), np.exp(-(s_ / .22) ** 2) * .5); Z[:512, i * 64:i * 64 + 64] = np.dstack([hot, a * ph(.16, .46, .66)]); E_[:512, i * 64:i * 64 + 64] = hot * ph(.3, .75, 1.)
    y, x = np.mgrid[0:256, 0:256]; r = np.hypot((x + .5) / 128 - 1, (y + .5) / 128 - 1); an = np.arctan2(y - 127.5, x - 127.5); q = r * .80; a = np.where(q < .40, np.exp(-((q - .40) / .014) ** 2), .75 * np.exp(-(q - .40) / .045) + .25 * np.exp(-(q - .40) / .16)) * smooth(1., .7, r) * .75 * (1 + .25 * np.cos(an * 24) * smooth(.45, .7, q)); col = mix(np.tile(X('#ff9a34'), (256, 256, 1)), X('#fff0c4'), np.exp(-np.abs(q - .40) / .05)); Z[256:512, 768:] = np.dstack([col, np.clip(a, 0, 1) * ph(.35, .8, 1.)]); E_[256:512, 768:] = col * ph(.4, .9, 1.1)
    a = (np.exp(-((r - .36) / .014) ** 2) + .7 * np.exp(-((r - .60) / .012) ** 2) + .4 * np.exp(-((r - .88) / .010) ** 2) + .30 * np.exp(-(r / .42) ** 2)) * smooth(1., .93, r); col = mix(np.tile(X('#7fa0ff'), (256, 256, 1)), X('#ffe9bd'), smooth(.7, .3, r)); Z[:256, 768:] = np.dstack([col, np.clip(a, 0, 1) * ph(.25, .7, .9)]); E_[:256, 768:] = col * ph(.3, .8, 1.)
    y, x = np.mgrid[0:512, 0:512]; r = np.hypot(x - 255.5, y - 255.5) / 256; an = np.arctan2(y - 255.5, x - 255.5)
    for x0, n_, r0, r1, wd_, seed, al in ((0, 34, .40, .94, .0062, 5, .95), (512, 60, .22, .95, .0042, 6, .75)):  # star trails on two sheets of nothing, one nearer, one farther: when you move, they slide over each other
        g = np.random.default_rng(seed); A9, C9 = np.zeros((512, 512)), np.tile(X('#cfdcff'), (512, 512, 1))
        for k in range(n_): q0, a0_, l_, b_ = lerp(r0, r1, g.uniform() ** .8), g.uniform(0, 2 * pi), g.uniform(.12, .70), g.uniform(.45, 1.); da = (an - a0_) % (2 * pi); m_ = np.exp(-((r - q0) / wd_) ** 2) * np.where(da < l_, (da / l_) ** 1.5, 0.) * b_; m_ = np.maximum(m_, b_ * np.exp(-((r * ((da - l_ + pi) % (2 * pi) - pi)) ** 2 + (r - q0) ** 2) / (wd_ * 1.7) ** 2)); on = m_ > A9; A9[on] = m_[on]; C9[on] = mix(X(HOT[CLS[k % 12]]), X('#ffffff'), .45)
        Z[512:, x0:x0 + 512] = np.dstack([C9, np.clip(A9, 0, 1) * al * smooth(.98, .93, r)]); E_[512:, x0:x0 + 512] = C9 * ph(.4, .8, 1.)
    o = np.cumsum([0] + [len(q[0]) for q in AU]); im = Image.fromarray(np.dstack([np.asarray(img_(Z[..., :3])), (Z[..., 3].clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'); return dict(name='aura', v=np.vstack([q[0] for q in AU]), n=np.vstack([q[1] for q in AU]), uv=np.vstack([q[2] for q in AU]), f=np.vstack([q[3] + a for q, a in zip(AU, o)]), w=np.vstack([one(len(q[0]), q[4]) for q in AU]), color=im, emit=img_(E_), rough=1., double=True)
K.extra = [aura]
# ------------------------------------------------------------------ pose
K.pose = ph({'neck': [.02, .02, -.03], 'neck1': [.16, .05, 0], 'neck2': [.26, .05, .03], 'head': [.34, .05, .05], 'faR': [-.06, 0, .02], 'fbR': [.04, 0, 0], 'faL': [.02, 0, -.02], 'waR': [0, -.10, .02], 'waL': [0, .10, -.02], 'wbR': [0, -.12, .03], 'wbL': [0, .12, -.03], 'wcR': [0, -.06, .04], 'wcL': [0, .06, -.04], 'hips': [0, .05, 0]},
    {'chest': [-.10, 0, .02], 'neck': [-.12, .02, -.05], 'neck1': [.02, .12, -.04], 'neck2': [.20, .14, .05], 'head': [.30, .14, .07], 'faR': [-1.22, 0, .05], 'fbR': [.95, 0, 0], 'fcR': [.22, 0, 0], 'faL': [.10, 0, -.02], 'waR': [0, .02, .12], 'waL': [0, .16, -.02], 'wbR': [0, -.06, .06], 'wbL': [0, .16, .14], 'wcL': [0, .05, .08], 'hips': [0, .05, 0]},
    {'chest': [-.16, 0, 0], 'neck': [-.14, .02, .03], 'neck1': [-.02, .08, .02], 'neck2': [.22, .10, -.02], 'head': [.36, .10, -.03], 'faR': [-.30, 0, .10], 'fbR': [.34, 0, -.04], 'fcR': [.12, 0, 0], 'faL': [.26, 0, -.06], 'fbL': [-.06, 0, .03], 'fcL': [-.04, 0, 0], 'waR': [0, 0, .06], 'waL': [0, .20, -.06], 'wbR': [0, -.06, .05], 'wbL': [0, .16, -.03], 'wcR': [0, 0, .03], 'wcL': [0, .06, -.02], 'hips': [0, .05, 0]})
K.pose['jaw'] = [-.045, 0, 0]
if PHASE == 3:  # wide open, every feather burns
    for i, d_ in enumerate((3, 1, -2, -5, -9, -14)): K.pose[f'part{i}'], K.pose[f'part{i + 6}'] = [-.05, 0, np.radians(d_)], [-.05, 0, -np.radians(d_)]
if PHASE == 1:  # asleep all twelve lie in one closed circle
    for i, d_ in enumerate((40, 38, 33, 18, -10, -28)): K.pose[f'part{i}'], K.pose[f'part{i + 6}'] = [0, 0, np.radians(d_)], [0, 0, -np.radians(d_)]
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
    def tailwin(A_, N, q, P): z = P[:, 2]; return m_night(A_, N, q, P)[0] * smooth(-.90, -1.25, z) * smooth(-5.75, -5.35, z) * (np.abs(P[:, 0]) < .34) * (P[:, 1] < .60), None, 0.   # the tail alone, without its ring of light; a rule by distance from the head once cut black rings into the horns
    wonder(K, sky='galaxy', zoom=2.2, window=['night', 'nsec', 'back', tailwin], colors=['#0b1030', '#4a3aa0', '#cfe0ff'], ends=[('da1', .55), ('fi1', .6)], into='stars', flow=[('fi1', .2), ('fi2', .2), ('da1', .2)], trace='light', power=tuple(C0 + F_ * .1), reach=.60, heart=tuple(C0 + V(0, 0, -.6)))
    K.save(res=.0075, tris=25500, head_tex=3.2); J = json.load(open(sys.argv[1] + '.json')); J.update(phase=PHASE, lid='#39478f'); json.dump(J, open(sys.argv[1] + '.json', 'w'))
