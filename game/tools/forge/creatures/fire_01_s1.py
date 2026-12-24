"""FIRE 1, the young ones of Pyraxis. AGE 1: PYRELET, a round-bellied dragon the size of a cat. AGE 2: PYRAKEL, long legs and big feet, before the grace arrives (fire_01_s2.py runs this file with AGE = 2).
Power: one lick of flame that stands up between its stub horns like a cowlick and will not lie down; later the fire breaks out wherever it grows too fast: at elbows, hocks, nape and tail.
The world answers: little glowing paw prints stay behind where it has stepped; later the floor cracks and glows under the raised foot.
MARK       The dragon eye on each wing goes through all three ages: shut, with a small flame asleep on the lid; half open under half a ring of flames; wide open in Pyraxis.
SHAPE      A pear on four pillows, a head as wide as its belly, wings like two mittens. Then a foal of a dragon: high legs, feet of the grown one, half-grown horns.
COLOUR     Charcoal and wine red, belly of pale gold, crimson blades with golden tips; the only light is the fire."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
AGE = globals().get('AGE', 1); A_ = lambda one, two: one if AGE == 1 else two
os.environ['STAGE'] = str(AGE)
import plans; from firekit import *
plans.STAGE = 3      # the shapes below are already those of a child
GLOW = '#4f86c6'; ID = f'fire_01_s{AGE}'; PI = np.pi
COAL, EMB, WINE, CRIM, GOLD, AMB, ORG, YEL, RED, IVO, INK = [X_(q) for q in ('#3a222b', '#1c1118', '#7a1b22', '#b3262a', '#f6b04a', '#b9551c', '#ff6408', '#ffd042', '#c21a08', '#f3e7cf', '#0d0609')]
K = Beast(ID); b = K.b; K.orn = 1.; K.alive = .08; B = b.bone
S, L, H = A_((.47, .185, 1.00), (1.06, .40, .91))
if AGE == 1: K.body(S=S, L=L, H=H, limb=1.42, paw=1.50, toes=3, wide=1.16, deep=.66, waist=1.18, stance=1.14, neck=[(0, .450, .18), (0, .530, .26), (0, .590, .31)], head=(0, .705, .375), nr=(.142, .136, .130), tail=[(0, .40, -.32), (0, .31, -.50), (0, .23, -.70), (0, .22, -.90), (0, .31, -1.05), (0, .45, -1.10)], tr=(.120, .108, .086, .062, .040, .016))
else: K.body(S=S, L=L, H=H, limb=1.22, paw=1.92, toes=3, wide=1.08, deep=.94, waist=.98, stance=1.06, neck=[(0, 1.05, .43), (0, 1.27, .62), (0, 1.47, .70)], head=(0, 1.60, .82), nr=(.190, .148, .124), tail=[(0, 1.02, -.62), (0, .88, -.94), (0, .66, -1.34), (0, .54, -1.78), (0, .62, -2.18), (0, .92, -2.42)], tr=(.128, .112, .088, .064, .042, .015))
h = K.h; c, e = K._c, K._e; TL = catmull(K.tail, 100); NL = catmull([K.nk[0] - V(0, .03, .08)] + K.nk + [K.hc], 80); K.nline = NL
if AGE == 1: b.ell('spine', V(0, .305, .03), V(.218, .200, .255), .08); b.ell('chest', V(0, .375, .19), V(.160, .150, .140), .08); b.ell('hips', V(0, .345, -.22), V(.185, .165, .165), .08)
else: b.ell('chest', V(0, .92, .32), V(.165, .215, .210), .08); b.ell('hips', V(.055, .97, -.42), V(.100, .100, .150), .08); t_ = unit(K.bk[1] - K.bk[0]); b.ell('baR', lerp(K.bk[0], K.bk[1], .42) + V(.012, .02, -.012), V(.088, .200, .128), .07, np.stack([V(1, 0, 0), t_, unit(np.cross(V(1, 0, 0), t_))], 1)); t_ = unit(K.fr[1] - K.fr[0]); b.ell('faR', lerp(K.fr[0], K.fr[1], .40), V(.066, .150, .090), .06, np.stack([V(1, 0, 0), t_, unit(np.cross(V(1, 0, 0), t_))], 1))
# ============================================================ head: a big round skull; the wedge of the grown dragon only begins to push forward
Z = A_(.380, .520); K.nz = Z
if AGE == 1:
    e('head', (0, .055, -.045), (.226, .206, .226), .06); e('head', (0, .095, .075), (.170, .100, .130), .07); e('head', (.118, -.060, .045), (.108, .104, .124), .07)
    c('head', (0, -.018, .13), (0, -.046, .300), .098, .070, .07); e('head', (0, -.036, .322), (.066, .046, .050), .035); e('head', (.030, -.010, .335), (.022, .017, .026), .018); e('jaw', (0, -.135, .110), (.088, .050, .130), .05); c('jaw', (0, -.142, .16), (0, -.130, .275), .056, .038, .04)
else:
    e('head', (0, .030, -.035), (.176, .164, .224), .06); e('head', (0, .080, .110), (.118, .078, .150), .07); c('head', (0, .020, .16), (0, -.022, .450), .086, .038, .08); e('head', (.030, -.052, .330), (.044, .038, .150), .035); e('head', (.024, -.008, .462), (.020, .019, .036), .018)
    e('head', (0, -.054, .477), (.0325, .0335, .0325), .026); c('head', (.098, -.064, .200), (.150, -.040, .015), .024, .042, .04); e('head', (.110, -.082, .010), (.066, .086, .120), .05); e('jaw', (0, -.135, .115), (.082, .048, .140), .05); c('jaw', (0, -.132, .16), (0, -.114, .420), .050, .032, .04)
Y0, ANG = A_(-.108, -.096), A_(0., 3.); ZC, ZL = A_((.250, .155), (.350, .215)); half = .20
for i in range(7): x = (i + .3) / 7 * half; bow = A_(-1.15, -.35); y_ = Y0 - bow * x * x; b.cut('jaw', h(x, y_, ZC), V(half / 7 * 1.25, A_(.0052, .0078), ZL) * H, .008 * H, rot(ANG, 0, np.degrees(np.arctan(-2 * bow * x))))      # its own mouth, a small dragon's: long, closed at the corners
K.my = lambda P: K.hc[1] + (Y0 - bow * np.clip(np.abs(P[:, 0]) / H, 0, half) ** 2) * H - np.tan(np.radians(ANG)) * (P[:, 2] - K.hc[2] - ZC * H); K.mz = (.10, Z + .06)
b.cut('head', h(A_(.036, .034), A_(-.010, .008), A_(.372, .488)), V(.0105, .0085, .022) * H, .006 * H, rot(0, -28)); K.nos = []
b.cut('head', h(A_(.140, .152), A_(.018, .040), A_(.245, .262)), A_(V(.064, .060, .052), V(.064, .050, .072)) * H, .024 * H)
EYES['whelp'] = [(-1.02, -.16), (-.72, .34), (-.12, .62), (.52, .62), (1.04, .34), (.96, -.12), (.52, -.52), (-.10, -.64), (-.70, -.46)]; EYES['teen'] = [(-1.08, -.28), (-.64, .16), (.0, .42), (.62, .53), (1.14, .50), (.97, .02), (.44, -.36), (-.22, -.51), (-.76, -.46)]
if AGE == 1: K.look('whelp', at=(.126, .014, .215), look=(.50, .05, .86), size=.108, top='#ff6a00', low='#ffe45c', pupil='#1a0503', lash='#120405', slit=.46, tall=.70, iris=(.06, .0, .74), tilt=-1, lid=.013, glow=1.)
else: eyeball(K, 'teen', (.118, .036, .222), (.56, .05, .82), .103, 9, 1.32, rim=(.0050, .0115), top='#ff5a00', low='#ffdc4a', pupil='#1a0503', lash='#120405', slit=.30, tall=.80, iris=(.10, -.10, .66), glow=1., white=None)      # a ball under a heavy lid, like the grown one
# ============================================================ wings: mittens first, then sails that are still too small
W0, W1, W2 = A_((V(.110, .490, .060), V(.262, .640, -.070), V(.355, .800, -.040)), (V(.175, 1.150, .220), V(.500, 1.560, -.080), V(.820, 2.020, .040)))
FT = A_([[V(.455, .945, -.075), V(.575, .985, -.135)], [V(.480, .720, -.125), V(.590, .590, -.220)]], [[V(1.20, 2.36, -.02), V(1.62, 2.44, -.22)], [V(1.26, 2.08, -.16), V(1.70, 1.88, -.46)], [V(1.14, 1.78, -.26), V(1.40, 1.36, -.64)]])
RT = A_([V(.10, .48, .00), V(.14, .450, -.12), V(.13, .420, -.24)], [V(.16, 1.13, .10), V(.17, 1.05, -.16), V(.14, 1.00, -.44)])
K.pal('arm', A_(['#4a2830', '#6a222a', '#8a262c'], ['#33202a', '#5a1c24', '#8a262c']), rings=A_(5, 14), rough=.66); K.pal('memb', ['#8a1d14', '#e2580f', '#ffb338'], rough=.60)
F_ = K.skinwing(W0, W1, W2, FT, 'memb', 'arm', root=RT, r=A_((.040, .036, .026), (.062, .050, .036)), sag=.05, scallop=A_(.12, .18), bow=(0, 0, -1)); K.freeze(); F = Fire(K); F.eyes(off=A_(.0055, .0), glow=.55, calm=A_(.35, .10), glint=.40)
# ============================================================ colours of the added parts
def bladepaint(p, t, x, P, N): gr = .5 + .5 * np.sin(t * A_(18, 34) - x * 7); c = mix(mix(COAL, CRIM * .95, smooth(.0, .45, t)), YEL, smooth(.80, 1., t) * .9); c = mix(c, CRIM * 1.15, np.exp(-(x / .16) ** 2) * smooth(.95, .3, t) * .45) * (.92 + .12 * gr)[:, None]; return c, .0008 * gr, np.full(len(t), .64), YEL * (smooth(.80, 1., t) * .30)[:, None]
def platepaint(p, t, x, P, N): gr = .5 + .5 * np.sin(t * 40 - x * 7); rim = np.maximum(smooth(.72, .98, x) * smooth(.12, .35, t), smooth(.86, 1., t)); c = mix(mix(WINE * 1.15, COAL, smooth(.0, .45, t)), EMB, smooth(.45, .95, t) * .6) * (.90 + .16 * gr)[:, None]; c = mix(c, ORG, rim * .75); return c, .0014 * gr, np.full(len(t), .66), ORG * (rim * .34)[:, None]
def hornpaint(p, t, x, P, N): gr = .5 + .5 * np.cos(t * A_(26, 80)); c = mix(X_('#2a1518'), X_('#8a5638'), smooth(.04, .26, t)); c = mix(c, IVO, smooth(.20, .62, t)); c = c * (1 - .36 * gr * np.clip(1 - t, 0, 1) ** .6)[:, None]; return c, -.0010 * gr * (1 - t), np.full(len(t), .46), c * 0
F.fn('blade', bladepaint); F.fn('plate', platepaint); F.fn('horn', hornpaint); K.pal('tooth', ['#e8d8b8', '#fff8e8'], rough=.4); K.pal('claw', A_(['#5a3830', '#8a6250', '#c8a486'], ['#4a2a24', '#b08a66', '#f3e7cf']), rough=A_(.62, .45)); K.pal('tongue', ['#7a0f12', '#e2472a'], rough=.5, glow=.15); K.pal('ember', ['#a82008', '#ff7a14', '#ffc04a'], glow=.95)
# ============================================================ horns, brow blades, teeth
if AGE == 1:
    p, n = K.hit(h(.084, .10, -.030), V(.45, 1, -.25), .4); K.hard2([p - n * .022, p + n * .018, p + n * .046 + V(.004, 0, -.006), p + n * .066 + V(.006, 0, -.014), p + n * .074 + V(.006, 0, -.018)], [.036, .035, .029, .016, .003], 'horn', 'head', n=20, seg=16, ridge=.05, rn=3)
    BL = (((.150, .060, -.030), (1., .42, -.55), .200, .062, .55), ((.172, -.040, -.020), (1., -.10, -.70), .150, .050, .40))      # two soft blades a side: they hang and lift like ears
else:
    K.horn([(.074, .100, -.02), (.112, .200, -.13), (.168, .300, -.29), (.196, .420, -.45), (.184, .540, -.55)], (.042, .052, .042, .024, .002), 'horn', rn=9, ridge=.05); K.horn([(.118, .050, -.05), (.206, .090, -.16), (.290, .140, -.29), (.330, .220, -.40)], (.030, .034, .021, .002), 'horn', rn=6, ridge=.05)
    BL = (((.150, .010, -.020), (.62, .36, -1.), .300, .046, .22), ((.150, -.050, -.020), (.70, .06, -1.), .340, .050, .26), ((.140, -.115, -.010), (.62, -.22, -1.), .260, .046, .24))
    for pts, r in (([(.024, .066, .310), (.086, .128, .190), (.150, .170, .050), (.220, .230, -.120)], [.017, .032, .034, .002]), ([(.014, .092, .260), (.058, .160, .090), (.100, .222, -.070)], [.014, .026, .002])): K.blade([h(*q) for q in pts], np.array(r) * H, (-.3, 1, .3), .8, 'head', 'blade', grow=False)
for at, d, L_, w, dr in BL: p, n = K.hit(h(at[0] * .3, at[1], at[2]), V(1, at[1] * 1.2, 0), .5); d = unit(V(*d)); K.blade([p - d * .03, p + d * L_ * H * .32 + V(0, .022, 0), p + d * L_ * H * .70 + V(0, .012, 0), p + d * L_ * H - V(0, dr * L_ * H * .35, 0)], np.array([.8, 1., .72, .03]) * w * H, unit(np.cross(d, V(0, 1, .4)) * V(1, 1, 1) + V(0, .5, .2)), .34, 'head', 'blade', grow=False)
def tooth(z, L_, r, up=-1, bone='head'): p, n = K.hit(h(0, Y0 + .022 * -up, z), V(1, 0, .1), .3); K.hard2([p - n * r * H * .7 - V(0, up * .012 * H, 0), p + V(0, up * L_ * H * .5, 0), p - n * r * H * .3 + V(0, up * L_ * H, 0)], np.array([r, r * .85, r * .06]) * H, 'tooth', bone, n=10, seg=9)
if AGE == 1: tooth(.300, .036, .0115)      # one small tooth on each side that always looks out
else: [tooth(z, L_, r) for z, L_, r in ((.440, .044, .0115), (.385, .022, .0080), (.330, .020, .0075), (.275, .028, .0085))]
v_, f_, s_ = sweep([h(0, Y0 - .020, .10), h(0, Y0 - .016, Z * .55), h(0, Y0 - .022, Z - .06)], np.array([.050, .050, .003]) * H, n=14, seg=12, up=(1, 0, 0)); K.parts.append(((flatten((v_, f_, s_), .5)[0], f_, np.c_[s_ + 2 * K.T('tongue'), 0 * s_]), 8, 'jaw', False)); K.claw(A_(.52, 1.35), 'claw')
if AGE == 1: b_ = h(0, Y0 + .004, .118); K.hard2([b_ + V(0, 0, -.045), b_ + V(0, .004, -.020), b_ + V(0, .004, .006), b_ + V(0, 0, .020)], [.012, .030, .026, .003], 'ember', 'head', mirror=False, flat=.6, n=10, seg=10)      # one small ember far back in the throat
# ============================================================ back and plates: soft buttons first, then half-hard armour
def bone_t(t): return 'hips' if t < .06 else f'tail{min(4, int(t * 5))}'
BK = catmull([K.nk[0] + V(0, .02, .02), V(0, S * .95, L * .1), V(0, S * .95, -L * .7), K.tail[0], TL[22], TL[42]] + ([TL[60]] if AGE == 2 else []), 60)
for i in range(A_(8, 11)):
    q = i / A_(7, 10); j = int(q * 58); T = unit(BK[j + 1] - BK[max(0, j - 1)]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > 0 else -u; p, sn = K.hit(BK[j] - u * .02, u, .6); p = p * V(0, 1, 1); k = np.interp(q, [0, .25, .6, 1], [.8, 1.1, .9, .4]); d2 = np.linalg.norm(TL - p, axis=1); bn = bone_t(d2.argmin() / 99) if d2.min() < .16 and p[2] < K.tail[0][2] + .05 else 'chest' if p[2] > 0 else 'hips' if p[2] < -L else 'spine'; d = unit(u * 1.0 - V(0, 0, 1) * A_(.35, .75)); l = A_(.092, .230) * k
    K.blade([p - u * .03, p + d * l * .35 + u * .10 * l, p + d * l * .70 + u * .06 * l, p + d * l], np.array(A_([.052, .046, .027, .004], [.066, .060, .036, .002])) * k, (1, 0, 0), A_(.62, .30), bn, 'blade', grow=False)
if AGE == 2:
    for o, d, sp, bn, fl in ((.08, V(1, .15, 0), [(1.13, .50, .23, .078), (1.11, .33, .23, .078), (.97, .56, .22, .074), (.96, .40, .24, .080), (.83, .48, .20, .066)], 'chest', (.12, -.80, -.55)), (.08, V(1, .1, 0), [(1.03, -.38, .23, .078), (1.01, -.56, .23, .078), (.87, -.32, .21, .074), (.86, -.49, .24, .080)], 'baR', (.10, -.80, -.45))):
        for y, z, L_, w in sp: K.plateon((o, y, z), d, fl, L_ * .92, w, bn, 'plate', .055)
    for i in range(6): t = .14 + i * .125; p, T, n = K.aim(NL, t, 1.45, .5); K.lock(p, -T + V(.05, -.10, -.3), n, .21 - .012 * i, .070 - .005 * i, 'chest' if t < .3 else 'neck', .10, .07, flat=.24, tint=K.T('plate'))
    for bone, a, c_, k in (('fbR', K.fr[1], K.fr[2], 1.), ('bbR', K.bk[1], K.bk[2], .9)):
        for t in (.04, .36): p, n = K.hit(lerp(a, c_, t), V(.25, 0, 1), .3); K.lock(p, V(.05, -1, .10), n, .17 * k, .054 * k, bone, .10, .07, flat=.24, tint=K.T('plate'))
# ============================================================ his fire
if AGE == 1:
    B('lick', 'head', h(0, .30, -.06)); p, n = K.hit(h(0, .05, .010), V(0, 1, -.05), .5); q = p * V(0, 1, 1) - V(0, .018, 0)      # the cowlick
    F.tongue([q, q + V(.012, .085, -.010), q + V(-.018, .175, -.030), q + V(.022, .265, -.030), q + V(.060, .345, -.010)], .060, 'head', tipbone='lick', more=0); F.tongue([q + V(.028, .0, -.02), q + V(.066, .070, -.035), q + V(.070, .140, -.055), q + V(.105, .200, -.050)], .038, 'head', tipbone='lick', more=0); F.tongue([q + V(-.026, .0, -.03), q + V(-.062, .062, -.050), q + V(-.076, .125, -.060), q + V(-.120, .170, -.060)], .036, 'head', tipbone='lick', more=0)
    tp, td = TL[99], unit(TL[99] - TL[92]); F.lick(tp - td * .02, td + V(0, .3, 0), .10, .022, 'tail4', more=0)      # the tail has only just caught
else:
    for i, (t, L_) in enumerate(((.22, .30), (.36, .38), (.50, .34), (.64, .42), (.78, .36), (.92, .44))):      # a mane that comes in patches
        for a, k in ((0., 1.), (.55, .72)):
            if a and i % 2: continue
            p, T, n = K.aim(NL, t, a, .5); p = p * V(1 if a else 0, 1, 1); F.lick(p - n * .01, n * .8 + V(0, .25, -.9), L_ * k, .052 * k ** .5, 'chest' if t < .3 else 'neck', mirror=bool(a), more=0)
    p, n = K.hit(h(0, .02, -.10), V(0, 1, -.35), .5); F.lick(p * V(0, 1, 1) - n * .015, V(0, 1, -.8), .46, .060, 'head', more=1)
    for i in range(5): j = 74 + i * 6; T = unit(TL[min(99, j + 1)] - TL[j - 1]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > 0 else -u; a = (0, .9, -.8, .5, 0)[i]; F.lick(TL[j] + (u * np.cos(a) + V(np.sin(a), 0, 0)) * .02, T + (u * np.cos(a) + V(np.sin(a), 0, 0)) * .7, (.24, .28, .32, .34, .44)[i], .044 + .004 * i, 'tail4' if j > 80 else 'tail3', more=1 if i == 4 else 0)
    for j_, d, bn, L_, w in ((K.fr[1], V(.35, .35, -1), 'fbR', .30, .046), (K.bk[2], V(.30, .40, -1), 'bcR', .26, .040)): p, n = K.hit(j_, d, .4); F.lick(p - n * .012, d, L_, w, bn, mirror=True, more=1)      # elbows and hocks: there it grows too fast
    C = catmull(F_[0], 60)
    for q in range(5): j = 8 + q * 10; T = unit(C[j + 1] - C[j]); F.lick(C[j] - V(0, .012, 0), T * .6 + V(-.05, .75, -.20), (.17, .26, .20, .24, .16)[q], .032, 'wcR', mirror=True, more=0)
B('perch', 'root', V(0, 0, 0))
# ============================================================ the coat
def belly(A, N, q, P):
    """Pale gold from the chin to the tail, in soft bands; warm over the heart."""
    y, z, x = A[:, 1], A[:, 2], A[:, 0]; hd = smooth(A_(.27, .30), A_(.33, .36), np.linalg.norm(A - K.hc, axis=1) / H); nd = -N[:, 1] * A_(.72, .62) + N[:, 2] * smooth(-.05, L, z) * A_(.62, .60); wd = A_(np.interp(y, [.10, .25, .40, .50, .60], [.105, .150, .130, .105, .110]), np.interp(y, [.62, .80, 1.05, 1.30, 1.50], [.08, .13, .135, .105, .080])); m = smooth(.28, .40, nd) * smooth(wd + .012, wd - .012, x) * hd * (y > S * A_(.20, .58)); m = m * A_(1., 1 - smooth(.10, .20, q[:, 2]) * smooth(-.052, -.026, q[:, 1] + .012 * np.sin(x / H * 95) + .10 * np.abs(x) / H)); s_ = (np.where(z > L * .6, y, S * .8 + (z - L * .6) * .7) + x * .24) / A_(.040, .070); fr = s_ - np.floor(s_); heart = np.exp(-(((y - S * .84) / A_(.10, .22)) ** 2 + ((z - L - .1) / A_(.16, .24)) ** 2)); g = mix(AMB, GOLD, smooth(.02, .5, fr)); g = mix(g, X_('#ff7a1a'), heart * A_(.30, .50)); return m, mix(g, X_('#a8481c'), smooth(.14, .02, fr) * A_(.42, .8)), heart * A_(.05, .12) + smooth(.12, .02, fr) * heart * A_(.15, .5)
def face(A, N, q, P):      # chin and lips: the gold of the belly runs up under the jaw; dark mask round the eyes comes from the coat
    dy = (P[:, 1] - K.my(P)) / H; return smooth(-.012, -.030, dy) * smooth(.02, .10, q[:, 2]) * smooth(.12, .45, -N[:, 1] + .85 * N[:, 2]) * A_(.9, .75), GOLD * .92, 0
def seams(A, N, q, P): _, i, ed = cracks(P, .13, 3, .4); w = smooth(.055, .018, ed) * smooth(.45, .20, A[:, 1] / S) * (np.abs(noise3(P, 3., 2) - .5) < .22); return w * A_(0., .9), ORG, .8
sz = A_(.034, .044); K.coat(A_('#5a2630', '#46202a'), A_('#452832', '#38212b'), A_('#6a2a2c', '#4a2028'), tex='scales', size=sz, relief=A_(.7, 1.), tone=.26, gap=A_(.34, .46), marks=[belly, face, seams], mouthc='#4a0a0c', mouthglow=A_(.22, .10), rough=.68)
# ============================================================ the mark: an eye on each wing that opens with the years
FC = np.array([q[-1] for q in F_] + [W2]); CW = A_(V(.478, .775, -.13), V(*(FC.mean(0) * .62 + np.array([W1, W2, F_[-1][-1]]).mean(0) * .38))); RW = A_(.088, .235)
def wingpaint(P, u, t, c, e_):
    g = mix(X_('#5a0d10'), X_('#c92c0a'), smooth(.0, .34, t)); g = mix(g, X_('#f4620e'), smooth(.28, .66, t)); g = mix(g, X_('#ffb52e'), smooth(.62, .98, t)); _, _, ce = cracks(P * V(1, 1, .6), A_(.075, .16), 4, .5); _, _, cf = cracks(P * V(1, 1, .6), A_(.030, .060), 9, .6); g = mix(g, X_('#7c130a'), np.maximum(smooth(A_(.040, .06), .008, ce) * .46, smooth(.045, .008, cf) * .22) * smooth(.99, .55, t)); g = mix(g, X_('#ffe680'), smooth(.93, .975, t))
    x, y = (P[:, 0] - CW[0]) / RW, (P[:, 1] - CW[1]) / RW; a = np.radians(A_(14, 10)); x, y = x * np.cos(a) + y * np.sin(a), y * np.cos(a) - x * np.sin(a); d = np.hypot(x, y); bg = smooth(1.55, 1.1, d); g = mix(g, X_('#4a090d'), bg * .82); lit = np.zeros(len(P)); em = g * lerp(.08, .26, smooth(.1, 1., t))[:, None] * (1 - bg)[:, None]
    if AGE == 1:      # shut: the line of the lid, three lashes, and a small flame asleep on it
        lid = lambda q: .42 * q ** 2 - .20; w = .110 * np.sqrt(np.clip(1 - (x / .92) ** 2, 0, 1)) + .014; m = smooth(1.25, .75, np.abs(y - lid(x)) / np.sqrt(1 + (.84 * x) ** 2) / w) * (np.abs(x) < .93); ls = np.zeros(len(P))
        for x0, dx, l in ((-.48, -.22, .30), (.0, -.02, .36), (.48, .20, .30)): s_ = (lid(x0) - y) / l; ls = np.maximum(ls, smooth(1.2, .7, np.abs(x - x0 - dx * s_) / (.060 * np.clip(1 - s_, 0, 1) + .008)) * (s_ > 0) * (s_ < 1))
        cu = np.zeros(len(P))      # a small flame that sleeps on the lid: a drop with a leaning tip, a spark to each side
        for fx, y0, L_, wd, ln in ((.02, -.02, .84, .200, .16), (-.36, .12, .36, .085, -.10), (.38, .14, .40, .090, .12)): h_ = np.clip((y - y0) / L_, 0, 1); hw = wd * np.sin(PI * h_ ** .62) ** .9 * (1 - .25 * h_); cu = np.maximum(cu, smooth(1.12, .80, np.abs(x - fx - ln * h_ ** 2 + .05 * np.sin(h_ * 5.)) / (hw + 1e-3)) * (y > y0) * (y < y0 + L_))
        col = np.maximum(m, ls); hot = mix(X_('#ff8a1a'), X_('#ffe27a'), smooth(1., .2, np.abs(x))); g = mix(g, hot, np.maximum(col, cu)); em = em * (1 - np.maximum(col, cu))[:, None] + hot * (np.maximum(col * .55, cu * .85))[:, None]; return g, em
    up = .30 * (1 - (x / .98) ** 2); lo = -.52 * np.sqrt(np.clip(1 - (x / .98) ** 2, 0, 1)); ins = np.minimum(up - y, y - lo); op = smooth(-.01, .03, ins) * (np.abs(x) < .98)      # half open: the lid lies heavy on the iris
    fi = np.arccos(np.clip(y / np.maximum(d, 1e-6), -1, 1)); s1 = (fi + .60 * (d - 1) * np.sin(fi) + .05 * np.sin((d - 1) * 11) * np.sin(fi)) / PI * 8; k1 = np.round(s1); FL = lerp(.30, .62, .5 + .5 * np.cos(k1 / 8 * PI)) * np.where(k1 % 2 > .5, .74, 1.) * (k1 < 4.5); w1 = np.clip(1 - (d - 1) / np.maximum(FL, .01), 0, 1) ** .8 * .46; o1 = smooth(.06, -.03, np.abs(s1 - k1) - w1 + .10 * smooth(.16, .0, w1)) * (d > .97) * (d < 1 + FL) * (k1 < 4.5); hot = np.clip(1 - (d - 1) / np.maximum(FL, .01), 0, 1); rg = smooth(.05, .0, np.abs(d - 1.) - .055) * smooth(-.25, .05, y)
    g = mix(g, mix(X_('#d8300a'), X_('#ffb226'), hot), o1); g = mix(g, X_('#ffe06a'), rg); r = np.hypot(x, (y + .06)) / .56; an = np.arctan2(y + .06, x); ry = .5 + .5 * np.sin(an * 32 + 1.7 * np.sin(an * 5)); ir = mix(X_('#ffd860'), X_('#ffa81c'), smooth(.1, .4, r + .15 * (ry - .5))); ir = mix(ir, X_('#ff6c0c'), smooth(.4, .75, r + .2 * (ry - .5))); ir = mix(ir, X_('#7a1406'), smooth(.80, 1.02, r)); sl = smooth(.022, -.014, np.abs(x) - .115 * np.clip(1 - ((y + .06) / .60) ** 2, 0, 1)); ir = mix(ir, X_('#120305'), sl); sh = smooth(.30, .02, up - y); ir = ir * (1 - .55 * sh)[:, None]
    ie = smooth(1.02, .7, r) * (1 - sl) * (1 - .6 * sh) * .75; li = smooth(.075, .035, np.abs(up - y)) * (np.abs(x) < .98) * (y > -.1); lw = smooth(.05, .02, np.abs(y - lo)) * (np.abs(x) < .97); g = mix(g, ir, op); g = mix(g, X_('#1c0508'), np.maximum(li, lw * .8)); hood = smooth(.03, .06, y - up) * smooth(1.0, .93, d); g = mix(g, X_('#8a1c12'), hood * .8); L1 = np.maximum.reduce([rg * .75, op * ie * (1 - li), o1 * hot * .55]); em = em * (1 - np.maximum(op, li))[:, None] + g * L1[:, None]; return g, em
K.sheetfn = dict(memb=wingpaint)
# ============================================================ the ground answers
def prints(P, r):
    """Pyrelet: glowing paw prints behind it. Pyrakel: the floor cracks and glows round the feet."""
    x, z = P[:, 0], P[:, 2]; n = noise3(P, 26., 3) - .5
    if AGE == 2: _, i, ed = cracks(P * V(1, 0, 1), .20, 4, .6); n1 = noise3(P, 6., 3) - .5; hh = smooth(.95, .25, r + .5 * n1); w = lerp(.004, .030, hh); hot = smooth(w, w * .3, ed) * smooth(.02, .3, hh); ha = smooth(w * 4.5, w, ed) * hh; c = mix(mix(X_('#120b0e'), X_('#3c2c32'), np.clip(.4 + .6 * (i - .5) + n, 0, 1)), X_('#7a1c08'), ha * .8); hc_ = ramp(['#8a1a06', '#ff5410', '#ffb040'], hh); return mix(c, hc_, hot), ORG * (ha * .30)[:, None] + hc_ * (hot * .95)[:, None], smooth(.95, .35, r + .55 * n1) * .92
    a = np.zeros(len(P)); g = np.zeros(len(P))
    for i, (px, pz, yaw, k) in enumerate(((.20, -.52, -14, 1.), (-.12, -.70, -20, .85), (.30, -.86, -26, .70), (.02, -1.06, -34, .5))):      # they cool the further they lie behind
        t = np.radians(yaw); u, v = (x - px) * np.cos(t) - (z - pz) * np.sin(t), (x - px) * np.sin(t) + (z - pz) * np.cos(t); q = np.hypot(u / .052, (v + .008) / .046)
        for j in (-1, 0, 1): q = np.minimum(q, np.hypot((u - j * .040) / .0185, (v - .062 + .010 * abs(j)) / .026))
        q = q + 1.2 * n; a = np.maximum(a, smooth(1.55, .9, q) * (.55 + .45 * k)); g = np.maximum(g, smooth(1.35, .2, q) * k)
    c = ramp(['#1a0f10', '#4a140c', '#d2480c', '#ffb040'], g); return c, ramp(['#000000', '#3a0c04', '#e2500c', '#ffb850'], g) * .9, a * smooth(1., .8, r)
F.floor(A_(V(.05, 0, -.60), V(0, 0, .10)), A_(.72, .92), prints)
# ============================================================ pose
if AGE == 1: K.pose = dict(hips=[.02, 0, .03], neck=[-.06, .22, .02], head=[-.08, .24, .16], jaw=[.15, 0, 0], faR=[-.30, 0, .12], fbR=[-.70, 0, 0], fcR=[.62, 0, 0], faL=[.04, 0, 0], baR=[.10, 0, 0], bbR=[-.10, 0, 0], waR=[0, .18, .22], waL=[0, -.05, .10], tail0=[.10, -.22, 0], tail1=[.05, -.34, 0], tail2=[-.05, -.34, 0], tail3=[-.10, -.30, 0])
else: K.pose = dict(chest=[-.02, .06, 0], spine=[0, .03, 0], neck=[.18, .20, 0], head=[.06, .20, .07], jaw=[.12, 0, 0], faR=[-.50, 0, .06], fbR=[-.72, 0, 0], fcR=[.80, 0, 0], faL=[.16, 0, 0], fbL=[-.04, 0, 0], baR=[.30, 0, 0], bbR=[-.16, 0, 0], bcR=[.02, 0, 0], baL=[-.16, 0, 0], bbL=[.12, 0, 0], waR=[.05, .16, .10], waL=[.05, -.10, .02], tail0=[.18, -.24, 0], tail1=[.05, -.34, 0], tail2=[0, -.34, 0], tail3=[-.10, -.28, 0])
from wonder import wonder
wonder(K, flow=[('fire', .30)], shed=[('fire', .85)], into='embers', trace=A_('embers', 'sparks'), power=tuple(A_(h(0, .36, -.02), h(0, .16, -.20))), reach=A_(.16, .30))
F.save(tris=A_(42000, 52000))
