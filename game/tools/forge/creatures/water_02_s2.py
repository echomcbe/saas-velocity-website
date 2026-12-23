"""WATER 2, STAGE 2. ORCADIRK, the half-grown Orcasabre. Tools come from water_02.py, water_02_s1.py and water_01.py, the body is its own.

Power: the fin has learned to stand: a short dirk of clear water with five calves of light climbing in it; when it charges, a bow wave breaks on its forehead.
ONE IDEA: it wants to know what things are, so it rams them. The first of the three later scars is already there, and it is proud of it.
THE MARK that goes through all three stages: clear water with calves of light in it: one in Orcalf, seven here (five in the fin, one in each fluke), thirty in the wave of Orcasabre.
WHAT IS NOT GROWN UP: a slim torpedo without neck and weight, one blade instead of a sabre, the apricot of the calf has paled to a rim, three tide lines instead of a whole coat.
RING: the girdle of foam behind the paddles, two thirds closed. SHAPE MOTIF: the breaking edge. OUTLINE: a spear thrown downwards with a dagger on its back.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = {n: open(os.path.join(HERE, n + '.py')).read().split('\n') for n in ('water_01', 'water_02', 'water_02_s1')}
def take(n, a, b, *swap):
    """The lines of a relative's file from the one that starts with a up to the one that starts with b. swap: (old, new) in that text."""
    S = SRC[n]; i = next(k for k, q in enumerate(S) if q.startswith(a)); j = next(k for k, q in enumerate(S) if k > i and q.startswith(b)); t = '\n'.join(S[i:j])
    for o, w in swap: assert o in t, o; t = t.replace(o, w)
    return '\n' * i + t
