"""SKY 5, stage 2. PLUMETTE, who has been given half a costume and gives the whole performance.
One idea: everything is there once instead of twice. Four plumes of sunrise, all on one side; a skirt that has slipped and does not close; one wire long and curled with its disc, the other only a stub with a hook. It holds its chest as if nobody could see that.
Clear mark of the family: teal at the throat (here a small bib of real jewels), the wire with the teal disc, the dawn in the eye.
Power: the slipped skirt; when it turns, the sunrise comes up behind it, but only on the side where the plumes have grown.
The restless one: long thin legs, brown baby feathers in patches between the first velvet, head too big, chin up."""
import os; os.environ['STAGE'] = '2'
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leafkit import regrow
regrow(globals(), 'sky_05', cuts=[
    ("for r_, (q, n_, L0, L1, w) in enumerate(((.82, 13,", "    for j in range(n_):", "for r_, (q, n_, L0, L1, w) in enumerate(((.56, 9, .090, .125, .0230), (.46, 8, .080, .105, .0215))):\n"),
], changes=[
    ("K = Plume('sky_05')", "K = Plume('sky_05_s2')"),
    ("for i, (a, m_, z) in enumerate((('#05363e'", "pal('baby', ['#4a3020', '#7c5638', '#b08558', '#cfa878'], barbs=.55, under=.25, vane=36, rough=.9)\nfor i, (a, m_, z) in enumerate((('#05363e'"),
    ("H = 1.16; hc = V(0, 1.830, .205)", "H = 1.36; hc = V(0, 1.805, .190)"),
    ("[.150, .146, .330]", "[.120, .118, .310]"), ("[.164, .160, .205]", "[.140, .138, .190]"), ("[.130, .130, .195]", "[.108, .110, .175]"), ("[.116, .092, .084], .09", "[.096, .074, .074], .08"),
    ("LEG[1], .098, .072, .06", "LEG[1], .074, .050, .05"), ("LEG[2], .60), .072, .032, .04", "LEG[2], .60), .050, .029, .03"),
    ("9, .076, 1.38,", "9, .082, 1.36,"), ("smooth(.445, .405, r)", "smooth(.490, .450, r)"), ("pupil=(.425, .425)", "pupil=(.470, .470)"),
    # baby feathers in patches
    ("vel = lambda p, a='velvet': a", "vel = lambda p, a='velvet': 'baby' if noise3(np.array([p]), 4.2, 2)[0] + .10 * (p[2] < -.02) > .55 else a"),
    ("((.010, .046, .40, .30, .30), (-.028, .054, .44, .62, .46), (-.062, .056, .42, .98, .66))", "((.010, .046, .19, .30, .30), (-.028, .054, .24, .62, .46), (-.062, .056, .17, .98, .66))"),
    ("[.42, .86, 1.30, 1.62, 1.62]); NR = 7", "[.36, .66, .86, .80, .60]); NR = 6"), ("if q > .72: continue", "if q > .62: continue"),
    ("X_ * .125, 4, -.50, .90)", "X_ * .110, -14, -.44, .62)"),
    # the skirt has slipped, and it does not close
    ("SC = c - fw * .12; sn = unit(V(0, .965, .262))", "SC = c - fw * .15; sn = unit(V(.34, .92, .16))"),
    ("((15, .085, .80, .098, 26, -.10, .30, -.012, 'ring1'), (14, .085, .62, .088, 10, -.06, .34, .004, 'ring2'), (13, .080, .44, .074, -4, .00, .38, .018, 'ring2'))", "((10, .070, .50, .078, 30, -.10, .26, -.012, 'veils1'), (9, .070, .40, .070, 14, -.06, .30, .004, 'veils1'), (8, .066, .29, .060, 0, .00, .34, .018, 'veils1'))"),
    ("a = 2 * PI * (i + .33 * r) / cnt + rk.uniform(-.05, .05)", "a = -.60 + 2 * PI * .74 * (i + .33 * r) / cnt + rk.uniform(-.09, .09)"), ("for b_ in ('ring1', 'ring2')]", "for b_ in ('veils1',)]"),
    ("((22, .09, .255, .042, 14, .04, .020), (18, .09, .175, .038, 2, .02, .040))", "((17, .070, .190, .036, 18, .04, .020), (14, .070, .130, .032, 4, .02, .036))"),
    # four plumes of sunrise, all on one side
    ("((13, 1.72, 1.10, .054, -.05, 'plume2', .02, 1.), (11, 1.42, .92, .049, .0, 'plume1', .0, .95), (9, 1.05, .70, .043, .035, 'plume0', .03, .90))", "((3, 1.02, .74, .052, -.05, 'plume2', .16, .62), (2, .84, .66, .046, .0, 'plume1', .26, .46))"),
    ("for sd in (1, -1):   # the turn", "for sd in (1,):   # the turn"), ("V(0, .30, 1), .02, .78, 'spine', 'beam', beams=7, beam=.18, e0=.10, power=.80", "V(0, .30, 1), .02, .46, 'spine', 'beam', beams=7, beam=.18, e0=.24, power=.55"),
    ("(.46, .455, .44, .42, .39)[i], .052", "(.31, .34, .27, .30, .23)[i], .044"),
    # one wire is there, the other one will come
    ("CW, RW = V(.660, .400, -.120), .250", "CW, RW = V(.520, .440, -.150), .185"), ("[.0120, .0096, .0080, .0062]), 'wire', 'tail0', n=130, seg=8)", "[.0120, .0096, .0080, .0062]), 'wire', 'tail0', mirror=False, n=130, seg=8)"), ("np.zeros(len(v))]), 8, 'tail0', True))\nK.lay()", "np.zeros(len(v))]), 8, 'tail0', False))\ng2 = T0 + td * .10 - X_ * .020 + tn * .012; PL = [g2, g2 + td * .16 - X_ * .03, g2 + td * .27 - X_ * .09 - UP_ * .03, g2 + td * .31 - X_ * .15 + UP_ * .01, g2 + td * .27 - X_ * .165 + UP_ * .06]; K.hard2(PL, [.0115, .0095, .0080, .0070, .0060], 'wire', 'tail0', mirror=False, n=40, seg=8); AIR.bead(PL[-1] + V(.004, .014, 0), .020, 'disc', 'tail0', stretch=1.2, n=8)\nK.lay()"),
    ("X_ = V(1, 0, 0); PIT = 66;", "X_ = V(1, 0, 0); UP_ = V(0, 1, 0); PIT = 72;"),
    ("dict(spine=[0, -.05, .03], chest=[-.02, -.06, .04], neck=[.04, .04, .02], head=[.04, .10, .10],", "dict(spine=[-.04, -.05, .05], chest=[-.10, -.08, .06], neck=[-.04, .06, .02], head=[-.02, .16, .12],"),
    ("K.save(tris=24000)", "K.save(tris=22000)"),
])
