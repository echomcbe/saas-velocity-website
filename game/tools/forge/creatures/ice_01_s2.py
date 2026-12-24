"""ICE 1, STAGE 2. IRBISEL, half grown: Irbit's kitten head on legs that are too long. The functions come from ice_01.py, the body is his own.
Power: his neck, where the first small crystals push through the fur; behind, his coat has begun to come undone.
ONE IDEA: his tail wants to become snow and fly away with the wind, so he carries it in his own mouth.
THE MARK that goes through all three stages: the ice ring round one snowflake. Irbit has two bumps, he has half a ring, Irbisar closes it. And the tail that ends as snow: only the tip, then the last third, then the whole cat.
WHAT IS HALF GROWN: long thin legs, paws that are too big for them, narrow chest, horns that only begin to curve, rosettes on the back and still smudges on the legs.
SHAPE MOTIF: the half open ring: horns, and the tail that comes round to his mouth. OUTLINE: a tall narrow cat inside the bow of his own tail."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = open(os.path.join(HERE, 'ice_01.py')).read().split('\n')
def take(a, b, *swap):
    """The lines of ice_01.py from the one that starts with a up to the one that starts with b. swap: (old, new) in that text."""
    i = next(k for k, q in enumerate(SRC) if q.startswith(a)); j = next(k for k, q in enumerate(SRC) if k > i and q.startswith(b)); t = '\n'.join(SRC[i:j])
    for o, n in swap: assert o in t, o; t = t.replace(o, n)
    return '\n' * i + t
def use(*a): return compile(take(*a), 'ice_01.py', 'exec')
exec(use('import sys', "K = Snow("))
K = Snow('ice_01_s2'); b = K.b; B = b.bone
exec(use('def dense_unwrap', '# ================= body')); K.pals['horn']['glow'] = .22
# ================= body: tall and narrow, all legs
H = K.H = .76; K.S, K.L, K.G, K.leg = .80, .38, .2, .80; HC = K.hc = V(0, .955, .700); NK = [V(0, .770, .385), V(0, .860, .520)]; K.nk = NK; K.nb = NK[0]
TAIL = [V(*q) for q in ((0, .755, -.52), (0, .69, -.74), (0, .66, -1.04), (0, .78, -1.36), (0, 1.04, -1.56), (0, 1.36, -1.58), (0, 1.66, -1.48), (0, 1.92, -1.52), (0, 2.10, -1.70))]; TAIL = [TAIL[0] + (q - TAIL[0]) * 1.20 for q in TAIL]; K.tail = TAIL          # so long that he can bite it and a third still flies
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .720, -.34]); B('spine', 'hips', [0, .700, -.04]); B('chest', 'spine', [0, .690, .24]); B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, -.10, -.16) * H); B('jaw', 'head', HC + V(0, -.12, .02) * H)
TL = catmull(TAIL, 121); NT = 8
for i in range(NT): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', TL[i * 15])
FR = [V(.105, .670, .300), V(.150, .430, .175), V(.140, .175, .300), V(.140, .078, .325)]; BK = [V(.085, .735, -.350), V(.170, .475, -.150), V(.150, .262, -.540), V(.150, .078, -.460)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('chest', [0, .655, .265], [.138, .200, .215], .08, rot(-6)); b.ell('chest', [0, .655, .395], [.110, .150, .125], .07); b.cap('spine', [0, .682, .16], [0, .712, -.16], .148, .132, .12); b.ell('hips', [0, .712, -.335], [.136, .150, .180], .09)
b.ell('chest', [.080, .800, .235], [.042, .115, .105], .05, rot(-22, 0, 14))
b.chain(['chest', 'neck', 'neck'], [V(0, .70, .31), NK[0], NK[1], HC + V(0, -.02, -.12)], (.140, .128, .116, .112), .09)
b.cap('faR', FR[0], FR[1], .082, .055, .05); b.ell('faR', lerp(FR[0], FR[1], .45) + V(.006, 0, -.030), [.062, .130, .084], .04, align(FR[1] - FR[0])); b.ell('fbR', FR[1] + V(.003, .006, -.016), [.040, .042, .042], .03); b.cap('fbR', FR[1], FR[2], .055, .038, .035); b.ell('fbR', lerp(FR[1], FR[2], .28) + V(.006, .006, .010), [.052, .092, .058], .03, align(FR[2] - FR[1])); b.cap('fcR', FR[2], FR[3], .042, .054, .035)
b.ell('baR', lerp(BK[0], BK[1], .38) + V(.004, 0, -.035), [.090, .190, .145], .06, align(BK[1] - BK[0])); b.cap('baR', BK[0], BK[1], .108, .062, .05); b.ell('bbR', BK[1] + V(.004, 0, .012), [.046, .046, .044], .03); b.cap('bbR', BK[1], BK[2], .056, .033, .035); b.ell('bbR', lerp(BK[1], BK[2], .30) + V(.004, -.016, -.006), [.050, .105, .056], .035, align(BK[2] - BK[1])); b.ell('bcR', BK[2] + V(0, .008, -.014), [.032, .038, .038], .018); b.cap('bcR', BK[2], BK[3], .038, .050, .03)
K.claws = []; K.toes = []
def bigpaw(bone, j, k):
    """Too big for the leg above it: one broad soft cushion, four round toes."""
    c = V(j[0] + .004, .056 * k, j[2] + .030 * k); b.ell(bone, c, V(.086, .058, .086) * k, .03); b.ell(bone, c + V(0, .034, -.030) * k, V(.054, .046, .056) * k, .035)
    for i in range(4): a = (i - 1.5) / 1.5; q = c + V(a * .068, -.006, .074 - .024 * abs(a) ** 1.6) * k; b.ell(bone, q, V(.0300, .043, .046) * k, .010, rot(0, a * 20)); K.claws.append((bone, q + V(a * .012, -.014, .040) * k, unit(V(a * .34, -.35, 1)), k * .9))
    for i in range(3): a = (i - 1) * .55; b.cut(bone, c + V(a * .072, .028, .112 - .014 * abs(a)) * k, V(.0045, .034, .034) * k, .011, rot(22, a * 20))
bigpaw('fcR', FR[3], 1.10); bigpaw('bcR', BK[3], 1.02)
TR = np.interp(np.linspace(0, 1, 121), [0, .08, .25, .45, .62, .76, .86, .93, 1], [.047, .042, .044, .047, .045, .033, .019, .012, .005])
for i in range(0, 120, 4): b.cap(f'tail{min(NT - 1, i // 15)}', TL[i], TL[min(120, i + 4)], TR[i], TR[min(120, i + 4)], .04)
b.cap('hips', [0, .725, -.40], TAIL[0], .098, .070, .07)
# ================= head: between the child and the hunter
exec(use('c, e = K._c', 'AT, LK =', ("(0, -.008, .312), .064, .050, .06)", "(0, -.008, .308), .064, .050, .06); e('head', (0, .072, -.015), (.218, .180, .222), .06)")))
AT, LK = (.111, .008, .225), unit(V(.43, .04, .89)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .030)), V(.100, .080, .044) * H, .040 * H, rot(0, 26, 6)); b.ell('head', h(*(a_ - LK * .058)), V(.090, .086, .066) * H, .012 * H, rot(0, 26, 0))
EYES['leopard'] = [(-1.06, -.28), (-.65, .28), (-.07, .62), (.53, .66), (1.07, .44), (1.00, -.10), (.53, -.55), (-.13, -.72), (-.72, -.62)]
K.look('leopard', at=AT, look=tuple(LK), size=.086, top='#2f45d8', low='#8ff6ff', tilt=4, lid=0, slit=.41, tall=.38, iris=(.02, -.02, .82), glow=.50)
exec(use('def lid', 'K.nline', ('(1 - .35 * abs(i - 4) / 4), r * H * (1 - .35 * abs(i - 3) / 4)', '(1 - .88 * abs(i - 4) / 4), r * H * (1 - .88 * abs(i - 3) / 4)'), ("lid(.34, .012, -.002, 0, 8, .030)", "lid(.27, .0076, -.002, 0, 8, .026)"), ("[-.122, -.131, -.137, -.134, -.125, -.119, -.122]", "[-.122, -.131, -.137, -.135, -.128, -.123, -.124]"), ("ER = rot(-10, 26, -34); b.ell('head', h(.182, .192, -.020), V(.092, .112, .042) * H, .035, ER); b.cut('head', h(.194, .202, .026), V(.060, .080, .026) * H, .012, ER)", "ER = rot(-9, 26, -40); b.ell('head', h(.186, .192, -.020), V(.100, .124, .042) * H, .035, ER); b.cut('head', h(.198, .202, .026), V(.066, .090, .026) * H, .012, ER)")))
K.nline = catmull([V(0, .69, .28), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0] + V(0, 0, -.02), V(0, .70, .20), V(0, .70, .0), V(0, .71, -.22), V(0, .73, -.42), TAIL[0]], 60)
K.freeze()
from eyes import alive
exec(use('def eye_paint', '# ================= ice tools', ('edge=.13', 'edge=.07'), ("X_('#1a1f6a'), n + (3,)), X_('#6a7cf0')", "X_('#3343b0'), n + (3,)), X_('#98acff')"))); exec(use('def emit', '# ================= HIS RING'))
# ================= HIS RING, half of it: the horns begin to curve, the snowflake hangs between them
icehorn([(.080, .140, .040), (.136, .248, .036), (.214, .340, .002), (.268, .436, -.062), (.276, .530, -.136), (.232, .604, -.204)], [.056, .063, .059, .047, .030, .001], 5, 'horn')
exec(use('def tris', 'FC = '))
FC = h(0, .455, -.060); B('orb0', 'head', FC); v_, m_ = snowflake(FC, frame((.28, .12, 1)), .104 * H, .078); tris(v_, [.3] * len(v_), [0.] * len(v_), 'flake', 'orb0', np.array(m_))
# ================= fur
exec(use('def fuzz', 'for r_, (z, L_, w, m_, a0'))
def ring(o, m_, ph, dirf, L_, w, bn, pal='coat', lift=.12, tip=.06, far=.4, **k):
    for i in range(m_): a = (i + ph) / m_ * 6.283; q = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(o, q, far); (np.linalg.norm(p - o) < .115) and fuzz(p, dirf(q), n, L_, w, bn, pal, lift, tip, rj(.5), mirror=True, **k)
for r_, (z, L_, w, m_, a0, a1) in enumerate(((-.125, .235, .0165, 22, 60, 178), (-.085, .215, .0160, 22, 62, 180), (-.042, .185, .0150, 20, 65, 178), (.002, .150, .0135, 19, 70, 175), (.044, .110, .0120, 16, 80, 167), (.084, .080, .0105, 12, 95, 158))):
    for i in range(m_): a = np.radians(lerp(a0, a1, (i + .5 * (r_ % 2)) / m_)); p, n = K.hit(h(0, -.02, z), V(np.sin(a), np.cos(a), .0)); fuzz(p, V(np.sin(a) * .64, np.cos(a) * .56 - .24, -.68), n, L_ * H, w * H, 'head', 'white', .12, .16, rj(.7))
for r_, t in enumerate(np.linspace(.10, .82, 11)):
    for a in np.linspace(1.90, np.pi, 9) + (.08 if r_ % 2 else 0):
        if a < np.pi + .01: p, T, n = K.aim(K.nline, t, a); fuzz(p, -T * .50 + V(0, -.85 * (1 - np.cos(a)) / 2 - .15, 0), n, .165 - .04 * t, .0150, 'chest' if t < .5 else 'neck', 'white', .10, .13, rj(.6))
for J, J2, bn in ((FR[2], FR[3], 'fcR'), (BK[2], BK[3], 'bcR')):
    for r_, t in enumerate((-.10, .28, .62)): ring(lerp(J, J2, t), 16, .5 * r_, lambda q: q * .32 + V(0, -1, .06), .070, .0095, bn, 'white')
for i in range(6):
    for a in (-.5, -.17, .17, .5): p, n = K.hit(lerp(FR[1], FR[2], -.06 + .5 * i / 6), V(np.sin(a), 0, -np.cos(a)), .3); fuzz(p, V(np.sin(a) * .3, 0, 0) + unit(FR[2] - FR[1]) * .8 + V(0, -.2, -.42), n, .085 - .010 * i, .0110, 'fbR', 'coat', .08, .10, rj(.4))
for r_, z in enumerate(np.linspace(-.12, -.44, 8)):                                                                     # the coat over his haunches begins to come undone and points into the wind
    m_ = 16
    for i in range(m_):
        a = (i + .5 * (r_ % 2)) / (m_ - .5) * 2.0; g = r_ / 7; p, n = K.hit(V(0, .715, z), V(np.sin(a), np.cos(a), .0), .6); (np.linalg.norm(p - V(0, .715, z)) < .24) and fuzz(p, V(.10 * np.sin(a), -.10 - .25 * g, -1.), n, lerp(.085, .165, g) * K.r.uniform(.8, 1.2), .0145, 'spine' if z > -.18 else 'hips', 'coat', .08 + .08 * g, .08 + .12 * g, rj(.9))
TN = unit3(np.gradient(TL, axis=0))
for r_ in range(44):                                                                                                    # the tail, as long as the rest of him
    j = int(3 + r_ * 2.60); c_, T = TL[j], TN[j]; Q_ = align(T); m_ = 16; g = r_ / 43; bn = f'tail{min(NT - 1, j // 15)}'; L_ = np.interp(g, [0, .3, .65, .84, .92, 1], [.088, .092, .094, .074, .056, .070])
    for i in range(m_): a = (i + .5 * (r_ % 2)) / m_ * 6.283; d = Q_[:, 0] * np.cos(a) + Q_[:, 2] * np.sin(a); p, n = K.hit(c_, d, .3); (p[0] > -.004 and K.r.uniform() > smooth(.70, .96, g) * .86) and fuzz(p, T * .92 + d * np.interp(g, [0, .7, .85, .95, 1], [.26, .22, .05, .04, .22]), d, L_, lerp(.0088, .0060, float(smooth(.55, .9, g))), bn, 'coat', .14, .12, rj(.8), mirror=bool(p[0] > .004))
for i in range(5): a = np.radians(lerp(-58, 58, i / 4)); o = h(.194, .198, -.004) + ER @ V(np.sin(a) * .064, np.cos(a) * -.056, .006) * H; fuzz(o, ER @ V(-np.sin(a) * .5, .9, .55), ER @ V(0, 0, 1), .100 * H, .0095 * H, 'head', 'white', .10, .06, mirror=True)
for i in range(3): fuzz(h(.186, .192, -.020) + ER @ V((i - 1) * .016, .112, 0) * H, ER @ V((i - 1) * .25, 1, -.1), ER @ V(0, 0, 1), .12 * H, .0100 * H, 'head', 'coat', .06, .02, mirror=True)
exec(use('def rootfur', "for t, L_, w, off"))
for t, k_, off in ((.80, 1., 0.), (.62, .62, .5)):                                                                      # the first ruff of crystals, no longer than a finger
    for i in range(9):
        a = (i + off) / 9 * 2.55; p, T, n = K.aim(K.nline, t, a); g = np.interp(a, [0, .7, 1.6, 2.5], [.80, 1., .92, .60]) * (1. if i % 2 == 0 else .70) * k_; d = -T * .62 + n * .86 + V(0, .08, 0); shard(p - n * .030, d, T, .200 * g, .026 * g ** .5, 'ice', 'neck', .46, -.14, 0., a > .02)
        for s_ in (-.5, .5):
            if a + s_ * .24 > 0: p2, T2, n2 = K.aim(K.nline, t + .03, a + s_ * .24); fuzz(p2, -T2 * .8 + n2 * .45, n2, .080, .0125, 'neck', 'coat', .10, .10, rj(.5))
HA = unit(V(.50, 1., -.06)); HQ = align(HA); HO = h(.088, .148, .040)
for i in range(24): a = i / 24 * 6.283; d = HQ[:, 0] * np.cos(a) + HQ[:, 2] * np.sin(a); p, n = K.hit(HO + d * .066 * H - HA * .06, HA, .3); fuzz(p - HA * .006, HA + d * .42, d, .040, .0085, 'head', 'white', .08, .0, rj(.6), mirror=True)
K.claw(.34)
# ================= the power gets away from him: a few crystals that have jumped off the ruff
MC = K.nline[int(.70 * (len(K.nline) - 1))]
for q, (x_, y_, z_, L_) in enumerate(((.24, .16, -.10, .115), (-.20, .25, -.14, .135), (.34, .02, -.17, .080), (-.32, .08, -.20, .095), (.12, .33, -.24, .075), (.40, .22, -.30, .055), (-.38, .30, -.32, .060))): c0 = MC + V(x_, y_, z_); B(f'orb{30 + q}', 'neck', c0); shard(c0, unit(V(x_, y_, -.12)) + V(rj(.2), rj(.2), 0), V(0, 0, -1), L_, L_ * .16, 'ice', f'orb{30 + q}', .46, -.04, 0., False, prof=(.02, .66, 1., .80, .44, .0))
OCT = np.array([(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]); OV = np.array([(1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0)], float); FL_ = {}; r = K.r          # the last third of the tail comes apart into flakes
for i in range(1300):
    t = .66 + .34 * r.uniform() ** .80; j = int(t * 120); d = r.normal(size=3); d = unit(d - TN[j] * (d @ TN[j])); g = smooth(.68, 1., t); p = TL[j] + d * (lerp(TR[j], .060, g) * r.uniform(.5, 1.15) + r.exponential(.010 + .040 * g)) + TN[j] * r.uniform(-.02, .02 + .10 * g); s_ = min(.0110, .0043 * np.exp(r.normal() * .5)); FL_.setdefault(f'tail{min(NT - 1, j // 15)}', []).append((p, s_))
for bn, L_ in FL_.items():
    vv, mm = [], []; [(vv.append((p + (OV * s_ * V(1, .8, 1)) @ np.linalg.qr(r.normal(size=(3, 3)))[0])[OCT].reshape(-1, 3)), mm.append(np.tile(p, (8, 1)))) for p, s_ in L_]; vv = np.concatenate(vv); tris(vv, np.repeat(r.uniform(0, 1, len(L_)), 24), np.zeros(len(vv)), 'flake', bn, np.concatenate(mm))
for i in range(26): t = r.uniform(.70, 1.); j = int(t * 120); d = r.normal(size=3); d = unit(d - TN[j] * (d @ TN[j])); v_, m_ = snowflake(TL[j] + d * (TR[j] + r.uniform(.02, .09)), frame(r.normal(size=3)), r.uniform(.014, .028), .085); tris(v_, [.0] * len(v_), [0.] * len(v_), 'flake', f'tail{min(NT - 1, j // 15)}', np.array(m_))
# ================= paint: the first true rosettes on the back, smudges on the legs, blue dusk in the tail
BACK, SIDE, SNOW, SLATE, INK, SHADE = LILAC, PALE, WHITE, X_('#4a56c4'), X_('#161c80'), X_('#b9b2fa')
exec(use('ROS = []', 'def fpt', (".115", ".094"), (".040 * np.interp", ".031 * np.interp")))
exec(use('def fpt', 'def coatcol', ('([(.178, .058), (.203, .064), (.226, .046)], .0095),', ''), ('([(.118, -.050), (.160, -.040), (.200, -.008)], .0080)', '([(.158, -.062), (.186, -.052), (.212, -.026)], .0056)'), ('([(.122, -.086), (.166, -.080), (.208, -.050)], .0080)', '([(.150, -.098), (.180, -.092), (.206, -.070)], .0056)'))); TT = cKDTree(TL)          # no line at the corner of the eye: that looks painted on
def tailat(P): d, j = TT.query(P); return np.where((P[:, 2] < -.56) & (d < .34), j / 120., 0.)
def tailblue(P):
    """Rings like on a snow leopard's tail; they grow wider and bluer towards the end, and then the snow takes the colour away."""
    t = tailat(P); w = .5 + .5 * np.cos(6.283 * 8.5 * t + 1.6 * (noise3(P, 9., 2) - .5)); return (smooth(.10, .62, t) * .18 + smooth(.06, .40, t) * .66 * smooth(lerp(.80, .34, smooth(.15, .6, t)), lerp(1., .62, smooth(.15, .6, t)), w)) * (1 - .90 * smooth(.76, .94, t))
