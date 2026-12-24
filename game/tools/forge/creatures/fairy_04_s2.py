"""FAIRY 4, stage 2. WRENELLE, whose voice is breaking.
ONE IDEA: three petals already stand in her tail, and all three lean to the same side, because the song still has only one half. She sings it anyway, as loud as she can.
CLEAR MARK of the family: the petals of song and the jewel mask. Wrenlet has one shut bud and three bright feathers, here there are three petals and half a mask, in Wrenaria both are complete.
Power: the ring of petals before her beak is not closed yet, one of its hoops is bent, and the notes that escape her tumble over her shoulder.
SHAPE MOTIF: thin little body, big head, legs she has not got used to. COLOUR: cobalt and violet, still pale on the breast."""
import os; os.environ['STAGE'] = '2'
import sys, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from eyes import alive
from fairykit import borrow, stretch, pelt, gleam
G_ = globals(); F4 = 'fairy_04'; M_ = '# ================================================================ '
stretch(G_, F4, 'TAU = 2 * np.pi', "K = Singer('fairy_04')"); K = Singer('fairy_04_s2'); b = K.b; B = b.bone; stretch(G_, F4, "[K.pal(q_, c_p", M_ + 'the body')
# ================================================================ the body: the same bird before it has filled out
stretch(G_, F4, 'K.S, K.L, K.H', M_ + 'thin things', change=[('.42, .2, .92', '.42, .2, 1.02'), ('[.152, .150, .188]', '[.112, .122, .160]'), ('[.136, .136, .118]', '[.098, .112, .096]'), ('.118, .112, .07)', '.082, .080, .06)'), ('.092, .040, .06)', '.066, .030, .05)'),
    ('V(.062, .360, .004), V(.092, .270, .058), V(.088, .172, -.030), V(.092, .018, .012)', 'V(.050, .370, .004), V(.092, .290, .078), V(.080, .176, -.046), V(.104, .018, .010)'), ('l[0], l[1], .056, .034, .04', 'l[0], l[1], .044, .027, .04'), ('WR = V(.128, .486, .040)', 'WR = V(.096, .488, .034)'), ('[.030, .070, .100]', '[.024, .056, .080]')])
stretch(G_, F4, 'SHEETS = []', M_ + 'the fan')
# ================================================================ the tail: a bare quill, and on it three notes that all lean the same way
stretch(G_, F4, 'FT1, FT2 = ', 'for i in range(12)')
note(4, .60, .086, 'fana', .000); note(25, .70, .092, 'ringb', .010); note(47, .56, .082, 'fand', .020, .16)
for i, (ph, L) in enumerate(((-26, .20), (-12, .27), (2, .22), (18, .25), (38, .19))): note(ph, L, .034, ('fanb', 'fana', 'fanc')[i % 3], .030 + .003 * i, .0)      # pin feathers at the root
# ================================================================ feathers, half a mask, the first row of a cape, small wings
stretch(G_, F4, "KU, KV, KZ", M_ + 'the jewel mask', change=[(', V(.128, .010, -.090), V(.060, -.004, -.150)]', ', V(.148, .020, -.040)]'), ('.046)), lambda P, N', '.050)), lambda P, N'), ('lift=lambda P, N: np.where(z_(P) == 2, .10, .16)', 'lift=lambda P, N: np.where(z_(P) == 2, .15, .26)'), ('sway=.08', 'sway=.16'), ('~((z == 3) & (j > 33))', '~((z == 3) & (j > 33)) & (P[:, 1] > .090)'), ('(dh < .285)', '(dh < .240)')])
stretch(G_, F4, 'for row, (rr, As, L, w)', M_ + 'the cape', change=[('np.linspace(-78, 118, 11), .048', 'np.linspace(-78, 22, 6), .050'), ('np.linspace(-58, 92, 8), .064', 'np.linspace(-58, -6, 3), .062'), ('(.046, .010, .080)', '(.050, .002, .120)')])
stretch(G_, F4, 'for row, (y, z, As, L, w)', M_ + 'small wings', change=[('((.470, -.030, (10, 34, 58, 82), .185, .040), (.515, -.012, (0, 22, 44, 66, 88), .165, .037), (.560, .012, (12, 34, 56, 78, 100), .135, .032))', '((.505, -.020, (14, 46, 78), .125, .034), (.545, .004, (0, 34, 70), .095, .028))')])
stretch(G_, F4, 'NW = unit(', M_ + 'the voice', change=[('lerp(.36, .19, a)', 'lerp(.25, .15, a)'), ('lerp(.20, .13, a)', 'lerp(.15, .10, a)')])
# ================================================================ the voice breaks: the ring has gaps, one hoop is bent
stretch(G_, F4, 'K.hard2([h(0, -.006, .150)', 'POSE = dict(')
POSE = dict(chest=[D(-14), D(-3), D(5)], head=[D(0), D(-20), D(8)], jaw=[D(20), 0, 0], waR=[D(4), D(-14), D(26)], waL=[D(4), D(10), D(-20)], tail0=[D(14), D(-4), D(-9)], tail1=[D(-4), 0, D(-5)], l0aR=[D(14), 0, D(-3)], l0aL=[D(14), 0, D(3)])
stretch(G_, F4, 'def posed(p)', M_ + 'painting', change=[('disc(\'wave\', BT + BD * z, BO, r,', "disc('wave', BT + BD * z, unit(BO + V(.0, .30, 0) * (k == 1)), r * .92,"), ('for i in range(7): g = i / 7', 'for i in (0, 1, 2, 4): g = i / 7'), ('NO = 8', 'NO = 5'), ('V(-.560, .660, .060), V(-.560, .560, -.140)', 'V(-.460, .820, .100), V(-.330, .960, -.080)'), ('rg.normal(0, .018, 3)', 'rg.normal(0, .036, 3)'), ('lerp(.050, .150, u)', 'lerp(.055, .110, u)')])
stretch(G_, F4, 'def paint():', M_ + 'the pose')
# ================================================================ the pose: on tiptoe, neck stretched, the tail pulls her to one side
K.pose = POSE
from fairykit import follow; follow(K)      # the fur bends with the skin
from wonder import wonder
wonder(K, trace='ripples', power='note', reach=.14)
K.save(tris=24000)
