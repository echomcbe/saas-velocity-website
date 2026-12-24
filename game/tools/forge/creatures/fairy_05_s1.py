"""FAIRY 5, stage 1. DORMINI, who has not woken up yet.
ONE IDEA: a ball of biscuit fur the size of a thumb, asleep on its feet under an acorn cup. The eyes open just wide enough to see who is there.
CLEAR MARK of the family: the hood, here an acorn cup, and the tail, here a single thistle seed. In Dormuffin both have grown too big, in Dormioche both are just right.
Power: the thistle seed glows as long as he dreams, and each breath sends one lit flake into the air.
SHAPE MOTIF: one round loaf. COLOUR: biscuit and cream, a little gold."""
import os; os.environ['STAGE'] = '1'
import sys, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from eyes import alive
from fairykit import borrow, stretch, pelt, gleam
G_ = globals(); F5 = 'fairy_05'; M_ = '# ================================================================ '
stretch(G_, F5, 'TAU = 2 * np.pi', "K = Baker('fairy_05')"); K = Baker('fairy_05_s1'); b = K.b; B = b.bone; stretch(G_, F5, "[K.pal(q_, c_p", M_ + 'the body')
K.pal('cup', ['#5a3a1e', '#8a5c30', '#b98a52', '#d8b27c'], rough=.8, glow=(.02, .05)); K.pal('seed', ['#c9922a', '#ffe0a0', '#fffaf0'], glow=(.20, .80)); K.pal('kern', ['#7a4a22', '#c98a3e'], glow=.10)
# ================================================================ the body: one loaf, a head as big as the rest, paws that hardly look out
stretch(G_, F5, 'K.S, K.L, K.H', M_ + 'the tail', change=[('V(0, .575, .085); TC = V(0, .345, .015); K.nb = V(0, .46, .05)', 'V(0, .335, .065); TC = V(0, .190, -.005); K.nb = V(0, .26, .03)'), ("V(0, .200, -.030)", "V(0, .130, -.020)"),
    ("V(0, .210, -.020), [.192, .184, .186]", "V(0, .148, -.015), [.158, .138, .156]"), ("V(0, .200, .060), [.158, .150, .140]", "V(0, .142, .045), [.132, .118, .114]"), ("TC, [.144, .150, .136], .08", "TC, [.134, .116, .124], .08"), ('.120, .118, .07)', '.118, .118, .07)'),
    ('V(.106, .392, .080), V(.176, .300, .128), V(.146, .318, .222), V(.128, .330, .262)', 'V(.084, .220, .080), V(.120, .172, .128), V(.080, .182, .172), V(.062, .190, .192)'), ('V(.112, .190, .000), V(.206, .150, .086), V(.158, .036, .040), V(.166, .024, .150)', 'V(.080, .100, .030), V(.128, .076, .074), V(.104, .030, .064), V(.108, .020, .128)'),
    ('.046, .034, .04)', '.034, .026, .03)'), ('.032, .0215, .02)', '.025, .0180, .015)'), ('[.0215, .0185, .0250]', '[.0180, .0160, .0190]'), ('[.082, .100, .104]', '[.050, .056, .060]'), ('.040, .026, .03)', '.030, .021, .02)'), ('.0270, .0235, .02)', '.0215, .0190, .015)'), ('V(g * .0120, .000, -.012), LE[3] + V(g * .0225, -.005, .030 - .008 * abs(g)), .0098, .0068', 'V(g * .0095, .000, -.012), LE[3] + V(g * .0165, -.004, .020 - .006 * abs(g)), .0078, .0054'), ('V(g * .0220, -.004, .026 - .008 * abs(g)), LE[3] + V(g * .0245, -.004, .040 - .008 * abs(g)), LE[3] + V(g * .0260, -.012, .049 - .008 * abs(g))], [.0056, .0040, .0007]', 'V(g * .0162, -.003, .017 - .006 * abs(g)), LE[3] + V(g * .0178, -.003, .027 - .006 * abs(g)), LE[3] + V(g * .0186, -.009, .034 - .006 * abs(g))], [.0043, .0030, .0006]')])
