"""SKY 4, stage 1. FINLET, a fish as long as a finger who has worked out that there is a second puddle.
One idea: the hop. He is in the air between two puddles, and the puddle he left has not let go of him: it stands on its edge and comes along.
Clear mark of the family: the line of sunrise between back and belly (here only a warm thread), and the whole sunrise in an eye that is far too big for him.
Power: the puddle. A ring of water with its own small crown of splash follows him over dry land.
Child: head as long as the rest of him, silver all over, two fins like two leaves that he holds up as if they were wings."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from skywind import Air
from eyes import alive
from fairykit import borrow, stretch, gleam
G_ = globals(); GLOW = '#ffb3c4'; Z_ = [('-.78, .84', '-.46, .36')]
borrow(G_, 'sky_04', 'PI', 'pch', 'rad', 'PROF', 'along')
borrow(G_, 'sky_04', 'Wave', change={'Wave': Z_ + [("p[:, 2] > .40, lerp(.036, .0125, smooth(.44, .86, p[:, 2]) ** .8)", "p[:, 2] > .04, lerp(.036, .0150, smooth(.06, .52, p[:, 2]) ** .8)"), ("smooth(-.20, .46, p[:, 2])", "smooth(-.30, .30, p[:, 2])"), ("smooth(.50, .84, A[:, 2])", "smooth(.12, .46, A[:, 2])"), ("smooth(.0, .5, P[:, 2])", "smooth(-.2, .3, P[:, 2])")]})
K = Wave('sky_04_s1'); b = K.b; B = b.bone; borrow(G_, 'sky_04', 'pal'); stretch(G_, 'sky_04', "pal('sail', ['#14207e'", "# ---- body: one swift line", change=[("sail=1.0", "sail=1.12"), ("sail=.96", "sail=1.04")])
# ---- body: a drop with a tail, bent like a spring
YC = .86; X_, UP, FW = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1); H = .76; hc = V(0, YC + .010, .22); K.H, K.hc, K.S, K.L = H, hc, YC, .8
cy = lambda z: YC - .62 * np.minimum(np.asarray(z, float) + .05, 0) ** 2; cl = lambda z: V(0, float(cy(z)), z); horizon_ = lambda z: cy(z) + .015
ZT = [-.50, -.40, -.26, -.10, .06, .20, .36]; HH, HW = pch(ZT, [.030, .038, .070, .134, .190, .205, .150]), pch(ZT, [.024, .030, .054, .100, .140, .152, .120])
B('root', None, [0, 0, 0]); B('body1', 'root', cl(-.04)); B('body0', 'body1', cl(.08)); B('body2', 'body1', cl(-.18)); B('body3', 'body2', cl(-.34)); B('head', 'body0', cl(.14)); B('jaw', 'head', hc + V(0, -.06, .06) * H)
Sx = np.linspace(-.50, .20, 17); bn_ = lambda z: 'head' if z > .15 else 'body0' if z > .02 else 'body1' if z > -.11 else 'body2' if z > -.26 else 'body3'
for a, e_ in zip(Sx, Sx[1:]): m_ = (a + e_) / 2; b.slab(bn_(m_), cl(a), cl(e_), float(HH(a)), float(HH(e_)), X_, float(HW(m_) / HH(m_)), .04)
K.nline = K.bline = catmull([cl(z) for z in np.linspace(.18, -.49, 12)], 40); K.nk = [cl(.1)]; K.nb = cl(.0); K.tail = [cl(-.49)] * 2; K.sb = ['body0', 'body1', 'body2', 'body3']
e, cc = K._e, K._c; h = K.h; K.nz = .4
e('head', (0, .004, -.07), (.246, .276, .34), .05); e('head', (0, .060, .050), (.200, .200, .230), .09); e('head', (0, .000, .110), (.205, .200, .235), .08); e('head', (.100, -.055, .050), (.115, .130, .170), .07); e('head', (0, -.026, .250), (.118, .100, .130), .09); e('jaw', (0, -.088, .222), (.098, .050, .172), .05)
MP = []
for t in np.linspace(-.04, 1, 16): a_ = 1.10 * t; MP.append(K.drop(b.arrays(), h(.120 * np.sin(a_), -.052 - .026 * np.sin(PI / 2 * max(t, 0)) ** 2, .235 + .150 * np.cos(a_))[None], unit(V(np.sin(a_), -.10, np.cos(a_) + .02)))[0])
MP = np.array(MP); MT_ = cKDTree(catmull(list(MP), 120)); MN = unit3(MP - h(0, -.05, .16)); borrow(G_, 'sky_04', 'gash'); gash(.0110); borrow(G_, 'sky_04', 'eyepaint', change={'eyepaint': [("smooth(.255, .218, rp_)", "smooth(.440, .400, rp_)"), ("pupil=(.240, .240)", "pupil=(.430, .430)")] })
K.eyeball((.212, .046, .096), (.92, .08, .38), 0, .138, 1.42, [(np.cos(a), np.sin(a) * (.97 if a < PI else 1.)) for a in np.arange(12) / 12 * 2 * PI], sink=-.040, hollow=(1.03, 1.03, .36), lift=.15, rim=(.0125, .0140), paint=eyepaint)
stretch(G_, 'sky_04', "GILL = []", "K.freeze()", [("((-.082, -.012, .152, .050, .046), (-.160, -.012, .132, .044, .042), (-.232, -.010, .108, .036, .036))", "((-.120, -.020, .115, .036, .040),)")])   # one single fold: he has only just learned to breathe clouds
K.freeze(); stretch(G_, 'sky_04', "tq = np.linspace(0, 1, 40); MC = ", "# ---- fins: long rays")
for q, s_ in ((-1, 'L'), (1, 'R')): B('wa' + s_, 'body0', V(.125 * q, YC + .030, .02)); B('pf' + s_, 'body2', V(.055 * q, YC - .070, -.16))
# ---- fins like two leaves: one blade, one rib down the middle, thin ribs to the sides
def leaf(o, d, n, L_, w, bone, bend=.0, side=.0, mirror=True, pn='sail', ribs=5, m=16, camber=.20):
    d = unit(V(*d)); n = unit(V(*n) - d * np.dot(V(*n), d)); q = np.cross(d, n); C = lambda t: o + d * L_ * t + n * bend * L_ * t ** 2 + q * side * L_ * t ** 2; K.quill(o, d, n, L_, w, pn, bone, 'petal', bend=bend, side=side, camber=camber, mirror=mirror, m=m, nx=9, th=.0024)
    K.hard2([C(t) + n * w * camber * .5 for t in np.linspace(0, .97, 8)], np.interp(np.linspace(0, 1, 8), [0, .5, 1], [.0085, .0055, .0012]) * L_ / .5, 'ray', bone, mirror=mirror, n=22, seg=7)
    for i in range(ribs):
        t0 = lerp(.12, .62, i / max(1, ribs - 1))
        for sg in (1, -1): r_ = float(PROF['petal'](min(1., t0 + .22))) * w * .86; K.hard2([C(t0) + n * w * camber * .5, C(t0 + .13) + q * sg * r_ * .55 + n * w * camber * .32, C(t0 + .24) + q * sg * r_ + n * w * camber * -.02], np.array([.0040, .0028, .0008]) * L_ / .5, 'ray', bone, mirror=mirror, n=10, seg=6)
rt_ = lambda y, z: K.hit(cl(z) + V(0, y, 0), X_, .5)[0]
leaf(rt_(.030, .00) - X_ * .014, (.78, .66, -.34), (-.40, .30, .86), .56, .150, 'waR', bend=-.16, side=.05)
leaf(K.hit(cl(-.16), V(.5, -1, 0), .4)[0] + V(0, .010, 0), (.42, -.62, -.62), (.8, .5, 0), .165, .050, 'pfR', bend=.10, ribs=3, m=10)
leaf(K.hit(cl(-.05), UP, .4)[0] - V(0, .012, 0), (0, .66, -.74), X_, .20, .062, 'body1', mirror=False, pn='sail2', ribs=3, m=11, camber=.06)
TE = cl(-.49)
for dy, L_, w_ in ((.62, .27, .074), (-.74, .31, .080)): leaf(TE + V(0, .004 * np.sign(dy), .020), (0, dy, -.80), X_, L_, w_, 'body3', bend=.0, side=-.12 * np.sign(dy), mirror=False, pn='sail2', ribs=4, m=12, camber=.06)
borrow(G_, 'sky_04', 'bodycol', change={'bodycol': Z_ + [("'#ffe2b8', '#7f8df6', '#2f55e0', '#1a2f9e', '#121f78'", "'#ffe6c4', '#c4dcfc', '#86b8f6', '#4f8ce8', '#2c5ecb'"), ("(-.34 - z) / .30", "(-.22 - z) / .28"), ("smooth(-.26, -.52, z", "smooth(-.20, -.46, z")]})
K.lay()
stretch(G_, 'sky_04', "for i, (GP, N_, S_, w_) in enumerate(GILL):", "# ---- the throat: he has slept", [("((9.4, 1., .16), (6.0, .80, .02))", "((8.4, 1., .16),)"), ("(.44, .36, .28)[i]", ".19"), (".012 + .034 *", ".006 + .015 *"), ("n_ * .020", "n_ * .010"), ("n_ * .040", "n_ * .020"), ("n_ * .046", "n_ * .024"), ("n_ * .030", "n_ * .016"), ("bk * .030", "bk * .015"), ("V(0, .030, 0)", "V(0, .014, 0)"), ("np.linspace(.04, 1., 9)", "np.linspace(.04, 1., 6)")])   # one small puff
# ---- the puddle that comes along: a tilted ring of water, a crown of splash on its rim, and the last of it still hanging on his tail
PO, PA_ = V(.02, .215, -.30), unit(V(.10, 1, -.34)); B('ring1', 'root', PO); pal('water', ['#1f58d8', '#4c98f6', '#a6dcff', '#ffffff'], glow=(.10, .35), rough=.30)
AIR.ring(PO, PA_, .150, .165, 'ring1', 'root', flare=1., e0=.26, e1=.40, edge=.55, streaks=1.5, nx=11, m=56, seed=.2, pal='water'); AIR.ring(PO + PA_ * .012, PA_, .268, .040, 'ring1', 'root', flare=.35, e0=.04, e1=.20, edge=.5, streaks=1., nx=7, m=64, seed=.6, wob=.05, pal='water')
a0 = unit(np.cross(PA_, FW)); a1 = np.cross(PA_, a0); rg = np.random.default_rng(7)
for i in range(17):
    a = 2 * PI * (i + rg.uniform(-.3, .3)) / 17; o_ = a0 * np.cos(a) + a1 * np.sin(a); k = rg.uniform(.45, 1.25); p = PO + o_ * .268
    K.hard2([p - PA_ * .012, p + o_ * .018 * k + PA_ * .040 * k, p + o_ * .050 * k + PA_ * .082 * k, p + o_ * .086 * k + PA_ * .098 * k], np.array([.0130, .0084, .0050, .0020]) * k, 'water', 'ring1', mirror=False, n=12, seg=8)
    AIR.part(lambda t, x, v: .30 + .30 * smooth(.25, .0, t))
    if i % 2: AIR.bead(p + o_ * .108 * k + PA_ * .118 * k, .0125 * k, 'drop', 'ring1', stretch=1.15, d=o_ + PA_, n=7)
for i, (x, y, z, r) in enumerate(((.13, .46, -.42, .0190), (-.12, .54, -.30, .0140), (.05, .36, -.52, .0110), (-.17, .38, -.44, .0100))): o = V(x, y, z); AIR.bead(o, r, 'drop', B(f'orb{i}', 'root', o) or f'orb{i}', stretch=1.25, d=V(0, 1, .3), n=8)
# ---- skin
borrow(G_, 'sky_04', 'paint', 'CH', 'stroke', 'breathlight', change={'paint': Z_}); borrow(G_, 'sky_04', 'dawn', change={'dawn': Z_ + [("smooth(-.16, .02, z) * smooth(.62, .40, z)", "smooth(-.40, -.18, z) * smooth(.20, .06, z)"), (".075) ** 2) * w", ".055) ** 2) * w")]})
K.coat('#3a6ed8', '#86b8f6', '#ffffff', 'scales', .034, marks=[paint, dawn, K.m_lid('#0a1040', .0030, .0036, .95), breathlight], tone=.08, gap=.18, under=lambda A, N: np.zeros(len(A)))
K.shade = (.78, .86, 1.); K.lift = .0; K.pose = dict(body1=[-.62, .0, -.10], body0=[-.05, .06, 0], head=[.24, .14, .06], body2=[.10, .10, 0], body3=[.12, .16, 0], waR=[0, .0, .10], waL=[0, -.10, -.02]); K.alive = .06
from wonder import wonder
wonder(K, ends=[('sail', .88), ('sail2', .88), AIR.fade], into='mist', trace='mist', colors=['#1f58d8', '#9ad6ff', '#ffffff'], power='ring1', reach=.34)
from solid import solid
solid(K)
K.save(tris=16000)
