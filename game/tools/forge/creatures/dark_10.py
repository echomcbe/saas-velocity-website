"""DARK 10. OMENOCK, the Midnight Caller. 1 m.
ONE IDEA: a small listener whose fur is so deep that the night begins in it; only the bones of its hands shine, like moon silver, and one endless finger knocks on empty air.
Power: the tip of the long finger; where it knocks the air answers with a ripple of moonlight, One Knock and Three at Midnight.
WHAT CANNOT BE: the air is a door. Ears, shoulders and tail have no edge, they thin out into starless dark.
A FACE: two amber night eyes in a silver mask, a small pink nose, a mouth that is a little open with listening. Curious and kind, never a bad omen.
LINE: ears like two dishes, round hunched back, the finger like the neck of a crane. COLOUR: midnight, moon silver, violet edge, amber only in the eyes.
The ripple hangs on ring0 at the finger tip, the finger has bones of its own (fing0 to fing3), nothing lies on the ground."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import hero, kit
from darkkit2 import *
import darkkit as dk
from eyes import alive
GLOW = '#8f86e8'
K = use2(Pawed('dark_10')); b = K.b; K.alive = .06; K.shade = (.62, .58, .80); K.orn = 1.
B = b.bone; H = .80; HC = V(0, .745, .205); K.H, K.hc, K.S, K.L = H, HC, .60, .3
# ============================================================ skeleton, already sitting on its heels
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .22, -.14]); B('spine', 'hips', [0, .33, -.12]); B('chest', 'spine', [0, .45, -.03]); B('neck', 'chest', [0, .56, .06]); B('head', 'neck', HC + V(0, -.10, -.10) * H); B('jaw', 'head', HC + V(0, -.12, .02) * H)
TAIL = [(0, .20, -.27), (0, .16, -.46), (0, .15, -.68), (0, .15, -.92), (0, .15, -1.16), (0, .15, -1.38)]; K.tail = [V(*q) for q in TAIL]; p = 'hips'
for i in range(5): p = B(f'tail{i}', p, TAIL[i])
K.nk = [V(0, .56, .06)]; K.nb = K.nk[0]
AR = [V(.140, .530, .045), V(.285, .350, .070), V(.235, .120, .240)]; LG = [V(.095, .235, -.09), V(.255, .400, .125), V(.200, .095, .010)]
for n_, par_, J in (('f', 'chest', AR), ('b', 'hips', LG)):
    q = par_
    for k, j in zip('abc', J): K.pair(n_ + k, q, j); q = n_ + k
E_ = lambda bn, q, r, k, R=None: b.ell(bn, V(*q), list(r), k, R)
E_('hips', (0, .215, -.140), (.165, .165, .160), .08); E_('spine', (0, .330, -.100), (.160, .175, .150), .10); E_('chest', (0, .455, -.010), (.158, .160, .150), .10, rot(24)); E_('chest', (.080, .545, .000), (.085, .070, .090), .07); b.cap('neck', V(0, .52, .02), V(0, .63, .13), .125, .118, .09)
b.cap('faR', AR[0], AR[1], .060, .040, .05); E_('faR', lerp(AR[0], AR[1], .35), (.046, .085, .050), .04, align(AR[1] - AR[0])); b.cap('fbR', AR[1], AR[2], .042, .022, .03); E_('fbR', lerp(AR[1], AR[2], .26), (.043, .085, .046), .03, align(AR[2] - AR[1])); E_('fcR', AR[2] + V(0, -.020, .012), (.032, .036, .028), .02)
b.cap('baR', LG[0], LG[1], .088, .054, .06); E_('baR', lerp(LG[0], LG[1], .40), (.082, .130, .090), .05, align(LG[1] - LG[0])); b.cap('bbR', LG[1], LG[2], .044, .020, .035); E_('bbR', lerp(LG[1], LG[2], .30), (.038, .080, .044), .03, align(LG[2] - LG[1])); b.cap('bcR', LG[2], V(.205, .032, .085), .024, .022, .02)
TL, tb = smooth_tail(TAIL, (.050, .060, .066, .060, .044, .012), root=((0, .21, -.20), .07))
# ============================================================ head: wide skull, big deep eyes, a small blunt muzzle
h = K.h; e, c = K._e, K._c; Z = .330; K.nz = Z
e('head', (0, .035, -.030), (.232, .205, .225), .06); e('head', (0, .110, .070), (.165, .100, .145), .08); e('head', (.130, -.070, .060), (.092, .092, .120), .07)
c('head', (0, .030, .175), (0, -.052, .280), .056, .044, .06); e('head', (.030, -.092, .272), (.042, .036, .050), .025); b.slab('head', h(0, -.050, .312), h(0, -.072, .318), .032 * H, .016 * H, unit(V(0, .5, 1)), .6, .012 * H); e('jaw', (0, -.142, .150), (.074, .036, .110), .05); e('jaw', (0, -.146, .245), (.036, .024, .040), .025)
AT, LK = (.122, .012, .200), unit(V(.44, .02, .90)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .032)), V(.108, .100, .044) * H, .040 * H, rot(0, 26, 6)); b.ell('head', h(*(a_ - LK * .058)), V(.104, .098, .068) * H, .012 * H, rot(0, 26, 0))
EYES['owl'] = [(-1.04, -.22), (-.78, .30), (-.20, .62), (.46, .66), (1.02, .34), (.98, -.18), (.54, -.62), (-.10, -.78), (-.74, -.60)]
_ep0 = hero.eye_paint
def eye_paint(x, y, shape, **k): q, g = _ep0(x, y, shape, **{**k, 'spark': 0.}); return alive(q, g, x, y, iris=k['iris'], pupil=(k['slit'], k['tall']), glow=.55, fibre=1., edge=.10, glint=.55, calm=.0)
hero.eye_paint = eye_paint
K.look('owl', at=AT, look=tuple(LK), size=.108, top='#b8480c', low='#ffb648', tilt=5, lid=0, slit=.40, tall=.44, iris=(.02, -.06, .80), glow=.55, white='#2a0f0a', lash='#07050c', pupil='#080408')
q_ = K.dec[0]; p_ = catmull([(x_, y_, 0) for x_, y_ in EYES['owl'][:5]], 9)[:, :2]; o_ = q_['o'] + (q_['u'] * (p_[:, :1] * 1.03) + q_['v'] * (p_[:, 1:] + .22)) * q_['z'] - q_['d'] * .002 * H
for i in range(8): b.cap('head', o_[i], o_[i + 1], .0105 * H * (1 - .4 * abs(i - 4) / 4), .0105 * H * (1 - .4 * abs(i - 3) / 4), .030 * H)
lipy = lambda x_: -.128 + .027 * np.clip(np.abs(x_) / .07, 0, 1) ** 2
K.my = lambda P: K.hc[1] + H * lipy(P[:, 0] / H); K.mz = (.16, .35); K.nos = []
K.freeze()
NL = catmull([V(0, .44, -.02), V(0, .56, .06), HC - V(0, .04, .02)], 60); BL = catmull([V(0, .58, .04), V(0, .46, -.04), V(0, .33, -.10), V(0, .20, -.17)], 60); K.nline, K.bline = NL, BL
# ============================================================ colours
SILVER = '#d3d6e6'
for q in ['deep', 'mid', 'guard', 'ruff', 'mask', 'tail', 'earin', 'earout']: K.pal(q, '#101018')
K.pal('flesh', ['#0b0a16', '#14122a', '#0b0a16']); K.pal('bone', ['#e2e7ff', '#8d97d6', '#e6eaff'], glow=(.16, .22), rough=.7); K.pal('nail', ['#a9aede', '#ffffff'], glow=.3)
RAMP = dict(deep=['#07060f', '#0b0a17', '#121024', '#1e1a3a'], mid=['#08070f', '#100e1e', '#211d3c', '#453c74'], guard=['#09080f', '#15132a', '#55507e', '#d9dcec'], ruff=['#0c0b18', '#1d1a34', '#57527e', '#c2c5dc'], mask=['#2b2742', '#6a678c', '#b4b6cf', '#eceef8'], tail=['#08070f', '#110f22', '#2a2450', '#6a5ab0'])
R0 = np.random.default_rng(5); J = lambda k=.12: 1 + R0.uniform(-k, k); arc = lambda n, o: np.linspace(0, np.pi, n) if not o else np.linspace(0, np.pi, n)[:-1] + np.pi / (n - 1) / 2
HA, HS = [], []
def arm(q):   # is this skin of the arm? then the breast may not grow hair there
    o = 9.
    for a, z in ((lerp(AR[0], AR[1], .35), AR[1]), (AR[1], AR[2])): t = np.clip((q - a) @ (z - a) / ((z - a) @ (z - a)), 0, 1); o = min(o, np.linalg.norm(q - lerp(a, z, t)))
    return o < .078
def hair(q, n, d, L_, w, bone, d2=None, mirror=True, cross=0., kind=None, sink=.010, to=None):
    """a brushful of soft hair that thins out at its end"""
    d = unit(V(*d)); d2 = d if d2 is None else unit(V(*d2)); n0 = len(ST); stroke([q - n * sink, q + d * L_ * .34 + n * .006, q + lerp(d, d2, .6) * L_ * .68 + n * .010, q + lerp(d, d2, .9) * L_], w, n, bone, mirror, prof=([0, .15, .45, .8, 1], [.70, .95, 1., .85, .55]), cross=cross, kind=int(R0.integers(4)) if kind is None else kind, m=9, cup=.10); (HA if to is None else to).extend(ST[n0:]); del ST[n0:]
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
    for a in arc(6, i % 2): q, T, n = K.aim(TL, t, a, .3); T = unit(TL[min(43, j + 2)] - TL[max(0, j - 2)]); hair(q, n, T + n * .55, g * J(.15), .048, tb(j), T + n * .30, .02 < a < 3.12, .6)
for bn, P0, P1, L_, m_ in (('faR', AR[0], AR[1], .085, 4), ('fbR', AR[1], AR[2], .070, 5), ('baR', LG[0], LG[1], .11, 4), ('bbR', LG[1], LG[2], .07, 4)):   # short soft hair on the limbs
    D = unit(P1 - P0); u_ = unit(np.cross(D, V(0, 0, 1))); w_ = np.cross(D, u_)
    for i in range(m_):
        o = lerp(P0, P1, .14 + .70 * i / m_)
        for a in np.arange(8) / 8 * 6.283 + .4 * (i % 2): n0 = u_ * np.cos(a) + w_ * np.sin(a); q, n = K.hit(o, n0, .16)
            if np.linalg.norm(q - o) > (.062 if bn[0] == 'f' else .11): continue
            hair(q, n, D + n * .10, L_ * J(.15), .021, bn, D + n * .12)
EB, ET = (.165, .105, -.030), (.560, .500, -.090); EC, EW, EF, ES = dish(EB, ET, .235, (.14, .06, 1.), cup=.44, bend=.10)
grow(6)
# ============================================================ the pose first, because the hands are drawn where they will be
dk.ready(); K.pose = dict(chest=[.0, -.05, 0], neck=[-.02, -.04, 0], head=[.02, .10, .13]); WR = V(-.300, .520, .370); limb_to(('faL', 'fbL', 'fcL'), WR, (-.9, -.6, -.1))
K.pose.update(tail0=[.05, -.62, 0], tail1=[0, -.62, .10], tail2=[0, -.42, .42], tail3=[0, -.20, .62], tail4=[0, .10, .62])
def seg(a, q, r, bone, k=1.):   # one small bone: soft knob, thin waist, soft knob
    a, q = V(*a), V(*q); d = q - a; l = np.linalg.norm(d); bow = unit(np.cross(d, V(1, .2, .1))) * l * .035; K.hard2([a + d * t + bow * 4 * t * (1 - t) for t in (.005, .07, .24, .50, .78, .94, .998)], np.array([.45, 1.06, .80, .70, .82, 1.0, .40]) * r * k, 'bone', bone, False, n=18, seg=10)
def finger(P, r, bones, nail=.030, r1=None):
    """flesh of night, bones of moon silver. P: joints in the finished pose, bones: one for every piece"""
    P = [V(*q) for q in P]; m = len(P) - 1; rr = np.linspace(r, r1 or r * .72, m + 1)
    for i in range(m): bn = bones[i]; a, q = rest(bn, P[i]), rest(bn, P[i + 1]); K.hard2([a, lerp(a, q, .5), q], [rr[i] * .66, rr[i] * .16, rr[i + 1] * .66], 'flesh', bn, False, n=8, seg=8); seg(a, q, rr[i] * 1.10, bn)
    if nail: bn = bones[-1]; q = rest(bn, P[-1]); d = unit(q - rest(bn, P[-2])); K.hard2([q - d * .006, q + d * nail * .5, q + d * nail], [rr[-1] * .85, rr[-1] * .55, .0008], 'nail', bn, False, n=8, seg=8)
# the hand that rests, long fingers held up off the dirt, only the tips touch
for sg, bn, W in ((1, 'fcR', AR[2]),):
    for i, a in enumerate((-.55, -.15, .22, .62)): l = (.80, 1.10, 1.0, .82)[i]; d = V(np.sin(a), 0, np.cos(a)); s_ = V(np.cos(a), 0, -np.sin(a)); k0 = W + V((i - 1.5) * .017, -.030, .020); finger([k0, k0 + d * .070 * l + V(0, .012, 0), k0 + d * .125 * l + V(0, -.028, 0), V(*(k0 + d * .158 * l)) * V(1, 0, 1) + V(0, .012, 0)], .0118, [bn] * 3, .016)
# the feet, holding the ground
for sg in (1, -1):
    bn = 'bcR' if sg > 0 else 'bcL'; m_ = V(sg, 1, 1)
    for i, a in enumerate((-.50, -.10, .28, .66)): d = V(np.sin(a), 0, np.cos(a)); k0 = V(.205 + (i - 1.5) * .014, .030, .085); finger([k0 * m_, (k0 + d * .050 + V(0, .012, 0)) * m_, (k0 + d * .092 + V(0, -.018, 0)) * m_], .0118, [bn] * 2, .016)
# the hand that knocks: the long finger rises and bends over like the neck of a crane
b.bone('fing0', 'fcL', V(0, 0, 0)); JN = [WR + V(-.010, .055, .030), V(-.345, .850, .440), V(-.440, 1.075, .550), V(-.585, 1.090, .690), V(-.665, .930, .765)]
b.bones.pop(); b.names.pop('fing0'); q = 'fcL'
for i in range(4): B(f'fing{i}', q, rest('fcL', JN[i])); q = f'fing{i}'
dk.ready(); FB = [f'fing{i}' for i in range(4)]; finger(JN, .0235, FB, .046, .0125)
for i, (dx, dz, l) in enumerate(((.030, .020, .9), (-.030, .000, .95), (-.052, -.012, .75))):   # the others are folded, they have manners
    k0 = WR + V(dx, .045 - .008 * i, .028 + dz); finger([k0, k0 + V(dx * .9, .065, .040) * l, k0 + V(dx * 1.2, .050, .095) * l, k0 + V(dx * 1.1, .005, .110) * l], .0118, ['fcL'] * 3, .014)
for i in range(4): k0 = JN[0] if i == 0 else WR + V((.030, -.030, -.052)[i - 1], .045, .028); a = rest('fcL', WR + V((0, .010, -.010, -.018)[i], -.010, .004)); seg(a, rest('fcL', k0), .0115, 'fcL')
for sg, bn, W, D in ((1, 'fcR', AR[2], V(0, -.55, .75)), (-1, 'fcL', WR, V(0, .9, .3))):   # cuffs: the night runs out over the back of the hand
    R9 = dk.world(bn)[0]; D = unit(D); u_ = unit(np.cross(D, V(0, .3, 1))); w_ = np.cross(D, u_)
    for a in np.arange(9) / 9 * 6.283: n0 = u_ * np.cos(a) + w_ * np.sin(a); q = W - D * .045 + n0 * .026; hair(rest(bn, q), R9.T @ n0, R9.T @ (D + n0 * .25), .085 * J(.2), .019, bn, R9.T @ (D + n0 * .1), False, 0.)
# ============================================================ where it knocks, the air answers
TIP = JN[-1] + unit(JN[-1] - JN[-2]) * .036; B('ring0', 'fing3', rest('fing3', TIP)); dk.ready(); RW = dk.world('ring0')[0]
def ripple(x, y):
    r = np.hypot(x, y); an = np.arctan2(y, x); n = noise3(np.stack([np.cos(an) * 2.2, np.sin(an) * 2.2, r * 3.], -1).reshape(-1, 3), 1., 3).reshape(x.shape) - .5; r2 = r + .030 * n; a = np.zeros(x.shape); g = np.zeros(x.shape)
    for R_, w, s in ((.10, .016, 1.), (.25, .020, 1.), (.43, .024, .90), (.63, .026, .72), (.84, .026, .46)): d = r2 - R_; a = np.maximum(a, s * np.exp(-(d / w) ** 2)); g = np.maximum(g, s * np.exp(-np.abs(d) / .075) * (d < 0) * .62)
    core = np.exp(-(r / .060) ** 2) + .42 * np.exp(-(r / .30) ** 2); al = np.clip(np.maximum(np.maximum(a, g), core), 0, 1) * smooth(1., .90, r) * (.80 + .5 * n).clip(0, 1); c = mix(mix(X('#5a4ab8'), X('#aab2f2'), np.clip(g * 1.5, 0, 1)), X('#f6f8ff'), np.clip(a + core, 0, 1)); return c, c * (.45 + .45 * a + .3 * core)[..., None], al
RIP = disc('ripple', rest('ring0', TIP), .37, 'ring0', ripple, tuple(RW.T @ unit(V(.10, .10, 1))), up=tuple(RW.T @ V(0, 1, 0)))
# ============================================================ the night begins here: ears, shoulders, back and tail thin out into the dark
m_ = len(EW)
for r in range(2):
    for x in np.linspace(-1, 1, 15 - r):   # round the rim of the ear, from one root over the tip to the other
        u = 1 - abs(x) ** 1.5; j = int(np.clip(3 + u * (m_ - 5), 3, m_ - 2)); sx = np.sign(x) * min(1, 1.25 * abs(x) ** .5) if abs(x) > .02 else 0.; o = EC[j] + ES * EW[j] * sx * .90 + EF * EW[j] * (.12 - .30 * r); up_ = unit(EC[-1] - EC[0]); d = unit(o - (EC[m_ // 2] - up_ * .02)); hair(o - d * .035, EF, d, (.15 + .07 * r + .13 * u) * J(.15), .056, 'head', d + up_ * .35 + V(0, .12, -.35), True, .5)
for i in range(18):   # shoulders and back go up into the dark
    t = .0 + .032 * i; a = (.0, .55, 1.0, .28)[i % 4]; q, T, n = K.aim(BL, t, a, .5); hair(q, unit(np.cross(T, n) + n * .3), n * V(1.2, .8, 1.) + V(0, .45, -.25), (.34 - .008 * i) * J(.2), .062, 'chest' if t < .38 else 'spine', V(.1 * a, 1, -.5), a > .05, .7)
extras([strokes(lst=HS, deep='#17152c', main='#3a3760', rim='#8a88b4', hot='#e2e4f2', glow=.03, dry=.15, edge=.35, root=.9, name='bib', strong=1.), strokes(lst=HA, edge=.18, root=.8, deep='#05040c', main='#121022', rim='#2c2650', hot='#b4b2d6', glow=.05, dry=.10, name='hair', strong=1.), RIP])
# ============================================================ paint
def hard(k, P, sv, N, ed):
    q0, hm, r, em = Beast._hard(K, k, P, sv, N, ed); names = list(K.pi); i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(names) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(K.sidev, 0, 1) * 2 - 1
    for j in np.unique(i):
        z = i == j; nm = names[j]; T, x1 = t[z], x[z]; ax_ = np.abs(x1)
        if nm in RAMP: st_ = .5 + .30 * np.cos(x1 * 15.7) + .20 * np.cos(x1 * 27. + T * 3.); q = ramp(RAMP[nm], np.clip(T + .08 * (st_ - .5), 0, 1)) * (.70 + .30 * st_)[:, None]; q0[z] = q; hm[z] = .0016 * st_; r[z] = .72; em[z] = 0
        elif nm == 'earin':
            C_ = np.stack([x1 * 3., T * 2.4, 0 * T], 1); v = np.abs(((x1 * (1.1 - .5 * T)) * 3.2 + .35 * np.sin(T * 5.)) % 1 - .5) * 2; ve = 0 * v; q = mix(X('#6a4a86'), X('#1d1836'), smooth(.0, .75, np.hypot(x1 * .9, (T - .30) * 1.5))); q = mix(q, X('#9a78b8'), ve * .5); q = mix(q, X('#0a0916'), smooth(.62, .98, np.maximum(ax_, T)) * .95); q0[z] = q; em[z] = X('#5a3a80') * (.10 * smooth(.6, .0, np.hypot(x1, (T - .30) * 1.6)))[:, None]; r[z] = .7
        elif nm == 'earout': q0[z] = mix(X('#15122a'), X('#08070f'), smooth(.3, .9, T)); r[z] = .7
    return q0, hm, r, em
K._hard = hard
def mask(A, N, q, P):   # a silver heart round the eyes and down the nose
    x, y = np.abs(q[:, 0]), q[:, 1]; d = np.minimum(np.hypot((x - .118) / 1.02, (y - .010) / 1.08) - .150, np.hypot(x / 1.0, (y + .085) / 1.0) - .088); return smooth(.018, -.022, d + .020 * (noise3(P, 40., 2) - .5)) * (q[:, 2] > .02) * .92, '#a9abc6', .0
def ring_(A, N, q, P): x, y = np.abs(q[:, 0]), q[:, 1]; d = np.hypot((x - .122) / 1.06, (y - .008) / 1.0) - .108; return smooth(.020, -.008, d) * (q[:, 2] > .05) * .95, '#17132a', 0.
bridge = lambda A, N, q, P: (smooth(.030, .010, np.abs(q[:, 0])) * smooth(.0, .06, q[:, 1]) * smooth(.06, .15, q[:, 2]) * .85, '#dfe1f0', .0)
nose = lambda A, N, q, P: (smooth(1.08, .92, np.hypot(q[:, 0] / .034, (q[:, 1] + .058) / .023)) * (q[:, 2] > .26), '#d9899a', .0)
lips = lambda A, N, q, P: (smooth(.0075, .0030, np.abs(P[:, 1] - K.my(P)) / H) * smooth(.17, .21, q[:, 2]) * smooth(.10, .06, np.abs(q[:, 0])), '#1a1020', 0.)
K.coat('#0f0e1c', '#100f1e', '#1c1a30', 'fur', .020, .55, tone=.32, gap=.28, legs=None, nose=None, mouthc='#2a0f1c', rough=.72, marks=[mask, ring_, bridge, nose, lips])
from wonder import wonder
wonder(K, trace='shadow', heart=(0, .5, 0), pulse=1.2, power='ring0', reach=.22)
if __name__ == '__main__': K.save(res=.0048, tris=60000)
