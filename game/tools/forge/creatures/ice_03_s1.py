"""ICE 3, STAGE 1. ANTARCHICK, the chick that will be Antarchon. Colours, eyes, ice and bill come from ice_03.py, the down from ice_01.py.
Power: he has swallowed the last sunbeam before the long night. It sits in the down of his throat and lights it from inside.
ONE IDEA: a ball of grey down with a small sun in it. He is as surprised by it as you are.
THE MARK that goes through all three stages: the low sun at the throat and the ring it draws. Here the sun is still hidden in the down and there is no ring, only one crooked feather of ice on his cap; Antarquire has the sun half out and half a ring; Antarchon wears both.
WHAT IS STILL A CHILD: no neck, no knees, flippers like mittens, feet of a grown one, a black cap that slipped back when he looked up.
SHAPE MOTIF: the egg. OUTLINE: two eggs on two black feet, one feather up."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from family import reader, ball_socket
use, cat = reader('ice_03'), reader('ice_01')
exec(use('import sys', 'K = Night(', ("['#051a26', '#0b4256', '#2a93ab', '#b6f4f8']", "['#0a2230', '#143c4e', '#23647a', '#6fb4c4']"), ('np.full(n, .30), 0 * c', 'np.full(n, .58), 0 * c')))
FURV = []; WHITE = X_('#fbfcff'); exec(cat('def soft_normals', 'class Snow'))
class Chick(Night):
    def _pal(s, p, t, x, P, N, wob=0.):
        if p.get('kind') == 'down':      # t: root to tip. A lock of down: dark and warm at the root, silver at the tip, and close to the sun it is lit from inside
            c, e = coatcol(P, grads(K.base, P)); st_ = .5 + .5 * np.sin(x * 9 + noise3(P, 26., 2) * 5); c = mix(c * .72, c, smooth(-.05, .5, t)) * (1.02 + .10 * smooth(.4, 1., t) - .06 * st_)[:, None]; return c, -.0005 * st_, np.full(len(t), .86), e * (1.25 - .75 * t)[:, None]
        return super()._pal(p, t, x, P, N, wob)
K = Chick('ice_03_s1'); b = K.b; B = b.bone; K.alive = .30; K.shade = (.46, .50, .78)
exec(use('def pal(', '# ================= body')); pal('down', 'down'); K.pals['down']['fur'] = 'coat'; K.pals['bill2']['kind'] = 'bill'          # both halves of the bill dark: the coral stripe comes with the first moult
# ================= body: an egg of down, a smaller egg on top
K.H = H = .92; HC = K.hc = V(0, .690, .035); K.S, K.L, K.G, K.leg = .5, .15, .2, .2; K.nk = [V(0, .50, .0), V(0, .56, .01)]; K.nb = K.nk[0]; h = K.h
TP = catmull([V(0, .17, -.16), V(0, .135, -.235), V(0, .120, -.31)], 41); K.tail = [TP[0], TP[-1]]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .16, .0]); B('spine', 'hips', [0, .28, .0]); B('chest', 'spine', [0, .40, .01]); B('neck', 'chest', K.nk[0]); B('head', 'neck', V(0, .565, .01)); B('jaw', 'head', V(0, .655, .11)); B('tail0', 'hips', TP[0]); B('tail1', 'tail0', TP[20])
FA = [V(.190, .455, .005), V(.262, .365, .020), V(.312, .285, .040)]; LG = [V(.080, .130, .000), V(.092, .085, .020), V(.098, .045, .010)]
for q, par, j in zip('abc', ('chest', 'wa', 'wb'), FA): K.pair('w' + q, par, j)
for q, par, j in zip('abc', ('hips', 'ba', 'bb'), LG): K.pair('b' + q, par, j)
b.ell('hips', (0, .235, -.005), (.222, .185, .215), .08); b.ell('spine', (0, .305, .010), (.225, .205, .222), .08); b.ell('chest', (0, .415, .005), (.188, .160, .180), .08); b.chain(['chest', 'neck'], [V(0, .45, .0), K.nk[1], V(0, .62, .02)], (.165, .150, .145), .08)
b.cap('hips', TP[0], TP[-1], .055, .012, .05)
for i, (p0, p1, r0, r1, bn) in enumerate(((FA[0], FA[1], .046, .044, 'waR'), (FA[1], FA[2], .044, .036, 'wbR'), (FA[2], FA[2] + V(.026, -.052, .012), .036, .018, 'wcR'))): b.slab(bn, p0, p1, r0, r1, V(0, 0, 1), .46, .03)          # mittens, not blades
b.cap('baR', LG[0], LG[1], .060, .046, .05); b.cap('bbR', LG[1], LG[2], .040, .038, .03); FK = 1.18
b.ell('bcR', LG[2] + V(.004, -.012, .040), (.056, .032, .076), .025)
for a in (-26, 4, 34): d = V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))); o = LG[2] + V(.004, -.022, .046); b.cap('bcR', o, o + d * .118, .026, .021, .016); K.hard2([o + d * .112, o + d * .134 + V(0, .003, 0), o + d * .150 - V(0, .008, 0), o + d * .160 - V(0, .018, 0)], np.array([.0165, .0135, .0080, .0012]), 'claw', 'bcR', n=9, seg=8)
for a0, a1 in ((-26, 4), (4, 34)): d0, d1 = (V(np.sin(np.radians(a)), 0, np.cos(np.radians(a))) for a in (a0, a1)); o = LG[2] + V(.004, -.030, .046); b.slab('bcR', o, o + unit(d0 + d1) * .088, .024, .034, V(0, 1, 0), .34, .012)
# ================= head: round, cheeks, two big eyes that look to the front, a stub of a bill
c_, e_ = K._c, K._e; K.nz = .32
e_('head', (0, .022, -.012), (.186, .176, .182), .05); e_('head', (.080, -.062, .060), (.096, .084, .100), .07); e_('head', (0, -.030, .110), (.080, .062, .070), .06); c_('jaw', (0, -.066, .080), (0, -.070, .150), .056, .030, .03)
AT, LK = (.1000, .0060, .1500), unit(V(.46, .03, .89)); a_ = np.array(AT); yw = np.degrees(np.arctan2(LK[0], LK[2]))
ball_socket(K, AT, LK, .0620, 0)
EYES['knight'] = [(-1.00, -.10), (-.72, .52), (-.06, .86), (.62, .72), (1.00, .16), (.86, -.42), (.40, -.80), (-.22, -.86), (-.80, -.56)]
K.look('knight', at=AT, look=tuple(LK), size=.0620, top='#ffb53a', low='#fff0b8', tilt=2, lid=0, slit=.62, tall=.62, iris=(.00, .00, .94), glow=.34)
exec(use('def lid', 'K.nline', ('r * (1 - .35 * abs(i - 4) / 4), r * (1 - .35 * abs(i - 3) / 4)', 'r * (1 - .85 * abs(i - 4) / 4), r * (1 - .85 * abs(i - 3) / 4)'), ('p[:, :1] * 1.07', 'p[:, :1] * 1.0'), ("lid((0, 1, 2, 3, 4), .16, .0105, .002, .014); lid((0, 8, 7, 6, 5, 4), -.08, .0060, -.004, .012)", "lid((0, 1, 2, 3, 4), .16, .0062, .000, .010)")))
K.nline = catmull([V(0, .30, .0), *K.nk, HC], 40); K.bline = catmull([K.nk[0], V(0, .35, .0), V(0, .18, -.02)], 40)
K.freeze()
from eyes import alive
exec(use('def eye_paint', '# ================= tools', ('edge=.13', 'edge=.06'))); rj = lambda a: K.r.uniform(-a, a); exec(use('def add', '# ================= THE CAPE')); exec(use('def loft', 'an = np.arange(16)')); an = np.arange(16) / 16 * 6.283; exec(cat('def fuzz', 'for bone, c_, k_'))
for top, bone, pl_, C_, W_, Hh in ((1, 'head', 'bill', [(0, -.014, .130), (0, -.012, .185), (0, -.016, .228), (0, -.028, .262), (0, -.048, .284)], (.044, .037, .028, .017, .002), (.038, .033, .026, .016, .002)), (0, 'jaw', 'bill2', [(0, -.026, .120), (0, -.025, .176), (0, -.028, .212), (0, -.037, .240), (0, -.050, .258)], (.036, .030, .022, .012, .002), (.018, .015, .012, .008, .002))):
    C = catmull([h(*q) for q in C_], 17); wd, hh = PI(np.linspace(0, 1, 5), W_)(np.linspace(0, 1, 17)) * H, PI(np.linspace(0, 1, 5), Hh)(np.linspace(0, 1, 17)) * H; T = unit3(np.gradient(C, axis=0)); up = np.stack([np.zeros(17), T[:, 2], -T[:, 1]], 1); cs, sn = np.cos(an), np.sin(an); prof_ = np.where(sn > 0, np.abs(sn) ** (.80 if top else 1.4), -np.abs(sn) ** (1.6 if top else .8) * .5); loft([C[i] + V(1, 0, 0) * (cs * wd[i])[:, None] + up[i] * (prof_ * hh[i])[:, None] for i in range(17)], pl_, bone, np.linspace(0, 1, 17))
p, n = K.hit(h(0, .05, -.030), unit(V(0, 1, -.15)), .4); shield(p - n * .014, V(.10, 1, -.34), V(0, .3, 1), .190, .029, 'head', 'sh1', -.30, False, .30, .14, (.45, .72, .92, 1., .92, .66, .32, .0))          # the first feather of ice, not quite straight
# ================= the sunbeam he has swallowed
SP, SN_ = K.hit(V(0, .492, .0), V(0, 0, 1), .6); SC = SP - V(0, 0, .006); K.ball(SC, .024, 'sun', 'chest', False)
# ================= down: thousands of short soft locks, all combed down and out
GA_ = 2.39996
def puff(c0, sq, m_, L_, w, bn, keep, down=.72, out=.55, sp=.35):
    """Locks spread evenly over one egg of the body."""
    for i in range(m_):
        y_ = 1 - 2 * (i + .5) / m_; a = i * GA_; r_ = np.sqrt(1 - y_ * y_); d = V(np.sin(a) * r_, y_, np.cos(a) * r_)
        if d[0] < -.004: continue
        p, n = K.hit(np.asarray(c0, float), unit(d * V(*sq)), .5)
        if not keep(p): continue
        k = K.r.uniform(.8, 1.2); fuzz(p, V(0, -down, 0) + n * out + V(rj(sp), rj(sp), rj(sp)), n, L_ * k, w, bn if isinstance(bn, str) else bn(p), 'down', .16, .10, rj(1.), sag=.10)
bone_ = lambda p: 'hips' if p[1] < .22 else 'spine' if p[1] < .35 else 'chest' if p[1] < .50 else 'neck'
arm_ = lambda p: p[0] > .215 and .24 < p[1] < .47 and abs(p[2]) < .07
puff((0, .30, 0), (1, 1.15, 1), 2300, .060, .0076, bone_, lambda p: p[1] > .075 and p[1] < .545 and not arm_(p) and np.linalg.norm(p - SP) > .026)
puff(h(0, .0, -.02), (1, 1, 1), 1050, .038, .0062, 'head', lambda p: (p[2] < HC[2] + .055 or p[1] > HC[1] + .13) and p[1] > .56 and p[1] < HC[1] + .30, .55, .40)
for i in range(26):                                                                                                      # a beard of light: long thin down round the little sun
    a = i / 26 * 6.283; o = SP + V(np.sin(a), np.cos(a), 0) * (.030 if i % 2 else .042); p, n = K.hit(V(o[0], o[1], 0), V(0, 0, 1), .6)
    if p[0] > -.001: fuzz(p, V(np.sin(a) * (.8 if i % 2 else .1), np.cos(a) * (.8 if i % 2 else .1) - .25, .75), n, .066, .0062, 'chest', 'down', .10, .06, rj(.5))
for J0, J1, bn in ((FA[0], FA[1], 'waR'), (FA[1], FA[2], 'wbR'), (FA[2], FA[2] + V(.022, -.044, .010), 'wcR')):
    for r_, t in enumerate((.05, .35, .65, .95)):
        for i in range(16): a = (i + .5 * (r_ % 2)) / 16 * 6.283; o = lerp(J0, J1, t); q = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(o, q, .2); (np.linalg.norm(p - o) < .075) and fuzz(p, unit(J1 - J0) + n * .35, n, .044, .0066, bn, 'down', .12, .06, rj(.6), mirror=True)
for i in range(9): a = lerp(-1.2, 1.2, i / 8); p, n = K.hit(lerp(TP[0], TP[-1], .4), V(np.sin(a), np.cos(a), -.2), .2); (p[0] > -.001) and fuzz(p, V(np.sin(a) * .4, .15, -1), n, .060, .0095, 'tail0', 'down', .10, .08, rj(.6))
# ================= paint: silver down, a white face, a black cap that has slipped back in surprise
DOWN, DOWND, CAP = X_('#a9bdce'), X_('#5f7891'), X_('#0a1d30'); EY = K.dec[0]
def coatcol(P, N):
    """Colour and light of the coat. The sun in the throat warms everything near it, more in the shade between the locks than on top."""
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = (A - HC) / H; x, y, z = q.T; w1 = noise3(P, 7., 3) - .5; f1 = noise3(P, 55., 2) - .5; up = N[:, 1] + .5 * w1; c = mix(DOWND * np.ones((n, 3)), DOWN, smooth(-.9, .6, up)); c = mix(c, X_('#5d86a4'), smooth(.0, -.7, N[:, 2] + w1) * .35); c = mix(c, X_('#edf4fa'), smooth(.25, .0, np.hypot(A[:, 0] * 1.1, (P[:, 1] - .30))) * smooth(.0, .5, N[:, 2]) * .55); hd = smooth(.560, .585, P[:, 1] - .055 * smooth(.02, -.10, P[:, 2]) + .012 * f1)
    arch = np.interp(x, [0, .035, .085, .135, .180, .21], [.060, .098, .132, .118, .060, -.02]); back = smooth(.030, -.010, z + .02 * f1); cap = np.maximum(smooth(-.008, .010, y - arch + .012 * f1), back) * smooth(-.150, -.110, y + .02 * f1); c = mix(c, X_('#fbfdff'), hd); c = mix(c, X_('#cfe2f0'), hd * smooth(-.02, -.14, y) * .6); c = mix(c, CAP, cap * hd * .96); c = mix(c, X_('#2b6a8a'), cap * hd * smooth(.2, .9, N[:, 1]) * .35)
    d = np.linalg.norm((A - SP) * V(1, .85, 1), axis=1); g = np.exp(-(d / .085) ** 2) * (1 - cap); g2 = np.exp(-(d / .17) ** 2) * (1 - cap); c = mix(c, X_('#ffd08a'), np.clip(.35 * g2 + .55 * g, 0, 1)); c = mix(c, X_('#fff3cc'), .5 * np.exp(-(d / .045) ** 2)); return c, X_('#ff9f3c') * (.16 * g2 + .60 * g)[:, None]
def paint(s, P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; c, em = coatcol(P, N); fl = lambda p, n_: unit3(np.c_[p[:, 0] * .3, np.full(len(p), -1.), np.full(len(p), -.1)]); hh, rr, sh = fur(s, P, N, lambda p: np.where(p[:, 1] > .58, .014, .024), fl, None, .050, 5, 3.0); c = c * (1 + .12 * (rr - .5))[:, None]; c = mix(c, c * X_('#8fa6c8'), sh * .5); ro = np.full(n, .84)
    d = A - EY['o']; u, w = d @ EY['u'] / EY['z'], d @ EY['v'] / EY['z']; r = np.hypot(u, w); near = np.linalg.norm(d, axis=1) < EY['z'] * 1.8; c = mix(c, c * X_('#a9c4dc'), smooth(1.42, 1.05, r) * near * .55)
    q = (A - HC) / H; mth = smooth(.050, .020, np.hypot(q[:, 0], (q[:, 1] + .028) * 1.3)) * (q[:, 2] > .12); c = mix(c, X_('#123246'), mth * .8)
    leg = smooth(.105, .070, P[:, 1]); c = mix(c, X_('#10212e'), leg); c = mix(c, X_('#2c5468'), leg * smooth(.2, .9, N[:, 1]) * .6); hm = hh * (1 - leg); ro = lerp(ro, .5, leg); return c, hm, ro, em * (1 - leg)[:, None]
K.coat('#c3d3e0', '#c3d3e0', '#ffffff')
# ================= pose: belly out, flippers off the body, head back: what was that?
K.pose = dict(spine=[-.04, 0, .03], chest=[-.05, .08, 0], neck=[-.04, .12, 0], head=[-.08, .20, .12], jaw=[.015, 0, 0], waR=[-.10, 0, .42], waL=[.10, 0, -.30], wbR=[0, 0, .14], wbL=[0, 0, -.12])
front = lambda c: (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .004)
dense_unwrap([(1.7, lambda c: front(c) & (c[:, 1] > .58) & (c[:, 2] > .02))])
def sparks(A, N, q, P): d = np.linalg.norm(P - SP, axis=1); return (smooth(.13, .03, d) * .5,)
from wonder import wonder
wonder(K, into='snow', shed=[sparks], trace='frost', power=tuple(SC), reach=.20)
K.save(tris=22000, head_tex=1.)
