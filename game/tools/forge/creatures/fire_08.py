"""FIRE 8. VENTURSA, the Blind Gardener.
ONE IDEA: a half-blind giant of the deep sea carries his garden on his own two arms, and keeps it warm with the fire of the vent between his fists.
Impossible body: golden threads grow on the arms in ordered rows like barley on a field, each with a glowing ear, and all of them lean in one warm current nobody else can feel. Under the bone-white shell burns the vent.
Animal family: yeti crab: broad shell, crab legs behind, two shaggy claws.
FACE: a crab's own: small deep amber eyes on short stalks far back under a heavy brow of shell, two upright mouth plates.
HIS RING: the circle of vent fire that turns between two claws that almost touch. MOTIF: the row. Big: arms. Medium: rows of ears. Small: seeds of shell on the brim.
COLOUR: ivory, burning gold, coral, deep-sea blue.
DIFFERS from the class: front heavy, on his fists, no neck; threads instead of flames, pale, the only face without a snout or a beak.
Power: the ring of vent fire between the claws, Hot Crack / Pull the Sea Floor Open."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
PI = np.pi; GLOW = '#ffc23c'
K = Beast('fire_08'); b = K.b; B = b.bone; K.alive = .06; K.shade = (.48, .50, .66)
H = K.H = .78; K.S, K.L = .9, .4; HC = K.hc = V(0, .800, .400); h = K.h; e, c = K._e, K._c
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .72, -.24]); B('spine', 'hips', [0, .78, -.10]); B('chest', 'spine', [0, .86, .08]); B('neck', 'chest', [0, .84, .22]); B('head', 'neck', HC + V(0, 0, -.10)); B('jaw', 'head', HC + V(0, -.08, .04))
# the shell: a broad shield, high over the shoulders, with a brim that shades the face
b.ell('chest', [0, .98, .02], [.500, .360, .420], .10, rot(16)); b.ell('hips', [0, .76, -.24], [.360, .230, .300], .12, rot(24)); b.ell('chest', [.31, 1.06, .08], [.260, .260, .280], .12); b.ell('spine', [0, .66, .02], [.330, .200, .300], .10)
BR = catmull([V(0, 1.030, .600), V(.16, 1.035, .580), V(.33, .990, .455), V(.50, .960, .220), V(.555, .930, -.040), V(.47, .850, -.270), V(.28, .800, -.450), V(0, .790, -.520)], 26)
for i in range(25): b.cap('chest' if i < 14 else 'hips', BR[i], BR[i + 1], .050, .050, .055)
for i in range(1, 25, 2): t = i / 25; o = unit((BR[i] - V(0, .9, 0)) * V(1, .25, 1)); b.cap('chest' if i < 14 else 'hips', BR[i], BR[i] + o * (.075 + .03 * np.sin(PI * t)) + V(0, .02, 0), .038, .014, .030)
# the shell has grown in layers: a ledge above the brim, and the sea has eaten pits into it
SHC, SHR, SHQ = V(0, .98, .02), V(.500, .360, .420), rot(16); shp = lambda la, az, g=1.: SHC + SHQ @ (V(np.sin(az) * np.cos(la), np.sin(la), np.cos(az) * np.cos(la)) * SHR * g)
LEDGE = []
for la, r in ((22, .040),):
    P = [shp(np.radians(la + 3 * np.sin(q * 3 + la)), q, 1.035) for q in np.linspace(0, PI, 15)]; LEDGE += P
    for i in range(14): b.cap('chest', P[i], P[i + 1], r, r, .016)
RP = np.random.default_rng(8)
PIT = []
for i in range(46): la, az = np.radians(RP.uniform(10, 82)), RP.uniform(.1, PI - .1); r = RP.uniform(.012, .028); p, _ = K.hit(SHC, shp(la, az) - SHC, 1.) if False else (shp(la, az, 1.045), 0); PIT.append((p, r)); b.cut('chest', p, V(r, r * 1.1, r) * 1.25, .012)
PT = cKDTree(np.array([q for q, _ in PIT])); PR = np.array([r for _, r in PIT])
# four walking legs, folded, pointed, they only prop him up behind
for n_, P, r in (('m', [(.34, .70, -.08), (.70, .800, -.200), (.86, .360, -.300), (.93, .010, -.270)], (.088, .078, .052, .012)), ('b', [(.26, .66, -.30), (.50, .760, -.560), (.62, .340, -.720), (.67, .010, -.730)], (.085, .074, .048, .011))): K.limb(n_, 'hips', P, r, None, bulge=(1.15, 1.2), k=.05)
# the arms: twice as heavy as everything else, down on the knuckles
AL = [V(.38, 1.00, .16), V(.830, 1.010, .240), V(.790, .500, .620), V(.600, .215, .800)]
K.pair('fa', 'chest', AL[0]); K.pair('fb', 'faR', AL[1]); K.pair('fc', 'fbR', AL[2]); K.pair('fd', 'fcR', V(.50, .27, .96)); b.cap('faR', AL[0], AL[1], .170, .170, .10); b.ell('faR', lerp(AL[0], AL[1], .55) + V(0, .04, 0), [.230, .190, .195], .08); b.cap('fbR', AL[1], AL[2], .165, .190, .05); b.ell('fbR', lerp(AL[1], AL[2], .55) + V(.03, 0, -.01), [.225, .300, .225], .08, rot(38)); b.cap('fcR', AL[2], AL[3], .150, .190, .05); b.ell('fcR', AL[3] + V(.02, .0, 0), [.235, .205, .215], .07)
CLU = [V(.640, .330, .940), V(.500, .360, 1.060), V(.330, .310, 1.120), V(.190, .220, 1.110)]; CLL = [V(.580, .110, .930), V(.440, .070, 1.030), V(.300, .070, 1.060), V(.200, .110, 1.060)]
for P, r, bn in ((CLU, (.105, .098, .070, .016), 'fdR'), (CLL, (.092, .078, .055, .014), 'fcR')): Q = catmull(P, 10); [b.cap(bn, Q[i], Q[i + 1], *np.interp([i / 9, (i + 1) / 9], np.linspace(0, 1, 4), r), .03 if i == 0 else .008) for i in range(9)]
for x9, z9 in ((.66, .86), (.80, .74)): b.ell('fcR', [x9, .07, z9], [.085, .070, .085], .04)
# ================= head: a crab's own face: small, dark, far back under the brow of the shell; eyes on short stalks, two upright mouth plates
K.nz = .32; e('head', (0, .0, .02), (.300, .200, .200), .09); e('head', (0, .060, .150), (.070, .070, .080), .06)
E0, ED = V(.170, .060, .250), unit(V(.34, -.02, .94)); c('head', (.120, .030, .110), E0, .058, .056, .035); e('head', E0, (.074, .070, .074), .015)
for y0, y1, x0, x1, w in ((-.045, -.150, .062, .068, .056), (-.170, -.265, .064, .048, .048)): b.slab('jaw', h(x0, y0, .205), h(x1, y1, .215 if y0 > -.1 else .185), w * H, .034 * H, V(.25, .1, 1), .86, .010 * H)
c('jaw', (.160, -.070, .160), (.165, -.190, .190), .034, .026, .012); c('jaw', (.165, -.190, .190), (.110, -.250, .215), .024, .012, .010)
K.my = lambda P: HC[1] - .60 * H + 0 * P[:, 0]; K.mz = (.10, .40); K.nos = []
EYES['stalk'] = [(np.cos(a) * 1., np.sin(a) * .92) for a in np.radians(np.arange(180, -180, -36))]
K.look('stalk', at=E0 + ED * .068, look=ED, size=.058, top='#c8581c', low='#ffc24a', pupil='#120a16', lash='#141c34', slit=.62, tall=.50, iris=(.0, .02, .86), tilt=0, lid=.004, glow=.7)
K.freeze(); F = FireA(K); F.eyes(glow=.6, calm=.3)
# ================= the garden: rows of golden threads with ears, all in the same warm current
def ear(p, t, x, P, N): n = .5 + .5 * np.sin(t * 60); c = ramp(['#3a1c14', '#7a4416', '#c07e1c', '#eaa830', '#ffc04a', '#fff2c0'], t); hot = smooth(.62, .80, t); return c * (1 - .25 * n * hot * smooth(1., .9, t))[:, None], .002 * n * hot, np.full(len(t), .75), c * lerp(.02, .85, hot)[:, None]
F.fn('ear', ear); RG = np.random.default_rng(5); CUR = V(.16, .62, -.42)
AC = catmull(AL[:3] + [lerp(AL[2], AL[3], .55)], 60); AT = unit3(np.gradient(AC, axis=0)); n0 = V(.55, .55, -.45)
for i, t in enumerate(np.linspace(.10, .97, 15)):
    j = int(t * 59); T = AT[j]; o = unit(n0 - T * (n0 @ T)); s_ = np.cross(T, o); bn = 'faR' if t < .40 else 'fbR' if t < .85 else 'fcR'; L0 = np.interp(t, [0, .25, .6, 1], [.24, .38, .50, .34])
    for k in range(25):
        a = np.radians((k - 12) * 10.4); d = o * np.cos(a) + s_ * np.sin(a); p, n = K.hit(AC[j], d, .5)
        if p[0] < .36: continue
        f = unit(n * .55 + CUR * (1.35 if n[1] > -.2 else .7)); L_ = L0 * (.90 + .10 * np.sin(k * .45)) * RG.uniform(.97, 1.03); K.hard2([p - n * .02, p + f * L_ * .35, p + unit(f + CUR * .35) * L_ * .68, p + unit(f + CUR * .75) * L_ * .90, p + unit(f + CUR * 1.0) * L_ * 1.12], np.array([.95, .80, .66, 1.70, .06]) * .0092, 'ear', bn, True, n=8, seg=4)
# feelers, short and still
K.pal('feeler', ['#22406c', '#8a5a6c', '#ff9470'], rough=.7); K.hard2([h(.235, -.030, .130), h(.300, -.060, .230), h(.390, -.120, .310), h(.440, -.230, .340)], np.array([.024, .018, .011, .002]) * H, 'feeler', 'head', True, n=16, seg=7)
# ================= the vent fire: a turning ring of flames between the claws
VC = V(0, .235, 1.17); B('ringfire', 'chest', VC); R_ = .150
def core(p, t, x, P, N): n = noise3(P, 14., 3) - .5; c = ramp(['#fff2c0', '#ffc23c', '#ff7a1c', '#e8420c'], np.clip(.25 + .9 * n + .4 * x, 0, 1)); return c, 0 * t, np.full(len(t), .7), c * .8
F.fn('core', core); K.ringof(VC, R_, .012, 'core', 'ringfire', (0, 0, 1), n=40)
for a in np.radians(np.arange(0, 360, 24)): d = V(np.cos(a), np.sin(a), 0); F.lick(VC + d * R_ * .98, d + V(0, .55, 0), .16 + .08 * max(0, d[1]), .034, 'ringfire', .10, .8, phase=a if d[0] > 0 else -a, face=VC + V(0, 0, -5), core=False)
# ================= paint
def pores(A, N, q, P): _, i, ed = cracks(P, .030, 4, .6, .05); return smooth(.55, .85, 1 - np.clip(ed, 0, 1)) * (i > .6) * .5 * (N[:, 1] > -.1), '#c9a98c', 0.
SEG = np.array(AL)
def coral(A, N, q, P): d = np.min([np.linalg.norm(A - s_, axis=1) for s_ in (AL[0], AL[1], AL[2], V(.70, .80, -.20), V(.86, .36, -.30), V(.50, .76, -.56), V(.62, .34, -.72))], axis=0); return smooth(.24, .08, d) * .8, '#ff9470', .06
def vent(A, N, q, P): l, i, ed = cracks(P, .10, 6, .5, .05); d = np.minimum(np.linalg.norm(A - AL[2], axis=1) / .24, np.linalg.norm((A - V(.0, .66, .2)) / V(.42, .16, .30), axis=1)); return smooth(.10, .02, ed) * smooth(1.1, .7, d), '#ff8a2a', .8
def glowlight(A, N, q, P): d = np.linalg.norm(P - VC, axis=1); return smooth(.62, .16, d) * smooth(-.3, .6, ((VC - P) * N).sum(1) / d) * .75, '#ff9a3c', .22
LT = cKDTree(np.array(LEDGE))
def pits(A, N, q, P): d, j = PT.query(A); return smooth(2.0, 1.0, d / PR[j]) * .85, '#6a5a72', 0.
def ledge(A, N, q, P): d, j = LT.query(A); lo = smooth(.075, .045, d) * smooth(.35, -.25, N[:, 1]); return lo * .85, '#5a7298', 0.
Bt = cKDTree(BR)
def brim(A, N, q, P): d, j = Bt.query(A); return smooth(.075, .055, d) * smooth(.028, .045, d + .01 * np.sin(j * 2.5)) * (N[:, 1] < .5), '#ff9a7a', .05
K.coat('#f6eedd', '#ecdcc4', '#2c4a78', tex='rock', size=.022, relief=1.2, gap=.10, rough=.78, bellyw=.42, tone=.26, mouthc='#22304e', marks=[
    K.m_region('#26426e', (0, .64, .08), (.36, .17, .42), .4), pores, coral, brim, K.m_below('#35588c', .15, .12, where=lambda A, N: (A[:, 2] < 0) * 1.),
    ledge, pits,
    lambda A, N, q, P: (smooth(.50, .38, np.linalg.norm(q * V(1, 1.2, 1), axis=1)) * smooth(.24, .14, q[:, 1] + .3 * np.abs(q[:, 2] - .3)) * (q[:, 2] > -.1), ramp(['#16264a', '#24406e', '#3f6a9c'], smooth(-.2, .9, N[:, 2]) * .6 + .5 * smooth(.0, -.18, q[:, 1])), 0.), K.m_head('#f0c8a4', (.062, -.155, .22), (.075, .135, .08), .3), K.m_head('#e8866a', (.165, -.150, .19), (.045, .110, .08), .4), vent, glowlight])
K.pose = dict(root=[0, 0, 0], hips=[0, 0, 0], spine=[0, .04, 0], chest=[.03, .08, 0], neck=[0, .08, 0], head=[-.04, .10, .08], faR=[0, 0, .02])
from wonder import wonder
wonder(K, flow=[('ear', .3), ('fire', .3)], shed=[('ear', .92)], into='sparks', trace='embers', power=tuple(VC), reach=.30)
from solid import solid; solid(K)
F.save(tris=46000)
