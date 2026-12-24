"""FAIRY 2, stage 2. CHRYSABEL, who flies sideways and calls it dancing.
ONE IDEA: her wings came out of the chrysalis this morning. They are nearly as large as they will ever be, but soft and creased, and only their middle has got its colour so far; one of them still hangs.
CLEAR MARK of the family: the rose window. Chrysalie has two of its panes for wings; here the window is there, but pale as milk outside its heart; in Chrysalora it is whole.
Power: light has started to run from the drop in her breast into the middle of the wings, and the first few butterflies have come loose and tumble after her.
SHAPE MOTIF: long thin arms and one round window that has slipped. COLOUR: cream, rose and lilac fur, milk glass, a few drops of turquoise."""
import os; os.environ['STAGE'] = '2'
import sys, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from scipy.ndimage import gaussian_filter
from fairykit import borrow, stretch, gleam
from eyes import alive
G_ = globals(); GR = 'fairy_02'; stretch(G_, GR, 'TAU = 2 * np.pi', "K = Queen('fairy_02')")
K = Queen('fairy_02_s2'); b = K.b; B = b.bone
stretch(G_, GR, "K.pal('fur', [", '# ====')
# ================================================================ the body: slight, with arms that have grown first and a tail that does not know where to go
stretch(G_, GR, 'CC = V(0, 1.700', '# ================================================================ the head', change=[('WS = .87', 'WS = .66'), ('K.S, K.L, K.H = 1.34, .3, 1.20', 'K.S, K.L, K.H = 1.0, .3, 1.24'), ('[.182, .180, .168]', '[.140, .150, .134]'), ('[.140, .110, .120]', '[.112, .096, .098]'), ('.078, .074, .08)', '.064, .062, .07)'),
    ('V(0, 1.370, .042), V(0, 1.210, .066), V(0, 1.050, .088), V(0, .905, .082), V(0, .785, .058), V(0, .690, .104)', 'V(0, 1.410, .030), V(0, 1.300, .040), V(0, 1.190, .064), V(0, 1.095, .112), V(0, 1.045, .186), V(0, 1.060, .262)'), ('[.140, .122, .152, .140, .088, .040, .016, .006]', '[.112, .092, .110, .092, .060, .034, .016, .006]'),
    ('V(.135, 1.640, .108), V(.222, 1.552, .200), V(.140, 1.530, .312), V(.066, 1.560, .368)', 'V(.112, 1.650, .090), V(.222, 1.520, .140), V(.206, 1.380, .236), V(.190, 1.306, .272)'), ('V(.142, 1.500, .088), V(.236, 1.418, .160), V(.182, 1.372, .266), V(.128, 1.392, .328)', 'V(.108, 1.530, .070), V(.206, 1.392, .100), V(.202, 1.250, .176), V(.190, 1.176, .200)'),
    ('.046, .036, .045)', '.034, .025, .040)'), ('.036, .0245, .025)', '.025, .0180, .018)'), ('.0225, .0195, .012)', '.0180, .0165, .010)'), ('.0195, .0085, .010)', '.0165, .0080, .010)')])
