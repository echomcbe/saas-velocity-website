"""FAIRY 5, stage 2. DORMUFFIN, whose dough has risen on one side only.
ONE IDEA: the hood is two sizes too big and slips over one eye, the lantern is not lit, the tail leans over like a loaf that was put into the oven too early. He is quite sure that everything is going well.
CLEAR MARK of the family: hood and tail. Dormini has an acorn cup and one thistle seed, here the mushroom and the dough are there but nothing fits, in Dormioche both have come out right.
Power: the tail is warm inside already, and the first dream has come out of it, still pale and not quite baked: a boat with a crooked sail.
SHAPE MOTIF: long thin paws below, everything above too large. COLOUR: biscuit, cream, and the first rose and lavender in the dough."""
import os; os.environ['STAGE'] = '2'
import sys, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from eyes import alive
from fairykit import borrow, stretch, pelt, gleam
G_ = globals(); F5 = 'fairy_05'; M_ = '# ================================================================ '
stretch(G_, F5, 'TAU = 2 * np.pi', "K = Baker('fairy_05')"); K = Baker('fairy_05_s2'); b = K.b; B = b.bone
stretch(G_, F5, "[K.pal(q_, c_p", M_ + 'the body', change=[("K.pal('pod', ['#f0902e', '#ffb648', '#ffd67a', '#ff9e4a'], glow=(.75, .55))", "K.pal('pod', ['#a8542a', '#cf7a3c', '#e2a05e', '#b8683a'], glow=(.03, .05))"), ("K.pal('rib', ['#c8621e', '#e88a36'], glow=.25)", "K.pal('rib', ['#7a3f1e', '#a86434'], glow=.0)")])
# ================================================================ the body: grown long before it grew round
stretch(G_, F5, 'K.S, K.L, K.H', M_ + 'the tail', change=[('.42, .3, 1.0', '.42, .3, 1.08'), ('V(0, .575, .085); TC = V(0, .345, .015); K.nb = V(0, .46, .05)', 'V(0, .640, .080); TC = V(0, .400, .010); K.nb = V(0, .52, .045)'), ("V(0, .200, -.030)", "V(0, .270, -.030)"),
    ("V(0, .210, -.020), [.192, .184, .186]", "V(0, .285, -.020), [.138, .150, .140]"), ("V(0, .200, .060), [.158, .150, .140]", "V(0, .270, .035), [.118, .122, .108]"), ("TC, [.144, .150, .136], .08", "TC, [.112, .130, .108], .08"), ('.120, .118, .07)', '.092, .090, .07)'),
    ('V(.106, .392, .080), V(.176, .300, .128), V(.146, .318, .222), V(.128, .330, .262)', 'V(.086, .446, .062), V(.166, .330, .098), V(.146, .318, .216), V(.134, .326, .262)'), ('V(.112, .190, .000), V(.206, .150, .086), V(.158, .036, .040), V(.166, .024, .150)', 'V(.080, .250, -.010), V(.148, .170, .070), V(.112, .040, -.004), V(.120, .024, .104)'),
    ('.046, .034, .04)', '.034, .026, .04)'), ('.032, .0215, .02)', '.025, .0195, .02)'), ('[.082, .100, .104]', '[.054, .082, .074]'), ('.040, .026, .03)', '.032, .024, .03)')])