exec(use('def coatcol', 'def furpaint', ('c = mix(c, SNOW, smooth(.44, .12, P[:, 1]))', 'c = mix(c, SNOW, np.maximum(smooth(.44, .12, P[:, 1]), .75 * smooth(.02, .14, tailat(P))))'), ("g = smooth(.30, -.10, P[:, 2] + w1 * .25) * smooth(.40, .55, P[:, 1])", "g = np.maximum(.62 * smooth(-.14, -.62, P[:, 2] + w1 * .25) * smooth(.40, .60, P[:, 1]), tailblue(P))")))
exec(use('def furpaint', '# ================= pose', ('.0085 * (1.05', '.0060 * (1.05'), ("X_('#5a5fc8'), so * .62", "X_('#8f94dc'), so * .40")))
K.coat('#a99cf0', '#dfe2ff', '#ffffff')
# ================= pose: he stands still with one paw up, and holds on to his tail
exec(use('def step', 'K.pose ='))
K.pose = dict(chest=[.02, .06, 0], neck=[.10, .20, 0], head=[-.04, .26, .06], jaw=[.20, 0, 0])
step(FR, 'fR', .10, .09); step(FR, 'fL', -.02, .0); step(BK, 'bR', -.10, .0); step(BK, 'bL', .12, .0); K.pose['fcR'] = [K.pose['fcR'][0] + .45, 0, 0]
def turned(p, names):
    """Where a point of the body is after the turns of these bones (parents first), and how it is turned."""
    M = np.eye(3); T = np.zeros(3); at = {q[0]: V(*q[2]) for q in b.bones}
    for n in names: x, y, z = np.degrees(K.pose[n]); R = rot(0, 0, z) @ rot(0, y) @ rot(x); o = M @ at[n] + T; M, T = R @ M, R @ (T - o) + o
    return M @ V(*p) + T, M
