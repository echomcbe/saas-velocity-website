"""ICE 2, STAGE 2. MORAINEL, the half-grown one. Wool, ice, eyes and the crack of light come from ice_02.py, snow and skin from Morrin.
Power: the snow on his shoulders has packed itself into ice, and the ice is pushing out; at the top it has split, and the light stands in the split.
ONE IDEA: he tinkles. Icicles hang from the hem of his wool, and he lifts one foot and holds still to hear it.
THE MARK that goes through all three stages: ice that grows out of him with a light at its root. One splinter in Morrin's snowball; here a hump that breaks open; Morainoth carries the whole glacier.
WHAT IS HALF GROWN: long thin legs under too much shoulder, one tusk already round, the other one still a tooth, the crack of light only halfway down the trunk.
SHAPE MOTIF: the snowdrift with a broken top. OUTLINE: a hill that is still going up, on four stilts."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from family import reader, stand, turned, lay
use, kid = reader('ice_02'), reader('ice_02_s1')
exec(use('import sys', 'K = Glacier(', ("['#22125a', '#4a2ab0', '#7a56e0', '#b49cff']", "['#1c1150', '#40279c', '#6d4ed6', '#aa95f6']")))
HT = V(.02, 1.225, .130)          # the split at the top of the hump
class Half(Glacier):
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h_, r_, e = super()._pal(p, t, x, P, N, wob)
        if p.get('kind') == 'snow': g = np.exp(-(np.linalg.norm(P - HT, axis=1) / .115) ** 2); c = mix(c, X_('#8ffbe2'), g * .75); e = e + LAMP * (.42 * g)[:, None]
        return c, h_, r_, e
K = Half('ice_02_s2'); b = K.b; B = b.bone; K.alive = .70; K.shade = (.40, .42, .78)
exec(use('def pal(', '# ================= body')); K.pals['fall']['a'] = 1.02; K.pals['fall2']['a'] = .88; K.pals['hair']['a'] = 1.10
# ================= body: the shoulders have run ahead of the rest
H = K.H = .92; K.S, K.L, K.G, K.leg = 1., .36, .2, .70; HC = K.hc = V(0, .960, .660); NK = [V(0, .850, .350), V(0, .905, .510)]; K.nk = NK; K.nb = NK[0]; h = K.h
TAIL = [V(*q) for q in ((0, .720, -.600), (0, .655, -.680), (0, .540, -.720), (0, .410, -.720))]; K.tail = TAIL
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .650, -.360]); B('spine', 'hips', [0, .710, -.060]); B('chest', 'spine', [0, .760, .200]); B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, -.08, -.15)); B('jaw', 'head', HC + V(0, -.19, .02))
for i in range(3): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', TAIL[i])
FR = [V(.152, .710, .250), V(.186, .430, .205), V(.182, .210, .250), V(.182, .068, .262)]; BK = [V(.132, .630, -.365), V(.182, .395, -.290), V(.178, .195, -.395), V(.178, .068, -.375)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('chest', [0, .745, .235], [.225, .270, .215], .09); b.ell('chest', [0, .930, .140], [.178, .190, .195], .10); b.cap('spine', [0, .765, .12], [0, .675, -.34], .165, .158, .12); b.ell('spine', [0, .620, -.05], [.165, .155, .320], .09); b.ell('hips', [0, .640, -.410], [.212, .232, .196], .10)
b.chain(['chest', 'neck', 'neck'], [V(0, .81, .24), NK[0], NK[1], HC + V(0, -.02, -.11)], (.235, .205, .185, .172), .10); b.chain([f'tail{i}' for i in range(3)], TAIL, (.056, .042, .031, .020), .035)
for n, J, r_ in (('f', FR, (.126, .098, .082)), ('b', BK, (.134, .098, .081))):
    b.cap(n + 'aR', J[0], J[1], r_[0], r_[1], .07); b.ell(n + 'bR', J[1] + V(0, 0, .014), [r_[1] * 1.03, .068, r_[1] * 1.06], .035); b.cap(n + 'bR', J[1], J[2], r_[1] * .95, r_[2], .045); b.cap(n + 'cR', J[2], J[3], r_[2], r_[2] * 1.10, .045); f = V(J[3][0], .048, J[3][2] + .012); b.ell(n + 'cR', f, [r_[2] * 1.32, .052, r_[2] * 1.40], .033)
    for a in (-60, -21, 18, 55): d = V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))); K.ball(f + d * V(r_[2] * 1.26, 0, r_[2] * 1.33) + V(0, -.007, 0), .0285, 'nail', n + 'cR', True, (1.05, 1.0, .55), rot(0, a))
# ================= head
c, e = K._c, K._e; K.nz = .37
e('head', (0, .015, -.025), (.215, .220, .232), .06); e('head', (0, .215, -.055), (.154, .185, .164), .09); e('head', (0, .100, .138), (.136, .105, .089), .06); e('head', (.134, -.100, .078), (.092, .128, .116), .06)
c('head', (.080, -.090, .170), (.122, -.218, .245), .076, .062, .05); e('jaw', (0, -.250, .075), (.088, .076, .110), .05); e('jaw', (0, -.290, .168), (.052, .034, .070), .033)
TRK = [(0, .008, .190), (0, -.140, .300), (0, -.335, .360), (0, -.545, .385), (0, -.735, .430), (0, -.855, .540), (0, -.855, .690), (0, -.755, .775)]; TRR = np.array((.095, .100, .088, .076, .066, .057, .049, .043))
TP = catmull([h(*q) for q in TRK], 43); TRAD = np.interp(np.linspace(0, 1, 43), np.linspace(0, 1, 8), TRR); NT = 7
for i in range(NT): B(f'trunk{i}', 'head' if i == 0 else f'trunk{i-1}', TP[i * 6])
exec(use('for i in range(42)', 'tt_ =')); tt_ = unit(TP[-1] - TP[-3]); fr_ = unit(np.cross(V(1, 0, 0), tt_)); b.ell('trunk6', TP[-1] + tt_ * .025 - fr_ * .018, [.019, .032, .014], .016, align(tt_)); b.ell('trunk6', TP[-1] + tt_ * .019 + fr_ * .021, [.022, .024, .013], .016, align(tt_)); b.cut('trunk6', TP[-1] + tt_ * .032, [.022, .022, .017], .009, align(tt_))
ER = rot(-8, 37, -15); b.slab('head', h(.196, .070, -.046), h(.278, -.085, -.092), .080, .070, ER @ V(0, 0, 1), .21, .028); b.cut('head', h(.252, -.008, -.042), [.052, .078, .019], .011, ER)
AT, LK = (.1500, .0020, .1760), unit(V(.58, .0, .82)); a_ = np.array(AT); yw = 35
b.cut('head', h(*(a_ + LK * .028)), V(.076, .062, .036) * H, .030 * H, rot(0, yw, 4)); b.ell('head', h(*(a_ - LK * .043)), V(.063, .061, .050) * H, .011 * H, rot(0, yw, 0))
EYES['elder'] = [(-1.06, -.26), (-.68, .24), (-.05, .46), (.58, .38), (1.06, -.02), (.86, -.40), (.34, -.68), (-.26, -.74), (-.74, -.56)]
K.look('elder', at=AT, look=tuple(LK), size=.0650, top='#ffae3c', low='#fff0b4', tilt=-2, lid=0, slit=.47, tall=.47, iris=(-.03, -.07, .76), glow=.50)
exec(use('def lid', 'lid((', ('p[:, :1] * 1.10', 'p[:, :1] * 1.04'), ('r * (1 - .45 * abs(i - 4) / 4), r * (1 - .45 * abs(i - 3) / 4)', 'r * (1 - .80 * abs(i - 4) / 4), r * (1 - .80 * abs(i - 3) / 4)'))); lid((0, 1, 2, 3, 4), .18, .0100, .004, .012); lid((0, 8, 7, 6, 5, 4), -.15, .0056, -.003, .010)
MO = [h(.058, -.270, .220), h(.105, -.274, .155), h(.138, -.254, .085)]
K.nline = catmull([V(0, .83, .25), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0], V(0, .78, .06), V(0, .68, -.34), TAIL[0]], 60)
K.freeze()
from eyes import alive
exec(use('def eye_paint', '# ================= tools')); exec(use('def add', 'bone_at =')); exec(use('def tube', '# ================= HIS RING')); exec(use('def crystal', 'HULL =')); exec(use('def grow', '# THE SOURCE')); exec(use('def spike', 'def fir')); exec(kid('def snowball', 'snowball(BO'))
# ================= one tusk is ahead of the other
for pts, rr in (([(.112, -.205, .225), (.185, -.302, .305), (.292, -.398, .420), (.356, -.470, .585), (.322, -.492, .755), (.222, -.440, .885)], (.051, .053, .047, .037, .023, .002)), ([(-.112, -.205, .225), (-.170, -.284, .292), (-.226, -.336, .368), (-.258, -.346, .440)], (.049, .048, .032, .002))): qs = [h(*q) for q in pts]; v, f, t = sweep([qs[0] - (qs[1] - qs[0]) * .6] + qs, np.array((rr[0] * .75,) + rr), n=36, seg=14, up=(0, 1, .2)); add(v, f, t, np.r_[np.tile(np.arange(14) / 14, 36), 0], 'tusk', 'head')
for i in range(12): t = lerp(.22, .80, i / 11); C = catmull([h(*q) for q in ((.112, -.205, .225), (.185, -.302, .305), (.292, -.398, .420), (.356, -.470, .585), (.322, -.492, .755), (.222, -.440, .885))], 100); j = int(t * 99); spike(C[j] - V(0, np.interp(t, np.linspace(0, 1, 6), (.051, .053, .047, .037, .023, .002)) * .9, 0), V(rj(.06), -1, rj(.06)), K.r.uniform(.020, .060), .0068, 'ice', 'head', .25, 1., 4)
# ================= THE HUMP: snow, pressed until it became ice, and the ice wants out
for q, r_ in (((0, 1.045, .125), .205), ((.115, .985, .085), .140), ((-.120, .990, .150), .145), ((.045, 1.010, -.050), .150), ((-.075, .960, -.130), .115), ((.090, .945, -.150), .095), ((.095, 1.000, .235), .105), ((-.060, 1.010, .255), .110)): snowball(V(*q), r_, 'chest' if q[2] > -.03 else 'spine', 18, 26)
for i, (ba, d, L_, w, pl_) in enumerate((((.02, 1.06, .13), (.10, 1, .10), .40, .070, 'heart'), ((-.03, 1.06, .16), (-.30, 1, .30), .30, .052, 'heart'), ((.07, 1.05, .09), (.55, 1, -.15), .29, .048, 'heart'), ((.03, 1.06, .06), (.10, 1, -.55), .27, .046, 'heart'), ((-.03, 1.05, .10), (-.60, 1, -.10), .25, .042, 'heart'),
    ((.10, .98, .10), (1., .85, .10), .30, .085, 'spike'), ((-.10, .98, .13), (-1., .80, .25), .33, .092, 'spike'), ((.06, .96, -.10), (.65, .95, -.55), .29, .074, 'spike'), ((-.07, .95, -.09), (-.80, .85, -.55), .26, .066, 'spike'), ((.01, .93, -.20), (.10, .85, -.85), .24, .058, 'spike'), ((.11, .95, .21), (.85, .75, .75), .21, .048, 'spike'), ((-.13, .90, .02), (-1., .45, -.15), .24, .046, 'spike'))): grow(ba, d, L_, w, 340 + i, 'chest' if ba[2] > -.03 else 'spine', pl_, 6)
for i, (c0, d, L_, w) in enumerate((((.27, 1.42, .02), (.5, 1, -.1), .150, .036), ((-.25, 1.46, .16), (-.4, 1, .1), .120, .029), ((.05, 1.60, .06), (.1, 1, .1), .085, .021), ((.36, 1.26, -.17), (.7, 1, -.3), .075, .019))): B(f'orb{i}', 'chest', V(*c0)); grow(V(*c0) - unit(V(*d)) * L_ * .5, d, L_, w, 360 + i, f'orb{i}', 'spike', 5)          # the first pieces have already broken off
for i in range(5):          # the light runs down from the split over the snow
    a = (.3, 1.5, 2.7, 3.9, 5.2)[i]; pts = []
    for k in range(8): a += K.r.choice([-1, 1]) * K.r.uniform(.05, .20); d = unit(V(np.sin(a), np.interp(k, [0, 7], [2.2, .30]), np.cos(a))); o = V(0, 1.045, .125); pts.append(o + d * (.205 * (1 + .30 * (noise3(d[None] * 2.1 + o * 9, 1., 3)[0] - .5) + .10 * (noise3(d[None] * 6. + o * 9, 1., 2)[0] - .5)) + .0015))
    tube(np.array(pts), .0056 * (1 - np.linspace(0, 1, 8)) ** .8 + .0006, 'crack', 'chest', 5)
# ================= wool, and the row of icicles that makes the sound
def woolly(o, y, dx, dz, L_, w, bn, i, pal_='fall', cy=None):
    p, n = K.hit(V(0, y, o), unit(V(dx, .0, dz)), .6); n = unit(n * V(1, .25, 1)); wool(p, n * .8 + V(0, .10, 0), n, min(L_, p[1] - .20), w, bn, pal_, i, 7, out=.40, mirror=abs(dx) > .06, m=8)
for r_, (y, L_, w, m_) in enumerate(((.560, .34, .0250, 14), (.670, .37, .0255, 14), (.780, .38, .0255, 13), (.880, .36, .0250, 11))):
    for i in range(m_): a = lerp(.0 if r_ < 3 else .45, 1.60, (i + .5 * (r_ % 2)) / m_); woolly(.235 - .010 * r_, y + .012 * np.sin(i * 2.1), np.sin(a), np.cos(a), L_ * (.93 + .10 * np.sin(i * 2.7 + r_)), w, 'chest', i + r_, 'fall2' if r_ == 0 else 'fall')
for r_, (y, L_, w, m_) in enumerate(((.520, .31, .0250, 14), (.620, .34, .0255, 13), (.715, .33, .0250, 11), (.790, .27, .0230, 8))):
    for i in range(m_): a = lerp(1.38, np.pi, (i + .5 + .5 * (r_ % 2)) / m_); woolly(-.390, y + .012 * np.sin(i * 1.7), np.sin(a), np.cos(a), L_ * (.93 + .10 * np.sin(i * 2.3 + r_)), w, 'hips', i + r_, 'fall2' if r_ == 0 else 'fall')
for r_, y in enumerate((.560, .660, .750)):
    for i in range(9): woolly(lerp(.165, -.330, (i + .5 * (r_ % 2)) / 8.5), y, 1., 0., .33 - .02 * r_, .0250, 'spine', i + 2 * r_, 'fall2' if r_ == 0 else 'fall')
for i in range(7):
    z = lerp(-.12, -.52, i / 6)
    for x_ in (.03, .100): p, n = K.hit(V(x_, .68, z), V(x_ * 2.5, 1, 0), .5); wool(p, V(.9, .25, -.25), n, .25, .0230, 'spine' if z > -.24 else 'hips', 'fall', i, 0, out=.4, m=8)
for i in range(19):          # the hem
    z = lerp(.34, -.52, i / 18); p, n = K.hit(V(0, .600, z), V(1, -.25, 0), .5); o = p + n * .055 + V(0, -.150 + .020 * np.sin(i * 2.3), 0); column(o, V(0, -1, 0), n, (.150, .095, .190, .120, .165)[i % 5], .0150, 'chest' if z > .06 else 'spine' if z > -.24 else 'hips', 'icicle', out=0., m=8, seg=5, flat=.95, ph=i * 1.7, amp=.16)
for r_, t in enumerate((.08, .34, .60, .82)):
    for i in range(11):
        a = lerp(.75, np.pi, (i + .5 * (r_ % 2)) / 10.5)
        if a <= np.pi: p, T, n = K.aim(K.nline, t, a, .6); wool(p, -T * .4 + V(0, -.6, 0) + n * .5, n, .30 * K.r.uniform(.9, 1.1), .0240, 'neck' if t > .3 else 'chest', 'hair', i, 8, out=.28, mirror=np.sin(a) > .05)
DO = h(0, .190, -.055)
for r_, (el, L_, w, a0, m_) in enumerate(((82, .200, .0180, 22, 9), (60, .235, .0185, 26, 13), (36, .250, .0185, 36, 15), (12, .250, .0180, 56, 13), (-10, .230, .0175, 76, 10))):
    for i in range(m_): a = np.radians(lerp(a0, 180, (i + .5 * (r_ % 2)) / (m_ - .5))); e_ = np.radians(el); d = V(np.sin(a) * np.cos(e_), np.sin(e_), np.cos(a) * np.cos(e_)); p, n = K.hit(DO, d, .5); wool(p, V(d[0] * 1.2 + .25, -.28, d[2] * .7), n, L_ * K.r.uniform(.9, 1.1), w, 'head', 'hair', i, 9, out=.32, mirror=np.sin(a) > .05)
for i in range(7): a = np.radians(lerp(-50, 50, i / 6)); p, n = K.hit(h(0, .26, -.03), V(np.sin(a) * .7, .68, np.cos(a) * .60), .4); wool(p, V(np.sin(a) * .9, .15, .8), n, (.110, .160, .125, .180, .140, .155, .105)[i], .0150, 'head', 'hair', i + 1, 0, out=.25, mirror=False)
snowball(K.hit(h(0, .24, -.055), V(0, 1, 0), .4)[0] + V(0, .012, 0), .058, 'head', 12, 18)          # of the bobble only a cap is left
for i, t in enumerate((.25, .50, .75, .95)):
    o = catmull(TAIL, 40)[int(t * 39)]
    for a in np.linspace(0, np.pi, 4): d = V(np.sin(a), 0, -np.cos(a)); wool(o + d * .024, V(0, -1, 0) + d * .5, d, .20, .0185, f'tail{min(2, int(t * 3))}', 'fall', i, 6, mirror=np.sin(a) > .05)
# ================= paint: Morrin's skin, and in it the crack of the grown one, halfway
TT = cKDTree(TP)
MP = np.vstack([catmull([h(0, .27, .06), h(0, .20, .15), h(0, .11, .225), h(0, .03, .265)], 24)[:-1], TP[3:]]); ML = np.r_[0, np.cumsum(np.linalg.norm(np.diff(MP, axis=0), axis=1))]; MT = cKDTree(MP); MG = unit3(np.gradient(MP, axis=0)); MF = np.cross(V(1, 0, 0), MG); MF = MF * np.sign(MF[30] @ V(0, 0, 1))
exec(use('def along', 'def crack_line')); exec(use('def crack_line', 'def paint', ('L_ = 1.42', 'L_ = .62'), ('(.10, .16, .21, .28, .34, .43, .52, .63, .76, .92)', '(.10, .16, .22, .30, .39, .48)'), ('lerp(.0066, .0010, k ** .7)', 'lerp(.0058, .0008, k ** .7)')))
exec(kid('def paint', 'K.coat', ('axis=1) < .34; tm = smooth(.035', 'axis=1) < .50; tm = smooth(.045'), ('P, 10, .030)', 'P, 10, .038)'), ('smooth(.30, .16, y)', 'smooth(.34, .20, y)'), ('smooth(.10, .20, P[:, 1])', 'smooth(.18, .32, P[:, 1])'), ('smooth(.205, .225, x)', 'smooth(.212, .232, x)'), ('smooth(.20, .03, P[:, 1])', 'smooth(.42, .04, P[:, 1])'), ('smooth(2.1, 1.1, r) * near * .30', 'smooth(2.4, 1.1, r) * near * .32')))
skin1 = paint
def paint(s, P, N):
    c, hm, ro, em = skin1(s, P, N); q = s.hp(P); hd = np.linalg.norm(P - HC, axis=1) < .50; on = hd * (q[:, 2] > 0) * 1. + (np.linalg.norm(P - HC, axis=1) >= .50) * (P[:, 2] > .85); on = np.minimum(on, 1.); st, ha_ = crack_line(P); st, ha_ = st * on, ha_ * on; c = mix(c, X_('#2f8ff0'), ha_ * .38); c = mix(c, X_('#0b1c66'), smooth(.45, .92, ha_) * (1 - st) * .60); c = mix(c, X_('#8ff5e2'), st); em = em * (1 - st)[:, None] + LAMP * (st * .75)[:, None] + X_('#3aa8ff') * (ha_ * (1 - st) * .10)[:, None]; return c, hm - .0045 * st, ro, em
K.coat('#152063', '#152063', '#2a48a8')
# ================= pose: one foot up. Listen
K.pose = dict(chest=[-.02, .04, 0], neck=[-.04, .10, 0], head=[.05, .20, .13], trunk1=[0, 0, -.04], trunk2=[.0, 0, -.07], trunk3=[-.05, -.06, -.08], trunk4=[-.08, -.10, -.06], trunk5=[-.10, -.12, 0], tail0=[-.35, 0, .1], tail1=[-.2, 0, .12]); up_ = ('chest',)
stand(K, 'fR', (.186, FR[2][1] + .130, .400), up_, (.62, 0, 0)); stand(K, 'fL', (-.182, FR[2][1], .215), up_); stand(K, 'bR', (.178, BK[2][1], -.480)); stand(K, 'bL', (-.178, BK[2][1], -.300))
dense_unwrap([(2.0, lambda c: (c[:, 2] > HC[2] - .08) & (np.linalg.norm(c - HC, axis=1) < .50)), (1.6, lambda c: TT.query(c)[0] < .17)])
from wonder import wonder
wonder(K, trace='frost', power=tuple(HT), reach=.42)
K.save(tris=20000, head_tex=1.)
