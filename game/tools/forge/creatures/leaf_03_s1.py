"""LEAF 3, stage 1. FOLIBUD, the bud that has just noticed that it has legs.
One idea: he is still inside. The leaves of his body start at the tail and close round him to the front like a bud, and only his face looks out.
Clear mark of the family: the leaf on the back, here rolled up tight like a new fern leaf, and on its tip one drop of proper blue. (Folivet opens half of it, Foliveer is all sail; the drop moves out of reach.)
Power: the golden light that will one day carry a whole autumn is only a glow in the seams of the bud
Child: a head as big as the bud, round eyes, stubby feet that turn in, a tail like a fern curl. All spring: blossom pink, mint, young green."""
import os; os.environ['STAGE'] = '1'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leafkit import regrow
BUD = '''def bud(a0, a1, th, W, mir, l0, l1, bone='chest', m=20, w=13):
    """One leaf of the bud: starts at the tail, lies on the round body, its tip opens a little round the neck."""
    t = np.linspace(0, 1, m)[:, None]; s = np.linspace(-1, 1, w)[None]; wd = W * np.interp(t, [0, .10, .30, .55, .78, .92, 1.], [.34, .66, .96, 1., .72, .36, .0]); ab = np.abs(s); a = lerp(a0, a1, t) * LEN - ab ** 1.6 * wd * .30 * -1; R = np.interp(np.clip(a / LEN, 0, 1), [0, .16, .34, .55, .78, 1], [.12, .16, .215, .215, .16, .08]); tt = np.radians(th) + s * np.minimum(wd / R, 1.45); li = l0 + l1 * smooth(.55, 1., t) ** 1.6 * (1 - .35 * ab) + ab ** 3 * .010 - .010 * (1 - ab) * (t < .92); sheet(hull(a, tt, li), 'great', bone, mir, .006)
bud(1.02, .10, 0, .115, False, .006, .035); bud(1.02, .12, 62, .120, True, .010, .050); bud(1.00, .17, 122, .115, True, .008, .040); bud(1.00, .24, 180, .110, False, .006, .030)
bud(1.02, .04, 92, .135, True, .016, .036); bud(1.04, .15, 146, .110, True, .012, .034)   # the flanks are shut, the light only shows in the seams
bud(1.20, .74, 64, .085, True, .010, .012, 'hips', 14, 11); bud(1.20, .74, 128, .085, True, .010, .012, 'hips', 14, 11); bud(1.20, .74, 180, .070, False, .010, .012, 'hips', 14, 11)
bud(1.06, .44, 30, .115, True, .022, .040, 'hips'); bud(1.06, .42, 94, .125, True, .026, .045, 'hips'); bud(1.06, .46, 152, .110, True, .022, .035, 'hips')
bud(1.10, .72, 0, .085, False, .036, .040, 'hips', 14, 11); bud(1.10, .70, 62, .090, True, .038, .045, 'hips', 14, 11); bud(1.10, .74, 124, .085, True, .036, .040, 'hips', 14, 11)
'''
SPEAR = '''SM = catmull([V(0, .620, -.040), V(.004, .730, -.062), V(.010, .860, -.070), V(.006, .990, -.050), V(-.010, 1.090, -.006), V(-.026, 1.150, .050)], 60)
def sail(m=60, w=45):
    """The sail as it begins: one leaf wound round itself, the last edge a little loose."""
    t = np.linspace(0, 1, m)[:, None]; T = unit3(np.gradient(SM, axis=0)); A_ = unit3(np.cross(T, V(0, 0, 1))); B_ = np.cross(T, A_); s = np.linspace(0, 1, w)[None]; R = np.interp(t, [0, .10, .30, .55, .80, .95, 1.], [.020, .036, .050, .047, .029, .010, .001]); f = .9 + s * 2 * pi * 1.55 + t * 1.5; r = R * (.62 + .38 * s) + .012 * smooth(.86, 1., s) * np.sin(pi * t); y = -.055 * smooth(.72, 1., s) * np.sin(pi * t) ** .8
    return SM[:, None] + A_[:, None] * (r * np.cos(f))[..., None] + B_[:, None] * (r * np.sin(f))[..., None] + T[:, None] * y[..., None]
'''
regrow(globals(), 'leaf_03', cuts=[
    ("onhull(al(.64), 82, al(1.20)", "# ------------------------------------------------------------------ the sail", BUD),
    ("SM = catmull([V(0, .800, .205)", "SG = sail();", SPEAR),
    ("K.hard2([LINE[34] + V(0, .06, 0)", "# ------------------------------------------------------------------ the hood", "for sg in (1, -1): leafg([V(0, .600, -.030), V(sg * .050, .690, -.040), V(sg * .100, .775, -.062), V(sg * .150, .800, -.100)], V(sg * .6, .7, .3), .040, 'fern', 'chest', False, .30, .30, .03, 5, 12, 7)   # two seed leaves at its foot\n"),
    ("hood(.10, .16, -.06, [", "# cuffs at elbow and knee", "hood(.10, .16, -.07, [(.034, .040, -.030), (.080, .070, -.085), (.105, .060, -.140)], .036, True, (.45, .80, .45), 13, -.30)\n"),
    ("sleeve('faR', S_ + V(.015", "for bn, w, f0 in (('fcR', W_, .30), ('bcR', F_, .22)):\n    for a, W", ""),
    ("for (x, z), hh in (((-.205, .325), .15)", "# ------------------------------------------------------------------ eyes", ""),
], changes=[
    ("K = Beast('leaf_03')", "K = Beast('leaf_03_s1')"),
    ("YEAR = ['#ffc2d4', '#a6f0c4', '#3fcf7c', '#84da38', '#ffd630', '#ff9726', '#f4472e', '#b81d55', '#6a1a6e', '#341250']", "YEAR = ['#ffc2d4', '#b4f4cc', '#7fe6a0', '#52d47c', '#4acb58', '#6ad24a', '#92dc4a', '#bfe85a', '#e6f07a', '#ffd6dc']"),
    # round, short, close to the ground
    ("K.S, K.L, K.H = .60, .4, .84; H = K.H; K.hc = V(0, 1.015, .690); NK = V(0, .760, .385)", "K.S, K.L, K.H = .42, .2, 1.16; H = K.H; K.hc = V(0, .600, .375); NK = V(0, .490, .200)"),
    ("LINE = catmull([V(0, .930, .520), V(0, .850, .455), NK, V(0, .670, .225), V(0, .640, .02), V(0, .640, -.19), V(0, .635, -.40), V(0, .690, -.61)], 90)", "LINE = catmull([V(0, .565, .300), V(0, .525, .255), NK, V(0, .445, .110), V(0, .415, .01), V(0, .410, -.09), V(0, .425, -.19), V(0, .465, -.28)], 90)"),
    ("TC, TR0 = V(0, .620, -1.075), .350; TH1, TH2 = .66 * 2 * pi, 2.45 * 2 * pi", "TC, TR0 = V(0, .470, -.545), .165; TH1, TH2 = 1.75 * 2 * pi, 2.45 * 2 * pi"),
    ("[V(0, .635, -.40), V(0, .690, -.61), V(0, .840, -.79), V(0, .945, -.95), spir(np.array([.28]))[0]]", "[V(0, .425, -.19), V(0, .465, -.28), V(0, .545, -.37), V(0, .610, -.455), spir(np.array([.28]))[0]]"),
    ("[.085, .066, .052, .036, .018])", "[.075, .055, .040, .025, .012])"), ("[.078, .070, .082, .100, .095, .080])", "[.080, .085, .105, .130, .115, .080])"),
    ("S_, E_, W_ = V(.075, .590, .245), V(.285, .420, .140), V(.205, .100, .285); A_, N_, F_ = V(.080, .580, -.370), V(.305, .420, -.215), V(.220, .100, -.395)", "S_, E_, W_ = V(.105, .380, .120), V(.215, .245, .110), V(.175, .092, .200); A_, N_, F_ = V(.105, .370, -.110), V(.225, .240, -.060), V(.190, .092, -.120)"),
    ("(.056, .030, .021)), ('b', 'hips', (A_, N_, F_), (.062, .033, .022))", "(.056, .036, .030)), ('b', 'hips', (A_, N_, F_), (.060, .038, .031))"),
    ("[.092, .092, .140, .172, .145, .095]); hy = np.interp(k, [0, .16, .34, .55, .78, 1], [.095, .100, .170, .205, .165, .095])", "[.125, .160, .215, .215, .165, .085]); hy = np.interp(k, [0, .16, .34, .55, .78, 1], [.125, .155, .205, .205, .160, .085])"),
    # head: round, short snout
    ("h, c, e = K.h, K._c, K._e; K.nz = .42", "h = lambda x, y, z: K.h(x, y, z * .60 if z > 0 else z); c, e = K._c, K._e; K.nz = .30"),
    ("e('head', (0, .014, -.055), (.106, .112, .190), .05)", "e('head', (0, .020, -.045), (.126, .124, .150), .05); e('head', (0, .062, .020), (.112, .096, .118), .06)"),
    ("h(0, -.014, .215), .092 * H, .050 * H, V(0, 1, .1), .92", "h(0, -.014, .215), .098 * H, .060 * H, V(0, 1, .1), .92"), ("h(0, -.030, .432), .050 * H, .015 * H", "h(0, -.026, .432), .060 * H, .024 * H"),
    ("e('head', (.060, -.050, .020), (.050, .054, .125), .05)", "e('head', (.064, -.046, .020), (.062, .058, .105), .05)"), ("h(0, -.066, .215), .080 * H, .042 * H", "h(0, -.066, .215), .086 * H, .054 * H"), ("h(0, -.056, .410), .042 * H, .010 * H", "h(0, -.056, .410), .054 * H, .020 * H"),
    ("K.mouth(-.050, -.03, .43,", "K.mouth(-.050, -.03, .29,"), ("np.clip((.43 - (P[:, 2] - K.hc[2]) / H) / .52, 0, 1)) + .024 * smooth(.19, -.05,", "np.clip((.29 - (P[:, 2] - K.hc[2]) / H) / .38, 0, 1)) + .018 * smooth(.15, -.02,"),
    ("EA = unit(V(.76, .20, .62)); EC = h(.078, .046, .108); ER = .055 * H", "EA = unit(V(.72, .20, .66)); EC = h(.088, .048, .096); ER = .078 * H"),
    ("V(1.45, 1.35, 2.0) * ER, .040)", "V(1.25, 1.20, 1.55) * ER, .040)"), ("V(1.25, 1.15, 1.9) * ER, .045)", "V(1.10, 1.05, 1.5) * ER, .045)"),
    ("wh=.92, up_=.465, dn=.60, k=1.7", "wh=.94, up_=.72, dn=.70, k=2.0"), ("P = [rim(q, 1.12, .09 + .08 * np.sin(q))", "P = [rim(q, 1.12, .12 + .10 * np.sin(q))"), ("ER * .40, 'lidleaf'", "ER * .26, 'lidleaf'"), ("bk * ER * 1.50 + up * ER * .34 - ax * ER * .62", "bk * ER * .85 + up * ER * .20 - ax * ER * .40"), ("(ER * (1.55 + .75", "(ER * (1.38 + .45"),
    ("BP[-1] + V(0, .055, -.090), BP[-1] + V(0, .150, -.215), BP[-1] + V(0, .235, -.390), BP[-1] + V(0, .235, -.580)]", "BP[-1] + V(0, .012, -.050), BP[-1] + V(0, .045, -.105), BP[-1] + V(0, .105, -.145), BP[-1] + V(0, .165, -.130)]"),
    ("cheek([(.060, 1, -.44, .003), (.000, 1, -.50, .004), (-.070, 1, -.46, .005), (-.130, 1, -.36, .008)], [(.034, -.004, -.075), (.066, .000, -.165), (.074, .016, -.250)], .054", "cheek([(.050, 1, -.44, .003), (.000, 1, -.50, .004), (-.060, 1, -.46, .005), (-.100, 1, -.36, .008)], [(.024, -.004, -.040), (.044, .004, -.080)], .042"),
    ("((56, 74, .015, .15), (38, 48, -.008, .205), (18, 20, -.012, .225), (0, -8, .004, .195), (-17, -36, .032, .14))", "((44, 58, -.030, .085), (22, 26, -.042, .105), (0, -6, -.036, .085))"),
    ("V(.026, -.012, .385)) @ rot(28)) / V(.030, .0042, .0125)", "V(.024, -.002, .248)) @ rot(28)) / V(.024, .0046, .0110)"), ("[.05, .14, .24, .42], [.0010, .0026, .0030, .0018]", "[.04, .10, .18, .30], [.0010, .0028, .0032, .0022]"), ("ok = smooth(.055, .150, z)", "ok = smooth(.040, .110, z)"), ("np.where(z < .24, 1.,", "np.where(z < .20, 1.,"), ("V(.100, -.060, .150), axis=1)) * .9)", "V(.112, -.048, .120), axis=1)) * 1.1)"),
    ("AX = np.vstack([catmull([h(0, .0, .46)", "AX = np.vstack([catmull([h(0, .0, .44)"),
    # tail: a fern curl with tiny leaflets
    ("nl = 15", "nl = 13"), ("L_ = np.interp(t, [.1, .3, .6, 1], [.200, .215, .190, .150])", "L_ = np.interp(t, [.1, .3, .6, 1], [.085, .080, .055, .030])"), ("while th < TH2 - 1.5:", "while th < 0:"), ("-np.sin(i * 2 * pi / 3)) * .10)", "-np.sin(i * 2 * pi / 3)) * .05)"),
    ("ball(TC, .034, 'drop', 'orb2')", "ball(SM[-1] + V(-.004, .020, .012), .030, 'drop', 'chest')"),
    ("['#ffe27a', '#ffb422', '#f57a0a', '#b83c06']", "['#fff6b0', '#ffe066', '#d8d84a', '#7cb83c']"), ("+ .5 * (g - .5) - .10, 0, 1)), .80", "+ .5 * (g - .5) - .10, 0, 1)), .42"),
    # no Red Season yet
    ("while sj < 396:", "while sj < 0:"),
    ("a = np.interp(t, [0, .15, .35, .6, .85, 1.], [.30, .36, .47, .62, .78, .92])", "a = np.interp(t, [0, .15, .45, .7, .9, 1.], [.66, .60, .46, .34, .14, .02])"), ("a0 + .10 * (t - .4)", ".72 - .46 * t"),
    ("hull(np.linspace(al(.30), al(.88), 40), np.full(40, np.radians(80.)), np.zeros(40))", "hull(np.linspace(al(.12), al(.50), 40), np.full(40, np.radians(92.)), np.zeros(40))"),
    ("step('R', JF, FN, (.050, .190, .160), (.55, .1, -.25)); step('L', JF, FN, (0., .0, .040)); step('R', JB, BN, (.0, .0, -.050)); step('L', JB, BN, (.0, .0, .100))", "step('R', JF, FN, (.020, .060, .050), (.35, .1, -.15)); step('L', JF, FN, (0., .0, .020)); step('R', JB, BN, (.0, .0, -.020)); step('L', JB, BN, (.0, .0, .030))"),
    ("K.pose = dict(neck=[.02, .42, 0], head=[.03, .66, .09], eyeR=[.0, -.05, 0], eyeL=[-.02, .10, 0], **PO, root=[0, -.72, 0])", "K.pose = dict(neck=[-.04, .22, 0], head=[-.06, .34, .14], eyeR=[-.10, -.02, 0], eyeL=[-.10, .06, 0], **PO, root=[0, -.40, 0])"),
    ("wonder(K, ends=[tailend], shed=[('sail', .62)], into='leaves', flow=[('sail', .30), ('hood', .45)], trace='leaves', power=(0, .90, -.10), reach=.34)", "wonder(K, flow=[('sail', .40)], trace='leaves', power=(0, .46, .06), reach=.14)"),
    ("K.save(res=.0056, tris=34000, head_tex=2.2)", "K.save(res=.0048, tris=24000, head_tex=2.2)"),
])
