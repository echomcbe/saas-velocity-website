"""DARK 10. OMENOCK, the Midnight Caller. 1 m.
ONE IDEA: a small listener whose fur is so deep that the night begins in it; only the end of one endless horn-dark finger shines like moon silver, and it knocks on empty air.
Power: the tip of the long finger; where it knocks the air answers with a ripple of moonlight, One Knock and Three at Midnight.
WHAT CANNOT BE: the air is a door. Ears, shoulders and tail have no edge, they thin out into starless dark.
A FACE: two amber night eyes in a silver mask, a small nose and a fine animal mouth, closed. Curious and kind, never a bad omen.
LINE: ears like two dishes, round hunched back, the finger like the neck of a crane. COLOUR: midnight, moon silver, violet edge, amber only in the eyes.
The ripple hangs on ring0 to ring2 at the finger tip, the finger has bones of its own (fing0 to fing3), nothing lies on the ground."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import hero, kit
from darkkit2 import *
import darkkit as dk
from eyes import alive
GLOW = '#8f86e8'
K = use2(Pawed('dark_10')); b = K.b; K.alive = .06; K.shade = (.62, .58, .80); K.orn = 1.
B = b.bone; H = .80; HC = V(0, .700, .245); K.H, K.hc, K.S, K.L = H, HC, .60, .3
# ============================================================ skeleton, already sitting on its heels
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .22, -.14]); B('spine', 'hips', [0, .33, -.12]); B('chest', 'spine', [0, .435, -.03]); B('neck', 'chest', [0, .530, .085]); B('head', 'neck', HC + V(0, -.10, -.10) * H); B('jaw', 'head', HC + V(0, -.12, .02) * H)
TAIL = [(0, .20, -.27), (0, .16, -.46), (0, .15, -.68), (0, .15, -.92), (0, .15, -1.16), (0, .15, -1.38)]; K.tail = [V(*q) for q in TAIL]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, TAIL[i])
K.nk = [V(0, .530, .085)]; K.nb = K.nk[0]
AR = [V(.140, .530, .045), V(.285, .350, .070), V(.235, .120, .240)]; LG = [V(.095, .235, -.09), V(.255, .400, .125), V(.200, .095, .010)]
for n_, par_, J in (('f', 'chest', AR), ('b', 'hips', LG)):
    q = par_
    for k, j in zip('abc', J): K.pair(n_ + k, q, j); q = n_ + k
E_ = lambda bn, q, r, k, R=None: b.ell(bn, V(*q), list(r), k, R)
E_('hips', (0, .215, -.140), (.165, .165, .160), .08); E_('spine', (0, .330, -.100), (.160, .175, .150), .10); E_('chest', (0, .445, -.015), (.160, .158, .165), .10, rot(34)); E_('chest', (.080, .545, .000), (.085, .070, .090), .07); b.cap('neck', V(0, .50, .03), V(0, .60, .16), .125, .118, .09)
b.cap('faR', AR[0], AR[1], .060, .040, .05); E_('faR', lerp(AR[0], AR[1], .35), (.046, .085, .050), .04, align(AR[1] - AR[0])); b.cap('fbR', AR[1], AR[2], .042, .022, .03); E_('fbR', lerp(AR[1], AR[2], .26), (.043, .085, .046), .03, align(AR[2] - AR[1])); E_('fcR', AR[2] + V(0, -.020, .012), (.032, .036, .028), .02)
b.cap('baR', LG[0], LG[1], .088, .054, .06); E_('baR', lerp(LG[0], LG[1], .40), (.082, .130, .090), .05, align(LG[1] - LG[0])); b.cap('bbR', LG[1], LG[2], .044, .020, .035); E_('bbR', lerp(LG[1], LG[2], .30), (.038, .080, .044), .03, align(LG[2] - LG[1])); b.cap('bcR', LG[2], V(.205, .032, .085), .024, .022, .02)
TL, tb = smooth_tail(TAIL, (.050, .060, .066, .060, .044, .012), root=((0, .21, -.20), .07))
# ============================================================ head: wide skull, big deep eyes, a small blunt muzzle
h = K.h; e, c = K._e, K._c; Z = .330; K.nz = Z
e('head', (0, .035, -.030), (.232, .205, .225), .06); e('head', (0, .110, .070), (.165, .100, .145), .08); e('head', (.130, -.070, .060), (.092, .092, .120), .07)
c('head', (0, .030, .175), (0, -.052, .280), .056, .044, .06); e('head', (.030, -.092, .272), (.042, .036, .050), .025); b.slab('head', h(0, -.050, .312), h(0, -.072, .318), .032 * H, .016 * H, unit(V(0, .5, 1)), .6, .012 * H); e('jaw', (0, -.142, .150), (.074, .036, .110), .05); e('jaw', (0, -.146, .245), (.036, .024, .040), .025)
AT, LK = (.122, .012, .200), unit(V(.44, .02, .90)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .032)), V(.108, .090, .044) * H, .040 * H, rot(0, 26, 6)); b.ell('head', h(*(a_ - LK * .058)), V(.104, .098, .068) * H, .012 * H, rot(0, 26, 0))
EYES['owl'] = [(-1.04, -.22), (-.78, .20), (-.20, .42), (.46, .46), (1.02, .24), (.98, -.18), (.54, -.62), (-.10, -.78), (-.74, -.60)]
_ep0 = hero.eye_paint
def eye_paint(x, y, shape, **k): q, g = _ep0(x, y, shape, **{**k, 'spark': 0.}); return alive(q, g, x, y, iris=k['iris'], pupil=(k['slit'], k['tall']), glow=.50, fibre=1.2, edge=.10, glint=.55, calm=.0)
hero.eye_paint = eye_paint
K.look('owl', at=AT, look=tuple(LK), size=.108, top='#7a2c0a', low='#ffb84a', tilt=5, lid=0, slit=.40, tall=.44, iris=(.02, -.06, .80), glow=.55, white='#2a0f0a', lash='#07050c', pupil='#080408')
q_ = K.dec[0]; p_ = catmull([(x_, y_, 0) for x_, y_ in EYES['owl'][:5]], 9)[:, :2]; o_ = q_['o'] + (q_['u'] * (p_[:, :1] * 1.03) + q_['v'] * (p_[:, 1:] + .22)) * q_['z'] - q_['d'] * .002 * H
for i in range(8): b.cap('head', o_[i], o_[i + 1], .0105 * H * (1 - .4 * abs(i - 4) / 4), .0105 * H * (1 - .4 * abs(i - 3) / 4), .030 * H)
lipy = lambda x_: -.128 - .015 * np.clip(np.abs(x_) / .07, 0, 1) ** 2
K.my = lambda P: K.hc[1] + H * lipy(P[:, 0] / H); K.mz = (9., 9.1); K.nos = []
K.freeze()
NL = catmull([V(0, .44, -.02), V(0, .530, .085), HC - V(0, .04, .02)], 60); BL = catmull([V(0, .56, .06), V(0, .47, -.05), V(0, .33, -.10), V(0, .20, -.17)], 60); K.nline, K.bline = NL, BL
# ============================================================ colours
SILVER = '#d3d6e6'
for q in ['deep', 'mid', 'guard', 'ruff', 'mask', 'tail', 'earin', 'earout']: K.pal(q, '#101018')
K.pal('flesh', ['#0b0a16', '#14122a', '#0b0a16']); HORN = ['#0a0712', '#2c2338', '#3a2f49', '#33283f', '#2c2338', '#0a0712']; K.pal('bone', HORN, rough=.30); K.pal('horn2', ['#0a0712', '#33283f', '#443a5a', '#5a5478', '#6d6a94', '#1c182e'], glow=(0, .03), rough=.28); K.pal('tip', ['#1c182e', '#74729e', '#9a9cc8', '#c3c9f2', '#dfe4ff'], glow=(.04, .32), rough=.30); K.pal('palm', ['#0b0a16', '#1c1626', '#2c2338', '#2c2338'], rough=.4); K.pal('nail', ['#55506e', '#a9add2', '#e2e7ff'], glow=.3)
RAMP = dict(deep=['#07060f', '#0b0a17', '#121024', '#1e1a3a'], mid=['#08070f', '#100e1e', '#211d3c', '#453c74'], guard=['#09080f', '#15132a', '#55507e', '#d9dcec'], ruff=['#0c0b18', '#1d1a34', '#57527e', '#c2c5dc'], mask=['#2b2742', '#6a678c', '#b4b6cf', '#eceef8'], tail=['#08070f', '#110f22', '#2a2450', '#6a5ab0'])
R0 = np.random.default_rng(5); J = lambda k=.12: 1 + R0.uniform(-k, k); arc = lambda n, o: np.linspace(0, np.pi, n) if not o else np.linspace(0, np.pi, n)[:-1] + np.pi / (n - 1) / 2
HA, HS, HF, HF1, HR2 = [], [], [], [], []
LIMB = dict(faR=(AR[0], AR[1], .055), fbR=(AR[1], AR[2], .042), baR=(LG[0], LG[1], .075), bbR=(LG[1], LG[2], .042))
def limb_of(q):   # elbow and knee lie close together at rest: whose skin is this?
    def f(k): a, z, r = LIMB[k]; t = np.clip((q - a) @ (z - a) / ((z - a) @ (z - a)), 0, 1); return np.linalg.norm(q - lerp(a, z, t)) / r
    return min(LIMB, key=f)
def arm(q):   # is this skin of the arm? then the breast may not grow hair there
    o = 9.
    for a, z in ((lerp(AR[0], AR[1], .12), AR[1]), (AR[1], AR[2])): t = np.clip((q - a) @ (z - a) / ((z - a) @ (z - a)), 0, 1); o = min(o, np.linalg.norm(q - lerp(a, z, t)))
    return o < .098
def hair(q, n, d, L_, w, bone, d2=None, mirror=True, cross=0., kind=None, sink=.010, to=None, prof=([0, .15, .45, .8, 1], [.70, .95, 1., .85, .55])):
    """a brushful of soft hair that thins out at its end"""
    d = unit(V(*d)); d2 = d if d2 is None else unit(V(*d2)); n0 = len(ST); stroke([q - n * sink, q + d * L_ * .34 + n * .006, q + lerp(d, d2, .6) * L_ * .68 + n * .010, q + lerp(d, d2, .9) * L_], w, n, bone, mirror, prof=prof, cross=cross, kind=int(R0.integers(4)) if kind is None else kind, m=6, cup=.10, nc=3); (HA if to is None else to).extend(ST[n0:]); del ST[n0:]
for i in range(10):   # the back: long soft guard hairs
    t = .0 + i * .105
    for a in arc(9, i % 2):
        if a > 2.45 and t < .55: continue
        q, T, n = K.aim(BL, t, a, .5)
        if arm(q): continue
        d = V(0, -1, 0) * (.9 + .3 * (a > 1.5)) + n * V(.45, 0, .45) + V(0, 0, -.30 if a < 1.6 else .10); hair(q, n, d, (.185 if a < 1.9 else .12) * J(.2), .040, 'chest' if t < .38 else 'spine' if t < .7 else 'hips', d + n * .5, a > .02, .5 if a < 1.2 else 0.)
for r, (z0, k, pal) in enumerate(((-.075, 1.15, 'mid'), (.010, .92, 'ruff'))):   # cheeks
    for i in range(8 - r):
        u = (i + .5 * r) / 7.2; y = lerp(.040, -.165, u); dx, dy, L_ = [np.interp(u, [0, .35, .7, 1], q) for q in ((.80, 1.0, .80, .30), (.30, -.10, -.65, -1.0), (.11, .16, .16, .12))]; q, n = K.hit(h(.02, y, z0 - .04 * u), V(1, 0, -.05), .4); lk(q, unit(n + V(0, 0, .8)), V(dx, dy, -.60), L_ * k * J(.1), .021 * k, pal, 'head', .10, V(dx * .5, dy * .8, -1.), -1., thick=.34)
for i in range(4):   # crown: a loose tuft between the ears
    for x in ((0, .055, .11) if i % 2 == 0 else (.028, .085)): q, n = K.hit(h(x, .05, .100 - .070 * i), V(x * 1.4, 1, 0), .4); lk(q, n, V(x * 1.2, .25, -1), (.085 + .022 * i) * J(.15), .017, 'guard' if (i + int(x * 40)) % 3 == 0 else 'mid', 'head', .22, V(x * 2.4, .65, -1), .3, .008, thick=.32)
for i, (t, L_) in enumerate(((.02, .17), (.24, .17), (.46, .16), (.66, .15), (.84, .13))):   # a bib of moonlight, from the cheeks down to the breast
    for a in arc(12, i % 2):
        q, T, n = K.aim(NL, t, a, .5)
        if arm(q) or abs(q[0]) > .150 or q[1] < .30: continue
        d = -T * .4 + V(0, -.9, 0) + n * .25; hair(q, n, d, L_ * J() * (1 + .25 * (a > 2)), .034, 'chest' if i < 2 else 'neck', d + n * .15, .02 < a < 3.12, 0., to=HS if a > 1.75 else HA)
for i in range(17):   # the tail, a great soft brush
    t = .02 + i * .057; g = np.interp(t, [0, .3, .7, 1], [.14, .24, .32, .30]); j = min(42, int(t * 43))
    for a in arc(6, i % 2): q, T, n = K.aim(TL, t, a, .3); T = unit(TL[min(43, j + 2)] - TL[max(0, j - 2)]); hair(q, n, T + n * .55, g * J(.15), .048, tb(j), T + n * .30, .02 < a < 3.12, 0.)
for bn, P0, P1, L_, m_ in (('faR', AR[0] - unit(AR[1] - AR[0]) * .05, AR[1], .100, 9), ('fbR', AR[1] - unit(AR[2] - AR[1]) * .05, AR[2], .080, 9), ('baR', LG[0], LG[1], .11, 4), ('bbR', LG[1], LG[2], .07, 4)):   # short soft hair on the limbs
    D = unit(P1 - P0); u_ = unit(np.cross(D, V(0, 0, 1))); w_ = np.cross(D, u_)
    for i in range(m_):
        o = lerp(P0, P1, .10 + (.92 if bn[0] == 'f' else .74) * i / m_)
        for a in np.arange(8) / 8 * 6.283 + .4 * (i % 2):
            n0 = u_ * np.cos(a) + w_ * np.sin(a); q, n = K.hit(o, n0, .085 if bn == 'fbR' else .10 if bn == 'faR' else .16)
            if limb_of(q)[0] != bn[0] or np.linalg.norm(q - o) > (.095 if bn == 'faR' else .088 if bn[0] == 'f' else .11): continue
            hair(q, n, D + n * .10, L_ * J(.15) * (1 - .62 * i / m_ if bn == 'faR' else .85 if bn == 'fbR' else 1), .021, bn, D + n * .05, to=HR2 if bn[0] == 'f' else HA)
for r in range(4):   # the silver face has no edge: four rows of short fur run from it into the black
    for ph in np.linspace(.03, 2.38, 32) + .038 * (r % 2) + R0.uniform(-.02, .02, 32):
        best = None
        for zz in np.linspace(1.3, -.4, 35):
            q, n = K.hit(h(0, -.005, .0), V(np.sin(ph), np.cos(ph), zz), .45); u = (q - K.hc) / H; dm = min(np.hypot((u[0] - .118) / 1.02, (u[1] - .010) / 1.08) - .150, np.hypot(u[0], u[1] + .085) - .088)
            if dm < -.004 and u[2] > .045: best = (q, n)
            elif best is not None: break
        if best is None: continue
        q, n = best; d = V(np.sin(ph) * .55, np.cos(ph) * .55, -1.); d = unit(d - n * (d @ n)); hair(q + d * (.021 * r - .034 + R0.uniform(-.008, .008)), n, d + n * .14 + unit(np.cross(d, n)) * R0.uniform(-.22, .22), .088 * J(.40) * (1 + .12 * r), .0110, 'head', d + n * .05, True, 0., to=(HF, HF, HF1, HA)[r], sink=.004, prof=([0, .2, .5, .8, 1], [.7, 1., .72, .34, .05]))
SH = catmull([V(.050, .600, .060), V(.105, .565, .040), AR[0], lerp(AR[0], AR[1], .5), AR[1], lerp(AR[1], AR[2], .3)], 60)
for i in range(13):   # one coat from the neck over the shoulder to the elbow
    j = 3 + i * 4; T = unit(SH[min(59, j + 3)] - SH[j - 3]); u_ = unit(np.cross(T, V(0, 0, 1))); w_ = np.cross(T, u_)
    for a in np.arange(9) / 9 * 6.283 + .35 * (i % 2):
        n0 = u_ * np.cos(a) + w_ * np.sin(a)
        if n0[0] < -.35: continue
        q, n = K.hit(SH[j], n0, .13)
        if limb_of(q)[0] == 'b' or np.linalg.norm(q - SH[j]) > .125: continue
        hair(q, n, T + n * .10, .110 * J(.2), .026, 'chest' if i < 4 else 'faR' if i < 11 else 'fbR', T + n * .06, to=HR2 if i > 3 else HA)
CJ = lerp(AR[1], LG[1], .5)
for i in range(95):   # elbow and knee, where the two coats meet
    z_ = 1 - 2 * (i + .5) / 95; a = i * 2.39996; n0 = V(np.sqrt(1 - z_ * z_) * np.cos(a), np.sqrt(1 - z_ * z_) * np.sin(a), z_)
    if n0[0] < -.25: continue
    q, n = K.hit(CJ, n0, .17); k = limb_of(q)
    if np.linalg.norm(q - CJ) < .165: fl = V(.05, -1, -.25 if k[0] == 'b' else .1); fl = fl - n * (fl @ n); fl = unit(fl + V(n[0], 0, n[2] + .3) * max(0, .5 - np.linalg.norm(fl))); hair(q, n, fl + n * .10, .100 * J(.2), .025, k, fl * .6 + V(0, -.6, 0), to=HR2)
EB, ET = (.165, .105, -.030), (.560, .500, -.090); EC, EW, EF, ES = dish(EB, ET, .235, (.14, .06, 1.), cup=.44, bend=.10, m=28, n=19)
grow(6)
# ============================================================ the pose first, because the hands are drawn where they will be
dk.ready(); K.pose = dict(spine=[.06, -.03, .05], chest=[.08, -.08, .06], neck=[.02, -.08, .04], head=[-.12, .10, .12]); WR = V(-.385, .490, .330); limb_to(('faL', 'fbL', 'fcL'), WR, (-.9, -.6, -.1)); limb_to(('faR', 'fbR', 'fcR'), AR[2], (.9, .2, -.3))
K.pose.update(tail0=[.05, -.78, 0], tail1=[0, -.74, .24], tail2=[0, -.42, .52], tail3=[0, -.20, .62], tail4=[0, .10, .62])
def seg(a, q, r, r2, bone, pal='bone'):   # one piece of a finger. Both ends are round and as thick as the next piece, so that the joint closes in every pose
    a, q = V(*a), V(*q); l = np.linalg.norm(q - a); d = (q - a) / l; g = lambda t: lerp(r, r2, t); bo = np.cross(d, V(1, .25, .1)); bo = unit(bo) * (1 if bo[2] + bo[1] * .5 > 0 else -1) * l * .055; A_ = lambda t: a + d * l * t + bo * 4 * t * (1 - t)
    K.hard2([a - d * r * .92, a - d * r * .55, a, A_(.22), A_(.5), A_(.80), q, q + d * r2 * .55, q + d * r2 * .92], [r * .30, r * .86, r * 1.06, g(.22) * .82, g(.5) * .74, g(.80) * .80, r2 * 1.06, r2 * .82, r2 * .30], pal, bone, False, n=26, seg=12)
def finger(P, r, bones, nail=.030, r1=None, pals=None):
    """dark polished horn with thin joints, silver only at the end, one line from the hand to a fine tip. P: joints in the finished pose, bones: one for every piece"""
    P = [V(*q) for q in P]; m = len(P) - 1; rr = np.linspace(r, r1 or r * .62, m + 1)
    for i in range(m): bn = bones[i]; seg(rest(bn, P[i]), rest(bn, P[i + 1]), rr[i], rr[i + 1], bn, pals[i] if pals else 'bone')
    if nail: bn = bones[-1]; q = rest(bn, P[-1]); d = unit(q - rest(bn, P[-2])); K.hard2([q - d * .004, q + d * nail * .4, q + d * nail], [rr[-1] * .97, rr[-1] * .62, .0008], 'nail', bn, False, n=10, seg=10)
# the hand that rests, long fingers held up off the dirt, only the tips touch
for sg, bn, W in ((1, 'fcR', AR[2]),):
    for i, a in enumerate((-.55, -.15, .22, .62)): l = (.80, 1.10, 1.0, .82)[i]; d = V(np.sin(a), 0, np.cos(a)); s_ = V(np.cos(a), 0, -np.sin(a)); k0 = W + V((i - 1.5) * .017, -.030, .020); finger([k0, k0 + d * .070 * l + V(0, .012, 0), k0 + d * .125 * l + V(0, -.028, 0), V(*(k0 + d * .158 * l)) * V(1, 0, 1) + V(0, .012, 0)], .0118, [bn] * 3, .016)
# the feet, holding the ground
for sg in (1, -1):
    bn = 'bcR' if sg > 0 else 'bcL'; m_ = V(sg, 1, 1)
    for i, a in enumerate((-.50, -.10, .28, .66)): d = V(np.sin(a), 0, np.cos(a)); k0 = V(.205 + (i - 1.5) * .014, .030, .085); finger([k0 * m_, (k0 + d * .050 + V(0, .012, 0)) * m_, (k0 + d * .092 + V(0, -.018, 0)) * m_], .0118, [bn] * 2, .016)
# the hand that knocks: the long finger rises and bends over like the neck of a crane
b.bone('fing0', 'fcL', V(0, 0, 0)); JN = [WR + V(-.010, .055, .030), V(-.455, .830, .355), V(-.525, 1.050, .430), V(-.660, 1.070, .540), V(-.735, .920, .615)]
b.bones.pop(); b.names.pop('fing0'); q = 'fcL'
for i in range(4): B(f'fing{i}', q, rest('fcL', JN[i])); q = f'fing{i}'
dk.ready(); FB = [f'fing{i}' for i in range(4)]; finger(JN, .0260, FB, .065, .0110, ['bone', 'bone', 'horn2', 'tip'])
for i, (dx, dz, l) in enumerate(((.030, .020, .9), (-.030, .000, .95), (-.052, -.012, .75))):   # the others are folded, they have manners
    k0 = WR + V(dx, .045 - .008 * i, .028 + dz); finger([k0, k0 + V(dx * .9, .065, .040) * l, k0 + V(dx * 1.2, .050, .095) * l, k0 + V(dx * 1.1, .005, .110) * l], .0118, ['fcL'] * 3, .014)
for i in range(4): k0 = JN[0] if i == 0 else WR + V((.030, -.030, -.052)[i - 1], .045, .028); a = rest('fcL', WR + V((0, .012, -.010, -.018)[i], -.030, .002)); seg(a, rest('fcL', k0), 0.0290 if i == 0 else .0150, .0260 if i == 0 else .0118, 'fcL', 'palm')   # the bones of the palm: they come out of the fur and carry the fingers
for sg, bn, W, D in ((1, 'fcR', AR[2], V(0, -.55, .75)), (-1, 'fcL', WR, V(0, .9, .3))):   # cuffs: the night runs out over the back of the hand
    R9 = dk.world(bn)[0]; D = unit(D); u_ = unit(np.cross(D, V(0, .3, 1))); w_ = np.cross(D, u_)
    for a in np.arange(9) / 9 * 6.283: n0 = u_ * np.cos(a) + w_ * np.sin(a); q = W - D * .045 + n0 * .026; hair(rest(bn, q), R9.T @ n0, R9.T @ (D + n0 * .25), .085 * J(.2), .019, bn, R9.T @ (D + n0 * .1), False, 0.)
# ============================================================ where it knocks, the air answers
TIP = JN[-1] + unit(JN[-1] - JN[-2]) * .036; [B(f'ring{i}', 'fing3', rest('fing3', TIP)) for i in range(3)]; dk.ready(); RW = dk.world('ring0')[0]
def ripple(x, y, no):   # three rings, each a little off its middle, brighter on one side, broken like light on water
    a = np.zeros(x.shape); g = np.zeros(x.shape); N_ = lambda u, v, w: noise3(np.stack([u, v, w], -1).reshape(-1, 3), 1., 3).reshape(x.shape) - .5
    for i, (R_, w, s, ox, oy, ph) in enumerate(((.20, .015, .85, .0, .0, 1.2), (.46, .023, .66, .025, -.03, 3.6), (.76, .032, .42, -.03, .035, 5.4))):
        if i != no: continue
        X_, Y_ = x - ox, (y - oy) * 1.05; r = np.hypot(X_, Y_); an = np.arctan2(Y_, X_); n = N_(np.cos(an) * 1.5 + i * 7., np.sin(an) * 1.5, 0 * r + i); m = N_(np.cos(an) * 2.6 + i * 3., np.sin(an) * 2.6, r * 2.); d = r - R_ * (1 + .20 * n); ww = w * (1 + 1.0 * m).clip(.5, 1.6); k = s * (.36 + .64 * smooth(-.6, .7, np.cos(an - ph) * .6 + m * 1.0)); a = np.maximum(a, k * np.exp(-(d / ww) ** 2)); g = np.maximum(g, k * .34 * np.exp(-np.abs(d) / (w * 3.2)))
    r = np.hypot(x, y); core = .16 * np.exp(-(r / .20) ** 2) * (no == 0); al = np.clip(a * .9 + g + core, 0, 1) * smooth(1., .80, r); al = np.where(al < .03, 0, al); c = mix(mix(X('#5a4ab8'), X('#a9aef4'), np.clip((a + g) * 1.3, 0, 1)), X('#f4f6ff'), np.clip(a * .9 + core, 0, 1)); return c, c * (.40 + .45 * a + .3 * core)[..., None], al
RAX = unit(V(.10, .10, 1)); RIP = [disc(f'ripple{i}', rest(f'ring{i}', TIP + RAX * .006 * (i - 1)), .31, f'ring{i}', lambda x, y, i=i: ripple(x, y, i), tuple(RW.T @ RAX), up=tuple(RW.T @ V(0, 1, 0))) for i in range(3)]
# ============================================================ the night begins here: ears, shoulders, back and tail thin out into the dark
m_ = 18; HW = []
def wisp(q, d, d2, L_, w, bone, nrm, mirror=True, curl=.12):
    """a thread of night: broad and black where it leaves the fur, nothing at its end"""
    q, d, d2 = V(*q), unit(V(*d)), unit(V(*d2)); s_ = unit(np.cross(d, V(*nrm))); c_ = R0.uniform(-1, 1) * curl * L_; n0 = len(ST)
    stroke([q - d * .03, q + d * L_ * .25 + s_ * c_ * .5, q + d * L_ * .42 + d2 * L_ * .12 + s_ * c_, q + d * L_ * .50 + d2 * L_ * .35 - s_ * c_ * .3, q + d * L_ * .52 + d2 * L_ * .62 - s_ * c_], w, nrm, bone, mirror, prof=([0, .15, .45, .8, 1], [.9, 1., .72, .36, .12]), cross=.7, m=13, nc=3); HW.extend(ST[n0:]); del ST[n0:]
up_ = unit(EC[-1] - EC[0])
for j in range(1, m_ - 3, 2):   # the back of the ear has fur as well
    for x in np.linspace(-.8, .8, 6) + (.10 if j % 4 == 1 else -.05): hair(EC[int(j * 28 / 18)] + ES * EW[int(j * 28 / 18)] * x + EF * (.20 * EW[int(j * 28 / 18)] - .51 * EW[int(j * 28 / 18)] * (1 - x * x) - .022), -EF, up_ + ES * x * .5 - EF * .22, .13 * J(.2), .040, 'head', up_ + ES * x * .7 - EF * .1, sink=.0)
for r in range(3):
    for x in np.linspace(-1, 1, 15 if r != 1 else 14):   # round the rim of the ear, from one root over the tip to the other
        u = 1 - abs(x) ** 1.5; j = int(np.clip(3 + u * (m_ - 5), 3, m_ - 2)); sx = np.sign(x) * min(1, 1.25 * abs(x) ** .5) if abs(x) > .02 else 0.; o = EC[int(j * 28 / 18)] + ES * EW[int(j * 28 / 18)] * sx * .90 + EF * EW[int(j * 28 / 18)] * (.12 - .22 * r); d = unit(o - (EC[m_ // 2] - up_ * .02))
        if r < 2: hair(o - d * .035, EF, d, (.10 + .04 * r + .05 * u) * J(.25), .045, 'head', d + up_ * .35 + V(0, .12, -.35), True, .5)
        else:
            for k in range(2): wisp(o + ES * R0.uniform(-.03, .03), d + V(0, 0, -.12 - .25 * k), up_ * .4 + V(.05, .75, -.65), (.20 + .20 * u) * J(.3), .028 - .008 * k, 'head', EF)
for i in range(30):   # shoulders and back go up into the dark
    t = .0 + .022 * i; a = (.0, .55, 1.0, .28, 1.3)[i % 5]; q, T, n = K.aim(BL, t, a, .5); wisp(q, n * V(1.2, .8, 1.) + V(0, .15, -.45), V(.1 * a, .8, -.6), (.36 - .004 * i) * J(.3), .042, 'chest' if t < .38 else 'spine', unit(np.cross(T, n) + n * .3), a > .05)
for i in range(22):   # and so does the end of the tail
    j = int(np.interp(i, [0, 21], [20, 42])); T = unit(TL[min(43, j + 2)] - TL[max(0, j - 2)]); q, T_, n = K.aim(TL, j / 43, (i * 2.4) % 3.1, .3); wisp(q + T * .06, T + n * .45, T * .8 + n * .3, .34 * J(.3), .036, tb(j), n, i % 2 == 0)
extras([strokes(lst=HF, thread=True, fade=.45, main='#a3a5c0', rim='#7f809e', hot='#3a3852', glow=.0, name='face', strong=1.), strokes(lst=HF1, thread=True, fade=.30, main='#5d5b78', rim='#2e2b44', hot='#121022', glow=.0, name='face1', strong=1.), strokes(lst=HR2, edge=.30, root=.8, deep='#05040c', main='#121022', rim='#40348a', hot='#7a6cc8', glow=.04, dry=.12, name='arms', strong=1.), strokes(lst=HS, deep='#17152c', main='#3a3760', rim='#8a88b4', hot='#e2e4f2', glow=.03, dry=.15, edge=.35, root=.9, name='bib', strong=1.), strokes(lst=HA, edge=.18, root=.8, deep='#05040c', main='#121022', rim='#2c2650', hot='#b4b2d6', glow=.05, dry=.10, name='hair', strong=1.), strokes(lst=HW, thread=True, main='#05040c', rim='#0d0a1e', hot='#3b2f7c', glow=.10, name='wisps', seed=7.)] + RIP)
# ============================================================ paint
def hard(k, P, sv, N, ed):
    q0, hm, r, em = Beast._hard(K, k, P, sv, N, ed); names = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(names) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1) * 2 - 1
    for j in np.unique(i):
        z = i == j; nm = names[j]; T, x1 = t[z], x[z]; ax_ = np.abs(x1)
        if nm in RAMP: st_ = .5 + .30 * np.cos(x1 * 15.7) + .20 * np.cos(x1 * 27. + T * 3.); q = ramp(RAMP[nm], np.clip(T + .08 * (st_ - .5), 0, 1)) * (.70 + .30 * st_)[:, None]; q0[z] = q; hm[z] = .0016 * st_; r[z] = .72; em[z] = 0
        elif nm == 'earin':
            C_ = np.stack([x1 * 3., T * 2.4, 0 * T], 1); v = np.abs(((x1 * (1.1 - .5 * T)) * 3.2 + .35 * np.sin(T * 5.)) % 1 - .5) * 2; ve = np.max([np.exp(-((x1 - k_ * (.22 + .95 * T) - .05 * np.sin(T * 6. + k_ * 9.)) / .040) ** 2) for k_ in (-.62, -.20, .24, .60)], 0) * smooth(.98, .45, T) * smooth(.0, .15, T); q = mix(X('#6a4a86'), X('#1d1836'), smooth(.0, .75, np.hypot(x1 * .9, (T - .30) * 1.5))); q = mix(q, X('#9a78b8'), ve * .20); q = mix(q, X('#0a0916'), smooth(.62, .98, np.maximum(ax_, T)) * .95); q0[z] = q; em[z] = X('#5a3a80') * (.10 * smooth(.6, .0, np.hypot(x1, (T - .30) * 1.6)))[:, None]; r[z] = .7
        elif nm == 'earout': q0[z] = mix(X('#15122a'), X('#08070f'), smooth(.3, .9, T)); r[z] = .7
    return q0, hm, r, em
K._hard = hard
def mask(A, N, q, P):   # a silver heart round the eyes and down the nose
    x, y = np.abs(q[:, 0]), q[:, 1]; d = np.minimum(np.hypot((x - .118) / 1.02, (y - .010) / 1.08) - .150, np.hypot(x / 1.0, (y + .085) / 1.0) - .088); return smooth(.018, -.022, d + .020 * (noise3(P, 40., 2) - .5)) * smooth(.015, .085, q[:, 2]) * .92, '#a9abc6', .0
def ring_(A, N, q, P): x, y = np.abs(q[:, 0]), q[:, 1]; d = np.hypot((x - .122) / 1.06, (y - .008) / 1.0) - .108; return smooth(.020, -.008, d) * (q[:, 2] > .05) * .95, '#17132a', 0.
bridge = lambda A, N, q, P: (smooth(.030, .010, np.abs(q[:, 0])) * smooth(.0, .06, q[:, 1]) * smooth(.06, .15, q[:, 2]) * .85, '#dfe1f0', .0)
nose = lambda A, N, q, P: (smooth(1.08, .92, np.hypot(q[:, 0] / .034, (q[:, 1] + .058) / .023)) * (q[:, 2] > .26), '#d9899a', .0)
lips = lambda A, N, q, P: (smooth(.0060, .0026, np.abs(P[:, 1] - K.my(P)) / H) * smooth(.15, .19, q[:, 2]) * smooth(.066, .044, np.abs(q[:, 0])), '#1a1020', 0.)
K.coat('#0f0e1c', '#100f1e', '#1c1a30', 'fur', .020, .55, tone=.32, gap=.28, legs=None, nose=None, mouthc='#2a0f1c', rough=.72, marks=[mask, ring_, bridge, nose, lips])
from wonder import wonder
wonder(K, trace='shadow', heart=(0, .5, 0), pulse=1.2, power='ring0', reach=.22)
if __name__ == '__main__': K.save(res=.0048, tris=42500)
