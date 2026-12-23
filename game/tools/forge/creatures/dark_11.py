"""DARK 11. INKTHERA, the Night Between the Leaves. 2.8 m.
ONE IDEA: a panther poured out of wet ink by one stroke of a brush: the outline of its back comes loose, streams backwards and up in long threads and thins out to nothing; a few end as a leaf.
Power: the rosettes, small eclipses with a broken crown of violet light; they light up from the shoulder backwards and slide off its coat, Moonlit Rings and The Rest of the Song.
WHAT CANNOT BE: ink that falls up. The tail is no tail but the end of the brush stroke, drier and drier until only the hairs of the brush are left.
Everything is model on bones of its own (tail, veil0 to 3); nothing lies on the ground.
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
TAIL = [(0, .93, -.86), (0, .81, -1.08), (0, .70, -1.36), (0, .74, -1.63), (0, .97, -1.83), (0, 1.27, -1.88)]
K.body(S=S, L=L, H=H, limb=1.22, paw=1.78, wide=1.04, deep=.80, waist=.84, stance=1.02, neck=[(0, .92, .68), (0, 1.00, .88), (0, 1.09, 1.02)], head=(0, 1.150, 1.225), nr=(.165, .150, .140), tail=TAIL, tr=(.07,) * 6)
TL, tb = smooth_tail(TAIL, (.078, .064, .058, .060, .062, .010), root=((0, .93, -.70), .095))
h = K.h; f0, f1, f2, f3 = K.fr; r0, r1, r2, r3 = K.bk; E_ = lambda bn, q, r, k, R=None: b.ell(bn, V(*q), list(r), k, R)
# ============================================================ a cat's body: rolling shoulder blades, long back, tucked waist, great soft thigh
b.p = [q for q in b.p if not (q[0] == 1 and q[1] in ('chest', 'faR', 'baR'))]   # no ball of a breast: a deep narrow keel and one long shoulder blade
E_('chest', (0, .835, .42), (.138, .205, .34), .10, rot(-7)); E_('chest', (0, .840, .72), (.112, .165, .175), .12, rot(-20)); E_('spine', (0, .870, .02), (.122, .125, .40), .12); E_('hips', (0, .915, -.68), (.128, .140, .22), .10); E_('hips', (.055, .955, -.62), (.080, .100, .210), .09)
b.slab('chest', V(.070, 1.050, .44), V(.128, .790, .72), .070, .080, unit(V(1, .1, 0)), .55, .07)
E_('faR', lerp(f0, f1, .42) + V(.012, 0, -.004), (.054, .175, .078), .10, rot(-32, 0, 4)); E_('fbR', lerp(f1, f2, .26) + V(.008, 0, .006), (.054, .145, .070), .05, rot(-10)); b.cap('faR', lerp(f0, f1, .25), f1, .088, .072, .07); b.cap('fbR', f1, f2, .074, .064, .09); b.cap('fcR', f2, lerp(f2, f3, .7), .064, .070, .08)   # a panther's foreleg: one thick soft column, no knots
E_('baR', lerp(r0, r1, .46) + V(.008, .02, -.006), (.080, .245, .138), .12, rot(-24, 0, 6)); E_('bbR', lerp(r1, r2, .24) + V(.004, 0, -.016), (.048, .120, .068), .04, rot(42)); b.cap('bbR', r1, r2, .084, .058, .09); b.cap('bcR', r2, lerp(r2, r3, .8), .058, .064, .08)
# ============================================================ head: low and broad, big calm eyes, cheeks drawn out into three strokes of ink
e, c = K._e, K._c; Z = .362; K.nz = Z
e('head', (0, .030, -.040), (.206, .160, .238), .06); e('head', (0, .088, .090), (.148, .080, .150), .07); b.slab('head', h(0, .082, .165), h(0, .004, .306), .052 * H, .040 * H, unit(V(0, 1, .45)), .50, .028 * H); e('head', (.140, -.034, .128), (.056, .030, .088), .030); e('head', (.104, .092, .172), (.074, .024, .052), .030); c('jaw', (.118, -.112, .0), (.034, -.126, .190), .046, .026, .045); e('head', (.128, -.058, .055), (.096, .104, .130), .08)
c('head', (0, .060, .185), (0, -.006, .300), .062, .048, .06); e('head', (.112, -.052, .190), (.066, .038, .070), .045); e('head', (.036, -.080, .266), (.039, .035, .048), .012); e('head', (0, -.018, .322), (.033, .021, .024), .016); e('head', (0, -.070, .280), (.022, .026, .032), .016); e('head', (.062, -.062, .190), (.040, .034, .066), .035)
e('jaw', (0, -.134, .100), (.090, .040, .125), .06); e('jaw', (0, -.122, .204), (.028, .014, .036), .040); b.cut('head', h(0, -.090, .322), V(.0040, .034, .020) * H, .008 * H); e('head', (.050, -.042, .235), (.026, .018, .040), .022)
AT, LK = (.112, .016, .226), unit(V(.46, .03, .88)); a_ = np.array(AT)
b.cut('head', h(*(a_ + LK * .030)), V(.102, .074, .044) * H, .040 * H, rot(0, 27, 8)); b.ell('head', h(*(a_ - LK * .064)), V(.092, .080, .066) * H, .012 * H, rot(0, 27, 0))
EYES['ink'] = [(-1.10, -.36), (-.66, .10), (-.08, .38), (.52, .48), (1.12, .44), (.98, .02), (.50, -.40), (-.12, -.58), (-.74, -.56)]
_ep0 = hero.eye_paint
def eye_paint(x, y, shape, **k): q, g = _ep0(x, y, shape, **{**k, 'spark': 0., 'edge': .05}); return alive(q, g, x, y, iris=k['iris'], pupil=(k['slit'], k['tall']), glow=.46, fibre=1.2, edge=.05, glint=.55, calm=.0)
hero.eye_paint = eye_paint
K.look('ink', at=AT, look=tuple(LK), size=.092, top='#241866', low='#a792ee', tilt=8, lid=0, slit=.15, tall=.70, iris=(.02, -.05, .66), glow=.42, white='#0b0722', lash='#05040e', pupil='#05030f')
q_ = K.dec[0]; p_ = catmull([(x_, y_, 0) for x_, y_ in EYES['ink'][:5]], 9)[:, :2]; o_ = q_['o'] + (q_['u'] * (p_[:, :1] * 1.04) + q_['v'] * (p_[:, 1:] + .36)) * q_['z'] - q_['d'] * .003 * H
e('head', (.088, .084, .135), (.088, .048, .090), .07)
for i in range(7): b.cap('head', o_[i] - q_['d'] * .010 * H * max(0, i - 4), o_[i + 1] - q_['d'] * .010 * H * max(0, i - 3), .0125 * H * (1 - .13 * abs(i - 3)), .0125 * H * (1 - .13 * abs(i - 2)), .034 * H)
MX, MY = [0, .022, .046, .072, .098, .124, .16], [-.122, -.131, -.137, -.133, -.123, -.116, -.118]; lipy = lambda x_: np.interp(np.abs(x_), np.linspace(0, .16, 60), catmull(np.c_[MX, MY, np.zeros(7)], 60)[:, 1])
K.my = lambda P: K.hc[1] + H * lipy(P[:, 0] / H); K.mz = (9., 9.1)
b.cut('head', h(.022, -.030, .346), V(.010, .007, .014) * H, .006 * H, rot(0, 30, -24)); K.nos = []
ER = rot(-14, 28, -36); b.ell('head', h(.150, .120, -.035), V(.064, .050, .040) * H, .040, ER)   # rounded ears, set wide
K.freeze()
NL = catmull([K.nk[0] - V(0, .04, .12)] + K.nk + [K.hc], 80); BL = catmull([V(0, .90, .74), V(0, .90, .30), V(0, .90, -.30), V(0, .92, -.78)], 100); K.nline, K.bline = NL, BL
bs = lambda z: 'neck' if z > .80 else 'chest' if z > .32 else 'spine' if z > -.40 else 'hips'
RO = []   # rosettes in three calm rows, largest on the shoulder; before the drips grow
for t, a, r, k in ((.20, .80, .074, 1.), (.40, .70, .060, .26), (.60, .80, .070, .34), (.80, .72, .056, .22), (.11, 1.38, .060, .34), (.31, 1.44, .084, .34), (.50, 1.36, .088, 1.), (.70, 1.42, .070, .28), (.87, 1.25, .060, .60), (.42, 1.95, .050, .20)): p, T, n = K.aim(BL, t, a, .8); RO.append((p, -T, n, r, k))
for o, r, k in ((lerp(r0, r1, .62), .056, .30), (lerp(r0, r1, .98), .040, .20), (lerp(f0, f1, .72), .046, .55), (lerp(f1, f2, .12), .034, .20)): p, n = K.hit(o, V(1, 0, 0), .4); RO.append((p, V(0, -1, -.3), n, r, k))
for i, t in enumerate(np.linspace(.10, .55, 5)): j = int(t * 43); p, n = K.hit(TL[j], V(1, .25 * (-1) ** i, 0), .3); RO.append((p, unit(TL[min(43, j + 2)] - TL[j - 2]), n, .040 - .003 * i, .5 - .08 * i))
# ============================================================ the drips: the back lets go of its ink, upwards
R = np.random.default_rng(12)
for q, a in dict(drop=dict(c=['#1a1550', '#0c0a24', '#2c2478', '#7a64e6'], rim=None), whisk=dict(c=['#3a2f8a', '#c9bcff']), leafd=dict(c=['#0c0a26', '#1c1656', '#3a2c9a'], rim='#7f68ea', rib='#5a48cc', glow=.08), leafl=dict(c=['#2a1f7a', '#6a52d8', '#b9a6ff'], rim='#e4dcff', rib='#d8ccff', glow=.25), claw=dict(c=['#5a4aa8', '#e6deff'])).items(): K.pal(q, **a)
K.pal('earin', ['#120e26', '#33275c', '#1c1738'], rim='#51469a', rimw=.07, rough=.9); K.pal('earout', ['#0b0a16', '#100e20'], rough=.9)
TH = []
for i in range(4): b.bone(f'veil{i}', 'chest' if i < 1 else 'spine' if i < 3 else 'hips', V(0, 1.02, .55 - .42 * i))
vb = lambda z: f'veil{int(np.clip((.76 - z) / .42, 0, 3))}'
for g, (z0, z1, n_, L0, up) in enumerate(((.62, .24, 11, 1.10, .42), (.10, -.24, 8, .86, .38), (-.42, -.68, 6, .60, .38))):   # three groups: the withers, the back, the loins. Each leaves along the back, as if the outline itself came off, and only then rises
    for i in range(n_):
        u = i / (n_ - 1); z_ = lerp(z0, z1, u) + R.uniform(-.02, .02); a = R.uniform(.0, .42); p, T, n = K.aim(BL, np.clip((.74 - z_) / 1.52, 0, 1), a, .6); sg = 1 if i % 2 else -1; p = p * V(sg, 1, 1); n = n * V(sg, 1, 1)
        L_ = L0 * (1 - .50 * u) * R.uniform(.72, 1.08); rise = up * (1.05 - .55 * u) * R.uniform(.85, 1.15); wv = R.uniform(-.05, .05) * L_; bn = [bs(p[2]), vb(p[2])]; P = [p - n * .022 + V(0, 0, .10), p - n * .004 + V(0, 0, -.02)] + [p + V(sg * .05 * a_ + wv * np.sin(4. * a_), rise * L_ * a_ ** 1.7 + .012 + wv * .5 * np.sin(6. * a_), -L_ * (a_ - .16 * a_ ** 3)) for a_ in (.22, .45, .70, 1.)]
        n0 = len(ST); stroke(P, .034 * (1 - .45 * u) * R.uniform(.7, 1.1), (1, 0, .3), bn, prof=([0, .12, .35, .7, 1], [.55, 1., .62, .24, .07]), cross=.8, kind=i % 4, m=34); TH += ST[n0:]; del ST[n0:]
        if (g, i) in ((0, 0), (0, 3), (1, 1), (2, 1)): d = unit(P[-1] - P[-2]); K.leaf(P[-1] - d * .03, d, unit(V(1, .5 * np.sin(i), .3)), .135 + .02 * i, .030, 'leafl' if i % 2 else 'leafd', bn[1], 'leaf', .12, .10, .25, mirror=False, m=10)
# short fur where a cat has it longer: cheeks, throat, breast, belly, elbow and thigh
HF = []
def fur(q, n, d, L_, w, bone, mirror=True):
    d = unit(V(*d) - n * (V(*d) @ n) * .8); n0 = len(ST); stroke([q - n * .012, q + d * L_ * .4 + n * .010, q + d * L_ + n * .012], w, n, bone, mirror, prof=([0, .2, .5, 1], [.8, 1., .9, .5]), cross=0., m=8, cup=.1, kind=int(R.integers(4))); HF.extend(ST[n0:]); del ST[n0:]
HD = []
def velvet(q, n, d, L_, w, bone, mirror=True):   # a soft lock: begins as nothing in the skin and ends as nothing in the air
    d = V(*d); d = unit(d - n * (d @ n)); n0 = len(ST); stroke([q - n * .003, q + d * L_ * .4 + n * (.004 + .05 * L_), q + d * L_ + n * (.003 + .10 * L_)], w, n, bone, mirror, prof=([0, .3, .6, 1], [.8, 1., .90, .45]), cross=0., m=6, cup=.1, nc=3, kind=int(R.integers(4))); HD.extend(ST[n0:]); del ST[n0:]
eq = K.dec[0]; ec = eq['o']; uh = lambda q: (q - K.hc) / H
for i in range(1150):   # very short on the bridge of the nose, longer and longer towards the neck: no edge anywhere
    z_ = 1 - 2 * (i + .5) / 1150; a = i * 2.39996; n0 = V(np.sqrt(1 - z_ * z_) * np.cos(a), np.sqrt(1 - z_ * z_) * np.sin(a), z_)
    if n0[0] < -.004: continue
    q, n = K.hit(h(0, -.01, .05), n0, .42); u = uh(q); dd = q - ec; ex, ey = dd @ eq['u'] / eq['z'], dd @ eq['v'] / eq['z']
    if (abs(ex) < 1.30 and -.78 < ey < .72 and u[2] > .05) or (u[2] > .235 and u[1] < .01) or (np.hypot(u[0] / .036, (u[1] - .130) / .046) < 1 and u[2] > 0) or u[2] < -.27 or (n[1] < -.35 and u[2] > .02): continue
    g = np.linalg.norm(u - V(0, -.03, .33)); velvet(q, n, (u - V(0, -.02, .36)) * V(.8, .8, 1) + V(0, -.05, -.25), (.038 + .125 * g ** 1.3) * R.uniform(.75, 1.25), .0125 + .016 * g, 'head', u[0] > .012)
for i, t in enumerate(np.linspace(.97, .0, 15)):
    for a in np.linspace(.0 if t > .35 else .9, 3.14, 13) - (.12 if i % 2 else 0):
        a = abs(a); q, T, n = K.aim(NL, t, a, .6)
        if q[1] < .68 or abs(q[0]) > .24: continue
        (velvet if t > .45 else fur)(q, n, -T + V(0, -.30 * (a > 1), 0), (.105 + .02 * (1 - t)) * R.uniform(.75, 1.25), .026, 'neck' if t > .3 else 'chest', a < 3.1)
EC, EW, EF, ES = dish((.140, .125, -.030), (.232, .325, -.075), .098, (.42, -.02, 1.), cup=.50, m=18, n=11, prof=([0, .15, .4, .68, .88, 1], [.62, .84, 1., .90, .58, .0]))
eu = unit(EC[-1] - EC[0])
for x in np.linspace(-.75, .75, 9):   # a tuft inside, and soft hair over the rim
    velvet(EC[2] + ES * EW[2] * x - EF * .30 * EW[2] * (1 - x * x), EF, eu + ES * (-x * .25) + EF * .35, .125 * R.uniform(.7, 1.2) * (1.2 - .5 * abs(x)), .011, 'head')
for sg in (-1, 1):
    for j in range(1, 17): o = EC[j] + ES * EW[j] * sg * .97 + EF * EW[j] * .17; velvet(o - ES * sg * .006, EF, ES * sg * .5 + eu * 1.0 - EF * .25, .026 * R.uniform(.7, 1.3), .010, 'head')
for j in range(1, 15, 2):
    for x in np.linspace(-.8, .8, 5): velvet(EC[j] + ES * EW[j] * x + EF * (.20 * EW[j] - .58 * EW[j] * (1 - x * x) - .012 * H), -EF, eu, .06, .014, 'head')
# the wet rim of the lids and the whiskers
K.pal('lid', ['#2c2650', '#383062', '#2c2650'], rough=.22); K.pal('white', ['#8a80c0', '#d9d4f2', '#f2f0ff'], glow=.05, rough=.5)
OL = catmull([(x, y, 0) for x, y in EYES['ink'] + EYES['ink'][:1]], 40)[:, :2] * 1.03; RIM = []
for x, y in OL: p_0 = ec + (eq['u'] * x + eq['v'] * y) * eq['z']; RIM.append(K.hit(p_0 - eq['d'] * .05 * H, eq['d'], .09 * H)[0])
K.hard2(RIM, [.0046 * H] * len(RIM), 'lid', 'head', n=70, seg=8)
for i, (x, y) in enumerate(((.050, -.074), (.066, -.070), (.054, -.090), (.069, -.088), (.062, -.104))):
    q, n = K.hit(h(x, y, .16), V(.25, 0, 1), .22); l = (.24, .28, .30, .26, .20)[i]; up = (.10, .03, -.05, -.10, -.18)[i]; K.hard2([q - n * .004, q + V(.35, up * .5, .10) * l, q + V(.72, up * .9 - .02, -.02) * l, q + V(1.02, up - .10, -.26) * l], [.0013, .0011, .0008, .0002], 'white', 'head', n=16, seg=6)
for i, t in enumerate(np.linspace(.02, .98, 15)):   # breast and belly
    for a in (2.55, 2.85, 3.14):
        q, T, n = K.aim(BL, t, a - (.12 if i % 2 and a < 3 else 0), .8)
        if q[1] < .60 or abs(q[0]) > .12: continue
        fur(q, n, T * np.sign(T @ V(0, 0, -1)) + V(0, -.45, 0), .12 * R.uniform(.8, 1.2), .026, bs(q[2]), a < 3.1)
for bn, o0, o1, m_ in (('faR', lerp(f0, f1, .55), f1, 4), ('fbR', f1, lerp(f1, f2, .5), 4), ('baR', lerp(r0, r1, .45), r1, 6), ('bbR', lerp(r1, r2, .1), r2, 5)):
    for u in np.linspace(0, 1, m_):
        for x in (-.45, 0, .45):
            q, n = K.hit(lerp(o0, o1, u), V(x, 0, -1), .16)
            if np.linalg.norm(q - lerp(o0, o1, u)) > (.15 if bn == 'baR' else .115): continue
            fur(q, n, V(0, -1, -.45), .10 * R.uniform(.8, 1.2), .024, bn)
K.claw(.95)
# ============================================================ strokes of the brush
tn = [f'tail{i}' for i in range(5)]; end = [TAIL[4], TAIL[5]]
def over(dy, dz, l, w, x=0., k=None, s0=24):   # the great stroke: up, forward over the back
    P = [V(*TL[s0]), V(*TL[30]), V(*TL[36]) + V(x * .2, 0, 0), V(x * .6, 1.42 + dy * .4, -1.82 + dz * .3), V(x, 1.66 + dy, -1.58 + dz * .6), V(x, 1.80 + dy, -1.16 + dz), V(x, 1.80 + dy * 1.2, -.66 + dz), V(x, 1.68 + dy * 1.6, -.18 + dz)]; C = line(P, 90); stroke(C[:int(90 * l)], w, (1, .0, .0), ['tail2', 'tail3', 'tail4', 'tail4'], prof=([0, .16, .36, .62, .88, 1], [.30, .36, .80, 1., .80, .42]), kind=k, along=True, cross=.42)
over(.0, .0, 1., .205, 0, 0); over(.25, .10, .86, .052, .07, 1, 28); over(-.24, .02, .74, .048, -.06, 2, 28)
# ============================================================ paint
flow = [([(.10, .080, .14), (.150, .115, .0), (.150, .10, -.16)], .012)]
def ink(A, N, q, P):   # brush marks in the coat: long streaks along the body, a shade lighter, never spots
    s = noise3(np.stack([A[:, 0] * 26., A[:, 1] * 30. + 1.5 * np.sin(A[:, 2] * 3.), A[:, 2] * 2.2], 1), 1., 3); return smooth(.48, .70, s) * .75 * smooth(-.6, .3, N[:, 1]), '#1a1830', 0.
VW = unit(V(.88, .10, .47)); top = lambda A, N, q, P: ((1 - (np.linalg.norm(q, axis=1) < .42) * (np.abs(q[:, 0]) < .1)) * np.clip(smooth(.62, .12, np.abs((N * np.c_[np.sign(P[:, 0]), np.ones((len(P), 2))]) @ VW)) * smooth(-.5, .3, N[:, 1]) * .58 + smooth(.5, 1., N[:, 1]) * .20, 0, 1), '#352f66', .0)
drip = lambda A, N, q, P: (smooth(1.03, 1.30, P[:, 1]) * (q[:, 2] < -.35) * (P[:, 2] > -1.) * .7, '#0d0b22', .0)
legrim = lambda A, N, q, P: (smooth(.60, .10, np.abs((N * np.c_[np.sign(P[:, 0]), np.ones((len(P), 2))]) @ VW)) * smooth(.86, .66, P[:, 1]) * .75, '#4f4596', .02)
headrim = lambda A, N, q, P: (np.clip(smooth(.55, .08, np.abs((N * np.c_[np.sign(P[:, 0]), np.ones((len(P), 2))]) @ VW)) * .55, 0, 1) * smooth(.06, .10, np.abs(q[:, 0])) * (np.linalg.norm(q, axis=1) < .42), '#4a4290', .02)
feet = lambda A, N, q, P: (smooth(.34, .06, P[:, 1]) * .45, '#07061a', 0.)
mask = lambda A, N, q, P: (smooth(.09, .0, np.abs(q[:, 0])) * smooth(.02, .20, q[:, 2]) * smooth(.0, .6, N[:, 1]) * smooth(.09, .05, q[:, 1]) * .30, '#2b2748', .0)
muz = lambda A, N, q, P: (smooth(.0, -.05, q[:, 1]) * smooth(.16, .34, q[:, 2]) * .45, '#262340', .0)
def nose(A, N, q, P): x, y = np.abs(q[:, 0]), q[:, 1]; w = np.interp(y, [-.062, -.050, -.040, -.022, -.012, -.004], [.003, .005, .016, .031, .031, .0]); return smooth(.004, -.004, x - w) * smooth(.292, .302, q[:, 2]) * (y < -.002), '#4a3f86', .0
def lips(A, N, q, P):   # the cat's mouth: a fine line down from the nose, two soft arcs under the whisker pads
    x = np.abs(q[:, 0]); w = np.interp(x, [0, .07, .112, .120], [.0042, .0040, .0016, 0.]); k = smooth(1.3, .7, np.abs(P[:, 1] - K.my(P)) / H / np.maximum(w, 1e-5)) * (w > 0); ph = smooth(.0040, .0018, x) * (q[:, 1] < -.055) * (q[:, 1] > -.122); return np.maximum(k, ph) * smooth(.12, .16, q[:, 2]), '#030208', 0.
def dots(A, N, q, P):   # where the whiskers would be
    x, y = np.abs(q[:, 0]), q[:, 1]; k = np.zeros(len(x))
    for a, c_ in ((.050, -.074), (.066, -.070), (.081, -.068), (.052, -.092), (.069, -.090), (.084, -.086), (.060, -.108), (.076, -.105)): k = np.maximum(k, smooth(.0036, .0020, np.hypot(x - a, y - c_)))
    return k * (q[:, 2] > .2), '#8f7ee0', .12
tear = K.m_line('#a894ff', [lerp((K.hit(h(.02, y, z), V(1, 0, .0), .4)[0] - K.hc) / H, 0, 0) for y, z in ((.062, .170), (.082, .10), (.088, .03), (.072, -.05), (.040, -.13))], .0095, .45, head=True)
def moon(A, N, q, P): x, y = q[:, 0], q[:, 1] - .140; r = np.maximum(np.hypot(x, y) - .027, .024 - np.hypot(x, y - .012)); return smooth(.003, -.003, r) * (q[:, 2] > .05), '#efe8ff', .9
K.coat('#0c0b16', '#08070f', '#040308', 'fur', .026, .7, tone=.45, bellyw=.35, nose=None, mouthc='#05030e', rough=.92, marks=[ink, top, feet, legrim, headrim, mask, muz, drip] + rosettes(RO) + [moon, nose, lips, dots])
skin0 = K._skin
def skin1(P, N):   # short strokes along the body, on the legs downwards; no shine
    q0, hm, ro, em = skin0(P, N); leg = smooth(.80, .62, P[:, 1])[:, None]; F1 = V(0, .15, -1); F = unit3(np.broadcast_to(F1, P.shape) * (1 - leg) + V(0, -1, -.15) * leg); F = unit3(F - N * (F * N).sum(1, keepdims=True) + 1e-6); al = [lerp(P[:, 2] * 1., P[:, 1], leg[:, 0])]; st = lambda f, g: noise3(np.c_[P[:, 0] * f, lerp(P[:, 1] * f, P[:, 1] * g, leg[:, 0]), lerp(P[:, 2] * g, P[:, 2] * f, leg[:, 0])], 1., 3) - .5
    s = .6 * st(120., 16.) + .5 * st(52., 7.); lit = em.max(1) < .15; q0 = q0 * (1 + 1.5 * s * lit)[:, None]; q0 = mix(q0, hexc('#2a2742'), smooth(.12, .34, s) * .34 * lit); return q0, hm + .0055 * s, np.full(len(P), .92), em
K._skin = skin1
dk.ready()
# ============================================================ the stalk: shoulders high, head low and turned to us, one paw reaching
K.pose = dict(spine=[.0, -.05, 0], chest=[.07, -.04, 0], neck=[.16, .24, 0], head=[-.08, .42, .07])
plant('f', 'R', -.16, -.02, LOW); plant('f', 'L', .43, .03, LOW); plant('b', 'R', .20, .02, LOW); plant('b', 'L', -.14, -.02, LOW, .25)
K.pose.update(tail0=[0, .06, 0], tail1=[0, .06, 0], tail2=[0, .04, 0])
extras([strokes(lst=TH, thread=True, main='#0b0a18', rim='#30266e', hot='#9a86f2', glow=.22, name='threads', seed=5.), strokes(lst=HD, fade=.35, edge=.06, deep='#08070f', main='#151329', rim='#2b2658', hot='#5a4f9c', glow=.02, dry=.10, name='velvet', seed=3.), strokes(lst=HF, edge=.15, root=.9, deep='#07060f', main='#131126', rim='#352e66', hot='#6d62ac', glow=.02, dry=.15, name='fur', seed=9.), strokes(broad=(3., 1., 1., 1.4), dry=.50)])
from wonder import wonder
wonder(K, flow=['leafd'], trace='shadow', heart=(0, .95, .5), pulse=1.2, power='chest', reach=.5)
if __name__ == '__main__': K.save(res=.0066, tris=52000)
