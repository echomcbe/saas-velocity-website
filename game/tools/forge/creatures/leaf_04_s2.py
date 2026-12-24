"""LEAF 4, stage 2. HUTANEL, who plays the wise elder with a stick from the wayside.
One idea: he wants to call the spring, but the year is still too big for him: it has only come as far as his right forearm, and the leaves he sends up stagger round the stick instead of streaming.
Clear mark of the family: the ginkgo leaf (a roof for the small one, now the first bark and one small fan on each cheek, at last two great ones) and autumn that turns into spring.
Power: the green hand on the stick. The dry wood blossoms at the top, one single flower far too big for it; the leaves that fell climb up again (Long Call, his voice breaks)
The gangly one: arms far too long, elbows everywhere, big hands and feet, a narrow chest, hair that stands up in the middle."""
import os; os.environ['STAGE'] = '2'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leafkit import regrow
STICK = '''SF = 'fcR'; sp = lambda y, dx=0., dz=0.: SX + SY * y + V(dx, 0, dz)
STEM = [sp(.010, .02, .0), sp(.24, -.045, .020), sp(.50, .045, -.015), sp(.84, -.012, .0), sp(1.12), sp(1.36, .025, .0), sp(1.62, -.055, .015), sp(1.88, .060, -.005), sp(2.14, -.035, .015), sp(2.36, .030, .010), sp(2.52, -.055, .035)]
tube(STEM, [.052, .042, .042, .036, .034, .036, .040, .037, .032, .025, .018], 'trunk', SF, 72, 12, False, .10, 3.2, (0, 0, 1), STAFF)   # not a stick, half a tree: a third longer than he is
for y, dx, dz, r in ((1.62, -.050, .012, .058), (.50, .042, -.012, .054), (2.14, -.030, .012, .044)): egg(sp(y, dx, dz), V(1, 1.10, .94) * r, 'trunk', SF, False, (0, 1, 0), 8, 12, None, STAFF)
for a in (.4, 1.9, 3.3, 4.7): u_ = V(np.sin(a), 0, np.cos(a)); q0 = sp(.0, .02, .0); tube([sp(.150, -.010, .008), sp(.075, .010, .004) + u_ * .034, q0 * V(1, 0, 1) + u_ * .092 + V(0, .028, 0), q0 * V(1, 0, 1) + u_ * (.150 + .03 * np.sin(a * 3)) + V(0, .012, 0)], [.026, .030, .022, .007], 'trunk', SF, 10, 8, False, .05, .8, (0, 0, 1), STAFF)   # torn out with a bit of root, so that it stands
for y, dx, s_, l in ((.70, .02, -1, .085), (1.38, .02, 1, .070), (1.90, .055, 1, .090)): u_ = unit(V(s_, .75, .35)); tube([sp(y, dx), sp(y, dx) + u_ * (.030 + l * .5), sp(y, dx) + u_ * (.030 + l)], [.022, .017, .014], 'trunk', SF, 6, 8, False, .05, .6, (0, 0, 1), STAFF)   # broken off twigs
TW = [[sp(1.62, -.05, .01), sp(1.76, .07, .06), sp(1.93, .18, .07), sp(2.12, .20, .03)], [sp(2.14, -.03, 0), sp(2.24, -.14, .04), sp(2.38, -.21, .05)], [sp(.72, .01, 0), sp(.78, .09, .05), sp(.88, .11, .08)]]
for q, r in zip(TW, (.024, .019, .016)): tube(q, [r, r * .78, r * .55, r * .28], 'trunk', SF, 14, 8, False, .06, 3., (0, 0, 1), STAFF)
def leaves(q, m, l, w):
    C = catmull(q, 30); T = unit3(np.gradient(C, axis=0)); o = []
    for i in range(m): j = int(np.interp(i, [0, max(1, m - 1)], [13, 29])); a = i * 2.4 + rr.uniform(-.3, .3); d = V(np.cos(a), .25, np.sin(a)) + T[j] * (.5 if i < m - 1 else 2.5); o.append((C[j], d, V(0, 1, 0) - V(*d) * .2, l * rr.uniform(.8, 1.15), w * rr.uniform(.85, 1.1)))
    blade(o, 'leafg', SF, STAFF)
for q, m in zip(TW, (5, 3, 2)): leaves(q, m, .145, .036)
def bloom(o, face, r, bone, xf=None, sp_=0., k=5, w=.40, up_=.35):
    face = unit(V(*face)); u = unit(np.cross(face, V(.3, 1, .2))); w_ = np.cross(face, u); blade([(np.asarray(o, float) + (u * np.cos(a) + w_ * np.sin(a)) * r * .10, u * np.cos(a) + w_ * np.sin(a) + face * up_, face, r, r * w) for a in np.arange(k) / k * 2 * pi + sp_], 'bloom', bone, xf, 7, .22, .25)
FT, FN = sp(2.535, -.068, .045), unit(V(-.10, .55, .95)); bloom(FT, FN, .185, SF, STAFF, 0., 6, .36, .22); bloom(FT + FN * .012, FN, .120, SF, STAFF, .52, 6, .36, .62)   # one flower far too big for the stick
for a in np.arange(7) / 7 * 2 * pi: u_ = unit(np.cross(FN, V(.3, 1, .2))); w_ = np.cross(FN, u_); q = FN + (u_ * np.cos(a) + w_ * np.sin(a)) * .38; tube([FT + FN * .01, FT + q * .040, FT + q * .075], [.0035, .0030, .0030], 'vine', SF, 5, 5, False, 0., 0., (0, 0, 1), STAFF); egg(FT + q * .080, V(.0085, .0085, .0085), 'mango', SF, False, (0, 1, 0), 5, 6, None, STAFF)
blade([(FT - FN * .02, d, FN, .120, .032) for d in ((.9, .1, .3), (-.8, -.3, .4), (.1, -.9, .5))], 'leafg', SF, STAFF)
'''
TUFT = '''for i, (a, tl, L_, w_) in enumerate(((0., .00, .56, .040), (.5, .22, .46, .036), (-.6, .20, .48, .036), (1.6, .30, .40, .034), (-1.7, .30, .42, .034), (2.6, .34, .36, .034), (-2.7, .36, .36, .034), (3.14, .30, .40, .034), (1.0, .55, .34, .032), (-1.0, .55, .34, .032), (2.1, .62, .32, .032), (-2.1, .62, .32, .032))):   # the tuft that will not lie down. It never will
    p, n = K.hit(h(0, .06, -.02), V(np.sin(a) * tl * .8, 1, np.cos(a) * tl * .8), .6); lock(p, n + V(np.sin(a), .1, np.cos(a) + .2) * .8, V(np.sin(a) * tl * 1.4 + .10, 1.6, np.cos(a) * tl * 1.4 - .15), L_, w_, ('orange', 'gold', 'red')[i % 3], 'head', False, .5, .10, .010)
'''
regrow(globals(), 'leaf_04', cuts=[
    ("for i, el in enumerate((82, 70, 58, 46, 34)):   # the crown", "for i, th in enumerate(np.radians(np.linspace(80, -58, 11)))", TUFT),
    ("for i, (yq, zq, L_) in enumerate(((-.246, .040, .36)", "lay()\n", ""),
    ("SF = 'fcR'; sp = lambda y", "# leaves that fall off the autumn shoulder", STICK),
], changes=[
    ("K = Beast('leaf_04')", "K = Beast('leaf_04_s2')"),
    # the year has only come as far as his right forearm
    ("return smooth(-.42, .50, P[:, 0] + w * 2 * (noise3(P, 3.5, 2) - .5))", "return smooth(.38, .92, P[:, 0] + w * 1.6 * (noise3(P, 3.5, 2) - .5))"),
    # a narrow body on long limbs
    ("[.27, .23, .24], .10)", "[.195, .195, .190], .09)"), ("[.14, .52, -.30], [.16, .18, .19], .08", "[.10, .53, -.27], [.115, .140, .140], .07"), ("[0, .80, -.07], [.355, .32, .335], .12", "[0, .80, -.075], [.238, .30, .232], .10"),
    ("[0, 1.08, -.02], [.375, .30, .285], .12", "[0, 1.08, -.03], [.268, .27, .215], .10"), ("[0, 1.29, -.05], [.33, .19, .22], .12", "[0, 1.27, -.05], [.248, .17, .170], .10"), ("[.17, 1.17, .14], [.19, .14, .13], .07", "[.115, 1.16, .085], [.130, .110, .100], .06"),
    (".215, .180, .10)", ".135, .130, .08)"), ("b.ell('neck', [0, 1.33, .275], [.178, .176, .160], .06)", "b.ell('neck', [0, 1.36, .215], [.112, .112, .108], .05)"), ("TH_ = V(0, 1.33, .275)", "TH_ = V(0, 1.36, .215)"), ("V(.178, .176, .160); d = np", "V(.112, .112, .108); d = np"), ("(P[:, 1] < 1.52)", "(P[:, 1] < 1.48)"),
    ("S_, E_, W_ = V(.40, 1.32, .01), V(.72, .88, -.02), V(.86, .34, .20)", "S_, E_, W_ = V(.285, 1.30, -.01), V(.700, .800, -.05), V(.930, .230, .20)"),
    ("[.165, .180, .170], .07); b.cap('faR', S_, E_, .125, .092, .06)", "[.112, .122, .116], .06); b.cap('faR', S_, E_, .078, .062, .05)"), ("[.112, .19, .118], .05", "[.074, .20, .078], .04"), ("b.cap('fbR', E_, W_, .092, .062, .05)", "b.cap('fbR', E_, W_, .062, .050, .04)"), ("[.112, .185, .115], .05", "[.074, .20, .076], .04"), ("[.076, .082, .078], .03)", "[.074, .078, .074], .02)"),
    ("A_, N_, F_ = V(.17, .52, -.24), V(.42, .42, .03), V(.34, .135, -.14)", "A_, N_, F_ = V(.125, .545, -.22), V(.330, .440, .050), V(.265, .135, -.10)"), ("b.cap('baR', A_, N_, .155, .105, .08)", "b.cap('baR', A_, N_, .102, .074, .06)"), ("[.135, .19, .140], .05", "[.090, .17, .094], .04"), ("b.cap('bbR', N_, F_, .098, .058, .05)", "b.cap('bbR', N_, F_, .070, .050, .04)"), ("[.092, .130, .092], .04", "[.064, .120, .066], .03"),
    # a rounder head, a shorter muzzle, bigger eyes
    ("K.S, K.L, K.H = 1.35, .4, 1.06", "K.S, K.L, K.H = 1.35, .4, 1.02"), ("e('head', (0, .105, -.045), (.186, .205, .205), .06)", "e('head', (0, .100, -.045), (.190, .200, .205), .06)"),
    ("e('head', (0, -.136, .160), (.124, .080, .118), .045); e('head', (0, -.150, .226), (.094, .048, .070), .04)", "e('head', (0, -.132, .155), (.106, .084, .108), .055); e('head', (0, -.142, .208), (.080, .060, .062), .050)"), ("e('jaw', (0, -.216, .152), (.098, .044, .100), .045); e('jaw', (0, -.210, .222), (.066, .028, .046), .025)", "e('jaw', (0, -.200, .146), (.084, .046, .092), .05); e('jaw', (0, -.198, .200), (.060, .034, .044), .035)"), ("np.interp(a, [0, .04, .062, .078], [1., .95, .70, .20])) * smooth(.084, .070, a)", "np.interp(a, [0, .03, .048, .060], [1., .95, .70, .20])) * smooth(.066, .054, a)"),
    ("e('head', (.027, -.068, .240), (.024, .019, .026), .012); e('head', (0, -.060, .248), (.020, .019, .026), .012)", "e('head', (.025, -.068, .226), (.022, .018, .024), .012); e('head', (0, -.060, .233), (.020, .018, .024), .012)"), ("b.cut('head', h(.024, -.078, .270)", "b.cut('head', h(.023, -.078, .254)"), ("V(.024, -.0735, .262)", "V(.022, -.0730, .247)"),
    ("(.34, -.02, .94), .071, EY_, -8, .012", "(.34, -.02, .94), .084, EY_, -9, .012"), ("slit=.44, tall=.47", "slit=.48, tall=.51"),
    # the first bark on the cheeks, one small fan each
    ("((.262, .128, .060, .066, 13, .022), (.205, .080, .060, .092, 9, .010))", "((.216, .056, .046, .070, 11, .010),)"), ("lim = .186 +", "lim = .172 +"), ("u = np.clip((r - .185) / (.400 * fan(th) * .92 - .185 + .02), 0, 1.15)", "u = np.clip((r - .172) / np.maximum(.115 + .152 * fan(th) - .172, .03), 0, 1.15)"),
    ("ramp(['#5a2f94', '#a83a6a', '#f0602a', '#ffae34', '#ffe88a'], np.clip(u, 0, 1))", "ramp(['#5a2f94', '#7a4a4a', '#b8763a', '#f0a83a', '#ffe88a'], np.clip(u, 0, 1))"), ("ramp(['#5a2f94', '#2a7a8a', '#2fb46a', '#9ae04a', '#f0ffa8'], np.clip(u, 0, 1))", "ramp(['#5a2f94', '#7a5a4a', '#a88a3a', '#b4dc4a', '#f0ffa8'], np.clip(u, 0, 1))"),
    ("* .25, '#b79cf0', 0.", "* .50, '#a68ae4', 0."), ("m_plate, wrinkle, fold, lipline, nostril]", "m_plate, lipline, nostril]"),
    # hair: shorter, thinner, it has not grown into a cloak yet
    ("    kind = kind or ('leaf'", "    L_ = L_ * (.66 if bone[:2] not in ('he',) else .78); w = w * .84; kind = kind or ('leaf'"),
    ("enumerate((.50, .44, .38, .32, .26, .20))", "enumerate((.235, .190, .145, .100, .055))"), ("if x > .42 and abs(z - .01) > .13: continue", "if x > .20 and abs(z - .01) > .10: continue"), ("'chest' if x < .40 else 'faR'", "'chest'"), ("np.arange(.19 if sz > 0 else .03, .50, .060)", "np.arange(.10 if sz > 0 else .03, .25, .050)"), ("'chest' if x < .38 else 'faR'", "'chest'"),
    # the collar: one branch, tied round twice, with a fig that is still green
    ("for s_ in range(3):\n    q = []", "for s_ in range(2):\n    q = []"), ("q.append(p + e_ * .057 * lo * np.sin(ph) + n * .036 * lo * np.sin(2 * ph + .6))", "q.append(p - n * .014 + e_ * .031 * lo * np.sin(ph) + n * .019 * lo * np.sin(2 * ph + .6))"), ("[.0265, .0250, .0275, .0255, .0265]", "[.0165, .0150, .0170, .0155, .0165]"), ("(u * 6 + s_ / 3)", "(u * 5 + s_ / 2)"),
    ("FT = pf + nf * .070 + V(0, -.175, .010); fig(FT, (0, 1, .10), .070, 'chest'); SB = FT + V(0, .078, .008)", "FT = pf + nf * .046 + V(0, -.110, .006); fig(FT, (0, 1, .10), .046, 'chest'); SB = FT + V(0, .051, .005)"), (".165 - .035 * (sx > 0), .044)", ".110 - .024 * (sx > 0), .030)"), ("V(0, .5, 0), .115, .030)", "V(0, .5, 0), .085, .023)"),
    ("K.pal('fig', ['#3a1460', '#7a2a9a', '#c04ab0', '#ff8ac0'], rough=.45)", "K.pal('fig', ['#2f7a3a', '#6ab83f', '#a8d85a', '#c88ac0'], rough=.45)"),
    # pose: an old man's pose on young legs. One hand high on the stick, the other arm so long that the knuckles rest on the ground beside him
    ("turn('spine', eul(.03, .06, 0)); turn('chest', eul(.03, .10, .03)); turn('neck', eul(.02, .12, .0)); turn('head', eul(.03, .14, .07))", "turn('spine', eul(-.05, .05, .05)); turn('chest', eul(-.02, .08, .05)); turn('neck', eul(.06, .10, -.04)); turn('head', eul(-.06, .12, -.10))"),
    ("SX, SY = V(.86, 0, .42), unit(V(.055, 1, -.02)); GP = SX + SY * 1.13", "SX, SY = V(.80, 0, .50), unit(V(.085, 1, -.03)); GP = SX + SY * 1.12"), ("V(.8, -1., -.35), hand)", "V(1., -.35, -.75), hand)"), ("reach('L', V(-.62, W_[1] - .070, .36), V(-.8, .1, -1.), eul(0, -.10, 0))", "reach('L', V(-.80, .265, .30), V(-1., .5, -.6), eul(0, -.20, 0))"),
    # a few leaves stagger up round the stick
    ("WAY = catmull([V(-.50, 1.42, .16), V(-.96, 1.22, .20), V(-1.18, .84, .46), V(-1.00, .44, .92), V(-.42, .24, 1.22), V(.26, .30, 1.26), V(.88, .62, 1.06), V(1.30, 1.12, .78), V(1.38, 1.66, .56), V(1.16, 2.12, .44), V(.84, 2.36, .40), V(.52, 2.42, .36)], 900)", "WAY = catmull([V(-.46, .14, .86), V(-.10, .10, 1.06), V(.40, .22, 1.10), V(.96, .46, .92), V(1.24, .78, .50), V(1.10, 1.10, .16), V(1.22, 1.40, .44), V(1.24, 1.66, .74), V(1.02, 1.90, .80), V(.72, 2.06, .66)], 900)"),
    ("L_ * rr.uniform(.50, .68) / max(.45, seen)", "L_ * rr.uniform(1.0, 1.7) / max(.45, seen)"), ("[.75, .95, 1.25, .95, .60]) * rr.choice", "[.65, .80, .85, .75, .60]) * rr.choice"),
    ("power=(0, 1.33, .46), reach=.40)", "power='fcR', reach=.30)"), ("tris=25500", "tris=22000"),
])