# ================================================================ the head: her grown-up face, rounder, with larger eyes
stretch(G_, GR, '# ================================================================ the head', '# ================================================================ thin things', change=[("K.look('queen'", "EYES['big'] = EYES['queen']; K.look('queen'"), ('V(.092, .080, .022)', 'V(.100, .087, .023)'), ('V(.0890, .0790, .0520)', 'V(.0965, .0855, .0550)'), ('(.076, -.034, .030), (.088, .074, .086)', '(.080, -.036, .030), (.090, .076, .088)'), ('pupil=(.40, .47)', 'pupil=(.43, .50)')])
stretch(G_, GR, '# ================================================================ thin things', '# ================================================================ the four wings')
# ================================================================ the wings: the same window, still full of creases
CREASE = lambda X, Y: (.030 * np.sin(X * 17 + 6 * np.sin(Y * 3.1)) + .022 * np.sin(Y * 23 + X * 11) + .012 * np.sin(X * 41 - Y * 29)) * smooth(.22, .70, np.hypot(X, Y))
stretch(G_, GR, '# ================================================================ the four wings', '# the train:', change=[('CC + V(1, 0, 0) * X[..., None] + WY * Y[..., None] + WN * dep[..., None]', 'CC + V(1, 0, 0) * X[..., None] + WY * Y[..., None] + WN * (dep + CREASE(X, Y))[..., None]'), ('1.085, 1.250, 1.340, 1.290, 1.110', '1.040, 1.150, 1.200, 1.170, 1.060')])
# ================================================================ two bent feelers make a crown, and the one stone in it keeps slipping
borrow(G_, GR, 'rope', 'down', 'tuft', 'fly', 'tone', 'KU', 'KV', 'KZ') if False else borrow(G_, GR, 'rope', 'down', 'tuft', 'fly', 'tone')
AN = catmull([h(.048, .120, .060), h(.112, .215, .070), h(.186, .300, .040), h(.214, .392, .000), h(.150, .430, -.010), h(.070, .392, .020)], 36); B('crown0', 'head', h(0, .10, -.03)); K.pair('ana', 'head', AN[0]); K.pair('anb', 'ana', AN[20]); u = np.linspace(0, 1, 36)
stretch(G_, GR, 'rr = np.interp(u, [0, .1, 1]', 'ca_ = np.linspace', change=[('AN[:16], rr[:16], u[:16]', 'AN[:22], rr[:22], u[:22]'), ('AN[14:], rr[14:], u[14:]', 'AN[20:], rr[20:], u[20:]'), ('[.006, .034, .064, .050, .022, .004]', '[.004, .022, .040, .036, .018, .004]'), ('[0, .42]', '[0, .58]')])
stretch(G_, GR, 'ca_ = np.linspace', '# ================================================================ the gown', change=[('h(0, .140, -.012) + V(np.sin(a) * .1080, .014 * np.cos(a), np.cos(a) * .1160) * H', 'h(-.030, .142, -.004) + V(np.sin(a) * .1180, .014 * np.cos(a) + .058 * np.sin(a), np.cos(a) * .1240) * H'), ('rope(np.array([CT(a) for a in ca_]), np.full(49, .0042), np.linspace(.2, .8, 49), \'club\', \'crown0\', V(0, 1, 0), 6)', '0'), ('((0, .165), (50, .110), (-50, .110))', '((-14, .105),)')])
# ================================================================ a skirt of glass petals, short and none like the next
stretch(G_, GR, 'def gown(', 'GW = [')
for k, a in enumerate((np.arange(8) + .5) / 8 * TAU): z = (7, 2, 9, 4, 0, 8, 3, 6)[k] / 9.; gown(a, 9, 21 + 8 * z, .10 + .07 * z, .078, ('gowna', 'gownc', 'gowna', 'gownb')[k % 4])
sprite(AB[20] + V(0, 0, .02), .170, 'tail1', 'light')
stretch(G_, GR, '# ================================================================ the source', '# the ruff:')
# ================================================================ fur
KU, KV, KZ = K.dec[0]['u'], K.dec[0]['v'], K.dec[0]['z']
stretch(G_, GR, 'QO_ = catmull', 'KP = K.dec[0]', change=[('g.uniform(1.20, 2.16, n0)', 'g.uniform(1.05, 2.16, n0)'), ('(rimd(x, y) < .055)', '(rimd(x, y) < .090)'), ('(d < .052) & (j > 5)', '(d < .038) & (j > 8)'), ('P[:, 1] > 1.235', 'P[:, 1] > 1.255'), ('np.where(on, .042,', 'np.where(on, .030,'), ('np.where(on, .0165,', 'np.where(on, .0130,'), ('.0225)); T_', '.0190)); T_'), ('smooth(.03, .24, tipz)), .090)', 'smooth(.03, .24, tipz)), .070)')])
stretch(G_, GR, 'KP = K.dec[0]', '# ================================================================ her power', change=[('tuft(q - n0 * .014,', '0 and tuft(q - n0 * .014,'), ('L * rg.uniform(.86, 1.16), w * rg.uniform(.9, 1.1)', 'L * .80 * rg.uniform(.80, 1.22), w * .86 * rg.uniform(.9, 1.1)'), ('L * rg.uniform(.9, 1.12), w,', 'L * .72 * rg.uniform(.8, 1.2), w * .80,'), ('sprite(HP', 'sprite(HP')] if False else [('tuft(q - n0 * .014,', '0 and tuft(q - n0 * .014,'), ('L * rg.uniform(.86, 1.16), w * rg.uniform(.9, 1.1)', 'L * .80 * rg.uniform(.80, 1.22), w * .86 * rg.uniform(.9, 1.1)'), ('L * rg.uniform(.9, 1.12), w,', 'L * .72 * rg.uniform(.8, 1.2), w * .80,')])
# ================================================================ her power: the first butterflies tumble behind her, no river yet
RG = np.random.default_rng(5); TR = catmull([V(.36, 1.02, .34), V(.66, 1.02, .30), V(.94, 1.20, .10), V(1.08, 1.50, -.10), V(1.02, 1.84, -.24)], 60); TT = unit3(np.gradient(TR, axis=0))
for i in range(7):
    j = int((i + .5) / 7 * 59); p = TR[j] + RG.normal(0, .055, 3); B(f'orb{i}', 'chest', p); fly(p, TT[j] + RG.normal(0, .5, 3), unit(CAM * .6 + V(0, .4, 0) + RG.normal(0, .4, 3)), (.070, .130, .090, .160, .110, .140, .080)[i], D(RG.uniform(10, 60)), ('flyb', 'flya', 'flyc')[i % 3], f'orb{i}')
