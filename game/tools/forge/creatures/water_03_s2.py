"""WATER 3, STAGE 2. OCTALLY, half grown. Rings, suckers, whirl and paint come from water_03.py, the body is its own.

Power: a whirlpool no larger than a cup spins on the tip of one arm. It can already read in it, but only what will happen in the next three seconds.
ONE IDEA: eight arms, eight opinions. While one of them balances the future, another one has tied itself into a knot and is waiting for help.
THE MARK that goes through all three stages: the whirl. At stage 1 a thimble, here a cup, at stage 3 a bowl between two arms.
WHAT IS STILL A CHILD: arms too long and too thin, a dome that has only begun to rise and to turn plum, buds of coral on the brow where the crown will stand.
RING: the rim of the cup of water. SHAPE MOTIF: the curl. OUTLINE: a small round head on far too much arm, one loop in it.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(HERE, 'water_03.py')).read(); i0 = S.index('\nimport sys'); PRE = S[:i0].count('\n'); S = S[i0:S.index('\nfrom wonder import')]
def to_(a, b, n=1):
    """One change in the text of the grown one. The old text must be there exactly n times, else the build stops here."""
    global S; assert S.count(a) == n, (S.count(a), a[:120]); S = S.replace(a, b)
to_("Octo('water_03')", "Octo('water_03_s2')"); to_("K.hc = V(0, 1.02, .02)", "K.hc = V(0, .775, .02)"); to_("K.nk = [V(0, .80, 0)]; K.nb = V(0, .7, 0); K.tail = [V(0, .6, -.2)] * 2", "K.nk = [V(0, .60, 0)]; K.nb = V(0, .52, 0); K.tail = [V(0, .45, -.15)] * 2")
to_("V(0, .66, 0)); B('head', 'hips', V(0, .84, 0)); B('mant1', 'head', V(0, 1.22, -.03)); B('mant2', 'mant1', V(0, 1.62, -.14)); B('whirl', 'hips', V(0, .74, .78))", "V(0, .49, 0)); B('head', 'hips', V(0, .63, 0)); B('mant1', 'head', V(0, .92, -.02)); B('mant2', 'mant1', V(0, 1.13, -.07)); B('whirl', 'hips', V(.64, 1.02, .36))")
# the body: a dome that begins to rise
to_("b.ell('hips', (0, .690, 0), (.265, .185, .265), .10); b.ell('head', (0, .985, .020), (.292, .235, .272), .12)", "b.ell('hips', (0, .505, 0), (.205, .145, .205), .08); b.ell('head', (0, .755, .020), (.248, .205, .236), .10)")
to_(S[S.index("((0, 1.10, -.010)"):S.index("(np.linspace(0, 1, 25))\n")], "((0, .86, -.005), (0, 1.00, -.020), (0, 1.13, -.050), (0, 1.25, -.105), (0, 1.33, -.190), (0, 1.34, -.280))], 25); MR = PI(np.linspace(0, 1, 6), [.214, .236, .222, .158, .080, .022])"); to_("MP[i][1] < 1.22 else 'mant1' if MP[i][1] < 1.62", "MP[i][1] < .92 else 'mant1' if MP[i][1] < 1.13")
to_("b.ell('head', (.225, 1.045, .185), (.112, .108, .112), .06)", "b.ell('head', (.190, .805, .158), (.102, .100, .102), .05)"); to_("b.ell('head', (.150, .900, .185), (.110, .075, .090), .08)", "b.ell('head', (.126, .685, .158), (.096, .066, .080), .07)")
to_(S[S.index("ta=Arm([(.085"):S.index("\nfor n, a in ARM.items():\n    par")], """ta=Arm([(.070, .500, .150), (.220, .385, .340), (.430, .300, .500), (.620, .340, .700), (.620, .460, .920), (.460, .500, 1.000), (.320, .490, .930)], [.080, .070, .052, .040, .031, .022, .010], (-.9, -.45, .1)),
           tb=Arm([(.150, .510, .065), (.370, .430, .170), (.620, .460, .240), (.800, .620, .250), (.870, .830, .210), (.970, .970, .190), (1.090, .930, .190), (1.100, .830, .200), (1.030, .810, .200)], [.080, .074, .061, .047, .037, .028, .021, .014, .008], (0, -1, 0)),
           tc=Arm([(.150, .500, -.065), (.370, .290, -.100), (.580, .108, -.040), (.830, .057, .090), (1.030, .045, .280), (1.080, .036, .500), (.970, .029, .650), (.840, .023, .600), (.850, .019, .520)], [.084, .080, .067, .053, .041, .031, .023, .015, .008], (-.2, -1, 0)),
           td=Arm([(.065, .500, -.155), (.190, .280, -.360), (.340, .098, -.560), (.570, .054, -.740), (.820, .042, -.800), (1.000, .033, -.690), (1.000, .026, -.540), (.900, .021, -.500), (.860, .017, -.560)], [.084, .078, .064, .050, .038, .029, .021, .014, .008], (0, -1, .2)))""")
to_("WC = V(0, .745, .800)", "WC, WSC = V(.64, 1.02, .36), .60"); to_("(i, .064 - .0022 * i, .080)", "(i, .049 - .0017 * i, .060)"); to_("(i, max(.036, .064 - .0024 * i), .085)", "(i, max(.026, .049 - .0018 * i), .065)")
to_(S[S.index("((0, 1.285, .310)"):S.index("], 25); BD =")], "((0, .968, .262), (.098, .958, .244), (.186, .920, .184), (.250, .860, .086), (.264, .770, -.020), (.236, .680, -.095), (.172, .610, -.142))"); to_("unit3(BR - V(0, 1.08, -.02))", "unit3(BR - V(0, .81, -.02))"); to_("[.036 * np.interp(q / 24", "[.022 * np.interp(q / 24")
# the eyes a little larger, the crown only buds
to_("K.decal((.262, .028, .262), (.52, .03, .85), .108,", "K.decal((.222, .028, .226), (.52, .03, .85), .106,"); to_(".098, .0165), ((-.52, .92), .052, .0115), ((.70, .84), .064, .0125)", ".074, .0135), ((-.52, .92), .036, .0095), ((.70, .84), .046, .0100)")
to_("((0, .180, .026), (.140, .150, .024), (.270, .120, .021), (.385, .086, .018), (.485, .054, .0145))", "((0, .056, .0165), (.150, .040, .0155), (.270, .052, .0150), (.385, .034, .0130), (.485, .026, .0110))"); to_("* rg.uniform(.92, 1.10), r, 0, sd", "* rg.uniform(.92, 1.10), r, 1, sd")
# the rings
to_("V(0, .1, 1))[0], .036)]" if "V(0, .1, 1))[0], .036)]" in S else "np.array([[0, 1.175, .33]]), V(0, .1, 1))[0], .036)]", "V(0, .1, 1))[0], .029)]"); to_("np.array([[0, 1.175, .33]])", "np.array([[0, .888, .33]])")
to_(S[S.index("((1.62, 54, .066)"):S.index("): j = int(np.argmin(np.abs(MP")], "((1.15, 58, .046), (1.00, 92, .030), (1.13, 122, .030), (1.26, 78, .018), (.99, 148, .026), (1.24, 140, .018)"); to_("(((.330, .925, .30), .0125), ((.365, .955, .25), .0100), ((.385, .990, .20), .0080))", "(((.272, .700, .25), .0095), ((.300, .725, .21), .0075))")
# paint measured on this body
to_("(hy - .62) / 1.25", "(hy - .52) / 1.02"); to_("((x / .36) ** 4 + ((y - .985) / .20) ** 4)", "((x / .30) ** 4 + ((y - .745) / .165) ** 4)"); to_("((x / .16) ** 2 + ((y - .97) / .20) ** 2)", "((x / .14) ** 2 + ((y - .73) / .17) ** 2)"); to_("D = A - SW; a_, b_", "D = (A - SW) * 1.55; a_, b_"); to_("smooth(1.18, 1.30, y) * body", "smooth(.90, .98, y) * body"); to_("body * smooth(1.2, 1.5, y); K.cut", "body * smooth(.9, 1.1, y); K.cut")
to_("WG = rot(0, 24, 0) @ rot(40, 0, 0)", "WG = rot(0, 24, 0) @ rot(27, 0, 0)"); to_("bot.reshape(-1, 3)]) @ G.T + WC", "bot.reshape(-1, 3)]) @ G.T * WSC + WC"); to_("K.ball(WC + WG @ V(np.cos(a) * r, .075 + .030 * np.sin(i * 1.7) + .012 * i, np.sin(a) * r), .0055 + .0045 * abs(np.sin(i * 2.3))", "K.ball(WC + WG @ V(np.cos(a) * r, .075 + .030 * np.sin(i * 1.7) + .012 * i, np.sin(a) * r) * .75, .0045 + .0040 * abs(np.sin(i * 2.3))")
# gestures: one arm balances the cup, one has tied itself into a real overhand knot
to_(S[S.index("K.pose = dict(head=[.05, .10, -.09]"):S.index("\n# ------------------------------------------------ arms that bend like water")], """K.pose = dict(head=[-.02, .14, .12], mant1=[.05, -.06, .07], mant2=[-.04, -.30, .14])
gesture('tb', 1, [(.150, .510, .065), (.360, .400, .160), (.600, .360, .220), (.810, .420, .260), (.910, .580, .290), (.850, .720, .310), (.735, .765, .330), (.665, .835, .345), (.640, .900, .345)], (-.3, .9, .2))
NQ = np.stack([V(.94, 0, -.34), UP, V(.34, 0, .94)]); kt = np.pi / 3 + np.linspace(.42, TAU - .42, 17); KNOT = np.stack([np.sin(kt) + 2 * np.sin(2 * kt), np.cos(kt) - 2 * np.cos(2 * kt), -np.sin(3 * kt)], 1) * .037 @ NQ + V(-.330, .330, .640)      # a trefoil, opened on the side of the body
gesture('ta', -1, [(-.070, .500, .150), (-.150, .430, .320), (-.190, .410, .470)] + [tuple(q) for q in KNOT] + [tuple(KNOT[-1] + (KNOT[-1] - KNOT[-2]) * 1.6 + V(0, .03, 0))])
gesture('tc', 1, [(.150, .500, -.065), (.340, .270, .010), (.530, .104, .140), (.700, .057, .330), (.710, .046, .550), (.590, .038, .720), (.440, .052, .770), (.350, .125, .775), (.355, .215, .765), (.435, .235, .755)])
gesture('tc', -1, [(-.150, .500, -.065), (-.380, .300, -.080), (-.610, .110, -.100), (-.870, .058, -.030), (-1.110, .047, .060), (-1.320, .038, .170), (-1.400, .032, .340), (-1.310, .026, .480), (-1.180, .022, .450)])""")
to_("NB = 9; WC", "UP = V(0, 1, 0); NB = 9; WC")
# bending
to_("(v[:, 1] < .82)", "(v[:, 1] < .60)"); to_("0, 1) / .040)", "0, 1) / .032)"); to_("(v[:, 1] > .70); hd", "(v[:, 1] > .53); hd"); to_("smooth(.72, .92, yy), smooth(1.18, 1.42, yy), smooth(1.50, 1.80, yy)", "smooth(.54, .69, yy), smooth(.88, 1.04, yy), smooth(1.06, 1.22, yy)"); to_("smooth(1.26, 1.34, yy)", "smooth(.93, .99, yy)")
exec(compile('\n' * PRE + S, 'water_03.py', 'exec'))
from wonder import wonder
wonder(K, trace='ripples', power=tuple(WC), reach=.28)
K.save(res=.0056, tris=46000)