# ================================================================ the tail: a stalk like a thread, and at its end one thistle seed
TP = [V(0, .150, -.150), V(0, .150, -.240), V(0, .220, -.310), V(0, .330, -.330), V(0, .430, -.290)]; TL = catmull(TP, 61); TR = np.full(61, .01); TT = unit3(np.gradient(TL, axis=0)); TU = np.cross(TT, V(1, 0, 0)); PUFF = [(TL[30], .01, 30)]; NT = 2; B('tail0', 'hips', TL[0]); B('tail1', 'tail0', TL[34])
# ================================================================ the head: eyes half shut, the lid is fur
stretch(G_, F5, 'c_, e_ = K._c, K._e', M_ + 'helpers', change=[('[(-.94, -.12), (-.80, .34), (-.40, .60), (.12, .66), (.62, .52), (.94, .18), (.92, -.24), (.58, -.68), (.02, -.84), (-.56, -.66)]', '[(-.94, -.10), (-.76, .22), (-.36, .40), (.12, .42), (.60, .26), (.94, -.04), (.91, -.36), (.57, -.70), (.02, -.86), (-.56, -.69)]'),
    ("b.ell('head', ep + ed * .024 * H, V(.082, .074, .022) * H, .034 * H, ER_, -1); b.ell('head', ep - ed * .0480 * H, V(.0780, .0700, .0510) * H, .009 * H, ER_)", "b.ell('head', ep + (ed * .024 - ev * .016) * H, V(.086, .057, .022) * H, .028 * H, ER_, -1); b.ell('head', ep - (ed * .0480 + ev * .016) * H, V(.0815, .0545, .0510) * H, .008 * H, ER_)"), ('EA, EL = (.114, .008, .100), (.76, .08, .64)', 'EA, EL = (.114, .004, .104), (.72, .04, .69)'), ('size=.0690', 'size=.0740')])
stretch(G_, F5, 'SHEETS = []', M_ + 'the hood')
# ================================================================ the acorn cup: rows of small wooden scales, a stalk, pulled down over the ears
CU = unit(V(-.10, 1, -.20)); CR = align(CU); CP = h(0, .098, -.030); B('hood', 'head', CP); cq = catmull(np.array([(1.00, -.02, 0), (1.05, .02, 0), (1.02, .16, 0), (.88, .42, 0), (.62, .66, 0), (.30, .80, 0), (.002, .84, 0)]), 22)[:, :2]; CS_ = .188 * H; lathe(CP, CR, [(max(r, .0005) * CS_, y * CS_) for r, y in cq], np.linspace(0, .7, 22), 'cup', 'hood', 36)
for row, (u, n_, w_) in enumerate(((.07, 25, .0315), (.18, 25, .0315), (.29, 24, .0315), (.40, 22, .0305), (.51, 19, .0300), (.62, 16, .0285), (.73, 12, .0275), (.84, 8, .0250))):
    i = int(u * 21); r, y = cq[i]; tg = cq[max(i - 2, 0)] - cq[i]; tg = tg / np.linalg.norm(tg)
    for k in range(n_): g = (k + .5 * (row % 2)) / n_ * TAU; e = CR[:, 0] * np.cos(g) + CR[:, 2] * np.sin(g); q = CP + (e * r + CU * y) * CS_; dn = e * tg[0] + CU * tg[1]; nn = unit(e * -tg[1] + CU * tg[0]) * -1; nn = nn if nn @ (e * r + CU * .3) > 0 else -nn; petal([q - dn * .014 + nn * .002, q + dn * .012 + nn * .0085, q + dn * .043 + nn * .0095], nn, w_ * (.94 + .12 * ((k * 7 + row * 3) % 5) / 4), 'cup', 'hood', 'leaf', cup=-.35, m=6, q=5, th=.0022)
