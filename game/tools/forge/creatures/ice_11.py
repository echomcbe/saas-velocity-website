"""ICE 11. PACHYRIME, the Crowned Winter.
ONE IDEA: the great frill is one northern year. Deep winter stands on its left as tall ice, thaw comes up green on its right, and between them, behind the horns, the sun rises.
Power: the sun behind the horns; it climbs only while the beast pushes, Push Back the Winter.
ANIMAL: pachyrhinosaurus. Low wide head, thick boss on the nose, frill like a wall, four pillars of legs.
MOTIF: the rising arc (frill, sun, back). FLOW: from the feet forward into the boss.
COLOUR: slate violet hide, ice blue winter, rose and gold dawn, mint thaw.
DIFFERS: wide wall in front, body low and pushing; the only one that is lopsided in colour; magic is time."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_11'); S = K.film; b = K.b; B = b.bone; tn = K.tint; rg = np.random.default_rng(11)
YEAR = ['#3a2f8e', '#4a66d0', '#7fc0f4', '#c9b4f4', '#ff9fb4', '#ffc27a', '#ffb0a0', '#bfe6c0', '#5fd6a8', '#2f9e78']      # left (winter) to right (thaw)
for i in range(10): tn(f'y{i}', [YEAR[i], '#f4fbff' if i < 4 else '#fff0d8' if i < 7 else '#e9ffd9'], glow=(.03, .28), rough=.35)
tn('horn', ['#39335c', '#6f6a9c', '#d9e6f8'], rings=6, rough=.5); tn('lid', ['#2f2c4a', '#565676', '#787a9a']); tn('claw', ['#4a4668', '#2c2844'])
H = 1.12; hc = V(0, .86, 1.22); K.H, K.hc, K.S, K.L = H, hc, 1.3, .8; h = K.h; K.nb = V(0, 1.06, .66); K.nk = [K.nb, hc]; K.tail = [V(0, 1.02, -.95), V(0, .8, -1.4)]
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, 1.10, -.55)); B('spine', 'hips', V(0, 1.12, 0)); B('chest', 'spine', V(0, 1.02, .40)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, .04, -.18)); B('jaw', 'head', h(0, -.10, .04)); [B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', V(0, 1.02 - .20 * i, -.95 - .32 * i)) for i in range(3)]
b.ell('hips', V(0, 1.12, -.52), [.46, .50, .56], .1); b.ell('spine', V(0, 1.12, -.02), [.50, .50, .60], .1); b.ell('chest', V(0, 1.00, .42), [.46, .46, .46], .1); b.cap('neck', V(0, 1.02, .60), h(0, .04, -.12), .36, .26, .1); b.cap('tail0', V(0, 1.02, -.90), V(0, .80, -1.28), .26, .16, .1); b.cap('tail1', V(0, .80, -1.28), V(0, .60, -1.62), .16, .08, .06); b.cap('tail2', V(0, .60, -1.62), V(0, .50, -1.95), .08, .02, .04)
K.limb('f', 'chest', [(.38, .90, .42), (.46, .52, .22), (.42, .12, .40)], [.22, .15, .125], 'flat', 1.25, 4, bulge=(1.15, 1.05)); K.limb('b', 'hips', [(.32, 1.00, -.55), (.42, .60, -.46), (.42, .14, -1.00)], [.29, .16, .125], 'flat', 1.25, 4, bulge=(1.2, 1.1))
e, cc = K._e, K._c; e('head', (0, .04, -.02), (.205, .180, .25), .07); cc('head', (0, .010, .10), (0, -.095, .38), .150, .100, .07); e('head', (.100, -.055, .03), (.095, .105, .13), .05); e('jaw', (0, -.200, .20), (.080, .050, .20), .04)
cc('head', (0, -.045, .40), (0, -.150, .545), .072, .050, .03); cc('head', (0, -.150, .545), (0, -.245, .560), .050, .012, .02); cc('jaw', (0, -.215, .36), (0, -.205, .470), .055, .022, .03)      # the parrot beak: a hooked upper blade over a small lower one
e('head', (0, .085, .245), (.125, .090, .150), .02); e('head', (0, .125, .13), (.105, .065, .09), .03); [e('head', (x, y, z), (.040, .034, .044), .015) for x, y, z in ((.07, .135, .30), (.10, .09, .20), (.04, .165, .20), (.085, .07, .34))]
cc('head', (.080, .115, .150), (.205, .080, .040), .042, .038, .035); cc('head', (.205, .080, .040), (.215, .010, -.02), .034, .030, .04); cc('head', (.120, -.080, .20), (.190, -.050, .06), .030, .034, .04)
b.ell('head', h(.088, -.050, .400), V(.024, .030, .034) * H, .012, None, -1); [b.cut('head', h(.150, -.05 - .045 * i, .01 - .03 * i), np.array([.09, .0050, .08]) * H, .010 * H, rot(20, 30, 0)) for i in range(3)]; b.cut('jaw', h(0, -.165, .32), np.array([.12, .0045, .21]) * H, .008, rot(9))
orb(K, (.180, .020, .110), (.88, .02, .48), .0460, ['#fff0b0', '#ffb04a', '#c0506a', '#3a2560'], pupil=.42)
# the old skin: pebble scales over the head, frosted on the crown, larger ones scattered over shoulders and thighs, a row of horn knobs under the eye
tn('peb', ['#2c2a4c', '#4d4c78', '#7f7fae', '#a9a8d0'], rough=.6); tn('pebf', ['#5f86c4', '#a4c8ee', '#e4f2ff', '#ffffff'], rough=.5); tn('knob', ['#4a4470', '#8a86b8', '#dfe9fa'], rough=.5)
for k in range(25):
    z = lerp(.36, -.16, k / 24.); c_ = h(0, lerp(-.10, .02, k / 24.), z); n_ = int(lerp(11, 21, k / 24.))
    for i in range(n_):
        a = lerp(.05, 2.45, (i + .5 * (k % 2)) / n_); p, n = K.rays(c_, V(np.sin(a), np.cos(a), 0), .6); p, n = p[0], n[0]; q = (p - hc) / H
        if np.linalg.norm(q - V(.180, .020, .110)) < .086 or np.linalg.norm(q - V(.088, -.050, .400)) < .045 or np.linalg.norm(q - V(.120, .150, .05)) < .055 or (q[1] < -.13 and q[2] > .18): continue
        K.hug(p, V(.10, .02, -1), n, lerp(.030, .054, k / 24.) * rg.uniform(.85, 1.2), lerp(.0145, .0235, k / 24.), 'pebf' if q[1] + .10 * rg.normal(0, .4) > .115 else 'peb', 'head', 'cov', .003, .005, .20, m=5, nx=5)
K.lay()
for i in range(6): t_ = i / 5.; p, n = K.rays(h(0, lerp(-.12, -.05, t_), lerp(.20, -.08, t_)), V(1, -.25 + .1 * t_, 0), .6); K.hard2([p[0] - n[0] * .02, p[0] + n[0] * .035 + V(0, -.01, -.02), p[0] + n[0] * lerp(.05, .12, t_) + V(0, -.03, -.05)], [.022, .019, .003], 'knob', 'head', n=8, seg=7)
for i in range(120):
    f_ = i % 2; c_ = V(.38, rg.uniform(.45, 1.15), .36) if f_ else V(.34, rg.uniform(.55, 1.25), -.55); a = rg.uniform(-.9, .9); p, n = K.rays(c_, V(1, .1, a), .6); K.hug(p[0], V(0, -1, -.3), n[0], rg.uniform(.05, .10), rg.uniform(.022, .038), 'peb' if i % 4 else 'pebf', ('faR' if p[0][1] < .80 else 'chest') if f_ else ('baR' if p[0][1] < .90 else 'hips'), 'cov', .004, .009, .22, m=5, nx=5)
K.lay()
# ================================================================ the frill: one year, from the left ear round to the right
FO = h(0, .06, -.14); FN = unit(V(0, .28, 1)); FU = unit(V(0, 1, -.28)); fr = lambda a, r: FO + (V(1, 0, 0) * np.sin(a) * 1.12 + FU * np.cos(a)) * r - FN * (.10 * (1 - (r / 1.05) ** 2) * 0 + .16 * smooth(.2, 1.1, r) - .05)
RIM = lambda a: .98 * (1 + .05 * np.cos(a * 2)) * lerp(.62, 1., smooth(2.1, 1.2, abs(a))); AM = 1.95
def yearpaint(t, x):
    u = np.clip(x * .5 + .5, 0, 1); q = nz(t, x, 3, 4, 2, 4) - .5; c = R3(YEAR, u + .07 * q); st = np.abs(((x * 11 + .4 * q) % 1) - .5) * 2; c = c * (.72 + .30 * smooth(.0, .5, st) + .25 * q)[..., None]; sun = np.exp(-((x / .22) ** 2 + ((t - .42) / .20) ** 2)); c = mix(c, hexc('#ffe9a8'), np.clip(1.1 * sun, 0, 1)); fr_ = np.abs(nz(t, x, 7, 9, 21, 4) - .5) * 2; c = mix(c, V(1, 1, 1), .55 * smooth(.10, .0, fr_) * smooth(.15, -.2, x)); c = mix(c, hexc('#e9ffd0'), .45 * smooth(.09, .0, fr_) * smooth(.2, .5, x)); c = mix(c, hexc('#4a4468'), .6 * smooth(.30, .05, t)); return c, np.ones(t.shape), c * (.08 + .50 * sun)[..., None]
S.tex('year', 1024, 1536, yearpaint, blend=False, rough=.6); B('frill', 'head', FO)
A_, R_ = np.meshgrid(np.linspace(-AM, AM, 61), np.linspace(.10, 1, 10), indexing='ij'); P = np.array([[fr(a, r * RIM(a)) for a, r in zip(p, q)] for p, q in zip(A_, R_)]).transpose(1, 0, 2); ax_ = A_.T; rr = R_.T
for sgn, off in ((1, .045), (-1, -.045)): S.grid('year', P + FN * (off * (1 - .6 * rr ** 3))[..., None], np.broadcast_to(FN * sgn, P.shape), rr, ax_ / AM * .5 + .5, 'frill')
C = np.array([fr(a, RIM(a)) for a in np.linspace(-AM, AM, 90)])
for i in range(64):      # the rim itself breaks into small points of ice, rose crystal and leaf
    a = lerp(-1.90, 1.90, (i + .5) / 64.); u = (i + .5) / 64.; p = fr(a, RIM(a) - .05); d = unit(fr(a, 1.) - fr(a, .5) + FN * .10 * (1 if i % 2 else -1)); y = min(9, int(u * 10 + rg.normal(0, .3)) if u > .02 else 0)
    if u < .64: K.crystal(p, d, rg.uniform(.13, .24), .040, f'y{max(0, y)}', 'frill', mirror=False, twist=i)
    else: K.leaf(p, d, FN, rg.uniform(.15, .24), .040, f'y{y}', 'frill', bend=.10, mirror=False)
for i in range(23):      # the crown: tall ice in winter, small rosy points at dawn, green shoots in the thaw
    a = lerp(-1.80, 1.80, i / 22.); u = i / 22.; p = fr(a, RIM(a) - .02); d = unit(fr(a, 1.) - fr(a, .5) + FN * .08); y = int(u * 9.99); big = 1 if i % 2 == 0 else .62
    if u < .40: K.crystal(p, d, (.72 - .55 * u) * big, .075 * big + .015, f'y{y}', 'frill', mirror=False, twist=i)
    elif u < .62: K.crystal(p, d, (.34 + .14 * (i % 2)), .058, f'y{y}', 'frill', mirror=False, twist=i)
    else:
        for k in (-1, 0, 1): K.leaf(p, unit(d + (V(1, 0, 0) * np.cos(a) - FU * np.sin(a)) * k * .55), FN, .30 - .07 * abs(k), .050, f'y{y}', 'frill', bend=.10, mirror=False)
# the sun behind the horns
B('glow', 'frill', fr(0, .42)); S.tex('sun', 384, 384, halo('#fff2c0', '#ff9a5a', .85, .40)); S.card('sun', fr(0, .42) + FN * .09, .62, 'glow', face=FN)
sc = fr(0, .42) + FN * .055; S.tex('disc', 256, 256, lambda t, x: (lambda r: (R3(['#fffbe0', '#ffe08a', '#ffb05a'], r), smooth(.98, .94, r), R3(['#fffbe0', '#ffe08a', '#ffb05a'], r) * .75))(np.hypot(x, 1 - 2 * t))); S.card('disc', sc, .20, 'glow', face=FN)
K.hard2([h(.120, .150, .05), h(.170, .300, .06), h(.255, .420, .12), h(.330, .470, .22)], np.array([.066, .056, .036, .004]) * H, 'horn', 'head', n=22, seg=12)
K.coat('#3f3d62', '#5a5a84', '#9a92b4', 'hide', .06, 1.0, tone=.20, gap=.25, nose='#c9d6ee', mouthc='#2a2440', marks=[K.m_fade('#6fa6dc', (0, 1, 0), 1.25, 1.65, 0, .6), K.m_head('#bcd8f4', (0, .10, .25), (.15, .11, .17), .75), K.m_head('#26223c', (0, -.17, .54), (.08, .12, .12), .8)])
tn('furw', ['#5f6590', '#a9b6dc', '#eef5ff'], barbs=.4)
for i in range(420):      # winter hide: short frost locks over the whole back, thinning out down the flanks and along the tail
    z = lerp(.50, -1.85, (i * .618034) % 1); a = float(np.clip(rg.normal(0, .72), -1.7, 1.7)); y = float(np.interp(z, [-1.95, -1.62, -1.28, -.95, .5], [.50, .60, .80, 1.02, 1.10])); p, n = K.rays(V(0, y, z), V(np.sin(a), np.cos(a), 0), .9); l = rg.uniform(.10, .20) * (1 - .35 * abs(a) / 1.7) * (1 - .5 * smooth(.9, 1.9, -z)); K.quill(p[0] - n[0] * .008, V(n[0][0] * .5, -.18, -1), n[0], l, l * .15, 'y2' if i % 9 == 0 else 'furw', 'tail2' if z < -1.62 else 'tail1' if z < -1.28 else 'tail0' if z < -.95 else 'hips' if z < -.3 else 'spine' if z < .2 else 'chest', 'strand', bend=.04, camber=.4, m=5, nx=3, mirror=False)
    z = rg.uniform(-1.0, .45); a = rg.uniform(-1.1, 1.1); p, n = K.rays(V(0, 1.10, z), V(np.sin(a), np.cos(a), 0), .9); K.quill(p[0] - n[0] * .02, V(n[0][0] * .5, -.25, -1), n[0], rg.uniform(.24, .40), .055, 'y2' if i % 5 == 0 else 'furw', 'hips' if z < -.3 else 'spine' if z < .2 else 'chest', 'strand', bend=.05, camber=.4, m=6, nx=3, mirror=False) if 'furw' in K.pi or tn('furw', ['#5f6590', '#a9b6dc', '#eef5ff'], barbs=.3) else None
K.pose = dict(neck=[.06, .0, 0], head=[.10, .12, .04], chest=[.05, 0, 0]); K.extra = dict(lid='#5e5e84')
from wonder import wonder
wonder(K, trace='frost', power=tuple(sc), reach=.40)
from solid import solid; solid(K)
K.save(res=.0090, tris=36000)