mo, HM = turned(h(0, -.156, .286), ('chest', 'neck', 'head')); sx = HM @ V(1, 0, 0)
WAY = catmull([TAIL[0], V(.14, .70, -.64), V(.32, .62, -.46), V(.375, .555, -.10), V(.345, .570, .30), mo + sx * .22 + V(0, -.10, -.05), mo + sx * .07, mo - sx * .11 + V(0, -.02, .0), mo - sx * .30 + V(0, -.06, -.05), mo - sx * .50 + V(0, .02, -.20), mo - sx * .64 + V(0, .20, -.42), mo - sx * .72 + V(0, .48, -.62)], 900)          # what he holds in his teeth is still tail, what comes out on the other side is snow in the wind; acc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(WAY, axis=0), axis=1))]; at_ = acc[np.argmin(np.linalg.norm(WAY - mo, axis=1))]; J_ = [TL[min(120, i * 15)] for i in range(NT + 1)]; seg = [np.linalg.norm(J_[i + 1] - J_[i]) for i in range(NT)]; print('tail', sum(seg), 'way to the mouth', at_, 'of', acc[-1])
M, o, s0 = np.eye(3), J_[0], 0.
for i in range(NT):          # every bone of the tail is turned until it lies on the way to his mouth
    k = int(np.searchsorted(acc, s0)); far_ = np.linalg.norm(WAY[k:] - o, axis=1); hitk = np.nonzero(far_ >= seg[i])[0]; e_ = WAY[k + hitk[0]] if len(hitk) else o + unit(WAY[-1] - WAY[-20]) * seg[i]; s0 = acc[min(k + (hitk[0] if len(hitk) else 0), 899)]; u_, w_ = unit(M @ (J_[i + 1] - J_[i])), unit(e_ - o); ax = np.cross(u_, w_); sn, cs = np.linalg.norm(ax), u_ @ w_; ax = ax / (sn + 1e-9); X = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); R = np.eye(3) + sn * X + (1 - cs) * X @ X
    K.pose[f'tail{i}'] = [float(np.arctan2(R[2, 1], R[2, 2])), float(np.arcsin(np.clip(-R[2, 0], -1, 1))), float(np.arctan2(R[1, 0], R[0, 0]))]; M = R @ M; o = o + w_ * seg[i]
dense_unwrap([(1.9, lambda c: (c[:, 2] > HC[2] - .10) & (np.linalg.norm(c - HC, axis=1) < .42) & (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .003))])
def blown(A, N, q, P, fall=False): return (np.maximum(smooth(.70, .92, tailat(P)) * (1. if fall else .94), (.42 if fall else .30) * smooth(-.36, -.56, P[:, 2]) * (tailat(P) == 0) * (P[:, 1] > .60)),)
from wonder import wonder
wonder(K, ends=[blown], into='snow', shed=[lambda *q: blown(*q, fall=True)], trace='frost', power=tuple(MC), reach=.45)
K.save(tris=30000, head_tex=1.)
