"""ICE 4, STAGE 1. ARKUB, the cub that will be Arkaurora. Ice, fur colours and eyes come from ice_04.py, the locks of down from ice_01.py.
Power: a piece of the pack ice has frozen to his forepaw and will not let go; it has one crack, and in the crack is the light of the sea.
ONE IDEA: the slipper slides. Wherever he goes, one paw gets there first, and the rest of him comes after it with its bottom in the air.
THE MARK that goes through all three stages: broken ice with the light of the sea in the crack. Here one hair crack in a slipper, on Arktuk a gap that will not close, in Arkaurora's side the open lead.
WHAT IS STILL A CHILD: round skull, button nose, ears like two halves of a ball, short thick legs, cream down that stands off everywhere.
SHAPE MOTIF: the ball, and one broken slab under it. OUTLINE: a ball of wool that is sliding downhill."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from family import reader, stand, turned
use, cat = reader('ice_04'), reader('ice_01')
exec(use('import sys', 'def soft_normals'))
FURV = []; exec(cat('def soft_normals', 'class Snow')); exec(use('CREAM, WARM', 'K = Floe('))
CR, CR2, BLUE = X_('#fff1d6'), X_('#ecd6b6'), X_('#a9bfdb')
SL = V(.140, .045, .215); CK, CN = V(.150, .05, .255), unit(V(.80, .22, .56))          # the slipper; the place and the direction of its crack
near_lead = lambda P: np.exp(-(np.linalg.norm(P - CK, axis=1) / .085) ** 2)
def furcol(P, N):
    """Cream, a little darker in the folds, blue where the snow throws its light up from below, sea light close to the slipper."""
    b = noise3(P, 6., 3); c = mix(CR * np.ones((len(P), 3)), CR2, smooth(.42, .72, b) * .55); c = mix(c, BLUE, smooth(.20, -.80, N[:, 1] + .4 * (b - .5)) * .60); c = mix(c, BLUE, smooth(.17, .05, P[:, 1]) * .22); return mix(c, X_('#8ff2e6'), smooth(.20, .06, np.linalg.norm(P - SL, axis=1)) * .55)
class Cub(Floe):
    def _pal(s, p, t, x, P, N, wob=0.):
        k = p.get('kind')
        if k == 'lock': c = furcol(P, grads(K.base, P)); st_ = .5 + .5 * np.sin(x * 10 + noise3(P, 26., 2) * 5); c = mix(c * X_('#c9c4d2'), c, smooth(-.05, .5, t)) * (1.0 + .10 * smooth(.4, 1., t) - .07 * st_)[:, None]; return c, -.0005 * st_, np.full(len(t), .84), 0 * c
        c, h_, r_, e = super()._pal(p, t, x, P, N, wob)
        if k in ('wall', 'deck', 'under'):          # the one crack, with the sea behind it
            d = np.abs((P - CK) @ CN + .030 * (noise3(P, 13., 3) - .5) + .012 * np.sign(np.sin(P[:, 1] * 70 + P[:, 2] * 40))); on = np.linalg.norm(P - SL, axis=1) < .26; ck = smooth(.0062, .0020, d) * on; ha = np.exp(-(d / .030) ** 2) * on; c = mix(c, X_('#5ff0e0'), ha * .55); c = mix(c, X_('#eafffb'), ck); e = e + X_(GLOW) * (1.5 * ck + .42 * ha)[:, None]; h_ = h_ - .002 * ck
        return c, h_, r_, e
    def _skin(s, P, N): return paint(s, P, N)
K = Cub('ice_04_s1'); b = K.b; B = b.bone; K.alive = .40; K.shade = (.60, .62, .80); r = K.r
exec(use('def pal(', '# ================= body')); pal('coat', 'lock'); pal('white', 'lock')
# ================= body: a ball of wool on four posts
H = K.H = .90; K.S, K.L, K.G, K.leg = .42, .22, .2, .36; HC = K.hc = V(0, .545, .405); NK = [V(0, .425, .210), V(0, .485, .310)]; K.nk = NK; K.nb = NK[0]; h = K.h
TAIL = [V(0, .43, -.385), V(0, .42, -.440), V(0, .40, -.480)]; K.tail = TAIL
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .37, -.22]); B('spine', 'hips', [0, .38, -.06]); B('chest', 'spine', [0, .37, .13]); B('neck', 'chest', NK[0]); B('head', 'neck', HC + V(0, -.05, -.13)); B('jaw', 'head', h(0, -.090, .03)); B('tail0', 'hips', TAIL[0])
FR = [V(.112, .345, .170), V(.146, .215, .130), V(.140, .100, .185), V(.140, .055, .195)]; BK = [V(.100, .365, -.215), V(.160, .210, -.120), V(.148, .110, -.275), V(.148, .055, -.245)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
b.ell('chest', [0, .350, .160], [.178, .172, .172], .08); b.cap('spine', [0, .365, .08], [0, .380, -.15], .172, .184, .10); b.ell('spine', [0, .295, -.03], [.172, .135, .21], .09); b.ell('hips', [0, .385, -.235], [.190, .190, .175], .08)
b.chain(['chest', 'neck', 'neck'], [V(0, .37, .17), NK[0], NK[1], HC + V(0, -.02, -.09)], (.165, .155, .145, .140), .09); b.cap('tail0', TAIL[0], TAIL[2], .058, .040, .05)
b.cap('faR', FR[0], FR[1], .100, .086, .05); b.cap('fbR', FR[1], FR[2], .084, .076, .035); b.cap('fcR', FR[2], FR[3], .078, .084, .035)
b.ell('baR', lerp(BK[0], BK[1], .45) + V(.006, 0, -.025), [.100, .150, .130], .06, align(BK[1] - BK[0])); b.cap('baR', BK[0], BK[1], .112, .088, .05); b.cap('bbR', BK[1], BK[2], .082, .064, .035); b.cap('bcR', BK[2], BK[3], .068, .076, .03)
exec(use('def bearpaw', 'bearpaw(')); bearpaw('fcR', FR[3], .80, -8, .92); bearpaw('bcR', BK[3], .74, -4, 1.02)
# ================= head: a round skull, a short thick muzzle, a button on it
c, e = K._c, K._e; K.nz = .28
e('head', (0, .030, -.030), (.188, .168, .182), .05); e('head', (0, .088, .034), (.132, .088, .118), .06); e('head', (.098, -.052, .036), (.092, .088, .104), .06)
c('head', (0, -.034, .110), (0, -.050, .196), .086, .066, .05); e('head', (0, -.018, .205), (.044, .034, .052), .03); e('jaw', (0, -.106, .076), (.084, .044, .104), .04); c('jaw', (0, -.100, .110), (0, -.098, .184), .052, .038, .03)
AT, LK = (.0960, .0220, .1460), unit(V(.42, .05, .90)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .026)), V(.086, .078, .038) * H, .032 * H, rot(0, 25, 3)); b.ell('head', h(*(a_ - LK * .044)), V(.076, .076, .056) * H, .012 * H, rot(0, 25, 0))
EYES['nanuq'] = [(-1.02, -.22), (-.68, .36), (-.06, .70), (.56, .70), (1.02, .32), (.98, -.24), (.52, -.66), (-.10, -.78), (-.70, -.62)]
K.look('nanuq', at=AT, look=tuple(LK), size=.0740, top='#0e6f86', low='#aefcf2', tilt=3, lid=0, slit=.56, tall=.56, iris=(.00, .00, .90), glow=.40)
exec(use('def lid', 'lid((')); lid((0, 1, 2, 3, 4), .17, .0100, .001, .014); lid((0, 8, 7, 6, 5, 4), -.13, .0070, -.001, .012)
lipy = lambda x_: -.080 - .22 * np.minimum(np.abs(x_), .05)
for x_ in np.linspace(.003, .046, 6): b.cut('jaw', h(x_, lipy(x_), .165), V(.0062, .0014, .090) * H, .005 * H, rot(3, 0, -12))
K.my = lambda P: K.hc[1] + H * lipy(P[:, 0] / H); K.mz = (.06, .28)
b.ell('head', h(0, -.004, .252), V(.0440, .0330, .0280) * H, .006 * H, rot(-10)); b.cut('head', h(.0200, -.010, .279), V(.0085, .0070, .0110) * H, .004 * H, rot(0, 24, -24)); b.cut('head', h(0, -.052, .262), V(.0020, .022, .014) * H, .005 * H)
ER = rot(-6, 20, -34); b.ell('head', h(.146, .150, -.060), V(.068, .070, .038) * H, .018 * H, ER); b.cut('head', h(.157, .158, -.022), V(.044, .046, .027) * H, .010 * H, ER)
K.nline = catmull([V(0, .37, .16), NK[0], NK[1], HC], 60); K.bline = catmull([NK[0] + V(0, 0, -.02), V(0, .38, .10), V(0, .38, .0), V(0, .385, -.14), V(0, .40, -.28), TAIL[0]], 60)
K.freeze()
from eyes import alive
exec(use('def eye_paint', '# ================= tools', ('edge=.13', 'edge=.07'))); exec(use('rj = lambda', '# ================= body')); exec(use('def add', 'def hank')); exec(use('def facet', 'bone_at =')); exec(use('def slab_', 'def clip')); exec(use('def pillow', 'def floe')); exec(use('def plate', 'for i in range(18)')); exec(cat('def fuzz', 'for bone, c_, k_')); GA_ = 2.39996; EY = K.dec[0]
# ================= HIS SLIPPER: one slab with the paw frozen into it, a cuff of snow, and the splinter that stood up when he put his foot down
O_ = np.array([(.030, 0, .105), (.022, 0, .225), (.052, 0, .318), (.138, 0, .352), (.232, 0, .325), (.276, 0, .232), (.262, 0, .118), (.196, 0, .078), (.092, 0, .072)]); slab_(O_, V(0, 1, 0), .002, .086, 'fcR', lambda q: float(np.clip((q[2] - .08) / .26, 0, 1)))
a_ = np.arange(9) / 9 * 6.283; pillow(np.c_[.142 + np.cos(a_) * .092, np.full(9, .094), .176 + np.sin(a_) * .088], V(0, 1, 0), .030, 'fcR', 22)          # snow round the ankle, like the fur of a slipper
plate(V(.268, .098, .165), unit(V(1, -.10, -.25)), V(.18, 1, -.25), .150, .115, .026, 'fcR', False); plate(V(.176, .092, .068), unit(V(.1, .15, -1)), V(-.1, 1, -.35), .105, .095, .024, 'fcR', False)
for i, (c0, L_) in enumerate(((V(.330, .170, .300), .052), (V(.245, .205, .360), .036), (V(.375, .115, .200), .032))): B(f'orb{i}', 'chest', c0); plate(c0, unit(V(rj(.6), 1, rj(.6))), unit(r.normal(size=3)), L_, L_ * .75, L_ * .20, f'orb{i}', False)          # three splinters that have forgotten to fall down
# ================= down: it stands off everywhere
def woolen(o, n_, L_, w, bn, dirf, ok, squash=1., pal_='coat', **k):
    for i in range(n_):
        y_ = 1 - 2 * (i + .5) / n_; a = i * GA_; s_ = np.sqrt(1 - y_ * y_); d = V(np.sin(a) * s_, y_ * squash, np.cos(a) * s_)
        if d[0] < -.003: continue
        p, n = K.hit(o, d, .5)
        if ok(p): fuzz(p, dirf(p, n) + V(rj(.28), rj(.22), rj(.28)), n, L_ * r.uniform(.8, 1.25), w, bn(p) if callable(bn) else bn, pal_, .18, .12, rj(.9), **k)
hq = lambda p: (p - HC) / H; legs = lambda p: p[1] > .20 or (abs(p[0]) < .075 and p[1] > .13); body = lambda p: legs(p) and np.linalg.norm(p - HC) > .205; bn_ = lambda p: 'chest' if p[2] > .05 else 'spine' if p[2] > -.14 else 'hips'
for o, n_ in ((V(0, .355, .150), 620), (V(0, .370, -.04), 620), (V(0, .385, -.235), 760)): woolen(o, n_, .058, .0098, bn_, lambda p, n: V(0, -.50, -.70) + n * .48, lambda p, z_=o[2]: body(p) and abs(p[2] - z_) < (.11 if z_ > -.2 else .30) and (z_ > -.2 or p[2] < -.13) and (z_ < .1 or p[2] > .05 or True), sag=.10)
woolen(TAIL[1], 120, .055, .0095, 'tail0', lambda p, n: V(0, .05, -.6) + n * .7, lambda p: np.linalg.norm(p - TAIL[1]) < .10)
for r_, (z, L_, w, m_, a0, a1) in enumerate(((-.100, .100, .0125, 22, 66, 178), (-.062, .092, .0120, 22, 68, 178), (-.024, .080, .0112, 20, 72, 176), (.014, .066, .0104, 18, 78, 172), (.050, .050, .0092, 14, 92, 160))):          # cheeks
    for i in range(m_): a = np.radians(lerp(a0, a1, (i + .5 * (r_ % 2)) / m_)); p, n = K.hit(h(0, -.02, z), V(np.sin(a), np.cos(a), .0)); fuzz(p, V(np.sin(a) * .75, np.cos(a) * .55 - .28, -.55), n, L_, w, 'head', 'white', .18, .20, rj(.8))
for r_, t in enumerate(np.linspace(.10, .78, 8)):                                                                       # nape and throat, so that the head sits in wool
    for i in range(17): a = lerp(.02, np.pi, (i + .5 * (r_ % 2)) / 16.5); p, T, n = K.aim(K.nline, t, a); fuzz(p, -T * .6 + V(0, -.45, 0) + n * .35, n, .070, .0105, 'chest' if t < .4 else 'neck', 'white', .18, .16, rj(.8))
for J, J2, bn, ts in ((FR[0], FR[1], 'faR', (.55, .85)), (FR[1], FR[2], 'fbR', (.25, .60, .95)), (BK[0], BK[1], 'baR', (.60, .90)), (BK[1], BK[2], 'bbR', (.3, .65)), (BK[2], BK[3], 'bcR', (.0, .5))):          # trousers, all the way down
    for r_, t in enumerate(ts):
        for i in range(20): a = (i + .5 * (r_ % 2)) / 20 * 6.283; q = V(np.sin(a), 0, np.cos(a)); o = lerp(J, J2, t); p, n = K.hit(o, q, .3); (np.linalg.norm(p - o) < .125 and p[0] > .012) and fuzz(p, q * .34 + V(0, -1, -.05), n, .052, .0092, bn, 'white', .16, .12, rj(.8), mirror=True)
for i, (x_, z_) in enumerate(((0, .10), (.024, .080), (.0, .060), (.030, .115), (.012, .045))): p, n = K.hit(h(x_, .10, z_), V(0, 1, 0), .5); fuzz(p, V(x_ * 9, .85, -.45), n, .066, .0092, 'head', 'coat', .22, .10, rj(.9))          # a cowlick
for i in range(9): a = np.radians(lerp(-80, 80, i / 8)); o = h(.146, .150, -.044) + ER @ V(np.sin(a) * .066, np.cos(a) * .066, 0) * H; fuzz(o, ER @ V(np.sin(a), np.cos(a), .25), ER @ V(0, 0, 1), .034, .0085, 'head', 'white', .10, .06, rj(.5), mirror=True)          # round ears with a fringe
# ================= paint
def paint(s, P, N):
    n = len(P); q = s.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; Q = np.c_[x, y, z]; hd = np.linalg.norm(P - HC, axis=1) < .30; A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; c = furcol(P, N); fl = lambda p, n_: unit3(np.where((p[:, 2] > .40)[:, None], np.c_[p[:, 0] * 1.2, np.full(len(p), .25), np.full(len(p), -1.)], np.c_[0 * p[:, 0], np.full(len(p), -.7), np.full(len(p), -.7)])); hh, rr, sh = fur(s, P, N, lambda p: np.where(p[:, 2] > .30, .013, .022), fl, None, .050, 5, 3.2); c = c * (1 + .12 * (rr - .5))[:, None]; c = mix(c, c * X_('#b3b4cf'), sh * .5); ro, hm, em = np.full(n, .84), hh * 1., np.zeros((n, 3))
    d = A - EY['o']; u, w = d @ EY['u'] / EY['z'], d @ EY['v'] / EY['z']; rr_ = np.hypot(u * .95, w); near = (np.linalg.norm(d, axis=1) < EY['z'] * 1.9) & hd; c = mix(c, X_('#5b6f86'), smooth(1.36, 1.06, rr_) * near * .60)
    no = smooth(1.12, 1.0, np.linalg.norm((Q - V(0, -.004, .252)) / V(.0475, .0365, .0330), axis=1)) * hd; c = mix(c, X_('#0b1622'), no); c = mix(c, X_('#5f86a4'), no * smooth(.45, .95, N[:, 1]) * .45); hm = hm * (1 - no) + no * .0010 * noise3(P, 180., 2); ro = lerp(ro, .40, no)
    li = np.maximum(smooth(.0065, .0025, np.abs(y - lipy(x))) * smooth(.052, .034, x) * smooth(.120, .150, z), smooth(.0050, .0020, x) * smooth(-.082, -.078, y) * smooth(-.030, -.036, y) * smooth(.18, .20, z)) * hd; c = mix(c, X_('#4a5a70'), li * .75)
    ins = hd * smooth(1.10, .75, np.linalg.norm((Q - V(.156, .158, -.030)) / V(.046, .048, .030), axis=1)) * smooth(-.2, .3, N[:, 2]); c = mix(c, X_('#8fa9bd'), ins * .75); return c, hm, ro, em
K.coat('#fff1d6', '#ecd6b6', '#ffffff')
# ================= pose: the slipper is on its way, he is not
K.pose = dict(spine=[.20, 0, -.03], chest=[.10, .05, -.02], neck=[-.16, .10, .0], head=[-.14, .20, .16], tail0=[-.35, 0, 0]); up_ = ('spine', 'chest')
stand(K, 'fR', (.165, FR[2][1], .345), up_, (0, .16, 0)); stand(K, 'fL', (-.165, FR[2][1], .120), up_, (0, -.20, 0)); stand(K, 'bR', (.165, BK[2][1], -.335), (), (0, .10, 0)); stand(K, 'bL', (-.165, BK[2][1], -.215), (), (0, -.12, 0))
dense_unwrap([(1.9, lambda c: (c[:, 2] > HC[2] - .08) & (np.linalg.norm(c - HC, axis=1) < .34) & (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .003))])
from wonder import wonder
wonder(K, trace='frost', power=tuple(CK), reach=.18)
K.save(tris=24000, head_tex=1.)
