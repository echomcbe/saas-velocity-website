"""WATER 3, STAGE 1. OCTIP, the egg-round child that will be Octoracle. Rings, suckers, whirl and paint come from water_03.py, the body is its own.

Power: on the tip of one arm a thimble of water turns round and round. Nobody has shown it how.
ONE IDEA: all eyes and curiosity. One arm shows it something wonderful, another one is, as always, in its mouth.
THE MARK that goes through all three stages: the whirl. Here a thimble, at stage 2 a cup, at stage 3 a bowl between two arms.
WHAT IS STILL A CHILD: a round soft body without neck or hood, giant eyes, eight stubs with curled tips, three uneven rings that climb its little hood and are only learning to see.
RING: the lowest of the three rings on its hood. SHAPE MOTIF: the curl. OUTLINE: a berry on eight little rolled leaves.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(HERE, 'water_03.py')).read(); i0 = S.index('\nimport sys'); PRE = S[:i0].count('\n'); S = S[i0:S.index('\nfrom wonder import')]
def to_(a, b, n=1):
    """One change in the text of the grown one. The old text must be there exactly n times, else the build stops here."""
    global S; assert S.count(a) == n, (S.count(a), a[:120]); S = S.replace(a, b)
to_("Octo('water_03')", "Octo('water_03_s1')"); to_("K.hc = V(0, 1.02, .02)", "K.hc = V(0, .385, .02)"); to_("K.nk = [V(0, .80, 0)]; K.nb = V(0, .7, 0); K.tail = [V(0, .6, -.2)] * 2", "K.nk = [V(0, .27, 0)]; K.nb = V(0, .20, 0); K.tail = [V(0, .18, -.10)] * 2")
to_("V(0, .66, 0)); B('head', 'hips', V(0, .84, 0)); B('mant1', 'head', V(0, 1.22, -.03)); B('mant2', 'mant1', V(0, 1.62, -.14)); B('whirl', 'hips', V(0, .74, .78))", "V(0, .185, 0)); B('head', 'hips', V(0, .260, 0)); B('mant1', 'head', V(0, .500, -.03)); B('mant2', 'mant1', V(0, .690, -.065)); B('whirl', 'hips', V(.465, .500, .235))")
to_("'abcdefghi'", "'abcde'", S.count("'abcdefghi'")); to_("NB = 9; WC = V(0, .745, .800)", "NB = 5; WC, WSC = V(.465, .500, .235), .40")
# the body: an egg with the first little tip of the hood, it already bends back
to_("b.ell('hips', (0, .690, 0), (.265, .185, .265), .10); b.ell('head', (0, .985, .020), (.292, .235, .272), .12)", "b.ell('hips', (0, .180, 0), (.180, .110, .180), .07); b.ell('head', (0, .370, .015), (.264, .218, .248), .10)")
to_(S[S.index("((0, 1.10, -.010)"):S.index("(np.linspace(0, 1, 25))\n")], "((0, .46, -.010), (0, .570, -.028), (0, .680, -.060), (0, .780, -.115), (0, .845, -.200), (0, .850, -.290))], 25); MR = PI(np.linspace(0, 1, 6), [.244, .226, .164, .100, .056, .024])"); to_("MP[i][1] < 1.22 else 'mant1' if MP[i][1] < 1.62", "MP[i][1] < .50 else 'mant1' if MP[i][1] < .69")
to_("b.ell('head', (.225, 1.045, .185), (.112, .108, .112), .06)", "b.ell('head', (.160, .385, .150), (.110, .108, .106), .05)"); to_("b.ell('head', (.150, .900, .185), (.110, .075, .090), .08)", "b.ell('head', (.108, .262, .140), (.098, .068, .090), .07); b.cut('head', V(0, .232, .250), V(.024, .019, .040), .012)")
to_(S[S.index("ARM = dict(ta=Arm([(.085"):S.index("\nfor n, a in ARM.items():\n    par")], """def stub(az, k):      # a short thick arm with a curled tip
    c, s_ = np.cos(np.radians(az)), np.sin(np.radians(az)); return [(s_ * r * k, y, c * r * k) for r, y in ((.100, .180), (.200, .118), (.300, .074), (.395, .058), (.470, .080), (.488, .128), (.448, .150))]
