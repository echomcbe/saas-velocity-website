"""ICE 1, STAGE 1. IRBIT, the kitten that will be Irbisar. He uses his father's tools: the functions come from ice_01.py, the body is his own.
Power: two bumps of ice that have just broken through between his ears; between them hangs his first snowflake.
ONE IDEA: he has caught a snowflake with his horns and does not know yet how he did it. One paw is up, he wants to touch it.
THE MARK that goes through all three stages: ice horns with one snowflake that never lands, and a tail that ends as snow.
WHAT IS STILL A CHILD: head as wide as the chest, big round eyes, thick short legs on snowshoe paws, no rosettes yet, only grey smudges as if somebody had wiped over them, down in place of a mane.
SHAPE MOTIF: round, and the curl of the tail. OUTLINE: a ball on four paws under a question mark of fur."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = open(os.path.join(HERE, 'ice_01.py')).read().split('\n')
def take(a, b, *swap):
    """The lines of ice_01.py from the one that starts with a up to the one that starts with b. swap: (old, new) in that text."""
    i = next(k for k, q in enumerate(SRC) if q.startswith(a)); j = next(k for k, q in enumerate(SRC) if k > i and q.startswith(b)); t = '\n'.join(SRC[i:j])
    for o, n in swap: assert o in t, o; t = t.replace(o, n)
    return '\n' * i + t
def use(*a): return compile(take(*a), 'ice_01.py', 'exec')
exec(use('import sys', "K = Snow("))
K = Snow('ice_01_s1'); b = K.b; B = b.bone
exec(use('def dense_unwrap', '# ================= body'))
K.pal('horn', ['#a9b8ff', '#4f74f0', '#5fc0fa', '#a6ecff', '#f2feff'], glow=.34); K.pals['horn'].update(ice=1., crack=.10, rimr=(.86, 1.02))
# ================= body: a ball of down on four thick paws
H = K.H = .86; K.S, K.L, K.G, K.leg = .44, .24, .2, .44; HC = K.hc = V(0, .640, .455); NK = [V(0, .480, .215), V(0, .565, .335)]; K.nk = NK; K.nb = NK[0]
TAIL = [V(*q) for q in ((0, .46, -.37), (0, .43, -.53), (0, .45, -.73), (0, .62, -.90), (0, .86, -.95), (0, 1.09, -.87), (0, 1.22, -.68), (0, 1.17, -.49), (0, 1.03, -.45))]; K.tail = TAIL
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .43, -.22]); B('spine', 'hips', [0, .43, -.03]); B('chest', 'spine', [0, .43, .14]); B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, -.10, -.16) * H); B('jaw', 'head', HC + V(0, -.12, .02) * H)
TL = catmull(TAIL, 121); NT = 8
for i in range(NT): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', TL[i * 15])
FR = [V(.105, .385, .185), V(.142, .250, .120), V(.138, .120, .195), V(.138, .058, .205)]; BK = [V(.090, .400, -.215), V(.160, .245, -.115), V(.145, .135, -.300), V(.145, .058, -.250)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('chest', [0, .385, .175], [.165, .168, .175], .08); b.cap('spine', [0, .392, .10], [0, .398, -.12], .164, .168, .10); b.ell('spine', [0, .325, -.04], [.160, .130, .20], .09); b.ell('hips', [0, .402, -.225], [.172, .172, .172], .08)
b.chain(['chest', 'neck', 'neck'], [V(0, .41, .18), NK[0], NK[1], HC + V(0, -.02, -.10)], (.160, .150, .140, .135), .09)
b.cap('faR', FR[0], FR[1], .090, .076, .05); b.cap('fbR', FR[1], FR[2], .074, .064, .035); b.cap('fcR', FR[2], FR[3], .066, .078, .035)
b.ell('baR', lerp(BK[0], BK[1], .45) + V(.006, 0, -.030), [.092, .150, .130], .06, align(BK[1] - BK[0])); b.cap('baR', BK[0], BK[1], .105, .080, .05); b.cap('bbR', BK[1], BK[2], .072, .052, .035); b.ell('bcR', BK[2] + V(0, .006, -.012), [.050, .050, .050], .02); b.cap('bcR', BK[2], BK[3], .056, .070, .03)
K.claws = []; K.toes = []
def mitten(bone, j, k):
    """A kitten paw: one round cushion, four short toes that are only just parted, claws still asleep."""
    c = V(j[0] + .004, .056 * k, j[2] + .026 * k); b.ell(bone, c, V(.092, .062, .084) * k, .03)
    for i in range(4): a = (i - 1.5) / 1.5; b.ell(bone, c + V(a * .064, -.008, .064 - .020 * abs(a) ** 1.6) * k, V(.032, .043, .040) * k, .014, rot(0, a * 20))
    for i in range(3): a = (i - 1) * .55; b.cut(bone, c + V(a * .068, .022, .104 - .012 * abs(a)) * k, V(.0042, .032, .026) * k, .012, rot(20, a * 20))
mitten('fcR', FR[3], 1.20); mitten('bcR', BK[3], 1.12)
TR = np.interp(np.linspace(0, 1, 121), [0, .10, .30, .55, .75, .92, 1], [.070, .072, .088, .104, .098, .058, .012])
for i in range(0, 120, 4): b.cap(f'tail{min(NT - 1, i // 15)}', TL[i], TL[min(120, i + 4)], TR[i], TR[min(120, i + 4)], .04)
b.cap('hips', [0, .41, -.28], TAIL[0], .100, .074, .06)
# ================= head: his father's, but rounder, with a short nose and big eyes
exec(use('c, e = K._c', 'AT, LK =', ("c('head', (0, .060, .185), (0, -.008, .312), .064, .050, .06)", "c('head', (0, .050, .175), (0, -.012, .300), .062, .048, .07); e('head', (0, .085, -.010), (.222, .185, .222), .06); e('head', (.128, -.070, .110), (.092, .088, .108), .07)"), ("e('jaw', (0, -.150, .280), (.044, .033, .052), .03)", "e('jaw', (0, -.122, .266), (.058, .036, .056), .05); e('jaw', (0, -.112, .230), (.090, .040, .060), .05)"), ("(.045, -.086, .302), (.057, .051, .068)", "(.044, -.088, .288), (.058, .052, .066)")))
AT, LK = (.110, -.004, .226), unit(V(.40, .05, .90)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .030)), V(.110, .092, .044) * H, .040 * H, rot(0, 24, 4)); b.ell('head', h(*(a_ - LK * .058)), V(.098, .096, .066) * H, .012 * H, rot(0, 24, 0))
EYES['leopard'] = [(-1.02, -.20), (-.66, .40), (-.08, .74), (.52, .74), (1.02, .36), (1.00, -.22), (.56, -.66), (-.10, -.82), (-.70, -.66)]
K.look('leopard', at=AT, look=tuple(LK), size=.092, top='#2f45d8', low='#8ff6ff', tilt=3, lid=0, slit=.46, tall=.46, iris=(.00, .00, .92), glow=.42)
exec(use('def lid', 'K.nline', ('(1 - .35 * abs(i - 4) / 4), r * H * (1 - .35 * abs(i - 3) / 4)', '(1 - .88 * abs(i - 4) / 4), r * H * (1 - .88 * abs(i - 3) / 4)'), ("lid(.34, .012, -.002, 0, 8, .030)", "lid(.23, .0066, -.002, 0, 8, .024)"), ('V(.0062, .0030, .110) * H, .006 * H', 'V(.0002, .0002, .0002) * H, .0001 * H'), ("ER = rot(-10, 26, -34); b.ell('head', h(.182, .192, -.020), V(.092, .112, .042) * H, .035, ER); b.cut('head', h(.194, .202, .026), V(.060, .080, .026) * H, .012, ER)", "ER = rot(-8, 24, -36); b.ell('head', h(.182, .192, -.020), V(.100, .118, .044) * H, .035, ER); b.cut('head', h(.194, .202, .026), V(.066, .084, .026) * H, .012, ER)")))
K.nline = catmull([V(0, .40, .16), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0] + V(0, 0, -.02), V(0, .43, .12), V(0, .41, .0), V(0, .41, -.14), V(0, .43, -.27), TAIL[0]], 60)
K.freeze()
from eyes import alive
exec(use('def eye_paint', '# ================= ice tools', ('edge=.13', 'edge=.07'), ("X_('#1a1f6a'), n + (3,)), X_('#6a7cf0')", "X_('#3343b0'), n + (3,)), X_('#98acff')"))); exec(use('def emit', '# ================= HIS RING'))
# ================= HIS RING, not yet: two bumps of ice, and the first snowflake between them
icehorn([(.074, .140, .056), (.100, .222, .058), (.130, .300, .040), (.150, .362, .000)], [.056, .064, .050, .004], 2, 'horn')
exec(use('def tris', 'FC = '))
FC = h(0, .405, .040); B('orb0', 'head', FC); v_, m_ = snowflake(FC, frame((.30, .10, 1)), .084 * H, .085); tris(v_, [.3] * len(v_), [0.] * len(v_), 'flake', 'orb0', np.array(m_))
# ================= down
exec(use('def fuzz', 'for bone, c_, k_'))
def ring(o, m_, ph, dirf, L_, w, bn, pal='coat', lift=.12, tip=.06, far=.4, **k):
    for i in range(m_): a = (i + ph) / m_ * 6.283; q = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(o, q, far); (np.linalg.norm(p - o) < .115) and fuzz(p, dirf(q), n, L_, w, bn, pal, lift, tip, rj(.5), mirror=True, **k)
for r_, (z, L_, w, m_, a0, a1) in enumerate(((-.100, .165, .0140, 23, 60, 178), (-.065, .155, .0135, 23, 62, 180), (-.025, .140, .0130, 22, 64, 178), (.015, .120, .0120, 20, 70, 176), (.052, .095, .0110, 17, 80, 168), (.088, .070, .0095, 13, 96, 154))):          # round fluffy cheeks
    for i in range(m_): a = np.radians(lerp(a0, a1, (i + .5 * (r_ % 2)) / m_)); p, n = K.hit(h(0, -.02, z), V(np.sin(a), np.cos(a), .0)); fuzz(p, V(np.sin(a) * .75, np.cos(a) * .60 - .22, -.60), n, L_ * H, w * H, 'head', 'white', .14, .20, rj(.8))
for r_, t in enumerate(np.linspace(.08, .76, 9)):                                                                      # breast: a puff, not a bib
    for a in np.linspace(1.85, np.pi, 11) + (.065 if r_ % 2 else 0):
        if a < np.pi + .01: p, T, n = K.aim(K.nline, t, a); fuzz(p, -T * .45 + V(0, -.75 * (1 - np.cos(a)) / 2 - .1, 0), n, .115 - .03 * t, .0125, 'chest' if t < .5 else 'neck', 'white', .16, .20, rj(.8))
for J, J2, bn in ((FR[1], FR[2], 'fbR'), (FR[2], FR[3], 'fcR'), (BK[2], BK[3], 'bcR')):
    for r_, t in enumerate((.0, .32, .64)): ring(lerp(J, J2, t), 20, .5 * r_, lambda q: q * .30 + V(0, -1, .05), .055, .0085, bn, 'white')
for r_, z in enumerate(np.linspace(.14, -.32, 11)):                                                                     # belly and flanks: a hem of down
    for i in range(11): a = lerp(1.95, np.pi, (i + .5 * (r_ % 2)) / 10.5); p, n = K.hit(V(0, .385, z), V(np.sin(a), np.cos(a), 0), .6); (np.linalg.norm(p - V(0, .385, z)) < .215 and (z > -.10 or a > 2.5)) and fuzz(p, V(.30 * np.sin(a), -.55, -.80), n, .075, .0105, 'spine' if z > -.16 else 'hips', 'white', .10, .10, rj(.8))
for i, (x_, z_) in enumerate(((0, .10), (.026, .075), (.0, .055), (.030, .125))): p, n = K.hit(h(x_, .10, z_), V(0, 1, 0), .5); fuzz(p, V(x_ * 8, .75, -.65), n, .085 * H, .012 * H, 'head', 'coat', .20, .10, rj(.9))          # one tuft that will not lie down
TN = unit3(np.gradient(TL, axis=0))
for r_ in range(38):                                                                                                    # the tail: longer than the rest of him, and thicker than his legs
    j = int(3 + r_ * 3.05); c_, T = TL[j], TN[j]; Q_ = align(T); m_ = 20; g = r_ / 37; bn = f'tail{min(NT - 1, j // 15)}'
    for i in range(m_): a = (i + .5 * (r_ % 2)) / m_ * 6.283; d = Q_[:, 0] * np.cos(a) + Q_[:, 2] * np.sin(a); p, n = K.hit(c_, d, .3); (p[0] > -.004) and fuzz(p, T * .90 + d * .30, d, np.interp(g, [0, .3, .7, .9, 1], [.080, .115, .125, .120, .150]), .0125, bn, 'coat', .16, .14, rj(.8), mirror=bool(p[0] > .004))
for i in range(5): a = np.radians(lerp(-58, 58, i / 4)); o = h(.190, .198, -.004) + ER @ V(np.sin(a) * .060, np.cos(a) * -.050, .006) * H; fuzz(o, ER @ V(-np.sin(a) * .5, .9, .55), ER @ V(0, 0, 1), .090 * H, .0095 * H, 'head', 'white', .10, .06, mirror=True)
exec(use('def rootfur', "for t, L_, w, off"))
HA = unit(V(.35, 1., .0)); HQ = align(HA); HO = h(.074, .145, .050)
for i in range(24): a = i / 24 * 6.283; d = HQ[:, 0] * np.cos(a) + HQ[:, 2] * np.sin(a); p, n = K.hit(HO + d * .058 * H - HA * .06, HA, .3); fuzz(p - HA * .006, HA + d * .55, d, .030, .0080, 'head', 'white', .08, .0, rj(.6), mirror=True)
# ================= paint: grey smudges where the rosettes will be one day
BACK, SIDE, SNOW, SLATE, INK, SHADE = X_('#a7a8d8'), X_('#e2e5fb'), WHITE, X_('#565fae'), X_('#191d6a'), X_('#b9b9ec'); SMUDGE = X_('#626a9c')
SP = []
for i_, a in enumerate((.18, .62, 1.05, 1.48, 1.88)):
    acc = .5 * (i_ % 2); last = None
    for k in range(2, 59):
        p, n = K.hit(K.bline[k], V(np.sin(a), np.cos(a), 0), .7); acc += 0 if last is None else np.linalg.norm(p - last) / .092; last = p
        if acc >= 1: acc -= 1; SP.append((p, .026 * K.r.uniform(.8, 1.2)))
for J0, J1, tt in ((FR[0], FR[1], (.55,)), (FR[1], FR[2], (.1, .7)), (BK[0], BK[1], (.45, .95)), (BK[1], BK[2], (.5,))):
    for t in tt:
        for a in (-.7, .5, 1.6): p, n = K.hit(lerp(J0, J1, t), V(np.cos(a), .1, np.sin(a)), .4); SP.append((p, .019))
SC, SR = np.array([q[0] for q in SP]), np.array([q[1] for q in SP]); ST = cKDTree(SC)
exec(use('def fpt', 'def coatcol', ('([(.178, .058), (.203, .064), (.226, .046)], .0095),', ''), ('([(.118, -.050), (.160, -.040), (.200, -.008)], .0080), ([(.122, -.086), (.166, -.080), (.208, -.050)], .0080)', '([(.176, -.082), (.202, -.070), (.224, -.044)], .0058), ([(.160, -.116), (.186, -.110), (.210, -.088)], .0052)'))); TT = cKDTree(TL)
def tailat(P): d, j = TT.query(P); return np.where((P[:, 2] < -.42) & (d < .30), j / 120., 0.)
def coatcol(P, N):
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = np.linalg.norm(K.hp(P), axis=1); w1 = (noise3(P, 4., 3) - .5) * .5; up = N[:, 1] + w1 * .5; c = mix(SIDE, BACK, smooth(-.05, .95, up) * .62); c = mix(c, SNOW, smooth(.10, -.40, up)); c = mix(c, SNOW, smooth(.24, .08, P[:, 1]) * .9)
    wob = np.stack([noise3(A + k * 3.1, 22., 3) - .5 for k in range(3)], 1) * .050; d, j = ST.query((A + wob) * V(1, 1, 1), workers=-1); s1 = smooth(1.45, .35, d / SR[j]); s2 = smooth(2.2, .8, d / SR[j]); body = smooth(.33, .40, q); ta = tailat(P); c = mix(c, SMUDGE, (.62 * s1 + .16 * s2) * body * (ta == 0))
    bd = smooth(.15, .85, .5 + .5 * np.cos(ta * 6.283 * 6.5 + (noise3(P, 14., 2) - .5) * 3.2)) * smooth(.04, .10, ta) * smooth(.90, .74, ta) * (.45 + .55 * smooth(-.4, .5, N[:, 1] - N[:, 2] * .4)); c = mix(c, SMUDGE, .82 * bd); return mix(c, ramp(['#dfe5ff', '#b3c6ff', '#b4ecff', '#ffffff'], (ta - .72) / .28), smooth(.70, .92, ta))
LIPS = fline([(-.016, -.117), (.004, -.1245), (.024, -.1335), (.044, -.1350), (.060, -.1285)], .0038)          # a kitten's closed mouth: one fine line on the fur
exec(use('def furpaint', '# ================= pose', ('c = mix(c, INK, lip * .92)', "c = mix(c, X_('#4a4f9a'), LIPS(Q) * F * .85)"), ("c = mix(c, X_('#1f2470'), ins)", '0'), ("X_('#5a5fc8'), so * .62", "X_('#8f94dc'), so * .40")))
K.coat('#a99cf0', '#dfe2ff', '#ffffff')
# ================= pose: he has seen the snowflake above his nose and lifts one paw
exec(use('def step', 'K.pose ='))
K.pose = dict(chest=[-.03, .05, 0], neck=[-.10, .16, .04], head=[-.12, .22, .16], tail0=[0, .06, 0], tail2=[0, .10, 0], tail3=[0, .08, .06], tail5=[0, 0, .10], tail6=[0, 0, .14], tail7=[0, 0, .16])
step(FR, 'fR', .10, .13); step(FR, 'fL', .01, .0); step(BK, 'bR', -.05, .0); step(BK, 'bL', .06, .0); K.pose['fcR'] = [K.pose['fcR'][0] + .55, 0, 0]
dense_unwrap([(1.9, lambda c: (c[:, 2] > HC[2] - .10) & (np.linalg.norm(c - HC, axis=1) < .42) & (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .003))])
def tip(A, N, q, P, fall=False): return (smooth(.90, 1., tailat(P)) * (.9 if fall else .60),)
from wonder import wonder
wonder(K, ends=[tip], into='snow', shed=[lambda *q: tip(*q, fall=True)], trace='frost', power=tuple(h(0, .26, .04)), reach=.22)
K.save(tris=26000, head_tex=1.)
