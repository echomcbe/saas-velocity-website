"""ICE 2, STAGE 1. MORRIN, the calf that will be Morainoth. Wool, ice, eyes and trunk tools come from ice_02.py.
Power: a bobble of snow on the top of his head that never melts, and in it one small splinter of old ice that has begun to glow.
ONE IDEA: he stands on his own trunk and does not know who is holding him.
THE MARK that goes through all three stages: ice that grows out of him with a light at its root. Here one splinter in a snowball; Morainel's hump breaks open at the top; Morainoth carries the whole glacier.
WHAT IS STILL A CHILD: more wool than calf, only the toes look out; a dome of a head, big eyes, tusks like two milk teeth, a trunk too long for him.
SHAPE MOTIF: the bell. OUTLINE: a woollen bell with a bobble, and one line that runs from the face to the foot."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from family import reader, stand, turned, lay, ball_socket, settle
use = reader('ice_02')
exec(use('import sys', 'K = Glacier(', ("['#22125a', '#4a2ab0', '#7a56e0', '#b49cff']", "['#150e40', '#34218a', '#5f43c4', '#9f8aec']")))
K = Glacier('ice_02_s1'); b = K.b; B = b.bone; K.alive = .50; K.shade = (.40, .42, .78)
exec(use('def pal(', '# ================= body')); K.pals['fall']['a'] = K.pals['fall2']['a'] = K.pals['hair']['a'] = 1.30          # no light in the tips yet
# ================= body: a bell on four short pillars
H = K.H = .82; K.S, K.L, K.G, K.leg = .55, .22, .2, .42; HC = K.hc = V(0, .640, .385); NK = [V(0, .530, .200), V(0, .590, .295)]; K.nk = NK; K.nb = NK[0]; h = K.h
TAIL = [V(*q) for q in ((0, .455, -.365), (0, .420, -.420), (0, .355, -.450), (0, .275, -.455))]; K.tail = TAIL
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .420, -.200]); B('spine', 'hips', [0, .455, -.030]); B('chest', 'spine', [0, .465, .120]); B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, -.06, -.13)); B('jaw', 'head', HC + V(0, -.16, .02))
for i in range(3): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', TAIL[i])
FR = [V(.106, .430, .160), V(.130, .260, .125), V(.128, .125, .160), V(.128, .058, .168)]; BK = [V(.096, .405, -.215), V(.130, .245, -.165), V(.128, .122, -.240), V(.128, .058, -.230)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('chest', [0, .460, .150], [.182, .198, .178], .08); b.ell('chest', [0, .560, .110], [.135, .115, .140], .08); b.cap('spine', [0, .455, .08], [0, .420, -.20], .168, .164, .10); b.ell('hips', [0, .410, -.245], [.176, .182, .156], .08)
b.chain(['chest', 'neck', 'neck'], [V(0, .50, .16), NK[0], NK[1], HC + V(0, -.02, -.10)], (.175, .162, .155, .150), .09); b.chain([f'tail{i}' for i in range(3)], TAIL, (.046, .036, .027, .018), .03)
for n, J, r_ in (('f', FR, (.102, .086, .078)), ('b', BK, (.108, .086, .077))):          # short pillars, round soft feet
    b.cap(n + 'aR', J[0], J[1], r_[0], r_[1], .06); b.cap(n + 'bR', J[1], J[2], r_[1] * .96, r_[2], .04); b.cap(n + 'cR', J[2], J[3], r_[2], r_[2] * 1.08, .04); f = V(J[3][0], .042, J[3][2] + .010); b.ell(n + 'cR', f, [r_[2] * 1.26, .046, r_[2] * 1.32], .03)
    for a in (-58, -20, 18, 54): d = V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))); K.ball(f + d * V(r_[2] * 1.19, 0, r_[2] * 1.25) + V(0, -.006, 0), .0255, 'nail', n + 'cR', True, (1.05, 1.0, .55), rot(0, a))
# ================= head: one dome, big eyes, a trunk that is too long
c, e = K._c, K._e; K.nz = .34
e('head', (0, .020, -.020), (.218, .212, .226), .06); e('head', (0, .185, -.040), (.165, .160, .165), .08); e('head', (0, .100, .125), (.138, .110, .090), .06); e('head', (.118, -.095, .090), (.090, .086, .092), .06); e('jaw', (0, -.205, .080), (.080, .060, .100), .05); e('jaw', (0, -.232, .165), (.046, .030, .056), .03)
c('head', (.072, -.105, .165), (.098, -.165, .225), .056, .046, .04)                                                  # sockets of the milk tusks
TRK = [(0, .005, .175), (0, -.125, .275), (0, -.300, .320), (0, -.480, .345), (0, -.630, .400), (0, -.700, .510), (0, -.680, .620), (0, -.590, .670)]; TRR = np.array((.090, .088, .075, .064, .055, .048, .043, .039))
TP = catmull([h(*q) for q in TRK], 43); TRAD = np.interp(np.linspace(0, 1, 43), np.linspace(0, 1, 8), TRR); NT = 7
for i in range(NT): B(f'trunk{i}', 'head' if i == 0 else f'trunk{i-1}', TP[i * 6])
exec(use('for i in range(42)', 'tt_ =')); tt_ = unit(TP[-1] - TP[-3]); fr_ = unit(np.cross(V(1, 0, 0), tt_)); b.ell('trunk6', TP[-1] + tt_ * .020 - fr_ * .015, [.017, .028, .013], .014, align(tt_)); b.ell('trunk6', TP[-1] + tt_ * .016 + fr_ * .018, [.019, .021, .012], .014, align(tt_)); b.cut('trunk6', TP[-1] + tt_ * .028, [.020, .020, .015], .008, align(tt_))
ER = rot(-8, 36, -16); b.slab('head', h(.190, .060, -.040), h(.262, -.070, -.075), .078 * H, .066 * H, ER @ V(0, 0, 1), .22, .028); b.cut('head', h(.240, .000, -.030), V(.048, .070, .020) * H, .010, ER)
AT, LK = (.1520, -.0060, .1560), unit(V(.66, .03, .75)); AT, LK = settle(K, AT, LK, .0760); a_ = np.array(AT)
ball_socket(K, AT, LK, .0760, 3)
EYES['elder'] = [(-1.02, -.22), (-.68, .34), (-.06, .64), (.56, .60), (1.02, .20), (.92, -.28), (.46, -.66), (-.16, -.78), (-.74, -.60)]
K.look('elder', at=AT, look=tuple(LK), size=.0760, top='#ffae3c', low='#fff0b4', tilt=-2, lid=0, slit=.54, tall=.54, iris=(.00, .00, .88), glow=.42)
exec(use('def lid', 'lid((', ('p[:, :1] * 1.03', 'p[:, :1] * 1.02'))); lid((0, 1, 2, 3, 4), .13, .0078, .001, .012)
MO = [h(.050, -.208, .200), h(.085, -.212, .140), h(.110, -.196, .080)]
K.nline = catmull([V(0, .52, .15), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0], V(0, .48, .05), V(0, .42, -.20), TAIL[0]], 60)
K.freeze()
from eyes import alive
exec(use('def eye_paint', '# ================= tools')); exec(use('def add', 'bone_at =')); exec(use('def crystal', 'HULL =')); exec(use('def grow', '# THE SOURCE')); exec(use('def lock', 'for r_')); GA_ = 2.39996
# ================= milk tusks of ice
for sg, L_ in ((1, 1.), (-1, .82)): pts = [h(*(np.array(q) * V(sg, 1, 1))) for q in ((.094, -.158, .215), (.104, -.158 - .040 * L_, .215 + .034 * L_), (.112, -.158 - .066 * L_, .215 + .078 * L_), (.110, -.158 - .066 * L_, .215 + .118 * L_))]; v, f, t = sweep(pts, np.array([.0230, .0225, .0160, .0015]), n=14, seg=12, up=(0, 1, .2)); add(v, f, .30 + .70 * t, np.r_[np.tile(np.arange(12) / 12, 14), 0], 'tusk', 'head')
# ================= THE BOBBLE, and the splinter in it that has begun to glow
TOP, tn = K.hit(h(0, .20, -.045), V(0, 1, 0), .4); BO = TOP + V(0, .032, -.004)
def snowball(c0, R_, bone, m=16, seg=22):
    """Packed snow: a ball that somebody has pressed with warm hands."""
    a, u = np.meshgrid(np.arange(seg) / seg * 6.283, np.linspace(0, np.pi, m)); d = np.stack([np.sin(u) * np.cos(a), np.cos(u), np.sin(u) * np.sin(a)], -1).reshape(-1, 3); w = noise3(d * 2.1 + c0 * 9, 1., 3) - .5; w2 = noise3(d * 6. + c0 * 9, 1., 2) - .5; w3 = np.abs(noise3(d * 9. + c0 * 5, 1., 2) - .5); v = c0 + d * (R_ * (1 + .30 * w + .12 * w2 - .16 * w3))[:, None]; f = np.array([q for i in range(m - 1) for j in range(seg) for q in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])]); g = v[f]; nr = np.cross(g[:, 1] - g[:, 0], g[:, 2] - g[:, 0]); ok = np.linalg.norm(nr, axis=1) > 1e-9; f, nr, g = f[ok], nr[ok], g[ok]; f = f if (nr * (g.mean(1) - c0)).sum() > 0 else f[:, ::-1]; add(v, f, np.zeros(len(v)), np.zeros(len(v)), 'snow', bone)
snowball(BO, .074, 'head'); snowball(BO + V(.046, -.018, .034), .040, 'head', 10, 14); snowball(BO + V(-.050, -.020, .016), .036, 'head', 10, 14); snowball(BO + V(.004, -.022, -.050), .040, 'head', 10, 14)
HT = BO + V(.018, .040, .030); grow(HT, (.38, 1, .30), .098, .0190, 300, 'head', 'heart', 6); grow(HT + V(-.012, .0, .010), (-.55, 1, .50), .048, .0115, 304, 'head', 'heart', 5)
for i, (q, r_) in enumerate((((.10, .075, .050), .0095), ((-.085, .105, .020), .0075), ((.030, .150, -.040), .0060))): B(f'orb{i}', 'head', BO + V(*q)); K.ball(BO + V(*q), r_, 'snow', f'orb{i}', False)          # three flakes that turn round it
# ================= wool: a bell down to the toes
wool_ = wool
def wool(p, d, n, L_, w, bone, *q, **k):
    """No lock may hang in the air or grow out of the cheek below the eye."""
    if field(K.base, V(abs(p[0]), p[1], p[2])[None])[0] > .02 or (bone in ('neck', 'chest') and p[2] > HC[2] + .03) or L_ < .05: print('no wool at', np.round(p, 2), bone); return
    wool_(p, d, n, min(L_, (p[1] - .06) / 1.16), w, bone, *q, **k)
def woolly(o, y, dx, dz, L_, w, bn, i, pal_='fall'):
    p, n = K.hit(V(0, y, o), unit(V(dx, .0, dz)), .5); n = unit(n * V(1, .25, 1)); wool(p, n * .8 + V(0, .10, 0), n, min(L_, p[1] - .075), w, bn, pal_, i, 9, out=.42, mirror=abs(dx) > .06, m=8)
for r_, (y, L_, w, m_) in enumerate(((.340, .26, .0215, 14), (.420, .28, .0220, 14), (.500, .28, .0220, 13), (.570, .26, .0215, 12), (.630, .22, .0200, 10))):
    for i in range(m_): a = lerp(.0 if r_ < 3 else .45, 1.60, (i + .5 * (r_ % 2)) / m_); woolly(.150 - .008 * r_, y + .008 * np.sin(i * 2.1), np.sin(a), np.cos(a), L_ * (.93 + .10 * np.sin(i * 2.7 + r_)), w, 'chest', i + r_)
for r_, (y, L_, w, m_) in enumerate(((.330, .25, .0215, 14), (.410, .27, .0220, 13), (.485, .26, .0215, 12), (.545, .22, .0200, 9), (.585, .16, .0180, 6))):
    for i in range(m_): a = lerp(1.42, np.pi, (i + .5 + .5 * (r_ % 2)) / m_); woolly(-.230, y + .008 * np.sin(i * 1.7), np.sin(a), np.cos(a), L_ * (.93 + .10 * np.sin(i * 2.3 + r_)), w, 'hips', i + r_)
for r_, y in enumerate((.335, .415, .495, .565)):
    for i in range(8): woolly(lerp(.105, -.195, (i + .5 * (r_ % 2)) / 7.5), y, 1., 0., .27 - .02 * r_, .0215, 'spine', i + 2 * r_)
for i in range(9):          # along the back: it falls to both sides
    z = lerp(.10, -.32, i / 8)
    for x_ in (.03, .085): p, n = K.hit(V(x_, .46, z), V(x_ * 3, 1, 0), .4); wool(p, V(.9, .25, -.25), n, .20, .0200, 'chest' if z > .05 else 'spine' if z > -.12 else 'hips', 'fall', i, 0, out=.4, m=8)
for r_, t in enumerate((.10, .40, .70)):
    for i in range(10):
        a = lerp(.6, np.pi, (i + .5 * (r_ % 2)) / 9.5)
        if a <= np.pi: p, T, n = K.aim(K.nline, t, a, .5); wool(p, -T * .4 + V(0, -.6, 0) + n * .5, n, .21 * K.r.uniform(.9, 1.1), .0205, 'neck' if t > .3 else 'chest', 'hair', i, 9, out=.3, mirror=np.sin(a) > .05)
DO = h(0, .150, -.040)
for r_, (el, L_, w, a0, m_) in enumerate(((82, .150, .0165, 4, 11), (58, .175, .0170, 26, 13), (34, .185, .0170, 40, 15), (10, .185, .0165, 62, 13), (-12, .170, .0160, 78, 10))):          # the cap: it runs off the dome on both sides of the face
    for i in range(m_): a = np.radians(lerp(a0, 180, (i + .5 * (r_ % 2)) / (m_ - .5))); e_ = np.radians(el); d = V(np.sin(a) * np.cos(e_), np.sin(e_), np.cos(a) * np.cos(e_)); p, n = K.hit(DO, d, .4); wool(p, V(d[0] * 1.2 + .25, -.25, d[2] * .7), n, L_ * K.r.uniform(.9, 1.1), w, 'head', 'hair', i, 0, out=.36, mirror=np.sin(a) > .05)
for i in range(19): a = np.radians(lerp(-64, 64, i / 18)); p, n = K.hit(h(0, .20, -.02), V(np.sin(a) * .7, (.95, .66)[i % 2], np.cos(a) * .65), .4); wool(p, V(np.sin(a) * .9, .10, .8), n, (.095, .135, .110, .155, .120, .130, .090)[i % 7], .0135, 'head', 'hair', i + 1, 0, out=.25, mirror=False)          # a fringe that he looks out from under
for i in range(17): a = i * 6.283 / 17; d = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(TOP - V(0, .06, 0) + d * (.046 + .012 * (i % 2)), V(0, 1, 0), .3); wool(p, d * .9 + V(0, .75, 0), V(0, 1, 0) * .4 + d, (.105, .085, .120)[i % 3], .0125, 'head', 'hair', i, 0, out=.55, mirror=False, m=7)          # a nest of wool: the bobble sits IN his hair, it does not lie on a bald head
for i, t in enumerate((.35, .62, .90)):
    o = catmull(TAIL, 40)[int(t * 39)]
    for a in np.linspace(0, np.pi, 4): d = V(np.sin(a), 0, -np.cos(a)); wool(o + d * .020, V(0, -1, 0) + d * .5, d, .13, .0145, f'tail{min(2, int(t * 3))}', 'fall', i, 0, mirror=np.sin(a) > .05)
# ================= paint
TT = cKDTree(TP); exec(use('def along', 'def crack_line'))
def paint(s, P, N):
    n = len(P); q = s.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; hm, em, ro = np.zeros(n), np.zeros((n, 3)), np.full(n, .78); big = noise3(P, 6., 3); c = mix(INK * np.ones((n, 3)), PETROL, smooth(-.4, .7, N[:, 1] + (big - .5)))
    D, J = TT.query(P, workers=-1); TG = unit3(np.gradient(TP, axis=0)); sl_ = np.linalg.norm(np.diff(TP, axis=0), axis=1).mean(); tr = np.clip(along(TT, np.arange(43.), TP, TG / sl_, P, 10, .030)[0], 0, 42) / 42.; hd = np.linalg.norm(P - HC, axis=1) < .34; tm = smooth(.080, .025, D - TRAD[J]) * smooth(.02, .12, tr); face = np.maximum(hd * smooth(.0, .10, z) * smooth(.30, .16, y), tm)
    sk = ramp(['#2b43a8', '#3357bc', '#4a80d4', '#79bfe6', '#bff0e6'], np.clip(tr * tm, 0, 1)); sk = sk * (1 + .24 * (noise3(P, 16., 3) - .5) + .22 * N[:, 1])[:, None]; c = mix(c, sk, face); wr = (.5 + .5 * np.cos(tr * 6.283 * 21 + 2.2 * noise3(P, 9., 2))) ** 4 * smooth(.25, .65, noise3(P, 14., 2)); wm = wr * tm * smooth(.05, .2, tr); c = c * (1 - .30 * wm)[:, None]; hm -= .0028 * wm; hm += .0010 * face * (noise3(P * V(1, .35, 1), 150., 2) - .5)
    fz = noise3(P * V(1, .45, 1), 60., 2); c = mix(c, X_('#8fb0ee'), face * smooth(.50, .80, fz) * .16 * (1 - .7 * tm))          # peach down on the skin
    ear = hd * smooth(.205, .225, x) * smooth(.03, -.02, z) * (y < .10) * (y > -.16) * (z > -.20); c = mix(c, mix(X_('#1d2c86'), X_('#5478d4'), smooth(.205, .27, x)), ear)
    e_ = s.dec[0]; A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = A - e_['o']; u, v = d @ e_['u'] / e_['z'], d @ e_['v'] / e_['z']; r = np.hypot(u * .92, v); near = (np.linalg.norm(d, axis=1) < e_['z'] * 3) * 1.; c = mix(c, X_('#8db4f6'), smooth(2.1, 1.1, r) * near * .10); c = mix(c, X_('#141a56'), smooth(1.14, 1.00, r) * near * .55)
    dm = np.min([np.linalg.norm(A - q, axis=1) for q in catmull(MO, 30)], 0); ml = smooth(.0060, .0018, dm); c = mix(c, X_('#141a56'), ml * .75); hm -= .004 * ml
    un_ = (1 - face) * smooth(.10, .20, P[:, 1]) * (1 - ear) * (1 - hd * smooth(.0, .06, z)); hs = noise3(np.c_[P[:, 0] * 90, P[:, 1] * 8, P[:, 2] * 90], 1., 3); c = mix(c, ramp(['#0f0a30', '#2a1a70', '#4c36a4'], np.clip(.15 + 1.1 * (hs - .25), 0, 1)), un_ * .92); hm += .003 * un_ * hs
    low = smooth(.20, .03, P[:, 1]) * (1 - face); c = mix(c, ramp(['#1b2a78', '#2f55b0', '#5fa4d8'], low), low * .85); g = np.exp(-(np.linalg.norm(P - HT, axis=1) / .09) ** 2) * hd; c = mix(c, X_('#8ffbe2'), g * .16); em += LAMP * (.12 * g)[:, None]; return c, hm, ro, em
K.coat('#152063', '#152063', '#2a48a8')
# ================= pose: one step too far
K.pose = dict(chest=[.03, .03, 0], neck=[.08, .06, .02], head=[.06, .18, .14], tail0=[-.5, 0, 0], tail1=[-.3, 0, .1]); up_ = ('chest',)
stand(K, 'fR', (.128, FR[2][1] + .062, .400), up_, (.05, 0, 0)); stand(K, 'fL', (-.128, FR[2][1], .120), up_); stand(K, 'bR', (.128, BK[2][1], -.295)); stand(K, 'bL', (-.128, BK[2][1], -.170))
s0, _ = turned(K, TP[0], ('chest', 'neck', 'head')); lay(K, [f'trunk{i}' for i in range(NT)], [TP[i * 6] for i in range(NT)] + [TP[42]], catmull([s0, s0 + V(.02, -.10, .105), V(.030, .330, .700), V(.055, .150, .715), V(.095, .060, .640), V(.125, .040, .520), V(.130, .036, .400), V(.130, .036, .300)], 80), ('chest', 'neck', 'head'))
dense_unwrap([(1.9, lambda c: (c[:, 2] > HC[2] - .06) & (np.linalg.norm(c - HC, axis=1) < .36)), (1.6, lambda c: TT.query(c)[0] < .13)])
from wonder import wonder
wonder(K, trace='frost', power=tuple(HT), reach=.18)
K.save(tris=20000, head_tex=1.)
