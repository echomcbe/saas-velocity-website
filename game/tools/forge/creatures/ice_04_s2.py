"""ICE 4, STAGE 2. ARKTUK, the half-grown one. Ice, fur colours, eyes and head come from ice_04.py, the wool from Arkub.
Power: his coat has begun to break. The first plates sit on his shoulders, and where they do not meet, down the middle of his breast, the sea shines out.
ONE IDEA: he stands up on two feet so that everybody thinks he is grown, and just because of that everybody sees that his coat does not close.
THE MARK that goes through all three stages: broken ice with the light of the sea in the crack. One hair crack in Arkub's slipper; here a gap from the throat to the belly; in Arkaurora's side the open lead.
WHAT IS HALF GROWN: arms too long, hips too narrow, paws two sizes ahead of him; plates that sit askew, one has slipped down to his elbow, one hangs from his hip; still wool where there is no ice.
SHAPE MOTIF: the slab that does not fit. OUTLINE: a tall narrow pear with one paw in the air and splinters round it."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from family import reader, stand, turned, ball_socket
use, cat, kid = reader('ice_04'), reader('ice_01'), reader('ice_04_s1')
exec(use('import sys', 'def soft_normals'))
FURV = []; exec(cat('def soft_normals', 'class Snow')); exec(use('CREAM, WARM', 'K = Floe('))
CR, CR2, BLUE = X_('#fdf5e6'), X_('#e6d8c6'), X_('#93b2d2')
def low_(z): return float(min(.700 - .225 * np.sqrt(max(0, 1 - ((z - .200) / .232) ** 2)), .450 - .24 * max(0., .10 - z) + 9. * max(0., z - .10)))          # the line of breast and belly
GZ = np.linspace(.395, -.150, 60); GC = np.array([V(0, low_(z), z) for z in GZ]); GW = .058 * np.sin(np.pi * np.linspace(.03, .97, 60)) ** .75 * (.62 + .38 * np.abs(((np.linspace(0, 1, 60) * 4.6 + .2) % 1) * 2 - 1)); GT = cKDTree(GC)          # the gap: middle line and half width, with corners like a torn seam
def gap(P):
    """Over zero: inside the gap. In metres from its edge."""
    d, j = GT.query(P); return GW[j] - np.linalg.norm((P - GC[j]) * V(1, .35, .6), axis=1) + .016 * (noise3(P, 17., 3) - .5)
near_lead = lambda P: np.exp(-(np.clip(GT.query(P)[0] - .03, 0, 9) / .085) ** 2)
def furcol(P, N):
    b = noise3(P, 4.6, 3); c = mix(CR * np.ones((len(P), 3)), CR2, smooth(.42, .72, b) * .45); c = mix(c, BLUE, smooth(.20, -.80, N[:, 1] + .4 * (b - .5)) * .62); c = mix(c, BLUE, smooth(.30, .06, P[:, 1]) * .30); return mix(c, X_('#8ff2e6'), near_lead(P) * .50)
class Youth(Floe):
    def _pal(s, p, t, x, P, N, wob=0.):
        k = p.get('kind')
        if k == 'lock': c = furcol(P, grads(K.base, P)); st_ = .5 + .5 * np.sin(x * 10 + noise3(P, 26., 2) * 5); c = mix(c * X_('#b9c0d6'), c, smooth(-.05, .5, t)) * (1.0 + .10 * smooth(.4, 1., t) - .07 * st_)[:, None]; return c, -.0005 * st_, np.full(len(t), .84), X_(GLOW) * (.16 * near_lead(P))[:, None]
        c, h_, r_, e = super()._pal(p, t, x, P, N, wob)
        if k == 'wall': li = near_lead(P); c = mix(c, X_('#8ffbec'), li * .45); e = e + X_(GLOW) * (.50 * li * smooth(1., .1, t))[:, None]
        return c, h_, r_, e
    def _skin(s, P, N): return paint(s, P, N)
K = Youth('ice_04_s2'); b = K.b; B = b.bone; K.alive = .60; K.shade = (.56, .62, .80); r = K.r
exec(use('def pal(', '# ================= body')); pal('coat', 'lock'); pal('white', 'lock')
# ================= body: shoulders of a big one on the hips of a small one
H = K.H = 1.0; K.S, K.L, K.G, K.leg = .78, .40, .2, .70; HC = K.hc = V(0, .815, .770); NK = [V(0, .755, .430), V(0, .790, .585)]; K.nk = NK; K.nb = NK[0]
TAIL = [V(0, .590, -.505), V(0, .560, -.575), V(0, .510, -.615)]; K.tail = TAIL
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .530, -.340]); B('spine', 'hips', [0, .610, -.090]); B('chest', 'spine', [0, .690, .170]); B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, .01, -.14)); B('jaw', 'head', HC + V(0, -.09, .02) * H); B('tail0', 'hips', TAIL[0])
FR = [V(.200, .690, .235), V(.258, .440, .150), V(.238, .185, .260), V(.234, .080, .280)]; BK = [V(.152, .500, -.340), V(.218, .315, -.225), V(.204, .150, -.400), V(.206, .070, -.330)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('chest', [0, .700, .200], [.212, .225, .232], .09); b.ell('chest', [0, .830, .110], [.170, .130, .200], .11); b.ell('chest', [.148, .780, .190], [.112, .175, .165], .08, rot(-12, 0, 16)); b.cap('spine', [0, .660, .10], [0, .570, -.30], .198, .204, .12); b.ell('hips', [0, .545, -.350], [.212, .205, .200], .09)
b.chain(['chest', 'neck', 'neck'], [V(0, .735, .27), NK[0], NK[1], HC + V(0, .005, -.09)], (.215, .180, .152, .138), .10); b.cap('tail0', TAIL[0], TAIL[2], .060, .036, .05)
b.cap('faR', FR[0], FR[1], .128, .100, .06); b.cap('fbR', FR[1], FR[2], .098, .082, .04); b.ell('fbR', lerp(FR[1], FR[2], .30) + V(.008, 0, .010), [.098, .130, .104], .04, align(FR[2] - FR[1])); b.cap('fcR', FR[2], FR[3], .082, .090, .04)
b.ell('baR', lerp(BK[0], BK[1], .42) + V(.008, 0, -.030), [.132, .180, .168], .07, align(BK[1] - BK[0])); b.cap('baR', BK[0], BK[1], .138, .106, .06); b.cap('bbR', BK[1], BK[2], .100, .078, .04); b.cap('bcR', BK[2], BK[3], .072, .080, .04)
exec(use('def bearpaw', 'bearpaw(')); bearpaw('fcR', FR[3], 1.06, -10, 1.); bearpaw('bcR', BK[3], .92, -6, 1.16)
for i in range(3, 57, 4): b.cut('chest' if GZ[i] > .04 else 'spine', GC[i] - V(0, .012, 0), V(GW[i] + .012, .040, .034), .022)          # the gap is a real furrow
# ================= head: his father's wedge, but with a round forehead and bigger eyes
exec(use('c, e = K._c', 'EYES[', ("AT, LK = (.0900, .0400, .1120)", "e('head', (0, .052, -.010), (.140, .122, .140), .06); e('head', (.090, -.040, .010), (.078, .088, .104), .05); AT, LK = (.0920, .0380, .1220)"), ("V(.082, .064, .036) * H", "V(.092, .078, .036) * H"), ("V(.068, .064, .058) * H", "V(.076, .074, .058) * H")))
EYES['nanuq'] = [(-1.04, -.32), (-.66, .20), (-.05, .50), (.56, .56), (1.04, .32), (.90, -.26), (.34, -.62), (-.24, -.70), (-.72, -.60)]
ball_socket(K, AT, LK, .0740, 4)
K.look('nanuq', at=AT, look=tuple(LK), size=.0740, top='#0e6f86', low='#aefcf2', tilt=6, lid=0, slit=.46, tall=.46, iris=(.01, -.05, .74), glow=.50)
exec(use('def lid', 'lid((', ('* 1.08', '* 1.0'), ('1 - .40 * abs(i - 4) / 4), r * (1 - .40 * abs(i - 3) / 4)', '1 - .85 * abs(i - 4) / 4), r * (1 - .85 * abs(i - 3) / 4)'))); lid((0, 1, 2, 3, 4), .17, .0092, .001, .014)
exec(use('MX, MY', 'K.nline', ('V(.0066, .0032, .140) * H, .006 * H', 'V(.0002, .0002, .0002) * H, .0001 * H')))
K.nline = catmull([V(0, .74, .24), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0], V(0, .72, .20), V(0, .67, -.05), V(0, .56, -.32), TAIL[0]], 60)
K.freeze()
from eyes import alive
exec(use('def eye_paint', '# ================= tools', ('edge=.13', 'edge=.09'))); exec(use('rj = lambda', '# ================= body')); exec(use('def add', 'def hank')); exec(use('def facet', 'bone_at =')); exec(use('SHAPES =', 'AX = lambda')); exec(use('def plate', 'for i in range(18)')); exec(cat('def fuzz', 'for bone, c_, k_')); exec(kid('def woolen', 'hq =')); GA_ = 2.39996; EY = K.dec[0]; MI = V(-1, 1, 1)
# ================= THE COAT THAT DOES NOT CLOSE: the first plates, each one a little wrong
def on(x_, y_, z_, side=1):
    """A place on the skin above, seen from the middle of the body, and its direction. side -1: the other shoulder."""
    o = V(0, .69, z_); p, n = K.hit(o, unit(V(x_, y_, 0)), .5); return (p, n) if side > 0 else (p * MI, n * MI)
for k, (x_, y_, z_, sd, w, l_, th, lift, roll, turn, bn) in enumerate((
    (.85, .75, .330, 1, .230, .250, .052, 26, -10, 14, 'faR'), (.95, .60, .300, -1, .250, .230, .054, 40, 16, -30, 'faL'), (.45, 1., .200, 1, .240, .250, .056, 34, 6, -8, 'chest'), (.60, 1., .170, -1, .270, .280, .060, 30, -12, 16, 'chest'), (1., .25, .110, 1, .190, .210, .042, 14, 12, 26, 'chest'), (1., .10, .080, -1, .170, .190, .042, 20, -16, -22, 'chest'),
    (.10, 1., .020, 1, .230, .230, .050, 24, -8, 12, 'spine'), (.70, .90, -.100, -1, .180, .200, .042, 18, 10, -20, 'spine'), (.75, .80, -.150, 1, .170, .190, .040, 22, -14, 18, 'spine'), (.15, 1., -.240, -1, .180, .190, .040, 20, 8, 10, 'hips'), (.95, .55, -.350, 1, .160, .200, .040, 48, 14, 40, 'hips'))):
    p, n = on(x_, y_, z_, sd); floe(p - n * .004, n, w, l_, th, lift, roll, bn, k, turn)
p, n = K.hit(lerp(FR[1], FR[2], .10), unit(V(1, .1, -.1)), .3); floe(p * MI, n * MI, .160, .200, .038, 30, 18, 'fbL', 2, 60)          # one has slipped down to the elbow
for i, (a, L_) in enumerate(((22, .150), (56, .175), (92, .140), (-28, .165), (-66, .185), (-100, .130))): a = np.radians(a); p, T, n = K.aim(K.nline, .34, abs(a)); s_ = V(np.sign(a), 1, 1); p, T, n = p * s_, T * s_, n * s_; plate(p + n * .030 - T * .02, unit(n + T * .9), unit(n * .9 - T * .35), L_, L_ * .85, .030, 'neck', i % 2 == 0)          # the collar, turned up
for i in range(3, 57, 3):          # both edges of the gap: small broken teeth of ice, all of them lit from behind
    for sd in (1, -1):
        if r.uniform() < .22: continue
        o = GC[i] + V(sd * (GW[i] + .006), .05, 0); p, n = K.hit(V(0, .68, GZ[i]), unit(o * V(1, 1, 0) + V(0, -.74, 0) + V(0, 0, 0)), .5); plate(p + n * .004, unit(n + V(sd * .5, 0, rj(.3))), unit(V(-sd * .9, 0, rj(.8))), r.uniform(.045, .085), r.uniform(.035, .060), .016, 'chest' if GZ[i] > .04 else 'spine', False)
for i, (dx, dy, dz, L_) in enumerate(((.10, .30, .12, .115), (.24, .14, .16, .080), (.02, .42, .02, .070), (.30, .34, .00, .055), (.18, .02, .26, .045), (-.08, .30, .20, .040))): B(f'orb{i}', 'fcR', FR[2] + V(dx, -dy, dz)); plate(FR[2] + V(dx, -dy, dz), unit(V(rj(.8), 1, rj(.8))), unit(r.normal(size=3)), L_, L_ * .75, L_ * .18, f'orb{i}', i < 2)          # the first splinters that come when he lifts his paw
# ================= wool, where there is no ice yet
no = lambda p: gap(p[None])[0] < -.012; body = lambda p: (p[1] > (.44 if p[2] > -.15 else .36) or abs(p[0]) < .11) and np.linalg.norm(p - HC) > .25 and gap(p[None])[0] < -.030 and gap((p + V(0, -.035, -.055))[None])[0] < -.012; bn_ = lambda p: 'chest' if p[2] > .06 else 'spine' if p[2] > -.22 else 'hips'
for o, n_, lo_, hi_ in ((V(0, .700, .210), 760, .09, .60), (V(0, .660, -.02), 720, -.14, .13), (V(0, .545, -.330), 900, -.70, -.10)): woolen(o, n_, .082, .0128, bn_, lambda p, n: V(0, -.45, -.80) + n * .40, lambda p, lo_=lo_, hi_=hi_: body(p) and lo_ < p[2] < hi_, sag=.12)
woolen(TAIL[1], 120, .066, .011, 'tail0', lambda p, n: V(0, -.1, -.6) + n * .6, lambda p: np.linalg.norm(p - TAIL[1]) < .12)
for r_, (z, L_, w, m_, a0, a1) in enumerate(((-.110, .120, .0140, 20, 60, 178), (-.066, .105, .0130, 20, 64, 178), (-.022, .085, .0118, 18, 74, 176), (.020, .062, .0104, 14, 88, 168))):          # cheeks
    for i in range(m_): a = np.radians(lerp(a0, a1, (i + .5 * (r_ % 2)) / m_)); p, n = K.hit(h(0, -.02, z), V(np.sin(a), np.cos(a), .0)); fuzz(p, V(np.sin(a) * .60, np.cos(a) * .50 - .30, -.75), n, L_, w, 'head', 'white', .16, .14, rj(.8))
for r_, t in enumerate(np.linspace(.06, .82, 9)):          # neck and throat
    for i in range(17):
        a = lerp(.02, np.pi, (i + .5 * (r_ % 2)) / 16.5); p, T, n = K.aim(K.nline, t, a)
        if no(p): fuzz(p, -T * .75 + V(0, -.35, 0) + n * .28, n, .095, .0130, 'chest' if t < .3 else 'neck', 'white', .16, .12, rj(.8))
for J, J2, bn, ts, L_ in ((FR[0], FR[1], 'faR', (.35, .60, .85), .085), (FR[1], FR[2], 'fbR', (.05, .28, .51, .74, .97), .080), (BK[0], BK[1], 'baR', (.45, .70, .95), .080), (BK[1], BK[2], 'bbR', (.22, .48, .74), .070), (BK[2], BK[3], 'bcR', (.0, .5), .056)):          # long hair on the arms, trousers behind
    for r_, t in enumerate(ts):
        for i in range(20): a = (i + .5 * (r_ % 2)) / 20 * 6.283; q = V(np.sin(a), 0, np.cos(a)); o = lerp(J, J2, t); p, n = K.hit(o, q, .3); (np.linalg.norm(p - o) < .175 and p[0] > .02) and fuzz(p, q * .24 + V(0, -1, -.12), n, L_, .0118, bn, 'white', .14, .10, rj(.8), mirror=True)
for i, (x_, z_) in enumerate(((0, .06), (.024, .040), (.0, .020), (.030, .075), (.012, .000))): p, n = K.hit(h(x_, .10, z_), V(0, 1, 0), .5); fuzz(p, V(x_ * 9, .75, -.65), n, .080, .0105, 'head', 'coat', .22, .10, rj(.9))
# ================= the light behind the gap
for i, (z, dy, rr_) in enumerate(((.250, .030, .013), (.120, .034, .017), (.000, .030, .011))): K.ball(V(0, low_(z) + dy, z), rr_, 'lamp', 'chest' if z > .04 else 'spine', False, V(1.1, 1, 1.8), np.eye(3))
# ================= paint
def paint(s, P, N):
    n = len(P); q = s.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; Q = np.c_[x, y, z]; hd = np.linalg.norm(P - HC, axis=1) < .43; A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; c = furcol(P, N); fl = lambda p, n_: unit3(np.where((p[:, 2] > .72)[:, None], np.c_[p[:, 0] * .8, np.full(len(p), .20), np.full(len(p), -1.)], np.c_[0 * p[:, 0], np.full(len(p), -.7), np.full(len(p), -.7)])); hh, rr, sh = fur(s, P, N, lambda p: np.where(p[:, 2] > .56, .015, .028), fl, None, .050, 5, 3.6); c = c * (1 + .12 * (rr - .5))[:, None]; c = mix(c, c * X_('#a7b3cf'), sh * .5); ro, hm, em = np.full(n, .82), hh * 1., np.zeros((n, 3))
    g = gap(P) * 1. ; g = np.where(P[:, 1] < .62, g, -1.); i_ = smooth(-.003, .004, g); sw = noise3(P * V(1, 1.6, 1), 13., 3); sea = ramp(['#8ffbec', '#22a5a8', '#0a5568', '#05303f'], np.clip(g / .055 + .25 * (sw - .5), 0, 1)); ca = np.clip(1 - np.abs(noise3(P, 24., 2) - .5) * 9, 0, 1); sea = mix(sea, X_('#6ff5e2'), ca * .45); c = mix(c, sea, i_); hm = hm * (1 - i_); ro = lerp(ro, .22, i_); em += X_(GLOW) * (i_ * (.16 + .55 * smooth(.030, .0, g) + .35 * ca))[:, None]; ou = smooth(-.050, -.002, g) * (1 - i_); c = mix(c, X_('#a9f7ea'), ou * .55); em += X_(GLOW) * (.10 * ou)[:, None]
    d = A - EY['o']; u, w = d @ EY['u'] / EY['z'], d @ EY['v'] / EY['z']; rr_ = np.hypot(u / 1.05, w + .03); near = (np.linalg.norm(d, axis=1) < EY['z'] * 2.2) & hd; c = mix(c, X_('#3d5a70'), smooth(1.16, 1.00, rr_) * near * .42)
    nz_ = smooth(1.10, 1.0, np.linalg.norm((Q - V(0, .000, .356)) / V(.0530, .0375, .0360), axis=1)) * hd; c = mix(c, X_('#0b1a26'), nz_); c = mix(c, X_('#5f9ab0'), nz_ * smooth(.45, .95, N[:, 1]) * .45); hm = hm * (1 - nz_) + nz_ * .0012 * noise3(P, 160., 2); ro = lerp(ro, .40, nz_)
    li = np.maximum(smooth(.0044, .0014, np.abs(y - lipy(x))) * smooth(.082, .045, x) * smooth(.110, .160, z), smooth(.0050, .0020, x) * smooth(-.072, -.066, y) * smooth(-.028, -.034, y) * smooth(.26, .29, z)) * hd; c = mix(c, X_('#40566c'), li * .75)
    ins = hd * smooth(1.05, .75, np.linalg.norm((Q - V(.158, .206, -.060)) / V(.044, .060, .032), axis=1)) * smooth(-.2, .2, N[:, 2]); c = mix(c, mix(X_('#5f86a0'), X_('#b4cad8'), smooth(.165, .250, y)), ins * .8)
    for J, k_, L_, tw in ((FR[3], 1.06, 1., -10), (BK[3], .92, 1.16, -6)):          # the pads under his paws; he shows us one of them
        R = rot(0, tw); o = (A - V(J[0], 0, J[2] + .045 * L_)) @ R / k_; so = smooth(.055, .030, P[:, 1]) * smooth(-.35, -.70, N[:, 1]); m_ = np.hypot(o[:, 0] / .080, (o[:, 2] + .010) / (.056 * L_)); v_ = m_
        for i in range(5): a = (i - 2) / 2; v_ = np.minimum(v_, np.hypot(o[:, 0] - a * .112, o[:, 2] - (.142 - .036 * a * a) * L_) / .024)
        pd = smooth(1.12, .92, v_) * so; c = mix(c, X_('#22384a'), pd); c = mix(c, X_('#4d7288'), pd * .35 * noise3(P, 90., 2)); hm = hm * (1 - pd) + .003 * pd; ro = lerp(ro, .55, pd)
    return c, hm, ro, em
K.coat('#fdf5e6', '#e6d8c6', '#ffffff')
# ================= pose: up on two feet, as tall as he can, one paw as high as it goes
K.pose = dict(hips=[-1.00, 0, 0], spine=[-.12, 0, .04], chest=[-.04, .10, .04], neck=[.50, .10, 0], head=[.62, .14, .08], tail0=[.4, 0, 0]); up_ = ('hips', 'spine', 'chest')
stand(K, 'bR', (.200, BK[2][1], -.215), ('hips',), (0, .22, 0)); stand(K, 'bL', (-.205, BK[2][1], -.330), ('hips',), (0, -.26, 0))
SR_, SL_ = turned(K, FR[0], up_)[0], turned(K, FR[0] * MI, up_)[0]; stand(K, 'fR', SR_ + V(.330, .120, .200), up_, (-1.25, .30, -.35)); stand(K, 'fL', SL_ + V(-.090, -.330, .230), up_, (.55, .25, .10))
dense_unwrap([(1.9, lambda c: (c[:, 2] > HC[2] - .10) & (np.linalg.norm(c - HC, axis=1) < .42) & (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .004)), (1.3, lambda c: (np.abs(c[:, 0]) < .12) & (c[:, 1] < .60) & (c[:, 2] > -.20) & (c[:, 2] < .46))])
def sea_(A, N, q, P): return (smooth(.004, .016, gap(P)) * (P[:, 1] < .62),)
from wonder import wonder
wonder(K, sky='sea', window=[sea_], colors=['#02141e', '#0b5566', '#6ff0e4'], trace='ripples', power=tuple(GC[24]), reach=.40)
K.save(tris=24000, head_tex=1.)
