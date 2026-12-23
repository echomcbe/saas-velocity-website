"""WATER 5, STAGE 2. LUTRANDE, half grown. The tools and the paint come from water_05.py, the body is its own.

Power: the whole tail is running water now, and the shell it has found gives water by itself: it drips from the rim like from a roof after rain.
ONE IDEA: it wears the shell of the river duelist it wants to become. The shell is two sizes too big, so every bow turns into a stumble, and it bows to everybody, also to ducks.
THE MARK that goes through all three stages: the amber pebble that is alight. At stage 1 in the paws, here it has slipped into the root of the tail and rolls there, at stage 3 it travels through the whole body.
WHAT IS STILL A CHILD: four thin legs of fur, a body too long for them, fins on the wrists as small as mittens, one ear always bent by the shell.
RING: the rim of the shell. SHAPE MOTIF: the scallop fan. OUTLINE: a long low bow with a round roof on top, a rising stream behind.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(HERE, 'water_05.py')).read(); i0 = S.index('\nimport sys'); PRE = S[:i0].count('\n'); S = S[i0:S.index('\nfrom wonder import')]
def to_(a, b, n=1):
    """One change in the text of the grown one. The old text must be there exactly n times, else the build stops here."""
    global S; assert S.count(a) == n, (S.count(a), a[:120]); S = S.replace(a, b)
to_("Otter('water_05')", "Otter('water_05_s2')"); to_("K.H = H = .80; K.hc = V(0, 1.015, .860)", "K.H = H = .84; K.hc = V(0, .868, .750)")
# the body: long, low and thin
to_(S[S.index('ST = np.array(['):S.index('\nNU = 641')], "ST = np.array([(.760, .632, .122, .124), (.655, .540, .124, .128), (.548, .400, .136, .144), (.500, .220, .138, .148), (.518, .020, .128, .138), (.556, -.190, .124, .134), (.572, -.400, .128, .140), (.540, -.600, .138, .146), (.470, -.780, .134, .134), (.400, -.960, .104, .102), (.345, -1.150, .086, .084), (.330, -1.350, .074, .072), (.370, -1.540, .066, .064), (.470, -1.690, .058, .056), (.610, -1.760, .050, .049), (.730, -1.700, .040, .039), (.760, -1.580, .022, .022)])")
to_("river(b, 0, 5.1, lambda u: float(np.interp(u, [0, 2.9, 3.3, 3.8, 5.1], [1., 1., .84, .46, .04])))", "river(b, 0, 10.2, lambda u: float(np.interp(u, [0, 7.9, 8.5, 9.1, 10.2], [1., 1., .86, .50, .04])))")
to_("b.ell('chest', (.095, .580, .400), (.100, .140, .140), .07); b.ell('chest', (0, .500, .430), (.110, .085, .155), .07)", "b.ell('chest', (.076, .480, .352), (.082, .118, .118), .06); b.ell('chest', (0, .415, .372), (.090, .070, .130), .06)")
to_("FA, FB, FC, FT = V(.132, .560, .390), V(.218, .350, .270), V(.218, .108, .400), V(.218, .040, .510); HA, HB, HC_, HT_ = V(.128, .500, -.800), V(.235, .300, -.610), V(.222, .098, -.835), V(.240, .040, -.640)", "FA, FB, FC, FT = V(.110, .455, .345), V(.172, .285, .245), V(.172, .098, .350), V(.172, .036, .445); HA, HB, HC_, HT_ = V(.100, .470, -.690), V(.188, .292, -.545), V(.180, .096, -.740), V(.194, .036, -.640)")
to_("b.cap('faR', FA, FB, .096, .064, .06); b.ell('faR', lerp(FA, FB, .45), (.080, .125, .092), .05, align(FB - FA)); b.cap('fbR', FB, FC, .064, .040, .03); b.ell('fbR', lerp(FB, FC, .34), (.066, .110, .064), .04, align(FC - FB))", "b.cap('faR', FA, FB, .074, .050, .05); b.ell('faR', lerp(FA, FB, .45), (.062, .100, .072), .05, align(FB - FA)); b.cap('fbR', FB, FC, .050, .034, .03); b.ell('fbR', lerp(FB, FC, .34), (.050, .086, .050), .04, align(FC - FB)); b.cap('baR', HA, HB, .092, .054, .06); b.ell('baR', lerp(HA, HB, .40), (.076, .124, .104), .06, align(HB - HA)); b.cap('bbR', HB, HC_, .052, .034, .03); b.ell('bbR', lerp(HB, HC_, .28), (.050, .078, .056), .04, align(HC_ - HB))")
to_("foot(b, 'fcR', FC, FT, .084, .047, 19)", "foot(b, 'fcR', FC, FT, .080, .043, 19); foot(b, 'bcR', HC_, HT_, .088, .042, 18)")
# the head: eyes larger, plume and cheek locks shorter
to_(".080, ES, 9, 0, dict(", ".080, ES, 8, 0, dict("); to_("ES = [(-1, -.02), (-.76, .30), (-.36, .50), (.12, .56), (.62, .44), (1.05, .13), (.80, -.26), (.30, -.48), (-.26, -.50), (-.74, -.32)]", "ES = [(-1, -.03), (-.77, .34), (-.34, .50), (.16, .55), (.68, .42), (1.04, .08), (.80, -.34), (.30, -.57), (-.27, -.58), (-.76, -.38)]")
to_("((-.036, 106, .150, .025), (-.084, 102, .185, .029), (-.128, 96, .140, .022))", "((-.044, 106, .105, .021), (-.090, 101, .130, .024))"); to_("(0, -.10, -1), .250, .030, 'plume', .07, .17, False)", "(.10, .55, -.80), .150, .028, 'plume', .10, .22, False)"); to_("(x * 2.6, -.14, -1), l, w, 'plume', .06, tp)", "(x * 2.6, .36, -.85), l, w, 'plume', .06, tp)"); to_("((.040, .00, .215, .026, .14), (.082, -.03, .165, .022, .11))", "((.036, .00, .125, .021, .20), (.078, -.03, .092, .018, .16))")
to_("tuft(FB, (.35, .15, -1), (.4, .1, -1), .085, .019, 'fbR')", "tuft(FB, (.35, .15, -1), (.4, .1, -1), .060, .015, 'fbR')")
to_("(-.050, .190, .34, .0034), (-.080, .240, .06, .0042), (-.110, .180, -.28, .0032)", "(-.050, .140, .34, .0032), (-.080, .175, .06, .0038), (-.110, .130, -.28, .0030)")
# wet points at the root of the tail, no paw at its end
to_("u0, u1 = 2.9, 4.25 + (.75, .10, .62, .22, .80, .15, .55, .30)[i]", "u0, u1 = 7.9, 9.35 + (.75, .10, .62, .22, .80, .15, .55, .30)[i]"); to_("[.066, .058, .034, .003]", "[.050, .044, .026, .003]")
to_(S[S.index("RP = np.stack([XR, np.cross(T6, XR), T6], 1)"):S.index("\nK.base = b.arrays(); TG")], "PC = PO; FING = []")
# the shell: two sizes too large, water runs off its rim instead of standing behind it
to_("SHU, SHS = 3.72, .76", "SHU, SHS = 4.30, .98"); to_("L_ = .70 * (1 - .26 * np.abs(th / .86) ** 2.2)", "L_ = .235 * (1 - .10 * np.abs(th / .86) ** 2.2)"); to_("[0, .35, .75, 1], [4, 34, 62, 112]", "[0, .35, .75, 1], [-2, -30, -58, -74]"); to_("L_ = .245 * (1 - s) ** .50", "L_ = .105 * (1 - s) ** .50")
to_("for i, k, o, r in ((14, 19, .10, .017), (30, 19, .07, .012), (44, 18, .13, .020), (59, 19, .09, .014), (74, 19, .14, .018), (90, 18, .07, .011), (105, 19, .11, .016)): p = FAN[4][i, k]; K.ball(p + unit(p - SHC) * o,", "for i, k, o, r in ((14, 19, .06, .012), (44, 18, .10, .014), (74, 19, .05, .011), (100, 18, .09, .013)): p = FAN[4][i, k]; K.ball(p - V(0, o, 0),")
# pebbles: the favourite and three small friends in the tail
to_(S[S.index("((5.75, .96, .066, .42)"):S.index(")):\n        p = ring(np.array(u)")], "((9.75, .30, .040, .10), (10.75, .85, .021, .40), (11.60, -.80, .017, .35), (12.4, .85, .013, .3)")
# the river: only the tail
to_("river(D, 2.5, 15.9, lambda u: float(np.interp(u, [2.5, 3.1, 3.6, 16], [.86, .93, 1., 1.])), k=.04)", "river(D, 8.2, 15.95, lambda u: float(np.interp(u, [8.2, 8.8, 9.4, 16], [.78, .92, 1., 1.])), k=.04)")
to_(S[S.index("D.cap('baR', HA, HB"):S.index("\nCR = [(5.05")], "pass"); to_("[(5.05, .070), (5.62, .100), (6.20, .125), (6.82, .118), (7.48, .095), (8.16, .070), (10.2, .040), (10.9, .046), (11.6, .046), (12.3, .040), (13.0, .032)]", "[(10.0, .050), (10.65, .062), (11.3, .060), (11.95, .052), (12.6, .044), (13.25, .036), (13.9, .028)]")
to_("(u > 6.5) * (u < 9.6)", "(u > 99)"); to_("f = np.clip((u - 3.2) / 12.6, 0, 1); lit", "f = np.clip((u - 8.) / 8., 0, 1); lit"); to_("smooth(5.4, 4.6, u) * (r > .8)", "smooth(11.2, 9.8, u) * (r > .8)"); to_("* (u > 14); dc, ic", "* 0. + smooth(15.1, 15.7, u); dc, ic"); to_("* (u > 7) * (u < 9.) * (P[:, 1] > .42)", "* 0. * (P[:, 1] > .42)")
# the coat, measured on this body
to_("hd = smooth(.735, .805, z + .25 * (y - .86)) * (z > .4)", "hd = smooth(.625, .695, z + .25 * (y - .715)) * (z > .4)"); to_("smooth(.140, .190, x) * smooth(.52, .45, y), 0) * (1 - hd) * (z > 0); hand = (z < -1.5) * 1.", "smooth(.100, .165, x) * smooth(.47, .30, y), 0) * (1 - hd); hand = 0. * z"); to_("[0, 1, 2, 3, 4, 5], [.46, .52, .60, .66, .70, .80]", "[0, 1, 2, 3, 5, 8, 9.5], [.46, .52, .58, .62, .66, .74, .90]"); to_("wt = smooth(3.3, 4.9, u) * body * (u < 7)", "wt = smooth(8.1, 9.8, u) * body * (u < 13)")
to_("y - .170 - .022", "y - .150 - .020"); to_("* (z > .2) * (x > .1); gc", "* (x > .08); gc"); to_("ga = np.abs(np.sin(np.arctan2(x - FC[0], z - .39) * 3.5))", "ga = np.abs(np.sin(np.arctan2(x - FC[0], z - np.where(z > 0, FC[2], HC_[2]) - .01) * 3.5))"); to_("web = smooth(.52, .60, z) * smooth(.040, .028, y)", "web = smooth(.10, .15, z - np.where(z > 0, FC[2], HC_[2])) * smooth(.040, .028, y)")
to_("(np.abs(p[:, 0]) > .18) * (p[:, 1] < .45) * (p[:, 2] > 0)", "(np.abs(p[:, 0]) > .145) * (p[:, 1] < .40)")
# the bow: rump up, breast down, one paw far in front, the other one still thinking about it
to_(S[S.index("G = {n: rot(p, y_, r_)"):S.index("\nFW = (0, 0, 1)")], "G = {n: rot(p, y_, r_) for n, p, y_, r_ in (('hips', -3, 0, 0), ('sp1', 5, 1, 0), ('sp2', 12, 3, 0), ('sp3', 16, 5, 0), ('chest', 13, 8, 0), ('neck', -10, 14, 2), ('neck2', -20, 22, 4), ('head', 3, 36, 10), ('tail0', 8, -8, 0), ('tail1', 15, -22, 0), ('tail2', 21, -36, 0), ('tail3', 22, -44, 0), ('tail4', 18, -46, 0), ('tail5', 10, -36, 0), ('tail6', 0, -20, 0))}")
to_(S[S.index("G['faR'] = to('faR'"):S.index("\nK.pose = solve(G)[0]")], "G['shell'] = rot(13, 4, -9); G['faR'] = to('faR', 'fbR', (.16, -.42, .90), BK, (0, -1, -.4)); G['fbR'] = to('fbR', 'fcR', (.06, -.28, .96), BK, (0, -1, .2)); G['fcR'] = to('fcR', (FT - FC) * V(1, .3, 1), (.10, -.10, 1), UP, (0, 1, .1)); G['faL'] = to('faL', 'fbL', (-.30, -.62, -.10), BK, (0, -.3, -1)); G['fbL'] = to('fbL', 'fcL', (-.02, -.52, .80), BK, (0, -1, -.4)); G['fcL'] = to('fcL', (FT - FC) * V(-1, .3, 1), (-.25, -.05, 1), UP, (0, 1, .1))\nfor c_ in 'RL': G['ba' + c_], G['bb' + c_], G['bc' + c_] = np.eye(3), np.eye(3), np.eye(3)")
# bending
to_("hd = smooth(.710, .820, v[:, 2] + .45 * (v[:, 1] - .86)) * (v[:, 2] > .4)", "hd = smooth(.600, .710, v[:, 2] + .45 * (v[:, 1] - .715)) * (v[:, 2] > .4)"); to_("~(hard & (v[:, 2] > .78))", "~(hard & (v[:, 2] > .675))"); to_("relax(v, w, np.array(bones[bi['faR']][2], float), .21, .014)", "relax(v, w, np.array(bones[bi['faR']][2], float), .17, .013); relax(v, w, np.array(bones[bi['baR']][2], float), .18, .013)")
exec(compile('\n' * PRE + S, 'water_05.py', 'exec'))
from wonder import wonder
wonder(K, flow=[lambda A, N, q, P: (np.clip(smooth(8.4, 9.8, along(P)[0]) * smooth(15.6, 14.5, along(P)[0]) * .8, 0, 1), 0)], trace='ripples', power=tuple(PEB[0][0]), reach=.30)
K.save(res=.0056, tris=46000)