ARM = {n: Arm(stub(az, k), [.078, .075, .066, .052, .037, .024, .012], (0, -1, 0)) for n, az, k in (('ta', 25, 1.), ('tb', 70, 1.02), ('tc', 114, 1.), ('td', 156, .96))}""")
to_("(i, .064 - .0022 * i, .080)", "(i, .046 - .0014 * i, .050)"); to_("(i, max(.036, .064 - .0024 * i), .085)", "(i, max(.024, .046 - .0015 * i), .055)")
to_(S[S.index("((0, 1.285, .310)"):S.index("], 25); BD =")], "((0, .56, .235), (.090, .55, .222), (.170, .53, .170), (.225, .49, .080), (.236, .42, -.020), (.210, .35, -.090), (.160, .28, -.130))"); to_("unit3(BR - V(0, 1.08, -.02))", "unit3(BR - V(0, .42, -.02))"); to_("[.036 * np.interp(q / 24", "[.003 * np.interp(q / 24")
# giant eyes, no crown yet, no flags of skin above the eyes either: they stay under the skin until the next stage
to_("(E_['o'] + (E_['u'] * e_[0] + E_['v'] * e_[1]) * E_['z'])[None], E_['d'])[0];", "(E_['o'] + (E_['u'] * e_[0] + E_['v'] * e_[1]) * E_['z'])[None], E_['d'])[0] - E_['d'] * .070;")
to_("K.pal('foam', ['#e8fffb', '#ffffff', '#ffffff'], glow=(.16, .22))", "K.pal('foam', ['#5fd8d2', '#a8f2ea', '#e8fffb'], glow=(.16, .22))")
to_("K.decal((.262, .028, .262), (.52, .03, .85), .108,", "K.decal((.180, .004, .215), (.50, .04, .86), .124,"); to_("ix, iy, ir = -.02, -.05, .70", "ix, iy, ir = -.02, -.04, .76"); to_(".098, .0165), ((-.52, .92), .052, .0115), ((.70, .84), .064, .0125)", ".034, .0095), ((-.52, .92), .020, .0070), ((.70, .84), .024, .0075)")
to_(S[S.index("for f, L_, r in ((0, .180, .026)"):S.index("\nCOR = np.array(COR)")], "COR.append((0., -9., 0., .01, 0.))")
# three uneven rings climb the front of the little hood, a sleepy one on every arm
to_(S[S.index("for y, a, r in ((1.62, 54, .066)"):S.index("\nfor n, a in ARM.items():\n    s, i = dict(ta=")], ""); to_("((1.55, -15, .040), (1.76, 10, .027), (1.94, -4, .018))", "((.600, -17, .032), (.700, 9, .021), (.780, -5, .013))"); to_("(('tb', .150, -.35, .34, 1), ('tb', .195, .30, .22, -1), ('tb', .125, -.15, .14, -1), ('tc', .150, .20, .26, -1))", "()")
to_("s, i = dict(ta=.42, tb=.29, tc=.27, td=.24)[n] * a.len, 0", "s, i = .46 * a.len, 0"); to_("while s < .90 * a.len", "while s < .50 * a.len"); to_("for q, r in (((.330, .925, .30), .0125), ((.365, .955, .25), .0100), ((.385, .990, .20), .0080)): RING.append((K.drop(K.base, np.array([q]), unit(V(.75, -.05, .65)))[0], r))", "pass"); to_("SW = RING[0][0]", "SW = V(.01, 9., 0)")
# paint measured on this body
to_("(hy - .62) / 1.25", "(hy - .43) / .92"); to_("((x / .36) ** 4 + ((y - .985) / .20) ** 4)", "((x / .28) ** 4 + ((y - .36) / .165) ** 4)"); to_("((x / .16) ** 2 + ((y - .97) / .20) ** 2)", "((x / .13) ** 2 + ((y - .32) / .15) ** 2)"); to_("np.exp(-(br / .026) ** 2) * .45", "np.exp(-(br / .026) ** 2) * 0."); to_("np.exp(-((br - .060) / .022) ** 2) * .35", "np.exp(-((br - .060) / .022) ** 2) * 0.")
to_("WG = rot(0, 24, 0) @ rot(40, 0, 0)", "WG = rot(0, 24, 0) @ rot(24, 0, 0)"); to_("bot.reshape(-1, 3)]) @ G.T + WC", "bot.reshape(-1, 3)]) @ G.T * WSC + WC"); to_("for i in range(9): a = i * 2.4; r = .10 + .020 * i; K.ball(WC + WG @ V(np.cos(a) * r, .075 + .030 * np.sin(i * 1.7) + .012 * i, np.sin(a) * r), .0055 + .0045 * abs(np.sin(i * 2.3))", "for i in range(4): a = i * 2.4; r = .05 + .014 * i; K.ball(WC + WG @ V(np.cos(a) * r, .045 + .018 * i, np.sin(a) * r), .0045 + .0035 * abs(np.sin(i * 2.3))")
# gestures: one arm shows the thimble, one is in the mouth
to_(S[S.index("K.pose = dict(head=[.05, .10, -.09]"):S.index("\n# ------------------------------------------------ arms that bend like water")], """K.pose = dict(head=[-.04, .10, .10], mant1=[.03, 0, .05], mant2=[.03, 0, .06])
gesture('tb', 1, [(.096, .180, .035), (.200, .140, .085), (.310, .165, .140), (.390, .250, .185), (.425, .345, .210), (.445, .435, .215)], (-.4, .8, .3))
gesture('ta', -1, [(-.042, .180, .091), (-.110, .125, .200), (-.160, .115, .300), (-.140, .150, .375), (-.075, .205, .375), (-.020, .238, .318), (.004, .240, .255)], (0, -.9, .3))
gesture('tc', -1, [(-.091, .180, -.041), (-.185, .118, -.075), (-.285, .072, -.085), (-.385, .056, -.050), (-.450, .062, .010), (-.470, .100, .050), (-.440, .130, .060)])""")
# bending
to_("(v[:, 1] < .82)", "(v[:, 1] < .24)"); to_("0, 1) / .040)", "0, 1) / .026)"); to_("(v[:, 1] > .70); hd", "(v[:, 1] > .195); hd"); to_("smooth(.72, .92, yy), smooth(1.18, 1.42, yy), smooth(1.50, 1.80, yy)", "smooth(.20, .31, yy), smooth(.46, .56, yy), smooth(.62, .76, yy)"); to_("smooth(1.26, 1.34, yy)", "smooth(9., 9.1, yy)")
to_("(i + 1) / NB - .055, (i + 1) / NB + .055", "(i + 1) / NB - .09, (i + 1) / NB + .09")
exec(compile('\n' * PRE + S, 'water_03.py', 'exec'))
from wonder import wonder
wonder(K, trace='ripples', power=tuple(WC), reach=.20)
K.save(res=.0046, tris=32000)