sprite(TR[20], .05, 'chest'); sprite(TR[38], .04, 'chest')
# ================================================================ painting: colour only in the heart of the window, milk outside
stretch(G_, GR, '# ================================================================ painting: the rose window', '# ================================================================ the coat', change=[('    if vein:      # light leaves', "    ml = smooth(.50, .80, r + .10 * (n1 - .5)) * .74; milk = R3(['#fff0ec', '#f8dcf0', '#dccdf6'], np.clip((r - .45) / .7, 0, 1)); c = mix(c, milk, ml * (.35 + .65 * gl)); e = mix(e, milk * .30, ml * gl)\n    if vein:      # light leaves")])
stretch(G_, GR, '# ================================================================ the coat', '# ================================================================ the pose', change=[('1.230, .70', '1.250, .70'), ("K.m_line('#5e3a58', [(0, -.032, .206), (0, -.046, .205), (0, -.060, .200)], .0030", "K.m_line('#8a6484', [(0, -.032, .206), (0, -.042, .205), (0, -.051, .203)], .0022")])
# ================================================================ the pose: tipped to one side, one hand is at the crown again, one wing has not quite unfolded
K.pose = dict(root=[0, 0, 0], chest=[D(-4), D(10), D(-19)], neck=[D(2), D(4), D(8)], head=[D(4), D(6), D(12)], waR=[D(4), D(-6), D(-6)], waL=[D(-6), D(24), D(16)], wa1L=[D(10), D(16), D(10)], wbR=[0, D(-4), D(4)], wbL=[0, D(14), D(-6)], anbL=[D(14), 0, D(-26)], anaL=[D(8), 0, D(-8)], anaR=[0, 0, D(-5)], tail0=[D(4), 0, D(12)], tail1=[D(-2), D(8), D(10)], tail2=[D(-8), D(10), D(8)], tail3=[D(-10), D(8), D(4)])
borrow(G_, 'fairy_03', 'euler', 'turn', 'aimleg'); aimleg('hold', LG[0], [(.78, .10, .42), (-.05, .98, .10), (-.62, .70, .05)]); aimleg('hold', LG[0], [(-.80, -.30, .40), (-.70, -.55, .45), (-.30, -.80, .50)], 'L')
from fairykit import follow; follow(K)      # the fur bends with the skin
from wonder import wonder
wonder(K, sky='facets', window=[m_glassdrop], colors=['#4a1a6e', '#d8329b', '#ffd9a0'], heart=tuple(HP), trace='light', power=tuple(HP + HN * .06), reach=.16)
K.save(tris=32000)
