"""LEAF 3, stage 2. FOLIVET, the climber who has taken his first colours and put them on in a hurry.
One idea: the great leaf on his back is only half open. One side is already a sail, the other still rolled up like a letter, and the green has gone yellow in patches.
Clear mark of the family: the leaf on the back (rolled up, half open, full sail) and the drop of proper blue (on the tip of the bud, on the tip of the tail, out of reach in the heart of the spiral).
Power: the golden light between his leaves gets out along the open edge and lifts a handful of leaves off it; they fly half a turn and are yellow before they fall (Red Season, just beginning)
The restless one: thin legs, too long, a head he has not grown into, one eye that always looks somewhere else, a crest like uncombed hair."""
import os; os.environ['STAGE'] = '2'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leafkit import regrow
SAIL = '''SM = catmull([V(0, .770, .120), V(.004, .905, .105), V(.014, 1.070, .040), V(.026, 1.240, -.070), V(.030, 1.390, -.230), V(.018, 1.490, -.420), V(.0, 1.520, -.560)], 90)
def sail(m=90, w=41, nv=7.5):
    """Half a sail: behind the midrib the leaf lies open, in front of it it is still wound up."""
    t = np.linspace(0, 1, m); T = unit3(np.gradient(SM, axis=0)); S = unit3(np.cross(V(1, 0, 0), T)); s = np.linspace(-1, 1, w); lob = np.cos(2 * pi * nv * (t - .02)); up = np.interp(t, [0, .06, .18, .36, .55, .74, .88, 1.], [.03, .12, .24, .310, .300, .210, .100, .0]); dn = np.interp(t, [0, .06, .18, .36, .55, .74, .88, 1.], [.02, .07, .16, .260, .290, .220, .100, .0]); g = np.zeros((m, w, 3))
    for i in range(m):
        for sg, wd0 in ((-1, up[i]), (1, dn[i])):
            wd = wd0 * (1 + (.09 * lob[i] if sg > 0 else 0)); n_ = 160; u = np.linspace(0, wd, n_); kp = (smooth(.18, .46, u / max(wd, 1e-4)) * 1 / (.021 + .030 * np.sin(pi * min(1., t[i] * 1.05)) ** .8) if sg < 0 else np.full(n_, 1.1 + 2.2 * smooth(.6, 1., t[i]))); th = np.cumsum(kp) * (u[1] - u[0]); cx, cy = np.cumsum(np.cos(th)) * (u[1] - u[0]), np.cumsum(np.sin(th)) * (u[1] - u[0])
            for j in np.nonzero(np.sign(s) == sg)[0]: a = abs(s[j]); k = int(a * (n_ - 1)); g[i, j] = SM[i] + S[i] * sg * cx[k] + V(1, 0, 0) * (cy[k] + (.004 * a if sg < 0 else -.010 * np.sin(2 * pi * nv * (t[i] - .02)) * a ** 1.5)) + T[i] * (a ** 1.5 * wd * (.10 if sg < 0 else .42))
        g[i, w // 2] = SM[i]
    return g
'''
regrow(globals(), 'leaf_03', cuts=[
    ("SM = catmull([V(0, .800, .205)", "SG = sail();", SAIL),
    ("for a0, th, a1, W, l1 in ((-.13, 36, .15,", "# ------------------------------------------------------------------ the sail", "for a0, th, a1, W, l1 in ((-.10, 30, .26, .050, .150), (-.09, 84, .24, .050, .130), (-.09, 134, .22, .046, .120)): onhull(al(a0), th, al(a1), th + 9, W, 'neck', .020, l1, 0., 12, 7, 5)   # a mane that sticks out\n"),
    ("hood(.10, .16, -.06, [", "pj = lambda z:", "hood(.10, .16, -.04, [(.030, .070, -.050), (.075, .150, -.130), (.125, .205, -.215)], .040, True, (.45, .60, .65), 16, -.30)\nhood(.05, .17, .00, [(.010, .075, -.020), (.034, .165, -.060), (.050, .250, -.090)], .030, True, (.55, .30, .80), 14, -.30)\nhood(.16, .06, -.10, [(.045, .030, -.050), (.115, .062, -.130), (.170, .062, -.215)], .038, True, (.60, .55, .55), 14, -.30)\nhood(.16, -.05, -.08, [(.040, -.012, -.060), (.090, -.030, -.140), (.115, -.050, -.215)], .036, True, (.85, .20, .45), 13, -.30)   # hair that stands where it wants\n"),
    ("for (x, z), hh in (((-.205, .325), .15)", "# ------------------------------------------------------------------ eyes", ""),
], changes=[
    ("K = Beast('leaf_03')", "K = Beast('leaf_03_s2')"),
    ("YEAR = ['#ffc2d4', '#a6f0c4', '#3fcf7c', '#84da38', '#ffd630', '#ff9726', '#f4472e', '#b81d55', '#6a1a6e', '#341250']", "YEAR = ['#ffc2d4', '#a6f0c4', '#38c878', '#52cc4c', '#86d63a', '#c8e034', '#ffd630', '#ffb22a', '#fb8a2a', '#e85a34']"),
    # lanky: short body, long thin legs, big head
    ("K.S, K.L, K.H = .60, .4, .84; H = K.H; K.hc = V(0, 1.015, .690); NK = V(0, .760, .385)", "K.S, K.L, K.H = .62, .3, .86; H = K.H; K.hc = V(0, .995, .520); NK = V(0, .775, .265)"),
    ("LINE = catmull([V(0, .930, .520), V(0, .850, .455), NK, V(0, .670, .225), V(0, .640, .02), V(0, .640, -.19), V(0, .635, -.40), V(0, .690, -.61)], 90)", "LINE = catmull([V(0, .920, .370), V(0, .850, .325), NK, V(0, .705, .150), V(0, .675, .02), V(0, .665, -.11), V(0, .660, -.24), V(0, .700, -.37)], 90)"),
    ("TC, TR0 = V(0, .620, -1.075), .350; TH1, TH2 = .66 * 2 * pi, 2.45 * 2 * pi", "TC, TR0 = V(0, .690, -.800), .250; TH1, TH2 = 1.32 * 2 * pi, 2.45 * 2 * pi"),
    ("[V(0, .635, -.40), V(0, .690, -.61), V(0, .840, -.79), V(0, .945, -.95), spir(np.array([.28]))[0]]", "[V(0, .660, -.24), V(0, .700, -.37), V(0, .800, -.49), V(0, .895, -.62), spir(np.array([.28]))[0]]"),
    ("[.085, .066, .052, .036, .018])", "[.066, .048, .036, .024, .010])"), ("[.078, .070, .082, .100, .095, .080])", "[.056, .050, .058, .070, .068, .062])"),
    ("S_, E_, W_ = V(.075, .590, .245), V(.285, .420, .140), V(.205, .100, .285); A_, N_, F_ = V(.080, .580, -.370), V(.305, .420, -.215), V(.220, .100, -.395)", "S_, E_, W_ = V(.060, .640, .165), V(.285, .490, .060), V(.195, .100, .235); A_, N_, F_ = V(.062, .625, -.215), V(.300, .500, -.060), V(.205, .100, -.270)"),
    ("(.056, .030, .021)), ('b', 'hips', (A_, N_, F_), (.062, .033, .022))", "(.044, .023, .017)), ('b', 'hips', (A_, N_, F_), (.048, .025, .018))"),
    ("[.092, .092, .140, .172, .145, .095]); hy = np.interp(k, [0, .16, .34, .55, .78, 1], [.095, .100, .170, .205, .165, .095])", "[.066, .068, .098, .118, .104, .070]); hy = np.interp(k, [0, .16, .34, .55, .78, 1], [.070, .076, .120, .145, .120, .074])"), ("R = .155; a = lerp", "R = .110; a = lerp"),
    ("al(1.20), 66, .100, 'hips', .006, .070", "al(1.20), 66, .076, 'hips', .006, .062"), ("146, .070, 'spine', .012, .060", "146, .052, 'spine', .012, .060"), ("162, .050, 'spine', .004, .045", "162, .038, 'spine', .004, .045"), ("40, .104, 'chest', .022, .085, -.16", "40, .080, 'chest', .018, .085, -.16"), ("118, .092, 'chest', .020, .075, .14", "118, .070, 'chest', .016, .075, .14"),
    ("((.05, 40, .40, .064), (.04, 88, .40, .070), (.03, 136, .34, .060))", "((.05, 40, .44, .052), (.04, 88, .44, .056), (.03, 136, .38, .048))"), ("((-.10, 16, .24, .050), (.03, 12, .42, .056), (-.085, 60, .20, .050), (-.085, 108, .20, .052), (-.080, 154, .17, .050))", "((-.10, 16, .24, .040), (.03, 12, .42, .044), (-.085, 60, .22, .040), (-.085, 108, .22, .042), (-.080, 154, .19, .040))"),
    ("K.hard2([LINE[34] + V(0, .06, 0), SM[3], SM[14], SM[35], SM[59], SM[84]], [.034, .028, .021, .015, .010, .004]", "K.hard2([LINE[32] + V(0, .04, 0), SM[3], SM[12], SM[30], SM[52], SM[74]], [.026, .022, .017, .012, .008, .003]"),
    ("V(0, .150, -.215), BP[-1] + V(0, .235, -.390), BP[-1] + V(0, .235, -.580)]", "V(0, .150, -.150), BP[-1] + V(0, .250, -.230), BP[-1] + V(0, .335, -.265)]"), ("'mask', 'head', False, -.34, .30, .02, 7, 42, 11, ([0, .05, .12, .20, .30, .38, .46, .56, .70, .84, .94, 1.], [.0, .10, .17, .22, .26, .30, .46, .80, 1., .70, .30, .0])", "'mask', 'head', False, -.34, .30, .02, 7, 42, 11, ([0, .05, .12, .20, .30, .38, .46, .56, .70, .84, .94, 1.], [.0, .10, .17, .22, .26, .30, .36, .46, .52, .40, .20, .0])"),
    ("(.05, .0, -.06), .075, .062, (.5, 1., .35)", "(.05, .0, -.06), .075, .046, (.5, 1., .35)"), ("(.05, .0, .05), .085, .072, (.5, 1., .2)", "(.05, .0, .05), .085, .052, (.5, 1., .2)"), (".050, .040, (1., .25, .0), .006)", ".050, .030, (1., .25, .0), .006)"), (".055, .044, (1., .25, .0), .006)", ".055, .032, (1., .25, .0), .006)"),
    # the tail: whole, one loose roll, on its tip the blue drop
    ("nl = 15", "nl = 17"), ("L_ = np.interp(t, [.1, .3, .6, 1], [.200, .215, .190, .150])", "L_ = np.interp(t, [.1, .3, .6, 1], [.130, .135, .100, .050])"), ("while th < TH2 - 1.5:", "while th < 0:"),
    ("-np.sin(i * 2 * pi / 3)) * .10)", "-np.sin(i * 2 * pi / 3)) * .06)"), ("ball(TC, .034, 'drop', 'orb2')", "ball(TP[-1] - V(0, .036, 0), .024, 'drop', 'orb2')"),
    # a handful of leaves, half a turn
    ("sj, nb = 3., 0", "sj, nb = 40., 0"), ("while sj < 396:", "while sj < 176:"), ("(186, 1.00, 1.80), (140, .98, 1.94), (90, .92, 1.98), (45, .98, 1.90), (0, 1.06, 1.70), (-45, 1.04, 1.42), (-90, 1.00, 1.16)", "(186, .52, 1.56), (140, .60, 1.66), (90, .66, 1.64), (45, .72, 1.52), (0, .78, 1.34), (-45, .80, 1.12), (-90, .82, .92)"), ("L_ = .200 * near", "L_ = .135 * near"), ("if not free(p, .44)", "if not free(p, .34)"), ("k * 1.02 + .10 * (g_ - .5)", "(k - .08) * 1.75 + .10 * (g_ - .5)"),
    # the glow stays in the slits of the slim body, the veins of the great leaves stay sharp
    ("smooth(.120, .108, np.hypot(d, A[:, 0] * .55))", "smooth(.080, .070, np.hypot(d, A[:, 0] * .55))"), ("/ .050) ** 2); c_ = mix(c_, X('#ffd86a'), gl * .55); em = em + X('#ffa628') * (gl * .85)", "/ .024) ** 2); c_ = mix(c_ * (1 - .22 * smooth(.10, .55, a_) * (1 - vn))[:, None], X('#ffd86a'), gl * .45); em = em * .55 + X('#ffa628') * (gl * .45)"),
    # face: bigger, rounder eyes; the blossom behind them is just opening
    ("ER = .055 * H", "ER = .062 * H"), ("wh=.92, up_=.465, dn=.60, k=1.7", "wh=.92, up_=.56, dn=.64, k=1.8"),
    ("((56, 74, .015, .15), (38, 48, -.008, .205), (18, 20, -.012, .225), (0, -8, .004, .195), (-17, -36, .032, .14))", "((48, 62, .005, .105), (26, 30, -.010, .135), (4, 0, -.004, .115))"),
    # green that has gone yellow in patches
    ("d, j = AK.query(P * V(0, 1, 1), workers=-1); a = AV[j]\n", "d, j = AK.query(P * V(0, 1, 1), workers=-1); a = AV[j] + .26 * smooth(.56, .63, noise3(P * V(1, 1, .8) + 5.1, 9., 2)) * smooth(.24, .32, AV[j]) * smooth(.95, .75, AV[j])\n"),
    ("a = np.interp(t, [0, .15, .35, .6, .85, 1.], [.30, .36, .47, .62, .78, .92])", "a = np.interp(t, [0, .15, .35, .6, .85, 1.], [.24, .28, .36, .50, .66, .80]) + .24 * smooth(.55, .63, noise3(P * V(.3, 1, 1) + 2.2, 6.5, 2)) * smooth(.05, .2, t)"),
    # it reaches for something blue
    ("step('R', JF, FN, (.050, .190, .160), (.55, .1, -.25))", "step('R', JF, FN, (.060, .330, .170), (.75, .1, -.35))"),
    ("K.pose = dict(neck=[.02, .42, 0], head=[.03, .66, .09], eyeR=[.0, -.05, 0], eyeL=[-.02, .10, 0], **PO, root=[0, -.72, 0])", "K.pose = dict(neck=[-.10, .34, 0], head=[-.02, .56, -.12], eyeR=[.02, -.04, 0], eyeL=[-.42, .30, 0], **PO, root=[0, -.72, 0])"),
    ("wonder(K, ends=[tailend], shed=[('sail', .62)], into='leaves', flow=[('sail', .30), ('hood', .45)], trace='leaves', power=(0, .90, -.10), reach=.34)", "wonder(K, shed=[('sail', .78)], into='leaves', flow=[('sail', .30), ('hood', .45)], trace='leaves', power=(0, .80, -.05), reach=.24)"),
    ("K.save(res=.0056, tris=34000, head_tex=2.2)", "K.save(res=.0054, tris=30000, head_tex=2.2)"),
])
