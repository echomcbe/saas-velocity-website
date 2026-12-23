"""DARK 11. INKTHERA, the Night Between the Leaves. 2.8 m.
ONE IDEA: a panther poured out of wet ink by one stroke of a brush: along its back the ink rises in fine threads that thin out in the air; a few end as a leaf.
Power: the rosettes, rings of violet moonlight under the ink; they light up from the shoulder backwards and slide off its coat, Moonlit Rings and The Rest of the Song.
WHAT CANNOT BE: ink that falls up. The tail is no tail but the end of the brush stroke, drier and drier until only the hairs of the brush are left.
Everything is model on bones of its own (tail, veil0 to 3, legs); nothing lies on the ground.
LINE: brow, neck, shoulder, a long low back, and then the stroke swings up and forward over it. COLOUR: blue-black into ultraviolet, lilac light, only the eyes are pale."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import hero, kit
from darkkit2 import *
import darkkit as dk
from eyes import alive
GLOW = '#7a62e8'
K = use2(Pawed('dark_11')); b = K.b; K.alive = .06; K.shade = (.66, .62, .84)
S, L, H = 1.0, .66, .93; LOW = .15
TAIL = [(0, .93, -.86), (0, .80, -1.14), (0, .66, -1.52), (0, .72, -1.94), (0, 1.06, -2.26), (0, 1.52, -2.34)]
K.body(S=S, L=L, H=H, limb=1.10, paw=1.50, wide=1.04, deep=.80, waist=.84, stance=1.02, neck=[(0, .92, .68), (0, 1.00, .88), (0, 1.09, 1.02)], head=(0, 1.150, 1.225), nr=(.165, .150, .140), tail=TAIL, tr=(.07,) * 6)
TL, tb = smooth_tail(TAIL, (.078, .064, .058, .060, .062, .010), root=((0, .93, -.70), .095))
h = K.h; f0, f1, f2, f3 = K.fr; r0, r1, r2, r3 = K.bk; E_ = lambda bn, q, r, k, R=None: b.ell(bn, V(*q), list(r), k, R)
# ============================================================ a cat's body: rolling shoulder blades, long back, tucked waist, great soft thigh
b.p = [q for q in b.p if not (q[0] == 1 and q[1] in ('chest', 'faR', 'baR'))]   # no ball of a breast: a deep narrow keel and one long shoulder blade
E_('chest', (0, .835, .42), (.138, .205, .34), .10, rot(-7)); E_('chest', (0, .840, .72), (.112, .165, .175), .12, rot(-20)); E_('spine', (0, .870, .02), (.122, .125, .40), .12); E_('hips', (0, .915, -.68), (.128, .140, .22), .10); E_('hips', (.055, .955, -.62), (.080, .100, .210), .09)
b.slab('chest', V(.070, 1.050, .44), V(.128, .790, .72), .070, .080, unit(V(1, .1, 0)), .55, .07)
E_('faR', lerp(f0, f1, .42) + V(.012, 0, -.004), (.054, .175, .078), .10, rot(-32, 0, 4)); E_('fbR', lerp(f1, f2, .26) + V(.008, 0, .006), (.054, .145, .070), .05, rot(-10)); E_('fbR', f1 + V(0, .015, -.026), (.034, .050, .038), .03)
E_('baR', lerp(r0, r1, .46) + V(.008, .02, -.006), (.080, .245, .138), .12, rot(-24, 0, 6)); E_('bbR', lerp(r1, r2, .24) + V(.004, 0, -.016), (.048, .120, .068), .04, rot(42)); b.cap('bbR', lerp(r1, r2, .45) + V(0, .010, -.040), r2 + V(0, .030, -.030), .018, .013, .018)
# ============================================================ head: low and broad, big calm eyes, cheeks drawn out into three strokes of ink
e, c = K._e, K._c; Z = .362; K.nz = Z
e('head', (0, .030, -.040), (.210, .172, .238), .06); e('head', (0, .098, .095), (.150, .092, .150), .08); e('head', (.128, -.058, .055), (.096, .104, .130), .08)
c('head', (0, .060, .185), (0, -.006, .300), .062, .048, .06); e('head', (.112, -.052, .190), (.066, .038, .070), .045); e('head', (.042, -.080, .262), (.047, .042, .054), .026); b.slab('head', h(0, -.008, .328), h(0, -.036, .336), .042 * H, .018 * H, unit(V(0, .5, 1)), .55, .014 * H); e('head', (0, -.076, .286), (.026, .034, .036), .020); e('head', (.070, -.068, .190), (.046, .044, .072), .035)
e('jaw', (0, -.142, .110), (.092, .048, .135), .06); e('jaw', (0, -.150, .242), (.046, .038, .056), .04); e('head', (.050, -.042, .235), (.026, .018, .040), .022)
AT, LK = (.112, .016, .226), unit(V(.46, .03, .88)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .030)), V(.102, .074, .044) * H, .040 * H, rot(0, 27, 8)); b.ell('head', h(*(a_ - LK * .058)), V(.092, .080, .066) * H, .012 * H, rot(0, 27, 0))
EYES['ink'] = [(-1.05, -.34), (-.64, .10), (-.06, .42), (.54, .55), (1.20, .60), (1.00, .08), (.50, -.36), (-.16, -.56), (-.76, -.56)]
_ep0 = hero.eye_paint
def eye_paint(x, y, shape, **k): q, g = _ep0(x, y, shape, **{**k, 'spark': 0.}); return alive(q, g, x, y, iris=k['iris'], pupil=(k['slit'], k['tall']), glow=.60, fibre=.9, edge=.10, glint=.45, calm=.1)
hero.eye_paint = eye_paint
K.look('ink', at=AT, look=tuple(LK), size=.092, top='#3f2fa6', low='#b7a4f8', tilt=6, lid=0, slit=.22, tall=.74, iris=(.05, -.04, .74), glow=.62, white='#1c1250', lash='#05040e', pupil='#05030f')
q_ = K.dec[0]; p_ = catmull([(x_, y_, 0) for x_, y_ in EYES['ink'][:5]], 9)[:, :2]; o_ = q_['o'] + (q_['u'] * (p_[:, :1] * 1.04) + q_['v'] * (p_[:, 1:] + .24)) * q_['z'] - q_['d'] * .003 * H
e('head', (.088, .084, .135), (.088, .048, .090), .07)
for i in range(7): b.cap('head', o_[i] - q_['d'] * .010 * H * max(0, i - 4), o_[i + 1] - q_['d'] * .010 * H * max(0, i - 3), .0085 * H * (1 - .16 * abs(i - 3)), .0085 * H * (1 - .16 * abs(i - 2)), .032 * H)
MX, MY = [0, .022, .046, .072, .098, .124, .16], [-.122, -.131, -.137, -.133, -.123, -.116, -.118]; lipy = lambda x_: np.interp(np.abs(x_), np.linspace(0, .16, 60), catmull(np.c_[MX, MY, np.zeros(7)], 60)[:, 1])
for x_ in np.linspace(.004, .074, 10): b.cut('jaw', h(x_, lipy(x_), .278), V(.0062, .0028, .110) * H, .006 * H, rot(0, 0, np.degrees(np.arctan2(lipy(x_ + .004) - lipy(max(x_ - .004, 0)), .008))))
K.my = lambda P: K.hc[1] + H * lipy(P[:, 0] / H); K.mz = (.17, .39)
b.cut('head', h(.025, -.032, .360), V(.011, .008, .014) * H, .006 * H, rot(0, 30, -24)); K.nos = []
ER = rot(-14, 28, -36); b.ell('head', h(.186, .186, -.040), V(.084, .118, .040) * H, .040, ER); b.cut('head', h(.200, .200, .004), V(.056, .088, .026) * H, .014, ER)   # rounded ears, set wide
K.freeze()
NL = catmull([K.nk[0] - V(0, .04, .12)] + K.nk + [K.hc], 80); BL = catmull([V(0, .90, .74), V(0, .90, .30), V(0, .90, -.30), V(0, .92, -.78)], 100); K.nline, K.bline = NL, BL
bs = lambda z: 'neck' if z > .80 else 'chest' if z > .32 else 'spine' if z > -.40 else 'hips'
RO = []   # rosettes in three calm rows, largest on the shoulder; before the drips grow
for a, ts, r0_ in ((.70, (.04, .22, .40, .58, .76, .94), .052), (1.42, (.13, .31, .49, .67, .85), .058)):
    for i, t in enumerate(ts): p, T, n = K.aim(BL, t, a, .8); RO.append((p, -T, n, r0_ * (1.12 - .35 * t), 1. - .30 * t))
for t, a, r in ((.62, .75, .030), (.60, 1.5, .032)): p, T, n = K.aim(NL, t, a, .6); RO.append((p, -T, n, r, .7))
for o, r in ((lerp(r0, r1, .74), .046), (lerp(r1, r2, .25), .032), (lerp(f0, f1, .78), .040), (lerp(f1, f2, .28), .030)): p, n = K.hit(o, V(1, 0, 0), .4); RO.append((p, V(0, -1, -.3), n, r, .6))
for i, t in enumerate(np.linspace(.12, .60, 5)): j = int(t * 43); p, n = K.hit(TL[j], V(1, .25, 0), .3); RO.append((p, unit(TL[min(43, j + 2)] - TL[j - 2]), n, .036 - .002 * i, .75 - .1 * i))
# ============================================================ the drips: the back lets go of its ink, upwards
R = np.random.default_rng(12)
for q, a in dict(drop=dict(c=['#1a1550', '#0c0a24', '#2c2478', '#7a64e6'], rim=None), whisk=dict(c=['#3a2f8a', '#c9bcff']), leafd=dict(c=['#0c0a26', '#1c1656', '#3a2c9a'], rim='#7f68ea', rib='#5a48cc', glow=.08), leafl=dict(c=['#2a1f7a', '#6a52d8', '#b9a6ff'], rim='#e4dcff', rib='#d8ccff', glow=.25), claw=dict(c=['#5a4aa8', '#e6deff'])).items(): K.pal(q, **a)
K.pal('earin', ['#2a1f70', '#7a64e0']); K.pal('earout', ['#0c0b22', '#1a1648'])
TH = []; nt = 19
for i in range(4): b.bone(f'veil{i}', 'chest' if i < 1 else 'spine' if i < 3 else 'hips', V(0, 1.02, .55 - .42 * i))
vb = lambda z: f'veil{int(np.clip((.76 - z) / .42, 0, 3))}'
for i, t in enumerate(np.linspace(.0, 1., nt)):   # one ordered row: the threads grow to the middle of the back and shrink again
    x = (.0, .22, -.22)[i % 3]; p, T, n = K.aim(BL, t, abs(x), .6); p = p * V(np.sign(x) if x else 1, 1, 1); L_ = .24 + .80 * np.sin(np.pi * np.clip(.08 + .84 * t, 0, 1)) ** 1.6 * (1. if i % 2 == 0 else .72); bn = bs(p[2])
    for j, (k, l, w) in enumerate(((0., 1., .0125), (.034, .72, .0065))):
        wv = .022 * np.sin(i * 1.3 + j * 2.); p = p + V(0, 0, -k); P = [p - n * .020] + [p + V(k * a_ * 1.5 + wv * np.sin(3.1 * a_), y_ * L_ * l, -z_ * L_ * l - k * a_) for a_, y_, z_ in ((.2, .20, .10), (.45, .45, .30), (.72, .68, .62), (1., .84, 1.08))]
        P0 = P if j == 0 else P0; n0 = len(ST); stroke(P, w, (1, 0, .3), [bn, vb(p[2])], prof=([0, .1, .4, .8, 1], [1., .8, .55, .30, .10]), cross=.9, kind=(i + j) % 4, m=24); TH += ST[n0:]; del ST[n0:]
    if i in (2, 5, 8, 10, 13, 16): d = unit(P0[-1] - P0[-2]); e_ = P0[-1]; K.leaf(e_ - d * .02, d, unit(V(1, .5 * np.sin(i), .3)), .165 + .045 * np.sin(i * 2.), .036, 'leafl' if i % 2 else 'leafd', vb(p[2]), 'leaf', .12, .10, .25, mirror=False, m=10)
K.claw(.95)
# ============================================================ strokes of the brush
tn = [f'tail{i}' for i in range(5)]; end = [TAIL[4], TAIL[5]]
def over(dy, dz, l, w, x=0., k=None, s0=24):   # the great stroke: up, forward over the back
    P = [V(*TL[s0]), V(*TL[30]), V(*TL[36]) + V(x * .2, 0, 0), V(x * .6, 1.66 + dy * .4, -2.30 + dz * .3), V(x, 2.00 + dy, -2.02 + dz * .6), V(x, 2.20 + dy, -1.56 + dz), V(x, 2.20 + dy * 1.2, -1.04 + dz), V(x, 2.04 + dy * 1.6, -.56 + dz)]; C = line(P, 90); stroke(C[:int(90 * l)], w, (1, .0, .0), ['tail2', 'tail3', 'tail4', 'tail4'], prof=([0, .16, .36, .62, .88, 1], [.30, .36, .80, 1., .80, .42]), kind=k, along=True, cross=.42)
over(.0, .0, 1., .205, 0, 0); over(.25, .10, .86, .052, .07, 1, 28); over(-.24, .02, .74, .048, -.06, 2, 28)
# ============================================================ paint
flow = [([(.10, .080, .14), (.150, .115, .0), (.150, .10, -.16)], .012)]
def ink(A, N, q, P):   # brush marks in the coat: long streaks along the body, a shade lighter, never spots
    s = noise3(np.stack([A[:, 0] * 26., A[:, 1] * 30. + 1.5 * np.sin(A[:, 2] * 3.), A[:, 2] * 2.2], 1), 1., 3); return smooth(.48, .70, s) * .75 * smooth(-.6, .3, N[:, 1]), '#28244e', 0.
VW = unit(V(.88, .10, .47)); top = lambda A, N, q, P: (np.clip(smooth(.62, .12, np.abs((N * np.c_[np.sign(P[:, 0]), np.ones((len(P), 2))]) @ VW)) * smooth(-.5, .3, N[:, 1]) * .62 + smooth(.5, 1., N[:, 1]) * .20, 0, 1), '#4d4498', .03)
drip = lambda A, N, q, P: (smooth(1.03, 1.30, P[:, 1]) * (q[:, 2] < -.35) * (P[:, 2] > -1.) * .7, '#0d0b22', .0)
feet = lambda A, N, q, P: (smooth(.34, .06, P[:, 1]) * .8, '#07061a', 0.)
mask = lambda A, N, q, P: (smooth(.09, .0, np.abs(q[:, 0])) * smooth(.02, .20, q[:, 2]) * smooth(.0, .6, N[:, 1]) * .45, '#3f3878', .0)
muz = lambda A, N, q, P: (smooth(.0, -.05, q[:, 1]) * smooth(.16, .34, q[:, 2]) * .5, '#3a3468', .0)
def nose(A, N, q, P): x, y = np.abs(q[:, 0]), q[:, 1]; w = np.interp(y, [-.062, -.050, -.040, -.022, -.012, -.004], [.003, .006, .020, .042, .040, .0]); return smooth(.004, -.004, x - w) * smooth(.300, .310, q[:, 2]) * (y < -.004), '#5b4d9c', .0
lips = lambda A, N, q, P: (smooth(.0070, .0028, np.abs(P[:, 1] - K.my(P)) / H) * smooth(.17, .21, q[:, 2]) * .9, '#04030c', 0.)
tear = K.m_line('#a894ff', [lerp((K.hit(h(.02, y, z), V(1, 0, .0), .4)[0] - K.hc) / H, 0, 0) for y, z in ((.062, .170), (.082, .10), (.088, .03), (.072, -.05), (.040, -.13))], .0095, .45, head=True)
def moon(A, N, q, P): x, y = q[:, 0], q[:, 1] - .140; r = np.maximum(np.hypot(x, y) - .027, .024 - np.hypot(x, y - .012)); return smooth(.003, -.003, r) * (q[:, 2] > .05), '#efe8ff', .9
K.coat('#17152f', '#0e0d1f', '#080710', 'fur', .040, .55, tone=.55, bellyw=.35, nose=None, mouthc='#05030e', rough=.6, marks=[ink, top, feet, mask, muz, drip] + rosettes(RO) + [moon, nose, lips])
skin0 = K._skin
def skin1(P, N): q0, hm, ro, em = skin0(P, N); s = noise3(np.stack([P[:, 0] * 90., P[:, 1] * 90., P[:, 2] * 14.], 1), 1., 3) - .5; return q0 * (1 + .75 * s * (em.max(1) < .2))[:, None], hm + .0030 * s, np.full(len(P), .60), em
K._skin = skin1
dk.ready()
# ============================================================ the stalk: shoulders high, head low and turned to us, one paw reaching
K.pose = dict(spine=[.0, -.05, 0], chest=[.07, -.04, 0], neck=[.16, .24, 0], head=[-.08, .42, .07])
plant('f', 'R', -.16, -.02, LOW); plant('f', 'L', .43, .03, LOW); plant('b', 'R', .20, .02, LOW); plant('b', 'L', -.14, -.02, LOW, .25)
K.pose.update(tail0=[0, .06, 0], tail1=[0, .06, 0], tail2=[0, .04, 0])
for sd in 'RL':   # threads leave the elbow, the thigh and the heel as well, all blown the same way
    m_ = V(1 if sd == 'R' else -1, 1, 1)
    for bn, nx, off, n_, l0, rise in (('fb', 'fb', (.0, .10, -.015), 4, .50, .24), ('ba', 'bb', (-.01, .20, -.10), 6, .78, .34), ('bb', 'bc', (.0, .06, -.02), 3, .36, .20)):
        o_ = dk.world(nx + sd)[1]; n0 = len(ST)
        for i in range(n_): u = i / max(1, n_ - 1) - .5; l = l0 * (1 - .45 * abs(u) - .20 * u); q = V(*off) + V(-.02 + .02 * (i % 2), -.16 * u, .02 * u); P = [q, q + V(.030, -.02 - .02 * u, -.22 * l), q + V(.045 + .02 * u, .02 * l - .02 * u, -.52 * l), q + V(.03, rise * .5 * l, -.80 * l), q + V(.01, rise * 1.2 * l, -1.05 * l)]; stroke([rest(bn + sd, o_ + v * m_) for v in P], .013 if i % 2 == 0 else .008, tuple(dk.world(bn + sd)[0].T @ (V(1, .3, 0) * m_)), bn + sd, prof=([0, .1, .4, .8, 1], [1., .9, .7, .35, .10]), cross=.9, kind=i % 4, m=24)
        TH += ST[n0:]; del ST[n0:]
extras([strokes(lst=TH, thread=True, main='#141230', rim='#5a49b8', hot='#c4b4ff', glow=.30, name='threads', seed=5.), strokes(broad=(3., 1., 1., 1.4), dry=.50)])
from wonder import wonder
wonder(K, flow=['leafd'], trace='shadow', heart=(0, .95, .5), pulse=1.2, power='chest', reach=.5)
if __name__ == '__main__': K.save(res=.0066, tris=80000)
