"""DARK 6. GNARLSTROM, the Loudest Dinner Guest. 1.3 m.
ONE IDEA: a small devil that is only solid down to the breast; below that it is the whirlwind of its own shadow, and the white crescent stays calm in the middle of it.
Power: the crescent on the breast; round it the shadow turns, throws out claws where they are needed, and bites out of the middle.
WHAT CANNOT BE: a storm that stands on one point and has paws. Five belts of ink turn round nothing, each on its own bone (ring0 to ring4).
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
AX = catmull([V(0, .015, -.300), V(0, .140, -.285), V(0, .290, -.215), V(0, .450, -.130), V(0, .620, -.040)], 80); ax = lambda u: AX[int(np.clip(u, 0, 1) * 79)]
RAD = PchipInterpolator([0, .12, .35, .60, .82, 1.], [.025, .085, .180, .260, .275, .215])
B('root', None, [0, 0, 0]); B('hips', 'root', ax(.45)); B('spine', 'hips', ax(.75)); B('chest', 'spine', [0, .780, .040]); B('neck', 'chest', [0, .950, .110]); B('head', 'neck', HC + V(0, -.08, -.12) * H); B('jaw', 'head', HC + V(0, -.12, .02) * H)
K.nk = [V(0, .950, .110)]; K.nb = K.nk[0]
AR = [V(.215, .890, .020), V(.380, .710, .000), V(.420, .650, .240)]; q = 'chest'
for k, j in zip('abc', AR): K.pair('f' + k, q, j); q = 'f' + k
E_ = lambda bn, q, r, k, R=None: b.ell(bn, V(*q), list(r), k, R)
E_('chest', (0, .800, .020), (.225, .200, .205), .10, rot(28)); E_('chest', (.130, .880, .040), (.120, .110, .125), .08); E_('spine', (0, .660, -.010), (.215, .170, .200), .12, rot(16)); b.cap('neck', V(0, .90, .05), V(0, 1.06, .17), .190, .185, .10)
for i in range(16):   # a closed dark heart for the storm, so that there is never a hole between the strokes
    u0, u1 = i / 16, (i + 1) / 16; b.cap('hips' if u1 < .75 else 'spine', ax(u0), ax(u1), float(RAD(u0)) * .72, float(RAD(u1)) * .72, .04)
b.cap('faR', AR[0], AR[1], .098, .078, .06); E_('faR', lerp(AR[0], AR[1], .35), (.095, .125, .100), .05, align(AR[1] - AR[0])); b.cap('fbR', AR[1], AR[2], .082, .072, .05); E_('fbR', lerp(AR[1], AR[2], .35), (.088, .130, .088), .05, align(AR[2] - AR[1]))
W = AR[2]; E_('fcR', W + V(0, -.004, .035), (.078, .058, .072), .03)
TOE = []
for i, a in enumerate((-.62, -.20, .22, .64)): d = V(np.sin(a), -.10, np.cos(a)); s0 = W + V(np.sin(a) * .045, .006, .060); s1 = s0 + d * .062 + V(0, .012, 0); s2 = s1 + d * .044 + V(0, -.020, 0); b.cap('fcR', s0, s1, .031, .030, .010); b.cap('fcR', s1, s2, .030, .024, .006); TOE.append((s2, unit(d + V(0, -.35, 0))))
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
K.my = lambda P: K.hc[1] - .085 * H - .42 * (P[:, 2] - K.hc[2] - .06 * H)   # through the open mouth: above it the skin follows the head, below it the jaw
K.mz = (9., 9.1);  K.nos = []; b.cut('head', h(.024, .068, .420), V(.012, .009, .016) * H, .006 * H, rot(0, 30, -20))
b.ell('head', h(.165, .190, -.050), V(.070, .055, .045) * H, .040 * H)
K.freeze()
NL = catmull([V(0, .84, .02), V(0, .95, .09), HC - V(0, .02, .02)], 60); BL = catmull([V(0, 1.0, .08), V(0, .86, .03), V(0, .72, .0), V(0, .56, -.05)], 60); K.nline, K.bline = NL, BL
# ============================================================ fur: everything stands in every direction
R0 = np.random.default_rng(6); J = lambda k=.15: 1 + R0.uniform(-k, k); HA, HS, HC_, HQ, HW = [], [], [], [], []; uh = lambda q: (q - K.hc) / H
def hair(q, n, d, L_, w, bone, d2=None, mirror=True, cross=0., to=None, sink=.010, m=6, prof=([0, .15, .45, .8, 1], [.70, .95, 1., .85, .55]), lift=.010):
    d = unit(V(*d)); d2 = d if d2 is None else unit(V(*d2)); n0 = len(ST); stroke([q - n * sink, q + d * L_ * .34 + n * lift * .6, q + lerp(d, d2, .6) * L_ * .68 + n * lift, q + lerp(d, d2, .9) * L_], w, n, bone, mirror, prof=prof, cross=cross, kind=int(R0.integers(4)), m=m, cup=.10, nc=3); (HA if to is None else to).extend(ST[n0:]); del ST[n0:]
CR = catmull([V(-.185, .900, 0), V(-.158, .795, 0), V(-.075, .724, 0), V(.035, .714, 0), V(.138, .775, 0), V(.182, .880, 0)], 41)   # the crescent, a young moon lying on its back
CP = []
for x, y, _ in CR: q, n = K.hit(V(x, y, .0), V(x * .6, -.05, 1), .5); CP.append((q, n))
CT = cKDTree(np.array([q for q, n in CP])); moonw = lambda q: CT.query(q)[0] - .066 * np.sin(np.pi * (CT.query(q)[1] + 1) / 42) ** .6
eq = K.dec[0]; ec = eq['o']
for i in range(1000):   # the head: short on the nose, long and wild behind
    z_ = 1 - 2 * (i + .5) / 1000; a = i * 2.39996; n0 = V(np.sqrt(1 - z_ * z_) * np.cos(a), np.sqrt(1 - z_ * z_) * np.sin(a), z_)
    if n0[0] < -.004: continue
    q, n = K.hit(h(0, .06, .03), n0, .42); u = uh(q); dd = q - ec; ex, ey = dd @ eq['u'] / eq['z'], dd @ eq['v'] / eq['z']
    if (abs(ex) < 1.32 and -.92 < ey < .86 and u[2] > .02) or (u[2] > .355 and u[1] > .02) or u[1] < -.03 or (n[1] < -.2 and u[2] > .1) or u[2] < -.27: continue
    g = np.linalg.norm(u - V(0, .07, .39)); hair(q, n, (u - V(0, .05, .42)) * V(1., .9, 1) + V(0, .10 * g, 0), (.026 + .15 * g ** 1.35) * J(.25), .0095 + .022 * g, 'head', None, u[0] > .012, sink=.003, lift=.004 + .05 * g ** 2)
for i in range(420):   # the lower jaw from outside
    z_ = 1 - 2 * (i + .5) / 420; a = i * 2.39996; n0 = V(np.sqrt(1 - z_ * z_) * np.cos(a), np.sqrt(1 - z_ * z_) * np.sin(a), z_)
    if n0[0] < -.004 or n0[1] > .5: continue
    q, n = K.hit(h(0, -.315, .165), n0, .30); u = uh(q)
    if n[1] > .15 or u[2] < -.04 or field(K.base, h(0, -.315, .165)[None])[0] > 0 or n @ (RJ @ V(0, 1, 0)) > .1: continue
    hair(q, n, RJ @ V(n[0] * .4, -.2, -1.), .060 * J(.25) * (1.3 - 1.4 * u[2]), .014, 'jaw', None, u[0] > .012, sink=.003, lift=.004)
for i, t in enumerate(np.linspace(.92, .0, 9)):   # neck, throat, shoulders, breast
    for a in np.linspace(0, 3.14, 13) - (.12 if i % 2 else 0):
        a = abs(a); q, T, n = K.aim(NL, t, a, .6)
        if abs(q[0]) > .28 or moonw(q) < .02: continue
        o_ = NL[int(t * 59)]; d_ = np.linalg.norm(q - o_)
        if d_ > .235 or (uh(q)[1] < -.10 and uh(q)[2] > .10): continue   # that is the lower jaw, not the throat: it would hang in the air when the head turns
        near = smooth(.0, .16, moonw(q)) if q[2] > .05 else 1.
        if q[2] > .05 and moonw(q + V(0, -.15 * (.35 + .65 * near), .02)) < .012: continue
        hair(q, n, -T + V(0, -.5 * (a > 1), 0) + n * .30, .17 * J(.25) * (.35 + .65 * near), .036, 'neck' if t > .4 else 'chest', -T + n * (.9 if a < 1.2 else .25) + V(0, .5 if a < 1.2 else -.4, 0), a < 3.1, .4 if a < 1.2 else 0.)
for i, t in enumerate(np.linspace(.05, 1., 9)):
    for a in np.linspace(0, 3.14, 15) - (.11 if i % 2 else 0):
        a = abs(a); q, T, n = K.aim(BL, t, a, .5)
        if abs(q[0]) > .27 or moonw(q) < .006: continue
        near = smooth(.0, .16, moonw(q)) if q[2] > .05 else 1.
        if q[2] > .05 and moonw(q + V(0, -.13 * (.35 + .65 * near), .02)) < .008: continue
        hair(q, n, V(0, -1, 0) + n * .30 + V(0, 0, -.3 if a < 1.6 else 0), .15 * J(.25) * (.35 + .65 * near), .036, 'chest' if t < .55 else 'spine', V(0, -1, 0) + n * (.8 if a < 1.6 else .2), a < 3.1, .4 if a < 1.4 else 0.)
for k in range(300):   # the white crescent: fur as well, combed along the moon
    s_ = (k + .5) / 300; j = int(s_ * 40); w = .066 * np.sin(np.pi * (j + 1) / 42) ** .6; x, y, _ = CR[j]; T = unit(CR[min(40, j + 1)] - CR[max(0, j - 1)]); N2 = V(-T[1], T[0], 0); o = (k * .618) % 1 * 2 - 1; q, n = K.hit(V(x, y, 0) + N2 * w * o * .88, V(x * .6, -.05, 1), .5); sg = 1 if x > 0 else -1
    hair(q, n, T * sg + V(0, -.25, 0), .085 * J(.25) * (.40 + .60 * np.sin(np.pi * s_)), .0068, 'chest', None, False, to=HC_, sink=.002, lift=.008, prof=([0, .2, .5, 1], [.6, 1., .8, .2]))
LIMB = dict(faR=(AR[0], AR[1], .115), fbR=(AR[1], AR[2], .125))
for bn, (P0, P1, far) in LIMB.items():
    D = unit(P1 - P0); u_ = unit(np.cross(D, V(0, .3, 1))); w_ = np.cross(D, u_)
    for i in range(8):
        o = lerp(P0, P1, .05 + 1.0 * i / 8)
        for a in np.arange(10) / 10 * 6.283 + .31 * (i % 2):
            n0 = u_ * np.cos(a) + w_ * np.sin(a); q, n = K.hit(o, n0, .18)
            if np.linalg.norm(q - o) > .150 or (bn == 'faR' and (q[0] < .19 or (i < 6 and (n[1] < -.1 or n[0] < .15 and n[1] < .5)))): continue
            hair(q, n, D + n * .18, .120 * J(.2) * (1 if bn == 'faR' else 1 - .35 * i / 8), .036, bn, D + n * (.5 if n[1] < 0 and n[2] < .3 else .1), True)
# the crest: spikes that never lie down
for i in range(9):
    t = i / 8
    for x in ((0., .075) if i % 2 == 0 else (.038, .115)): q, n = K.hit(h(x, .08, .080 - .034 * i * 1.1), V(x * 1.8, 1, -.1 - .10 * i), .45); d = unit(n + V(x * 3.0, .25, -.55)); hair(q, unit(np.cross(d, V(1, 0, .2)) + V(.1, 0, 0)), d, (.17 + .13 * np.sin(np.pi * (t * .8 + .15))) * J(.18), .034, 'head', d + V(x * 1.5, .15, -.75), x > .01, .8, to=HQ, m=9, prof=([0, .12, .4, .75, 1], [.8, 1., .78, .36, .10]), lift=0.)
for i in range(12):
    t = i / 11; z0 = NL[int((1 - t) * 40) + 10] if i < 6 else BL[int((i - 6) * 7)]
    for a in (0., .55, 1.05): q, T, n = K.aim(NL if i < 6 else BL, (.80 - .13 * i) if i < 6 else (i - 6) * .12, a, .6); d = unit(n + V(.5 * a, .2, -.7)); hair(q, unit(np.cross(d, V(1, 0, .2)) + V(.1, 0, 0)), d, (.26 - .008 * i) * J(.2), .040, ('neck' if i < 4 else 'chest'), d + V(.3 * a, .1, -.7), a > .1, .8, to=HQ, m=9, prof=([0, .12, .4, .75, 1], [.8, 1., .78, .36, .10]), lift=0.)
# ears: round, small, red like coals inside
K.pal('earin', ['#7a1c2c', '#e0404a', '#3a1020'], rim='#2a1836', rimw=.10, glow=.10, rough=.85); K.pal('earout', ['#0b0a16', '#141024'], rough=.9)
EC, EW, EF, ES = dish((.158, .195, -.045), (.262, .395, -.095), .092, (.36, .05, 1.), cup=.50, m=18, n=11, prof=([0, .15, .4, .68, .88, 1], [.62, .84, 1., .90, .58, .0])); eu = unit(EC[-1] - EC[0])
for x in np.linspace(-.75, .75, 7): hair(EC[2] + ES * EW[2] * x - EF * .30 * EW[2] * (1 - x * x), EF, eu + ES * (-x * .25) + EF * .35, .085 * J(.3), .012, 'head', lift=.002)
for sg in (-1, 1):
    for j in range(1, 17): o = EC[j] + ES * EW[j] * sg * .97 + EF * EW[j] * .17; hair(o - ES * sg * .006, EF, ES * sg * .6 + eu - EF * .25, .040 * J(.35), .011, 'head', sink=.0, lift=.001)
for j in range(1, 15, 2):
    for x in np.linspace(-.8, .8, 5): hair(EC[j] + ES * EW[j] * x + EF * (.20 * EW[j] - .58 * EW[j] * (1 - x * x) - .012 * H), -EF, eu, .07, .018, 'head', sink=0., lift=.002)
# teeth and claws, whiskers
K.pal('tooth', ['#6d6480', '#d9d2dc', '#fbf6f0'], rough=.30); K.pal('claw', ['#3a3252', '#a9a2cc', '#f1edff'], glow=.06, rough=.30); K.pal('tongue', ['#7a2036', '#d2485c', '#ea6c78', '#d85a6a'], rough=.35); K.pal('white', ['#8a80c0', '#d9d4f2', '#f2f0ff'], glow=.05, rough=.5); K.pal('lid', ['#2c2650', '#383062', '#2c2650'], rough=.22)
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
row(1, 'head', ((.06, .034, .0110), (.19, .038, .0120), (.36, .098, .0190), (.56, .040, .0130), (.78, .050, .0150), (1.02, .044, .0145)))
row(-1, 'jaw', ((.07, .026, .0100), (.22, .030, .0110), (.42, .084, .0175), (.66, .038, .0130), (.92, .044, .0140), (1.2, .040, .0135)))
tg = [h(0, -.225, .040), h(0, -.262, .130), h(0, -.300, .215), h(0, -.318, .285), h(0, -.322, .310)]; K.hard2(tg, [.055 * H, .060 * H, .056 * H, .036 * H, .008 * H], 'tongue', 'jaw', False, flat=.42, n=24, seg=16)
for p, d in TOE: K.hard2([p - d * .014, p + d * .024 + V(0, .006, 0), p + d * .054 + V(0, -.004, 0), p + d * .074 + V(0, -.022, 0)], [.0150, .0145, .0085, .0008], 'claw', 'fcR', n=14, seg=10)
for i, (y, z) in enumerate(((.012, .345), (-.002, .320), (.018, .305), (.000, .290))): q, n = K.hit(h(.02, y, z), V(1, 0, .2), .2); l = (.15, .19, .22, .20)[i]; up = (.14, -.04, .20, -.14)[i]; K.hard2([q - n * .004, q + V(.5, up * .5, .10) * l, q + V(.95, up - .02, -.10) * l, q + V(1.25, up * 1.3 - .10, -.40) * l], [.0014, .0012, .0008, .0002], 'white', 'head', n=14, seg=6)
OL = catmull([(x, y, 0) for x, y in EYES['devil'] + EYES['devil'][:1]], 40)[:, :2] * 1.03; RIM = []
for x, y in OL: p0 = ec + (eq['u'] * x + eq['v'] * y) * eq['z']; RIM.append(K.hit(p0 - eq['d'] * .05 * H, eq['d'], .09 * H)[0])
K.hard2(RIM, [.0044 * H] * len(RIM), 'lid', 'head', n=70, seg=8)
# ============================================================ the storm: five belts of ink, each turns on its own bone
BELT = [.10, .28, .47, .66, .86]; TI = [(.16, .10), (-.20, .16), (.22, -.10), (-.14, -.18), (.12, .10)]
for i, u in enumerate(BELT): B(f'ring{i}', 'hips' if u < .75 else 'spine', ax(u))
def belt(i, th, y, out=1., yy=0.):   # a place in belt i: angle, height from its middle, radius factor
    u = BELT[i]; tx, tz = TI[i]; r = float(RAD(np.clip(u + yy, 0, 1))) * out; x, z = np.cos(th) * r, np.sin(th) * r; return ax(u) + V(x, y + tx * x + tz * z, z)
STB, THR = [], []
for i, u in enumerate(BELT):
    r0 = float(RAD(u)); n_ = (4, 6, 7, 8, 7)[i]; hh = (.050, .066, .080, .086, .074)[i]
    for k in range(n_):
        th0 = k / n_ * 6.283 + i * .7 + R0.uniform(-.15, .15); ln = R0.uniform(1.5, 2.4); y0 = R0.uniform(-.5, .5) * hh; o0 = R0.uniform(.92, 1.04); fl = R0.uniform(.08, .38); n0 = len(ST)
        P = [belt(i, th0 + ln * t, y0 + hh * 2.1 * (t - .5), o0 * (1 + fl * t ** 2.2), .16 * (t - .5)) for t in np.linspace(0, 1, 9)]; C = line(P, 26); cc = ax(u); stroke(C, hh * R0.uniform(.45, 1.15), lambda t, C=C, cc=cc: unit((C[int(t * 25)] - cc) * V(1, .0, 1) + V(0, .35, 0)), f'ring{i}', prof=([0, .14, .40, .72, 1], [.25, .80, 1., .70, .20]), cross=0., kind=k % 4, along=True, cup=.25, nc=5); STB += ST[n0:]; del ST[n0:]
    for k in range((5, 7, 9, 10, 9)[i]):   # threads that are thrown off
        th0 = R0.uniform(0, 6.283); ln = R0.uniform(1.0, 1.8); n0 = len(ST); y0 = R0.uniform(-1, 1) * hh; P = [belt(i, th0 + ln * t, y0 + .10 * t, 1.02 + .75 * t ** 1.8) for t in np.linspace(0, 1, 8)]; C = line(P, 20); cc = ax(u); stroke(C, .020 * (.6 + r0 * 2.), lambda t, C=C, cc=cc: unit((C[int(t * 19)] - cc) * V(1, 0, 1)), f'ring{i}', prof=([0, .12, .4, .7, 1], [.5, 1., .6, .25, .06]), cross=.7, kind=k % 4, along=True, nc=3); THR += ST[n0:]; del ST[n0:]
for i, th, sz in ((3, .95, 1.), (2, 2.55, .86), (1, .15, .74), (4, 3.9, .9), (2, 5.3, .8)):   # claws come out of it where they are needed: a stroke that ends in three hooks
    pt = lambda t, y=0., o=0.: belt(i, th - 1.5 + 1.5 * t, .02 + y, 1.0 + .42 * t ** 2 + o); C = line([pt(t) for t in np.linspace(0, 1, 8)], 22); cc = ax(BELT[i]); n0 = len(ST); stroke(C, .050 * sz, lambda t, C=C, cc=cc: unit((C[int(t * 21)] - cc) * V(1, 0, 1)), f'ring{i}', prof=([0, .2, .7, 1], [.3, .8, 1., .80]), cross=.7, kind=1, along=True, nc=5); STB += ST[n0:]; del ST[n0:]
    d = unit(C[-1] - C[-4]); nn = unit((C[-1] - cc) * V(1, 0, 1))
    for y in (-1, 0, 1): p = C[-1] + V(0, y * .030 * sz, 0) - d * .040 * sz; dd = unit(d + V(0, y * .30, 0)); K.hard2([p, p + dd * .045 * sz + nn * .012 * sz, p + dd * .085 * sz + nn * .004 * sz, p + dd * .112 * sz - nn * .022 * sz], [.0150 * sz, .0145 * sz, .0085 * sz, .0008], 'claw', f'ring{i}', False, n=14, seg=10)
# ============================================================ paint
VW = unit(V(.57, .10, .82)); rimv = lambda A, N, q, P: (np.clip(smooth(.55, .08, np.abs(N @ VW)) * .30, 0, 1) * (q[:, 2] < .10), '#4f4596', .02)
def gape(A, N, q, P):   # the inside of the mouth: dark wine, lighter to the front
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; d = np.linalg.norm(((np.c_[x, y, z] - V(0, -.118, .270)) @ rot(17)) / V(.112, .106, .238), axis=1); d2 = np.linalg.norm(((np.c_[x, y, z] - V(0, -.110, .100)) @ rot(17)) / V(.128, .078, .128), axis=1); return smooth(1.05, .98, np.minimum(d, d2)), '#5a1526', .02
def gum(A, N, q, P): d = np.linalg.norm(((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(0, -.118, .270)) @ rot(17)) / V(.112, .106, .238), axis=1); return smooth(1.10, 1.04, d) * smooth(.94, 1.0, d) * .8, '#2a0f1e', .0
nose = lambda A, N, q, P: (smooth(1.10, .94, np.hypot(q[:, 0] / .046, (q[:, 1] - .072) / .034)) * (q[:, 2] > .37), '#2b2342', .0)
crescent = lambda A, N, q, P: (smooth(.008, -.012, moonw(P)) * (P[:, 2] > .02), '#f4f0ff', .35)
muz = lambda A, N, q, P: (smooth(.16, .36, q[:, 2]) * .45, '#2a2542', .0)
K.coat('#0c0b16', '#0a0912', '#07060d', 'fur', .024, .6, tone=.40, bellyw=.35, nose=None, mouthc='#2a0f1c', rough=.86, marks=[rimv, muz, crescent, gum, gape, nose])
dk.ready()
# ============================================================ leaning forward, one paw reaches, one is thrown up
K.pose = dict(spine=[.10, .0, .03], chest=[.10, -.06, .05], neck=[-.02, .10, .0], head=[-.30, .34, .10])
limb_to(('faL', 'fbL', 'fcL'), V(-.580, 1.190, .150), (-.7, -.9, -.2)); limb_to(('faR', 'fbR', 'fcR'), V(.600, .800, .300), (.6, -.9, -.4)); K.pose['fcL'] = [-1.15, 0, .35]; K.pose['fcR'] = [-.12, .1, 0]
extras([strokes(lst=THR, thread=True, main='#0b0a18', rim='#3a2f86', hot='#a596f6', glow=.22, name='threads', seed=5.), strokes(lst=STB, deep='#05050d', main='#110f2a', rim='#5a46c8', hot='#b9a8ff', glow=.26, dry=.40, name='storm', seed=2.), strokes(lst=HC_, thread=True, main='#e6e0fa', rim='#f6f2ff', hot='#ffffff', glow=.30, fade=.35, name='crescent', strong=1.), strokes(lst=HA, edge=.12, root=.8, deep='#06050d', main='#13111f', rim='#2c2650', hot='#6a5fae', glow=.02, dry=.15, name='fur', strong=1., seed=9.), strokes(lst=HQ, edge=.60, root=.7, deep='#05040c', main='#110f22', rim='#4a3ca0', hot='#a596f0', glow=.10, dry=.55, name='crest', seed=4.)])
from wonder import wonder
wonder(K, trace='shadow', heart=(0, .80, .2), pulse=1.4, power='chest', reach=.35)
if __name__ == '__main__': K.save(res=.0060, tris=42000)