stretch(G_, F5, 'TP = [', M_ + 'the head', change=[('V(0, .170, -.170), V(0, .130, -.330), V(0, .220, -.520), V(0, .450, -.630), V(0, .730, -.620), V(0, .960, -.480), V(0, 1.060, -.260), V(0, 1.020, -.070)', 'V(0, .245, -.130), V(0, .200, -.250), V(0, .230, -.380), V(0, .370, -.480), V(0, .550, -.500), V(0, .690, -.440), V(0, .760, -.330)'), ('[.040, .070, .128, .176, .186, .152, .102, .056]', '[.030, .046, .080, .124, .142, .124, .086, .050]')])
stretch(G_, F5, 'c_, e_ = K._c, K._e', M_ + 'helpers'); stretch(G_, F5, 'SHEETS = []', M_ + 'the hood')
# ================================================================ the hood: somebody else's, by the look of it
stretch(G_, F5, 'CU = unit(', M_ + 'fur:', change=[('CP = h(0, .128, -.026)', 'CP = h(0, .150, -.022)'), ('.232 * H, y * .40 * H', '.300 * H, y * .50 * H'), ('dr[1] * .40, -dr[0] * .232', 'dr[1] * .50, -dr[0] * .300'), ('q_ * r * .232 + CR[:, 1] * y * .40', 'q_ * r * .300 + CR[:, 1] * y * .50'), ('CU * .160 * H', 'CU * .202 * H')])
stretch(G_, F5, 'KU, KV, KZ', M_ + 'the lantern', change=[('< .236 * H', '< .175 * H'), ('.080, .022, .024]', '.066, .022, .022]'), ('sway=.12', 'sway=.20'), ("np.array(['ba', 't0', 't4', 't1', 't2', 't3', 't4'])[np.searchsorted([.16, .30, .42, .60, .77, .92], s_)]", "np.array(['bc', 'ba', 't0', 't4', 't1', 't2'])[np.searchsorted([.14, .32, .50, .70, .88], s_)]"), ('P[:, 1] < .50)', 'P[:, 1] < .56)'), ('y > .29 else', 'y > .345 else'), ('(P[:, 2] < -.205)', '(P[:, 2] < -.165)')])
# ================================================================ the lantern: he has forgotten to light it
stretch(G_, F5, 'HL = AR[3]', "sprite(LP + V(0, -.004, 0), .215")
stretch(G_, F5, 'def boat(', 'TI = TL[-1]')
K.pal('raw', ['#f0d4b0', '#fff0da', '#fffaf2'], glow=(.22, .26)); p = V(-.330, .930, .000); B('orb0', 'root', p); boat(p, .066, 'raw', 'orb0', rot(0, 30, -16)); sprite(p, .150, 'orb0', 'light')
for i, (p, r) in enumerate(((V(-.150, .900, -.110), .030), (V(-.440, 1.050, .060), .018))): B(f'orb{i + 1}', 'root', p); K.ball(p, r, 'raw', f'orb{i + 1}', mirror=False, sq=(1.10, .84, 1.0)); sprite(p, r * 2.4, f'orb{i + 1}', 'light')
for j in (24, 40, 52): sprite(TL[j] + V(0, 0, .02), TR[j] * 1.5, f'tail{min(NT - 1, j // 10)}', 'light')
stretch(G_, F5, 'def paint():', M_ + 'the pose', change=[("clip((N * d).sum(1) / r + .20, 0, 1) * .7", "clip((N * d).sum(1) / r + .20, 0, 1) * .0")])
# ================================================================ the pose: chin up, so that he can see something under the rim
K.pose = dict(chest=[D(-3), D(4), D(-4)], head=[D(-12), D(12), D(9)], hood=[D(13), 0, D(-13)], eaR=[0, 0, D(-10)], eaL=[0, 0, D(4)], tail0=[0, D(6), D(9)], tail1=[0, 0, D(8)], tail2=[0, D(4), D(9)], tail3=[0, 0, D(8)], tail4=[0, 0, D(6)])
borrow(G_, 'fairy_03', 'euler', 'turn', 'aimleg'); aimleg('b', AR, [(.62, -.60, .50), (.30, -.10, .95), (.20, .10, .97)]); aimleg('b', AR, [(-.80, -.35, .48), (-.30, .55, .78), (-.10, .70, .70)], 'L')
R_ = np.eye(3); [R_ := (lambda e: rot(np.degrees(e[0]), np.degrees(e[1]), np.degrees(e[2])))(K.pose[k]) @ R_ for k in ('bcR', 'bbR', 'baR')]; K.pose['lamp'] = euler(R_.T)
from fairykit import follow; follow(K)      # the fur bends with the skin
from wonder import wonder
wonder(K, trace='dust', power='orb0', reach=.12)
K.save(tris=26000)