rope(catmull([CP + CU * .80 * CS_, CP + CU * 1.05 * CS_ + V(.004, 0, 0), CP + CU * 1.26 * CS_ + V(.018, 0, -.006)], 9), np.interp(np.linspace(0, 1, 9), [0, .8, 1], [.0135, .0095, .0125]), np.linspace(0, 1, 9), 'twig', 'hood', V(0, 0, 1), 8)
# ================================================================ fur
stretch(G_, F5, 'KU, KV, KZ', M_ + 'the lantern', change=[('< .236 * H', '< .160 * H'), ('(P[:, 2] < -.205)', '(P[:, 2] < -9.)'), ('P[:, 1] < .50)', 'P[:, 1] < .30)'), ('(np.hypot(x / 1.03, y / .92) < 1.)', '(np.hypot(x / 1.02, (y + .21) / .70) < 1.)'), ('(da < .050) & (ja > 7)', '(da < .032) & (ja > 12)'), ('(dl < .046) & (jl > 26)', '(dl < .034) & (jl > 30)'), ('.022, .024], .054)', '.022, .022], .040)'), ('.0105, .0098], .0150)', '.0105, .0092], .0128)'), ('np.where(z_(P) == 5, .42, .13)', 'np.where(z_(P) == 1, .20, .16)'), ('V(0, -1., -.15)', 'V(0, -.62, -.45)'), ('sway=.12', 'sway=.16'), ('(P[:, 1] < .035)', '(P[:, 1] < .024)'), ("(abs(x) > .125 and y < .27 and zz > -.09)", "(abs(x) > .110 and y < .10 and zz > .0)"), ('y > .29 else', 'y > .17 else'), ('h(0, y, z), V(1, 0, .25), .2); d = unit', 'h(0, y, z - .004), V(1, 0, .25), .2); d = unit')])
# ================================================================ the seed: fine threads that spread like an umbrella, and they are lit
TS = TL[-1]; TD = unit(V(0, .85, .30)); rope(TL, np.interp(np.linspace(0, 1, 61), [0, .3, 1], [.0085, .0045, .0040]), np.linspace(0, 1, 61), 'twig', 'tail0', V(1, 0, 0), 6); K.hard2([TS - TD * .030, TS - TD * .012, TS + TD * .008, TS + TD * .018], [.0030, .0125, .0105, .0030], 'kern', 'tail0', mirror=False, n=10, seg=10); QT = align(TD)
for ring, (a, n_, L) in enumerate(((66, 13, .150), (42, 9, .165), (16, 5, .160))):
    for k in range(n_):
        g = (k + .37 * ring) / n_ * TAU; e = QT[:, 0] * np.cos(g) + QT[:, 2] * np.sin(g); f = TD * np.cos(D(a)) + e * np.sin(D(a)); o = TS + TD * .012; t_ = o + f * L; rope(np.array([o, lerp(o, t_, .5) - TD * .008, t_]), np.array([.0016, .0013, .0011]), np.array([0, .5, .9]), 'seed', 'tail0', TD, 4)
        for j in range(6): z = j / 6 * TAU + k; d = unit(f * .45 + (QT[:, 0] * np.cos(z) + QT[:, 2] * np.sin(z)) * .9); petal([t_ - f * .004, t_ + d * .016, t_ + d * .034], f, .0017, 'seed', 'tail0', 'long', m=3, q=3, th=.0008)
sprite(TS + TD * .080, .200, 'tail0', 'light')
for i, (p, r) in enumerate(((V(-.120, .560, .060), .020), (V(-.230, .690, -.060), .026), (V(.180, .660, -.160), .018))): B(f'orb{i}', 'root', p); sprite(p, r * 1.6, f'orb{i}'); sprite(p, r * 2.2, f'orb{i}', 'light')
LP = TS; stretch(G_, F5, 'def paint():', M_ + 'the pose', change=[('np.hypot(x / 1.0, y / .90)', 'np.hypot(x / 1.0, (y + .21) / .69)')])
# ================================================================ the pose: he nods, both paws at his chin
K.pose = dict(chest=[D(4), 0, D(3)], head=[D(6), D(8), D(-9)], hood=[D(4), 0, D(-7)], tail0=[0, D(-10), D(-14)], baR=[0, 0, D(4)], baL=[0, 0, D(-4)])
from fairykit import follow; follow(K)      # the fur bends with the skin
from wonder import wonder
wonder(K, trace='dust', power=tuple(TS + TD * .05), reach=.10)
K.save(tris=20000)
