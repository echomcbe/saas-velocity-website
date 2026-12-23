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
e, cc = K._e, K._c; e('head', (0, .04, -.02), (.215, .185, .25), .07); cc('head', (0, .0, .10), (0, -.13, .42), .165, .105, .08); e('head', (.10, -.06, .06), (.10, .10, .14), .06); e('jaw', (0, -.205, .22), (.085, .055, .20), .05); cc('head', (0, -.10, .42), (0, -.215, .52), .070, .030, .04); e('head', (0, .085, .27), (.135, .105, .160), .03); e('head', (0, .130, .15), (.110, .070, .10), .04); cc('head', (.060, .120, .10), (.180, .085, .03), .040, .035, .05); b.ell('head', h(.085, -.085, .425), V(.026, .030, .036) * H, .012, None, -1); b.cut('jaw', h(0, -.175, .34), np.array([.12, .0045, .20]) * H, .008, rot(10))
orb(K, (.180, .020, .110), (.88, .02, .48), .0460, ['#fff0b0', '#ffb04a', '#c0506a', '#3a2560'], pupil=.42)
# ================================================================ the frill: one year, from the left ear round to the right
FO = h(0, .06, -.14); FN = unit(V(0, .28, 1)); FU = unit(V(0, 1, -.28)); fr = lambda a, r: FO + (V(1, 0, 0) * np.sin(a) * 1.12 + FU * np.cos(a)) * r - FN * (.10 * (1 - (r / 1.05) ** 2) * 0 + .16 * smooth(.2, 1.1, r) - .05)
RIM = lambda a: .98 * (1 + .05 * np.cos(a * 2)) * lerp(.62, 1., smooth(2.1, 1.2, abs(a))); AM = 1.95
def yearpaint(t, x):
    u = np.clip(x * .5 + .5, 0, 1); q = nz(t, x, 3, 4, 2, 4) - .5; c = R3(YEAR, u + .07 * q); st = np.abs(((x * 11 + .4 * q) % 1) - .5) * 2; c = c * (.72 + .30 * smooth(.0, .5, st) + .25 * q)[..., None]; sun = np.exp(-((x / .22) ** 2 + ((t - .50) / .20) ** 2)); c = mix(c, hexc('#ffe9a8'), np.clip(1.1 * sun, 0, 1)); fr_ = np.abs(nz(t, x, 7, 9, 21, 4) - .5) * 2; c = mix(c, V(1, 1, 1), .55 * smooth(.10, .0, fr_) * smooth(.15, -.2, x)); c = mix(c, hexc('#e9ffd0'), .45 * smooth(.09, .0, fr_) * smooth(.2, .5, x)); c = mix(c, hexc('#4a4468'), .6 * smooth(.30, .05, t)); return c, np.ones(t.shape), c * (.08 + .50 * sun)[..., None]
S.tex('year', 1024, 1536, yearpaint, blend=False, rough=.6); B('frill', 'head', FO)
A_, R_ = np.meshgrid(np.linspace(-AM, AM, 61), np.linspace(.10, 1, 10), indexing='ij'); P = np.array([[fr(a, r * RIM(a)) for a, r in zip(p, q)] for p, q in zip(A_, R_)]).transpose(1, 0, 2); ax_ = A_.T; rr = R_.T
for sgn, off in ((1, .045), (-1, -.045)): S.grid('year', P + FN * (off * (1 - .6 * rr ** 3))[..., None], np.broadcast_to(FN * sgn, P.shape), rr, ax_ / AM * .5 + .5, 'frill')
C = np.array([fr(a, RIM(a)) for a in np.linspace(-AM, AM, 90)])
for i in range(9): s_ = slice(i * 10, min(90, i * 10 + 11)); K.rope(C[s_], .062, f'y{i}', 'frill', seg=8, up=FN, t=np.full(len(C[s_]), .35))
for i in range(23):      # the crown: tall ice in winter, small rosy points at dawn, green shoots in the thaw
    a = lerp(-1.80, 1.80, i / 22.); u = i / 22.; p = fr(a, RIM(a) - .02); d = unit(fr(a, 1.) - fr(a, .5) + FN * .08); y = int(u * 9.99); big = 1 if i % 2 == 0 else .62
    if u < .40: K.crystal(p, d, (.72 - .55 * u) * big, .075 * big + .015, f'y{y}', 'frill', mirror=False, twist=i)
    elif u < .62: K.crystal(p, d, (.34 + .14 * (i % 2)), .058, f'y{y}', 'frill', mirror=False, twist=i)
    else:
        for k in (-1, 0, 1): K.leaf(p, unit(d + (V(1, 0, 0) * np.cos(a) - FU * np.sin(a)) * k * .55), FN, .30 - .07 * abs(k), .050, f'y{y}', 'frill', bend=.10, mirror=False)
# the sun behind the horns
B('glow', 'frill', fr(0, .50)); S.tex('sun', 384, 384, halo('#fff2c0', '#ff9a5a', .85, .40)); S.card('sun', fr(0, .50) + FN * .09, .62, 'glow', face=FN)
sc = fr(0, .50) + FN * .055; S.tex('disc', 256, 256, lambda t, x: (lambda r: (R3(['#fffbe0', '#ffe08a', '#ffb05a'], r), smooth(.98, .94, r), R3(['#fffbe0', '#ffe08a', '#ffb05a'], r) * .75))(np.hypot(x, 1 - 2 * t))); S.card('disc', sc, .20, 'glow', face=FN)
K.hard2([h(.120, .150, .05), h(.170, .300, .06), h(.255, .420, .12), h(.330, .470, .22)], np.array([.066, .056, .036, .004]) * H, 'horn', 'head', n=22, seg=12)
K.coat('#3f3d62', '#5a5a84', '#9a92b4', 'hide', .06, .6, tone=.18, gap=.25, nose='#c9d6ee', mouthc='#2a2440', marks=[K.m_fade('#6fa6dc', (0, 1, 0), 1.25, 1.65, 0, .6), K.m_head('#bcd8f4', (0, .10, .27), (.16, .13, .18), .75)])
for i in range(70):      # winter hide along the back
    z = rg.uniform(-1.0, .45); a = rg.uniform(-1.1, 1.1); p, n = K.rays(V(0, 1.10, z), V(np.sin(a), np.cos(a), 0), .9); K.quill(p[0] - n[0] * .02, V(n[0][0] * .5, -.25, -1), n[0], rg.uniform(.24, .40), .055, 'y2' if i % 5 == 0 else 'furw', 'hips' if z < -.3 else 'spine' if z < .2 else 'chest', 'strand', bend=.05, camber=.4, m=6, nx=3, mirror=False) if 'furw' in K.pi or tn('furw', ['#5f6590', '#a9b6dc', '#eef5ff'], barbs=.3) else None
K.pose = dict(neck=[.06, .0, 0], head=[.10, .12, .04], chest=[.05, 0, 0]); K.extra = dict(lid='#5e5e84')
from wonder import wonder
wonder(K, trace='frost', power=tuple(sc), reach=.40)
K.save(res=.0090, tris=36000)