def use(n, *a): return compile(take(n, *a), n + '.py', 'exec')
exec(use('water_02_s1', "exec(use('water_02', 'import sys'", "K = Pup('", ("'ix, iy, ir = .05, .00, .84'", "'ix, iy, ir = .04, .03, .76'"), ("'r / .50'", "'r / .42'")))
K = Pup('water_02_s2'); K.lift = .42; K.alive = .55; K.shade = (.52, .68, .80); b = K.b; B = b.bone
# ================= the body, a thrown spear: z, y, half width, half height
ST = np.array([(1.100, .895, .028, .024), (1.040, .902, .112, .086), (.920, .918, .208, .168), (.760, .945, .288, .256), (.560, .965, .320, .326), (.300, .970, .330, .350), (-.020, .965, .310, .336), (-.340, .945, .260, .292), (-.660, .915, .194, .226), (-.960, .900, .130, .160), (-1.230, .925, .080, .102), (-1.450, .975, .042, .050)])
M_ = 900; q_ = np.linspace(0, len(ST) - 1, M_); PI = PchipInterpolator; CZ, CY, CW, CH = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; atz = lambda z, A_: np.interp(-np.asarray(z), -CZ, A_)
K.H = H = .90; K.hc = V(0, .960, .700); K.S, K.L = .7, .9; K.nk = [V(0, .96, .5)]; K.nb = V(0, .96, .45); K.tail = [V(0, .91, -1.2), V(0, .975, -1.45)]; h = K.h
CENT = dict(body0=.48, body1=.08, body2=-.36, body3=-.78, body4=-1.18); B('root', None, [0, 0, 0]); B('body1', 'root', V(0, .95, .12)); B('body0', 'body1', V(0, .96, .30)); B('body2', 'body1', V(0, .94, -.16)); B('body3', 'body2', V(0, .91, -.58)); B('body4', 'body3', V(0, .91, -1.00))
B('head', 'body0', V(0, .96, .62)); B('jaw', 'head', V(0, .850, .72)); B('fin', 'body1', V(0, 1.29, -.02)); B('finb', 'fin', V(0, 1.68, -.14)); B('veilR', 'head', V(.05, 1.14, 1.02)); B('veilL', 'head', V(-.05, 1.14, 1.02)); B('perch', 'root', V(0, 0, 0))
bone_at = lambda z: 'head' if z > .66 else min(CENT, key=lambda n: abs(CENT[n] - z))
zz = np.linspace(1.10, -1.45, 54)
for z0, z1 in zip(zz[:-1], zz[1:]): b.slab(bone_at((z0 + z1) / 2), V(0, float(atz(z0, CY)), z0), V(0, float(atz(z1, CY)), z1), float(atz(z0, CW)), float(atz(z1, CW)), V(0, 1, 0), float((atz(z0, CH) + atz(z1, CH)) / (atz(z0, CW) + atz(z1, CW))), .05)
b.ell('head', V(0, 1.025, .690), (.205, .165, .250), .12); b.ell('head', V(.150, .850, .640), (.120, .120, .170), .10); b.ell('body0', V(.200, .890, .390), (.135, .165, .220), .11, rot(-12)); b.ell('body1', V(0, 1.265, -.02), (.052, .060, .230), .10)      # melon, cheeks, shoulders, the seat of the fin
exec(use('water_02', 'def paddle', "K.pair('pfa'")); K.pair('pfa', 'body0', V(.265, .800, .380)); K.pair('pfb', 'pfa', V(.550, .640, .270)); K.pair('fla', 'body4', V(.030, .978, -1.420))
paddle('pf', 'body0', [(.225, .820, .395), (.430, .700, .370), (.640, .605, .260), (.820, .540, .060)], [.088, .118, .088, .005], (.42, .80, .10), .28, ['pfa', 'pfb'])
K.nz = .4; K.nos = []; K.mouth(-.125, .100, .46, .0060, .42, 8.); b.cap('jaw', V(0, .775, .86), V(0, .755, .62), .130, .150, .10)
LK = unit(V(.76, .04, .65)); AT = K.drop(b.arrays(), V(.290, .985, .790)[None], LK)[0]; b.ell('head', AT - LK * .058, np.array([.080, .080, .080]), .016)
EYES['teen'] = [(-1.10, -.30), (-.70, .22), (-.18, .54), (.40, .60), (.92, .42), (1.08, .06), (.72, -.44), (.10, -.68), (-.56, -.62)]
K.look('teen', at=tuple((AT - K.hc) / H), look=tuple(LK), size=.080, top='#1a78a8', low='#c8ffff', slit=.4, tall=.6, tilt=9, lid=0)
exec(use('water_02_s1', 'E_ = K.dec[-1]', "K.pal('tongue'", ('[.003, .0085, .0110, .004]', '[.004, .0105, .0135, .005]')))
# ================= clear water: the dirk, the flukes, the bow wave on the brow
exec(use('water_02_s1', 'WAT = []', 'FP = leaf'))
FP = leaf([(0, 1.270, .020), (0, 1.480, -.050), (0, 1.710, -.130), (0, 1.950, -.225), (0, 2.150, -.330)], [.215, .172, .136, .086, .003], [.046, .046, .040, .024, .002], 'fin', ('fin', 'finb'))
FL_ = leaf([(.004, .972, -1.390), (.160, .985, -1.560), (.390, 1.050, -1.680), (.640, 1.185, -1.720), (.830, 1.360, -1.660)], [.060, .150, .165, .110, .003], [.034, .040, .034, .020, .002], 'fluke', ('fla',), mirror=True)
leaf([(.015, 1.070, 1.135), (.130, 1.150, 1.125), (.290, 1.190, 1.010), (.420, 1.180, .820), (.500, 1.140, .620)], [.012, .070, .090, .064, .003], [.006, .016, .017, .012, .002], 'fin', ('veil',), mirror=True, side=V(0, -.93, -.36))
exec(use('water_02', 'def calfmesh', "K.pal('calf'")); exec(use('water_02', "K.pal('calf'", 'cv, cf')); cv, cf, ct, cu = calfmesh()
def calf(c_, d, u_, L_, bone, mir=False): d = unit(d); u_ = unit(u_ - d * (u_ @ d)); x_ = unit(np.cross(u_, d)); M3 = np.stack([x_, np.cross(d, x_), d], 1); K.parts.append(((cv @ M3.T * L_ + c_, cf, np.c_[ct * .998 + 2 * K.T('calf'), cu]), 8, bone, mir))
for i, (k, o) in enumerate(((3, -.050), (8, .055), (13, -.030), (17, .035), (21, -.010))): calf(FP[0][k] + FP[2][k] * o, FP[1][k] + FP[2][k] * (.55 if i % 2 else -.35), V(1, 0, .2), (.200, .185, .170, .150, .125)[i], 'fin' if k < 13 else 'finb')      # they climb in a zigzag, seen from the side
calf(FL_[0][15] + V(0, 0, .01), FL_[1][15] * .8 + V(0, 0, .5), V(0, 1, .2), .170, 'flaR', True); PW = FP[0][13]
K.pal('drop', ['#d6d0ff']); K.pals['drop']['fn'] = lambda t, u, P, N: (mix(CYAN, WHITE, smooth(-.3, .5, N[:, 1])), 0 * t, 0 * t + .2, mix(CYAN, WHITE, smooth(-.4, .8, N[:, 1])) * .62)
for o, r in ((V(.200, 1.330, 1.090), .018), (V(.330, 1.370, .980), .013), (V(.480, 1.320, .800), .016)): K.ball(o, r, 'drop', 'veilR', True, (1, 1.3, 1))
exec(use('water_02_s1', 'def waterimage', "exec(use('water_01', 'def withwater'", ('smooth(.62, 1.0, -x + .45 * lc + .30 * t)', 'smooth(.80, 1.10, -x + .40 * lc + .22 * t)')))
exec(use('water_02_s1', "exec(use('water_01', 'def withwater'", '# ================= paint', ('((.36, .16), (.12, .15), (-.18, .15), (-.46, .14), (-.72, .13))', '((.62, .20), (.30, .20), (-.14, .22), (-.56, .20), (-.98, .20))'), ('V(.290, .635, .200)', 'V(.285, .790, .370)')))
# ================= paint: the coat of the calf with darker ink, less apricot and three tide lines
SCAR = [((1.018, .985), (.985, 1.030), (.935, 1.058), (.900, 1.060))]      # z, y: the first scar, from the first stone
exec(use('water_02_s1', 'def coat', "K.coat(", ('smooth(.40, .34, z) * smooth(-.10, -.02, z) * (y < .72)', 'smooth(.62, .54, z) * smooth(-.04, .06, z) * (y < .88)'), ('smooth(-.45, -.95, z) * .55', 'smooth(-.70, -1.40, z) * .75'), ('up = smooth(.44, .52, z)', 'up = smooth(.78, .87, z)'), ('smooth(-.005, .006, sd + .014 * fo)', 'foam(sd, P, .5, .030)'), ('smooth(-.004, .007, e1 * .9 + .010 * fo)', 'foam(e1 * .9, P, .4, .024)'), ('smooth(-.010, .020, e2 + .020 * fo)', 'foam(e2, P + 3., .6, .040)'),
    ('[-.80, -.55, -.30, -.05, .15, .30, .44, .52], [1.02, .900, .800, .745, .725, .660, .600, .575]', '[-1.20, -.85, -.45, -.05, .28, .54, .76, .87], [1.02, .930, .850, .790, .745, .690, .612, .580]'), ("X('#f2a468'); cream = X('#fff1da')", "X('#f8c795'); cream = X('#fbfaf0')"), ('smooth(.62, .44, y)', 'smooth(.78, .60, y)'),
    ('pz, pv = z - .235, (v - .375) * 1.05; e1 = .112', 'pz, pv = z - .455, (v - .345) * 1.05; e1 = .112'), ('pz / 1.18 + .22 * pv', 'pz / 1.85 + .30 * pv'), ('(z + .30) / 1.6, (v - .150) * 1.05 + .28 * (z + .30)', '(z + .46) / 2.0, (v - .165) * 1.10 + .22 * (z + .46)'), ('e2 = .070', 'e2 = .080'),
    ("d = np.abs(-sd - .040 - .010 * np.sin(z * 15.)); ln = smooth(-.0015, .0020, .0070 * smooth(-.70, -.30, z) * smooth(.40, .20, z) - d) * body * smooth(-.68, -.5, z) * smooth(.40, .28, z); c = mix(c, CYAN, ln * .9); em += CYAN * (ln * .40)[:, None]", "ln = np.max([foam((.0125 - .0028 * i) * smooth(-1.0 + .22 * i, -.4 + .2 * i, z) - np.abs(-sd - (.050, .112, .182)[i] * (1 + .5 * smooth(.5, -.4, z)) - .016 * np.sin(z * 9. + i)), P + 7. + i, .20, .015) * smooth(-1.0 + .22 * i, -.7 + .22 * i, z) * (1 - .2 * i) for i in range(3)], 0) * body * smooth(.66, .52, z); c = mix(c, mix(WHITE, CYAN, .45), ln * .95); em += CYAN * (ln * .45)[:, None]; gd = foam(.017 - np.abs(z + .03 + .05 * np.sin(v * 7.) + .02 * fo), P + 11., .5, .022) * body * smooth(.16, .24, v) * smooth(.92, .80, v) * (1 - wm); c = mix(c, WHITE, gd * .85); em += CYAN * (gd * .25)[:, None]; sc_ = catmull(np.array([(0, q[1], q[0]) for q in SCAR[0]]), 60); dd = KD(sc_[:, 1:]).query(np.c_[y, z])[0]; sr = smooth(.0075, .0035, dd) * (A[:, 0] > 0) * body; c = mix(c, X('#c9dbe4'), sr * .8); rel += .002 * sr"),
    ('smooth(.34, .60, x)', 'smooth(.42, .86, x)'), ('z - .330 - 3. * x * x', 'z - .600 - 3. * x * x'), ('(y > .95)', '(y > 1.15)'), ('smooth(.42, .46, z); c = mix(c, INK, lb', 'smooth(.745, .79, z); c = mix(c, INK, lb'), ('smooth(.3, .45, z)', 'smooth(.55, .75, z)')))
K.coat('#040a16', '#081a33', '#fbfaf0', 'slick', .05, relief=.06, tone=.0, bellyw=.5, mouthc='#7a323c', rough=.42, marks=[coat])
K.pose = dict(root=[.22, 0, .10], body0=[.06, .08, 0], head=[.02, .10, 0], jaw=[-.02, 0, 0], body2=[.10, -.10, 0], body3=[.18, -.14, 0], body4=[.22, -.16, .04], flaR=[0, 0, .06], flaL=[0, 0, -.02], pfaR=[.05, .42, -.02], pfbR=[0, .10, .06], pfaL=[.05, -.30, -.12], fin=[-.03, 0, 0])
from wonder import wonder
wonder(K, trace='ripples', power=tuple(PW), reach=.34)
K.save(res=.0056, tris=40000)
