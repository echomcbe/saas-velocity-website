# STATE (24 Dec, paused by the coordinator, preview, not approved): full build W/dark_06_new/dark_06.glb, pictures W/final/dark_06_hero.png + dark_06_face.png, side/back W/dark_06_new. Azimuth 32.
# 100,022 triangles, packed 29,584, motion_check "all sound", whole=['storm'] (in the .json, written below). All six notes are built in.
# OPEN: upper half of the storm still a little dense in front; crescent looks knitted close up; forehead hair short and scale-like; throat a red ball. See-through parts write no depth: check the storm in the running game.
"""DARK 6. GNARLSTROM, the Loudest Dinner Guest. 1.3 m.
ONE IDEA: a small devil that is only solid down to the breast; below that it is the whirlwind of its own shadow, and the white crescent stays calm in the middle of it.
Power: the crescent on the breast; round it the shadow turns faster and faster and flings him, jaws first, at whatever is in front.
WHAT CANNOT BE: a storm that stands on one point and has paws. Below the breast there is only air: streaks of ink turn round nothing (ring0 to ring4), four long sweeps fly far out of it (veil1 to veil4).
A FACE: jaws too big for it, wide open to the night with joy, round bright eyes, ears red like coals when it is happy.
LINE: a spinning top that leans forward and shouts, one paw thrown up, one reaching out. COLOUR: black violet, moon white on the breast, coral in ears and mouth."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import hero, kit
from darkkit2 import *
import darkkit as dk
from eyes import alive
GLOW = '#8f86e8'
K = use2(Pawed('dark_06')); b = K.b; K.alive = .06; K.shade = (.60, .54, .82); K.orn = 1.
B = b.bone; H = .66; HC = V(0, 1.120, .250); K.H, K.hc, K.S, K.L = H, HC, .8, .3
# ============================================================ skeleton: the storm carries the breast
AX = catmull([V(.070, .012, -.150), V(-.045, .130, -.275), V(0, .290, -.265), V(.020, .450, -.160), V(0, .620, -.040)], 80); ax = lambda u: AX[int(np.clip(u, 0, 1) * 79)]
RAD = PchipInterpolator([0, .12, .35, .60, .82, 1.], [.024, .046, .098, .180, .262, .300])
B('root', None, [0, 0, 0]); B('hips', 'root', ax(.45)); B('spine', 'hips', ax(.75)); B('chest', 'spine', [0, .780, .040]); B('neck', 'chest', [0, .950, .110]); B('head', 'neck', HC + V(0, -.08, -.12) * H); B('jaw', 'head', HC + V(0, -.12, .02) * H)
K.nk = [V(0, .950, .110)]; K.nb = K.nk[0]
AR = [V(.215, .890, .020), V(.380, .710, .000), V(.420, .650, .240)]; q = 'chest'
for k, j in zip('abc', AR): K.pair('f' + k, q, j); q = 'f' + k
E_ = lambda bn, q, r, k, R=None: b.ell(bn, V(*q), list(r), k, R)
E_('chest', (0, .800, .020), (.225, .200, .205), .10, rot(28)); E_('chest', (.130, .880, .040), (.120, .110, .125), .08); E_('spine', (0, .690, .000), (.210, .140, .195), .12, rot(16)); b.cap('neck', V(0, .90, .05), V(0, 1.06, .17), .190, .185, .10)
b.cap('spine', V(0, .655, -.015), V(.005, .535, -.100), .150, .040, .08)   # the body is over here
b.cap('faR', AR[0], AR[1], .092, .062, .06); E_('faR', lerp(AR[0], AR[1], .32), (.088, .115, .095), .05, align(AR[1] - AR[0])); b.cap('fbR', AR[1], AR[2], .060, .040, .05); E_('fbR', lerp(AR[1], AR[2], .30), (.074, .105, .074), .05, align(AR[2] - AR[1]))   # shoulder, elbow, a strong forearm, a wrist
W = AR[2]; E_('fcR', W + V(0, -.002, .038), (.070, .034, .054), .025)
TOE, PAD = [], [W + V(0, -.034, .040), W + V(.030, -.030, .052), W + V(-.030, -.030, .052)]
for i, a in enumerate((-1.25, -.55, -.16, .22, .62)):   # a real paw: five fingers, each of three bones
    th_ = i == 0; d = V(np.sin(a), 0, np.cos(a)); s0 = W + (V(-.052, -.006, .020) if th_ else V(np.sin(a) * .072, .002, .046 + .030 * np.cos(a))); k_ = .80 if th_ else (1., 1.08, 1.05, .92)[i - 1]
    s1 = s0 + (d * .046 + V(0, .017, 0)) * k_; s2 = s1 + (d * .038 + V(0, -.007, 0)) * k_; s3 = s2 + (d * .024 + V(0, -.018, 0)) * k_; b.cap('fcR', s0, s1, .0225, .0195, .010); b.cap('fcR', s1, s2, .0205, .0175, .004); b.cap('fcR', s2, s3, .0180, .0150, .003); TOE.append((s3, unit(d + V(0, -.45, 0)))); PAD.append(s3 + V(0, -.012, -.004))
# ============================================================ head: short and very broad, and more than half of it is jaw
h = K.h; e, c = K._e, K._c; Z = .400; K.nz = Z; RJ = rot(34)
e('head', (0, .075, -.050), (.245, .190, .235), .06); e('head', (.165, -.010, -.010), (.105, .150, .150), .07); c('head', (0, .070, .130), (0, .062, .310), .125, .074, .07); e('head', (.058, .008, .285), (.058, .044, .095), .030); e('head', (.112, .005, .180), (.066, .046, .100), .040); b.slab('head', h(0, .165, .100), h(0, .110, .320), .070 * H, .046 * H, unit(V(0, 1, .3)), .55, .035 * H); e('head', (0, .072, .392), (.044, .032, .030), .014)
c('jaw', (.168, -.150, -.010), (.128, -.262, .110), .066, .052, .05); c('jaw', (.128, -.262, .110), (.048, -.345, .262), .052, .040, .04); e('jaw', (0, -.350, .280), (.052, .032, .044), .030); b.slab('jaw', h(0, -.245, .040), h(0, -.352, .230), .120 * H, .066 * H, unit(RJ @ V(0, 1, 0)), .30, .040 * H)
b.cut('head', h(0, -.118, .270), V(.104, .098, .230) * H, .020 * H, rot(17)); b.cut('head', h(0, -.110, .100), V(.120, .070, .120) * H, .03 * H, rot(17))
AT, LK = (.128, .108, .172), unit(V(.50, .10, .86)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .034)), V(.084, .076, .044) * H, .035 * H, rot(0, 30, 6)); b.ell('head', h(*(a_ - LK * .052)), V(.080, .078, .062) * H, .012 * H, rot(0, 30, 0))
EYES['devil'] = [(-1.02, -.34), (-.74, .20), (-.16, .50), (.46, .60), (1.00, .40), (1.02, -.10), (.58, -.52), (-.08, -.66), (-.70, -.56)]
_ep0 = hero.eye_paint
def eye_paint(x, y, shape, **k): q, g = _ep0(x, y, shape, **{**k, 'spark': 0., 'edge': .07}); return alive(q, g, x, y, iris=k['iris'], pupil=(k['slit'], k['tall']), glow=.45, fibre=1.2, edge=.07, glint=.60, calm=.0)
hero.eye_paint = eye_paint
K.look('devil', at=AT, look=tuple(LK), size=.082, top='#a8502e', low='#ffd9a0', tilt=6, lid=0, slit=.40, tall=.44, iris=(.0, -.05, .74), glow=.42, white='#22101a', lash='#07050c', pupil='#080408')
q_ = K.dec[0]; p_ = catmull([(x_, y_, 0) for x_, y_ in EYES['devil'][:5]], 9)[:, :2]; o_ = q_['o'] + (q_['u'] * (p_[:, :1] * 1.05) + q_['v'] * (p_[:, 1:] + .26)) * q_['z'] - q_['d'] * .002 * H
for i in range(8): b.cap('head', o_[i], o_[i + 1], .0120 * H * (1 - .4 * abs(i - 4) / 4), .0120 * H * (1 - .4 * abs(i - 3) / 4), .030 * H)
for (a0, a1, r0, r1) in ((o_[-1], h(.215, .205, .070), .0085, .0065), (h(.215, .205, .070), h(.225, .250, -.010), .0065, .003), (o_[0], h(.050, .128, .290), .0085, .0080)): b.cap('head', a0, a1, r0 * 1.25 * H, r1 * 1.25 * H, .030 * H)   # the line of the brow runs on into the forehead and down to the nose
WR = []
for k in range(4):   # the snarl folds the nose
    z = .338 - .030 * k; y = .150 + .0085 * k; pts = [h(.0, y + .010, z - .004), h(.030, y + .004, z), h(.060, y - .018, z + .008), h(.082, y - .062, z + .020)]; WR.append(pts)
    for i in range(3): b.cap('head', pts[i], pts[i + 1], (.0135, .0140, .0115)[i] * H, (.0140, .0115, .0050)[i] * H, .005 * H)
K.my = lambda P: K.hc[1] - .085 * H - .42 * (P[:, 2] - K.hc[2] - .06 * H)   # through the open mouth: above it the skin follows the head, below it the jaw
K.mz = (9., 9.1);  K.nos = []; b.cut('head', h(.024, .068, .420), V(.012, .009, .016) * H, .006 * H, rot(0, 30, -20))
b.ell('head', h(.165, .190, -.050), V(.070, .055, .045) * H, .040 * H)
K.freeze()
NL = catmull([V(0, .84, .02), V(0, .95, .09), HC - V(0, .02, .02)], 60); BL = catmull([V(0, 1.0, .08), V(0, .86, .03), V(0, .74, .0), V(0, .63, -.03)], 60); K.nline, K.bline = NL, BL
# ============================================================ fur: everything stands in every direction
R0 = np.random.default_rng(6); J = lambda k=.15: 1 + R0.uniform(-k, k); HA, HS, HC_, HQ, HR = [], [], [], [], []; uh = lambda q: (q - K.hc) / H
inmouth = lambda q: min(np.linalg.norm(((uh(q) * V(np.sign(q[0]) or 1, 1, 1) - V(0, a_, b_)) @ rot(17)) / V(*r_)) for a_, b_, r_ in ((-.118, .270, (.104, .098, .230)), (-.110, .100, (.120, .070, .120))))
def hair(q, n, d, L_, w, bone, d2=None, mirror=True, cross=0., to=None, sink=.010, m=5, prof=([0, .15, .45, .8, 1], [.70, 1., .95, .58, .14]), lift=.010):
    if bone in ('neck', 'chest') and min(inmouth(q), inmouth(q + unit(V(*d)) * L_ * .8)) < 1.25: return   # nothing grows into the throat
    d = unit(V(*d)); d2 = d if d2 is None else unit(V(*d2)); n0 = len(ST); stroke([q - n * sink, q + d * L_ * .34 + n * lift * .6, q + lerp(d, d2, .6) * L_ * .68 + n * lift, q + lerp(d, d2, .9) * L_], w, n, bone, mirror, prof=prof, cross=cross, kind=int(R0.integers(4)), m=m, cup=.12, nc=3 if w > .03 else 2); (HA if to is None else to).extend(ST[n0:]); del ST[n0:]
CR = catmull([V(-.185, .900, 0), V(-.158, .795, 0), V(-.075, .724, 0), V(.035, .714, 0), V(.138, .775, 0), V(.182, .880, 0)], 41)   # the crescent, a young moon lying on its back
CP = []
for x, y, _ in CR: q, n = K.hit(V(x, y, .0), V(x * .6, -.05, 1), .5); CP.append((q, n))
CT = cKDTree(np.array([q for q, n in CP])); moonw = lambda q: CT.query(q)[0] - .066 * np.sin(np.pi * (CT.query(q)[1] + 1) / 42) ** .6
eq = K.dec[0]; ec = eq['o']
for i in range(1000):   # the head: short on the nose, long and wild behind
    z_ = 1 - 2 * (i + .5) / 1000; a = i * 2.39996; n0 = V(np.sqrt(1 - z_ * z_) * np.cos(a), np.sqrt(1 - z_ * z_) * np.sin(a), z_)
    if n0[0] < -.004: continue
    q, n = K.hit(h(0, .06, .03), n0, .42); u = uh(q); dd = q - ec; ex, ey = dd @ eq['u'] / eq['z'], dd @ eq['v'] / eq['z']
    if (abs(ex) < 1.32 and -.92 < ey < .86 and u[2] > .02) or (u[2] > .355 and u[1] > .02) or (u[2] > .215 and u[0] < .085 and u[1] > .06) or u[1] < -.03 or (n[1] < -.2 and u[2] > .1) or u[2] < -.27: continue
    g = np.linalg.norm(u - V(0, .07, .39)); hair(q, n, (u - V(0, .05, .42)) * V(1., .9, 1) + V(0, .10 * g, 0), (.046 + .17 * g ** 1.3) * J(.3), .0085 + .024 * g, 'head', None, u[0] > .012, sink=.003, lift=.004 + .05 * g ** 2)
for i in range(420):   # the lower jaw from outside
    z_ = 1 - 2 * (i + .5) / 420; a = i * 2.39996; n0 = V(np.sqrt(1 - z_ * z_) * np.cos(a), np.sqrt(1 - z_ * z_) * np.sin(a), z_)
    if n0[0] < -.004 or n0[1] > .5: continue
    q, n = K.hit(h(0, -.315, .165), n0, .30); u = uh(q)
    if n[1] > .15 or u[2] < -.04 or field(K.base, h(0, -.315, .165)[None])[0] > 0 or n @ (RJ @ V(0, 1, 0)) > .1: continue
    hair(q, n, RJ @ V(n[0] * .4, -.2, -1.), .060 * J(.25) * (1.3 - 1.4 * u[2]), .014, 'jaw', None, u[0] > .012, sink=.003, lift=.004)
for i, t in enumerate(np.linspace(.92, .0, 9)):   # neck, throat, shoulders, breast
    for a in np.linspace(0, 3.14, 13) - (.12 if i % 2 else 0):
        a = abs(a); q, T, n = K.aim(NL, t, a, .6)
        if abs(q[0]) > .28 or moonw(q) < .022: continue
        o_ = NL[int(t * 59)]; d_ = np.linalg.norm(q - o_)
        if d_ > .235 or (uh(q)[1] < -.10 and uh(q)[2] > .10): continue   # that is the lower jaw, not the throat: it would hang in the air when the head turns
        near = smooth(.0, .16, moonw(q)) if q[2] > .05 else 1.
        if q[2] > .05 and moonw(q + V(0, -.15 * (.35 + .65 * near), .02)) < .020: continue
        hair(q, n, -T + V(0, -.5 * (a > 1), 0) + n * .30, .17 * J(.25) * (.35 + .65 * near), .036, 'neck' if t > .4 else 'chest', -T + n * (.9 if a < 1.2 else .25) + V(0, .5 if a < 1.2 else -.4, 0), a < 3.1, .4 if a < 1.2 else 0., to=HR if a < 1.9 else HA)
for i, t in enumerate(np.linspace(.05, 1., 9)):
    for a in np.linspace(0, 3.14, 15) - (.11 if i % 2 else 0):
        a = abs(a); q, T, n = K.aim(BL, t, a, .5)
        if abs(q[0]) > .27 or moonw(q) < .016: continue
        near = smooth(.0, .16, moonw(q)) if q[2] > .05 else 1.
        if q[2] > .05 and moonw(q + V(0, -.13 * (.35 + .65 * near), .02)) < .018: continue
        hair(q, n, V(0, -1, 0) + n * .30 + V(0, 0, -.3 if a < 1.6 else 0), (.15 - .06 * smooth(.5, 1., t)) * J(.25) * (.35 + .65 * near), .036, 'chest' if t < .55 else 'spine', V(0, -1, 0) + n * (.8 if a < 1.6 else .2), a < 3.1, .4 if a < 1.4 else 0., to=HR if a < 1.7 else HA)
for k in range(520):   # the white crescent: short clean fur, combed along the moon
    s_ = (k + .5) / 520; j = int(s_ * 40); w = .066 * np.sin(np.pi * (j + 1) / 42) ** .6; x, y, _ = CR[j]; T = unit(CR[min(40, j + 1)] - CR[max(0, j - 1)]); N2 = V(-T[1], T[0], 0); o = (k * .618) % 1 * 2 - 1; q, n = K.hit(V(x, y, 0) + N2 * w * o * .90, V(x * .6, -.05, 1), .5); sg = np.clip(x / .09, -1, 1)
    hair(q, n, T + N2 * o * .16, .052 * J(.2) * (.45 + .55 * np.sin(np.pi * s_)), .0080, 'chest', None, False, to=HC_, sink=.002, lift=.005, m=4, prof=([0, .2, .5, 1], [.7, 1., .8, .2]))
LIMB = dict(faR=(AR[0], AR[1], .115), fbR=(AR[1], AR[2], .125))
for bn, (P0, P1, far) in LIMB.items():
    D = unit(P1 - P0); u_ = unit(np.cross(D, V(0, .3, 1))); w_ = np.cross(D, u_)
    for i in range(8):
        o = lerp(P0, P1, .05 + (.98 if bn == 'faR' else .84) * i / 8)
        for a in np.arange(10) / 10 * 6.283 + .31 * (i % 2):
            n0 = u_ * np.cos(a) + w_ * np.sin(a); q, n = K.hit(o, n0, .18)
            if np.linalg.norm(q - o) > .150 or (bn == 'faR' and (q[0] < .19 or (i < 6 and (n[1] < -.1 or n[0] < .15 and n[1] < .5)))): continue
            hair(q, n, D + n * .16, .110 * J(.2) * (1 if bn == 'faR' else 1 - .55 * i / 8), .036 if bn == 'faR' else .034 - .015 * i / 8, bn, D + n * (.6 if n[1] < 0 and n[2] < .3 and i < 5 else .1), True, to=HR)
# the crest: spikes that never lie down
for i in range(11):   # fine and flat on the forehead, longer and longer behind the ears
    t = i / 10
    for x in ((0., .062, .125) if i % 2 == 0 else (.031, .094, .150)): q, n = K.hit(h(x, .08, .060 - .032 * i), V(x * 1.8, 1, .05 - .14 * i), .45); d = unit(n * (.10 + .55 * t) + V(x * 1.2, .05, -1.)); hair(q, unit(np.cross(d, V(1, 0, .2)) + V(.1, 0, 0)) if t > .4 else n, d, (.085 + .205 * t ** 1.3) * J(.22), .0105 + .0255 * t, 'head', d + V(x * 1., .10 * t, -.5), x > .01, .8 if t > .4 else 0., to=HQ if t > .4 else HR, m=6, prof=([0, .12, .4, .75, 1], [.8, 1., .78, .36, .06]), lift=.006 * (t < .4))
for i in range(12):
    t = i / 11; z0 = NL[int((1 - t) * 40) + 10] if i < 6 else BL[int((i - 6) * 7)]
    for a in (0., .55, 1.05): q, T, n = K.aim(NL if i < 6 else BL, (.80 - .13 * i) if i < 6 else (i - 6) * .12, a, .6); d = unit(n + V(.5 * a, .2, -.7)); hair(q, unit(np.cross(d, V(1, 0, .2)) + V(.1, 0, 0)), d, (.26 - .008 * i) * J(.2), .040, ('neck' if i < 4 else 'chest'), d + V(.3 * a, .1, -.7), a > .1, .8, to=HQ, m=6, prof=([0, .12, .4, .75, 1], [.8, 1., .78, .36, .06]), lift=0.)
# ears: round, small, red like coals inside
K.pal('earin', ['#7a1c2c', '#e0404a', '#3a1020'], rim='#2a1836', rimw=.10, glow=.10, rough=.85); K.pal('earout', ['#0b0a16', '#141024'], rough=.9)
EC, EW, EF, ES = dish((.158, .195, -.045), (.262, .395, -.095), .092, (.36, .05, 1.), cup=.50, m=18, n=11, prof=([0, .15, .4, .68, .88, 1], [.62, .84, 1., .90, .58, .0])); eu = unit(EC[-1] - EC[0])
for x in np.linspace(-.75, .75, 7): hair(EC[2] + ES * EW[2] * x - EF * .30 * EW[2] * (1 - x * x), EF, eu + ES * (-x * .25) + EF * .35, .085 * J(.3), .012, 'head', lift=.002)
for sg in (-1, 1):
    for j in range(1, 17): o = EC[j] + ES * EW[j] * sg * .97 + EF * EW[j] * .17; hair(o - ES * sg * .006, EF, ES * sg * .6 + eu - EF * .25, .040 * J(.35), .011, 'head', sink=.0, lift=.001)
for j in range(1, 15, 2):
    for x in np.linspace(-.8, .8, 5): hair(EC[j] + ES * EW[j] * x + EF * (.20 * EW[j] - .58 * EW[j] * (1 - x * x) - .012 * H), -EF, eu, .07, .018, 'head', sink=0., lift=.002)
# teeth and claws, whiskers
K.pal('tooth', ['#6d6480', '#d9d2dc', '#fbf6f0'], rough=.30); K.pal('claw', ['#241d38', '#8f86b8', '#f1edff'], glow=.06, rough=.30); K.pal('tongue', ['#4a1224', '#8e2c42', '#b04a5c', '#9a3448'], rough=.22); K.pal('white', ['#8a80c0', '#d9d4f2', '#f2f0ff'], glow=.05, rough=.5); K.pal('lid', ['#2c2650', '#383062', '#2c2650'], rough=.22)
def tooth(p, d, L_, r, bone, bend): p, d = h(*p), unit(V(*d)); K.hard2([p - d * L_ * .35 * H, p + d * L_ * .35 * H, p + (d * .75 + V(*bend) * .10) * L_ * H, p + (d + V(*bend) * .22) * L_ * H], [r * H, r * .92 * H, r * .55 * H, .0010], 'tooth', bone, n=12, seg=10)
def edge_(up, a, o0):   # walks along the lip from inside the mouth to its edge
    best = None; d = V(0, 1, 0) if up > 0 else -(RJ @ V(0, 1, 0)); t = np.linspace(0, .20 * H, 120)
    for r in np.linspace(.02, .40, 77):
        p = h(o0[0] + np.sin(a) * r * .80, o0[1] - (np.tan(np.radians(17 if up > 0 else 28)) * np.cos(a) * r), o0[2] + np.cos(a) * r); f = field(K.base, p + d * t[:, None]); k = np.nonzero(f < 0)[0]
        if not len(k) or k[0] == 0:
            if best is not None: break
            continue
        q = p + d * t[k[0]]; n = grads(K.base, q[None])[0]
        if n @ d < -.55: best = (q, n, r)
        elif best is not None: break
    return best
def row(up, bone, L0):
    for a, l, r in L0:
        e0 = edge_(up, a, (0, -.120, .080) if up > 0 else (0, -.175, .040))
        if e0 is None: continue
        o = V(np.sin(a), 0, np.cos(a)); q = e0[0] - o * r * H * 1.25; d = V(np.sin(a) * .10, -1, .10) if up > 0 else RJ @ V(np.sin(a) * .15, 1, .06); tooth(tuple(uh(q)), d, l, r, bone, (0, 0, -.7 if l > .07 else 0))
K.pal('gum', ['#5e1c2e', '#96324a', '#7a2438'], rough=.28); K.pal('lipd', ['#1a1128', '#2c2142'], rough=.35)
for up_, bn_, o0_, am in ((1, 'head', (0, -.120, .080), 1.25), (-1, 'jaw', (0, -.175, .040), 1.35)):   # gums, and the wet dark edge outside them
    G_ = [(edge_(up_, a, o0_), a) for a in np.linspace(-am, am, 41)]; G_ = [(e_, a) for e_, a in G_ if e_ is not None]; print('gum points', bn_, len(G_)); inn = V(0, -1, 0) if up_ > 0 else RJ @ V(0, 1, 0)
    g1 = np.array([e_[0] - V(np.sin(a), 0, np.cos(a)) * .022 * H + inn * .002 * H for e_, a in G_]); g2 = np.array([e_[0] - V(np.sin(a), 0, np.cos(a)) * .001 * H + inn * .001 * H for e_, a in G_])
    for g_, r_, pl in ((g1, .0165, 'gum'), (g2, .0085, 'lipd')):
        for _ in range(4): g_[1:-1] = (g_[:-2] + 2 * g_[1:-1] + g_[2:]) / 4
        K.hard2(list(g_[::2]), [r_ * H * f_ for f_ in np.interp(np.linspace(0, 1, len(g_[::2])), [0, .12, .88, 1], [.3, 1, 1, .3])], pl, bn_, False, n=64, seg=8)
row(1, 'head', ((.06, .034, .0110), (.19, .038, .0120), (.36, .098, .0190), (.56, .040, .0130), (.78, .050, .0150), (1.02, .044, .0145)))
row(-1, 'jaw', ((.07, .026, .0100), (.22, .030, .0110), (.42, .084, .0175), (.66, .038, .0130), (.92, .044, .0140), (1.2, .040, .0135)))
tg = [h(0, -.205, .020), h(0, -.228, .110), h(0, -.262, .190), h(0, -.290, .255), h(0, -.288, .300), h(0, -.276, .318)]; K.hard2(tg, [.075 * H, .088 * H, .084 * H, .066 * H, .040 * H, .010 * H], 'tongue', 'jaw', False, flat=.34, up=(0, 1, 0), n=28, seg=18)
for p, d in TOE: K.hard2([p - d * .016, p + d * .012 + V(0, .004, 0), p + d * .040 + V(0, .001, 0), p + d * .064 + V(0, -.018, 0)], [.0110, .0122, .0078, .0008], 'claw', 'fcR', n=14, seg=10)
for i, (y, z) in enumerate(((.012, .345), (-.002, .320), (.018, .305), (.000, .290))): q, n = K.hit(h(.02, y, z), V(1, 0, .2), .2); l = (.15, .19, .22, .20)[i]; up = (.14, -.04, .20, -.14)[i]; K.hard2([q - n * .004, q + V(.5, up * .5, .10) * l, q + V(.95, up - .02, -.10) * l, q + V(1.25, up * 1.3 - .10, -.40) * l], [.0014, .0012, .0008, .0002], 'white', 'head', n=14, seg=6)
OL = catmull([(x, y, 0) for x, y in EYES['devil'] + EYES['devil'][:1]], 40)[:, :2] * 1.03; RIM = []
for x, y in OL: p0 = ec + (eq['u'] * x + eq['v'] * y) * eq['z']; RIM.append(K.hit(p0 - eq['d'] * .05 * H, eq['d'], .09 * H)[0])
K.hard2(RIM, [.0044 * H] * len(RIM), 'lid', 'head', n=70, seg=8)
# ============================================================ the storm: only air. Streaks and thin veils of ink turn round nothing, each belt on its own bone
BELT = [.05, .25, .45, .65, .84]; TI = [(.0, .0), (.10, -.05), (.13, -.08), (.12, -.05), (.10, .02)]   # they all lean the same way, so that nothing crosses
for i, u in enumerate(BELT): B(f'ring{i}', 'hips' if u < .75 else 'spine', ax(u))
def belt(i, th, y, out=1., yy=0.):   # a place in belt i: angle, height from its middle, radius factor
    u = BELT[i]; tx, tz = TI[i]; r = float(RAD(np.clip(u + yy, 0, 1))) * out; x, z = np.cos(th) * r, np.sin(th) * r; return ax(u) + V(x, y + tx * x + tz * z, z)
STB, STV, THR = [], [], []
def ink(C, w, bone, to, prof, cc=None, nrm=None, nc=3, kind=None): n0 = len(ST); m = len(C); stroke(C, w, nrm or (lambda t: unit((C[int(t * (m - 1))] - cc) * V(1, 0, 1) + V(0, .30, 0) * .3)), bone, prof=prof, cross=0., kind=int(R0.integers(4)) if kind is None else kind, along=True, cup=.2, nc=nc); to += ST[n0:]; del ST[n0:]
for i, u in enumerate(BELT):
    r0 = float(RAD(u)); hh = (.030, .060, .070, .074, .062)[i]; cc = ax(u); U = R0.uniform
    for k in range((0, 2, 2, 3, 3)[i]):   # thin veils: one sees through them
        th0 = k * 6.283 / max(1, (0, 2, 2, 3, 3)[i]) + i; ln = U(3.0, 4.0); y0 = U(-.4, .4) * hh; C = line([belt(i, th0 + ln * t, y0 + hh * 1.9 * (t - .5), .97 + .12 * t ** 2, .16 * (t - .5)) for t in np.linspace(0, 1, 11)], 20); ink(C, hh * U(.55, .85) * (1 if i > 2 else .55), f'ring{i}', STV, ([0, .2, .5, .8, 1], [.3, .9, 1., .7, .3]), cc, nc=4)
    for k in range((2, 3, 3, 4, 3)[i]):   # torn strokes of the brush
        th0 = U(0, 6.283); ln = U(2.6, 3.8); y0 = U(-.8, .8) * hh; fl = U(.05, .40); C = line([belt(i, th0 + ln * t, y0 + hh * 1.9 * (t - .5), 1. + fl * t ** 3, .16 * (t - .5)) for t in np.linspace(0, 1, 11)], 19); ink(C, hh * U(.22, .42), f'ring{i}', STB, ([0, .14, .40, .72, 1], [.15, .70, 1., .75, .35]), cc)
    for k in range((8, 13, 15, 16, 13)[i]):   # streaks of wind
        th0 = U(0, 6.283); ln = U(2.6, 5.2); y0 = U(-1.1, 1.1) * hh; fl = U(.0, .6); C = line([belt(i, th0 + ln * t, y0 + hh * .62 * ln * (t - .5), 1.02 + fl * t ** 4, .05 * ln * (t - .5)) for t in np.linspace(0, 1, 13)], 24); ink(C, U(.0035, .0100), f'ring{i}', THR, ([0, .2, .5, .8, 1], [.3, .9, 1., .6, .1]), cc, nc=2)
    for k in range((8, 7, 7, 8, 7)[i]):   # spray
        th0 = U(0, 6.283); ln = U(.10, .28); y0 = U(-1.2, 1.2) * hh; o_ = U(1.25, 1.9); C = line([belt(i, th0 + ln * t, y0 + .03 * t, o_ + .15 * t) for t in np.linspace(0, 1, 4)], 5); ink(C, U(.003, .0075), f'ring{i}', THR, ([0, .3, .7, 1], [.2, 1., .8, .1]), cc, nc=2)
for k in range(13):   # where it touches the floor it stirs up a little dust of shadow
    th0 = k * 2.39996; r_ = .055 + .185 * (k * .618 % 1); ln = R0.uniform(1.6, 2.8); up_ = R0.uniform(.01, .05) * r_ / .15; c0 = ax(0.); C = line([V(c0[0], .006, c0[2]) + V(np.cos(th0 + ln * t) * r_ * (1 + .30 * t), up_ * t ** 2, np.sin(th0 + ln * t) * r_ * (1 + .30 * t)) for t in np.linspace(0, 1, 9)], 16); ink(C, R0.uniform(.003, .009), 'ring0', THR if k % 3 else STB, ([0, .2, .5, .8, 1], [.1, .7, 1., .6, .1]), c0, nc=2 if k % 3 else 3)
SW = ((.30, .56, -.95, .52, .044, .02), (.46, .74, -.50, .66, .058, .05), (.62, .86, -.15, .60, .062, -.02), (.78, .93, -.72, .74, .054, .10))   # from u, to u, last angle, reach, width, rise
for k, (u0, u1, a1, rc, w_, ri) in enumerate(SW):   # four long open sweeps that fly far out on one side
    bn = f'veil{k + 1}'; B(bn, 'hips' if u1 < .8 else 'spine', ax(u0)); C = []
    for t in np.linspace(0, 1, 14): u = lerp(u0, u1, min(1, t * 1.4)); r = float(RAD(u)); g_ = smooth(.30, 1., t) ** 1.35 if t > .3 else 0.; rr = lerp(r * 1.02, rc, g_); an = a1 - 3.6 * (1 - t) ** 1.25; C.append(ax(u) + V(np.cos(an) * rr, ri * g_ + .05 * np.sin(6. * t + k) * g_, np.sin(an) * rr))
    C = line(C, 30); c0 = ax(lerp(u0, u1, .6))
    for o_, w2, lst, nc in ((0., w_, STB, 5), (.75, w_ * .50, STB, 3), (-.85, w_ * .40, STV, 3), (1.35, .008, THR, 2), (-1.4, .006, THR, 2), (1.75, .005, THR, 2)):
        t = np.linspace(0, 1, 30); C2 = C + V(0, 1, 0) * (o_ * w_ * (1 + .9 * t ** 2))[:, None]; C2 = C2 if o_ == 0 else C2[int(R0.integers(3, 8)):]; m_ = len(C2)
        ink(C2, w2, bn, lst, ([0, .15, .45, .75, 1], [.10, .60, 1., .85, .40]) if nc > 2 else ([0, .2, .6, 1], [.3, 1., .7, .1]), c0, nrm=lambda t, C2=C2, m_=m_: unit((C2[int(t * (m_ - 1))] - c0) * V(1, 0, 1)) * (1 - .55 * t) + V(0, .8 * t, 0), nc=nc)
# ============================================================ paint
VW = unit(V(.57, .10, .82)); rimv = lambda A, N, q, P: (np.clip(smooth(.55, .08, np.abs(N @ VW)) * .45, 0, 1) * (q[:, 2] < .10), '#4f4596', .02)
def gape(A, N, q, P):   # the inside of the mouth: dark wine, lighter to the front
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; d = np.linalg.norm(((np.c_[x, y, z] - V(0, -.118, .270)) @ rot(17)) / V(.112, .106, .238), axis=1); d2 = np.linalg.norm(((np.c_[x, y, z] - V(0, -.110, .100)) @ rot(17)) / V(.128, .078, .128), axis=1); return smooth(1.05, .98, np.minimum(d, d2)), '#5a1526', .02
throat = lambda A, N, q, P: (gape(A, N, q, P)[0] * smooth(.09, -.05, q[:, 2]) * .8, '#b02a1e', .30)
mcorner = lambda A, N, q, P: (smooth(1.08, .92, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.135, -.135, .080)) / V(.110, .115, .140), axis=1)), '#34101f', .0)
PT = cKDTree(np.array(PAD)); pads = lambda A, N, q, P: (smooth(.036, .024, PT.query(A)[0]) * smooth(-.2, -.5, N[:, 1]), '#8c3f52', .0)
WT = cKDTree(np.array([lerp(a, c, t) + V(0, .0, -.010) for w in WR for a, c in zip(w[:-1], w[1:]) for t in np.linspace(0, 1, 12)])); fold = lambda A, N, q, P: (smooth(.0065, .0030, WT.query(A)[0]) * .75, '#0a0814', 0.)
paw = lambda A, N, q, P: (smooth(AR[2][2] - .02, AR[2][2] + .06, P[:, 2]) * (A[:, 0] > .3) * .75, '#2f2852', .0)
def gum(A, N, q, P): d = np.linalg.norm(((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(0, -.118, .270)) @ rot(17)) / V(.112, .106, .238), axis=1); return smooth(1.10, 1.04, d) * smooth(.94, 1.0, d) * .8, '#2a0f1e', .0
nose = lambda A, N, q, P: (smooth(1.10, .94, np.hypot(q[:, 0] / .046, (q[:, 1] - .072) / .034)) * (q[:, 2] > .37), '#15101f', .0)
crescent = lambda A, N, q, P: (smooth(.008, -.012, moonw(P)) * (P[:, 2] > .02), '#f4f0ff', .35)
muz = lambda A, N, q, P: (smooth(.10, .34, q[:, 2] - .3 * np.maximum(0, q[:, 1] - .12)) * .85, '#3d3560', .0)
K.coat('#141126', '#110e20', '#0d0b18', 'fur', .024, .6, tone=.40, bellyw=.35, nose=None, mouthc='#2a0f1c', rough=.86, marks=[rimv, muz, fold, crescent, mcorner, gum, gape, throat, nose, paw, pads])
dk.ready()
# ============================================================ leaning forward, one paw reaches, one is thrown up
K.pose = dict(spine=[.10, .0, .03], chest=[.10, -.06, .05], neck=[-.02, .10, .0], head=[-.26, .34, .12], jaw=[.0, .0, -.07])
limb_to(('faL', 'fbL', 'fcL'), V(-.580, 1.190, .150), (-.7, -.9, -.2)); limb_to(('faR', 'fbR', 'fcR'), V(.600, .800, .300), (.6, -.9, -.4)); K.pose['fcL'] = [-1.15, 0, .35]; K.pose['fcR'] = [-.12, .1, 0]
extras([strokes(lst=THR, thread=True, main='#15122e', rim='#4a3ca8', hot='#a596f6', glow=.20, name='threads', seed=5., strong=.92), strokes(lst=STV, deep='#05050d', main='#100e26', rim='#2c2468', hot='#5a46c8', glow=.12, dry=.55, edge=.35, fade=.25, name='air', strong=.34, seed=7.), strokes(lst=STB, deep='#05050d', main='#110f2a', rim='#4a3cae', hot='#a596f6', glow=.20, dry=.30, edge=.55, fade=.20, name='storm', strong=.90, seed=2.), strokes(lst=HC_, thread=True, main='#e6e0fa', rim='#f6f2ff', hot='#ffffff', glow=.30, fade=.35, name='crescent', strong=1.), strokes(lst=HA, edge=.14, root=.8, deep='#0a0816', main='#1c1836', rim='#463a90', hot='#7a6cc4', glow=.03, dry=.15, name='fur', strong=1., seed=9.), strokes(lst=HR, edge=.32, root=.8, deep='#0a0816', main='#211c40', rim='#6a58c8', hot='#a394ee', glow=.07, dry=.15, name='furrim', strong=1., seed=12.), strokes(lst=HQ, edge=.60, root=.7, deep='#0a0816', main='#1d1840', rim='#6c5ad0', hot='#b0a2f6', glow=.12, dry=.40, name='crest', seed=4.)])
from wonder import wonder
wonder(K, trace='shadow', heart=(0, .80, .2), pulse=1.4, power='chest', reach=.35)
if __name__ == '__main__':
    K.save(res=.0060, tris=42000); import json; p_ = sys.argv[1] + '.json'; J_ = json.load(open(p_)); J_['whole'] = ['storm']; json.dump(J_, open(p_, 'w'))   # the far model keeps the storm
